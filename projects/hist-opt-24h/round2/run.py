"""Run Round 2 on Round 1's research folds, without loading reserve market rows."""

import argparse
import csv
import itertools
import json
from contextlib import ExitStack
from gzip import GzipFile
from io import TextIOWrapper
from pathlib import Path

import numpy as np
import pandas as pd

from sim.data import GZIP, HOUR, ROOT
from sim.run import METRICS, stats

from .execution import EXIT_RULES, simulate
from .signals import FAMILIES, TIMEFRAMES, candidates, research_market


ENTRY = {
    "session_short": "13:00 UTC short all assets equally",
    "relative_long": "long top two by eight-bar return",
    "relative_short": "short bottom two by eight-bar return",
    "relative_ls": "long top two and short bottom two by eight-bar return; equal side notional",
    "spread_pair": "fade the largest absolute 20-bar log-price spread z-score >= 1.75",
}
TRADE_HEADER = ("config_id window basket_id entry_ms decision_bar_ms exit_bar_ms exit_reason exit_phase"
                " signal_return signal_peak stop_level profit_or_activation trailing_level gross_fraction_equity"
                " entry_rule entry_indicators gross_return fees_return funding_return isolation_adjustment net_return"
                " sized_net_return").split()
LEG_HEADER = ("config_id window basket_id coin signed_weight entry_open entry_fill exit_reference exit_fill"
              " exit_open exit_high exit_low exit_close liquidation_level gross_return fees_return funding_return"
              " isolation_adjustment net_return liquidated").split()


def grid():
    columns = ("family", "hours", "regime", "exit_rule", "sizing", "funding")
    return [dict(config_id="/".join(map(str, params)), **dict(zip(columns, params)), entry_rule=ENTRY[params[0]])
            for params in itertools.product(FAMILIES, TIMEFRAMES, ("none", "btc_trend", "btc_lowvol"),
                                            EXIT_RULES, ("fixed", "vol_target"), ("ignore", "nonpaying"))]


def stability(windows):
    folded = [stats([w]) for w in windows]
    stacked = stats(windows)
    returns = np.array([w["return"] for w in folded])
    expectancies = np.array([w["expectancy"] for w in folded])
    valid = (stacked["trades"] >= 16 and all(w["trades"] >= 4 for w in folded)
             and (expectancies > 0).all() and (returns > 0).all())
    return dict(eligible=valid, min_trades=min(w["trades"] for w in folded),
                worst_expectancy=expectancies.min(), worst_return=returns.min(),
                penalized_return=returns.mean() - returns.std(), **stacked)


def choose(cids, training):
    viable = sorted(cid for cid in cids if training[cid]["eligible"])
    def score(cid):
        m = training[cid]
        return m["worst_expectancy"], m["penalized_return"], m["worst_return"], m["trades"], -m["max_dd"]
    return (max(viable, key=score) if viable else None), len(viable)


def table(out, name, rows):
    pd.DataFrame(rows).to_csv(out / name, index=False, compression=GZIP if name.endswith(".gz") else None)


def csv_gzip(stack, path, header):
    raw = stack.enter_context(path.open("wb"))
    zfile = stack.enter_context(GzipFile(filename="", fileobj=raw, mode="wb", compresslevel=5, mtime=0))
    file = stack.enter_context(TextIOWrapper(zfile, encoding="utf-8", newline=""))
    writer = csv.writer(file, lineterminator="\n")
    writer.writerow(header)
    return writer


def run(data, reference, out):
    r1 = json.loads((reference / "protocol.json").read_text())
    splits = pd.read_csv(reference / "windows.csv")
    holdout = r1["holdout_start_ms"]
    original, market = research_market(data, holdout)
    timestamps = market["c"].index.to_numpy()
    block, train_len = r1["block_hours"], r1["train_windows"]
    windows = [(i*block, (i+1)*block) for i in range(len(splits))]
    if (int(timestamps[-1]) + HOUR != holdout or len(timestamps) != len(windows)*block
            or any(splits.loc[i, "start_ms"] != timestamps[begin]
                   or splits.loc[i, "end_ms_exclusive"] != timestamps[end-1] + HOUR
                   for i, (begin, end) in enumerate(windows))):
        raise ValueError("Round 2 splits must exactly match Round 1 before the reserve.")
    configs = grid()
    assets = list(original["assets"])
    maintenance = {a: 0.5 / original["assets"][a]["max_leverage_at_capture"] for a in assets}
    prices = tuple(market[k].to_numpy() for k in ("o", "h", "l", "c", "funding"))
    signals = {(h, f): candidates(market, h, f) for h, f in itertools.product(TIMEFRAMES, FAMILIES)}
    out.mkdir(parents=True, exist_ok=True)
    table(out, "configs.csv", configs)
    splits.to_csv(out / "windows.csv", index=False)
    protocol = {key: r1[key] for key in ("block_hours", "train_windows", "evaluated_windows", "reserved_hours",
                                       "holdout_start_ms", "end_ms_exclusive")}
    protocol.update(config_count=len(configs), selection="worst_fold", min_train_trades=16,
                    min_trades_per_train_window=4, round1_snapshot=original)
    (out / "protocol.json").write_text(json.dumps(protocol, indent=2) + "\n")
    audited, legs_audited = 0, 0
    fixed, folds, config_windows, cache = [], [], [], {}
    training = {fold: {} for fold in range(train_len, len(windows))}
    with ExitStack() as stack:
        writer = csv_gzip(stack, out / "trades.csv.gz", TRADE_HEADER)
        leg_writer = csv_gzip(stack, out / "legs.csv.gz", LEG_HEADER)
        for config in configs:
            cid, f, h = (config[k] for k in ("config_id", "family", "hours"))
            cache[cid] = []
            for i, (begin, end) in enumerate(windows):
                trades, nav = simulate(prices, signals[h, f], config, assets, maintenance, begin, end)
                for trade_id, (pos, info, size, indicators, legs, net) in enumerate(trades):
                    decision, exit_, *fields = info
                    if not begin <= pos <= decision <= exit_ < end or timestamps[exit_] >= holdout:
                        raise RuntimeError("Trade escaped its research fold.")
                    writer.writerow((cid, i, trade_id, timestamps[pos], timestamps[decision], timestamps[exit_], *fields,
                                     size, config["entry_rule"], json.dumps(indicators, allow_nan=False, separators=(",", ":")),
                                     *(sum(leg[k] for leg in legs) for k in range(11, 15)), net, size*net))
                    for coin, *values in legs:
                        leg_writer.writerow((cid, i, trade_id, assets[coin], *values))
                    audited += 1
                    legs_audited += len(legs)
                result = (np.array([t[-1] for t in trades]), nav,
                          sum(t[1][2] == "leg_liquidation" for t in trades))
                config_windows.append(dict(config_id=cid, window=i, **stats([result])))
                cache[cid].append(result)
            metrics = stats(cache[cid][train_len:])
            fixed.append(dict(config_id=cid, family=f, hours=h, **metrics))
            for fold in training:
                train = stability(cache[cid][fold-train_len:fold])
                test = stats(cache[cid][fold:fold+1])
                training[fold][cid] = train
                folds.append(dict(config_id=cid, test_window=fold, train_first_window=fold-train_len,
                                  train_last_window=fold-1, **{f"train_{k}": v for k, v in train.items()},
                                  **{f"test_{k}": v for k, v in test.items()}))
    table(out, "fixed_oos.csv", sorted(fixed, key=lambda row: (
        -row["positive_windows"], -(row["expectancy"] if row["trades"] else -np.inf), row["max_dd"], row["config_id"])))
    table(out, "config_folds.csv.gz", folds)
    table(out, "config_windows.csv.gz", config_windows)
    policies, selections = [], []
    flat = (np.empty(0), np.ones(block), 0)
    for group in ("all", *FAMILIES, *TIMEFRAMES):
        cids = [c["config_id"] for c in configs if group in ("all", c["family"], c["hours"])]
        observed = []
        for fold, train in training.items():
            pick, count = choose(cids, train)
            current = cache[pick][fold] if pick else flat
            selections.append(dict(policy=group, test_window=fold, selected_config_id=pick or "CASH",
                                   train_candidates=count, **stats([current])))
            observed.append(current)
        policies.append(dict(policy=group, **stats(observed)))
    table(out, "policy_folds.csv", selections)
    table(out, "policies_oos.csv", policies)
    print(f"{len(configs)} configs; {len(folds)} config/fold rows; {len(selections)} policy/fold rows; "
          f"{audited} baskets and {legs_audited} legs audited; no reserved market rows loaded or scored.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--reference", type=Path, default=ROOT / "logs")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        parser.error("Use a new --out directory.")
    run(args.data, args.reference, args.out)


if __name__ == "__main__":
    main()
