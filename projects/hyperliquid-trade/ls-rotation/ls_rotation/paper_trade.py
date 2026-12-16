"""Runnable Hyperliquid paper trader for the cross-sectional rotation strategy.

This uses only public market data. It never signs or sends exchange orders.
"""
from __future__ import annotations

import argparse
import csv
import json
import time
from dataclasses import asdict
from pathlib import Path

import numpy as np
import pandas as pd

from .backtest import StrategyParams, liquidation_price, target_quantities
from .data import HOUR_MS, select_universe
from .hl_client import HyperliquidPublicClient


def _append_csv(path: Path, row: dict[str, object], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        if not exists:
            writer.writeheader()
        writer.writerow({k: row.get(k, "") for k in fieldnames})


def load_state(path: Path, bankroll: float) -> dict[str, object]:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"cash": bankroll, "positions": {}, "last_rebalance_ms": 0, "last_funding_ms": 0, "created_at": int(time.time() * 1000)}


def save_state(path: Path, state: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, sort_keys=True), encoding="utf-8")


def fetch_live_frames(client: HyperliquidPublicClient, coins: list[str], meta, lookback_hours: int = 760) -> dict[str, pd.DataFrame]:
    end_ms = int(time.time() * 1000) // HOUR_MS * HOUR_MS
    start_ms = end_ms - lookback_hours * HOUR_MS
    rows = []
    for coin in coins:
        rows.extend(client.candles(coin, start_ms, end_ms - 1, "1h"))
    raw = pd.DataFrame(rows)
    for col in ["o", "h", "l", "c", "v"]:
        raw[col] = pd.to_numeric(raw[col], errors="coerce")
    raw["dt"] = pd.to_datetime(raw["t"], unit="ms", utc=True)
    frames = {}
    for src, name in [("o", "open"), ("h", "high"), ("l", "low"), ("c", "close"), ("v", "volume")]:
        frames[name] = raw.pivot(index="dt", columns="s", values=src).sort_index()
    frames["dollar_volume"] = frames["volume"] * frames["close"]
    frames["funding"] = pd.DataFrame(0.0, index=frames["close"].index, columns=frames["close"].columns)
    frames["meta"] = meta.set_index("coin")
    return frames


def portfolio_equity(state: dict[str, object], prices: dict[str, float]) -> float:
    eq = float(state["cash"])
    for coin, pos in state["positions"].items():
        if coin in prices and np.isfinite(prices[coin]):
            eq += float(pos["qty"]) * prices[coin]
    return eq


def run_paper_once(
    state_path: str | Path,
    audit_dir: str | Path,
    bankroll: float = 100.0,
    top_n: int = 24,
    params: StrategyParams | None = None,
) -> dict[str, object]:
    params = params or StrategyParams()
    state_path = Path(state_path)
    audit_dir = Path(audit_dir)
    client = HyperliquidPublicClient()
    coins, meta = select_universe(client, top_n)
    state = load_state(state_path, bankroll)
    frames = fetch_live_frames(client, coins, meta, lookback_hours=max(760, params.lookback_hours + 48))
    close = frames["close"].ffill()
    latest_ts = close.index[-1]
    latest_prices = close.iloc[-1].to_dict()
    now_ms = int(time.time() * 1000)

    # Apply funding rows since the previous run. Funding is charged to signed positions:
    # positive rate is a payment by longs and a receipt by shorts.
    funding_rows = []
    for coin, pos in list(state["positions"].items()):
        start = int(state.get("last_funding_ms") or 0) + 1
        if start <= now_ms and float(pos.get("qty", 0)) != 0:
            try:
                rows = client.funding_history(coin, start, now_ms)
            except Exception:
                rows = []
            for r in rows:
                # The boundary-stamped funding charge belongs to the candle that
                # just finished. Use that candle's close when available rather
                # than the latest mark, then fall back to latest for a long gap.
                funding_dt = pd.Timestamp(int(r["time"]), unit="ms", utc=True).floor("h") - pd.Timedelta(hours=1)
                try:
                    px = float(frames["close"].loc[funding_dt, coin])
                except Exception:
                    px = float(latest_prices.get(coin, 0) or 0)
                payment = float(pos["qty"]) * px * float(r["fundingRate"])
                state["cash"] = float(state["cash"]) - payment
                funding_rows.append({"timestamp": pd.Timestamp(int(r["time"]), unit="ms", utc=True).isoformat(), "coin": coin, "qty": pos["qty"], "price": px, "funding_rate": r["fundingRate"], "payment": payment})
    state["last_funding_ms"] = now_ms

    # Liquidation scan uses the last completed candle. It is intentionally conservative.
    events = []
    high = frames["high"].iloc[-1]
    low = frames["low"].iloc[-1]
    for coin, pos in list(state["positions"].items()):
        qty = float(pos.get("qty", 0))
        if qty == 0:
            continue
        lp = liquidation_price(float(pos["entry"]), qty, float(pos["margin"]), float(pos["maintenance_rate"]))
        hit = np.isfinite(lp) and ((qty > 0 and low.get(coin, np.inf) <= lp) or (qty < 0 and high.get(coin, -np.inf) >= lp))
        if hit:
            px = float(lp * (1 - params.slippage if qty > 0 else 1 + params.slippage))
            delta = -qty
            notional = abs(delta) * px
            fee = notional * (params.taker_fee + params.liquidation_fee)
            state["cash"] = float(state["cash"]) - delta * px - fee
            events.append({"timestamp": latest_ts.isoformat(), "coin": coin, "event": "liquidation", "qty_delta": delta, "price": px, "notional": notional, "fee": fee})
            del state["positions"][coin]

    # Rebalance only when the configured number of completed hourly bars elapsed.
    due = now_ms - int(state.get("last_rebalance_ms") or 0) >= params.rebalance_hours * HOUR_MS
    equity_before = portfolio_equity(state, latest_prices)
    if due and equity_before > 0:
        # Decision row is the latest completed close in the local live frame. target_quantities
        # expects a row number in the feature matrix; execution uses that same close as a live proxy.
        full_close = frames["close"]
        decision_row = len(full_close.index) - 1
        prices = full_close.iloc[-1].to_numpy(dtype=float)
        # Build features over live data and reuse the exact backtest target construction.
        from .backtest import build_features

        feats = build_features(frames)
        live_meta = frames["meta"].reindex(list(full_close.columns))
        maxlev = live_meta["max_leverage"].fillna(1).to_numpy(dtype=float)
        szdec = live_meta["sz_decimals"].fillna(0).to_numpy(dtype=int)
        target = target_quantities(decision_row, prices, feats, params, equity_before, maxlev, szdec)
        positions = state["positions"]
        for j, coin in enumerate(full_close.columns):
            px = float(prices[j]) if np.isfinite(prices[j]) else 0.0
            if px <= 0:
                continue
            old_qty = float(positions.get(coin, {}).get("qty", 0.0))
            new_qty = float(target[j])
            delta = new_qty - old_qty
            notional = abs(delta) * px
            if notional >= params.min_order_notional or (new_qty == 0 and old_qty != 0):
                side = 1 if delta > 0 else -1
                fill = px * (1 + side * params.slippage)
                fee = notional * params.taker_fee
                state["cash"] = float(state["cash"]) - delta * fill - fee
                events.append({"timestamp": latest_ts.isoformat(), "coin": coin, "event": "paper_rebalance", "qty_delta": delta, "price": fill, "notional": notional, "fee": fee})
            if abs(new_qty) * px < params.min_order_notional:
                positions.pop(coin, None)
            else:
                lev = min(float(frames["meta"].loc[coin, "max_leverage"]), params.position_leverage)
                positions[coin] = {
                    "qty": new_qty,
                    "entry": px,
                    "margin": abs(new_qty * px) / lev,
                    "maintenance_rate": min(0.5 / float(frames["meta"].loc[coin, "max_leverage"]), 0.25),
                    "leverage": lev,
                }
        state["last_rebalance_ms"] = now_ms

    equity_after = portfolio_equity(state, latest_prices)
    save_state(state_path, state)

    for row in funding_rows:
        _append_csv(audit_dir / "funding.csv", row, ["timestamp", "coin", "qty", "price", "funding_rate", "payment"])
    for row in events:
        _append_csv(audit_dir / "orders.csv", row, ["timestamp", "coin", "event", "qty_delta", "price", "notional", "fee"])
    positions_flat = []
    for coin, pos in sorted(state["positions"].items()):
        px = float(latest_prices.get(coin, 0) or 0)
        positions_flat.append(
            {
                "timestamp": latest_ts.isoformat(),
                "coin": coin,
                "qty": pos["qty"],
                "entry": pos["entry"],
                "mark": px,
                "notional": float(pos["qty"]) * px,
                "margin": pos["margin"],
                "liquidation_price": liquidation_price(float(pos["entry"]), float(pos["qty"]), float(pos["margin"]), float(pos["maintenance_rate"])),
            }
        )
    if positions_flat:
        for row in positions_flat:
            _append_csv(audit_dir / "positions.csv", row, ["timestamp", "coin", "qty", "entry", "mark", "notional", "margin", "liquidation_price"])
    (audit_dir / "run_config.json").write_text(
        json.dumps({"params": asdict(params), "bankroll": bankroll, "top_n": top_n, "universe": coins}, indent=2),
        encoding="utf-8",
    )
    summary = {
        "timestamp": latest_ts.isoformat(),
        "cash": state["cash"],
        "equity": equity_after,
        "positions": len(state["positions"]),
        "events": len(events),
        "funding_rows": len(funding_rows),
        "rebalanced": bool(due),
    }
    _append_csv(audit_dir / "equity.csv", summary, ["timestamp", "cash", "equity", "positions", "events", "funding_rows", "rebalanced"])
    return {"summary": summary, "events": events, "funding_rows": funding_rows, "positions": positions_flat, "params": asdict(params)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--state", default="artifacts/paper/state.json")
    parser.add_argument("--audit", default="artifacts/paper")
    parser.add_argument("--bankroll", type=float, default=100.0)
    parser.add_argument("--top-n", type=int, default=24)
    parser.add_argument("--lookback-hours", type=int, default=168)
    parser.add_argument("--rebalance-hours", type=int, default=48)
    parser.add_argument("--legs", type=int, default=3)
    parser.add_argument("--gross-leverage", type=float, default=2.5)
    parser.add_argument("--position-leverage", type=float, default=3.0)
    parser.add_argument("--once", action="store_true")
    parser.add_argument("--loop-seconds", type=int, default=3600)
    args = parser.parse_args()
    params = StrategyParams(
        lookback_hours=args.lookback_hours,
        rebalance_hours=args.rebalance_hours,
        legs=args.legs,
        gross_leverage=args.gross_leverage,
        position_leverage=args.position_leverage,
    )
    while True:
        result = run_paper_once(args.state, args.audit, args.bankroll, args.top_n, params)
        print(json.dumps(result["summary"], indent=2))
        if args.once:
            break
        time.sleep(args.loop_seconds)


if __name__ == "__main__":
    main()
