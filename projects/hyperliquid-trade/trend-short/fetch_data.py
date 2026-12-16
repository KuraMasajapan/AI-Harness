"""Fetch Hyperliquid perp 1h candles + hourly funding history into CSV.

Public API, no auth. Reproducible: fixed end time or 'now'; row counts logged.
"""
import json
import time
import urllib.request
import csv
import os
import sys

API = "https://api.hyperliquid.xyz/info"
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

COINS = ["BTC", "ETH", "SOL", "HYPE", "DOGE", "XRP"]
INTERVAL = "1h"
MONTHS = 10  # 6-12 month window


def post(payload, retries=4):
    body = json.dumps(payload).encode()
    for attempt in range(retries):
        try:
            req = urllib.request.Request(API, data=body, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read())
        except Exception as e:
            if attempt == retries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def fetch_candles(coin, start_ms, end_ms):
    """Hyperliquid returns max 5000 candles per call; page by time."""
    # API caps at 5000 candles per call and returns the latest ones in range;
    # page backwards in time
    out = []
    end_cursor = end_ms
    while end_cursor > start_ms:
        batch = post({"type": "candleSnapshot", "req": {
            "coin": coin, "interval": INTERVAL, "startTime": start_ms, "endTime": end_cursor}})
        if not batch:
            break
        out.extend(batch)
        earliest = min(c["t"] for c in batch)
        if earliest <= start_ms or len(batch) < 2:
            break
        end_cursor = earliest - 1
        if len(batch) < 5000:
            break
        time.sleep(0.3)
    # dedupe by open time
    seen = {}
    for c in out:
        seen[c["t"]] = c
    return [seen[k] for k in sorted(seen)]


def fetch_funding(coin, start_ms, end_ms):
    out = []
    cursor = start_ms
    while cursor < end_ms:
        batch = post({"type": "fundingHistory", "coin": coin, "startTime": cursor, "endTime": end_ms})
        if not batch:
            break
        out.extend(batch)
        last_t = batch[-1]["time"]
        if len(batch) < 2 or last_t <= cursor:
            break
        cursor = last_t + 1
        if len(batch) < 500:
            break
        time.sleep(0.3)
    seen = {}
    for f in out:
        seen[f["time"]] = f
    return [seen[k] for k in sorted(seen)]


def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    end_ms = int(time.time() * 1000) // 3600000 * 3600000  # truncate to hour
    start_ms = end_ms - MONTHS * 31 * 24 * 3600 * 1000
    print(f"window: {time.strftime('%Y-%m-%d', time.gmtime(start_ms/1000))} .. {time.strftime('%Y-%m-%d', time.gmtime(end_ms/1000))}")
    for coin in COINS:
        candles = fetch_candles(coin, start_ms, end_ms)
        path = os.path.join(DATA_DIR, f"{coin}_1h.csv")
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["t", "o", "h", "l", "c", "v"])
            for c in candles:
                w.writerow([c["t"], c["o"], c["h"], c["l"], c["c"], c["v"]])
        print(f"{coin}: {len(candles)} candles -> {path}")
        funding = fetch_funding(coin, start_ms, end_ms)
        fpath = os.path.join(DATA_DIR, f"{coin}_funding.csv")
        with open(fpath, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["time", "fundingRate", "premium"])
            for x in funding:
                w.writerow([x["time"], x["fundingRate"], x.get("premium", "")])
        print(f"{coin}: {len(funding)} funding rows -> {fpath}")
        time.sleep(0.5)


if __name__ == "__main__":
    main()
