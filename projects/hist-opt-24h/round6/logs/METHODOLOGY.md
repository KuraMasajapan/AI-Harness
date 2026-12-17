# Round 6 pre-reserve exploration

Run `python -B -m round6.run --out round6/repro` from the project root.
The runner reads only the checksummed native 4h and realized hourly
funding data ending 2026-11-21 12:00 UTC, and scores exactly the 16
forward windows used by Rounds 4–5. No training selector, live orders or
reserve data. The first 3 hours before the sealed boundary are not used
here because they do not form a complete 4h bar.

Use the fixed major-perp cohort BTC/ETH/SOL/HYPE with no retrospective
listing fills: a sleeve earns zero until it has both valid momentum and
120 successive 4h returns for its volatility estimate. The cohort is
still retrospectively specified, not a reconstructable historical
market-cap ranking. At 00:00 UTC decide long above +1% and short below
−1% closed 7/14/21-day return; otherwise cash. Size once at entry to
`min(1, 20% / annualized 20-day 4h volatility)`; no intra-trade size
rebalance. Same 8%-of-gross close-confirmed trailing stop, next-open exit,
hourly funding, isolated liquidation proxy, window resets and costs as
[Round 5](../../round5/METHODOLOGY.md). An exit is not followed by
an entry on the same bar.

Four portfolios (three individual horizons and the 7/14/21-day blend)
with two fee schedules = eight cases. Each coin/horizon sleeve targets
the same standalone volatility and receives equal fold-start capital;
cash remains in sleeves that cannot trade. This is an equal *target
risk budget*, not covariance-adjusted risk parity; overlapping horizons
can be very correlated. Sleeves compound independently without internal
netting or rebalancing. Taker fee 4.5 bps/side; the maker sensitivity uses
1.5 bps with the same adverse slippage, price timing and automatic fill
assumptions; it is **not** proof of passive execution. Slippage is
2 bps BTC/ETH, 4 bps SOL, 6 bps HYPE.

See [scores](oos_statistics.csv) for each config's 10,000 fold-bootstrap
expectancy interval, exact one-sided fold-sign permutation and weekly
approximate Deflated Sharpe probability (1,049 trials across six rounds).
As in Round 4, fold-sign symmetry/independence and independent
null-Sharpe assumptions are approximations. Historical OOS is not
prospective. Expectancy uses unweighted underlying basket returns; NAV
and drawdown use fold-start sleeve allocations.

[Config/fold scores](config_windows.csv), [basket outcomes](trades.csv.gz),
[leg fills](legs.csv.gz), and [decision evaluations](decisions.csv.gz)
retain every good and bad result. Decisions cover daily evaluations and
non-daily exits; a quiet non-daily bar is just a mark and funding accrual.
Join trades and legs by config, window and basket; decision timestamps
denote the bar open, with the modeled fill phase in the trade log.

| Horizon | Taker NAV / DD | Maker-fee NAV / DD | Taker permutation p | Taker expectancy 95% CI |
|---|---:|---:|---:|---:|
| 7d | +20.01% / 13.27% | +23.32% / 12.57% | 0.179 | [−0.554%, +0.929%] |
| 14d | +7.21% / 17.64% | +9.73% / 17.12% | 0.350 | [−1.145%, +1.296%] |
| 21d | +13.91% / 16.17% | +16.47% / 15.23% | 0.243 | [−0.638%, +1.128%] |
| 7/14/21d | +14.12% / 12.49% | +16.92% / 11.46% | 0.239 | [−0.642%, +0.955%] |

None cleared positive statistical significance. The blend had the
lowest modeled drawdown under both fee schedules but did not have the
highest return. The eight cases share calendar windows, assets and trades.
