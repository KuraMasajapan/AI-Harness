# Round 3 methodology

## Snapshots, split integrity, and reproduction

```sh
# From projects/hist-opt-24h/ with the pinned requirements installed:
python -B -m round3.run --out round3/repro
python -B -m unittest discover -s tests -v
```

Round 3 uses the exact Round 1 and 2 seven 600-hour windows: two rolling
training windows then the next unseen (at selection time) test window.
It reuses the original [eight coins](../data/manifest.json) and adds **ADA,
BNB, SUI and LTC** for the same **4,200 research hours**. The
[supplement manifest](data/manifest.json) gives source, margin metadata,
and SHA-256 checksums for 16,800 public Hyperliquid candles and 16,800
funding events. It contains no reserve candles or funding, and the loader
parses only the first 4,200 hours of the original data. Both universes
must align perfectly. No features, results or fills from the final
**600 hours starting 2026-11-21 15:00 UTC** are read into market frames or
simulated; the engine checks the window per trade and the test suite checks
the actual committed trade log.

## Single-factor controls

The fixed baseline exactly reproduces Round 2's **4h / core eight / one
spread pair / original threshold / BTC-trend / ATR trail / nonpaying
funding / 40h maximum / 1× / taker** configuration. Four treatments change
exactly one parameter column each:

| Treatment | What changes | What does not |
|---|---|---|
| Timeframe | 4h → 12h signal and feature intervals | 40-hour holding cap and hourly execution |
| Exit | ATR trailing → static ATR target | 40-hour holding cap, stop multiplier and entry |
| Funding | Nonpaying gate → no entry gate | Realized funding remains included |
| Leverage | 1× → 2× gross exposure and reciprocal isolated margin | Prices, signals, cost schedule, gross-notional metric |

For selector ablation the same frozen **1× taker config pool**, windows
and per-config results feed each policy. The Round 1 rule needs ≥40
combined training trades, positive expectancy and positive NAV, then
maximizes Wilson lower win bound, expectancy, and low drawdown. Round 2's
stability rule needs ≥16 total and ≥4 per training window, with positive
net expectancy and return in each; rank by worst expectancy, mean NAV
return minus its population SD, worst NAV return, trade count, then lower
drawdown. The rank-only control uses the **same stability eligibility**
and swaps only the rank key to Round 1's. Sorted config ID breaks ties.
Ineligible folds stay in cash. All selection is frozen before each test;
fixed-parameter rankings on these already researched windows are exploratory.

## Breadth experiments and new families

- **4h spread fade**: 28 core or 66 expanded log-price ratios. Standardize
  each ratio versus its previous 20 closed observations, excluding the
  current ratio, using population SD. Rank by absolute z; greedily accept
  up to one or three disjoint pairs above 1.75 or 1.25 (ties keep snapshot
  enumeration order). Positive z shorts numerator and buys denominator.
  Each pair receives equal gross notional and splits that equally between
  legs; sharing a name between pairs is not allowed. BTC must be above its
  16-bar SMA; the candidate's signed weighted known funding cost must be
  nonpositive. Max hold 24h or 40h.
- **12h relative L/S**: core or expanded; rank by closed eight-bar return
  and buy/sell the top/bottom one, two or three names. Stable sort breaks
  ties; each side gets half the basket gross notional. Enter only when
  12-bar BTC realized vol is at or below its previous 24-estimate median.
  Max hold 48h or 120h. No predicted-funding gate on this family.
- **4h funding-divergence carry**: among eligible coins pick extreme
  low/high eight-hour mean published funding. Long mean must be ≤0.125 bp
  per hour; short mean ≥0.50 bp; require gap ≥0.50 bp or ≥1.00 bp. Test
  equal-dollar delta hedge and estimated BTC beta hedge (30 closed 4h
  return covariances divided by BTC variance). Beta hedge allocates long
  gross fraction `beta_short / (beta_long + beta_short)`; require finite
  positive betas and 25–75% long gross; skip otherwise. The dollar hedge
  is not necessarily beta-neutral, and the beta hedge need not be
  dollar-neutral or stay hedged after entry. Max hold 24h or 40h.
- **4h capitulation**: closed 4h decline ≤−3%/−5% **and** drawdown
  ≤−6%/−10% from the highest high of the previous six closed 4h bars;
  current 4h traded base volume ≥1.5× its prior-20-bar median and current
  true range ≥1.5× the prior-12-bar mean true range. Long the deepest one
  or two qualifying names equally. Test 16h/32h limits. Both new families
  test static and trailing ATR exits, and both universes.

Inputs are fully closed slower intervals except the known funding signal,
which uses only events whose published timestamps precede entry. Realized
funding, IOC-like adverse execution, fees, mark approximation and ATR
mechanics follow [Round 2](../round2/METHODOLOGY.md#execution-and-accounting)
with an explicit wall-clock maximum holding period. Supplemental slippage
is 8 bps each side for ADA, BNB and SUI, and 10 bps each side for LTC. The
1× taker base uses 4.5 bps each side; the two lead grids also apply **1.5
bps each side** to identical fill logic as an optimistic **fee-only**
sensitivity, not proof of passive fills (no queue, maker fill probability,
rebates or latency). Exits use hourly closed-basket marks; 2× isolated legs
use half-notional starting margin with the same maintenance approximation.

Metrics are per-basket; expectancy and profit factor use unscaled net
returns divided by starting gross notional, while NAV includes exposure.
More pair combinations do not make contemporaneous returns independent.
Taxes, actual venue mark/borrow availability, fill depth and account-level
cross-margin behavior are not modeled.

## Complete audit

| File under `logs/` | Contents |
|---|---|
| `configs.csv`, `protocol.json`, `windows.csv` | Every unique tested config, exact bounds, sources, hashes, selector gates and matched references. |
| `config_windows.csv.gz`, `config_folds.csv.gz` | Marked metrics for every config and every research window (including initial train), every train/test pair and its eligibility/score. |
| `ablation.csv` | Exact matched controls and treatment-minus-baseline changes, including both selector comparisons. |
| `fixed_oos.csv`, `policies_oos.csv`, `policy_folds.csv` | Every fixed forward result; every selected-policy series and its fold picks or cash. |
| `trades.csv.gz`, `legs.csv.gz` | Every executed basket and leg in every window; entry rule and indicator values, exit decisions and values, fills, fee/funding/gross/isolation/net returns, and actual exposure. Join on `(config_id, window, basket_id)`; timestamps are hourly bar identifiers. Unexecuted signals can be reproduced but are not stored individually. |
