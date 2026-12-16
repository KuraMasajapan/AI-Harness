"""24h live-observation paper copy trader. PAPER ONLY; no signing or order endpoint.

Polls public Hyperliquid positions, applies a configurable copy delay, and
simulates fills with slippage + taker fee. CSV is append-only audit output.
"""
import argparse
import csv
import json
import os
import time
from datetime import datetime, timezone

from hl_api import all_mids, clearinghouse_state

DEFAULT_BANKROLL = 100.0


def positions(state):
    out = {}
    for item in state.get("assetPositions", []):
        p = item.get("position", item)
        coin = p.get("coin")
        size = float(p.get("szi", 0))
        if coin and size:
            out[coin] = {"size": size, "entry": float(p.get("entryPx") or 0)}
    return out


def run(addresses, out, hours=24, interval=60, delay=5, bankroll=DEFAULT_BANKROLL,
        slippage_bps=5, fee_bps=3.5):
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    exists = os.path.exists(out) and os.path.getsize(out) > 0
    fields = ["timestamp", "source", "coin", "side", "source_size", "paper_size",
              "source_entry", "mark", "notional", "slippage", "fee", "cash",
              "equity", "event"]
    cash = bankroll
    previous = {}
    started = time.time()
    pending = []
    with open(out, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        if not exists:
            writer.writeheader()
        while time.time() - started < hours * 3600:
            now = datetime.now(timezone.utc).isoformat()
            mids = {k: float(v) for k, v in all_mids().items()}
            current = {}
            for address in addresses:
                try:
                    current[address] = positions(clearinghouse_state(address))
                except Exception as exc:
                    writer.writerow({"timestamp": now, "event": f"poll_error:{address}:{exc}"})
                    continue
            # Snapshot transitions become delayed copy events.
            for address, pos in current.items():
                for coin, p in pos.items():
                    key = (address, coin)
                    if previous.get(key) != p["size"]:
                        pending.append((time.time() + delay, address, coin, p, previous.get(key, 0)))
                    previous[key] = p["size"]
            still_pending = []
            for due, address, coin, p, old_size in pending:
                if due > time.time():
                    still_pending.append((due, address, coin, p, old_size)); continue
                mark = mids.get(coin, p["entry"])
                delta = p["size"] - old_size
                notional = abs(delta * mark) * (bankroll / max(1.0, bankroll))
                slip = notional * slippage_bps / 10000
                fee = notional * fee_bps / 10000
                cash -= slip + fee
                writer.writerow({"timestamp": now, "source": address, "coin": coin,
                    "side": "buy" if delta > 0 else "sell", "source_size": p["size"],
                    "paper_size": delta, "source_entry": p["entry"], "mark": mark,
                    "notional": round(notional, 8), "slippage": round(slip, 8),
                    "fee": round(fee, 8), "cash": round(cash, 8), "equity": round(cash, 8),
                    "event": "copy_fill"})
                f.flush()
            pending = still_pending
            time.sleep(interval)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("addresses", nargs="+", help="Hyperliquid addresses to observe")
    ap.add_argument("--out", default="data/paper_copy.csv")
    ap.add_argument("--hours", type=float, default=24)
    ap.add_argument("--interval", type=int, default=60)
    ap.add_argument("--delay", type=int, default=5)
    ap.add_argument("--bankroll", type=float, default=100)
    ap.add_argument("--slippage-bps", type=float, default=5)
    ap.add_argument("--fee-bps", type=float, default=3.5)
    args = ap.parse_args()
    run(args.addresses, args.out, args.hours, args.interval, args.delay, args.bankroll,
        args.slippage_bps, args.fee_bps)


if __name__ == "__main__":
    main()
