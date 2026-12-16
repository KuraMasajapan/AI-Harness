"""Live Hyperliquid paper trader for the funding/crash-bounce strategy.

This process never submits orders and needs no private key. It polls public market data,
forms closed-candle signals, tracks a paper isolated-margin position, and appends every
decision/fill/funding event to CSV audit logs.
"""
from __future__ import annotations

import argparse
import csv
import json
import time
from dataclasses import asdict
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from backtest import Params, Position, rsi, signal_for
from hl_data import HOUR_MS, download_candles, download_funding, meta

AUDIT_FIELDS = [
    "event_time", "event", "coin", "side", "price", "margin", "notional", "qty", "reason", "cash", "details"
]


def utc_now_iso() -> str:
    return pd.Timestamp.utcnow().isoformat()


class CsvAudit:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            with self.path.open("w", newline="") as fh:
                csv.DictWriter(fh, fieldnames=AUDIT_FIELDS, lineterminator="\n").writeheader()

    def write(self, event: str, coin: str = "", side: str = "", price: float | str = "", margin: float | str = "", notional: float | str = "", qty: float | str = "", reason: str = "", cash: float | str = "", details: dict[str, Any] | None = None) -> None:
        with self.path.open("a", newline="") as fh:
            csv.DictWriter(fh, fieldnames=AUDIT_FIELDS, lineterminator="\n").writerow({
                "event_time": utc_now_iso(),
                "event": event,
                "coin": coin,
                "side": side,
                "price": price,
                "margin": margin,
                "notional": notional,
                "qty": qty,
                "reason": reason,
                "cash": cash,
                "details": json.dumps(details or {}, sort_keys=True),
            })


def latest_closed_frame(coin: str, lookback_hours: int = 220) -> pd.DataFrame:
    now_ms = int(time.time() * 1000)
    end_ms = (now_ms // HOUR_MS) * HOUR_MS
    start_ms = end_ms - lookback_hours * HOUR_MS
    candles = download_candles(coin, start_ms, end_ms)
    candles = candles[candles["t"] < end_ms].copy()
    funding = download_funding(coin, start_ms, end_ms + HOUR_MS)
    if candles.empty:
        raise RuntimeError(f"no candles returned for {coin}")
    candles["timestamp"] = pd.to_datetime(candles["timestamp"], utc=True, format="mixed")
    funding["timestamp"] = pd.to_datetime(funding["timestamp"], utc=True, format="mixed")
    funding["funding_hour_ms"] = ((pd.to_numeric(funding["time"]) + HOUR_MS // 2) // HOUR_MS) * HOUR_MS
    funding["t"] = funding["funding_hour_ms"] - HOUR_MS
    funding_aligned = funding.groupby("t", as_index=False).agg({"fundingRate": "last", "premium": "last"})
    df = candles.merge(funding_aligned[["t", "fundingRate", "premium"]], on="t", how="left").sort_values("timestamp")
    df = df.rename(columns={"fundingRate": "cost_rate"})
    df["cost_rate"] = df["cost_rate"].fillna(0.0)
    df["fundingRate"] = df["cost_rate"]
    close = df["c"].astype(float)
    volume = df["v"].astype(float)
    df["dd48"] = close / close.rolling(48, min_periods=10).max() - 1
    df["vol_z"] = (volume - volume.rolling(72, min_periods=24).mean()) / volume.rolling(72, min_periods=24).std()
    df["rsi14"] = rsi(close)
    fund_mean = df["fundingRate"].rolling(168, min_periods=72).mean()
    fund_std = df["fundingRate"].rolling(168, min_periods=72).std()
    df["funding_z"] = ((df["fundingRate"] - fund_mean) / fund_std.replace(0, np.nan)).replace([np.inf, -np.inf], 0).fillna(0)
    return df


class PaperTrader:
    def __init__(self, coins: list[str], params: Params, audit_path: Path, bankroll: float = 100.0, taker_fee: float = 0.00035, slippage_bps: float = 3.0):
        self.coins = coins
        self.params = params
        self.audit = CsvAudit(audit_path)
        self.cash = bankroll
        self.taker_fee = taker_fee
        self.slippage_bps = slippage_bps
        self.positions: dict[str, Position] = {}
        self.state_path = audit_path.parent / "paper_state.json"
        self.load_state()

    def load_state(self) -> None:
        if not self.state_path.exists():
            return
        state = json.loads(self.state_path.read_text())
        self.cash = float(state.get("cash", self.cash))
        for coin, raw in state.get("positions", {}).items():
            self.positions[coin] = Position(**raw)

    def save_state(self) -> None:
        self.state_path.write_text(json.dumps({
            "cash": self.cash,
            "positions": {coin: asdict(pos) for coin, pos in self.positions.items()},
        }, indent=2))

    def mark_and_maybe_close(self, coin: str, row: pd.Series) -> None:
        pos = self.positions.get(coin)
        if pos is None:
            return
        t = int(row.t)
        close = float(row.c)
        exit_reason = None
        exit_price = close
        age_hours = int((t - pos.entry_time) / HOUR_MS) + 1
        # Stop-loss is before liquidation in continuous price paths when both
        # levels are inside the same candle; loss-first vs take-profit remains conservative.
        if pos.side == 1 and pos.sl is not None and float(row.l) <= pos.entry_price * (1 - pos.sl):
            exit_reason, exit_price = "stop_loss", pos.entry_price * (1 - pos.sl)
        elif pos.side == 1 and pos.tp is not None and float(row.h) >= pos.entry_price * (1 + pos.tp):
            exit_reason, exit_price = "take_profit", pos.entry_price * (1 + pos.tp)

        maintenance_buffer = pos.margin * 0.5
        liquidation_price = pos.entry_price * (1 - pos.side * maintenance_buffer / pos.notional)
        liquidated = (pos.side == 1 and float(row.l) <= liquidation_price) or (pos.side == -1 and float(row.h) >= liquidation_price)
        if exit_reason is None and liquidated and t > pos.entry_time:
            exit_reason, exit_price = "liquidation", liquidation_price

        if exit_reason in {"stop_loss", "take_profit", "liquidation"}:
            exit_price *= 1 - pos.side * self.slippage_bps / 10_000
            gross = pos.qty * (exit_price - pos.entry_price) * pos.side
            fee = pos.notional * (exit_price / pos.entry_price) * self.taker_fee
            returned = max(0.0, pos.margin + gross - fee)
            self.cash += returned
            event = "paper_liquidation" if exit_reason == "liquidation" else "paper_close"
            self.audit.write(event, coin, "long" if pos.side == 1 else "short", exit_price, pos.margin, pos.notional, pos.qty, exit_reason, round(self.cash, 8), {"gross_pnl": gross, "exit_fee": fee, "returned": returned, "liquidation_price": liquidation_price})
            del self.positions[coin]
            return

        funding_payment = pos.side * pos.notional * float(row.cost_rate)
        pos.margin -= funding_payment
        self.audit.write("funding", coin, "long" if pos.side == 1 else "short", close, pos.margin, pos.notional, pos.qty, "hourly funding applied to isolated margin", round(self.cash, 8), {"funding_payment": funding_payment, "rate": float(row.cost_rate)})
        if age_hours >= pos.max_hold:
            exit_reason = "max_hold"
            exit_price = close * (1 - pos.side * self.slippage_bps / 10_000)
            gross = pos.qty * (exit_price - pos.entry_price) * pos.side
            fee = pos.notional * (exit_price / pos.entry_price) * self.taker_fee
            returned = max(0.0, pos.margin + gross - fee)
            self.cash += returned
            self.audit.write("paper_close", coin, "long" if pos.side == 1 else "short", exit_price, pos.margin, pos.notional, pos.qty, exit_reason, round(self.cash, 8), {"gross_pnl": gross, "exit_fee": fee, "returned": returned})
            del self.positions[coin]

    def maybe_open(self, coin: str, df: pd.DataFrame, live_contexts: dict[str, dict] | None = None) -> None:
        if coin in self.positions or len(df) < 3:
            return
        # The last row is the latest completed hourly candle. Live entries are evaluated
        # on the next poll, approximating next-open execution without real order latency.
        prior = df.iloc[-1]
        sig = signal_for(prior, self.params)
        if sig is None:
            self.audit.write("no_signal", coin, price=float(prior.c), cash=round(self.cash, 8), details={"funding": float(prior.fundingRate), "dd48": float(prior.dd48), "rsi14": float(prior.rsi14)})
            return
        side, reason, hold, tp, sl = sig
        margin = min(self.cash * 0.98, self.cash * self.params.risk_fraction)
        if margin < 5:
            self.audit.write("rejected", coin, reason="insufficient paper cash", cash=round(self.cash, 8))
            return
        live_mid = None
        if live_contexts and coin in live_contexts:
            live_mid = float(live_contexts[coin].get("midPx") or live_contexts[coin].get("markPx") or 0) or None
        entry = float(live_mid or df.iloc[-1].c) * (1 + side * self.slippage_bps / 10_000)
        notional = margin * self.params.leverage
        fee = notional * self.taker_fee
        self.cash -= margin + fee
        self.positions[coin] = Position(coin, side, int(prior.t), entry, margin, notional, notional / entry, reason, hold, tp, sl)
        self.audit.write("paper_open", coin, "long" if side == 1 else "short", entry, margin, notional, notional / entry, reason, round(self.cash, 8), {"entry_fee": fee, "signal_funding": float(prior.fundingRate), "dd48": float(prior.dd48), "rsi14": float(prior.rsi14)})

    def poll_once(self) -> None:
        universe, contexts = meta()
        live = {x["name"] for x in universe if not x.get("isDelisted")}
        context_by_coin = {asset["name"]: ctx for asset, ctx in zip(universe, contexts)}
        for coin in self.coins:
            if coin not in live:
                self.audit.write("error", coin, reason="coin not in live Hyperliquid universe", cash=round(self.cash, 8))
                continue
            df = latest_closed_frame(coin)
            row = df.iloc[-1]
            self.mark_and_maybe_close(coin, row)
            self.maybe_open(coin, df, context_by_coin)
        self.save_state()
        self.audit.write("poll_complete", cash=round(self.cash, 8), details={"open_positions": list(self.positions)})


def params_from_json(path: Path | None) -> Params:
    if path is None:
        return Params()
    data = json.loads(path.read_text())
    if "params" in data:
        data = data["params"]
    allowed = {field.name for field in Params.__dataclass_fields__.values()}  # type: ignore[attr-defined]
    return Params(**{k: v for k, v in data.items() if k in allowed})


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--coins", default="BTC,ETH,SOL")
    parser.add_argument("--params", default=None, help="JSON parameter file, for example best_params.json")
    parser.add_argument("--audit", default="live_audit/paper_events.csv")
    parser.add_argument("--once", action="store_true", help="poll once and exit")
    parser.add_argument("--interval", type=int, default=3600)
    parser.add_argument("--smoke-test", action="store_true", help="verify public API connectivity and write one audit line, then exit")
    args = parser.parse_args()
    coins = [x.strip().upper() for x in args.coins.split(",") if x.strip()]
    params = params_from_json(Path(args.params) if args.params else None)
    trader = PaperTrader(coins, params, Path(args.audit))
    if args.smoke_test:
        universe, contexts = meta()
        trader.audit.write("smoke_test", details={"universe_count": len(universe), "sample_context_keys": sorted(contexts[0].keys()) if contexts else []})
        print(f"smoke ok: {len(universe)} universe assets, audit={args.audit}")
        return
    if args.once:
        trader.poll_once()
        print(f"poll complete, audit={args.audit}")
        return
    while True:
        trader.poll_once()
        time.sleep(args.interval)


if __name__ == "__main__":
    main()
