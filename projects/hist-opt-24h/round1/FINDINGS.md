# Round 1 findings and next-round handoff

**Optimizing raw win rate would have selected many losing setups.** There were
215 configs with at least 50% wins but negative net expectancy in the forward
windows. For example, the 13:00 UTC 1× short with the 12h (+0.9%/−1.6%) exit
won **60.50%** of 1,000 trades yet produced **−0.079%** expectancy, a **0.85**
profit factor and **−9.87%** portfolio return. The 36h profile for the same entry
won less often but earned more on a net basis. Out of 520 trials, 40 showed
positive net expectancy and just six also cleared the minimum trade and positive
portfolio return requirements. Those six collapse to two distinct entry/exit
profiles once leverage is removed.

**The train-only global selector earned money, but the result was concentrated.**
It won **50.00%** of 474 trades with **+0.097%** per-trade net expectancy and
**+5.41%** return, but just **two of five** folds were profitable. The final
research fold returned **+11.38%** after the first four had
compounded to approximately **−5.36%**. No family-only selector had both
positive expectancy and positive portfolio return. Funding fade/follow and
rotation selected cash in every test fold because no setup satisfied the
training gates; their rejected fixed-config experiments are still in the audit.

**Leverage magnified drawdowns, not the win rate.** The exploratory 13:00 UTC
short / 36h strategy had the same trade outcomes across leverage levels, but max
drawdown rose from **18.65% at 1× to 67.40% at 5×**. No liquidation was observed
in the recorded windows; this is not evidence of safety. Tight stops, hourly
trade-price candles used as mark proxies, and the limited sample cannot establish
tail risk. The engine's gap-liquidation path is covered by a synthetic test.

## What was kept

- 38,400 venue candles and 38,400 funding events, with source metadata and
  SHA-256 hashes. Data covers **2026-05-30 15:00 UTC** inclusive to
  **2026-12-16 15:00 UTC** exclusive.
- All **2,600** config/fold comparisons and **50** policy/fold results.
- **438,335** executed trade rows, including **312,635** in test windows and
  **228,495** losses across all evaluated windows. These are simulation rows
  across configurations, not independent market events. No losing configs
  or executions were sampled out. See [audit fields](../METHODOLOGY.md#metrics-and-full-audit).

## Proposed Round 2 priorities

1. Use the research folds to check if session shorts retain an edge when
   stratified by coin, weekday and volatility, and compare with exposure- and
   direction-matched non-session shorts. Measure concentration before expanding
   the parameter grid.
2. Stress fees and slippage and flag exposure and concentration. The two
   exploratory profiles' net edge is only about **5.3 and 1.9 bps** of notional
   per trade. Keep 1× as a baseline and model worse gaps and mark prices before
   considering higher leverage.
3. Precommit one candidate or train-only selection rule, a cost-stress schedule,
   and minimum trade/expectancy criteria before a confirmation run. Preserve
   **2026-11-21 15:00 to 2026-12-16 15:00 UTC** until that rule is locked.
   Do not retune based on confirmation results. Longer 4h snapshots or subsequent
   fresh unseen periods can test robustness across more regimes; avoid mistaking
   a higher win rate on reused windows for stronger evidence.
