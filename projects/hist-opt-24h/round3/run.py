"""Fixed-baseline ablations and complete Round 3 research-window audit."""

import argparse
import itertools
import json
from contextlib import ExitStack
from pathlib import Path

import numpy as np
import pandas as pd

from round2.execution import simulate
from round2.run import LEG_HEADER, TRADE_HEADER, choose, csv_gzip, stability, table
from sim.data import HOUR, ROOT
from sim.engine import FEE, SLIP
from sim.run import eligible, score, stats

from .data import DEST, EXTRA_SLIP, load
from .signals import candidates


RULES = {
    "spread_pair": "fade largest eligible disjoint spread z-scores, equal pair notional",
    "relative_ls": "long strongest and short weakest eight-bar returns, equal side notional",
    "funding_carry": "long lowest and short highest mean settled funding; enforce rate extremes and gap",
    "capitulation": "long biggest gated drawdowns; require 4h crash, volume spike, and true-range spike",
}
FEE_SCENARIOS = {"taker": FEE, "maker_assumed": 0.00015}
KEYS = ("family", "hours", "universe", "breadth", "trigger", "hedge")


def experiment():
    configs = {}

    def register(family, hours, universe, breadth, trigger, hedge="none", regime="none", exit_rule="atr_trail",
                 funding="ignore", holding_hours=40, leverage=1, fee="taker"):
        values = (family, hours, universe, breadth, trigger, hedge, regime, exit_rule, funding, holding_hours,
                  leverage, fee)
        keys = (*KEYS, "regime", "exit_rule", "funding", "holding_hours", "leverage", "fee")
        id_ = "/".join(map(str, values))
        configs[id_] = dict(config_id=id_, **dict(zip(keys, values)), sizing="fixed", fee_per_side=FEE_SCENARIOS[fee],
                            entry_rule=RULES[family])
        return id_

    base = dict(zip(KEYS, ("spread_pair", 4, "core8", 1, "original", "none")),
                regime="btc_trend", funding="nonpaying")
    variants = {"baseline": {}, "timeframe": {"hours": 12}, "exit_rule": {"exit_rule": "atr_static"},
                "funding_gate": {"funding": "ignore"}, "leverage": {"leverage": 2}}
    ablation = {name: register(**(base | change)) for name, change in variants.items()}
    references = {
        "R2 spread pair": ablation["baseline"],
        "R2 relative L/S fixed": register("relative_ls", 12, "core8", 2, "original", regime="btc_lowvol",
                                         holding_hours=120),
    }
    for u, breadth, trigger, hold, fee in itertools.product(("core8", "expanded12"), (1, 3),
            ("original", "relaxed"), (24, 40), FEE_SCENARIOS):
        register("spread_pair", 4, u, breadth, trigger, regime="btc_trend", funding="nonpaying",
                 holding_hours=hold, fee=fee)
    for u, breadth, hold, fee in itertools.product(("core8", "expanded12"), (1, 2, 3), (48, 120), FEE_SCENARIOS):
        register("relative_ls", 12, u, breadth, "original", regime="btc_lowvol", holding_hours=hold, fee=fee)
    for u, hedge, trigger, hold, exit_rule in itertools.product(("core8", "expanded12"),
            ("equal_dollar", "btc_beta"), ("moderate", "extreme"), (24, 40), ("atr_static", "atr_trail")):
        register("funding_carry", 4, u, 1, trigger, hedge, exit_rule=exit_rule, holding_hours=hold)
    for u, breadth, trigger, hold, exit_rule in itertools.product(("core8", "expanded12"),
            (1, 2), ("moderate", "extreme"), (16, 32), ("atr_static", "atr_trail")):
        register("capitulation", 4, u, breadth, trigger, exit_rule=exit_rule, holding_hours=hold)
    return configs, ablation, references


def checked_trade(timestamps, holdout, begin, end, entry, decision, exit_):
    if not begin <= entry <= decision <= exit_ < end or timestamps[exit_] >= holdout:
        raise ValueError("Execution outside research fold or inside final reserve.")


def select(rule, cids, training):
    if rule == "stability":
        return choose(cids, training)
    accepted = sorted(cid for cid in cids if (
        training[cid]["eligible"] if rule == "wilson_shared_gate" else eligible(training[cid], 40)))
    return (max(accepted, key=lambda cid: score(training[cid])) if accepted else None), len(accepted)


def run(base, extra, reference, output):
    proto = json.loads((reference / "protocol.json").read_text())
    holdout = proto["holdout_start_ms"]
    splits = pd.read_csv(reference / "windows.csv")
    snapshots, markets = load(base, extra, holdout)
    t = markets["core8"]["c"].index.to_numpy()
    block, train_len = proto["block_hours"], proto["train_windows"]
    windows = [(i*block, (i+1)*block) for i in range(len(splits))]
    if (len(t) != len(windows)*block or t[-1] + HOUR != holdout
            or any(splits.loc[i, "start_ms"] != t[lo] or splits.loc[i, "end_ms_exclusive"] != t[hi-1]+HOUR
                   for i, (lo, hi) in enumerate(windows))):
        raise ValueError("Research windows do not match Round 1.")
    configs, ablation, refs = experiment()
    output.mkdir(parents=True, exist_ok=True)
    proto = {k: proto[k] for k in ("block_hours", "train_windows", "evaluated_windows", "reserved_hours",
                                    "holdout_start_ms", "end_ms_exclusive")}
    proto.update(config_count=len(configs), original_snapshot=snapshots[0], supplement_snapshot=snapshots[1],
                 minimum_trades_stability=16, minimum_per_train_window_stability=4,
                 minimum_trades_round1_selector=40, ablation=ablation, matched_round2_references=refs)
    (output / "protocol.json").write_text(json.dumps(proto, indent=2) + "\n")
    splits.to_csv(output / "windows.csv", index=False)
    table(output, "configs.csv", list(configs.values()))
    mmr = {a: 0.5/info["max_leverage_at_capture"] for s in snapshots for a, info in s["assets"].items()}
    prices = {u: tuple(m[k].to_numpy() for k in ("o", "h", "l", "c", "funding")) for u, m in markets.items()}
    signal_cache, result_cache, results, block_rows, folds = {}, {}, {}, [], []
    train = {fold: {} for fold in range(train_len, len(windows))}
    fills = baskets = 0
    with ExitStack() as stack:
        writer = csv_gzip(stack, output / "trades.csv.gz", TRADE_HEADER)
        leg_writer = csv_gzip(stack, output / "legs.csv.gz", LEG_HEADER)
        for cid, cfg in configs.items():
            u = cfg["universe"]
            assets = list(markets[u]["c"].columns)
            key = tuple(cfg[k] for k in KEYS)
            if key not in signal_cache:
                signal_cache[key] = candidates(markets[u], cfg)
            result_cache[cid] = []
            for i, (lo, hi) in enumerate(windows):
                trades, nav = simulate(prices[u], signal_cache[key], cfg, assets, mmr, lo, hi,
                                       fee=cfg["fee_per_side"], slippage=SLIP | EXTRA_SLIP,
                                       leverage=cfg["leverage"], holding_hours=cfg["holding_hours"])
                for trade_id, (pos, info, size, indicators, legs, net) in enumerate(trades):
                    decision, exit_, *fields = info
                    checked_trade(t, holdout, lo, hi, pos, decision, exit_)
                    writer.writerow((cid, i, trade_id, t[pos], t[decision], t[exit_], *fields, size, cfg["entry_rule"],
                                     json.dumps(indicators, allow_nan=False, separators=(",", ":")),
                                     *(sum(leg[k] for leg in legs) for k in range(11, 15)), net, size*net))
                    for coin, *values in legs:
                        leg_writer.writerow((cid, i, trade_id, assets[coin], *values))
                    baskets += 1
                    fills += len(legs)
                result = (np.array([x[-1] for x in trades]), nav, sum(x[1][2] == "leg_liquidation" for x in trades))
                result_cache[cid].append(result)
                block_rows.append(dict(config_id=cid, window=i, **stats([result])))
            held = result_cache[cid][train_len:]
            results[cid] = dict(**{k: cfg[k] for k in ("config_id", "family", "universe", "fee")}, **stats(held))
            for f in train:
                metrics = stability(result_cache[cid][f-train_len:f])
                train[f][cid] = metrics
                folds.append(dict(config_id=cid, train_first_window=f-train_len, train_last_window=f-1, test_window=f,
                                  **{f"train_{k}": v for k, v in metrics.items()},
                                  **{f"test_{k}": v for k, v in stats(result_cache[cid][f:f+1]).items()}))

    flat = (np.empty(0), np.ones(block), 0)
    policies, picks = {}, []
    pool = [cid for cid, cfg in configs.items() if cfg["fee"] == "taker" and cfg["leverage"] == 1]
    for group, rule in (("all", "stability"), ("all", "round1"), ("all", "wilson_shared_gate"),
                        *((f, "stability") for f in RULES)):
        policy = f"{group}/{rule}"
        eligible_pool = [cid for cid in pool if group in ("all", configs[cid]["family"])]
        chosen_results = []
        for f, scores in train.items():
            selected, viable = select(rule, eligible_pool, scores)
            held = result_cache[selected][f] if selected else flat
            chosen_results.append(held)
            picks.append(dict(policy=policy, test_window=f, selected_config_id=selected or "CASH",
                              train_candidates=viable, **stats([held])))
        policies[policy] = dict(policy=policy, **stats(chosen_results))
    comparisons = [(name, ablation["baseline"], cid, results) for name, cid in ablation.items() if name != "baseline"]
    comparisons.append(("selector", "all/round1", "all/stability", policies))
    comparisons.append(("selector_rank_only", "all/wilson_shared_gate", "all/stability", policies))
    ablation_rows = []
    for factor, before, after, source in comparisons:
        a, b = source[before], source[after]
        row = dict(factor=factor, baseline=before, treatment=after)
        for key in ("trades", "positive_windows", "expectancy", "return", "max_dd"):
            row.update({f"baseline_{key}": a[key], f"treatment_{key}": b[key], f"delta_{key}": b[key]-a[key]})
        ablation_rows.append(row)
    table(output, "ablation.csv", ablation_rows)
    table(output, "config_windows.csv.gz", block_rows)
    table(output, "config_folds.csv.gz", folds)
    table(output, "fixed_oos.csv", sorted(results.values(), key=lambda s: (
        -s["positive_windows"], -(s["expectancy"] if s["trades"] else -np.inf), s["max_dd"], s["config_id"])))
    table(output, "policy_folds.csv", picks)
    table(output, "policies_oos.csv", list(policies.values()))
    print(f"{len(configs)} configs; {len(folds)} config/fold rows; {len(picks)} policy/fold rows; "
          f"{baskets} baskets and {fills} fills; 0 reserve executions.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    parser.add_argument("--supplement", type=Path, default=DEST)
    parser.add_argument("--reference", type=Path, default=ROOT / "logs")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        parser.error("Use a new --out directory.")
    run(args.data, args.supplement, args.reference, args.out)


if __name__ == "__main__":
    main()
