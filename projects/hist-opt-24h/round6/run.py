"""Fixed 16-fold exploration; imports and reads pre-reserve inputs only."""

import argparse
import json
from contextlib import ExitStack
from pathlib import Path

import numpy as np
import pandas as pd

from round2.run import csv_gzip, table
from round4.data import BAR, OUT, load
from round4.inference import uncertainty
from round5.run import BASKET, LEG, WINDOWS, json_indicators
from sim.data import ROOT
from sim.run import stats

from .trend import TrendFeatures, grid, multi_run


DECISION = ("bar_ms", "sleeve", "action", "indicators")
DIR = ROOT/"round6"


def metrics(result):
    nav, baskets, _, _ = result
    return (np.array([r["net_return"] for r in baskets]), nav,
            sum(r["exit_reason"].startswith("liquidation_") for r in baskets))


def save_audit(out, runs):
    counts = [0, 0, 0]
    with ExitStack() as stack:
        writers = [csv_gzip(stack, out/name, ["config_id", "window"]+list(fields))
                   for name, fields in (("trades.csv.gz", BASKET), ("legs.csv.gz", LEG),
                                        ("decisions.csv.gz", DECISION))]
        for key, window, result in runs:
            for i, (records, fields) in enumerate(zip(result[1:], (BASKET, LEG, DECISION))):
                for row in records:
                    writers[i].writerow([key, window]+[json_indicators(row[k]) if isinstance(row[k], dict)
                                                        else row[k] for k in fields])
                counts[i] += len(records)
    return counts


def trial_count():
    r1_to_5 = json.loads((ROOT/"round5/logs/protocol.json").read_text())["cumulative_trials"]
    return r1_to_5+len(grid())


def explore(out):
    manifest, data = load(OUT)
    rules = TrendFeatures(data)
    t = data["c"].index
    windows = pd.read_csv(WINDOWS).query("test_window")
    if windows.window.tolist() != list(range(3, 19)):
        raise ValueError("Expected the same 16 Round 4 forward folds.")
    runs, rows, summaries = [], [], []
    configs = grid()
    for key, cfg in configs.items():
        folds = []
        for w in windows.itertuples(index=False):
            lo, hi = w.begin_index, w.end_index_exclusive
            if t[lo] != w.start_ms or t[hi-1]+BAR != w.end_ms_exclusive:
                raise ValueError("Native input does not match the original windows.")
            result = multi_run(data, manifest, rules, cfg, lo, hi)
            runs.append((key, w.window, result))
            folds.append(metrics(result))
            rows.append(dict(config_id=key, window=w.window, **stats(folds[-1:])))
        summaries.append(dict(config_id=key, folds=len(folds), **stats(folds), **uncertainty(folds, trial_count())))
    out.mkdir(parents=True, exist_ok=False)
    table(out, "configs.csv", [dict(config_id=k, **c) for k,c in configs.items()])
    windows.to_csv(out/"windows.csv", index=False)
    table(out, "config_windows.csv", rows)
    table(out, "oos_statistics.csv", summaries)
    baskets, legs, decisions = save_audit(out, runs)
    print(f"{len(configs)} fixed cases, {len(windows)} folds each; {baskets} baskets, {legs} legs, "
          f"{decisions} decisions; zero reserve executions.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DIR/"logs")
    explore(parser.parse_args().out)


if __name__ == "__main__":
    main()
