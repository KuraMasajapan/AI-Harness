# Copy-trade lab

Paper-only discovery and copy simulation for Hyperliquid public data. It never calls an order endpoint or signs a transaction.

## Japan / $100 venue reality

| Venue | Public discovery | $100 paper viability | Japan caveat |
|---|---|---|---|
| Hyperliquid leaderboard / Vaults | Yes: public leaderboard, vault summaries/details, wallet state/fills | Best fit for this lab; no minimum for paper simulation | Verify current Japanese regulatory/tax position before any live funds; this project stays paper-only |
| Polymarket wallets | Public markets and wallet activity are observable | Possible for simulation, but positions are event-share based and not directly portable to perp copy sizing | Japan availability/restrictions and event-contract treatment require current legal review; no API copy execution here |
| Bitget copy trading | Product/API exists in some regions | $100 may be below practical sizing after minimums, spread and fees | Japan service availability and product eligibility can change; do not assume access |
| Bybit copy trading | Product/API exists in some regions | $100 is technically small and fee/slippage sensitive | Japan users face regional product restrictions; verify official eligibility before use |
| OKX copy trading | Product/API exists in some regions | $100 is fee/minimum sensitive | Japan availability and derivatives eligibility are restricted/subject to change |

The ranking script does not fabricate Sharpe, Sortino, max drawdown, or win rate: the public leaderboard endpoint exposes aggregate windows, not a daily return series. Those metrics require storing fills/equity snapshots over the observation period. Month/all-time windows are used as a conservative persistence filter and candidates must be re-checked immediately before copying.

## Run

```bash
python3 projects/copy-trade-lab/discover.py --limit 10 --out projects/copy-trade-lab/data/candidates.json
python3 projects/copy-trade-lab/paper_copy.py <address> [address ...] --hours 24 --out projects/copy-trade-lab/data/paper_copy.csv
```

The GitHub Actions workflow runs discovery and a 24-hour paper observation on a scheduled/manual runner, uploads the CSV artifact, and commits audit artifacts. It uses only public endpoints and has no secrets.
