# Hyperliquid cross-sectional long/short rotation

Track 3 of the Hyperliquid USDC-perpetual strategy comparison: rotate a small, high-risk $100 account into the strongest liquid perpetuals and short the weakest ones. The economic thesis is relative strength, not market-direction prediction: in broad bear markets the short side is intended to carry more of the portfolio.

This is research and paper-trading code only. It does **not** use private keys, sign transactions, or place live orders.

**Current honest verdict:** the 210-day walk-forward validation is not good enough for real money. Fold-compounded OOS return is only **+2.94%**, while BTC fell **45.89%** over the same span, so relative capital preservation worked; however the worst 30-day fold still lost **22.39%**, continuous max drawdown was **-38.14%**, and there were **4 liquidations**. Details are in `artifacts/backtest/RESULTS.md`.

## What is here

- `ls_rotation/hl_client.py` — small unauthenticated Hyperliquid `/info` client with retry/backoff and pagination.
- `ls_rotation/data.py` — reproducible public-data downloader for hourly candles and hourly funding.
- `ls_rotation/backtest.py` — cost-aware hourly simulator and rolling walk-forward validator.
- `ls_rotation/paper_trade.py` — runnable public-data paper trader with JSON state plus CSV audit logs.
- `tests/test_core.py` — focused checks for the isolated-liquidation approximation.
- `artifacts/` — generated result summaries and smoke-test output.
- `data/hyperliquid_210d/` — the exact compressed canonical dataset used for the committed results. Per-coin download caches under `data/*/raw/` are not committed.

## Method

1. Select the current top 24 Hyperliquid USDC perpetuals by 24h notional volume.
2. Download roughly 210 days of real hourly candles and real hourly funding rows from Hyperliquid's public API.
3. Compute relative strength over a candidate lookback (7, 14, or 30 days), volatility over 30 days, and 7-day median hourly dollar volume.
4. At each rebalance, long the strongest 2-3 assets and short the weakest 2-3 assets. Weight each side by inverse volatility, with concentration intentionally retained for the requested high-risk profile.
5. Use rolling walk-forward validation: optimize on a 90-day training window, freeze the parameters, test on the following 30 days, then roll forward. No test-row information is used in parameter selection.
6. Execute decisions at the **next hourly open** after the decision close. Signal rows never use same-bar future information.

## Cost and risk model

The default configuration is deliberately conservative for a small taker-driven rotation:

- Taker fee: **0.035%** of traded notional per side.
- Maker fee is not assumed because the rotation is marketable/taker-like; 0.01% maker support would require queue/fill modeling.
- Slippage: **0.05%** per trade before any liquidation penalty.
- Real hourly Hyperliquid funding history; positive funding means longs pay shorts, negative funding means shorts pay longs.
- Isolated margin is real capital: targets are scaled down when required isolated margin would exceed 80% of equity.
- Order quantities are truncated toward zero at each asset's `szDecimals` precision; positions below $5 notional are not opened.
- Isolated-position liquidation approximation: initial isolated margin is position notional divided by effective leverage. At each rebalance the model treats isolated margin as re-centered/topped up to that target; it does not separately simulate margin-transfer failures. Hyperliquid documents maintenance margin as half the initial margin rate at the asset's maximum leverage; the model uses that small-position rate and does not reconstruct large-position tier deductions. Liquidations use the conservative adverse wick of the hourly candle plus a 0.5% liquidation penalty.
- Positions are dollar-neutral by side gross, but not hedged by beta, sector, or correlation. Net market exposure can still appear because the strongest and weakest legs do not move symmetrically.
- The current-liquidity universe introduces explicit survivorship/selection bias. New listings, delistings, and assets that were illiquid in the past are not perfectly represented.
- Hyperliquid maintenance margin tiers and exact liquidation mechanics are more complex than this approximation. Treat liquidation counts and prices as risk estimates, not exchange-exact reconstruction.
- Hourly candles cannot see intra-hour order-book depth, partial fills, latency, API downtime, or liquidation auction details.

## Reproduce

From this directory:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt

# The exact dataset used for the committed results is already present.
# Optional: refresh/download a new public dataset. Retries are slow by design
# to respect rate limits; use a different output directory to preserve the baseline.
PYTHONPATH=. python -m ls_rotation.data \
  --out data/hyperliquid_refresh --days 210 --top-n 24 --workers 2

PYTHONPATH=. python -m ls_rotation.backtest \
  --data data/hyperliquid_210d \
  --out artifacts/backtest \
  --bankroll 100

PYTHONPATH=. python -m unittest discover -s tests -v
```

Outputs:

- `artifacts/backtest/walkforward_results.json` — selected parameters, train metrics, and OOS metrics per fold.
- `artifacts/backtest/walkforward_oos_equity.csv` — equity curve for each frozen OOS fold.
- `artifacts/backtest/walkforward_oos_events.csv` — rebalance/liquidation audit events.
- `artifacts/backtest/continuous_reference_metrics.json` — one continuous reference run using the most frequently selected parameters. This is secondary evidence, not the primary fold-compounded result.

## Paper-trading smoke test

One-cycle smoke test:

```bash
PYTHONPATH=. python -m ls_rotation.paper_trade \
  --state artifacts/paper/state.json \
  --audit artifacts/paper \
  --bankroll 100 \
  --once
```

Continuous paper operation:

```bash
PYTHONPATH=. python -m ls_rotation.paper_trade \
  --state artifacts/paper/state.json \
  --audit artifacts/paper \
  --bankroll 100 \
  --loop-seconds 3600
```

The paper defaults match the frozen 168h/48h/3-leg/2.5x-gross/3x-isolated configuration. CLI flags can override lookback, rebalance interval, leg count, gross leverage, and isolated leverage.

CSV audit files:

- `orders.csv` — every simulated rebalance/liquidation order.
- `positions.csv` — open positions, margin approximation, liquidation estimate.
- `funding.csv` — funding payments applied since the prior run.
- `equity.csv` — equity, cash, position count, event count, rebalance status.

The paper trader is intentionally public-data-only. It is an execution-audit harness, not a live trading bot. It is designed to run every hour; if stopped for a long gap, its liquidation scan only inspects the latest completed candle and should be treated as a restart rather than a perfect downtime reconstruction. A committed one-cycle live-data smoke test is in `artifacts/paper-smoke/`; it opened 6 paper positions, wrote order/position/equity CSVs, and ended at the expected fee-only equity of about $99.80 before subsequent market movement.

## Results

Results are generated by the commands above and summarized in `artifacts/backtest/RESULTS.md` after validation. Read them as fragile research evidence, not an expectation of profit. A positive backtest can still be destroyed by universe-selection bias, changing liquidity, funding regime shifts, downtime, and real liquidation behavior.
