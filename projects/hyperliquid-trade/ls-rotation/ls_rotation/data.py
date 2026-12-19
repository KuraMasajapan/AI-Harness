"""Download and load reproducible Hyperliquid hourly research datasets."""
from __future__ import annotations

import argparse
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import pandas as pd

from .hl_client import HyperliquidPublicClient

HOUR_MS = 3_600_000
DAY_MS = 86_400_000


def select_universe(client: HyperliquidPublicClient, top_n: int) -> tuple[list[str], pd.DataFrame]:
    universe, contexts = client.meta_and_asset_contexts()
    rows = []
    for asset, ctx in zip(universe, contexts):
        if asset.get("isDelisted"):
            continue
        rows.append(
            {
                "coin": asset["name"],
                "max_leverage": float(asset.get("maxLeverage", 1)),
                "sz_decimals": int(asset.get("szDecimals", 0)),
                "day_notional_volume": float(ctx.get("dayNtlVlm", 0) or 0),
                "open_interest": float(ctx.get("openInterest", 0) or 0),
                "mark_px": float(ctx.get("markPx", 0) or 0),
            }
        )
    meta = pd.DataFrame(rows).sort_values("day_notional_volume", ascending=False).head(top_n)
    return meta["coin"].tolist(), meta.reset_index(drop=True)


def download_dataset(out_dir: str | Path, days: int = 210, top_n: int = 24, workers: int = 4) -> Path:
    """Download candles and funding into ``out_dir`` and return its path.

    The fixed universe is selected from *current* liquidity. That is explicit
    survivorship/selection bias and is documented in the README rather than
    hidden. Candle history is complete for the downloaded symbols over the
    requested recent window.
    """
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    client = HyperliquidPublicClient()
    end_ms = int(time.time() * 1000) // HOUR_MS * HOUR_MS
    start_ms = end_ms - int(days) * DAY_MS
    coins, meta = select_universe(client, top_n)
    meta.to_csv(out / "universe.csv", index=False)

    def one_coin(coin: str) -> tuple[str, pd.DataFrame, pd.DataFrame]:
        # Cache one file per coin immediately. A rate-limit or network failure
        # therefore does not force successful coins to be downloaded again.
        cache = out / "raw"
        cache.mkdir(exist_ok=True)
        cpath = cache / f"{coin}_candles.csv.gz"
        fpath = cache / f"{coin}_funding.csv.gz"
        if cpath.exists() and fpath.exists():
            return coin, pd.read_csv(cpath), pd.read_csv(fpath)
        c = HyperliquidPublicClient(pause=0.08)
        candles = c.candles(coin, start_ms, end_ms - 1, "1h")
        funding = c.funding_history(coin, start_ms, end_ms)
        cdf = pd.DataFrame(candles)
        if not cdf.empty:
            cdf = cdf.rename(columns={"t": "timestamp", "o": "open", "h": "high", "l": "low", "c": "close", "v": "volume"})
            cdf = cdf[["timestamp", "s", "open", "high", "low", "close", "volume", "n"]]
        fdf = pd.DataFrame(funding)
        if not fdf.empty:
            fdf = fdf.rename(columns={"time": "funding_time"})
            fdf = fdf[["funding_time", "coin", "fundingRate", "premium"]]
        cdf.to_csv(cpath, index=False, compression="gzip")
        fdf.to_csv(fpath, index=False, compression="gzip")
        return coin, cdf, fdf

    candle_frames: list[pd.DataFrame] = []
    funding_frames: list[pd.DataFrame] = []
    failures: dict[str, str] = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(one_coin, coin): coin for coin in coins}
        for fut in as_completed(futures):
            coin = futures[fut]
            try:
                _, cdf, fdf = fut.result()
                candle_frames.append(cdf)
                funding_frames.append(fdf)
                print(f"downloaded {coin}: {len(cdf)} candles, {len(fdf)} funding rows")
            except Exception as exc:  # keep partial data inspectable, but fail loudly at end
                failures[coin] = repr(exc)
                print(f"failed {coin}: {exc}")
    if failures:
        raise RuntimeError(f"download failures: {failures}")

    candles = pd.concat(candle_frames, ignore_index=True)
    funding = pd.concat(funding_frames, ignore_index=True)
    candles.to_csv(out / "candles_1h.csv.gz", index=False, compression="gzip")
    funding.to_csv(out / "funding_1h.csv.gz", index=False, compression="gzip")
    manifest = pd.DataFrame(
        {
            "key": ["start_ms", "end_ms", "days", "top_n", "downloaded_at_unix", "coins"],
            "value": [start_ms, end_ms, days, top_n, int(time.time()), ",".join(coins)],
        }
    )
    manifest.to_csv(out / "manifest.csv", index=False)
    return out


def load_dataset(data_dir: str | Path) -> dict[str, pd.DataFrame]:
    """Load local CSVs into wide hourly frames keyed by open timestamp."""
    root = Path(data_dir)
    raw = pd.read_csv(root / "candles_1h.csv.gz")
    funding_raw = pd.read_csv(root / "funding_1h.csv.gz")
    meta = pd.read_csv(root / "universe.csv")
    for col in ["open", "high", "low", "close", "volume"]:
        raw[col] = pd.to_numeric(raw[col], errors="coerce")
    raw["dt"] = pd.to_datetime(raw["timestamp"], unit="ms", utc=True)

    frames: dict[str, pd.DataFrame] = {}
    for col in ["open", "high", "low", "close", "volume"]:
        frames[col] = raw.pivot(index="dt", columns="s", values=col).sort_index()
    frames["dollar_volume"] = frames["volume"] * frames["close"]

    funding_raw["fundingRate"] = pd.to_numeric(funding_raw["fundingRate"], errors="coerce")
    # Exchange funding rows are stamped at the hourly boundary when charged.
    # Assign each charge to the candle that just finished (open time one hour earlier).
    dt = pd.to_datetime(funding_raw["funding_time"], unit="ms", utc=True).dt.floor("h") - pd.Timedelta(hours=1)
    funding_raw["dt"] = dt
    funding = funding_raw.pivot_table(index="dt", columns="coin", values="fundingRate", aggfunc="last").sort_index()
    frames["funding"] = funding.reindex(frames["close"].index).fillna(0.0)
    frames["meta"] = meta.set_index("coin")
    return frames


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="data/hyperliquid_210d")
    parser.add_argument("--days", type=int, default=210)
    parser.add_argument("--top-n", type=int, default=24)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    print(download_dataset(args.out, args.days, args.top_n, args.workers))


if __name__ == "__main__":
    main()
