# Round 2 leaderboard

Five forward windows: **2026-07-19 15:00 to 2026-11-21 15:00 UTC**, exclusive.
The final 600 hours remain untouched. Expectancy is net per opening gross
notional; return and max drawdown use sized portfolio NAV. Round 1 counts
single-asset trades and Round 2 counts baskets, so trade rates are not
directly comparable.

## Stability-first selection (train-only)

Ranked below by stitched NAV return for presentation only. Each row runs
the same stability rule restricted to the stated universe. Cash counts as
a non-positive window, not as a loss or a trade.

| Selector | Trades | Win rate | Net expectancy | Profit factor | Return | Max DD | Positive / active folds |
|---|---:|---:|---:|---:|---:|---:|---:|
| Round 1 global (reference) | 474 | 50.00% | +0.097% | 1.13 | +5.41% | 10.42% | 2/5 |
| Session short | 7 | 42.86% | +0.085% | 1.19 | +0.69% | 3.25% | 1/1 |
| Relative short | 0 | — | — | — | 0.00% | 0.00% | 0/0 |
| 12h | 0 | — | — | — | 0.00% | 0.00% | 0/0 |
| 24h | 0 | — | — | — | 0.00% | 0.00% | 0/0 |
| Spread pair | 34 | 55.88% | −0.039% | 0.94 | −2.07% | 9.33% | 1/3 |
| Relative L/S | 20 | 55.00% | −0.152% | 0.59 | −3.05% | 5.79% | 0/2 |
| Relative long | 12 | 41.67% | −1.143% | 0.28 | −13.12% | 15.96% | 0/1 |
| 4h | 48 | 43.75% | −0.454% | 0.53 | −20.48% | 22.84% | 0/4 |
| **Round 2 global** | **48** | **43.75%** | **−0.454%** | **0.53** | **−20.48%** | **22.84%** | **0/4** |

The Round 2 global selector had one cash fold; **0/5** total folds were
positive. Its choices were identical to the 4h-only selector. See
[every fold and its chosen config](logs/policy_folds.csv) and
[full policy metrics](logs/policies_oos.csv).

## Top fixed configurations by positive-fold share (exploratory)

These configurations were ranked **after** seeing the same forward windows.
The table shows the top five from the complete CSV, without a trade-count
screen. Repeated sizing variants do not provide independent evidence.

| Fixed config (family / cadence / gate / exit / sizing / funding) | Baskets | Win rate | Net expectancy | Return | Max DD | Positive folds |
|---|---:|---:|---:|---:|---:|---:|
| Relative L/S / 12h / low vol / trail / vol target / ignore | 20 | 75.00% | +0.903% | +18.88% | 5.27% | 5/5 |
| Relative L/S / 12h / low vol / trail / fixed / ignore | 20 | 75.00% | +0.903% | +19.39% | 5.27% | 5/5 |
| Relative L/S / 24h / low vol / trail / fixed / nonpaying | 10 | 90.00% | +1.068% | +10.96% | 8.22% | 4/5 |
| Relative L/S / 24h / low vol / trail / vol target / nonpaying | 10 | 90.00% | +1.068% | +10.93% | 8.22% | 4/5 |
| Relative L/S / 24h / none / trail / vol target / nonpaying | 14 | 71.43% | +0.641% | +8.85% | 11.36% | 4/5 |

With a descriptive screen of ≥30 forward baskets, positive expectancy and
positive return, the highest-fold-consistency config was the **4h spread
pair / BTC trend / trail / fixed / nonpaying**: 49 baskets, 53.06% wins,
+0.132% expectancy, +5.80% return, 11.50% drawdown, 4/5 positive folds.
The global selector never picked it; the spread-pair-only selector picked
it in one forward fold. Treat it as a research candidate, not a confirmed edge.

[Full fixed-config leaderboard (360 rows)](logs/fixed_oos.csv) ·
[All config × train/test folds](logs/config_folds.csv.gz) ·
[All config × chronological windows](logs/config_windows.csv.gz)
