# Round 3 leaderboard

Five forward research folds ending **2026-11-21 15:00 UTC**. The final
600-hour holdout remains untouched. Net expectancy is per basket as a
percentage of opening gross notional; return and max drawdown use NAV.

## Train-selected policies

All Round 3 policies use only **1× taker** configs; the global policies
use the same pool, and family policies restrict it to one family.
The two new families and relative L/S took no trades under the
stability gate. Flat folds are counted in the five-fold denominator.

| Policy | Positive folds | Baskets | Win rate | Net expectancy | Profit factor | NAV return | Max DD |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wilson rank, stability eligibility | 2/5 | 17 | 76.47% | +0.374% | 3.01 | +6.49% | 3.82% |
| Worst-fold stability, global | 2/5 | 17 | 64.71% | +0.159% | 1.70 | +2.68% | 3.36% |
| Worst-fold stability, spread pairs only | 2/5 | 17 | 64.71% | +0.159% | 1.70 | +2.68% | 3.36% |
| Full Round 1 selector on Round 3 pool | 0/5 | 0 | — | — | — | 0.00% | 0.00% |
| Worst-fold stability, relative L/S, carry, or capitulation separately | 0/5 each | 0 each | — | — | — | 0.00% | 0.00% |

[Complete policy metrics](logs/policies_oos.csv) · [Every selection](logs/policy_folds.csv)

## Controlled single-factor ablation

Four fixed treatments compare to the reproduced Round 2 spread baseline:
49 baskets, **4/5** folds, **+0.132%** expectancy and **+5.80%** NAV return.
Changes below are treatment minus baseline, in percentage points except for
fold counts. The only changed parameter for each fixed row is named.

| Treatment | Positive folds | Δ net expectancy | Δ NAV return | Δ max drawdown |
|---|---:|---:|---:|---:|
| 4h → 12h | 4/5 → 4/5 | −0.506 pp | −16.39 pp | +4.48 pp |
| ATR trail → static ATR target | 4/5 → 4/5 | −0.014 pp | −0.82 pp | 0.00 pp |
| Remove funding gate | 4/5 → 2/5 | −0.201 pp | −10.27 pp | +6.96 pp |
| 1× → 2× | 4/5 → 4/5 | 0.000 pp | +4.27 pp | +10.98 pp |
| Full Round 1 selector → worst-fold stability | 0/5 → 2/5 | — (cash baseline) | +2.68 pp | +3.36 pp |
| Wilson → worst-fold rank, same eligibility | 2/5 → 2/5 | −0.215 pp | −3.82 pp | −0.47 pp |

[Exact controls and deltas](logs/ablation.csv)

## Matched lead replications and broader-universe sensitivity (exploratory)

Each paired row changes only the fee schedule. “Maker” assumes the same
executions as taker at lower fees; it does not model passive fill probability.

| Strategy | Universe | Baskets | Taker folds / expectancy / NAV | Maker-assumed folds / expectancy / NAV |
|---|---|---:|---|---|
| 4h spread, one pair, 40h hold | 8 coins | 49 | 4/5 / +0.132% / +5.80% | 4/5 / +0.192% / +8.95% |
| 4h spread, one pair, 40h hold | 12 coins | 52 | 2/5 / −0.035% / −3.31% | 2/5 / +0.025% / −0.24% |
| 12h relative L/S, two per side, 120h hold | 8 coins | 20 | 5/5 / +0.903% / +19.39% | 5/5 / +0.963% / +20.82% |
| 12h relative L/S, two per side, 120h hold | 12 coins | 20 | 5/5 / +0.769% / +15.94% | 5/5 / +0.829% / +17.33% |
| 12h relative L/S, two per side, 48h hold | 8 coins | 35 | 2/5 / +0.142% / +4.73% | 3/5 / +0.202% / +6.95% |
| 12h relative L/S, two per side, 48h hold | 12 coins | 35 | 2/5 / −0.005% / −0.62% | 2/5 / +0.055% / +1.49% |

## New families: illustrative fixed-config rows (exploratory)

| Experiment | Baskets | Positive folds | Win rate | Net expectancy | NAV return | Max DD |
|---|---:|---:|---:|---:|---:|---:|
| Carry, equal dollar, core eight, moderate, 40h static | 4 | 3/5 | 75.00% | +1.202% | +4.87% | 5.14% |
| Carry, BTC beta hedge, expanded 12, moderate, 40h static | 9 | 2/5 | 66.67% | +0.428% | +3.63% | 9.30% |
| Capitulation, expanded 12, top two, moderate, 32h trail | 25 | 4/5 | 64.00% | +0.987% | +23.97% | 15.65% |
| Capitulation, expanded 12, top two, moderate, 16h static | 26 | 4/5 | 61.54% | +0.842% | +22.20% | 8.75% |

[All 124 fixed configurations, ranked by positive-fold share](logs/fixed_oos.csv) ·
[All 620 config/fold results](logs/config_folds.csv.gz) ·
[All 868 config/window results](logs/config_windows.csv.gz)
