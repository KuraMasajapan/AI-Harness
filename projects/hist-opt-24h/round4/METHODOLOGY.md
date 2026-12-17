# Round 4 methodology

## Snapshot, research windows and holdout

Run from `projects/hist-opt-24h/` after installing the pinned
[requirements](../requirements.txt):

```sh
python -B -m round4.run --out round4/repro
python -B -m unittest discover -s tests -v
```

The checked-in snapshot is sufficient for an offline run. Hyperliquid public
`candleSnapshot` supplies native, UTC-aligned **4h** OHLCV; hourly realized
funding uses bounded pages from the same venue, reusing the checksummed
Round 1/3 funding cache only on its overlapping research hours. No proxy price
or funding series is spliced into any fold. The 12-coin cohort is fixed to
the Round 3 list: eight core coins plus ADA, BNB, SUI and LTC. Listing
availability is point-in-time within that cohort: a coin cannot qualify
before it has the required contiguous closed bars and known funding. The
cohort itself is retrospectively chosen and excludes delisted markets.
If an hourly funding event is missing (for example, a partial listing
bar), keep only that coin's contiguous funded tail after the last affected
bar. Report both the returned and retained history; duplicates or gaps
after this trim are hard errors. No funding is backfilled with zero.
The [manifest](data/manifest.json) records per-coin dates, counts and trim,
request bounds, venue and SHA-256. Capture is paced to the documented limit.

An independent BTC depth check on 2026-12-17 UTC used the same request start
(2023-01-01) and two pre-holdout ends separated by 100 native bars. Both
began at 2024-09-04 20:00 UTC, exactly 5,000 bar intervals before the
current 4h open at the time of the probe. The earlier request returned
4,746 bars and the later one 4,846: moving the end back does not move
the oldest accessible candle back. The current trailing cap, minus
bars excluded by the sealed boundary, explains the retained depth.

The same **600-hour holdout beginning 2026-11-21 15:00 UTC** remains
sealed. The last possible full native candle closes at **12:00 UTC** that
day; the partial 3h before the holdout is not used. Neither fetched data
nor trade bars enter the reserve. The runner checks the end of every
execution candle against the holdout, and the unit suite checks the full
emitted trade audit.

Use consecutive 42-day windows (252 bars) ending at the cutoff, with the
leading partial window used only for indicator warm-up. First three windows
seed risk weights; following windows are test windows, flat at the start
and forced flat by the last close. Standalone rules are fixed, not
optimized on any of these windows. The ensembles estimate weights from
exactly the preceding three windows, then freeze them for the next test
window. `before_round1_snapshot` excludes any test window whose closing
boundary is after the Round 1 dataset start (2026-05-30 15:00 UTC); it is
an older historical replication, not a genuinely prospective result.

For descriptive grouping only, realized BTC close drawdown ≥20% gives
`crash`; otherwise return ≥10% gives `bull`, return ≤−10% gives `bear`,
and other windows are `chop`. Return is from the close immediately before
the window to its last close; drawdown is measured within the window.
Separate bull, bear and crash flags preserve overlapping conditions, so a
bearish fold can also be a crash. Regime labels do **not** select strategies
or weights.

## Frozen rules and prespecified sensitivity cases

- **12h relative L/S:** aggregate three complete 4h bars at UTC 00:00 and
  12:00. Rank eight-closed-bar returns. Long the highest two and short
  the lowest two, equal gross notional per leg. Only enter when BTC
  12-bar realized volatility is at or below its own median of the previous
  24 vol estimates. Core eight-cohort baseline; 120-hour max hold.
- **4h capitulation:** closed four-hour return ≤−3%, drawdown ≤−6% from the
  preceding six bars' high, base volume ≥1.5× prior-20-bar median and
  current true range ≥1.5× prior-12-bar mean true range. Buy up to two
  deepest eligible drawdowns, equally weighted. Expanded 12-cohort
  baseline; 32-hour max hold.
- **Both:** signed projected funding cost must be nonpositive at entry.
  Calculate it from intended basket weights and each leg's event one
  hour before entry, only if its raw publication time precedes the order.
  A 1e−15 tolerance avoids floating-point artifacts at zero. The funding
  gate is required for Round 4; the two corresponding Round 3 leaders
  were not funding-gated. No entry parameter or sleeve is optimized.
  Test each at 1× gross, plus predeclared sensitivities for 0.5× gross,
  the other universe, and allowing up to 0.125 bps/hour of projected
  funding cost. Never add to an open sleeve basket.

ATR and trailing parameters match Round 3: simple mean true range over
the preceding 12 closed strategy bars, normalized per leg and weighted
by absolute entry exposure. Stop on a marked basket loss of 1.5 ATR;
after the close-marked high-water reaches +1.25 ATR, exit on a 1 ATR
retracement. Signal and time exits fill at the next native 4h open (or
the final 4h close for forced flattening), **not** the hourly clock used in
Round 3. Signals, gating, costs and time caps are comparable, but sub-4h
execution cannot be reconstructed from native 4h OHLCV. This is not an
exact replay of Round 3's execution.

## Realized costs, sizing and ensemble

Taker fee is 4.5 bps each side with adverse 2–10 bps slippage per fill
using the Round 1 and 3 coin tiers. There is no maker, market impact or
order-book model. Charge pre-existing legs the funding event at the 4h
open, and charge the three interior hourly events to legs held to that
close. A fresh entry does not pay the opening event; an immediate open
exit does not pay later events. Mark funding notional at each containing
4h candle's open; the funding rates themselves are actual hourly events.
At 1× each leg's notional is fully collateralized, using half the
inverse venue max leverage at capture as approximate maintenance rate.
Use opening gaps and adverse wicks plus funding accrued through the
opening as a liquidation proxy. At an intrabar liquidation, affected
legs settle at the proxy trigger with no subsequent within-bar funding;
other legs close that candle. Both funding marks and intrabar sequencing
are approximations. The 0.5× sensitivity keeps the same fully
collateralized positions with the remaining half in cash.

Each ensemble combines the two frozen 1× sleeves with independent
compounding and no reallocation within the 42-day fold. At its start,
estimate each component's marked 4h return volatility from the preceding
three completed windows:

- **Equal risk** uses inverse volatility (equal marginal risk contributions
  for two unlevered sleeves before clipping).
- **Vol weighted** uses inverse variance to allocate more aggressively
  toward the lower-volatility sleeve.

Clip each weight to 25–75%; use 50/50 if either training volatility is
missing or effectively zero. No ensemble overleverage or cross-margin
sharing. Report actual OOS component correlation rather than assuming
orthogonality. Ensemble expectancy is per underlying basket's opening
gross notional (same fills for either blend); portfolio NAV, Sharpe,
drawdown and fold returns reflect the differing risk weights. Portfolio
P&L per basket is also logged as a fraction of fold-start equity.

## Statistical tests

- **Expectancy 95% interval:** percentile interval of the mean net return
  per basket, 10,000 bootstrap resamples of *whole test folds*, seed
  20261217; sums divided by sampled trade counts. This retains clustering
  within a fold, but does not remove dependence between folds.
- **Permutation p-value:** exact one-sided sign permutation of summed
  NAV returns across scored folds (all `2^N` signs), including flat
  folds. The null assumes independent, sign-symmetric fold returns.
  This is not an IID trade test or a random-entry execution benchmark.
- **Approximate Deflated Sharpe probability:** form one NAV return per
  nonoverlapping week (six per fold). Estimate Sharpe, standardized skew
  and kurtosis; compare using the probabilistic Sharpe adjustment to
  the expected maximum of independent null Sharpes over all tested
  config counts from Rounds 1–4. Null Sharpe SD is approximated by
  `1/sqrt(weekly_samples-1)`, not inferred from archived weekly Sharpes
  (not recorded for all prior configs). Related configs, fat tails and
  residual serial dependence limit interpretation. Both full and
  non-overlap tables report the same fixed tests; neither is the holdout.

## Audit schema

| File under `logs/` | Contents |
|---|---|
| `configs.csv`, `windows.csv`, `protocol.json` | Exact configurations, venue and regime per fold, input hashes, window boundaries and deflation count. |
| `config_windows.csv`, `oos_statistics.csv` | All config/fold scores (including standalone training and failures); stitched forward results and statistics for both date subsets. No ensemble is run without a prior training window. |
| `ensemble_weights.csv`, `ensemble_diagnostics.csv` | Pre-entry train-only forecasts, exposures and window bounds, measured OOS correlation and component basket counts. |
| `trades.csv.gz`, `legs.csv.gz` | All simultaneous/independent executions under all configs, including the allocated ensemble copies; entry rule/indicator values, exact exit reason and barrier values, prices and fee/funding/gross/isolation/net P&L. Join by `(config_id, window, basket_id)`. Unix UTC times are the 4h candle opens; use `exit_phase` for modeled phase. Summing `pnl_over_fold_start_equity` reconstructs fold NAV return. Unexecuted candidates can be reproduced but are not stored individually. |
