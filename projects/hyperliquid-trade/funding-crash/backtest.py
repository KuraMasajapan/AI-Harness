"""Walk-forward Hyperliquid perpetual backtest for funding contrarian + crash bounce.

The simulator is deliberately small and auditable rather than a generic trading engine.
It uses closed-candle signals and next-open execution, models taker fees, slippage,
hourly funding, isolated margin and a conservative intra-hour liquidation check.

Not financial advice. Past performance does not imply future results.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import multiprocessing as mp
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

HOUR_MS = 3_600_000


@dataclass(frozen=True)
class Params:
    crash_dd: float = -0.12
    crash_vol_z: float = 1.0
    crash_rsi: float = 35.0
    crash_hold: int = 24
    crash_tp: float = 0.10
    crash_sl: float = 0.07
    funding_z_extreme: float = 1.5
    funding_hold: int = 24
    leverage: float = 6.0
    risk_fraction: float = 0.45


@dataclass
class Position:
    coin: str
    side: int  # 1 long, -1 short
    entry_time: int
    entry_price: float
    margin: float
    notional: float
    qty: float
    reason: str
    max_hold: int
    tp: float | None = None
    sl: float | None = None


def rsi(close: pd.Series, periods: int = 14) -> pd.Series:
    delta = close.diff()
    gain = delta.clip(lower=0).ewm(alpha=1 / periods, adjust=False).mean()
    loss = (-delta.clip(upper=0)).ewm(alpha=1 / periods, adjust=False).mean()
    rs = gain / loss.replace(0, np.nan)
    return 100 - (100 / (1 + rs))


def load_market(data_dir: Path, coins: list[str]) -> dict[str, pd.DataFrame]:
    market: dict[str, pd.DataFrame] = {}
    for coin in coins:
        candles = pd.read_csv(data_dir / f"{coin.lower()}_candles_1h.csv")
        funding = pd.read_csv(data_dir / f"{coin.lower()}_funding_1h.csv")
        candles["timestamp"] = pd.to_datetime(candles["timestamp"], utc=True, format="mixed")
        funding["timestamp"] = pd.to_datetime(funding["timestamp"], utc=True, format="mixed")
        # Hyperliquid stamps each funding event a few milliseconds after the
        # hour boundary. That rate is computed from the premium observed during
        # the hour that just ended, so align it to the candle that accrues it:
        # boundary hour B belongs to candle [B-1h, B]. Keep a separate signal
        # rate. Both refer to the funding payment at this candle's close;
        # entries are approximated at the immediately following next-candle open.
        funding["funding_hour_ms"] = ((pd.to_numeric(funding["time"]) + HOUR_MS // 2) // HOUR_MS) * HOUR_MS
        funding["t"] = funding["funding_hour_ms"] - HOUR_MS
        funding_aligned = funding.groupby("t", as_index=False).agg({"fundingRate": "last", "premium": "last"})
        df = candles.merge(
            funding_aligned[["t", "fundingRate", "premium"]], on="t", how="left"
        ).sort_values("timestamp")
        df = df.rename(columns={"fundingRate": "cost_rate"})
        df["cost_rate"] = df["cost_rate"].fillna(0.0)
        df["fundingRate"] = df["cost_rate"]
        close = df["c"].astype(float)
        volume = df["v"].astype(float)
        df["ret24"] = close.pct_change(24)
        df["dd48"] = close / close.rolling(48, min_periods=10).max() - 1
        df["vol_z"] = (volume - volume.rolling(72, min_periods=24).mean()) / volume.rolling(72, min_periods=24).std()
        df["rsi14"] = rsi(close)
        df["fund_abs"] = df["fundingRate"].abs()
        fund_mean = df["fundingRate"].rolling(168, min_periods=72).mean()
        fund_std = df["fundingRate"].rolling(168, min_periods=72).std()
        df["funding_z"] = ((df["fundingRate"] - fund_mean) / fund_std.replace(0, np.nan)).replace([np.inf, -np.inf], 0).fillna(0)
        market[coin] = df.dropna(subset=["dd48", "vol_z", "rsi14", "funding_z"]).reset_index(drop=True)
    return market


def prepare_frames(market: dict[str, pd.DataFrame], start: pd.Timestamp, end: pd.Timestamp) -> dict[str, pd.DataFrame]:
    frames = {}
    for coin, df in market.items():
        part = df[(df.timestamp >= start) & (df.timestamp < end)].copy().reset_index(drop=True)
        if len(part) > 30:
            frames[coin] = part
    return frames


def signal_for(row: pd.Series, params: Params) -> tuple[int, str, int, float | None, float | None] | None:
    """Return (side, reason, hold, tp, sl) for a fully closed candle row."""
    crash = (
        row.dd48 <= params.crash_dd
        and row.vol_z >= params.crash_vol_z
        and row.rsi14 <= params.crash_rsi
    )
    if crash:
        return (1, "crash_bounce", params.crash_hold, params.crash_tp, params.crash_sl)
    if row.funding_z >= params.funding_z_extreme:
        return (-1, "positive_funding_contrarian", params.funding_hold, None, None)
    if row.funding_z <= -params.funding_z_extreme:
        return (1, "negative_funding_contrarian", params.funding_hold, None, None)
    return None


def close_position(pos: Position, exit_time: int, raw_price: float, reason: str, fee_rate: float, slippage_bps: float) -> tuple[float, dict[str, Any]]:
    slip = slippage_bps / 10_000
    exit_price = raw_price * (1 - pos.side * slip)
    gross_pnl = pos.qty * (exit_price - pos.entry_price) * pos.side
    fee = pos.notional * (exit_price / pos.entry_price) * fee_rate
    returned = max(0.0, pos.margin + gross_pnl - fee)
    return returned, {
        "coin": pos.coin,
        "side": "long" if pos.side == 1 else "short",
        "entry_time": pd.to_datetime(pos.entry_time, unit="ms", utc=True).isoformat(),
        "exit_time": pd.to_datetime(exit_time, unit="ms", utc=True).isoformat(),
        "entry_price": pos.entry_price,
        "exit_price": exit_price,
        "margin": pos.margin,
        "notional": pos.notional,
        "gross_pnl": gross_pnl,
        "exit_fee": fee,
        "returned": returned,
        "exit_reason": reason,
        "entry_reason": pos.reason,
    }


def simulate(
    market: dict[str, pd.DataFrame],
    params: Params,
    initial_equity: float = 100.0,
    taker_fee: float = 0.00035,
    slippage_bps: float = 3.0,
    maintenance_margin_fraction: float = 0.5,
) -> dict[str, Any]:
    """Simulate one shared-USDC isolated-margin account across the market frames.

    Row i forms a signal only after close. Execution happens at open of row i+1.
    Positions are isolated by margin allocation but share the same cash account.
    """
    if not market:
        raise ValueError("empty market")
    times = sorted(set().union(*[set(df.t.astype(int)) for df in market.values()]))
    by_coin_time = {coin: {int(r.t): r for r in df.itertuples()} for coin, df in market.items()}
    cash = float(initial_equity)
    positions: dict[str, Position] = {}
    trades: list[dict[str, Any]] = []
    equity_rows: list[dict[str, Any]] = []
    liquidations = 0
    costs = {"entry_fees": 0.0, "exit_fees": 0.0, "funding_paid": 0.0}

    for t in times:
        # 1) entries: use the prior completed hour's signal and this hour's open.
        prior_t = t - HOUR_MS
        for coin, rows in by_coin_time.items():
            if coin in positions:
                continue
            row = rows.get(t)
            prior = rows.get(prior_t)
            if row is None or prior is None:
                continue
            sig = signal_for(pd.Series(prior._asdict()), params)
            if sig is None:
                continue
            side, reason, hold, tp, sl = sig
            mark_equity = cash + sum(p.margin for p in positions.values())
            margin = min(cash * 0.98, mark_equity * params.risk_fraction)
            if margin < 5:
                continue
            notional = margin * params.leverage
            entry = float(row.o) * (1 + side * slippage_bps / 10_000)
            entry_fee = notional * taker_fee
            if entry_fee + margin > cash:
                continue
            cash -= margin + entry_fee
            costs["entry_fees"] += entry_fee
            positions[coin] = Position(
                coin=coin,
                side=side,
                entry_time=t,
                entry_price=entry,
                margin=margin,
                notional=notional,
                qty=notional / entry,
                reason=reason,
                max_hold=hold,
                tp=tp,
                sl=sl,
            )

        # 2) mark positions (including new entries); liquidations and exits use this hour's prices.
        for coin, pos in list(positions.items()):
            row = by_coin_time.get(coin, {}).get(t)
            if row is None:
                continue
            exit_reason = None
            raw_exit = float(row.c)
            age_hours = int((t - pos.entry_time) / HOUR_MS) + 1

            # Intrabar protective exits happen before the hourly funding boundary.
            # OHLC bars do not reveal which boundary was hit first; use the
            # conservative loss-first ordering when both are inside one candle.
            if pos.side == 1:
                if pos.sl is not None and float(row.l) <= pos.entry_price * (1 - pos.sl):
                    exit_reason, raw_exit = "stop_loss", pos.entry_price * (1 - pos.sl)
                elif pos.tp is not None and float(row.h) >= pos.entry_price * (1 + pos.tp):
                    exit_reason, raw_exit = "take_profit", pos.entry_price * (1 + pos.tp)

            # Liquidation is intrabar and precedes the funding timestamp too.
            maintenance_buffer = pos.margin * (1 - maintenance_margin_fraction)
            adverse_long = pos.entry_price * (1 - maintenance_buffer / pos.notional)
            adverse_short = pos.entry_price * (1 + maintenance_buffer / pos.notional)
            liquidation_price = adverse_long if pos.side == 1 else adverse_short
            liquidated = (pos.side == 1 and float(row.l) <= adverse_long) or (pos.side == -1 and float(row.h) >= adverse_short)
            if exit_reason is None and liquidated:
                exit_reason, raw_exit = "liquidation", liquidation_price

            if exit_reason:
                returned, rec = close_position(pos, t, raw_exit, exit_reason, taker_fee, slippage_bps)
                rec["funding_paid_cumulative_note"] = "no end-of-hour funding for positions closed intrabar in this candle"
                cash += returned
                trades.append(rec)
                costs["exit_fees"] += float(rec["exit_fee"])
                liquidations += int(exit_reason == "liquidation")
                del positions[coin]
                continue

            # Funding uses this hour's realized rate and is charged on notional
            # only for positions still open at the hourly boundary. In isolated
            # margin it debits/credits position collateral, not unallocated cash.
            funding_payment = pos.side * pos.notional * float(row.cost_rate)
            pos.margin -= funding_payment
            costs["funding_paid"] += funding_payment

            if age_hours >= pos.max_hold:
                returned, rec = close_position(pos, t, raw_exit, "max_hold", taker_fee, slippage_bps)
                rec["funding_paid_cumulative_note"] = "hourly funding already applied to isolated position margin"
                cash += returned
                trades.append(rec)
                costs["exit_fees"] += float(rec["exit_fee"])
                del positions[coin]

        equity = cash
        for coin, pos in positions.items():
            row = by_coin_time.get(coin, {}).get(t)
            if row is not None:
                equity += pos.margin + pos.qty * (float(row.c) - pos.entry_price) * pos.side
        equity_rows.append({"t": t, "timestamp": pd.to_datetime(t, unit="ms", utc=True).isoformat(), "equity": equity, "cash": cash, "open_positions": len(positions)})

    # Force-close at final available close for a realized audit trail.
    final_t = times[-1]
    for coin, pos in list(positions.items()):
        row = by_coin_time.get(coin, {}).get(final_t)
        if row is None:
            frame = market[coin].iloc[-1]
            final_price = float(frame.c)
            final_t = int(frame.t)
        else:
            final_price = float(row.c)
        returned, rec = close_position(pos, final_t, final_price, "end_of_window", taker_fee, slippage_bps)
        cash += returned
        trades.append(rec)
        costs["exit_fees"] += float(rec["exit_fee"])
        del positions[coin]

    equity_df = pd.DataFrame(equity_rows)
    final_equity = cash
    returns = equity_df.equity.pct_change().dropna() if len(equity_df) else pd.Series(dtype=float)
    running_max = equity_df.equity.cummax() if len(equity_df) else pd.Series(dtype=float)
    max_dd = float(((equity_df.equity / running_max) - 1).min()) if len(equity_df) else 0.0
    total_return = final_equity / initial_equity - 1
    sharpe = float(np.sqrt(24 * 365) * returns.mean() / returns.std()) if len(returns) > 2 and returns.std() > 0 else 0.0
    return {
        "initial_equity": initial_equity,
        "final_equity": final_equity,
        "total_return": total_return,
        "max_drawdown": max_dd,
        "sharpe_hourly": sharpe,
        "trades": len(trades),
        "liquidations": liquidations,
        "costs": costs,
        "trade_log": trades,
        "equity_curve": equity_rows,
    }


def score_result(result: dict[str, Any]) -> float:
    if result["trades"] < 3:
        return -999 + result["total_return"]
    # Primarily select positive compounded return, penalize deep drawdown and liquidation.
    return result["total_return"] - 0.5 * abs(min(0, result["max_drawdown"])) - 0.08 * result["liquidations"]


def parameter_grid() -> list[Params]:
    values = []
    for crash_dd, crash_rsi, crash_hold, funding_z_extreme, funding_hold, leverage, risk_fraction in itertools.product(
        [-0.08, -0.14], [35, 45], [18, 36], [1.2, 1.8], [24], [4.0, 8.0], [0.45, 0.65]
    ):
        values.append(Params(
            crash_dd=crash_dd,
            crash_vol_z=0.8,
            crash_rsi=crash_rsi,
            crash_hold=crash_hold,
            crash_tp=0.10,
            crash_sl=0.07,
            funding_z_extreme=funding_z_extreme,
            funding_hold=funding_hold,
            leverage=leverage,
            risk_fraction=risk_fraction,
        ))
    return values


_EVAL_CONTEXT: dict[str, Any] = {}


def init_eval_worker(market: dict[str, pd.DataFrame], initial_equity: float, taker_fee: float, slippage_bps: float, maintenance_margin_fraction: float) -> None:
    _EVAL_CONTEXT.update({
        "market": market,
        "initial_equity": initial_equity,
        "taker_fee": taker_fee,
        "slippage_bps": slippage_bps,
        "maintenance_margin_fraction": maintenance_margin_fraction,
    })


def eval_params_worker(params: Params) -> tuple[float, Params, dict[str, Any]]:
    ctx = _EVAL_CONTEXT
    try:
        res = simulate(ctx["market"], params, ctx["initial_equity"], ctx["taker_fee"], ctx["slippage_bps"], ctx["maintenance_margin_fraction"])
        return (score_result(res), params, res)
    except Exception:
        return (-10_000.0, params, {"trades": 0, "liquidations": 0, "total_return": -1, "max_drawdown": -1})


def walk_forward(market: dict[str, pd.DataFrame], train_days: int, test_days: int, initial_equity: float, taker_fee: float, slippage_bps: float, maintenance_margin_fraction: float) -> dict[str, Any]:
    all_start = min(df.timestamp.min() for df in market.values())
    all_end = max(df.timestamp.max() for df in market.values())
    folds = []
    grid = parameter_grid()
    cursor = all_start
    fold_no = 0
    while cursor + pd.Timedelta(days=train_days) + pd.Timedelta(days=14) <= all_end:
        train_start = cursor
        train_end = cursor + pd.Timedelta(days=train_days)
        test_end = min(train_end + pd.Timedelta(days=test_days), all_end)
        train_market = prepare_frames(market, train_start, train_end)
        test_market = prepare_frames(market, train_end, test_end)
        workers = min(4, mp.cpu_count())
        with mp.Pool(
            processes=workers,
            initializer=init_eval_worker,
            initargs=(train_market, initial_equity, taker_fee, slippage_bps, maintenance_margin_fraction),
        ) as pool:
            ranked = pool.map(eval_params_worker, grid, chunksize=4)
        if not ranked:
            break
        ranked.sort(key=lambda x: x[0], reverse=True)
        best_score, best_params, train_result = ranked[0]
        test_result = simulate(test_market, best_params, initial_equity, taker_fee, slippage_bps, maintenance_margin_fraction)
        folds.append({
            "fold": fold_no,
            "train_start": train_start.isoformat(),
            "train_end": train_end.isoformat(),
            "test_end": test_end.isoformat(),
            "params": asdict(best_params),
            "train": {k: train_result[k] for k in ["final_equity", "total_return", "max_drawdown", "sharpe_hourly", "trades", "liquidations", "costs"]},
            "test": {k: test_result[k] for k in ["final_equity", "total_return", "max_drawdown", "sharpe_hourly", "trades", "liquidations", "costs"]},
            "test_trade_log": test_result["trade_log"],
            "test_equity_curve": test_result["equity_curve"],
            "train_score": best_score,
        })
        cursor = train_end
        fold_no += 1
    return {"folds": folds, "grid_size": len(grid)}


def stitch_oos(folds: list[dict[str, Any]], initial_equity: float) -> dict[str, Any]:
    if not folds:
        return {"final_equity": initial_equity, "total_return": 0.0, "trades": 0, "liquidations": 0, "max_drawdown": 0.0}
    equity_parts = []
    trades = []
    scale = initial_equity
    running_equity = initial_equity
    worst_dd = 0.0
    peak = initial_equity
    for fold in folds:
        curve = pd.DataFrame(fold["test_equity_curve"])
        if curve.empty:
            continue
        returns = curve.equity / initial_equity
        for ts, ratio in zip(curve.timestamp, returns):
            running_equity = scale * float(ratio)
            peak = max(peak, running_equity)
            worst_dd = min(worst_dd, running_equity / peak - 1)
            equity_parts.append({"timestamp": ts, "equity": running_equity, "fold": fold["fold"]})
        scale *= float(fold["test"]["final_equity"] / initial_equity)
        trades.extend(fold["test_trade_log"])
    final_equity = scale
    return {
        "final_equity": final_equity,
        "total_return": final_equity / initial_equity - 1,
        "trades": len(trades),
        "liquidations": sum(f["test"]["liquidations"] for f in folds),
        "max_drawdown": worst_dd,
        "equity_curve": equity_parts,
        "trade_log": trades,
    }


def write_report(out_dir: Path, result: dict[str, Any], config: dict[str, Any]) -> None:
    folds = result["walk_forward"]["folds"]
    oos = result["oos"]
    attribution: dict[str, dict[str, float]] = {}
    for trade in oos.get("trade_log", []):
        bucket = attribution.setdefault(trade.get("entry_reason", "unknown"), {"count": 0, "gross_pnl": 0.0})
        bucket["count"] += 1
        bucket["gross_pnl"] += float(trade.get("gross_pnl", 0.0))
    lines = [
        "# Hyperliquid funding/crash-bounce walk-forward report",
        "",
        "This is a research backtest, not a profitability promise. Results include hourly funding, taker fees, slippage and isolated liquidation checks.",
        "",
        "## Assumptions",
        f"- Initial bankroll: ${config['initial_equity_usdc']:.2f} USDC",
        f"- Fees: maker {config['maker_fee']:.4%}, taker {config['taker_fee']:.4%}; this strategy uses taker fills for every entry/exit",
        f"- Slippage: {config['slippage_bps']} bps per fill",
        f"- Leverage cap in grid: up to 8x; isolated margin liquidation check uses conservative maintenance buffer fraction {config['maintenance_margin_fraction']}",
        "- Signals are formed only on closed hourly candles and executed at the next hour open.",
        "- Funding is charged/received hourly at Hyperliquid's observed funding rate while the position is open.",
        "",
        "## Data coverage",
        f"- Market rows span {result['data_start'][:10]} to {result['data_end'][:10]} after feature warm-up; Hyperliquid's candle endpoint retained about 5,000 hourly candles at download time, so coverage is roughly seven months even though funding history extends further.",
        "",
        "## Out-of-sample result",
        f"- Stitched OOS final equity: **${oos['final_equity']:.2f}** ({oos['total_return']:.2%})",
        f"- Trades: {oos['trades']}; liquidations: {oos['liquidations']}; worst stitched drawdown: {oos['max_drawdown']:.2%}",
        "",
        "| fold | train period | test end | test return | test trades | test liquidations | params |",
        "|---:|---|---|---:|---:|---:|---|",
    ]
    for f in folds:
        params = f["params"]
        compact = f"dd {params['crash_dd']:.0%}, rsi {params['crash_rsi']}, fh {params['funding_hold']}h, fz {params['funding_z_extreme']:.1f}, lev {params['leverage']:.0f}x"
        lines.append(f"| {f['fold']} | {f['train_start'][:10]}→{f['train_end'][:10]} | {f['test_end'][:10]} | {f['test']['total_return']:.2%} | {f['test']['trades']} | {f['test']['liquidations']} | {compact} |")
    lines += [
        "",
        "## Gross price-PnL attribution (before exit fees and funding)",
    ]
    for reason, bucket in sorted(attribution.items()):
        lines.append(f"- {reason}: {int(bucket['count'])} trades, gross price PnL ${bucket['gross_pnl']:.2f}")
    lines += [
        "",
        "## Cost drag per independent $100 test fold",
    ]
    for f in folds:
        c = f["test"].get("costs", {})
        lines.append(f"- fold {f['fold']}: entry fees ${c.get('entry_fees', 0):.2f}, exit fees ${c.get('exit_fees', 0):.2f}, net funding paid ${c.get('funding_paid', 0):.2f}")
    lines += [
        "",
        "## Honest interpretation",
    ]
    if oos["total_return"] <= 0:
        lines.append("- **The combined OOS result is not profitable after costs.** The tested patterns should not be traded live on this evidence.")
    else:
        lines.append("- The stitched OOS result is positive, but this does **not** establish a repeatable edge: the test uses only three large perps, grid search can still overfit fold-by-fold, and liquidation modelling is approximate.")
    lines += [
        "- Hyperliquid funding history is hourly and real; however fills are simulated from OHLC candles, so queue position, spread, partial fills and exact maintenance-margin rules are not fully represented.",
        "- The crash-bounce signal is rare by design; even 100+ total OOS trades are concentrated in a few market episodes and do not establish statistical robustness.",
        "- Positive funding contrarian shorts can be structurally dangerous in violent squeezes; high leverage makes liquidation risk non-linear.",
        "",
        "Generated files: `walk_forward_results.json`, `oos_equity.csv`, `oos_trades.csv`.",
    ]
    (out_dir / "REPORT.md").write_text("\n".join(lines) + "\n")


def run(data_dir: Path, out_dir: Path, config: dict[str, Any]) -> dict[str, Any]:
    coins = config.get("coins", ["BTC", "ETH", "SOL"])
    market = load_market(data_dir, coins)
    wf = walk_forward(
        market,
        train_days=int(config.get("train_days", 90)),
        test_days=int(config.get("test_days", 30)),
        initial_equity=float(config.get("initial_equity_usdc", 100)),
        taker_fee=float(config.get("taker_fee", 0.00035)),
        slippage_bps=float(config.get("slippage_bps", 3)),
        maintenance_margin_fraction=float(config.get("maintenance_margin_fraction", 0.5)),
    )
    oos = stitch_oos(wf["folds"], float(config.get("initial_equity_usdc", 100)))
    result = {"config": config, "walk_forward": wf, "oos": oos, "data_start": min(df.timestamp.min() for df in market.values()).isoformat(), "data_end": max(df.timestamp.max() for df in market.values()).isoformat()}
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "walk_forward_results.json").write_text(json.dumps(result, indent=2, default=str))
    pd.DataFrame(oos.get("equity_curve", [])).to_csv(out_dir / "oos_equity.csv", index=False)
    pd.DataFrame(oos.get("trade_log", [])).to_csv(out_dir / "oos_trades.csv", index=False)
    write_report(out_dir, result, config)
    print(f"folds={len(wf['folds'])} oos_return={oos['total_return']:.2%} final=${oos['final_equity']:.2f} trades={oos['trades']} liquidations={oos['liquidations']}")
    print(f"report: {out_dir / 'REPORT.md'}")
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data")
    parser.add_argument("--out", default="results")
    parser.add_argument("--config", default="config.example.json")
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_text())
    run(Path(args.data), Path(args.out), config)


if __name__ == "__main__":
    main()
