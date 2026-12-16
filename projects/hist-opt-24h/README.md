# Historical paper-trade optimization: Round 1

This offline research project uses public Hyperliquid perpetual-market observations.
It does not place orders, use account credentials, or test a live deployment.
Round 1 is the first handoff for a **24-real-hour sprint**, not a 24-hour market sample.

- [Round 1 leaderboard](round1/LEADERBOARD.md) and [findings](round1/FINDINGS.md)
- [Methodology, rules, metrics and audit schema](METHODOLOGY.md)
- [Source snapshot and checksums](data/manifest.json), [complete audit](logs/)

## Reproduce or extend

From `projects/hist-opt-24h/` with Python 3.10+:

```sh
python -m pip install -r requirements.txt
python -B -m unittest discover -s tests -v
python -B -m sim.run --out logs/repro
```

Use a new output directory for each experiment; the runner refuses to overwrite
an existing audit. It records the input manifest and the walk-forward protocol.
The checked-in snapshot is sufficient for an offline rerun. For a new snapshot,
use `python -B -m sim.data --end <exclusive-UTC-boundary> --out data/new`, then
pass `--data data/new` to the runner. Hyperliquid's hourly candle history is
capped near 5,000 candles; save each immutable snapshot rather than assuming
older bars will remain retrievable.

For the next round, commit the candidate, cost schedule and acceptance criteria
before opening the reserved period. Use the Round 1 audit to iterate on research
folds; do not relabel those folds as an untouched test. If another round uses the
reserved period, keep its results separate and reserve fresh unseen data for any
further confirmation.
