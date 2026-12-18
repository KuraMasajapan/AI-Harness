# Parallel paper-trading validation

This runs T21, BLEND, T14, T7, BTC7, T7-STRONG, T7-BOOK, CASH and BTC-HOLD
concurrently on separate $100 paper ledgers A (fractional) and B (venue quantity
precision, $10 minimum on entries, and entry fee reserve). Each sleeve compounds
its own equal starting allocation; BLEND orders are not pooled. No wallet,
private credentials, signing, or order submission are used. Existing Paper
Arena directories and runs are not used. The real-money verdict remains **NO-GO**.

## Verification, then main trial

Python 3.10+ on Linux, standard library only. Run from the repository root:

```sh
python3 -m unittest discover -s projects/paper-validation/tests -v
python3 projects/paper-validation/cli.py --mode live --once --run-id smoke-01 --report
python3 projects/paper-validation/cli.py --mode verify --run-id verify-01 --report
```

The smoke command checks public metadata, 200 consecutive 4h closed candles
for BTC/ETH/SOL/HYPE, fresh public L2 for all four, and settled hourly funding.
It preregisters a verification-mode run; it does not complete a 24h verification.
Use a new ID for the intended verification or resume the smoke ID. Verification
defaults to the next UTC 4h boundary; use `--start` to specify a future
timezone-qualified boundary. Run on a persistent host for the scheduled window
and allow two minutes at the end for final funding. `--state-dir` overrides
the root; all files are under `<root>/paper-validation/<run-id>/`. Use the same
command/ID (without `--start`) to resume after interruption. `--once --report`
can export a snapshot only when the worker does not hold the run lock; it
does not replace continuous polling. A network error stops the process and
can be resumed; downtime cannot manufacture old fills or successful live checks.

Only after the live report is eligible and the operator reviews it against the
seven acceptance criteria (use the fixture tests for cases not seen live), use
the same clean code commit and a different run ID with:

```sh
python3 projects/paper-validation/cli.py --mode live --run-id trial-01 --verified-run-id verify-01 --report
```

The main trial starts at a new UTC midnight, takes no scores from verification
or from the prior reserve, extends once from 90 to 180 days if either T21 or
T7 has fewer than 100 closes in either ledger, and reports an insufficient
sample if still short. At cutoff, keep remaining positions out of the win rate
and mark them to the terminal 4h close (no synthetic forced close). In live
operation signal observation and book arrival depend on data delivery: the
simulated fill uses the first eligible, observed fresh snapshot, not an
unobserved historical book. An entry expires 30 seconds after the 5-second
delay; an exit remains pending until a sufficiently deep, fresh book or cutoff.
Books are shared across conditions but conditions do not consume each other's
depth. Funding uses confirmed rates and a contemporaneous closed 1h price as
a public mark proxy; missing rates/marks are not imputed. There is no modeled
intrabar liquidation; the stop follows the specified closed-candle rule.

## Outputs

- `manifest.json`: fixed settings, window, code identity, costs and scoring
- `state.json`: atomic, restartable source of truth; do not hand edit
- `decisions.jsonl`, `data_gaps.csv`: signals, outcomes, skips, missing data
- `fills.csv`, `trades.csv`, `funding.csv`: executions, closed trades and hourly accruals
- `weekly_summary.csv`, `summary.json`, `summary.md`: per-condition and paired
  calendar-week results, with whole-week (not trade-level) bootstrap intervals

Drawdown uses closed 4h marks. Spread cost and additional depth slippage are
reported separately; both are already in the fill prices and not subtracted
again. The stress score adds one additional depth-slippage charge to the
same fills, without creating another trade. Weekly/condition totals that
depend on missing data are incomplete, and weekly intervals are descriptive
rather than independent evidence or live-trading approval.
