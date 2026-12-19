# Hyperliquid funding/crash-bounce walk-forward report

This is a research backtest, not a profitability promise. Results include hourly funding, taker fees, slippage and isolated liquidation checks.

## Assumptions
- Initial bankroll: $100.00 USDC
- Fees: maker 0.0100%, taker 0.0350%; this strategy uses taker fills for every entry/exit
- Slippage: 3.0 bps per fill
- Leverage cap in grid: up to 8x; isolated margin liquidation check uses conservative maintenance buffer fraction 0.5
- Signals are formed only on closed hourly candles and executed at the next hour open.
- Funding is charged/received hourly at Hyperliquid's observed funding rate while the position is open.

## Data coverage
- Market rows span 2026-05-22 to 2026-12-16 after feature warm-up; Hyperliquid's candle endpoint retained about 5,000 hourly candles at download time, so coverage is roughly seven months even though funding history extends further.

## Out-of-sample result
- Stitched OOS final equity: **$32.18** (-67.82%)
- Trades: 125; liquidations: 0; worst stitched drawdown: -80.65%

| fold | train period | test end | test return | test trades | test liquidations | params |
|---:|---|---|---:|---:|---:|---|
| 0 | 2026-05-22→2026-07-21 | 2026-08-20 | 35.39% | 42 | 0 | dd -8%, rsi 45, fh 24h, fz 1.8, lev 4x |
| 1 | 2026-07-21→2026-09-19 | 2026-10-19 | -12.35% | 45 | 0 | dd -8%, rsi 35, fh 24h, fz 1.2, lev 4x |
| 2 | 2026-09-19→2026-11-18 | 2026-12-16 | -72.88% | 38 | 0 | dd -8%, rsi 35, fh 24h, fz 1.8, lev 4x |

## Gross price-PnL attribution (before exit fees and funding)
- crash_bounce: 16 trades, gross price PnL $-34.54
- negative_funding_contrarian: 104 trades, gross price PnL $4.62
- positive_funding_contrarian: 5 trades, gross price PnL $-7.35

## Cost drag per independent $100 test fold
- fold 0: entry fees $2.04, exit fees $2.06, net funding paid $0.62
- fold 1: entry fees $2.35, exit fees $2.35, net funding paid $0.64
- fold 2: entry fees $1.20, exit fees $1.18, net funding paid $0.15

## Honest interpretation
- **The combined OOS result is not profitable after costs.** The tested patterns should not be traded live on this evidence.
- Hyperliquid funding history is hourly and real; however fills are simulated from OHLC candles, so queue position, spread, partial fills and exact maintenance-margin rules are not fully represented.
- The crash-bounce signal is rare by design; even 100+ total OOS trades are concentrated in a few market episodes and do not establish statistical robustness.
- Positive funding contrarian shorts can be structurally dangerous in violent squeezes; high leverage makes liquidation risk non-linear.

Generated files: `walk_forward_results.json`, `oos_equity.csv`, `oos_trades.csv`, `oos_equity.png`.

![Stitched OOS equity](oos_equity.png)
