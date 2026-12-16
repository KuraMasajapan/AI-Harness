# Round 2 methodology

## Data, holdout, and reproducibility

From `projects/hist-opt-24h/` with the Round 1 [dependencies](../requirements.txt):

```sh
python -B -m unittest discover -s tests -v
python -B -m round2.run --out round2/repro
```

Reuse the captured eight-asset [Hyperliquid dataset](../data/manifest.json) and
the exact [Round 1 splits](../logs/windows.csv): seven flat-start 600-hour
windows, two preceding windows for training and five chronological tests. A
window that has finished may be used in a subsequent training window. The first
window warms up features with only data available at that point. Each window
starts with cash, closes its last basket by the final close, and compounds into
the next scored window.

The 600 hours from **2026-11-21 15:00 UTC** onward are reserved for the final
round. Round 2 verifies the frozen file hashes but restricts CSV parsing to the
first 4,200 hours per coin; it does not parse reserved OHLC or funding rows or
use them to build features. The runner asserts every execution is contained
within its own window and before the reserve. Public historical market data only;
no live orders or credentials.

## Full factorial grid: 360 configurations

- **Cadence:** 4h, 12h, 24h. Each decision uses complete UTC-aligned OHLC
  intervals ending at the decision's hourly open. 4h/12h/24h highs and lows
  aggregate the preceding hours' extrema, and the last constituent hourly close
  is the slower candle close. UTC midnight is the default interval anchor;
  the session family anchors its intervals at 13:00 UTC and enters only once
  daily at that hour. Entries fill on the decision open. Hourly closes govern
  open positions; hourly funding and liquidation do not stop between signals.
- **Families:**

  | Family | Entry rules, before filters |
  |---|---|
  | Session short | Short all eight perps equally at 13:00 UTC. This is a synchronized basket, not Round 1's eight independent sleeves. |
  | Relative long | Long the two largest returns over eight closed slower bars. |
  | Relative short | Short the two smallest returns over eight closed slower bars. |
  | Relative L/S | Both sides of that rank, with 25% gross notional in each of four legs. Ties follow a stable sort in snapshot coin order. |
  | Spread pair | Compare all 28 log-price ratios. Standardize each against the previous 20 slower observations, excluding the current spread, using population standard deviation. Fade the largest absolute z-score if at least 1.75 (first enumerated pair on a tie). Positive z shorts the numerator and buys the denominator; negative z reverses. Weight each leg 50% gross. |

  Long-short and pair baskets are dollar-neutral **at entry**. They are not
  beta-neutral and weights drift; there is no intratrade rebalancing.
- **Regime:** none; BTC trend (last close greater than 16-bar BTC SMA for
  longs and neutral baskets, less for directional shorts); BTC low vol (12-bar
  annualized BTC return volatility at or below the median of the prior 24 such
  estimates, excluding current). Regime filters block entry, never force exit.
- **Funding:** ignore for entry or require nonpaying (`sum(signed entry
  weight × latest known funding rate) <= 0`). Only the previous UTC hour's
  published rate is used and only if its original timestamp precedes entry.
  Actual hourly funding is charged or credited in both variants; the gate does
  not predict future funding.
- **Sizing:** fixed 100% or volatility target **35% annualized**, using the
  sample SD (`ddof=1`) of the prior 12 closed slower-bar portfolio returns
  using the intended signed weights, annualized by `sqrt(365 × 24 / hours)`.
  Target exposure = target / estimated volatility, clipped to **25–100%**
  of equity. One basket at a time; everything else is cash.
- **Exit:** movement is gross signed basket P&L marked to hourly closes,
  relative to slipped entry fills. The distance unit is basket ATR: each
  asset's simple mean true range over the last 12 closed slower intervals,
  divided by its last closed price, then averaged by absolute basket weight.
  It is a constituent-range proxy, not an intrabar estimate of a spread's range.
  Both profiles stop at or below −1.5 ATR. Static targets +2.5 ATR or exits
  after six slower bars. Trailing activates when the hourly-close high-water
  reaches +1.25 ATR, and exits on a 1 ATR retracement from that high-water
  or after ten slower bars. Close-confirmed exits fill at the next hourly open;
  time stops execute at the corresponding open. The window's last close
  flattens anything still open. A stop dominates a conflicting price rule.

### Execution and accounting

Use the [Round 1 taker fee and slippage assumptions](../METHODOLOGY.md#fills-sizing-costs-and-exit-precedence)
(4.5 bps fee per side; 2–8 bps adverse slippage per fill). Charge normalized
hourly funding at the open to incumbent legs before an open exit, excluding
new entries. Opening-price funding notional and trade OHLC for mark triggers
are approximations. Initial margin per leg is its full opening notional;
maintenance uses half the inverse venue max leverage at capture. Liquidated
legs lose their isolated margin. An opening liquidation flattens the basket
at the open; if an intrabar leg liquidation occurs before any scheduled exit,
affected legs settle at their trigger (tested using the adverse hourly wick)
and remaining legs at the close. A pending open exit does not see later wicks.
Every exit leg uses adverse slippage; no maker fills, spread execution latency,
market impact, or cross-margin support.

Net basket return sums gross return minus fee plus funding and isolation
adjustment across legs, per **opening gross notional**. Sized return multiplies
by the opening exposure fraction. Win rate/expectancy/profit factor use
unscaled net basket returns; P&L, fold return and drawdown use sized NAV marked
at each hourly close. A basket is one trade no matter how many legs. That
denominator and portfolio construction differ from Round 1's single-leg trades.

## Training-only selection and interpretation

Each train candidate needs at least **16 baskets total**, **4 per train
window**, and **positive net expectancy and NAV return in each**. Rank by
worst-window net expectancy, then mean training-window NAV return minus its
population SD, worst-window NAV return, more trades, lower marked drawdown,
then config ID. Choose once before the next window; no eligible candidate
means cash. Global, family and timeframe policies all use this fixed rule.
The fixed-config leaderboard reuses forward windows to rank 360 trials and is
explicitly exploratory. Paired sizes and related signals are not independent.
No statistical significance or stable edge is inferred from this search.

## Audit files in `logs/`

| File | Contents |
|---|---|
| `protocol.json`, `windows.csv` | Snapshot hashes, fixed split, reserve cutoff and training gates. Timestamps are UTC Unix milliseconds naming the hour's candle; interpret phase using the corresponding field. |
| `configs.csv` | All 360 configurations and entry rules. |
| `config_windows.csv.gz`, `config_folds.csv.gz` | All config/window results including the first two train windows; each rolling train/test combination with eligibility, downside scores and test results. |
| `fixed_oos.csv`, `policies_oos.csv`, `policy_folds.csv` | Every fixed-config forward score; every train-selected policy and fold, including cash. |
| `trades.csv.gz` | Every executed basket, winners and losers, across train and test windows. Includes rationale, entry indicators (momentum or chosen spread z, BTC regime, ATRs, funding, weights, sizing vol), exit decision/phase and barrier levels, and every P&L component. |
| `legs.csv.gz` | All constituent leg fills, direction and weights, exit OHLC, liquidation threshold and cost breakdown. Join to basket by `(config_id, window, basket_id)`. Neither file samples executions. Unexecuted candidates can be reproduced from the rules and inputs, but are not individually logged. |
