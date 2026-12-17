"""Fetch complete native Hyperliquid 4h bars and their hourly funding."""

import json
import time
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
from urllib.error import HTTPError

import numpy as np
import pandas as pd

from round3.data import EXTRA
from sim.data import API, COINS, GZIP, HOUR, ROOT, digest, info


BAR = 4 * HOUR
OUT = ROOT / "round4/data"
FROZEN = ROOT / "logs/protocol.json"
COHORT = (*COINS, *EXTRA)
START_QUERY = 1672531200000
FUNDING_LOCK = Lock()
NEXT_FUNDING = 0.0


def funding_page(**request):
    global NEXT_FUNDING
    # 20 base weight plus up to 24 for a 480-row response; stay below 1200/min.
    for retry in range(3):
        with FUNDING_LOCK:
            time.sleep(max(0.0, NEXT_FUNDING-time.monotonic()))
            NEXT_FUNDING = time.monotonic() + 2.6
            try:
                return info(type="fundingHistory", **request)
            except HTTPError as error:
                if error.code != 429 or retry == 2:
                    raise
                NEXT_FUNDING = time.monotonic() + 65
                print("Funding rate limit hit; backing off for 65 s.", flush=True)


def cached_rates(stop):
    frames = []
    for folder in (ROOT/"data", ROOT/"round3/data"):
        meta = json.loads((folder/"manifest.json").read_text())
        name = "funding_1h.csv.gz"
        if digest(folder/name) != meta["files"][name]["sha256"]:
            raise ValueError(f"Cached funding hash mismatch: {folder}")
        nrows = (stop-meta["start_ms"])//HOUR * len(meta["assets"])
        f = pd.read_csv(folder/name, nrows=nrows, dtype={"fundingRate": str, "premium": str})
        if f.t.max() >= stop or len(f) != nrows:
            raise ValueError("Existing funding cache does not align to the cutoff.")
        frames.append(f)
    return pd.concat(frames)


def asset_history(asset, stop, recent, stage):
    candle_part, funding_part = (stage/f"{asset}_{key}.csv.gz" for key in ("bars","funding"))
    if candle_part.exists() and funding_part.exists():
        return pd.read_csv(candle_part), pd.read_csv(funding_part)
    candles = info(type="candleSnapshot", req={
        "coin": asset, "interval": "4h", "startTime": START_QUERY, "endTime": stop-1})
    bars = pd.DataFrame(row for row in candles if row["T"] < stop)
    if bars.empty:
        raise ValueError(f"No complete 4h history for {asset}.")
    funding, remote_end = [], int(recent.t.min())
    for lo in range(int(bars["t"].min()), remote_end, 480*HOUR):
        hi = min(remote_end, lo+480*HOUR)
        rows = funding_page(coin=asset, startTime=lo, endTime=hi-1)
        funding.extend(row for row in rows if lo <= row["time"] < hi)
    rates = pd.DataFrame(funding)
    rates["t"] = rates["time"] // HOUR * HOUR
    rates = pd.concat([rates, recent[recent.t >= bars.t.min()]], ignore_index=True)
    print(f"{asset}: {len(bars)} closed bars and {len(rates)} funding events before alignment", flush=True)
    bars.to_csv(candle_part, index=False, compression=GZIP)
    rates.to_csv(funding_part, index=False, compression=GZIP)
    return bars, rates


def align_asset(bars, rates):
    first = int(bars.t.min())
    actual = pd.Index(rates.t)
    if actual.has_duplicates:
        raise ValueError("Duplicate hourly funding events.")
    counts = rates.groupby(rates.t//BAR*BAR).size().reindex(bars.t, fill_value=0)
    missing = counts[counts != 4]
    # A partial listing bar or funding outage cannot be imputed. Use the contiguous funded tail.
    effective = int(missing.index.max()+BAR) if len(missing) else first
    aligned = bars[bars.t >= effective]
    if aligned.empty:
        raise ValueError("No contiguous checked history after funding alignment.")
    return aligned, rates[rates.t >= effective], dict(first_returned_bar_ms=first,
        excluded_initial_bars=len(bars)-len(aligned), bars_missing_funding=len(missing))


def validate(bars, rates, manifest):
    stop = manifest["bar_end_ms_exclusive"]
    for coin, spec in manifest["assets"].items():
        b, f = bars[bars.s == coin], rates[rates.coin == coin]
        start = spec["first_bar_ms"]
        if (start % BAR or not np.array_equal(b.t, np.arange(start, stop, BAR))
                or not np.array_equal(f.t, np.arange(start, stop, HOUR))):
            raise ValueError(f"{coin}: incomplete, duplicate or unordered bar/funding sequence")
    bp, fr = bars[["o", "h", "l", "c", "v"]].astype(float), rates[["fundingRate", "premium"]].astype(float)
    if (not np.isfinite(bp).all().all() or not np.isfinite(fr).all().all()
            or (bp[["o", "h", "l", "c"]] <= 0).any().any() or (bp["v"] < 0).any()
            or (bp.h < bp[["o", "l", "c"]].max(axis=1)).any()
            or (bp.l > bp[["o", "h", "c"]].min(axis=1)).any()
            or (bars["T"] != bars.t + BAR - 1).any() or (bars.i != "4h").any()
            or (rates["time"] // HOUR * HOUR != rates.t).any()
            or set(bars.s) != set(manifest["assets"]) or set(rates.coin) != set(manifest["assets"])):
        raise ValueError("Malformed OHLCV or realized funding record")


def capture(out=OUT):
    if (out/"manifest.json").exists():
        raise ValueError("Refusing to overwrite captured data.")
    holdout = json.loads(FROZEN.read_text())["holdout_start_ms"]
    stop = (holdout // BAR) * BAR
    meta = {m["name"]: m for m in info(type="meta")["universe"]}
    recent = cached_rates(stop)
    stage = out/"partial"
    stage.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        raw = list(pool.map(lambda a: asset_history(a, stop, recent[recent.coin == a], stage), COHORT))
    results = [align_asset(b, f) for b, f in raw]
    bars = pd.concat([b for b, _, _ in results]).sort_values(["t", "s"])
    rates = pd.concat([r for _, r, _ in results]).sort_values(["t", "coin"])
    manifest = dict(venue="Hyperliquid", endpoint=API, requested_start_ms=START_QUERY,
                    bar_end_ms_exclusive=stop, holdout_start_ms=holdout, native_interval="4h",
                    funding_interval="1h", assets={
                        a: dict(first_bar_ms=int(b.t.iloc[0]), candle_count=len(b), funding_count=len(f),
                                max_leverage_at_capture=meta[a]["maxLeverage"], **d)
                        for a, (b, f, d) in zip(COHORT, results)})
    validate(bars, rates, manifest)
    for name, frame in (("candles_4h.csv.gz", bars), ("funding_1h.csv.gz", rates)):
        frame.to_csv(out / name, index=False, compression=GZIP)
    manifest["files"] = {name: digest(out / name) for name in ("candles_4h.csv.gz", "funding_1h.csv.gz")}
    (out/"manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    for a in COHORT:
        for key in ("bars","funding"):
            (stage/f"{a}_{key}.csv.gz").unlink()
    stage.rmdir()
    print(f"Capture validated: {len(bars)} candles, {len(rates)} hourly funding rows.", flush=True)


def load(path=OUT):
    manifest = json.loads((path/"manifest.json").read_text())
    holdout = json.loads(FROZEN.read_text())["holdout_start_ms"]
    if manifest["holdout_start_ms"] != holdout or manifest["bar_end_ms_exclusive"] != holdout//BAR*BAR:
        raise ValueError("Snapshot crosses or does not align to the locked 600-hour holdout.")
    frames = {}
    for name, expected in manifest["files"].items():
        if digest(path/name) != expected:
            raise ValueError(f"Snapshot hash mismatch: {name}")
        frames[name] = pd.read_csv(path/name)
    bars, rates = frames["candles_4h.csv.gz"], frames["funding_1h.csv.gz"]
    validate(bars, rates, manifest)
    assets = list(manifest["assets"])
    market = {k: bars.pivot(index="t", columns="s", values=k)[assets] for k in "ohlcv"}
    f = rates.pivot(index="t", columns="coin", values="fundingRate")[assets]
    published = rates.pivot(index="t", columns="coin", values="time")[assets]
    t = market["c"].index
    market["fund_open"] = f.reindex(t)
    market["fund_inside"] = sum(f.reindex(t + hour*HOUR).set_axis(t) for hour in (1,2,3))
    market["known"] = f.reindex(t-HOUR).set_axis(t).where(published.reindex(t-HOUR).set_axis(t).lt(t, axis=0))
    return manifest, market


if __name__ == "__main__":
    capture()
