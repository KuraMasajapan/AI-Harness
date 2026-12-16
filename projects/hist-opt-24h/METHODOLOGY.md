# Round 1 methodology and decision audit

## Data and validation

- Hyperliquid public `/info`, eight USD-denominated perps (BTC, ETH, SOL,
  HYPE, DOGE, XRP, AVAX, LINK), 4,800 complete UTC hourly candles and 4,800
  published funding events per coin. No account data or external strategy logs
  are used. Universe chosen at capture; it does not represent delisted assets.
- Funding is assigned to its UTC hour by flooring the raw millisecond stamp.
  Signals can see only the prior hour's settled rate if its original timestamp
  precedes the intended order open. Candle strategies use prior closed candles
  only; a signal from candle `i` can first fill at `i+1` open. Session signals
  use the UTC clock and can submit at the indicated open.
- Seven chronological development windows of 600 hours (25 days) each. An
  additional 600 hours are reserved; no features, strategy decisions, execution,
  or performance metrics are computed for them. The cache structurally
  validates all market rows, including the reserve.
- Rolling walk-forward: train on the immediately preceding **two** windows,
  select one config using training outcomes only, and run that frozen config in
  the following window. Five OOS folds; windows that previously served as test
  may enter future training. Positions start flat and close by each window's
  last bar; indicators retain their causal lookback across boundaries. The
  first available candles warm up indicators naturally. No position crosses
  a window boundary, so no outcome used in training uses a test-period price.
- The global selector chooses across all configs; family selectors are fixed
  in advance and choose only within their family. No train winner with fewer
  than 40 trades, nonpositive net expectancy, or nonpositive portfolio return
  can trade its next fold. Eligible configs are ordered by descending Wilson
  lower bound of win rate (nominal 95%), then higher net expectancy, then lower
  close-marked max drawdown, then config ID. No eligible candidate means cash.
- Fixed-config results show what each config would have scored on all five
  forward windows. Ranking those results on the same windows is **exploratory**,
  not a validation of the winning fixed config. The exploratory ranking also
  requires at least 75 trades and positive expectancy and portfolio return.
  Wilson ranking shrinks small samples but makes no correction for searching
  hundreds of dependent configurations; trades and the five folds are not IID.
  Neither rank nor Wilson score is proof of a persistent edge. Validate a
  precommitted policy on the untouched data before drawing stronger conclusions.

## Entry grid

The rules below are evaluated on the same inputs across the grid. Levels are
strict comparisons except where shown. Long and short use symmetrical rules
unless the table states otherwise. All non-session variants are evaluated as
long-only, short-only and both; sessions are crossed explicitly with long and
short, independently, because both simultaneous orders would cancel. Trade
indicators in the audit are the values actually available at decision time.

| Family | Variants and entry logic |
|---|---|
| Breakout | Close above/below the high/low of the preceding 24 or 72 hours (current signal candle excluded from range). |
| MA cross | SMA 8/32 or 24/96 crosses up/down; crossover requires previous fast/slow ordering on the other side or equal. |
| RSI fade | RSI from rolling mean gains and mean losses (not Wilder): below 30 or above 70 over 14h, or below 25/above 75 over 24h. |
| Band fade | Close z-score below/above ±2 over 24h or ±2.5 over 72h against a trailing SMA and population standard deviation through the signal candle. |
| Funding fade | Long below −0.005% / −0.015% per hour, short above +0.005% / +0.015%; use the latest allowed settled funding rate. |
| Funding follow | Same funding thresholds, opposite direction of fade. |
| Squeeze | Prior 12h or 24h range width divided by the previous close is at/below its own trailing 96h 25th percentile (excluding current width); signal close must break that range. |
| Rotation | 24h return: long top 1, short bottom 1; or 72h return: long top 2, short bottom 2. Rank is descending across all eight coins with average rank for ties. Newly eligible assets can enter when flat; loss of rank does not close an open trade. |
| Session | Enter long or short at 00:00 UTC or at 13:00 UTC. Fixed UTC times, not daylight-saving-adjusted market opens. |

Every entry variant is crossed with leverage 1, 2, 3, 4 and 5 and both exit
pairs: **TP 0.9% / SL 1.6% / 12 bars**, and **TP 2.3% / SL 1.4% / 36 bars**.
The positions use static entry-relative TP and SL triggers, not funding or
indicators for exits. No pyramiding, waiting entry orders, or reentry until the
next bar after exit; while a coin sleeve is occupied its new signals are ignored.

## Fills, sizing, costs and exit precedence

- Equal initial allocations in eight isolated coin sleeves; a position uses
  its sleeve's available capital as margin and compounds within the window.
  Unused sleeves stay in cash. Portfolio assets are rebalanced at each window
  boundary; no transfers or cross-margin support within a window.
- All marketable entry and exit fills pay **4.5 bps taker fee per side** on
  fill value. Directional adverse slippage per fill: BTC/ETH 2 bps,
  SOL 4, HYPE/DOGE/XRP 6, AVAX/LINK 8. Maker execution is not assumed without
  a queue or fill model. There is no order-book impact or latency model.
- Hourly funding: long pays when rate is positive, short receives; signs reverse
  for negative rates. Charge the normalized open-hour event to positions carried
  into that bar, at the bar's open as a mark-price proxy, before checking an
  open-gap exit. No charge to new entries at that open. Actual ordering for
  exact-boundary trades and the exchange mark may differ.
- Liquidation approximation: maintenance requirement equals current price times
  the first-tier maintenance rate (`0.5 / venue max leverage at capture`);
  equity is initial margin plus signed mark P&L and funding minus opening fee.
  An isolated liquidation loses the full sleeve margin and cannot reenter that
  window. Ordinary executions are capped at margin loss for the isolated model.
  Mark/index data, historical margin tiers and auction recovery are not modeled;
  historical candle trade prices stand in for liquidation marks.
- Check opening gaps in liquidation → stop → target order; marketable gaps
  fill at the bar open plus adverse slippage. Inside a bar the nearer adverse
  barrier (SL or liquidation) triggers first, and takes priority if both an
  adverse barrier and TP were crossed. Otherwise take TP if touched. Intrabar
  fills are modeled at the trigger plus slippage. Then exit at close after the
  specified hold (entry candle counts as bar one), or at the window's final
  close. Intrabar event times cannot be reconstructed from OHLC data.

## Metrics and full audit

Win = strictly positive net return. Expectancy = average net P&L per trade as
a percentage of opening notional, **not** of margin. Profit factor = sum of
positive net trade returns divided by the magnitude of negative returns. Max
DD uses portfolio NAV marked at each close (including an estimated exit charge
for open positions) and compounds windows in order; not an intrabar drawdown.
Positive-window rate counts windows with positive portfolio return, including
cash windows in the denominator. No-trade performance ratios are blank; zero
losses with positive gains produce infinite profit factor. Return includes
leverage, portfolio sleeves and boundary rebalancing; expectancy does not
mechanically multiply by leverage.

| File under `logs/` | Contents |
|---|---|
| `snapshot_manifest.json`, `protocol.json`, `windows.csv` | Reproduction inputs, split dates, and reserve boundary. Times are Unix UTC milliseconds; candle opening boundaries are inclusive and window ends exclusive. |
| `configs.csv` | Every trial, including directions, thresholds via variant and rule, exit parameters and indicator names. |
| `config_folds.csv.gz` | All configs × every fold, positive, negative and no-trade, with both training and held-out results and training eligibility. |
| `fixed_oos.csv` | Every config's stitched fixed-config exploratory outcome, including ineligible trials. |
| `policy_folds.csv`, `policies_oos.csv` | Training-selected candidates or cash, per-fold test statistics and stitched policy statistics. |
| `trades.csv.gz` | Every executed trade for every config on **all seven evaluated windows**, once per config-window, regardless of outcome. Join by `config_id` and `window` to see a trade's train/test role (training bounds and test ID in `config_folds.csv.gz`) or selected-policy role. Includes direction, entry rule and exact-to-12-significant-digits indicator values, both execution references/fills, the exit bar's OHLC, exit reason and its numeric triggers, gross/funding/fee/isolation contributions and net return. This is an execution audit, not a row per unexecuted candidate/hour. Entry and exit times identify their bars, not observed matching-engine timestamps. |
