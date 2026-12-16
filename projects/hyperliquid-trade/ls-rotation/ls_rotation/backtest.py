"""Cross-sectional long/short rotation research and walk-forward backtest."""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from .data import load_dataset


@dataclass(frozen=True)
class StrategyParams:
    # Defaults are the latest frozen walk-forward configuration from the
    # 210-day research window documented in artifacts/backtest/RESULTS.md.
    lookback_hours: int = 168
    rebalance_hours: int = 48
    legs: int = 3
    gross_leverage: float = 2.5
    position_leverage: float = 3.0
    taker_fee: float = 0.00035
    slippage: float = 0.0005
    liquidation_fee: float = 0.005
    max_margin_usage: float = 0.80
    min_order_notional: float = 5.0
    min_hourly_dollar_volume: float = 20_000.0


def _annualization(index: pd.DatetimeIndex) -> float:
    if len(index) < 2:
        return 24 * 365
    seconds = max((index[-1] - index[0]).total_seconds() / max(len(index) - 1, 1), 1)
    return 365.25 * 24 * 3600 / seconds


def performance_metrics(index: pd.DatetimeIndex, equity: np.ndarray, extras: dict[str, float] | None = None) -> dict[str, float]:
    equity = np.asarray(equity, dtype=float)
    rets = np.diff(equity) / np.maximum(equity[:-1], 1e-9)
    ann = _annualization(index)
    total_return = equity[-1] / equity[0] - 1 if len(equity) else 0.0
    sharpe = float(np.nanmean(rets) / np.nanstd(rets) * math.sqrt(ann)) if len(rets) and np.nanstd(rets) > 0 else 0.0
    peak = np.maximum.accumulate(equity)
    dd = equity / np.maximum(peak, 1e-9) - 1
    out = {
        "start_equity": float(equity[0]),
        "final_equity": float(equity[-1]),
        "total_return": float(total_return),
        "annualized_return": float((equity[-1] / equity[0]) ** (ann / max(len(equity) - 1, 1)) - 1) if len(equity) > 1 and equity[-1] > 0 else -1.0,
        "sharpe": sharpe,
        "max_drawdown": float(np.nanmin(dd)) if len(dd) else 0.0,
        "hours": int(len(equity)),
    }
    if extras:
        out.update({k: float(v) for k, v in extras.items()})
    return out


def build_features(frames: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    close = frames["close"]
    logp = np.log(close.where(close > 0))
    ret1 = close.pct_change(fill_method=None)
    features = {
        "logp": logp,
        "vol": ret1.rolling(720, min_periods=120).std() * math.sqrt(24 * 365),
        "liquidity": frames["dollar_volume"].rolling(168, min_periods=48).median(),
    }
    return features


def target_quantities(
    row: int,
    prices: np.ndarray,
    features: dict[str, pd.DataFrame],
    params: StrategyParams,
    equity: float,
    max_leverage: np.ndarray,
    sz_decimals: np.ndarray | None = None,
) -> np.ndarray:
    """Return target signed base quantities using information through decision row ``row``."""
    n = len(prices)
    qty = np.zeros(n)
    if row < params.lookback_hours or equity <= 0:
        return qty
    logp = features["logp"].to_numpy(dtype=float)
    momentum = logp[row] - logp[row - params.lookback_hours]
    vol = features["vol"].to_numpy(dtype=float)[row]
    liq = features["liquidity"].to_numpy(dtype=float)[row]
    valid = np.isfinite(momentum) & np.isfinite(vol) & np.isfinite(prices) & (prices > 0) & (vol > 0) & (liq >= params.min_hourly_dollar_volume)
    if valid.sum() < params.legs * 2:
        return qty
    order = np.argsort(np.where(valid, momentum, np.inf))
    shorts = order[: params.legs]
    long_order = np.argsort(np.where(valid, momentum, -np.inf))[::-1]
    longs = long_order[: params.legs]
    chosen = np.concatenate([longs, shorts])
    sides = np.concatenate([np.ones(len(longs)), -np.ones(len(shorts))])
    invvol = 1.0 / np.maximum(vol[chosen], 0.15)
    # High-risk profile: concentration is intentional. With only 2-3 legs per
    # side, an additional per-leg cap would silently make the gross-leverage
    # parameter meaningless, so inverse-volatility weights are left intact.
    side_gross = params.gross_leverage / 2.0
    targets = np.zeros(len(chosen))
    for mask in [sides > 0, sides < 0]:
        idx = np.where(mask)[0]
        w = invvol[idx] / invvol[idx].sum() * side_gross
        targets[idx] = w
    notionals = targets * sides * equity
    # Isolated margin is real capital. Scale the whole target down when the
    # requested gross would consume more than the high-risk margin budget.
    # This matters most when low-max-leverage altcoins enter the portfolio.
    effective_leverage = np.minimum(max_leverage[chosen], params.position_leverage)
    required_margin = np.sum(np.abs(notionals) / np.maximum(effective_leverage, 1.0))
    margin_budget = equity * params.max_margin_usage
    if required_margin > margin_budget and required_margin > 0:
        notionals *= margin_budget / required_margin
    # Tiny positions are uneconomic/invalid.
    too_small = np.abs(notionals) < params.min_order_notional
    notionals[too_small] = 0.0
    qty[chosen] = notionals / prices[chosen]
    if sz_decimals is not None:
        # Hyperliquid sizes have asset-specific decimal precision. Truncate
        # toward zero rather than rounding up exposure the account cannot support.
        for j in range(n):
            if qty[j] != 0:
                factor = 10.0 ** int(sz_decimals[j])
                qty[j] = math.trunc(float(qty[j]) * factor) / factor
                if abs(qty[j] * prices[j]) < params.min_order_notional:
                    qty[j] = 0.0
    return qty


def liquidation_price(entry: float, qty: float, margin: float, maintenance_rate: float) -> float:
    """Approximate isolated liquidation price for a linear perpetual position.

    ``qty`` is signed. The trigger is margin + unrealized <= maintenance_margin.
    Hyperliquid's exact maintenance tiers are asset-specific; this transparent
    small-position approximation uses half the initial margin rate at maximum leverage.
    """
    if qty == 0 or entry <= 0:
        return np.nan
    side = 1.0 if qty > 0 else -1.0
    q = abs(qty)
    denom = q * (maintenance_rate - side)
    if abs(denom) < 1e-12:
        return np.nan
    return (margin - side * q * entry) / denom


def simulate(
    frames: dict[str, pd.DataFrame],
    params: StrategyParams,
    bankroll: float = 100.0,
    start: pd.Timestamp | None = None,
    end: pd.Timestamp | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame, dict[str, float]]:
    close_df = frames["close"]
    if start is not None:
        close_df = close_df.loc[close_df.index >= start]
    if end is not None:
        close_df = close_df.loc[close_df.index <= end]
    index = close_df.index
    coins = list(close_df.columns)
    full_close = frames["close"][coins].to_numpy(dtype=float)
    close = frames["close"].reindex(index)[coins].to_numpy(dtype=float)
    openp = frames["open"].reindex(index)[coins].to_numpy(dtype=float)
    high = frames["high"].reindex(index)[coins].to_numpy(dtype=float)
    low = frames["low"].reindex(index)[coins].to_numpy(dtype=float)
    funding = frames["funding"].reindex(index)[coins].fillna(0.0).to_numpy(dtype=float)
    meta = frames["meta"].reindex(coins)
    maxlev = meta["max_leverage"].fillna(1).to_numpy(dtype=float)
    szdec = meta["sz_decimals"].fillna(0).to_numpy(dtype=int)
    features = build_features({**frames, "close": frames["close"][coins]})
    # Restrict feature frames to the same simulation index but preserve prior rows for lookback:
    # callers pass full frames, so build_features is full-length; map row positions globally.
    full_index = frames["close"].index
    global_rows = full_index.get_indexer(index)
    n_assets = len(coins)

    cash = float(bankroll)
    qty = np.zeros(n_assets)
    entry = np.full(n_assets, np.nan)
    margin = np.zeros(n_assets)
    effective_leverage = np.minimum(maxlev, params.position_leverage)
    # Hyperliquid documentation describes maintenance margin as half of the
    # initial margin at the asset's maximum leverage, not half of whatever
    # lower isolated leverage the trader selected. Use that public rule as the
    # approximation; exact tier transitions remain outside this candle model.
    maintenance = np.minimum(0.5 / np.maximum(maxlev, 1.0), 0.25)

    equity_curve: list[float] = []
    events: list[dict[str, object]] = []
    fee_paid = funding_paid = liquidation_losses = turnover = 0.0
    liquidation_count = 0
    # Features are computed on the full downloaded history even when simulate()
    # is given a later train/test boundary. Therefore a train or test slice can
    # trade immediately; it does not need to burn another lookback warmup inside
    # the evaluation window. The first executable global row is one bar after a
    # complete decision row.
    first_valid = params.lookback_hours + 1
    started = False
    last_rebalance_row: int | None = None

    for local_i, ts in enumerate(index):
        gi = int(global_rows[local_i])
        if gi < first_valid or local_i == 0:
            equity_curve.append(cash + float(np.nansum(qty * close[local_i])))
            continue
        can_rebalance = (last_rebalance_row is None or gi - last_rebalance_row >= params.rebalance_hours)
        if can_rebalance:
            decision_row = gi - 1
            eq_mark = cash + float(np.nansum(qty * openp[local_i]))
            target = target_quantities(decision_row, full_close[gi - 1], features, params, eq_mark, maxlev, szdec)
            # Execute at the next open. This is the no-lookahead boundary.
            delta = target - qty
            px = openp[local_i].copy()
            tradable = np.isfinite(px) & (px > 0)
            target[~tradable] = 0.0
            delta = target - qty
            trade_notional = np.abs(delta) * px
            small = trade_notional < params.min_order_notional
            # Allow full closes even when small; block only small residual/increase orders.
            small_increase = small & (np.abs(target) > 0)
            target[small_increase] = qty[small_increase]
            delta = target - qty
            side = np.sign(delta)
            effective_px = px * (1.0 + side * params.slippage)
            traded = np.abs(delta) > 0
            if np.any(traded):
                notional = np.abs(delta[traded]) * px[traded]
                fees = float(np.sum(notional) * params.taker_fee)
                cash -= float(np.sum(delta[traded] * effective_px[traded])) + fees
                fee_paid += fees
                turnover += float(np.sum(notional))
                for j in np.where(traded)[0]:
                    events.append(
                        {
                            "timestamp": ts.isoformat(),
                            "coin": coins[j],
                            "event": "rebalance",
                            "side": "buy" if delta[j] > 0 else "sell",
                            "qty_delta": float(delta[j]),
                            "price": float(effective_px[j]),
                            "notional": float(abs(delta[j]) * px[j]),
                            "fee": float(abs(delta[j]) * px[j] * params.taker_fee),
                        }
                    )
            qty = target
            entry = np.where(np.abs(qty) > 0, openp[local_i], np.nan)
            margin = np.abs(qty * openp[local_i]) / np.maximum(effective_leverage, 1.0)
            last_rebalance_row = gi
            started = True

        # Conservative intrabar isolated liquidation scan after any rebalance.
        for j in range(n_assets):
            if qty[j] == 0 or not np.isfinite(entry[j]):
                continue
            lp = liquidation_price(float(entry[j]), float(qty[j]), float(margin[j]), float(maintenance[j]))
            if not np.isfinite(lp) or lp <= 0:
                continue
            hit = (qty[j] > 0 and low[local_i, j] <= lp) or (qty[j] < 0 and high[local_i, j] >= lp)
            if not hit:
                continue
            # Liquidation fills are assumed worse than the trigger by the slippage parameter.
            fill = lp * (1.0 - params.slippage if qty[j] > 0 else 1.0 + params.slippage)
            delta = -qty[j]
            notional = abs(delta) * fill
            fee = notional * (params.taker_fee + params.liquidation_fee)
            cash -= delta * fill + fee
            fee_paid += fee
            liquidation_count += 1
            liquidation_losses += min(float(margin[j]), notional)
            events.append(
                {
                    "timestamp": ts.isoformat(),
                    "coin": coins[j],
                    "event": "liquidation",
                    "side": "buy" if delta > 0 else "sell",
                    "qty_delta": float(delta),
                    "price": float(fill),
                    "notional": float(notional),
                    "fee": float(fee),
                }
            )
            qty[j] = 0.0
            entry[j] = np.nan
            margin[j] = 0.0

        # Hourly funding: positive rate means longs pay shorts; negative means shorts pay longs.
        hour_funding = qty * close[local_i] * funding[local_i]
        hour_funding = np.where(np.isfinite(hour_funding), hour_funding, 0.0)
        cash -= float(np.sum(hour_funding))
        funding_paid += float(np.sum(hour_funding))

        equity = cash + float(np.nansum(qty * close[local_i]))
        equity_curve.append(equity)
        if equity <= 0:
            events.append({"timestamp": ts.isoformat(), "coin": "PORTFOLIO", "event": "ruin", "side": "", "qty_delta": 0.0, "price": 0.0, "notional": 0.0, "fee": 0.0})
            break

    used_index = index[: len(equity_curve)]
    eq = pd.DataFrame({"timestamp": used_index, "equity": equity_curve}).set_index("timestamp")
    ev = pd.DataFrame(events)
    extras = {
        "fees_paid": fee_paid,
        "net_funding_paid": funding_paid,
        "turnover_notional": turnover,
        "liquidations": float(liquidation_count),
        "liquidation_loss_mark": liquidation_losses,
    }
    metrics = performance_metrics(used_index, np.asarray(equity_curve), extras)
    metrics["started"] = float(started)
    return eq, ev, metrics


def walk_forward(
    frames: dict[str, pd.DataFrame],
    bankroll: float = 100.0,
    train_days: int = 90,
    test_days: int = 30,
) -> dict[str, object]:
    close = frames["close"].dropna(axis=1, how="all")
    frames = {**frames, "close": close}
    first_time = close.index[0] + pd.Timedelta(days=30)  # enough history for the longest candidate lookback
    last_time = close.index[-1]
    grid = []
    for lookback in [168, 336, 720]:
        for rebalance in [24, 48]:
            for legs in [2, 3]:
                for gross in [1.5, 2.5, 4.0]:
                    for position_leverage in [3.0, 5.0]:
                        grid.append(
                            StrategyParams(
                                lookback_hours=lookback,
                                rebalance_hours=rebalance,
                                legs=legs,
                                gross_leverage=gross,
                                position_leverage=position_leverage,
                            )
                        )

    folds = []
    fold_no = 0
    # Rolling walk-forward: each train window ends at the test boundary, then both
    # windows move forward by one test period. This produces multiple genuine OOS folds.
    test_start = first_time + pd.Timedelta(days=train_days)
    oos_curves = []
    oos_events = []
    while test_start + pd.Timedelta(days=14) < last_time:
        train_start = test_start - pd.Timedelta(days=train_days)
        train_end = test_start
        test_end = min(test_start + pd.Timedelta(days=test_days), last_time)
        train_metrics = []
        for p in grid:
            _, _, m = simulate(frames, p, bankroll=bankroll, start=train_start, end=train_end)
            # Robustness-first selection: positive compounding matters, but deep drawdowns and churn are penalized.
            score = m["sharpe"] + 2.0 * m["total_return"] + 2.0 * m["max_drawdown"] - 0.2 * m["liquidations"]
            train_metrics.append((score, p, m))
        train_metrics.sort(key=lambda x: x[0], reverse=True)
        score, best, tm = train_metrics[0]
        eq, ev, om = simulate(frames, best, bankroll=bankroll, start=train_end, end=test_end)
        fold = {
            "fold": fold_no,
            "train_start": str(train_start),
            "train_end": str(train_end),
            "test_end": str(test_end),
            "params": asdict(best),
            "train_metrics": tm,
            "oos_metrics": om,
            "selection_score": score,
        }
        folds.append(fold)
        eq2 = eq.reset_index()
        eq2["fold"] = fold_no
        oos_curves.append(eq2)
        if not ev.empty:
            ev2 = ev.copy()
            ev2["fold"] = fold_no
            oos_events.append(ev2)
        fold_no += 1
        test_start = test_end

    curves = pd.concat(oos_curves, ignore_index=True) if oos_curves else pd.DataFrame()
    events = pd.concat(oos_events, ignore_index=True) if oos_events else pd.DataFrame()
    # Fold-level compounding is the true OOS result; each test segment starts with the same $100 bankroll,
    # so aggregate both mean fold result and compounded fold return.
    fold_returns = [f["oos_metrics"]["total_return"] for f in folds]
    compounded = float(np.prod([1.0 + r for r in fold_returns]) - 1.0) if fold_returns else 0.0
    mean_return = float(np.mean(fold_returns)) if fold_returns else 0.0
    agg = {
        "folds": len(folds),
        "mean_fold_return": mean_return,
        "compounded_fold_return": compounded,
        "mean_fold_sharpe": float(np.mean([f["oos_metrics"]["sharpe"] for f in folds])) if folds else 0.0,
        "worst_fold_return": float(np.min(fold_returns)) if fold_returns else 0.0,
        "worst_fold_max_drawdown": float(np.min([f["oos_metrics"]["max_drawdown"] for f in folds])) if folds else 0.0,
        "total_liquidations": int(sum(f["oos_metrics"]["liquidations"] for f in folds)) if folds else 0,
    }
    return {"folds": folds, "aggregate": agg, "curves": curves, "events": events}


def run(out_dir: str | Path, data_dir: str | Path, bankroll: float = 100.0) -> dict[str, object]:
    frames = load_dataset(data_dir)
    result = walk_forward(frames, bankroll=bankroll)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    # Keep the small dataset manifest/universe beside the results so the exact
    # research window and selection are auditable without committing raw data.
    import shutil

    for name in ["manifest.csv", "universe.csv"]:
        src = Path(data_dir) / name
        if src.exists():
            shutil.copyfile(src, out / name)
    result["curves"].to_csv(out / "walkforward_oos_equity.csv", index=False)
    result["events"].to_csv(out / "walkforward_oos_events.csv", index=False)
    serializable = {k: v for k, v in result.items() if k not in {"curves", "events"}}
    (out / "walkforward_results.json").write_text(json.dumps(serializable, indent=2), encoding="utf-8")

    # Also run the most frequently selected parameters as one continuous OOS-style reference.
    if result["folds"]:
        key_count: dict[tuple, int] = {}
        param_by_key = {}
        for f in result["folds"]:
            p = f["params"]
            key = (p["lookback_hours"], p["rebalance_hours"], p["legs"], p["gross_leverage"], p["position_leverage"])
            key_count[key] = key_count.get(key, 0) + 1
            param_by_key[key] = p
        key = max(key_count, key=key_count.get)
        p = StrategyParams(**{**param_by_key[key]})
        first_test = pd.Timestamp(result["folds"][0]["train_end"])
        last_test = pd.Timestamp(result["folds"][-1]["test_end"])
        eq, ev, metrics = simulate(frames, p, bankroll=bankroll, start=first_test, end=last_test)
        eq.reset_index().to_csv(out / "continuous_reference_equity.csv", index=False)
        ev.to_csv(out / "continuous_reference_events.csv", index=False)
        (out / "continuous_reference_metrics.json").write_text(json.dumps({"params": asdict(p), "metrics": metrics}, indent=2), encoding="utf-8")

        # Bear-market context: compare the same OOS span with simple buy-and-hold.
        bench: dict[str, float] = {}
        span_close = frames["close"].loc[first_test:last_test]
        for coin in ["BTC", "ETH", "SOL"]:
            if coin in span_close.columns:
                series = span_close[coin].dropna()
                if len(series) > 1:
                    bench[f"{coin}_buy_hold_return"] = float(series.iloc[-1] / series.iloc[0] - 1)
        rets = []
        for coin in span_close.columns:
            series = span_close[coin].dropna()
            if len(series) > 1:
                rets.append(float(series.iloc[-1] / series.iloc[0] - 1))
        if rets:
            bench["universe_mean_buy_hold_return"] = float(np.mean(rets))
        (out / "benchmark_metrics.json").write_text(json.dumps(bench, indent=2), encoding="utf-8")

        from .report import generate_report

        generate_report(out)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/hyperliquid_210d")
    parser.add_argument("--out", default="artifacts/backtest")
    parser.add_argument("--bankroll", type=float, default=100.0)
    args = parser.parse_args()
    result = run(args.out, args.data, args.bankroll)
    print(json.dumps(result["aggregate"], indent=2))


if __name__ == "__main__":
    main()
