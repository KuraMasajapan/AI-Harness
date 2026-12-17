"""Capture additional coins on the same research-only hours as Rounds 1–2."""

import json
from pathlib import Path

import pandas as pd

from round2.signals import research_market
from sim.data import API, GZIP, HOUR, ROOT, digest, info, validate


EXTRA = ("ADA", "BNB", "SUI", "LTC")
EXTRA_SLIP = {"ADA": 0.0008, "BNB": 0.0008, "SUI": 0.0008, "LTC": 0.001}
DEST = ROOT / "round3/data"


def capture(path=DEST):
    if (path / "manifest.json").exists():
        raise ValueError("Refusing to overwrite captured market data.")
    original = json.loads((ROOT / "data/manifest.json").read_text())
    holdout = json.loads((ROOT / "logs/protocol.json").read_text())["holdout_start_ms"]
    start = original["start_ms"]
    metas = {row["name"]: row for row in info(type="meta")["universe"]}
    candles, funding = [], []
    for coin in EXTRA:
        bars = info(type="candleSnapshot", req=dict(coin=coin, interval="1h", startTime=start, endTime=holdout-1))
        candles.extend(row for row in bars if start <= row["t"] < holdout and row["T"] < holdout)
        for lo in range(start, holdout, 480*HOUR):
            hi = min(holdout, lo+480*HOUR)
            rows = info(type="fundingHistory", coin=coin, startTime=lo, endTime=hi-1)
            funding.extend(row for row in rows if lo <= row["time"] < hi)
        print(f"{coin}: {len(bars)} candidate candles", flush=True)
    bars = pd.DataFrame(candles).sort_values(["t", "s"])
    rates = pd.DataFrame(funding).sort_values(["time", "coin"])
    rates["t"] = rates["time"] // HOUR * HOUR
    manifest = dict(source=API, start_ms=start, end_ms_exclusive=holdout, hours=(holdout-start)//HOUR,
                    assets={a: {"max_leverage_at_capture": metas[a]["maxLeverage"],
                                "margin_table_id_at_capture": metas[a].get("marginTableId")} for a in EXTRA})
    validate(bars, rates, manifest)
    path.mkdir(parents=True, exist_ok=True)
    manifest["files"] = {}
    for name, frame in (("candles_1h.csv.gz", bars), ("funding_1h.csv.gz", rates)):
        frame.to_csv(path / name, index=False, compression=GZIP)
        manifest["files"][name] = {"rows": len(frame), "sha256": digest(path / name)}
    (path / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Captured {len(bars)} candles and {len(rates)} funding events; reserve not queried in snapshot.")


def load(base, extra, holdout):
    base_meta, core = research_market(base, holdout, volume=True)
    added = json.loads((extra / "manifest.json").read_text())
    if (added["start_ms"] != base_meta["start_ms"] or added["end_ms_exclusive"] != holdout
            or set(added["assets"]) & set(base_meta["assets"])):
        raise ValueError("Supplement must align to research hours and have disjoint coins.")
    files = {}
    for name, spec in added["files"].items():
        file = extra / name
        if digest(file) != spec["sha256"]:
            raise ValueError(f"Supplement snapshot hash mismatch: {name}")
        rows = ((holdout-base_meta["start_ms"]) // HOUR) * len(added["assets"])
        files[name] = pd.read_csv(file, nrows=rows)
    bars, funding = (files[f"{what}_1h.csv.gz"] for what in ("candles", "funding"))
    validate(bars, funding, added)
    coins = list(added["assets"])
    extended = {k: bars.pivot(index="t", columns="s", values=k)[coins] for k in "ohlcv"}
    extended["funding"] = funding.pivot(index="t", columns="coin", values="fundingRate")[coins]
    raw = funding.pivot(index="t", columns="coin", values="time")[coins]
    extended["known"] = extended["funding"].shift().where(raw.shift().lt(raw.index, axis=0))
    if any(not frame.index.equals(core[k].index) or frame.index.max() >= holdout for k, frame in extended.items()):
        raise ValueError("Supplement bars do not align or enter holdout.")
    return (base_meta, added), {"core8": core, "expanded12": {
        k: pd.concat([v, extended[k]], axis=1) for k, v in core.items()}}


if __name__ == "__main__":
    capture(Path(DEST))
