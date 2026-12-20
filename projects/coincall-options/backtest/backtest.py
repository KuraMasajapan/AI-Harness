"""Walk-forward backtest of Coincall option selling & buying strategies on BTC.

Data: Deribit BTC-PERPETUAL daily closes (spot proxy) + DVOL daily (30d ATM IV index).
Options priced with Black-Scholes at DVOL-implied vols, executed at Coincall's
measured live bid-ask half-spreads and real fee schedule (0.03% notional, capped
at 12.5% of premium; 0.015% delivery fee on ITM expiry).

Honesty rules:
- Strategy rules fixed a priori, no parameter optimization.
- Results reported on full sample AND on two time halves (first half = "in-sample
  design period", second half = strictly out-of-sample validation).
- Sizing uses real Coincall constraints: 0.01 BTC minimum lot, discrete contracts,
  $100 bankroll, max 30% of bankroll at risk per trade, else trade is skipped.
"""
import json, math, datetime, os
from engine import bs_price, bs_delta, strike_for_delta, exec_price, trade_fee, DELIVERY_FEE

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
YEAR = 365.0
DTE = 30
T30 = DTE / YEAR
BANKROLL0 = 100.0
MINLOT = 0.01          # BTC contracts
MAXRISK_FRAC = 0.30    # of bankroll per trade

def load():
    perp = json.load(open(os.path.join(DATA, "btc_perp_daily.json")))
    spot = {datetime.datetime.utcfromtimestamp(t/1000).date(): c
            for t, c in zip(perp["ticks"], perp["close"])}
    dvol_rows = json.load(open(os.path.join(DATA, "dvol_btc.json")))
    iv = {datetime.datetime.utcfromtimestamp(r[0]/1000).date(): r[4]/100.0 for r in dvol_rows}
    days = sorted(set(spot) & set(iv))
    return days, spot, iv

def smile_iv(iv, cp, abs_delta):
    """Rough crypto smile adjustment: low-delta puts richer, calls slightly richer."""
    if cp == -1:
        bump = 0.0 if abs_delta >= 0.4 else (0.20 if abs_delta <= 0.10 else 0.10)
    else:
        bump = 0.0 if abs_delta >= 0.4 else 0.05
    return iv * (1 + bump)

def leg(S, K, T, sigma, cp, qty, side, asset="BTC"):
    """Returns (cash, fee) for executing qty contracts at qty*price with spread+fees."""
    mid = bs_price(S, K, T, sigma, cp)
    px = exec_price(mid, side, asset)
    cash = -side * px * qty  # buy: pay; sell: receive
    fee = trade_fee(S, px, qty)
    return mid, px, cash, fee

def settle_leg(Sexp, K, cp, qty, pos_sign):
    """pos_sign=+1 long, -1 short. Returns cash at expiry incl. delivery fee if ITM."""
    intrinsic = max(0.0, cp * (Sexp - K))
    cash = pos_sign * intrinsic * qty
    fee = 0.0
    if intrinsic > 0:
        fee = min(DELIVERY_FEE * Sexp, 0.125 * intrinsic) * qty
    return cash, fee

def sim_trades(days, spot, iv, signal_fn, build_fn, exit_fn, bankroll0=BANKROLL0, enforce_risk=True):
    """Generic one-position-at-a-time simulator. Returns trades list."""
    trades = []
    i0 = 400  # need history for signals/percentiles
    open_until = None
    i = i0
    skipped = 0
    signals=[0]
    while i < len(days) - DTE - 1:
        d = days[i]
        if signal_fn(i, days, spot, iv): signals[0]+=1
        if open_until is None and signal_fn(i, days, spot, iv):
            S = spot[d]; sigma = iv[d]
            structure = build_fn(S, sigma)
            # price all legs
            legs = []
            ok = True
            for (cp, tgt_d, side) in structure:
                sig = smile_iv(sigma, cp, tgt_d)
                K = strike_for_delta(S, T30, sig, cp, tgt_d) if tgt_d < 1.0 else S
                mid, px, cash, fee = leg(S, K, T30, sig, cp, MINLOT, side)
                legs.append(dict(cp=cp, K=K, side=side, mid=mid, px=px, cash=cash, fee=fee, iv=sig))
            entry_cash = sum(l["cash"] for l in legs) - sum(l["fee"] for l in legs)
            # risk check: worst-case expiry loss
            worst = 1e18
            for frac in [x/100.0 for x in range(50, 200)]:
                Sx = S * frac
                pnl = sum(min(l["cash"],0)*0 for l in legs)  # placeholder
                val = entry_cash + sum(l["side"] * max(0.0, l["cp"] * (Sx - l["K"])) * MINLOT for l in legs)
                worst = min(worst, val)
            max_loss = -worst
            if enforce_risk and max_loss > MAXRISK_FRAC * bankroll_now(trades, bankroll0):
                skipped += 1
                i += 1
                continue
            open_until = i + DTE
            trades.append(dict(entry_date=d, entry_i=i, legs=legs, entry_cash=entry_cash,
                               structure=structure, S_entry=S, iv_entry=sigma, max_loss=max_loss))
        if open_until is not None:
            exit_i = exit_fn(i, trades[-1], days, spot, iv) if i < len(days) else None
            if exit_i is not None and i >= trades[-1]["entry_i"] + 1:
                close_trade(trades[-1], i, days, spot, iv)
                open_until = None
        i += 1
    return trades, skipped, signals[0]

def bankroll_now(trades, b0):
    return b0 + sum(t.get("pnl", 0) for t in trades if "pnl" in t)

def close_trade(t, exit_i, days, spot, iv):
    d = days[exit_i]
    S = spot[d]
    held = exit_i - t["entry_i"]
    if held >= DTE:  # expiry settlement
        cash = 0.0; fees = 0.0
        for l in t["legs"]:
            c, f = settle_leg(S, l["K"], l["cp"], MINLOT, l["side"])
            cash += c; fees += f
        t["exit_cash"] = cash - fees
    else:  # mid-exit at BS mid +/- spread
        Trem = (DTE - held) / YEAR
        sigma = iv[d]
        cash = 0.0; fees = 0.0
        for l in t["legs"]:
            sig = sigma  # approx: ATM iv at exit
            mid = bs_price(S, l["K"], Trem, sig, l["cp"])
            px = exec_price(mid, -l["side"], "BTC")  # closing: opposite side
            cash += l["side"] * px * MINLOT
            fees += trade_fee(S, px, MINLOT)
        t["exit_cash"] = cash - fees
    t["pnl"] = t["entry_cash"] + t["exit_cash"]
    t["exit_date"] = d
    t["held"] = held

# ---------- strategies ----------
def ret7(i, days, spot):
    return spot[days[i]] / spot[days[i-7]] - 1

def sig_crash(i, days, spot, iv):
    return ret7(i, days, spot) <= -0.10

def build_put_spread(S, sigma):
    return [(-1, 0.30, -1), (-1, 0.15, +1)]  # sell 30d put, buy 15d put wing

def sig_ivspike(i, days, spot, iv):
    return iv[days[i]] - iv[days[i-5]] >= 0.15

def build_condor(S, sigma):
    return [(-1, 0.20, -1), (-1, 0.05, +1), (+1, 0.20, -1), (+1, 0.05, +1)]

def pctile_window(i, days, iv, win=365):
    vals = sorted(iv[days[j]] for j in range(max(0, i-win), i))
    if not vals: return 1.0, 1.0
    p20 = vals[int(0.2 * (len(vals)-1))]
    p50 = vals[int(0.5 * (len(vals)-1))]
    return p20, p50

def sig_lowiv(i, days, spot, iv):
    p20, _ = pctile_window(i, days, iv)
    return iv[days[i]] <= p20

def build_straddle(S, sigma):
    return [(-1, 1.0, +1), (+1, 1.0, +1)]  # ATM put + ATM call (K=S handled by tgt=1.0)

def sig_monthly(i, days, spot, iv):
    return days[i].day <= 3  # early month entries, throttled by one-position rule anyway

def build_tail_put(S, sigma):
    return [(-1, 0.10, +1)]

def exit_expiry(i, t, days, spot, iv):
    return i if i - t["entry_i"] >= DTE else None

def exit_14d(i, t, days, spot, iv):
    h = i - t["entry_i"]
    return i if h >= min(14, DTE) else None

STRATS = {
    "sell_putspread_postcrash": (sig_crash, build_put_spread, exit_expiry),
    "sell_ironcondor_ivspike": (sig_ivspike, build_condor, exit_expiry),
    "buy_straddle_lowiv": (sig_lowiv, build_straddle, exit_14d),
    "buy_tailput_monthly": (sig_monthly, build_tail_put, exit_expiry),
}

def stats(trades, label):
    pnls = [t["pnl"] for t in trades if "pnl" in t]
    if not pnls:
        return f"{label}: no trades"
    n = len(pnls); wins = sum(1 for p in pnls if p > 0)
    tot = sum(pnls)
    return (f"{label}: n={n} winrate={wins/n*100:.0f}% total_pnl=${tot:.2f} "
            f"avg=${tot/n:.2f} worst=${min(pnls):.2f} best=${max(pnls):.2f}")

def main():
    days, spot, iv = load()
    print(f"data: {days[0]} .. {days[-1]} ({len(days)} days), spot {spot[days[-1]]:.0f}, dvol {iv[days[-1]]*100:.0f}%")
    half = days[len(days)//2]
    print(f"time split at {half}\n")
    out = {}
    for name, (sig, build, exitf) in STRATS.items():
        trades, skipped, nsig = sim_trades(days, spot, iv, sig, build, exitf)
        trades_u, _, _ = sim_trades(days, spot, iv, sig, build, exitf, enforce_risk=False)
        closed = [t for t in trades if "pnl" in t]
        first = [t for t in closed if t["entry_date"] < half]
        second = [t for t in closed if t["entry_date"] >= half]
        print(stats(closed, name) + f" signals={nsig} skipped_risk={skipped}")
        print("   unconstrained-1lot: " + stats([t for t in trades_u if "pnl" in t], "u"))
        print("   IS  (1st half): " + stats(first, "is"))
        print("   OOS (2nd half): " + stats(second, "oos"))
        out[name] = dict(
            all=[{k: (str(v) if isinstance(v, datetime.date) else v) for k, v in t.items() if k in
                  ("entry_date","exit_date","pnl","entry_cash","exit_cash","held","S_entry","iv_entry","max_loss")} for t in closed],
            skipped=skipped)
        print()
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    print("wrote results.json")

if __name__ == "__main__":
    main()
