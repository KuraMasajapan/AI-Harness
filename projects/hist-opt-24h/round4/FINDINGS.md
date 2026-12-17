# Round 4 findings

**Neither survivor confirmed positive net expectancy, and blending them did
not rescue the result.** Do not promote any Round 4 configuration or open
the reserve to choose a winner.

## Coverage and sample targets

Native Hyperliquid 4h candles and hourly funding cover **2024-09-04 20:00 to
2026-11-21 12:00 UTC** (end exclusive); HYPE begins 2024-12-05 12:00 UTC
after one unfunded partial listing bar was dropped. Twelve assets yielded
**57,602 candles and 230,408 funding events**. The measured trailing cap is
5,000 bars; only 4,846 closed bars per full-history coin preceded the seal.
No proxy feed was needed. The 16 forward folds included two bullish,
five bearish (all also crashes), seven crashes and seven chop windows;
these overlapping descriptive flags did not affect decisions.

The primary sleeves generated **137 distinct forward baskets together**,
versus 45 across the two Round 3 leads. Neither primary sleeve alone hit
100 (82 relative, 55 capitulation); the bounded-funding capitulation
sensitivity did (130) and performed worst. The two blends reuse the same
137 baskets and are not independent confirmation or twice the sample.

## Rounds 1–4

| Round and experiment | Positive folds | Net expectancy | NAV return |
|---|---:|---:|---:|
| [1](../round1/FINDINGS.md) — train-only global selector | 2/5 | +0.097% | +5.41% |
| [2](../round2/FINDINGS.md) — stability-first global selector | 0/5 | −0.454% | −20.48% |
| [3](../round3/FINDINGS.md) — same-eligibility Wilson selector | 2/5 | +0.374% | +6.49% |
| 3 — relative L/S, 20 baskets | 5/5 | +0.903% | +19.39% |
| 4 — corresponding funding-gated relative L/S, 82 baskets | 5/16 | −0.502% | −35.41% |
| 3 — capitulation, 25 baskets | 4/5 | +0.987% | +23.97% |
| 4 — corresponding funding-gated capitulation, 55 baskets | 6/16 | −0.489% | −29.22% |
| 4 — equal-risk / volatility-weighted blends | 7/16 / 6/16 | −0.496% each | −32.11% / −32.42% |

These are not identical estimands: Round 1 counted individual trades; later
rounds count baskets. The first three global rows were train-selected
(Round 2 had one cash fold, Round 3 three); Round 4 tests fixed signals with
train-only ensemble sizing rather than a global selector. Round 4 adds the
required funding gate and uses a native 4h execution clock, so the result
rejects promotion of these **deployable variants** but does not isolate
whether the gate, clock or market period accounts for the difference.

The 11 older forward folds ending before the Round 1 snapshot also lost
money: relative L/S **−39.70%**, capitulation **−20.13%**, equal-risk
**−30.91%**, and volatility-weighted **−31.72%**; the older relative L/S
expectancy interval was wholly negative [−1.434%, −0.234%]. The full-sample
primary intervals all include zero and no one-sided p-value or deflated
Sharpe supports a positive edge. The two components had low measured 4h
return correlation (**−0.026**), which reduced drawdown at the portfolio
level but did not turn either weight policy profitable.

The win-rate trap remains: bounded-funding capitulation won 50.00% of 130
baskets but lost 0.515% per basket and 57.21% of NAV. Core-8 capitulation
had slightly positive arithmetic expectancy but negative compounded NAV
and a confidence interval that crosses zero; do not select it from these
results. The high-win/negative-expectancy count was 215/520 → 32/360 →
20/124 → 1/10 across different grids, not a like-for-like trend.

## Audit and next decision

All 10 cases, 184 config/window combinations, **967** baskets (891 forward;
531 losses across all windows) and **2,886** legs are retained, including
allocated copies in the ensemble audit. The round adds about **4.3 MiB**
(3.7 MiB snapshot, 596 KiB audit and the runner/docs). Funding capture
took about 17 minutes with pacing; replay uses local data. The final
600 hours beginning 2026-11-21 15:00 UTC had **zero executions**.

Keep the reserve sealed. If researching further, precommit the next rule and
minimum **per-sleeve** trade count, then use an additional disjoint or
prospective sample. Do not choose between these variants on the reserve.
