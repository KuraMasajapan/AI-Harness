"""Download and load reproducible public Hyperliquid hourly snapshots."""

import argparse
import hashlib
import json
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import numpy as np
import pandas as pd


API = "https://api.hyperliquid.xyz/info"
HOUR = 3_600_000
COINS = ["BTC", "ETH", "SOL", "HYPE", "DOGE", "XRP", "AVAX", "LINK"]
ROOT = Path(__file__).resolve().parents[1]
GZIP = {"method": "gzip", "compresslevel": 5, "mtime": 0}


def info(**payload):
    req = Request(API, json.dumps(payload).encode(), {"Content-Type": "application/json"})
    for attempt in range(4):
        try:
            with urlopen(req, timeout=25) as response:
                return json.load(response)
        except (URLError, TimeoutError) as error:
            if attempt == 3 or isinstance(error, HTTPError) and error.code not in (429, 500, 502, 503, 504):
                raise
            time.sleep(2 ** attempt)


def digest(path):
    checksum = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            checksum.update(block)
    return checksum.hexdigest()


def download(out, end, hours):
    if not 0 < hours < 5000 or end % HOUR or end > int(time.time() * 1000) // HOUR * HOUR:
        raise ValueError("Use an aligned completed UTC boundary and 1–4999 hours.")
    start = end - hours * HOUR
    meta = {row["name"]: row for row in info(type="meta")["universe"]}
    candles, funding = [], []
    for coin in COINS:
        bars = info(type="candleSnapshot", req=dict(coin=coin, interval="1h", startTime=start, endTime=end - 1))
        candles.extend(row for row in bars if start <= row["t"] < end and row["T"] < end)
        # Smaller requests avoid silently truncating at the funding response cap.
        before = len(funding)
        for lo in range(start, end, 480 * HOUR):
            hi = min(end, lo + 480 * HOUR)
            rows = info(type="fundingHistory", coin=coin, startTime=lo, endTime=hi - 1)
            funding.extend(row for row in rows if lo <= row["time"] < hi)
        print(f"{coin}: {len(bars)} returned candles, {len(funding) - before} matched funding events", flush=True)
    bars = pd.DataFrame(candles).sort_values(["t", "s"])
    rates = pd.DataFrame(funding).sort_values(["time", "coin"])
    rates["t"] = rates["time"] // HOUR * HOUR
    files = {"candles_1h.csv.gz": bars, "funding_1h.csv.gz": rates}
    manifest = {
        "source": API, "start_ms": start, "end_ms_exclusive": end, "hours": hours,
        "assets": {c: {"max_leverage_at_capture": meta[c]["maxLeverage"],
                       "margin_table_id_at_capture": meta[c].get("marginTableId")} for c in COINS},
    }
    validate(bars, rates, manifest)
    out.mkdir(parents=True, exist_ok=True)
    for name, df in files.items():
        df.to_csv(out / name, index=False, compression=GZIP)
    manifest["files"] = {name: {"rows": len(df), "sha256": digest(out / name)} for name, df in files.items()}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


def validate(bars, rates, manifest):
    grid = pd.MultiIndex.from_product(
        [range(manifest["start_ms"], manifest["end_ms_exclusive"], HOUR), sorted(manifest["assets"])],
        names=["t", "coin"],
    )
    for frame, coin_col in [(bars, "s"), (rates, "coin")]:
        actual = frame.rename(columns={coin_col: "coin"}).set_index(["t", "coin"]).sort_index().index
        if not actual.equals(grid):
            raise ValueError(f"Unexpected, missing or duplicate {coin_col} asset-hour observations")
    # API sends string prices; check the same numeric invariants for download and reload.
    p = bars[["o", "h", "l", "c", "v"]].astype(float)
    f = rates[["fundingRate", "premium"]].astype(float)
    if (not np.isfinite(p).all().all() or not np.isfinite(f).all().all()
            or (p[["o", "h", "l", "c"]] <= 0).any().any() or (p["v"] < 0).any()
            or (p["h"] < p[["o", "l", "c"]].max(axis=1)).any()
            or (p["l"] > p[["o", "h", "c"]].min(axis=1)).any()
            or (bars["T"] != bars["t"] + HOUR - 1).any()
            or (rates["time"] // HOUR * HOUR != rates["t"]).any()):
        raise ValueError("Malformed OHLCV or funding event")


def load(directory):
    manifest = json.loads((directory / "manifest.json").read_text())
    frames = {}
    for name, spec in manifest["files"].items():
        path = directory / name
        if digest(path) != spec["sha256"]:
            raise ValueError(f"Snapshot hash mismatch: {name}")
        frames[name] = pd.read_csv(path)
    bars, rates = frames["candles_1h.csv.gz"], frames["funding_1h.csv.gz"]
    validate(bars, rates, manifest)
    columns = list(manifest["assets"])
    market = {k: bars.pivot(index="t", columns="s", values=k)[columns] for k in "ohlcv"}
    market["funding"] = rates.pivot(index="t", columns="coin", values="fundingRate")[columns]
    # If a funding record is not already known at the intended entry open, do not signal on it.
    raw_time = rates.pivot(index="t", columns="coin", values="time")[columns]
    market["funding_known"] = market["funding"].shift(1).where(raw_time.shift(1).lt(raw_time.index, axis=0))
    return manifest, market


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "data")
    parser.add_argument("--end", required=True, help="Exclusive UTC cutoff, e.g. 2026-12-16T15:00:00Z")
    parser.add_argument("--hours", type=int, default=4800)
    args = parser.parse_args()
    if (args.out / "manifest.json").exists():
        parser.error("Refusing to overwrite an existing snapshot; use a new --out directory.")
    end = pd.Timestamp(args.end)
    if end.tzinfo is None:
        parser.error("--end must specify a timezone.")
    download(args.out, end.value // 1_000_000, args.hours)


if __name__ == "__main__":
    main()
