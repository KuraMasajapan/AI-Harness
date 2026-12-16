# Round 1 leaderboard

Five forward folds from **2026-07-19 15:00 UTC** to **2026-11-21 15:00 UTC**
(exclusive). Expectancy is per trade as a percentage of opening notional,
after fees, slippage and funding. Positive folds measure portfolio return.
The final 600 hours through **2026-12-16 15:00 UTC** remain unscored.

## Walk-forward: train-selected policies

The **global** policy selected one config from the rolling train window before
each test fold. The family rows run that same selector within each family.
The table is ordered by the prespecified win-rate score; the first row is not
necessarily profitable.

| Policy | Trades | Win rate | Net expectancy | Profit factor | Net return | Max DD | Positive folds |
|---|---:|---:|---:|---:|---:|---:|---:|
| RSI fade | 70 | 58.57% | −0.171% | 0.73 | −1.52% | 2.49% | 1/5 |
| **Global** | **474** | **50.00%** | **+0.097%** | **1.13** | **+5.41%** | **10.42%** | **2/5** |
| Band fade | 187 | 49.20% | −0.168% | 0.79 | −3.90% | 5.51% | 1/5 |
| Session | 498 | 42.17% | −0.033% | 0.96 | −2.72% | 17.33% | 1/5 |
| MA cross | 189 | 41.27% | −0.118% | 0.87 | −2.87% | 9.93% | 1/5 |
| Squeeze | 92 | 30.43% | −0.456% | 0.56 | −5.12% | 7.68% | 0/5 |
| Breakout | 73 | 20.55% | −0.818% | 0.29 | −7.25% | 8.27% | 0/5 |
| Funding fade, funding follow, rotation | 0 each | — | — | — | 0.00% | 0.00% | 0/5 each |

[All policy results](../logs/policies_oos.csv) · [Per-fold selection and outcomes](../logs/policy_folds.csv)

## Exploratory: top five fixed configurations by forward-window score

These rows were selected **after** comparing the five forward windows. They are
not independent validation or five distinct strategies. In this case the top five
are one strategy at different leverage; they executed the same 859 trades.

| Rank | Entry and exit profile | Leverage | Trades | Win rate | Net expectancy | Profit factor | Net return | Max DD | Positive folds |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 13:00 UTC short / 36h | 1× | 859 | 44.82% | +0.053% | 1.07 | +4.68% | 18.65% | 3/5 |
| 2 | 13:00 UTC short / 36h | 2× | 859 | 44.82% | +0.053% | 1.07 | +7.18% | 34.40% | 3/5 |
| 3 | 13:00 UTC short / 36h | 3× | 859 | 44.82% | +0.053% | 1.07 | +7.35% | 47.57% | 3/5 |
| 4 | 13:00 UTC short / 36h | 4× | 859 | 44.82% | +0.053% | 1.07 | +5.18% | 58.47% | 3/5 |
| 5 | 13:00 UTC short / 36h | 5× | 859 | 44.82% | +0.053% | 1.07 | +0.80% | 67.40% | 3/5 |

The only other eligible configuration was **00:00 UTC short / 36h / 1×**:
852 trades, 43.78% wins, +0.019% net expectancy, 1.02 profit factor, +0.88%
return, 20.44% max drawdown, two positive folds.

[Every fixed config, including failures](../logs/fixed_oos.csv) · [All train/test rows](../logs/config_folds.csv.gz)
