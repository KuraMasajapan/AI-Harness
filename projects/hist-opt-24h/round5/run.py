"""Replay Round 5 on the exact Round 4 dataset and forward windows."""

import argparse
import json
from contextlib import ExitStack
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd

from round2.run import csv_gzip, table
from round4.data import BAR, OUT as DATA, load
from round4.inference import uncertainty
from sim.data import ROOT
from sim.run import stats

from .execution import Market
from .signals import CARRY_DAYS, MACRO_DAYS, TREND_DAYS, Rules


FAMILIES = ("trend", "carry", "macro")
TRAIN = 3
WINDOWS = ROOT/"round4/logs/windows.csv"
BASKET = ("basket_id entry_ms exit_bar_ms sleeve entry_reason exit_reason exit_phase entry_indicators exit_indicators "
          "exposure gross_return slippage_return fee_return funding_return isolation_adjustment net_return "
          "notional_over_fold_start_equity pnl_over_fold_start_equity").split()
LEG = ("basket_id coin signed_weight entry_open entry_fill exit_reference exit_fill gross_return slippage_return "
       "fee_return funding_return isolation_adjustment net_return liquidated").split()


def configs():
    rows = {}
    for days, short, target in product(TREND_DAYS, (False, True), (0.20, 0.35)):
        k = f"trend/{days}d/{'ls' if short else 'lc'}/{target:.2f}"
        rows[k] = dict(family="trend", trend_days=days, short=short, vol_target=target, trail=0.08,
                       frozen_default=(days, short, target) == (3, True, 0.20))
    for days, hedge, multiple in product(CARRY_DAYS, ("delta", "beta"), (2., 3.)):
        k = f"carry/{days}d/{hedge}/{multiple:.0f}x"
        rows[k] = dict(family="carry", carry_days=days, hedge=hedge, multiple=multiple,
                       frozen_default=(days, hedge, multiple) == (7, "delta", 2.))
    for days, cap in product(MACRO_DAYS, (0.7, 0.85)):
        k = f"macro/{days}d/{cap:.2f}"
        rows[k] = dict(rows["trend/3d/ls/0.20"], **{a: b for a,b in rows["carry/7d/delta/2x"].items()
                                                    if a not in ("family", "frozen_default")})
        rows[k].update(family="macro", macro_days=days, vol_cap=cap, frozen_default=(days, cap) == (60, 0.7))
    rows.update({"baseline/cash": {"family": "cash"}, "baseline/btc": {"family": "btc_hold"}})
    return rows


def select(runs, candidates, window):
    eligible = []
    for key in candidates:
        history = [runs[key][w][0] for w in range(window-TRAIN, window)]
        returns = [path[-1]-1 for _, path, _ in history]
        full = stats(history)
        if full["trades"] >= 2 and sum(r > 0 for r in returns) >= 2 and full["expectancy"] > 0 and full["return"] > 0:
            eligible.append((min(returns), full["return"], key))
    return (max(eligible)[2] if eligible else "baseline/cash"), len(eligible)


def json_indicators(detail):
    def finite(obj):
        if isinstance(obj, dict):
            return {k: finite(v) for k,v in obj.items()}
        if isinstance(obj, float) and not np.isfinite(obj):
            return None
        return obj
    return json.dumps(finite(detail), allow_nan=False, separators=(",", ":"))


def run(out):
    manifest, data = load(DATA)
    funding = pd.read_csv(DATA/"funding_1h.csv.gz")
    market = Market(data, manifest, Rules(data, funding))
    windows = pd.read_csv(WINDOWS)
    test = windows.loc[windows.test_window, "window"].tolist()
    if test != list(range(TRAIN, TRAIN+16)):
        raise ValueError("Expected the exact 16 forward folds from Round 4.")
    cfgs, runs = configs(), {}
    for key, cfg in cfgs.items():
        runs[key] = {}
        for w in windows.itertuples(index=False):
            lo, hi = w.begin_index, w.end_index_exclusive
            if market.t[lo] != w.start_ms or market.t[hi-1]+BAR != w.end_ms_exclusive:
                raise ValueError("Snapshot and Round 4 fold timestamps disagree.")
            nav, baskets, legs = market.run(cfg, lo, hi)
            score = (np.array([r["net_return"] for r in baskets]), nav, sum(
                r["exit_reason"].startswith("liquidation_") for r in baskets))
            runs[key][w.window] = score, baskets, legs

    selections = []
    for family in FAMILIES:
        key = f"selected/{family}"
        candidates = [k for k,c in cfgs.items() if c["family"] == family and k in runs and not k.startswith("selected/")]
        cfgs[key] = dict(family=family, variant="train_selected")
        runs[key] = {}
        for window in test:
            chosen, eligible = select(runs, candidates, window)
            selections.append(dict(config_id=key, window=window, training_first_window=window-TRAIN,
                                   training_last_window=window-1, source_config_id=chosen, eligible_configs=eligible))
            runs[key][window] = runs[chosen][window]

    prior = sum(len(pd.read_csv(p/"configs.csv"))
                for p in (ROOT/"logs", ROOT/"round2/logs", ROOT/"round3/logs", ROOT/"round4/logs"))
    trials = prior+len(cfgs)-2
    protocol = dict(snapshot=manifest, fold_source=str(WINDOWS.relative_to(ROOT)),
                    reserved_hours=600, train_windows=TRAIN, prior_trials=prior, cumulative_trials=trials)
    out.mkdir(parents=True, exist_ok=True)
    (out/"protocol.json").write_text(json.dumps(protocol, indent=2)+"\n")
    windows.to_csv(out/"windows.csv", index=False)
    table(out, "configs.csv", [dict(config_id=k, **c) for k,c in cfgs.items()])
    table(out, "selections.csv", selections)
    sources = {(s["config_id"], s["window"]): s["source_config_id"] for s in selections}
    scores, summary, baskets_n, legs_n = [], [], 0, 0
    with ExitStack() as stack:
        bw = csv_gzip(stack, out/"trades.csv.gz", ["config_id", "window", "source_config_id"]+BASKET)
        lw = csv_gzip(stack, out/"legs.csv.gz", ["config_id", "window"]+LEG)
        for key, cfg in cfgs.items():
            for window, (result, baskets, legs) in runs[key].items():
                source = sources.get((key,window), key)
                scores.append(dict(config_id=key, window=window, test_window=window in test,
                                   source_config_id=source, **stats([result])))
                for r in baskets:
                    if r["exit_bar_ms"]+BAR > market.holdout:
                        raise ValueError("An execution touches the reserve.")
                    bw.writerow([key, window, source]+[
                        json_indicators(r[k]) if k.endswith("_indicators") else r[k] for k in BASKET])
                for r in legs:
                    lw.writerow([key, window]+[r[k] for k in LEG])
                baskets_n += len(baskets)
                legs_n += len(legs)
            forward = [runs[key][w][0] for w in test]
            summary.append(dict(config_id=key, family=cfg["family"], folds=len(forward),
                                **stats(forward), **uncertainty(forward, trials)))
    table(out, "config_windows.csv", scores)
    table(out, "oos_statistics.csv", summary)
    print(f"{len(cfgs)} cases; {len(test)} forward folds each; {len(scores)} config/windows; "
          f"{baskets_n} baskets and {legs_n} legs; zero holdout executions.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        parser.error("Use a new --out directory.")
    run(args.out)


if __name__ == "__main__":
    main()
