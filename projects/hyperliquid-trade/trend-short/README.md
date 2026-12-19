# Hyperliquid Perp Trend Long/Short — Track 1: Trend & Breakdown Momentum

Reproducible walk-forward backtest and live paper trader for a long/short trend
and breakdown momentum strategy on Hyperliquid USDC perpetuals, sized for a
$100 high-risk bankroll.

Reference: evaluation discipline follows `projects/BBB/research/field-notes/`
(reproducibility: timestamp semantics, fees/slippage, no lookahead, OOS isolation).

## Strategy

Donchian breakout entries filtered by a slow EMA trend, in both directions:

- **Long** when the last completed 1h bar closes above the prior N-bar high and above the EMA
- **Short** (breakdown momentum) when it closes below the prior N-bar low and below the EMA
- Exit at the opposite M-bar Donchian channel or an ATR trailing stop, whichever is tighter
- Isolated leverage 5x, margin per position capped at 40% of equity (high-risk profile),
  total committed margin capped at 95% of equity

## Honest cost model

| Cost | Value |
|---|---|
| Taker fee | 0.035% per fill (both sides — entries/stops are market orders) |
| Slippage | 0.03% per fill |
| Funding | real hourly Hyperliquid `fundingHistory` rates, applied hourly on notional |
| Liquidation | isolated margin wiped when adverse move exceeds `1/leverage − maintenance` (maintenance ≈ half initial margin), checked intra-bar against high/low, liquidation assumed to happen before the stop in the same bar (conservative) |

No lookahead: signals use completed bars only; entries fill at the next bar open.

## Data limitation (important)

Hyperliquid's public `candleSnapshot` API only serves the **most recent ~5000 candles**
per interval — about 7 months of 1h bars (here: 2026-05-21 → 2026-12-16). Older perp
history is simply not available from the public API. This is inside the required
6–12 month window but at its lower end. Funding history does go back further; the
funding series here covers the full candle window. `fetch_data.py` pages backwards
and hits this ceiling — the truncated range is a property of the API, not the fetcher.

## Walk-forward results (honest)

Rolling 60-day train / 30-day test, params re-optimized each window on a small grid,
$100 per window, non-compounded. Raw output in `results/walkforward.json`.

| Train window | OOS PnL | OOS trades | Win rate | Max DD | Liquidations |
|---|---|---|---|---|---|
| 05-21 – 07-20 | **+$44.81** | 88 | 34% | 39% | 0 |
| 06-20 – 08-19 | **+$80.81** | 69 | 43% | 51% | 1 |
| 07-20 – 09-18 | **−$51.53** | 88 | 31% | 58% | 0 |
| 08-19 – 10-18 | **−$41.69** | 91 | 35% | 52% | 0 |
| **Sum** | **+$32.40** | 336 | | | 1 |

### Verdict — read this before trusting the green number

**No robust edge.** The positive total is entirely carried by one window (+$80, Aug–Sep);
the two most recent windows lose 40-50% of the bankroll each. Win rates of 31-43% with
fee loads of 70-90 round trips per month on a $100 account mean costs dominate everything.
The in-sample train PnL is negative in half the windows even *after* optimization, which
means the optimizer is picking the least-bad noise, not a signal. In a market grinding
to year-to-date lows the short side produces entries, but the chop around the trend
filter bleeds them back out through fees and slippage.

What would need to be true for this to work: either a strong persistent trend regime
(the Aug–Sep window) that you can identify in advance — circular — or a much lower
trade frequency / higher profit-per-trade. At 5x leverage on 1h bars, neither held
for most of the 7 months tested.

## Files

- `fetch_data.py` — pulls candles + funding from the Hyperliquid public API into `data/`
- `backtest.py` — portfolio event-loop backtester + walk-forward harness; `python3 backtest.py`
- `paper_trader.py` — live paper trader (public API only, never sends orders)
- `data/` — raw CSVs committed for reproducibility
- `results/walkforward.json` — full walk-forward output

## Paper trading

```bash
python3 paper_trader.py --smoke   # 3 rapid cycles, verifies the audit pipeline
python3 paper_trader.py --once    # one evaluation cycle
python3 paper_trader.py           # continuous, evaluates at each hour close
```

Every decision (entry/exit/hold/flat/funding/liquidation) is appended to
`paper/audit.csv` with price, size, fee, pnl and running equity; state snapshots in
`paper/state.json`. Smoke test verified: 3 cycles, 24 audit rows, live entries taken
(all short, consistent with the current tape).

Note: the paper trader uses the default parameters (`entry_len=20, exit_len=20,
trend_len=96, leverage=5, risk_frac=0.4`); given the OOS results above, it is a
monitoring harness, not a strategy recommendation.
