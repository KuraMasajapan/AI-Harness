# Coincall Options — Sell-side & Buy-side Evaluation for a $100 Bankroll

Verdict up front: **a $100 bankroll is not viable for Coincall BTC options, marginal for
ETH defined-risk spreads, and impossible for SOL/alts.** Details and evidence below.
Everything here uses Coincall's real public REST API, its real published fee schedule,
bid-ask spreads measured from the live chain on 2026-12-16, and a walk-forward honest
backtest on 5.7 years of real BTC spot + DVOL (implied vol) data.

## 1. Coincall API facts (verified live, 2026-12-16)

Public REST, no auth needed for market data:

| Endpoint | Example |
|---|---|
| Option chain | `GET https://api.coincall.com/open/option/get/v1/{index}` e.g. `BTCUSD` |
| Instruments | `GET /open/option/getInstruments/{baseCurrency}` e.g. `BTC` |
| Order book | `/open/option/order/orderbook/v1/` |
| Futures symbols | `/open/futures/market/symbol/v1` |

Measured live:

| Asset | Spot (2026-12-16) | Min lot | Lot notional | Median near-ATM bid-ask spread | Active instruments |
|---|---|---|---|---|---|
| BTC | ~$43,860 | 0.01 BTC | ~$438 | **7.7–8.5%** of mid | 1016 |
| ETH | ~$1,372 | 0.1 ETH | ~$137 | **11.4%** | 758 |
| SOL | ~$55.2 | 1 SOL | ~$55 | **116%** (effectively untradeable) | 368 |

For comparison, Deribit BTC ATM spreads are typically 1–2%. Coincall is 4–8x wider.
Beyond 0.2–0.6 delta or near-dated, spreads blow out further (up to 25% on ETH weeklies,
>150% on SOL).

### Fees (official support docs, regular user tier)

- BTC/ETH options: **0.030% of underlying index notional per side** (maker and taker
  identical for regular users), capped at 12.5% of the option's price.
- Altcoin options: 0.02% maker / 0.06% taker.
- Delivery (exercise) fee: 0.015% of settlement price for weekly/monthly/quarterly
  (daily options free), capped at 12.5% of intrinsic value.
- Example: one min-lot BTC ATM option at $43,860 index → fee ≈ 0.0003 × 43860 × 0.01 ≈ **$0.13 per leg per side**. Small per se — the spread is the killer, not the fee.

### Margin (official formula)

- Long options: no margin, just premium.
- Naked short put IM per contract: `{mark + max(0.15×S − moneyness, 0.10×K)} × qty`.
  For a min-lot (0.01) ATM BTC put: ≈ (0.1 × 43800) × 0.01 + mark ≈ **$44+ locked per spread leg** unless the platform nets the long wing.
- Portfolio margin (which properly offsets defined-risk spreads) requires **total equity ≥ 1,000 USDT** — out of reach at $100.
- In the plain margin mode available to a $100 account, treat every short leg as
  individually margined unless verified otherwise in a live account: a defined-risk
  spread can still consume most of a $100 bankroll as margin even though its max loss is smaller.

### Japan access — warning

Coincall's own support article "Restricted Countries and Regions" (updated 2026-01-22)
**lists Japan as restricted**. Japanese crypto media (JinaCoin, 2026-11) claims Japanese
residents can register and trade without restriction. These contradict; the official
list is the safer read. Verify before depositing anything.

## 2. Backtest (walk-forward honest)

Method (`backtest/backtest.py`):

- Data: Deribit BTC-PERPETUAL daily closes (spot proxy) + Deribit DVOL (30-day ATM IV
  index), 2021-03-24 → 2026-12-16, 2094 days.
- Options priced Black-Scholes at DVOL-implied vols, with a conservative smile bump on
  wings; entries/exits at Coincall's **measured live half-spreads** (BTC 3.9% of mid per
  side) plus the real fee schedule. No midpoint charity.
- Rules fixed a priori — no parameter optimization. Time split at 2024-02-04:
  first half in-sample design window, second half strictly out-of-sample.
- $100 bankroll sizing: real 0.01 BTC min lots, one position at a time, skip any trade
  whose max loss exceeds 30% of current bankroll.

### Results

| Strategy | Rule | Unconstrained 1-lot (raw edge) | $100 reality |
|---|---|---|---|
| **Sell** put spread after crash | 7d return ≤ −10% → sell 30Δ/15Δ put spread 30 DTE, hold to expiry | n=19, 74% win, **+$75.75** over 5.7y, worst −$37.58 | n=12 (26 signals skipped for size), total **+$2.31**, OOS −$18.48 |
| **Sell** iron condor on IV spike | DVOL +15pts in 5d → sell 20Δ/5Δ condor | n=8, 100% win, +$100.55 (small sample) | **zero trades possible** — min-lot max loss always >30% of bankroll |
| **Buy** ATM straddle in low IV | DVOL ≤ trailing-1y 20th pct, exit at 14d | n=56, 30% win, **+$0.97** (breakeven — no edge after costs) | n=14, **−$29.06** (−29% of bankroll) |
| **Buy** tail puts monthly | 10Δ put 30 DTE monthly | n=45, 4% win, **−$163.12** — relentless bleed | n=28, **−$87.10** (−87% — ruin) |

Reading:

- The sell-side has a real but small raw edge: post-crash put spreads made ~$4/trade on
  1-lot before sizing constraints, but one loss wipes 9 winners (−$37.58 worst). The
  iron condor result is promising but n=8 is anecdote-sized.
- The buy-side has **no edge after costs**: straddles breakeven at best, tail puts are a
  bleed machine even though the test window includes multiple crashes. The crashes pay
  out occasionally (best +$122 on a straddle) but theta + spread + fees eat everything.
- The 8–25% round-trip spread is the single biggest cost — bigger than fees by an order
  of magnitude.

## 3. The $100 verdict, honestly

1. **BTC: no.** One min-lot put spread risks ~$48 (48% of bankroll) — measured live
   today (`liver/logs/paper_trades.csv`). One min-lot ATM straddle costs 88% of the
   bankroll. Position sizing mathematics alone makes ruin a matter of when, not if.
2. **ETH: marginal.** Min-lot defined-risk put spread risk ≈ $20 (20% of bankroll) —
   tradeable in the sense that trades exist, but 20–30% risk per trade with an 11%
   spread tax means the small raw edge cannot survive. Expectancy at $100 sizing in the
   backtest was negative out-of-sample.
3. **SOL/alts: no.** 116% median spread. The measured "credit" spread actually quotes a
   negative credit — the wings cost more than the body pays.
4. The crash-opportunity intuition (急落直後はチャンス) is half-right: selling fear
   after crashes was the only strategy family with positive raw expectancy. But the
   edge is small, the tails are violent, and $100 cannot size it. A realistic minimum is
   ~$1,000+ (portfolio margin threshold) — and even then only the sell-side defined-risk
   spreads, only after crash/IV-spike signals, only on BTC/ETH.
5. If you want convexity from crashes, buying tail puts is the wrong tool at these
   spreads. The debit is too wide and theta too steep; the backtest's −87% is what
   "collecting crash insurance" actually looks like at retail size on this venue.

## 4. Live paper trader (smoke-tested)

`liver/paper_trader.py` — fetches real live Coincall chains (BTC/ETH/SOL), logs every
quote to `liver/logs/quotes.csv`, scans for the two strategy setups, computes real
executable prices (bid/ask, not mid), fees, max loss vs a $100 bankroll, and appends
verdicts to `liver/logs/paper_trades.csv`. Run it on a cron for a live paper-trading
feed; no signed endpoints are used and no orders can ever be placed.

Smoke test output 2026-12-16 (real quotes):

```
BTCUSD putspread 29JAN27 39000/33000-P: credit $12.56 maxloss $47.70 (48% bankroll) -> SKIP_TOO_BIG
BTCUSD straddle  29JAN27 45000-C+P:     cost $88.36 (88% bankroll) -> SKIP_TOO_BIG
ETHUSD putspread 29JAN27 1250/1000-P:  maxloss $19.92 (20% bankroll) -> TRADEABLE
ETHUSD straddle  29JAN27 1400-C+P:     cost $27.89 (28% bankroll) -> TRADEABLE
SOLUSD putspread 29JAN27 50/42-P:      credit NEGATIVE — untradeable despite fitting size
```

## Caveats

- DVOL is a 30-day ATM IV index; wing pricing uses a flat smile bump, not real historical
  skew — sell-side credits are if anything conservative.
- The backtest assumes you can always fill at the measured spread; in fast post-crash
  markets real fills are worse.
- Iron condor sample (n=8) is too small to trust; treat as a hypothesis for the paper
  trader, not a result.
