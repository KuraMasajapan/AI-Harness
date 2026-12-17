"""Committed protocol gate, missing-data capture, and one-shot reserve execution."""

import argparse
import json
import subprocess

import numpy as np
import pandas as pd

from round2.run import table
from round3.data import DEST as R3, EXTRA
from round4.data import BAR, OUT, funding_page, load
from round4.inference import uncertainty
from round5.execution import Market
from round5.run import WINDOWS
from round5.signals import Rules
from sim.data import API, GZIP, HOUR, ROOT, digest, info, validate
from sim.run import stats

from .run import DIR, metrics, save_audit, trial_count
from .trend import TrendFeatures, multi_run, grid


HOLD = DIR/"holdout"
PRE = HOLD/"preregistered.json"
INPUTS = HOLD/"inputs"
RESULTS = HOLD/"results"
CANDLES = "candles_1h.csv.gz"
FUNDING = "funding_1h.csv.gz"


def committed_plan():
    def git(*args):
        return subprocess.check_output(["git", "-C", ROOT, *args])

    commit = git("rev-parse", "HEAD").decode().strip()
    repo = ROOT.parents[1]
    for path in (PRE, HOLD/"PREREGISTRATION.md", DIR/"reserve.py", DIR/"run.py", DIR/"trend.py",
                 ROOT/"round5/execution.py", ROOT/"round5/signals.py", DIR/"logs/oos_statistics.csv",
                 ROOT/"round5/logs/oos_statistics.csv"):
        if git("show", f"{commit}:{path.relative_to(repo)}") != path.read_bytes():
            raise ValueError(f"Uncommitted change in fixed plan or simulation source: {path}")
    plan = json.loads(PRE.read_text())
    prior = json.loads((ROOT/"logs/protocol.json").read_text())
    if (plan["start_ms"] != prior["holdout_start_ms"] or plan["end_ms_exclusive"] != prior["end_ms_exclusive"]
            or plan["end_ms_exclusive"]-plan["start_ms"] != 600*HOUR or len(plan["candidates"]) > 3):
        raise ValueError("Invalid preregistration boundary or candidate count.")
    return commit, plan


def hourly_files(folder, start, stop):
    manifest = json.loads((folder/"manifest.json").read_text())
    frames = []
    for name in (CANDLES, FUNDING):
        path = folder/name
        if digest(path) != manifest["files"][name]["sha256"]:
            raise ValueError(f"Archived source checksum mismatch: {path}")
        frame = pd.read_csv(path)
        frames.append(frame[(frame.t >= start) & (frame.t < stop)])
    validate(*frames, dict(manifest, start_ms=start, end_ms_exclusive=stop))
    return manifest, frames


def prepare(plan):
    if INPUTS.exists() or RESULTS.exists():
        raise ValueError("Inputs or reserve results already exist.")
    boundary, stop = plan["start_ms"], plan["end_ms_exclusive"]
    start = boundary//BAR*BAR
    core, (bars, funds) = hourly_files(ROOT/"data", start, stop)
    extra, (pre_bars, pre_funds) = hourly_files(R3, start, boundary)
    new_bars, new_funds = [], []
    for asset in EXTRA:
        new_bars.extend(info(type="candleSnapshot", req=dict(coin=asset, interval="1h", startTime=boundary,
                                                             endTime=stop-1)))
        for lo in range(boundary, stop, 480*HOUR):
            hi = min(stop, lo+480*HOUR)
            new_funds.extend(row for row in funding_page(coin=asset, startTime=lo, endTime=hi-1)
                             if lo <= row["time"] < hi)
    fb = pd.DataFrame(new_bars).query("@boundary <= t < @stop")
    ff = pd.DataFrame(new_funds)
    ff["t"] = ff["time"]//HOUR*HOUR
    joined = [pd.concat([bars, pre_bars, fb]).sort_values(["t", "s"]),
              pd.concat([funds, pre_funds, ff]).sort_values(["t", "coin"])]
    meta = dict(source=API, start_ms=start, end_ms_exclusive=stop, reserve_start_ms=boundary,
                assets=core["assets"] | extra["assets"],
                sources={"core_hourly_archive": core["files"], "extra_pre_boundary_archive": extra["files"],
                         "public_missing_assets": list(EXTRA), "public_start_ms": boundary,
                         "public_end_ms_exclusive": stop})
    validate(*joined, meta)
    INPUTS.mkdir()
    meta["files"] = {}
    for name, frame in zip((CANDLES, FUNDING), joined):
        output = INPUTS/name
        frame.to_csv(output, index=False, compression=GZIP)
        meta["files"][name] = {"sha256": digest(output), "rows": len(frame)}
    (INPUTS/"manifest.json").write_text(json.dumps(meta, indent=2)+"\n")
    print(f"Reserve inputs sealed by hash: {len(joined[0])} hourly candles, {len(joined[1])} funding events.")


def aggregate(bars, funding, bucket, assets):
    data = {}
    group = bars.assign(bucket=bucket(bars.t)).groupby(["bucket", "s"])
    for key, op in (("o", "first"), ("h", "max"), ("l", "min"), ("c", "last"), ("v", "sum")):
        data[key] = group[key].agg(op).unstack()[assets]
    f = funding.assign(bucket=bucket(funding.t))
    data["fund_open"] = f[f.t == f.bucket].pivot(index="bucket", columns="coin", values="fundingRate")[assets]
    data["fund_inside"] = (f.pivot_table(index="bucket", columns="coin", values="fundingRate", aggfunc="sum")[assets]
                           - data["fund_open"])
    return data


def reserve_bars(native, bars, rates, boundary, stop):
    base = boundary//BAR*BAR
    assets = native["c"].columns.tolist()
    inside = lambda times: times//BAR*BAR
    signal = aggregate(bars, rates, inside, assets)
    executable = aggregate(bars[bars.t >= boundary], rates[rates.t >= boundary],
                           lambda times: np.maximum(boundary, inside(times)), assets)
    derived = {k: pd.concat([native[k], signal[k]]) for k in signal}
    execution = {k: pd.concat([native[k], executable[k]]) for k in executable}
    lo = len(native["c"])
    starts = execution["c"].index.to_numpy()
    if (not np.array_equal(signal["c"].index, np.arange(base, stop, BAR))
            or not np.array_equal(starts[lo:], np.r_[boundary, np.arange(base+BAR, stop, BAR)])):
        raise ValueError("Boundary aggregation is not contiguous.")
    return derived, execution, lo, np.r_[starts[1:], stop]


def historical(native, manifest, entries, funding):
    rounds = {r: pd.read_csv(ROOT/f"round{r}/logs/oos_statistics.csv").set_index("config_id") for r in (5,6)}
    if entries["trend_blend"]["rule"] != grid()[entries["trend_blend"]["oos_config"]]:
        raise ValueError("Blend does not match the fixed exploration.")
    market = Market(native, manifest, Rules(native, funding))
    windows = pd.read_csv(WINDOWS).query("test_window")
    result = {}
    for key, entry in entries.items():
        r = entry["oos_round"]
        row = rounds[r].loc[entry["oos_config"]].to_dict()
        if r == 5:
            folds = [metrics((*market.run(entry["rule"], w.begin_index, w.end_index_exclusive), []))
                     for w in windows.itertuples(index=False)]
            if not np.isclose(stats(folds)["return"], row["return"], atol=1e-12, rtol=0):
                raise ValueError("Round 5 rule does not reproduce the archived OOS return.")
            row.update(uncertainty(folds, trial_count()))
        result[key] = row
    return result


def verdict(row, oos, hurdle, plan):
    return (bool(oos["return"] > 0 and oos["expectancy_ci_low"] > 0
                 and oos["fold_permutation_p"] <= plan["max_oos_p"]
                 and oos["deflated_sharpe_probability"] >= plan["min_oos_dsr"]),
            bool(row["return"] > hurdle and row["max_dd"] <= plan["max_holdout_dd"]
                 and row["liquidations"] == 0 and row["trades"] >= plan["min_baskets"]))


def execute(commit, plan):
    if RESULTS.exists():
        raise ValueError("One-shot reserve output already exists; refusing to run again.")
    manifest, native = load(OUT)
    boundary, stop = plan["start_ms"], plan["end_ms_exclusive"]
    if manifest["holdout_start_ms"] != boundary:
        raise ValueError("Round 4 boundary drift.")
    pre_fund = pd.read_csv(OUT/FUNDING)
    entries = plan["candidates"]
    pre = historical(native, manifest, entries, pre_fund)
    _, (bars, funds) = hourly_files(INPUTS, manifest["bar_end_ms_exclusive"], stop)
    features, data, lo, ends = reserve_bars(native, bars, funds, boundary, stop)
    hi = len(ends)
    meta = dict(manifest, holdout_start_ms=stop)
    rules = Rules(features, pd.concat([pre_fund, funds]))
    multi_rules = TrendFeatures(features)
    engine = Market(data, meta, rules, ends=ends)
    RESULTS.mkdir()
    protocol = dict(preregistration_commit=commit, preregistration_sha256=digest(HOLD/"PREREGISTRATION.md"),
                    config_sha256=digest(PRE), input_manifest_sha256=digest(INPUTS/"manifest.json"),
                    start_ms=boundary, end_ms_exclusive=stop, scored_hours=int((ends[lo:]-engine.t[lo:]).sum()//HOUR),
                    evaluation_bars=hi-lo)
    (RESULTS/"protocol.json").write_text(json.dumps(protocol, indent=2)+"\n")
    runs, scored = [], {}
    cases = {k: e["rule"] for k,e in entries.items()} | plan["baselines"]
    for key, cfg in cases.items():
        if cfg["family"] == "multi_trend":
            result = multi_run(data, meta, multi_rules, cfg, lo, hi, ends)
        else:
            decisions = []

            def note(j, action, indicators):
                decisions.append(dict(bar_ms=int(engine.t[j]), sleeve=cfg["family"], action=action,
                                      indicators=indicators.copy()))

            result = (*engine.run(cfg, lo, hi, decision=note), decisions)
        scored[key] = stats([metrics(result)])
        runs.append((key, 0, result))
    hurdle = max(scored[k]["return"] for k in plan["baselines"])
    rows = []
    for key, row in scored.items():
        extra = {}
        if key in pre:
            oos, hold = verdict(row, pre[key], hurdle, plan)
            extra = dict(oos_p=pre[key]["fold_permutation_p"], oos_dsr=pre[key]["deflated_sharpe_probability"],
                         oos_expectancy_ci_low=pre[key]["expectancy_ci_low"], oos_pass=oos, holdout_pass=hold,
                         go=oos and hold)
        rows.append(dict(config_id=key, **row, **extra))
    table(RESULTS, "summary.csv", rows)
    counts = save_audit(RESULTS, runs)
    table(RESULTS, "bars.csv", [dict(start_ms=t, end_ms_exclusive=e) for t,e in zip(engine.t[lo:], ends[lo:])])
    print(f"One-shot: {protocol['scored_hours']} hours, {len(cases)} cases, {counts[0]} baskets, "
          f"{counts[1]} legs, {counts[2]} decisions; GO={any(row.get('go', False) for row in rows)}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("prepare", "execute"))
    phase = parser.parse_args().phase
    commit, plan = committed_plan()
    if phase == "prepare":
        prepare(plan)
    else:
        execute(commit, plan)


if __name__ == "__main__":
    main()
