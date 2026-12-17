# Round 3 findings

## Round 1 → Round 2 → Round 3

| Global train-only pipeline | Positive/active folds | Win rate | Net expectancy | NAV return | Max DD |
|---|---:|---:|---:|---:|---:|
| Round 1 | 2/5 | 50.00% | +0.097% | +5.41% | 10.42% |
| Round 2 | 0/4 | 43.75% | −0.454% | −20.48% | 22.84% |
| Round 3, worst-fold rank | 2/2 | 64.71% | +0.159% | +2.68% | 3.36% |
| Round 3, Wilson with same stable gate | 2/2 | 76.47% | +0.374% | +6.49% | 3.82% |

All pipelines had five research test folds; Round 3 remained in cash in
the first three. Round 1 counts legs while Rounds 2 and 3 count baskets.
Neither Round 3 score is a new unseen confirmation: strategy candidates
were informed by earlier runs on these same historical windows. The
high-win/negative-expectancy trap persists: **215/520 → 32/360 → 20/124**
configs across the different grids, not a like-for-like trend.

## What the controls actually showed

On the fixed spread baseline, **keeping the nonpaying funding gate** had
the clearest favorable effect: removing it cost two positive folds,
**0.201 percentage points** of net expectancy and **10.27 points** of NAV
return. Slowing to 12h retained four positive folds but turned NAV from
+5.80% to −10.59% because the adverse window outweighed the others.
Keeping the trail helped slightly versus the static target in this
configuration. Doubling leverage did not improve win rate, expectancy
or the number of positive folds; it raised drawdown from **11.50% to
22.48%**. These are one-factor effects in this simulator at this
baseline, not causal evidence of an edge on new market data.

The full Round 1 rule on the identical Round 3 config pool stayed in
cash. With the **same eligibility** as worst-fold ranking, Wilson
delivered **+0.374%** net expectancy vs **+0.159%**, with the same two
positive folds and 17 baskets; this does not support replacing the
Wilson score with worst-fold rank in this small sample. The two rank
policies differed in the selected configuration, not their trading
windows or eligibility lists.

## Breadth and the new families

- **Spread pairs did not survive direct universe expansion.** The same
  gate and entry on 66 pairs instead of 28 gave 52 rather than 49
  baskets but dropped from 4/5 to 2/5 folds and lost money even under
  the maker-fee assumption. Some broadened variants were green, but
  the exploratory expanded multi-pair / looser threshold example
  returned just +1.34% in 2/5 folds (47 baskets). Running more pairs in
  the same window does not create independent samples.
- **Relative L/S survived adding assets, not the higher-turnover test.**
  The matching 120h 12-coin version retained 5/5 positive folds under
  both fees, but still had only 20 baskets. Cutting the max hold to 48h
  increased that to 35 and dropped the expanded taker case to 2/5
  folds and −0.62% NAV. The cheaper fee turned NAV slightly positive,
  not the fold count.
- **Capitulation was the strongest new research lead:** 30 of 32 fixed
  variants had both positive net expectancy and NAV, and the best
  ranked variant earned +0.987% per basket and +23.97% NAV in 4/5 folds
  on 25 baskets. Those variants overlap substantially. Neither it nor
  **funding-divergence carry** cleared the two-window training gate.
  Carry's most active candidate had just nine forward baskets
  (BTC-beta hedge, +0.428% expectancy, 2/5 folds); some variants lost.

## Audit and next decision

All **124** tested configs, **868** chronological observations, **620**
rolling config/fold observations, **4,529** baskets (3,325 test; 2,338
losses across all research windows), and **13,648** fills are retained.
The simulation took **4.28 s** at about **157 MiB** peak RSS. The project adds
about **3.0 MiB** on disk (about 560 KiB supplement and 2.4 MiB audit);
individual gzip logs are 1.17 MB for baskets and 1.11 MB for legs.
The guard and the log test found **zero executions** in the 600-hour reserve.

Before opening the reserve, lock one rule, acceptable fee and drawdown
bounds, and the minimum sample. The reproducible core spread baseline is
a better-supported primary candidate than its expanded version; the
capitulation result warrants a separate precommitted arm or a new
prospective sample, not selection based on the final holdout.
