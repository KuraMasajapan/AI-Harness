"""Multi-year forward scoring of fixed rules; only ensemble risk weights are fitted."""

import argparse
import json
from contextlib import ExitStack
from pathlib import Path

import numpy as np
import pandas as pd

from round2.run import LEG_HEADER, TRADE_HEADER, csv_gzip, table
from sim.data import ROOT
from sim.run import stats

from .data import BAR, OUT, load
from .execution import sleeve
from .inference import ensemble_weights, path_returns, uncertainty
from .signals import frozen


BLOCK = 252
TRAIN = 3
RULES = {
    "relative_ls": "12h low-BTC-vol top2 long/bottom2 short eight-bar momentum",
    "capitulation": "4h long top2 drawdowns meeting crash, volume-spike and true-range-spike gates",
}
BASKET_COLS = TRADE_HEADER + ["component_config_id", "fold_start_weight", "notional_over_fold_start_equity",
                             "pnl_over_fold_start_equity"]


def configs():
    results = {}
    for family, original, other, duration in [("relative_ls", "core8", "expanded12", 30),
                                              ("capitulation", "expanded12", "core8", 8)]:
        for label, universe, exposure, cap in [
            ("frozen", original, 1.0, 0.0), ("half", original, 0.5, 0.0),
            ("universe", other, 1.0, 0.0), ("bounded_funding", original, 1.0, 0.0000125),
        ]:
            key = f"{family}/{label}"
            results[key] = dict(config_id=key, family=family, variant=label, universe=universe, exposure=exposure,
                                funding_cap=cap, max_hold_bars=duration, entry_rule=RULES[family])
    for mode in ("equal_risk", "vol_weighted"):
        key = f"ensemble/{mode}"
        results[key] = dict(config_id=key, family="ensemble", variant=mode, universe="frozen_sleeves",
                            exposure=1, funding_cap=0, max_hold_bars=None, entry_rule="blend frozen component sleeves")
    return results


def folds(prices, stop, earlier_start):
    t = prices.index.to_numpy()
    if t[-1]+BAR != stop:
        raise ValueError("Last bar must be complete before the reserved boundary.")
    blocks = len(t)//BLOCK
    if blocks-TRAIN < 10:
        raise ValueError("At least ten forward folds are required.")
    start = len(t)-blocks*BLOCK
    rows = []
    for i in range(blocks):
        lo, hi = start+i*BLOCK, start+(i+1)*BLOCK
        c = prices.iloc[lo:hi].to_numpy()
        result = c[-1]/prices.iloc[lo-1]-1 if lo else c[-1]/c[0]-1
        drawdown = (1-c/np.maximum.accumulate(c)).max()
        regime = "crash" if drawdown >= 0.2 else "bull" if result >= 0.1 else "bear" if result <= -0.1 else "chop"
        rows.append(dict(window=i, begin_index=lo, end_index_exclusive=hi, start_ms=int(t[lo]),
                         end_ms_exclusive=int(t[hi-1]+BAR), test_window=i >= TRAIN,
                         before_round1_snapshot=bool(t[hi-1]+BAR <= earlier_start), venue="Hyperliquid",
                         realized_btc_return=result, realized_btc_drawdown=drawdown, realized_btc_regime=regime,
                         btc_bull_window=result >= 0.1, btc_bear_window=result <= -0.1,
                         btc_crash_window=drawdown >= 0.2))
    return rows


def verify_times(t, holdout, lo, hi, pos, decision, exit_):
    if not lo <= pos <= decision <= exit_ < hi or t[exit_]+BAR > holdout:
        raise ValueError("Trade falls outside its research window or touches the holdout.")


def score(trades, navs):
    return (np.array([tr[-2] for tr in trades]), navs,
            sum(tr[1][2] == "leg_liquidation" for tr in trades))


def ensemble_diagnostics(d, windows):
    rows = []
    r, c = d["relative_ls/frozen"], d["capitulation/frozen"]
    for sample in ("all_forward", "before_round1_snapshot"):
        indices = [w["window"] for w in windows if w["test_window"]
                   and (sample == "all_forward" or w["before_round1_snapshot"])]
        a, b = (np.concatenate([path_returns(s[i][1]) for i in indices]) for s in (r, c))
        rows.append(dict(sample=sample, component_return_correlation_4h=np.corrcoef(a, b)[0, 1]
                         if a.std() > 0 and b.std() > 0 else np.nan,
                         relative_ls_baskets=sum(len(r[i][0]) for i in indices),
                         capitulation_baskets=sum(len(c[i][0]) for i in indices)))
    return rows


def run(data, output):
    manifest, market = load(data)
    holdout = manifest["holdout_start_ms"]
    r1 = json.loads((ROOT/"data/manifest.json").read_text())
    t = market["c"].index.to_numpy()
    windows = folds(market["c"]["BTC"], manifest["bar_end_ms_exclusive"], r1["start_ms"])
    cfgs = configs()
    former_trials = sum(len(pd.read_csv(p/"configs.csv")) for p in (ROOT/"logs", ROOT/"round2/logs", ROOT/"round3/logs"))
    trials = former_trials+len(cfgs)
    output.mkdir(parents=True, exist_ok=True)
    table(output, "configs.csv", list(cfgs.values()))
    table(output, "windows.csv", windows)
    protocol = dict(snapshot=manifest, block_bars=BLOCK, ensemble_train_windows=TRAIN, prior_grid_trials=former_trials,
                    test_configs=len(cfgs), deflation_trials=trials, holdout_start_ms=holdout, reserved_hours=600)
    (output/"protocol.json").write_text(json.dumps(protocol, indent=2)+"\n")
    cs, d = list(manifest["assets"]), manifest["assets"]
    mmr = {a: 0.5/d[a]["max_leverage_at_capture"] for a in cs}
    arrays = tuple(market[k].to_numpy() for k in ("o", "h", "l", "c", "fund_open", "fund_inside"))
    raw, completed, window_rows, weights_rows, oos = {}, {}, [], [], []
    signal_cache = {}
    exe_count, leg_count = 0, 0
    with ExitStack() as stack:
        baskets = csv_gzip(stack, output/"trades.csv.gz", BASKET_COLS)
        legs = csv_gzip(stack, output/"legs.csv.gz", LEG_HEADER)
        for cid, cfg in cfgs.items():
            completed[cid] = {}
            raw[cid] = {}
            for w in windows:
                i, lo, hi = (w[k] for k in ("window", "begin_index", "end_index_exclusive"))
                mode = cfg["variant"]
                if cfg["family"] == "ensemble":
                    if not w["test_window"]:
                        continue
                    components = ["relative_ls/frozen", "capitulation/frozen"]
                    history = [[raw[s][k][1] for k in range(i-TRAIN, i)] for s in components]
                    weights, risk = ensemble_weights(history, mode)
                    nav = sum(a*raw[s][i][1] for s, a in zip(components, weights))
                    weights_rows.append(dict(config_id=cid, window=i, training_first_window=i-TRAIN,
                                             training_last_window=i-1, relative_ls_weight=weights[0],
                                             capitulation_weight=weights[1], relative_ls_train_vol_4h=risk[0],
                                             capitulation_train_vol_4h=risk[1]))
                else:
                    key = (cfg["family"], cfg["universe"])
                    if key not in signal_cache:
                        signal_cache[key] = frozen(market, *key)
                    raw[cid][i] = sleeve(arrays, signal_cache[key], cfg, cs, mmr, lo, hi)
                    components, weights = [cid], [1.0]
                    nav = raw[cid][i][1]
                executed = []
                for sub, allocation in zip(components, weights):
                    for pos, info, exposure, indicators, fills, net, equity in raw[sub][i][0]:
                        decision, exit_, *fields = info
                        verify_times(t, holdout, lo, hi, pos, decision, exit_)
                        basket_id = len(executed)
                        notional = allocation*equity*exposure
                        baskets.writerow((cid, i, basket_id, t[pos], t[decision], t[exit_], *fields, exposure,
                                          cfgs[sub]["entry_rule"], json.dumps(indicators, allow_nan=False,
                                                                           separators=(",", ":")),
                                          *(sum(leg[k] for leg in fills) for k in range(11,15)), net, exposure*net,
                                          sub, allocation, notional, notional*net))
                        for coin, *values in fills:
                            legs.writerow((cid, i, basket_id, cs[coin], *values))
                        executed.append((pos, info, exposure, indicators, fills, net, equity))
                        exe_count += 1
                        leg_count += len(fills)
                result = score(executed, nav)
                completed[cid][i] = result
                window_rows.append(dict(config_id=cid, window=i, venue=w["venue"], test_window=w["test_window"],
                                        **stats([result])))
            for sample in ("all_forward", "before_round1_snapshot"):
                selected = [completed[cid][w["window"]] for w in windows if w["test_window"]
                            and (sample == "all_forward" or w["before_round1_snapshot"])]
                oos.append(dict(config_id=cid, family=cfg["family"], sample=sample, folds=len(selected),
                                **stats(selected), **uncertainty(selected, trials)))
    table(output, "config_windows.csv", window_rows)
    table(output, "ensemble_weights.csv", weights_rows)
    table(output, "ensemble_diagnostics.csv", ensemble_diagnostics(raw, windows))
    table(output, "oos_statistics.csv", oos)
    print(f"{len(cfgs)} fixed cases; {len(windows)-TRAIN} forward folds; {exe_count} audited baskets, "
          f"{leg_count} legs; zero holdout executions.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=OUT)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        parser.error("Use a new --out directory.")
    run(args.data, args.out)


if __name__ == "__main__":
    main()
