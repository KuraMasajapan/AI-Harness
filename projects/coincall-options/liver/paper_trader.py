"""Live Coincall paper trader / quote scanner.

Fetches real live option chains from Coincall's public REST API (no auth),
scans for the strategy setups validated in ../backtest, simulates fills at the
real bid/ask (buy at ask, sell at bid — no midpoint charity), applies the real
fee schedule, and appends everything to CSV logs.

Usage:
    python3 paper_trader.py [--assets BTCUSD ETHUSD SOLUSD] [--bankroll 100] [--out ./logs]

No real orders are ever placed — there is no signed endpoint usage at all.
"""
import argparse, csv, json, os, time, urllib.request, datetime

API = "https://api.coincall.com/open/option"

def get(url):
    return json.load(urllib.request.urlopen(url, timeout=30))

def fetch_chain(index):
    d = get(f"{API}/get/v1/{index}")
    if d["code"] != 0:
        raise RuntimeError(f"{index}: {d['msg']}")
    return d["data"]

def scan(chain, now_ms):
    """Flatten chain to per-option rows with quotes."""
    rows = []
    for e in chain:
        for side in ("callOption", "putOption"):
            o = e.get(side)
            if not o:
                continue
            o = dict(o)
            o["cp"] = 1 if side == "callOption" else -1
            o["dte"] = (o["endTime"] - now_ms) / 86400000.0
            if o.get("bid") and o.get("ask") and (o["bid"] + o["ask"]) > 0:
                mid = (o["bid"] + o["ask"]) / 2
                o["mid"] = mid
                o["rel_spread"] = (o["ask"] - o["bid"]) / mid
            else:
                o["mid"] = None
                o["rel_spread"] = None
            rows.append(o)
    return rows

def pick_expiry(rows, dte_min, dte_max):
    exps = sorted({r["symbol"].split("-")[1] for r in rows
                   if r["mid"] and dte_min <= r["dte"] <= dte_max})
    if not exps:
        return None, []
    best = min(exps, key=lambda x: abs(
        sorted(r["dte"] for r in rows if r["symbol"].split("-")[1] == x)[0] - 30))
    return best, [r for r in rows if r["symbol"].split("-")[1] == best]

def pick(rows, cp, target_delta):
    cands = [r for r in rows if r["cp"] == cp and r["mid"] and r.get("delta") is not None]
    if not cands:
        return None
    return min(cands, key=lambda r: abs(abs(r["delta"]) - target_delta))

def fee(notional_index, option_price, qty):
    return min(0.0003 * notional_index, 0.125 * option_price) * qty

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", nargs="+", default=["BTCUSD", "ETHUSD", "SOLUSD"])
    ap.add_argument("--bankroll", type=float, default=100.0)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs"))
    ap.add_argument("--minlot", type=json.loads if False else str, default=None)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    minlots = {"BTCUSD": 0.01, "ETHUSD": 0.1, "SOLUSD": 1.0}
    now_ms = int(time.time() * 1000)
    ts = datetime.datetime.utcnow().isoformat()

    qpath = os.path.join(args.out, "quotes.csv")
    tpath = os.path.join(args.out, "paper_trades.csv")
    qnew = not os.path.exists(qpath)
    tnew = not os.path.exists(tpath)
    qf = open(qpath, "a", newline="")
    tf = open(tpath, "a", newline="")
    qw = csv.writer(qf); tw = csv.writer(tf)
    if qnew:
        qw.writerow(["ts","asset","symbol","cp","strike","dte","delta","bid","ask","mid","rel_spread","iv_mark","underlying"])
    if tnew:
        tw.writerow(["ts","asset","strategy","legs","qty","cost_or_credit","fees","max_loss","risk_frac_bankroll","verdict"])

    for asset in args.assets:
        try:
            chain = fetch_chain(asset)
        except Exception as e:
            print(f"{asset}: chain fetch failed: {e}")
            continue
        rows = scan(chain, now_ms)
        under = next((r["underlyingPrice"] for r in rows if r.get("underlyingPrice")), None)
        quoted = [r for r in rows if r["mid"]]
        print(f"{asset}: underlying={under:.2f} quoted_options={len(quoted)}/{len(rows)}")
        for r in quoted:
            qw.writerow([ts, asset, r["symbol"], r["cp"], r["strike"], round(r["dte"],1),
                         r.get("delta"), r["bid"], r["ask"], round(r["mid"],4),
                         round(r["rel_spread"],4) if r["rel_spread"] else None,
                         r.get("markIv"), under])
        near = [r for r in quoted if 1 <= r["dte"] <= 35 and r.get("delta") and 0.2 <= abs(r["delta"]) <= 0.6]
        if near:
            med = sorted(r["rel_spread"] for r in near)[len(near)//2]
            print(f"  near-ATM median rel spread: {med*100:.1f}%")

        qty = minlots.get(asset, 0.01)
        # --- strategy scan 1: post-crash put credit spread (sell 30d put, buy 15d wing) ---
        exp, erows = pick_expiry(rows, 10, 60)
        short = pick(erows, -1, 0.30)
        wing = pick(erows, -1, 0.15)
        if short and wing and wing["strike"] < short["strike"]:
            credit = short["bid"] - wing["ask"]  # real executable credit
            fees = fee(under, short["bid"], qty) + fee(under, wing["ask"], qty)
            width = short["strike"] - wing["strike"]
            max_loss = (width - credit) * qty + fees
            net_credit = credit * qty - fees
            frac = max_loss / args.bankroll
            verdict = "TRADEABLE" if frac <= 0.30 else "SKIP_TOO_BIG"
            print(f"  putspread {short['symbol']}/{wing['symbol']}: credit=${credit:.2f}/unit maxloss=${max_loss:.2f} ({frac*100:.0f}% bankroll) -> {verdict}")
            tw.writerow([ts, asset, "sell_putspread_postcrash", f"{short['symbol']}|{wing['symbol']}", qty,
                         round(net_credit,2), round(fees,2), round(max_loss,2), round(frac,3), verdict])
        else:
            print("  putspread: no suitable expiry pair found")

        # --- strategy scan 2: low-iv ATM straddle cost check ---
        c = pick(erows, 1, 0.50)
        p = pick(erows, -1, 0.50)
        if c and p:
            cost = (c["ask"] + p["ask"]) * qty
            fees = fee(under, c["ask"], qty) + fee(under, p["ask"], qty)
            total = cost + fees
            frac = total / args.bankroll
            verdict = "TRADEABLE" if frac <= 0.30 else "SKIP_TOO_BIG"
            print(f"  straddle {c['symbol']}: cost=${total:.2f} ({frac*100:.0f}% bankroll) -> {verdict}")
            tw.writerow([ts, asset, "buy_straddle_lowiv", f"{c['symbol']}|{p['symbol']}", qty,
                         round(-total,2), round(fees,2), round(total,2), round(frac,3), verdict])
    qf.close(); tf.close()
    print(f"logs appended: {qpath} {tpath}")

if __name__ == "__main__":
    main()
