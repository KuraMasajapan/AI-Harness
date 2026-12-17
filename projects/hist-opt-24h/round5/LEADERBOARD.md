# Round 5 leaderboard

Sixteen forward 42-day Hyperliquid folds, 2025-01-18 to 2026-11-21; the
600-hour reserve was not used. Expectancy and its bootstrap interval
are percentages of opening gross basket notional, not account NAV.
The one-sided permutation p-value tests positive summed fold NAV returns.
DSR is the approximate probability of exceeding the deflated Sharpe
benchmark (0–1, 1,041 trials).

| Case | Baskets | Positive folds | Win rate | Expectancy [95% CI] | NAV return | Max DD | p-value | DSR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cash | 0 | 0/16 | — | — | 0.00% | 0.00% | 1.000 | — |
| BTC perp, fold-reset buy-and-hold | 16 | 6/16 | 37.50% | −3.429% [−10.579%, +4.091%] | −53.05% | 59.19% | 0.803 | 1.04e−5 |
| Train-selected trend | 114 | 4/16 | 31.58% | −0.633% [−1.144%, −0.048%] | −32.49% | 45.16% | 0.919 | 1.95e−5 |
| Train-selected carry | 2 | 0/16 | 0.00% | −13.758% [−26.264%, −1.251%] | −27.19% | 30.06% | 1.000 | <1e−10 |
| Train-selected macro | 56 | 3/16 | 39.29% | −0.311% [−0.882%, +0.519%] | −8.46% | 18.60% | 0.758 | 2.41e−6 |
| Frozen 3d trend L/S, 20% vol | 162 | 7/16 | 35.80% | −0.107% [−0.501%, +0.346%] | +1.41% | 19.81% | 0.446 | 8.38e−4 |
| Frozen 7d dollar-delta carry, 2× cost | 8 | 4/16 | 62.50% | +1.229% [−5.231%, +5.889%] | +7.61% | 29.59% | 0.352 | 2.10e−3 |
| Frozen 60d macro, 70th vol percentile | 108 | 6/16 | 34.26% | −0.320% [−0.842%, +0.230%] | −19.16% | 21.18% | 0.871 | 1.31e−5 |
| Best fixed NAV, 7d trend L/S, 20% vol | 122 | 10/16 | 33.61% | +0.096% [−0.810%, +1.097%] | +21.60% | 19.67% | 0.222 | 4.03e−3 |

The carry selector's interval reflects only two losing baskets, not a
reliable estimate of its long-run effect. Best fixed NAV was identified
after scoring all fixed cases, not selected before its test folds.

[Every case (including all variants and losers), with full statistics](logs/oos_statistics.csv) ·
[Every config/window result](logs/config_windows.csv) ·
[Exact rolling selections](logs/selections.csv)
