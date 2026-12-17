# Round 4 leaderboard

Native Hyperliquid, 16 forward 42-day folds, 2025-01-18 12:00 to
2026-11-21 12:00 UTC (exclusive). The final 600-hour holdout was not used.

## Primary fixed rules and ensemble allocations

Expectancy and its fold-bootstrap interval are percentages of opening gross
notional per underlying basket. NAV return and drawdown include actual modeled
sizing; the sign-permutation p-value tests positive fold returns. DSR is the
approximate probability of exceeding the deflated Sharpe benchmark, on a 0–1
scale, adjusted for 1,014 tried configurations across Rounds 1–4.

| Strategy | Baskets | Positive folds | Win rate | Expectancy [95% CI] | Profit factor | NAV return | Max DD | p-value | DSR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 12h relative L/S, 1× | 82 | 5/16 | 37.80% | −0.502% [−1.087%, +0.079%] | 0.60 | −35.41% | 42.61% | 0.937 | 1.96e−7 |
| 4h capitulation, 1× | 55 | 6/16 | 49.09% | −0.489% [−1.309%, +0.687%] | 0.78 | −29.22% | 41.00% | 0.813 | 1.83e−5 |
| Equal-risk blend | 137 | 7/16 | 42.34% | −0.496% [−1.098%, +0.147%] | 0.70 | −32.11% | 37.50% | 0.923 | 5.32e−8 |
| Volatility-weighted blend | 137 | 6/16 | 42.34% | −0.496% [−1.098%, +0.147%] | 0.70 | −32.42% | 37.60% | 0.931 | 5.85e−8 |

## Sensitivities, ordered by NAV return

| Fixed variant | Baskets | Positive folds | Win rate | Expectancy | NAV return | Max DD |
|---|---:|---:|---:|---:|---:|---:|
| Capitulation, core 8 | 44 | 6/16 | 54.55% | +0.085% | −0.76% | 28.24% |
| Capitulation, 0.5× gross | 55 | 6/16 | 49.09% | −0.489% | −14.21% | 22.56% |
| Relative L/S, 0.5× gross | 82 | 5/16 | 37.80% | −0.502% | −19.11% | 23.79% |
| Relative L/S, bounded funding | 91 | 6/16 | 47.25% | −0.237% | −21.82% | 37.75% |
| Relative L/S, expanded 12 | 78 | 6/16 | 39.74% | −0.365% | −27.03% | 31.60% |
| Capitulation, bounded funding | 130 | 6/16 | 50.00% | −0.515% | −57.21% | 71.57% |

[All configurations and both date samples, with full statistics](logs/oos_statistics.csv) ·
[All config/window scores](logs/config_windows.csv) ·
[Train-only ensemble weights](logs/ensemble_weights.csv)
