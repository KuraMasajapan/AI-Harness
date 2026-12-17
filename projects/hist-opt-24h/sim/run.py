"""Exhaustive grid audit, followed by rolling train-only policy selection."""

import argparse
import csv
import gzip
import itertools
import json
import shutil
from io import TextIOWrapper
from pathlib import Path

import numpy as np
import pandas as pd

from .data import GZIP, HOUR, ROOT, load
from .engine import Risk, simulate
from .strategies import build


METRICS = ["trades", "wins", "win_rate", "wilson_win_lb", "expectancy", "profit_factor",
           "return", "max_dd", "liquidations", "positive_windows"]
TRADE_FIELDS = ["config_id", "window", "coin", "entry_ms", "exit_bar_ms", "side", "entry_rule",
                "entry_indicators", "exit_reason", "entry_open", "entry_fill", "exit_reference", "exit_fill",
                "exit_open", "exit_high", "exit_low", "exit_close", "stop", "target", "liquidation_trigger",
                "funding_return", "fee_return", "gross_return", "isolation_adjustment", "net_return"]
EXITS = ((0.009, 0.016, 12), (0.023, 0.014, 36))


def grid(signals, max_leverage):
    configs = []
    for signal in signals:
        sides = ("long", "short", "both") if "disabled" not in (signal.long_rule, signal.short_rule) else (
            "short" if signal.long_rule == "disabled" else "long",)
        for side, lev, (tp, sl, hold) in itertools.product(sides, range(1, min(max_leverage, 5) + 1), EXITS):
            config_id = f"{signal.family}/{signal.variant}/{side}/{lev}x/{hold}h"
            configs.append(dict(config_id=config_id, family=signal.family, variant=signal.variant, side=side,
                                leverage=lev, tp=tp, sl=sl, max_bars=hold, long_rule=signal.long_rule,
                                short_rule=signal.short_rule, indicators=",".join(signal.fields)))
    return configs


def stats(windows):
    returns = np.concatenate([r for r, _, _ in windows]) if windows else np.empty(0)
    n, wins = len(returns), int((returns > 0).sum())
    win_rate = wins / n if n else np.nan
    z = 1.96
    wilson = ((win_rate + z*z / (2*n) - z * np.sqrt((win_rate*(1-win_rate) + z*z/(4*n)) / n))
              / (1 + z*z/n) if n else np.nan)
    pos, neg = returns[returns > 0].sum(), -returns[returns < 0].sum()
    equity = [np.ones(1)]
    for _, path, _ in windows:
        equity.append(path * equity[-1][-1])
    path = np.concatenate(equity)
    return dict(zip(METRICS, (n, wins, win_rate, wilson, returns.mean() if n else np.nan,
                              pos / neg if neg else (np.inf if pos else np.nan),
                              path[-1] - 1, (1 - path / np.maximum.accumulate(path)).max(),
                              sum(item[2] for item in windows),
                              sum(item[1][-1] > 1 for item in windows) / len(windows) if windows else np.nan)))


def eligible(s, min_trades):
    return s["trades"] >= min_trades and s["expectancy"] > 0 and s["return"] > 0


def score(s):
    return s["wilson_win_lb"], s["expectancy"], -s["max_dd"]


def windows_for(length, block, train_windows, reserve):
    if min(block, train_windows, reserve) <= 0 or (length - reserve) // block <= train_windows:
        raise ValueError("Need positive train, test and reserve lengths and at least one complete test window.")
    return (length - reserve) // block


def audit_snapshot(data, out, block=600, train_windows=2, reserve=600):
    manifest, market = load(data)
    timestamps = market["c"].index.to_numpy()
    count = windows_for(len(timestamps), block, train_windows, reserve)
    cut = count * block
    signals = build({key: frame.iloc[:cut] for key, frame in market.items()})
    signal_map = {(s.family, s.variant): s for s in signals}
    assets = list(manifest["assets"])
    max_lev = {coin: values["max_leverage_at_capture"] for coin, values in manifest["assets"].items()}
    maintenance = {coin: 0.5 / level for coin, level in max_lev.items()}
    configs = grid(signals, min(max_lev.values()))
    minimum_train, minimum_oos = 40, 75
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(configs).to_csv(out / "configs.csv", index=False)
    shutil.copyfile(data / "manifest.json", out / "snapshot_manifest.json")
    meta = dict(block_hours=block, train_windows=train_windows, min_train_trades=minimum_train,
                min_exploratory_oos_trades=minimum_oos, config_count=len(configs), evaluated_windows=count,
                reserved_hours=len(timestamps) - cut, holdout_start_ms=int(timestamps[cut]),
                end_ms_exclusive=manifest["end_ms_exclusive"])
    (out / "protocol.json").write_text(json.dumps(meta, indent=2) + "\n")
    window_rows = [{"window": i, "start_ms": int(timestamps[i*block]),
                    "end_ms_exclusive": int(timestamps[(i+1)*block-1] + HOUR)} for i in range(count)]
    pd.DataFrame(window_rows).to_csv(out / "windows.csv", index=False)
    cache, summaries, train_test, fixed = {}, {}, [], []
    arrays = tuple(market[k].iloc[:cut].to_numpy() for k in ("o", "h", "l", "c", "funding"))
    with (out / "trades.csv.gz").open("wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0,
                                                                 compresslevel=5) as zipped:
        with TextIOWrapper(zipped, newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(TRADE_FIELDS)
            for config in configs:
                cid, side = config["config_id"], config["side"]
                sig = signal_map[config["family"], config["variant"]]
                risk = Risk(*(config[key] for key in ("tp", "sl", "max_bars", "leverage")))
                cache[cid] = []
                for i in range(count):
                    offset = i * block
                    span = slice(offset, offset + block)
                    trades, equity = simulate(tuple(a[span] for a in arrays), sig.sides[span],
                                              assets, maintenance, risk, side)
                    for coin, start, end, direction, reason, *prices in trades:
                        absolute_start = start + offset
                        entry_rule = sig.long_rule if direction == 1 else sig.short_rule
                        indicators = ";".join(f"{key}={value[absolute_start, coin]:.12g}"
                                              for key, value in sig.fields.items())
                        writer.writerow((cid, i, assets[coin], timestamps[absolute_start], timestamps[end + offset],
                                         direction, entry_rule, indicators, reason, *(f"{v:.12g}" for v in prices)))
                    cache[cid].append((np.array([t[-1] for t in trades]), equity,
                                       sum(t[4].startswith("liquidation") for t in trades)))
                test_stats = stats(cache[cid][train_windows:])
                fixed.append(dict(config_id=cid, family=config["family"],
                                  eligible_oos=eligible(test_stats, minimum_oos), **test_stats))
                for test in range(train_windows, count):
                    train = stats(cache[cid][test-train_windows:test])
                    held = stats(cache[cid][test:test+1])
                    summaries[cid, test] = train
                    train_test.append({"config_id": cid, "train_first_window": test-train_windows,
                                       "train_last_window": test-1, "test_window": test,
                                       "eligible_train": eligible(train, minimum_train),
                                       **{f"train_{k}": v for k, v in train.items()},
                                       **{f"test_{k}": v for k, v in held.items()}})
    pd.DataFrame(train_test).to_csv(out / "config_folds.csv.gz", index=False, compression=GZIP)
    pd.DataFrame(fixed).sort_values(["eligible_oos", "wilson_win_lb", "expectancy", "max_dd", "config_id"],
                                   ascending=[False, False, False, True, True]).to_csv(out / "fixed_oos.csv", index=False)
    picks, policies = [], []
    flat = (np.empty(0), np.ones(block), 0)
    for policy in ["all"] + sorted({c["family"] for c in configs}):
        universe = sorted(c["config_id"] for c in configs if policy in ("all", c["family"]))
        held = []
        for test in range(train_windows, count):
            viable = [cid for cid in universe if eligible(summaries[cid, test], minimum_train)]
            best = max(viable, key=lambda cid: score(summaries[cid, test])) if viable else None
            observed = cache[best][test] if best else flat
            held.append(observed)
            picks.append(dict(policy=policy, test_window=test, selected_config_id=best or "CASH",
                              train_candidates=len(viable), **stats([observed])))
        policies.append(dict(policy=policy, **stats(held)))
    pd.DataFrame(picks).to_csv(out / "policy_folds.csv", index=False)
    pd.DataFrame(policies).sort_values(["wilson_win_lb", "expectancy", "max_dd"],
                                      ascending=[False, False, True]).to_csv(out / "policies_oos.csv", index=False)
    print(f"{len(configs)} configs × {count-train_windows} OOS folds; {len(train_test)} config/fold rows; "
          f"{meta['reserved_hours']} hours withheld; outputs: {out}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--block-hours", type=int, default=600)
    parser.add_argument("--train-windows", type=int, default=2)
    parser.add_argument("--reserve-hours", type=int, default=600)
    args = parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        parser.error("Refusing to overwrite an existing audit; use a new --out directory.")
    audit_snapshot(args.data, args.out, args.block_hours, args.train_windows, args.reserve_hours)


if __name__ == "__main__":
    main()
