# Round 5 findings

**Cash beat every train-selected family.** The three selected policies
outperformed a falling BTC-perp benchmark, but lost 32.49% (trend),
27.19% (carry) and 8.46% (macro). No fixed or selected case passed a
one-sided permutation threshold of 0.05, and the best deflated Sharpe
probability was 0.00403. Keep the final 600-hour reserve sealed for
Round 6; do not use it to choose a strategy or threshold.

## What the slower mechanisms showed

- **Trend:** The two 7-day BTC long/short risk targets were the only trend
  configs with both positive arithmetic basket expectancy and positive
  NAV. The 20% target returned +21.60% across 10/16 positive folds on 122
  baskets (median 3 days from entry bar to exit bar), but had 19.67%
  drawdown and an expectancy interval spanning zero (−0.810%, +1.097%).
  All 1-day variants lost NAV, and the selected sleeve lost money in
  aggregate even after four cash folds. A 1-day decision clock limits
  order frequency but did not eliminate repeated turnover near the band.
- **Carry:** The frozen 7d dollar-delta sleeve cleared +7.61% NAV on eight
  forward baskets (median hold 14 days; 29.59% drawdown). It earned
  +0.642% actual funding per basket, but also +0.773% in price-spread P&L
  before costs. The selected carry's two executions earned +0.549%
  funding per basket and lost 14.116% from price spreads before costs.
  Thus a genuine funding credit did not imply a positive hedged return.
  The two 7-day 2× cost arms each had eight baskets, while the stricter
  versions and shorter lookbacks had one or two. Selection went to cash
  on 13 folds; one of the other three had no entries. Do not infer a
  robust carry premium from one favorable setting.
- **Macro:** Every fixed route lost NAV (−6.25% to −19.16%). The selector
  stayed in cash for nine folds, had 3/16 positive folds and lost 8.46%.
  Cash gates reduced some exposure, but switching sleeves did not
  overcome weak signals and spread risk.

Six of 24 fixed candidates won at least half their trades and still had
negative expectancy (all carry, with low counts). A high win rate did
not protect against unfavorable spread moves.

## Rounds 1–5 in context

| Round and experiment | Positive folds | Net expectancy | NAV return |
|---|---:|---:|---:|
| [1](../round1/FINDINGS.md) — global train-only selector | 2/5 | +0.097% | +5.41% |
| [2](../round2/FINDINGS.md) — stability-first global selector | 0/5 | −0.454% | −20.48% |
| [3](../round3/FINDINGS.md) — same-eligibility Wilson selector | 2/5 | +0.374% | +6.49% |
| [4](../round4/FINDINGS.md) — relative L/S / capitulation, fixed | 5/16 / 6/16 | −0.502% / −0.489% | −35.41% / −29.22% |
| 4 — equal-risk blend | 7/16 | −0.496% | −32.11% |
| 5 — selected trend / carry / macro | 4/16 / 0/16 / 3/16 | −0.633% / −13.758% / −0.311% | −32.49% / −27.19% / −8.46% |
| 5 — fixed 7d trend (exploratory best NAV) | 10/16 | +0.096% | +21.60% |

Rounds 1–3 use five earlier research folds; Round 1 scores trades rather
than baskets. Rounds 4 and 5 use the same longer dataset and folds but
different candidate families and sizing, so this is not a controlled
ablation. Historical results here neither establish a profitable edge nor
rule out every slow or short-horizon mechanism.

## Audit and next decision

Saved all 29 cases (24 fixed, three selected, two baselines), 542
config/window rows, 2,557 baskets (2,183 forward and 1,617 losses across
all windows), and 2,617 legs, including selected-policy copies. Replay
took 3.02s at 152,008 KiB peak RSS. The audit occupies about 592 KiB
and reuses Round 4's dataset in place. Every basket and leg reconciled,
with **zero executions in the 600-hour reserve**.

Use cash as the decision baseline for Round 6. If a single frozen
directional candidate must be carried forward, the 7-day, 20%-vol rule
is the strongest exploratory lead here, not a validated strategy.
Precommit the test and minimum sample before opening the reserve.
