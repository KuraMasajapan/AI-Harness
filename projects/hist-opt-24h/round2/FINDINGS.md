# Round 2 findings

**The new selector did not improve forward stability.** Round 1’s global
selector posted **2/5** positive folds, **+0.097%** net expectancy and
**+5.41%** NAV return. Round 2’s global selector posted **0/5** positive
folds (four losing, one cash), **−0.454%** expectancy and **−20.48%** NAV
return. Its worst fold was **−13.12%**; the 12h and 24h candidates never
cleared the two-window training gate. This is a comparison of two complete
research pipelines, not an isolated test of the new selector: entries,
portfolio construction, sizing, exits and trade counting also changed.

**The high-win/negative-expectancy trap shrank in the grid but did not go away.**
Round 2 found **32/360** such configs (8.9%), compared with **215/520** (41.3%)
in Round 1. Among configs reaching 50% wins, the shares were **32/154**
(20.8%) versus **215/245** (87.8%). These are descriptive results across
different grids and sample units, not a causal claim that ATR exits fixed
the problem. The train-selected pair and relative L/S policies still won
**55.88%** and **55.00%** of baskets respectively while losing on expectancy.
The only profitable train-selected family, session short, triggered in
one fold with just seven baskets.

**Slower decisions reduced turnover and fee burden, but evidence got thinner.**
Median forward basket counts per config were **67 / 24 / 13** for 4h, 12h and
24h. The average sum of forward taker fees per config was **5.90% / 2.30% /
1.25%** in gross-notional-normalized trade units (not fees as a percentage
of equity; slippage and funding excluded). A 12h low-vol relative L/S
variant was positive in all five forward folds, but it traded only **20**
baskets and was found after inspecting the grid. The best exploratory
config with at least 30 baskets and positive net expectancy and return was
a 4h funding-gated spread pair (**4/5** folds, **+0.132%** expectancy, 49
baskets). Neither qualifies as a validated policy.

**No failed runs were filtered from the artifacts.** The logs include 360
configs, 2,520 config/window observations, 1,800 config/fold observations,
16,710 basket executions (12,622 forward, 9,042 losses across all windows),
and 58,128 leg fills with cost attribution. The complete audit is **8.8 MiB**
on disk; basket and leg CSVs gzip to **4.30 MB** and **4.50 MB** respectively.
The full simulation took **9.40 s** on the run machine, with peak RSS about
**158 MiB**.

## Next-round recommendation

Keep the last 600 hours sealed until the final-round candidate and acceptance
rules are fixed. In research only, compare the pair candidate to a randomized
direction-matched pair baseline, test conservative fee and funding scenarios,
and rerun with sizing, gates and exits toggled one at a time. Then test the
stability selector on the Round 1 grid to isolate whether the new ranking
helps the same trades, rather than interpreting Round 2’s deterioration
as an effect of selection alone. Do not promote a higher win rate without
positive net expectancy and adequate independent samples.
