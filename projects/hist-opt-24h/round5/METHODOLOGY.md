# Round 5 methodology

## Data, folds and causality

Run from `projects/hist-opt-24h/` with the existing pinned requirements:

```sh
python -B -m round5.run --out round5/repro
python -B -m unittest discover -s tests -v
```

Replay the same checksummed [Round 4 snapshot](../round4/data/manifest.json)
and [windows](../round4/logs/windows.csv): native Hyperliquid 4h candles and
hourly realized funding, 12 perps with point-in-time listing availability,
three train-seed folds and 16 forward 42-day folds. Full data run from
2024-09-04 20:00 through 2026-11-21 12:00 UTC (exclusive); forward windows
start 2025-01-18 12:00 UTC. No new data were fetched. The 600-hour reserve
begins 2026-11-21 15:00 UTC; the intervening 3h are also excluded. The
runner rejects any fold touching the reserve and verifies each execution's
last 4h bar; the audit test checks every execution against both boundaries.

Evaluate entry and regime changes at 00:00 UTC only, with fully closed
4h price inputs. Rolling funding uses the last 72 or 168 hourly events
through the hour before the order, checking that publication occurs
within each event's stamped hour. Missing required history prevents
signal generation. Start flat, flatten at the last close of each fold,
and never re-enter on the same bar as an exit. No parallel sleeves.

## Fixed families

| Family | Grid | Frozen default |
|---|---|---|
| BTC trend | 1/3/7-day closed returns × long/short or long/cash × 20%/35% annualized target | 3d long/short, 20% |
| Cross-perp carry | 3/7-day funding mean × dollar-delta or BTC-beta hedge × 2×/3× projected cost gate | 7d dollar-delta, 2× |
| Macro switch | 30/60-day BTC trend × 70th/85th vol-percentile cap; default trend/carry sleeves | 60d, 70th |

**Trend:** buy BTC when the selected return is above +1%; in long/short
mode short below −1%; otherwise hold cash. Size to the lesser of 1× or
the target divided by annualized 20-day close-to-close 4h volatility
(sample standard deviation × √2190). Keep entry sizing while held to
avoid rebalancing fees. Exit at the daily open when the desired sign
changes, or at the next 4h open after a closed price mark falls 8 points
of entry gross notional from its high-water (initially zero, adverse entry
fill included; funding and fees excluded from the stop mark).

**Carry:** compare all ordered pairs of distinct listed perps. Dollar-delta
hedge is +0.5/−0.5 notional at entry, not equivalent to long spot and
short the same perp. BTC-beta hedge uses covariance with BTC divided by BTC
variance on 30 days of 4h returns; for two positive estimated betas use
long share `beta_short / (beta_long + beta_short)`, with 25–75% limits.
Hold the hedge weights fixed in units until exit. Estimated neutrality
is only at entry; neither version hedges cross-coin spread moves or
isolated liquidation. No spot, borrow, lending or free synthetic leg.

Project carry as minus signed notional weights times trailing mean hourly
funding times lookback hours. Require projection ≥2× or ≥3× estimated
round-trip cost (weighted twice taker fee plus per-side slippage), rank by
projection less cost, and enter at 1× total gross. Recompute using the
original pair and weights daily; exit when projection drops to ≤0.5×
cost or history becomes unavailable. No switch to a higher-ranked pair
while the position remains open and no price trailing stop on carry.
The filter ranks on historical funding only; prices still affect the
realized P&L. Favorable projected funding is not guaranteed or risk-free.

**Macro:** rank current 20-day realized BTC vol against its trailing
60-day 4h estimates (inclusive percentile rank). Go to cash above the
cap or if history is insufficient; below the cap route to the default
trend when absolute BTC 30/60-day return is at least 5%, otherwise route
to the default carry. The macro trend sets the route, not the side: the
underlying 3-day trend still controls direction. Exit if the daily route
changes; the replacement can enter on a later daily open. Both sleeves'
ordinary cash/exit conditions still apply.

**Benchmarks:** cash earns zero; the BTC comparator buys the BTC perp at
1× at each fold open and holds to each fold close, paying costs and
funding. This is fold-reset buy-and-hold, not an uninterrupted spot
investment; the distinction affects both carry and total fees.

## Fills, selection and uncertainty

Taker fee 4.5 bps and adverse 2–10 bps asset-tier slippage per side.
Opening funding goes to pre-existing legs (including open exits);
interior hourly funding is charged on opening marks to legs held to the
close. An intrabar-liquidated leg pays only through the open. Use the
Round 4 maintenance proxy (half inverse of venue max leverage at snapshot)
and isolate each leg's collateral; opening gaps take precedence over
scheduled exits, and later wicks cannot override an open exit. Entry
sizing never uses >1× gross. Mark hypothetical exit prices with costs
each 4h; no maker, order depth or impact model. P&L is mid-to-mid gross
less separately recorded slippage and fees, plus signed funding and
isolation adjustment. Windows compound from fold-start NAV; basket
expectancy is unweighted per opening gross, not per account NAV.

For each family independently, train on exactly the three immediately
preceding complete windows. A case is eligible with ≥2 baskets total,
≥2 positive NAV windows, positive expectancy and positive compounded
training NAV return. Rank lexicographically by worst-window NAV return,
then compounded training NAV return, then config ID. Hold the selected
configuration unchanged for the next fold, or stay in cash if none qualify.
Also score every fixed case across all 16 forward folds.

Apply the [Round 4 inference procedures](../round4/METHODOLOGY.md#statistical-tests)
to every case and comparator: 10,000 whole-fold bootstrap resamples for
expectancy, exact one-sided sign permutation of summed fold NAV returns,
and the approximate weekly Deflated Sharpe probability. The trial count
is 1,014 from Rounds 1–4 plus 24 fixed configurations and three selectors
in Round 5 = 1,041 (descriptive benchmarks excluded). Folds without trades
are included in permutation and Sharpe; bootstrap resamples with no trade
are undefined and excluded. Sparse carry samples can yield a misleadingly
narrow or degenerate interval; it is not independent confirmation. Cash's
expectancy and Sharpe are undefined. The data overlap the history used to
motivate these studies; inference is historical, not live or prospective.

## Audit

`logs/{protocol.json,windows.csv,configs.csv}` identify the snapshot, folds
and tested grid. `selections.csv` identifies the training windows, eligible
count and chosen case (including cash); `config_windows.csv` contains all
scores; `oos_statistics.csv` includes uncertainty for every case.
`trades.csv.gz` and `legs.csv.gz` retain all executions, wins and losses,
including the selected-policy copies. Join by `(config_id, window, basket_id)`.
The basket log has entry/exit reasons and signal/barrier or regime values
used in each decision, sizing and P&L. Trade timestamps are UTC open times
of the recorded 4h bars; use `exit_phase` for the fill phase. The leg log
records trade direction, mid references, fills, fee, slippage, funding and
liquidation adjustments. Summing basket P&L over fold-start equity
reconciles to each config/window's NAV return.
