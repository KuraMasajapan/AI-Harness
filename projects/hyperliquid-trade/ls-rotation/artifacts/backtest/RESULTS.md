# Walk-forward OOS results

Primary verdict: **not yet acceptable for live trading**. The fold-compounded OOS result is 2.94%, the worst fold returned -22.39%, and the worst fold drawdown was -37.33% with 4 liquidations. Even where the headline return is positive, the risk-adjusted outcome is too unstable for real capital.

## Aggregate

| Metric | Value |
| --- | ---: |
| OOS folds | 3 |
| Mean fold return | 2.80% |
| Compounded fold return | 2.94% |
| Mean fold Sharpe | 0.59 |
| Worst fold return | -22.39% |
| Worst fold max drawdown | -37.33% |
| OOS liquidations | 4 |

## Fold detail

| Fold | Test window | Parameters | OOS return | Max DD | Sharpe | Liquidations | Fees | Net funding paid |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2026-09-18 → 2026-10-18 | 168h lookback / 48h rebalance / 3 legs / 2.5x gross / 3.0x isolated | 22.54% | -16.96% | 2.88 | 0 | $1.32 | $0.38 |
| 1 | 2026-10-18 → 2026-11-17 | 168h lookback / 48h rebalance / 3 legs / 2.5x gross / 3.0x isolated | 8.24% | -16.93% | 1.57 | 0 | $1.25 | $0.48 |
| 2 | 2026-11-17 → 2026-12-16 | 168h lookback / 48h rebalance / 3 legs / 2.5x gross / 3.0x isolated | -22.39% | -37.33% | -2.66 | 4 | $1.95 | $0.37 |

## Same-span bear-market context

| Benchmark | Buy-and-hold return |
| --- | ---: |
| BTC | -45.89% |
| ETH | -47.63% |
| SOL | -51.08% |
| Mean of universe assets | -42.62% |

The long/short result must be judged against this collapse: capital preservation relative to buy-and-hold is the point of the track, but the large absolute drawdown still fails the risk bar.

## Continuous secondary reference

This run uses the most frequently selected parameter set continuously across the whole OOS span. It is useful diagnostics, but it is **not** the primary walk-forward result.

- Return: 1.88% ($100.00 → $101.88)
- Annualized return: 8.01%; Sharpe: 0.57
- Max drawdown: -38.14%
- Fees paid: $5.42; net funding paid: $1.45; turnover: $12479.86
- Liquidations: 4

## Honest interpretation

- 2 of 3 folds were positive, but the worst fold lost 22.39% as the market deteriorated. That is exactly the regime this track was meant to survive.
- Costs were not the main killer in the worst fold; adverse movement and liquidations appear to dominate. Fees still mattered: several dollars per $100 account per month is material.
- Positive training windows were extremely strong (up to 132.21% in a 90-day train), which is a warning sign of regime-dependent momentum and selection effects rather than evidence of a stable edge.
- Universe selection uses today's liquid symbols, so even these poor results are optimistic because delisted or previously illiquid losers are underrepresented.
- The model uses hourly candles, approximated maintenance margin, no order book, no latency, no downtime, and no exact liquidation auction mechanics.
- Correct next step: paper-trade the frozen configuration and compare live fills/funding/liquidation behavior before any further optimization. Do not deploy real money on this evidence.

![Walk-forward OOS chained equity](walkforward_oos_equity.png)
