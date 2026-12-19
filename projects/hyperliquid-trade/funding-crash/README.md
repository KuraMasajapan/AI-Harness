# Hyperliquid funding/crash-bounce research

Track: extreme funding-rate contrarian + crash-capitulation bounce on Hyperliquid USDC perpetuals.

**Status: research only. No real-order path exists here.** `paper_trade.py` never submits orders and does not use private keys.

## What is included

- `hl_data.py` — reproducible downloader for real Hyperliquid public hourly candles and hourly funding history.
- `backtest.py` — walk-forward backtest with closed-candle signals, next-open execution, taker fees, slippage, hourly funding, isolated leverage and conservative liquidation checks.
- `paper_trade.py` — runnable live paper trader with JSON state and CSV audit logging.
- `config.example.json` — high-risk $100 USDC test configuration.
- `test_smoke.py` — offline unit smoke checks plus optional live public API smoke test.

BBB research notes informed the boundaries: reproducibility, no lookahead, explicit execution costs, separate decision/intent/fill audit events, and honest OOS isolation. This implementation is intentionally much smaller than Nautilus/VectorBT/Freqtrade because it is a bounded research harness rather than a general trading framework.

## Quickstart

```bash
cd projects/hyperliquid-trade/funding-crash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt

# Download 12 months of real public Hyperliquid data (BTC/ETH/SOL by default)
python hl_data.py --months 12 --out data

# Run rolling 60-day train / 30-day test walk-forward evaluation
python backtest.py --data data --out results --config config.example.json

# Read the honest report
cat results/REPORT.md
```

## Current result snapshot (2026-12-16 data)

The committed `results/REPORT.md` is deliberately negative rather than cherry-picked: stitched walk-forward OOS equity ended at **$32.18 from $100 (-67.82%)**, with worst stitched drawdown **-80.65%**. The recent November-December crash/capitulation window drove the loss; crash-bounce longs lost about **$34.54 gross** across 16 OOS trades. This evidence does **not** support live trading the combined strategy.

Two data-quality details matter:

- Hyperliquid's candle endpoint exposed only about 5,000 hourly candles at download time, so the reproducible market sample is roughly seven months even though funding history downloads further back.
- Funding events are stamped a few milliseconds after the hour boundary. The loader normalizes them to the funding boundary and aligns each payment to the candle that accrues it; the live trader also drops the still-forming current candle.

## Live paper trading

```bash
# Verify connectivity and audit writing without opening a paper position
python paper_trade.py --smoke-test --audit live_audit/paper_events.csv

# Poll once using default parameters
python paper_trade.py --once --params best_params.json --audit live_audit/paper_events.csv

# Continuous hourly paper loop
python paper_trade.py --audit live_audit/paper_events.csv --interval 3600
```

The audit CSV records `no_signal`, `paper_open`, `funding`, `paper_close`, `poll_complete`, and error events with timestamp, cash, price, margin, notional and structured JSON details. State is kept in `live_audit/paper_state.json` so restarts preserve paper positions.

## Strategy definition

1. **Crash-capitulation bounce**: long after a closed hourly candle shows a large 48h drawdown, abnormal volume z-score and low RSI. Exit uses fixed take-profit/stop-loss or maximum holding time.
2. **Funding contrarian**: short when hourly funding is extremely positive relative to its trailing 7-day distribution; long when extremely negative. Positions are time-exit only.
3. Portfolio risk: isolated margin per position, leverage selected by walk-forward grid, shared $100 USDC paper cash account.

This is high-risk research per the user's instruction; it is not a recommendation that high leverage is safe or profitable.

## Important limitations

- OHLC simulation cannot represent bid/ask spread, queue priority, partial fills, oracle/index deviations, or exact Hyperliquid liquidation mechanics.
- Funding is real observed hourly history, but funding and liquidation behavior can differ sharply in future stress periods.
- Walk-forward grid search reduces but does not eliminate overfitting, especially with few crash events.
- The API metadata currently treats Hyperliquid perp margins in USDC terms; this project does not support USDT-quoted or spot markets.
- Positive OOS performance is not evidence of future performance. Negative OOS performance is decisive evidence against live use.
