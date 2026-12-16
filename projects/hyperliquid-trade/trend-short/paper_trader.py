"""Live paper trader for the trend/breakdown strategy on Hyperliquid perps.

- Polls the public Hyperliquid info API for 1h candles each hour.
- Reproduces the exact signal logic of the backtest (Donchian breakout + EMA trend
  filter, Donchian/ATR trailing exit, isolated-leverage liquidation check).
- No real orders are ever sent; fills are simulated at observed prices with the
  same fee/slippage model as the backtest.
- Writes an append-only CSV audit log of every decision, fill, funding charge
  and liquidation, plus a JSON state snapshot per cycle.

Usage:
  python3 paper_trader.py --once          # single evaluation cycle, then exit
  python3 paper_trader.py --smoke         # 3 rapid cycles, verifies audit output
  python3 paper_trader.py                 # run forever, evaluating once per hour
"""
import argparse
import csv
import json
import os
import time
import urllib.request
from datetime import datetime, timezone

from backtest import Params, donchian, ema, atr, TAKER_FEE, SLIPPAGE, MMR_FACTOR

API = "https://api.hyperliquid.xyz/info"
HERE = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(HERE, "paper")
STATE_FILE = os.path.join(LOG_DIR, "state.json")
AUDIT_CSV = os.path.join(LOG_DIR, "audit.csv")

COINS = ["BTC", "ETH", "SOL", "HYPE", "DOGE", "XRP"]
INITIAL_EQUITY = 100.0
HOUR_MS = 3600_000

PARAMS = Params()  # defaults; copy optimized values here before live use


def post(payload):
    body = json.dumps(payload).encode()
    req = urllib.request.Request(API, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def live_candles(coin, n=200):
    end = int(time.time() * 1000)
    start = end - n * HOUR_MS
    batch = post({"type": "candleSnapshot", "req": {
        "coin": coin, "interval": "1h", "startTime": start, "endTime": end}})
    bars = sorted(batch, key=lambda c: c["t"])
    return [{"t": int(c["t"]), "o": float(c["o"]), "h": float(c["h"]),
             "l": float(c["l"]), "c": float(c["c"]), "v": float(c["v"])} for c in bars]


def live_funding_rate(coin):
    try:
        ctx = post({"type": "metaAndAssetCtxs"})
        meta, ctxs = ctx[0], ctx[1]
        for i, u in enumerate(meta["universe"]):
            if u["name"] == coin:
                return float(ctxs[i].get("funding", 0.0))
    except Exception:
        pass
    return 0.0


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            return json.load(f)
    return {"equity": INITIAL_EQUITY, "positions": {}, "started": datetime.now(timezone.utc).isoformat()}


def save_state(state):
    tmp = STATE_FILE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=2)
    os.replace(tmp, STATE_FILE)


def audit(row):
    new = not os.path.exists(AUDIT_CSV)
    keys = ["ts", "event", "coin", "side", "price", "size", "notional", "fee",
            "funding", "pnl", "equity", "reason", "detail"]
    with open(AUDIT_CSV, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in keys})


def evaluate(state, smoke_prices=None):
    """One evaluation cycle. Returns list of audit events."""
    now_ms = int(time.time() * 1000)
    events = []
    for coin in COINS:
        try:
            bars = live_candles(coin)
        except Exception as e:
            events.append({"ts": now_ms, "event": "error", "coin": coin, "detail": str(e)})
            continue
        if len(bars) < max(PARAMS.entry_len, PARAMS.trend_len) + 2:
            continue
        highs = [b["h"] for b in bars]
        lows = [b["l"] for b in bars]
        closes = [b["c"] for b in bars]
        ehi, elo = donchian(highs, PARAMS.entry_len)
        xhi, xlo = donchian(lows, PARAMS.exit_len)
        trend = ema(closes, PARAMS.trend_len)
        atrs = atr(bars, PARAMS.atr_len)
        i = len(bars) - 1
        pi = i - 1  # last completed bar
        cur = bars[i]  # forming bar: use its latest price as proxy for mark
        pos = state["positions"].get(coin)

        # funding charge (hourly, on notional)
        fr = live_funding_rate(coin)
        if pos is not None and fr:
            notional = pos["size"] * cur["c"]
            pay = notional * fr * pos["side"]
            state["equity"] -= pay
            pos["margin"] -= pay
            events.append({"ts": now_ms, "event": "funding", "coin": coin,
                           "funding": round(-pay, 6), "equity": round(state["equity"], 4),
                           "detail": f"rate={fr}"})

        if pos is not None:
            mmr = MMR_FACTOR / pos["leverage"]
            liq_move = (1 / pos["leverage"]) - mmr
            side = pos["side"]
            liq_price = pos["entry"] * (1 - liq_move * side)
            exit_price = reason = None
            stop = None
            if side == 1:
                stop = xlo[pi]
                if pos.get("trail_stop"):
                    stop = max(stop, pos["trail_stop"])
                if cur["l"] <= liq_price:
                    exit_price, reason = liq_price, "liquidation"
                elif stop and cur["l"] <= stop:
                    exit_price, reason = stop, "stop"
            else:
                stop = xhi[pi]
                if pos.get("trail_stop"):
                    stop = min(stop, pos["trail_stop"])
                if cur["h"] >= liq_price:
                    exit_price, reason = liq_price, "liquidation"
                elif stop and cur["h"] >= stop:
                    exit_price, reason = stop, "stop"

            if exit_price:
                exit_price *= (1 - SLIPPAGE * side)
                if reason == "liquidation":
                    state["equity"] -= pos["margin"]
                    pnl = -pos["margin"]
                    fee = 0.0
                else:
                    gross = (exit_price - pos["entry"]) * pos["size"] * side
                    fee = abs(pos["size"] * exit_price) * TAKER_FEE
                    pnl = gross - fee
                    state["equity"] += pnl
                events.append({"ts": now_ms, "event": "exit", "coin": coin, "side": side,
                               "price": round(exit_price, 6), "size": pos["size"],
                               "fee": round(fee, 6), "pnl": round(pnl, 4),
                               "equity": round(state["equity"], 4), "reason": reason})
                del state["positions"][coin]
            else:
                # update trailing stop
                a = atrs[pi]
                if PARAMS.atr_stop and a:
                    if side == 1:
                        pos["best"] = max(pos.get("best", pos["entry"]), cur["h"])
                        trail = pos["best"] - PARAMS.atr_stop * a
                        pos["trail_stop"] = max(pos.get("trail_stop", 0), trail)
                    else:
                        pos["best"] = min(pos.get("best", pos["entry"]), cur["l"])
                        trail = pos["best"] + PARAMS.atr_stop * a
                        prev = pos.get("trail_stop")
                        pos["trail_stop"] = min(prev, trail) if prev else trail
                events.append({"ts": now_ms, "event": "hold", "coin": coin, "side": side,
                               "price": cur["c"], "equity": round(state["equity"], 4),
                               "detail": f"trail={pos.get('trail_stop')}"})
            continue

        # entry check on last completed bar
        if ehi[pi] is not None and elo[pi] is not None:
            pc, tr = closes[pi], trend[pi]
            side = 0
            if pc > ehi[pi] and pc > tr:
                side = 1
            elif pc < elo[pi] and pc < tr:
                side = -1
            committed = sum(p["margin"] for p in state["positions"].values())
            if side and state["equity"] > 5 and committed + state["equity"] * PARAMS.risk_frac <= state["equity"] * 0.95:
                margin = state["equity"] * PARAMS.risk_frac
                fill = cur["c"] * (1 + SLIPPAGE * side)
                notional = margin * PARAMS.leverage
                size = notional / fill
                fee = notional * TAKER_FEE
                state["equity"] -= fee
                state["positions"][coin] = {
                    "side": side, "entry": fill, "size": size, "margin": margin,
                    "leverage": PARAMS.leverage, "entry_t": now_ms, "best": fill,
                    "trail_stop": 0.0}
                events.append({"ts": now_ms, "event": "entry", "coin": coin, "side": side,
                               "price": round(fill, 6), "size": round(size, 8),
                               "notional": round(notional, 2), "fee": round(fee, 6),
                               "equity": round(state["equity"], 4)})
            else:
                events.append({"ts": now_ms, "event": "flat", "coin": coin,
                               "price": cur["c"], "equity": round(state["equity"], 4)})
    return events


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    os.makedirs(LOG_DIR, exist_ok=True)
    state = load_state()
    print(f"equity: ${state['equity']:.2f}  open positions: {list(state['positions'])}")

    if args.smoke:
        state = {"equity": INITIAL_EQUITY, "positions": {},
                 "started": datetime.now(timezone.utc).isoformat()}
        for cycle in range(3):
            events = evaluate(state)
            for e in events:
                audit(e)
            save_state(state)
            n_entries = sum(1 for e in events if e["event"] == "entry")
            print(f"smoke cycle {cycle + 1}/3: {len(events)} events, {n_entries} entries")
            time.sleep(1)
        assert os.path.exists(AUDIT_CSV) and os.path.getsize(AUDIT_CSV) > 100
        with open(AUDIT_CSV) as f:
            lines = f.readlines()
        print(f"smoke test OK: audit.csv has {len(lines) - 1} rows")
        return

    if args.once:
        events = evaluate(state)
        for e in events:
            audit(e)
        save_state(state)
        print(f"{len(events)} events logged")
        return

    while True:
        now = time.time()
        events = evaluate(state)
        for e in events:
            audit(e)
        save_state(state)
        print(f"[{datetime.now(timezone.utc).isoformat()}] {len(events)} events, equity ${state['equity']:.2f}")
        # sleep until top of next hour
        time.sleep(3600 - (time.time() % 3600) + 5)


if __name__ == "__main__":
    main()
