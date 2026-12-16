"""Walk-forward backtest: Hyperliquid perp long/short trend & breakdown momentum.

Honest cost model:
  - taker fee 0.035% per fill (entries and exits are market/stop orders)
  - slippage 0.03% per fill (market orders on a $100 account, top-of-book impact small but nonzero)
  - hourly funding: real Hyperliquid fundingHistory rates; longs pay rate>0, shorts receive
  - isolated margin liquidation: position liquidated when mark price moves against
    entry by more than (1/leverage - maintenance_margin_rate); maintenance margin
    approximated at half the initial margin rate (Hyperliquid: maintenance = half
    of initial at max leverage; conservative flat approximation here)

No lookahead: signals use completed bars only, fills at next bar open.
"""
import csv
import os
import json
import math
import itertools
from dataclasses import dataclass, field

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")

TAKER_FEE = 0.00035
SLIPPAGE = 0.0003
MMR_FACTOR = 0.5  # maintenance margin = half initial margin

HOUR_MS = 3600_000


def load_candles(coin):
    rows = []
    with open(os.path.join(DATA_DIR, f"{coin}_1h.csv")) as f:
        for r in csv.DictReader(f):
            rows.append({"t": int(r["t"]), "o": float(r["o"]), "h": float(r["h"]),
                         "l": float(r["l"]), "c": float(r["c"]), "v": float(r["v"])})
    return rows


def load_funding(coin):
    out = {}
    path = os.path.join(DATA_DIR, f"{coin}_funding.csv")
    if not os.path.exists(path):
        return out
    with open(path) as f:
        for r in csv.DictReader(f):
            try:
                out[int(r["time"]) // HOUR_MS * HOUR_MS] = float(r["fundingRate"])
            except (ValueError, KeyError):
                pass
    return out


def ema(values, period):
    k = 2 / (period + 1)
    out = []
    e = values[0]
    for v in values:
        e = v * k + e * (1 - k)
        out.append(e)
    return out


@dataclass
class Params:
    entry_len: int = 20      # Donchian entry channel (bars)
    exit_len: int = 10       # Donchian exit channel
    trend_len: int = 96      # EMA trend filter (bars)
    leverage: float = 5.0
    risk_frac: float = 0.40  # fraction of equity as initial margin per position
    atr_len: int = 24
    atr_stop: float = 3.0    # ATR trailing stop multiplier; 0 disables


def donchian(values, length):
    """Rolling max/min shifted by 1 bar (prior bars only, no lookahead)."""
    hi = [None] * len(values)
    lo = [None] * len(values)
    for i in range(length, len(values)):
        window = values[i - length:i]  # excludes bar i
        hi[i] = max(window)
        lo[i] = min(window)
    return hi, lo


def atr(bars, length):
    trs = []
    for i in range(1, len(bars)):
        h, l, pc = bars[i]["h"], bars[i]["l"], bars[i - 1]["c"]
        trs.append(max(h - l, abs(h - pc), abs(l - pc)))
    out = [None]
    e = trs[0]
    out.append(e)
    k = 1 / length
    for tr in trs[1:]:
        e = tr * k + e * (1 - k)
        out.append(e)
    return out


@dataclass
class Position:
    coin: str
    side: int           # +1 long, -1 short
    entry_price: float
    size: float         # coin units
    margin: float       # isolated margin in USDC
    leverage: float
    entry_t: int
    trail_stop: float = 0.0
    best: float = 0.0   # best price since entry (for trailing)


def simulate(coins_data, funding, params, start_idx_map=None, initial_equity=100.0,
             start_ms=None, end_ms=None, collect_trades=True):
    """Portfolio event loop across coins sharing one equity pool.

    coins_data: {coin: bars}; all series aligned by timestamp (missing bars skipped per coin).
    Returns dict with equity curve, trades, stats.
    """
    equity = initial_equity
    positions = {}
    committed_margin = 0.0
    trades = []
    equity_curve = []
    liquidations = 0
    funding_paid_total = 0.0
    fees_total = 0.0

    # unified timeline
    all_ts = sorted({b["t"] for bars in coins_data.values() for b in bars})
    if start_ms is not None:
        all_ts = [t for t in all_ts if t >= start_ms]
    if end_ms is not None:
        all_ts = [t for t in all_ts if t <= end_ms]
    idx = {coin: {b["t"]: i for i, b in enumerate(bars)} for coin, bars in coins_data.items()}

    # precompute indicators per coin
    ind = {}
    for coin, bars in coins_data.items():
        closes = [b["c"] for b in bars]
        highs = [b["h"] for b in bars]
        lows = [b["l"] for b in bars]
        ehi, elo = donchian(highs, params.entry_len)
        xhi, xlo = donchian(lows, params.exit_len)
        tr = ema(closes, params.trend_len)
        a = atr(bars, params.atr_len)
        ind[coin] = {"ehi": ehi, "elo": elo, "xhi": xhi, "xlo": xlo, "trend": tr, "atr": a}

    liq_count = 0
    for t in all_ts:
        # 1) funding at hour boundary for open positions (charged on notional)
        for coin, pos in list(positions.items()):
            rate = funding.get(coin, {}).get(t)
            if rate is None:
                continue
            bars = coins_data[coin]
            i = idx[coin].get(t)
            if i is None:
                continue
            notional = pos.size * bars[i]["o"]
            pay = notional * rate * pos.side  # long pays positive rate
            equity -= pay
            pos.margin -= pay
            funding_paid_total += pay

        # 2) process each coin
        for coin, bars in coins_data.items():
            i = idx[coin].get(t)
            if i is None or i < max(params.entry_len, params.trend_len) + 1:
                continue
            bar = bars[i]
            d = ind[coin]
            if d["ehi"][i] is None or d["xlo"][i] is None:
                continue

            pos = positions.get(coin)

            # --- exits & liquidation evaluated inside bar using high/low ---
            if pos is not None:
                mmr = MMR_FACTOR / pos.leverage
                liq_move = (1 / pos.leverage) - mmr  # adverse fraction of entry that wipes to maintenance
                exit_price = None
                reason = None

                if pos.side == 1:
                    liq_price = pos.entry_price * (1 - liq_move)
                    stop = d["xlo"][i]
                    if params.atr_stop and pos.trail_stop:
                        stop = max(stop, pos.trail_stop)
                    # worst case ordering: liquidation before stop (conservative)
                    if bar["l"] <= liq_price:
                        exit_price = liq_price * (1 - SLIPPAGE)
                        reason = "liquidation"
                    elif stop and bar["l"] <= stop:
                        exit_price = stop * (1 - SLIPPAGE)
                        reason = "stop"
                else:
                    liq_price = pos.entry_price * (1 + liq_move)
                    stop = d["xhi"][i]
                    if params.atr_stop and pos.trail_stop:
                        stop = min(stop, pos.trail_stop)
                    if bar["h"] >= liq_price:
                        exit_price = liq_price * (1 + SLIPPAGE)
                        reason = "liquidation"
                    elif stop and bar["h"] >= stop:
                        exit_price = stop * (1 + SLIPPAGE)
                        reason = "stop"

                # trend invalidation exit at bar close (next bar open handled by filling at close+slip)
                if exit_price is None:
                    if pos.side == 1 and bar["c"] < d["trend"][i] and pos.entry_price < d["trend"][i]:
                        pass  # no extra exit; keep simple
                if exit_price is not None:
                    gross = (exit_price - pos.entry_price) * pos.size * pos.side
                    fee = abs(pos.size * exit_price) * TAKER_FEE
                    fees_total += fee
                    if reason == "liquidation":
                        # isolated: lose entire remaining margin, equity can't go below loss of margin
                        loss = pos.margin
                        equity -= loss
                        ret = -pos.margin
                        liquidations += 1
                    else:
                        pnl = gross - fee
                        equity += gross - fee  # margin was never subtracted from equity at entry
                        ret = pnl
                    trades.append({"coin": coin, "side": pos.side, "entry_t": pos.entry_t,
                                   "exit_t": t, "entry": pos.entry_price, "exit": exit_price,
                                   "size": pos.size, "pnl": ret, "reason": reason,
                                   "equity": equity})
                    committed_margin -= pos.margin
                    del positions[coin]
                    if equity <= 0:
                        equity = 0
                        break
                    continue

                # trailing stop update
                if params.atr_stop and pos is not None and coin in positions:
                    a = d["atr"][i]
                    if a:
                        if pos.side == 1:
                            pos.best = max(pos.best, bar["h"])
                            pos.trail_stop = max(pos.trail_stop, pos.best - params.atr_stop * a)
                        else:
                            pos.best = min(pos.best, bar["l"]) if pos.best else bar["l"]
                            pos.trail_stop = min(pos.trail_stop, pos.best + params.atr_stop * a) if pos.trail_stop else pos.best + params.atr_stop * a

            # --- entries at this bar's open when prior bar broke out ---
            if pos is None and equity > 0 and coin not in positions:
                pi = i - 1
                if pi >= 0 and d["ehi"][pi] is not None:
                    pc = bars[pi]["c"]
                    trend = d["trend"][pi]
                    side = 0
                    if pc > d["ehi"][pi] and pc > trend:
                        side = 1
                    elif pc < d["elo"][pi] and pc < trend:
                        side = -1
                    if side:
                        margin = equity * params.risk_frac
                        if margin < 5:  # below min sensible ticket on $100 account
                            continue
                        if committed_margin + margin > equity * 0.95:
                            continue  # margin is real collateral; don't overcommit
                        committed_margin += margin
                        fill = bar["o"] * (1 + SLIPPAGE * side)
                        notional = margin * params.leverage
                        size = notional / fill
                        fee = notional * TAKER_FEE
                        fees_total += fee
                        equity -= fee  # only fee hits equity now; margin stays inside equity accounting
                        positions[coin] = Position(coin=coin, side=side, entry_price=fill,
                                                   size=size, margin=margin, leverage=params.leverage,
                                                   entry_t=t,
                                                   best=fill, trail_stop=0.0)
        if equity <= 0:
            equity_curve.append((t, 0.0))
            break
        # mark-to-market equity curve
        mtm = equity
        for coin, pos in positions.items():
            i = idx[coin].get(t)
            if i is not None:
                mtm += (coins_data[coin][i]["c"] - pos.entry_price) * pos.size * pos.side
        equity_curve.append((t, mtm))

    # close remaining positions at final close
    final_t = all_ts[-1] if all_ts else 0
    for coin, pos in list(positions.items()):
        committed_margin -= pos.margin
        bars = coins_data[coin]
        px = bars[-1]["c"]
        gross = (px - pos.entry_price) * pos.size * pos.side
        fee = abs(pos.size * px) * TAKER_FEE
        equity += gross - fee
        trades.append({"coin": coin, "side": pos.side, "entry_t": pos.entry_t, "exit_t": final_t,
                       "entry": pos.entry_price, "exit": px, "size": pos.size,
                       "pnl": gross - fee, "reason": "end", "equity": equity})

    rets = [tr["pnl"] for tr in trades]
    wins = [r for r in rets if r > 0]
    final_eq = equity_curve[-1][1] if equity_curve else initial_equity
    peak = initial_equity
    maxdd = 0.0
    for _, eq in equity_curve:
        peak = max(peak, eq)
        if peak > 0:
            maxdd = max(maxdd, (peak - eq) / peak)
    return {
        "final_equity": final_eq,
        "equity_curve": equity_curve,
        "trades": trades if collect_trades else [],
        "n_trades": len(trades),
        "win_rate": len(wins) / len(rets) if rets else 0,
        "total_pnl": final_eq - initial_equity,
        "max_drawdown": maxdd,
        "liquidations": liquidations,
        "fees": fees_total,
        "funding_paid": funding_paid_total,
    }


def walk_forward(coins, param_grid, train_days=60, test_days=30, initial_equity=100.0):
    """Rolling walk-forward: optimize params on train window, evaluate on following test window."""
    coins_data = {c: load_candles(c) for c in coins}
    funding = {c: load_funding(c) for c in coins}
    all_t = sorted({b["t"] for bars in coins_data.values() for b in bars})
    t0, t1 = all_t[0], all_t[-1]
    day = 24 * HOUR_MS
    results = []
    cursor = t0
    while cursor + (train_days + test_days) * day <= t1:
        train_end = cursor + train_days * day
        test_end = train_end + test_days * day
        best = None
        for p in param_grid:
            r = simulate(coins_data, funding, p, start_ms=cursor, end_ms=train_end,
                         collect_trades=False)
            # require a minimum number of trades for statistical meaning
            score = r["total_pnl"] if r["n_trades"] >= 5 else -1e9
            if best is None or score > best[1]:
                best = (p, score, r)
        oos = simulate(coins_data, funding, best[0], start_ms=train_end, end_ms=test_end)
        results.append({
            "train_start": cursor, "train_end": train_end, "test_end": test_end,
            "params": vars(best[0]),
            "train_pnl": best[2]["total_pnl"], "train_trades": best[2]["n_trades"],
            "oos_pnl": oos["total_pnl"], "oos_trades": oos["n_trades"],
            "oos_win_rate": oos["win_rate"], "oos_maxdd": oos["max_drawdown"],
            "oos_liquidations": oos["liquidations"], "oos_fees": oos["fees"],
            "oos_funding": oos["funding_paid"],
        })
        cursor += test_days * day
    return results, coins_data, funding


def make_grid():
    grid = []
    for entry_len, exit_len, trend_len, lev, atr_stop in itertools.product(
            [20, 40], [10, 20], [96], [5.0], [3.0]):
        grid.append(Params(entry_len=entry_len, exit_len=exit_len, trend_len=trend_len,
                           leverage=lev, atr_stop=atr_stop))
    return grid


if __name__ == "__main__":
    import sys
    coins = ["BTC", "ETH", "SOL", "HYPE", "DOGE", "XRP"]
    print("running walk-forward (this takes a few minutes)...")
    grid = make_grid()
    res, coins_data, funding = walk_forward(coins, grid)
    os.makedirs(RESULTS_DIR, exist_ok=True)
    with open(os.path.join(RESULTS_DIR, "walkforward.json"), "w") as f:
        json.dump(res, f, indent=2)
    for r in res:
        import time as _t
        print(f"train {_t.strftime('%m-%d', _t.gmtime(r['train_start']/1000))}–{_t.strftime('%m-%d', _t.gmtime(r['train_end']/1000))} "
              f"params={r['params']} train_pnl={r['train_pnl']:.1f} | OOS pnl={r['oos_pnl']:.2f} "
              f"trades={r['oos_trades']} win={r['oos_win_rate']:.0%} dd={r['oos_maxdd']:.0%} liq={r['oos_liquidations']}")
    total_oos = sum(r["oos_pnl"] for r in res)
    print(f"\nTOTAL OOS PnL sum across {len(res)} windows (non-compounded, per-window $100): ${total_oos:.2f}")
