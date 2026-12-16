"""Hyperliquid public market-data downloader.

Uses only the public `/info` endpoint. Candle and funding responses are paginated by
advancing the start time because the API caps each response (funding observations in
particular are capped at 500 rows).
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

import pandas as pd
import requests

API_URL = "https://api.hyperliquid.xyz/info"
HOUR_MS = 3_600_000
DAY_MS = 86_400_000


def post_info(payload: dict[str, Any], retries: int = 4, timeout: int = 25) -> Any:
    last_error: Exception | None = None
    for attempt in range(retries):
        try:
            response = requests.post(API_URL, json=payload, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except Exception as exc:  # requests exposes several transient subclasses
            last_error = exc
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Hyperliquid API failed after {retries} attempts: {last_error}")


def meta() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    data = post_info({"type": "metaAndAssetCtxs"})
    return data[0]["universe"], data[1]


def download_candles(coin: str, start_ms: int, end_ms: int, interval: str = "1h") -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    cursor = start_ms
    step = HOUR_MS if interval == "1h" else DAY_MS
    while cursor < end_ms:
        chunk_end = min(end_ms, cursor + step * 4999)
        data = post_info({
            "type": "candleSnapshot",
            "req": {"coin": coin, "interval": interval, "startTime": cursor, "endTime": chunk_end},
        })
        if not data:
            break
        rows.extend(data)
        last_t = max(int(x["t"]) for x in data)
        next_cursor = last_t + step
        if next_cursor <= cursor or len(data) < 2:
            break
        cursor = next_cursor
        time.sleep(0.08)
    frame = pd.DataFrame(rows)
    if frame.empty:
        return frame
    frame = frame.drop_duplicates("t").sort_values("t")
    for col in ["o", "h", "l", "c", "v"]:
        frame[col] = pd.to_numeric(frame[col], errors="coerce")
    frame["n"] = pd.to_numeric(frame["n"], errors="coerce")
    frame["timestamp"] = pd.to_datetime(frame["t"], unit="ms", utc=True)
    return frame[["timestamp", "t", "s", "i", "o", "h", "l", "c", "v", "n"]]


def download_funding(coin: str, start_ms: int, end_ms: int) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    cursor = start_ms
    while cursor < end_ms:
        data = post_info({"type": "fundingHistory", "coin": coin, "startTime": cursor, "endTime": end_ms})
        if not data:
            break
        rows.extend(data)
        last_time = max(int(x["time"]) for x in data)
        next_cursor = last_time + 1
        if next_cursor <= cursor or len(data) < 2:
            break
        cursor = next_cursor
        time.sleep(0.08)
    frame = pd.DataFrame(rows)
    if frame.empty:
        return frame
    frame = frame.drop_duplicates("time").sort_values("time")
    frame["fundingRate"] = pd.to_numeric(frame["fundingRate"], errors="coerce")
    frame["premium"] = pd.to_numeric(frame["premium"], errors="coerce")
    frame["timestamp"] = pd.to_datetime(frame["time"], unit="ms", utc=True)
    return frame[["timestamp", "time", "coin", "fundingRate", "premium"]]


def save_history(coins: list[str], out_dir: Path, months: float = 12.0, end_ms: int | None = None) -> dict[str, str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    end_ms = end_ms or int(time.time() * 1000)
    # Align to the previous completed hour so the newest candle is closed.
    end_ms = (end_ms // HOUR_MS) * HOUR_MS
    start_ms = end_ms - int(months * 30.44 * DAY_MS)
    outputs: dict[str, str] = {}
    manifest: dict[str, Any] = {"downloaded_at": pd.Timestamp.utcnow().isoformat(), "start_ms": start_ms, "end_ms": end_ms, "coins": {}}
    for coin in coins:
        candles = download_candles(coin, start_ms, end_ms)
        # candleSnapshot includes the still-open candle when endTime is the
        # current hour boundary; keep only completed candles. Funding events
        # are stamped just after the close boundary, so request one hour past
        # the final completed candle to include its realized funding rate.
        candles = candles[candles["t"] < end_ms].copy()
        funding = download_funding(coin, start_ms, end_ms + HOUR_MS)
        candle_path = out_dir / f"{coin.lower()}_candles_1h.csv"
        funding_path = out_dir / f"{coin.lower()}_funding_1h.csv"
        candles.to_csv(candle_path, index=False)
        funding.to_csv(funding_path, index=False)
        outputs[coin] = str(candle_path)
        manifest["coins"][coin] = {
            "candle_rows": int(len(candles)),
            "funding_rows": int(len(funding)),
            "candles": candle_path.name,
            "funding": funding_path.name,
        }
        print(f"{coin}: {len(candles)} candles, {len(funding)} funding rows -> {out_dir}")
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2))
    return outputs


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--coins", default="BTC,ETH,SOL")
    parser.add_argument("--months", type=float, default=12)
    parser.add_argument("--out", default="data")
    args = parser.parse_args()
    save_history([x.strip().upper() for x in args.coins.split(",") if x.strip()], Path(args.out), args.months)


if __name__ == "__main__":
    main()
