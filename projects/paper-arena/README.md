# Paper Arena — 24h multi-strategy paper trading

14 trading strategies, $100 USDC paper bankroll each, trading simultaneously on
**live quotes**: Hyperliquid perps (marks, hourly funding, 1h/4h candles),
Coinbase spot, Deribit index + option chain. Paper only — nothing here can or
will ever send a real order.

## Strategies

| # | Name | Idea |
|---|---|---|
| 1 | trend_long_1h | BTC 1h trend-following long (SMA 8/24) |
| 2 | trend_short_4h | BTC 4h breakdown short (20-bar low) |
| 3 | xsec_rotation | cross-sectional momentum: long leader / short laggard of majors, lev 1 (liquidation guard) |
| 4 | funding_carry | short high positive funding, long negative funding |
| 5 | funding_contrarian | fade extreme funding + overextension |
| 6 | capitulation_bounce | buy >8% 24h crashes with RSI < 25 |
| 7 | volatility_breakout | ETH 48h Donchian breakout, both sides |
| 8 | mean_reversion_z | SOL 72h z-score fade at ±2σ |
| 9 | btc_alt_leadlag | ETH follows BTC 4h moves with a lag |
| 10 | dynamic_grid | short-enabled grid around DOGE 24h mid |
| 11 | pairs_ethbtc | market-neutral ETH/BTC ratio z-score |
| 12 | pairs_soleth | market-neutral SOL/ETH ratio z-score |
| 13 | put_credit_spread | post-crash defined-risk BTC put credit spread on live Deribit quotes |
| 14 | regime_momentum | vol-targeted BTC regime momentum |

## Cost & risk model

- Taker fees: 3.5bp perps, 6bp spot; options ~2bp of notional
- Slippage: 1bp floor + linear in size vs depth proxy
- Funding: Hyperliquid hourly rate applied pro-rata every tick
- Liquidation: isolated margin; position vaporises when price crosses
  the maintenance-adjusted liquidation price

## Running

Local continuous runner (VMs sleep when idle — use this on a machine that stays up):

```bash
python3 run_arena.py                    # tick every 15 min, forever
python3 run_arena.py --interval 300     # every 5 min
python3 run_arena.py --once             # one tick (cron / CI)
python3 run_arena.py --smoke-ticks 3    # quick smoke test
```

GitHub Actions (`.github/workflows/paper-arena-24h.yml`) ticks every 15 minutes
24/7 once merged. State persists on the orphan branch **`paper-arena-state`**:

- `state.json` — open positions / cash per strategy
- `trades.csv` — append-only trade ledger
- `LEADERBOARD.md` — live leaderboard with market snapshot
- `history.json` — per-tick equity curve for every strategy

Watch it live: `https://github.com/KuraMasajapan/AI-Harness/blob/paper-arena-state/LEADERBOARD.md`
