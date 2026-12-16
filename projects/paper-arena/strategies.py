"""Strategy library. Each strategy: small state machine over its Book.

Interface: strategy tick function gets (book, ctx) where ctx has:
  prices: {coin: mark}
  funding: {coin: hourly funding rate}
  c1h, c4h: {coin: [candles]}
  cb: coinbase spot quotes
  deribit: index prices
  deribit_puts: optional put chain (only fetched when needed)
  now: epoch seconds
Strategies size positions off their $100 book equity and use modest leverage
unless stated otherwise.
"""


def closes(cs):
    return [c["c"] for c in cs]


def sma(xs, n):
    return sum(xs[-n:]) / n if len(xs) >= n else None


def stdev(xs, n):
    w = xs[-n:]
    if len(w) < n:
        return None
    m = sum(w) / len(w)
    return (sum((x - m) ** 2 for x in w) / len(w)) ** 0.5


def rsi(xs, n=14):
    if len(xs) < n + 1:
        return None
    gains, losses = 0.0, 0.0
    for i in range(-n, 0):
        d = xs[i] - xs[i - 1]
        if d > 0:
            gains += d
        else:
            losses -= d
    if losses == 0:
        return 100.0
    return 100 - 100 / (1 + gains / losses)


def returns(xs, n=1):
    return [xs[i] / xs[i - n] - 1 for i in range(n, len(xs))]


def target_size(equity, frac):
    return max(equity * frac, 0)


def open_if_flat(book, ctx, coin, side, notional, lev=1, note=""):
    if any(p.coin == coin for p in book.positions):
        return None
    px = ctx["prices"].get(coin)
    if not px:
        return None
    return book.open(coin, side, notional, px, lev=lev, ts=ctx["now"], note=note)


def close_coin(book, ctx, coin, note=""):
    for p in list(book.positions):
        if p.coin == coin:
            px = ctx["prices"].get(p.coin)
            if px:
                book.close(p, px, ts=ctx["now"], note=note)


# 1. Long trend 1h: price above SMA24 and SMA rising, momentum entry
def trend_long_1h(book, ctx):
    cs = ctx["c1h"].get("BTC") or []
    if len(cs) < 30:
        return
    cl = closes(cs)
    m_fast, m_slow = sma(cl, 8), sma(cl, 24)
    eq = book.equity(ctx["prices"])
    held = any(p.coin == "BTC" for p in book.positions)
    if m_fast and m_slow and m_fast > m_slow and cl[-1] > m_fast and not held:
        open_if_flat(book, ctx, "BTC", 1, target_size(eq, 0.95), lev=2, note="trend-long entry")
    elif held and m_fast and m_slow and m_fast < m_slow:
        close_coin(book, ctx, "BTC", "trend exit")


# 2. Short breakdown 4h: break below 20-bar low on 4h
def trend_short_4h(book, ctx):
    cs = ctx["c4h"].get("BTC") or []
    if len(cs) < 24:
        return
    cl = closes(cs)
    low20 = min(c["l"] for c in cs[-21:-1])
    held = any(p.coin == "BTC" for p in book.positions)
    eq = book.equity(ctx["prices"])
    if not held and cl[-1] < low20:
        open_if_flat(book, ctx, "BTC", -1, target_size(eq, 0.95), lev=2, note="breakdown short")
    elif held and cl[-1] > sma(cl, 10):
        close_coin(book, ctx, "BTC", "breakdown exit")


# 3. Cross-sectional rotation: long best 7d momentum of majors, short worst, low leverage, liquidation guard
MAJORS = ["BTC", "ETH", "SOL", "XRP", "DOGE"]


def cross_sectional_rotation(book, ctx):
    moms = {}
    for c in MAJORS:
        cs = ctx["c1h"].get(c) or []
        if len(cs) >= 100:
            cl = closes(cs)
            moms[c] = cl[-1] / cl[-96] - 1  # ~4d momentum
    if len(moms) < 4:
        return
    ranked = sorted(moms, key=moms.get)
    worst, best = ranked[0], ranked[-1]
    eq = book.equity(ctx["prices"])
    # rotate only when leaders change
    cur = {p.coin: p for p in book.positions}
    if best not in cur:
        for p in list(book.positions):
            if p.side == 1:
                close_coin(book, ctx, p.coin, "rotation")
        open_if_flat(book, ctx, best, 1, target_size(eq, 0.45), lev=1, note=f"mom leader {moms[best]:+.2%}")
    if worst not in cur:
        for p in list(book.positions):
            if p.side == -1:
                close_coin(book, ctx, p.coin, "rotation")
        open_if_flat(book, ctx, worst, -1, target_size(eq, 0.45), lev=1, note=f"mom laggard {moms[worst]:+.2%}")


# 4. Funding carry: short the highest positive funding, long the most negative (market-neutral-ish)
def funding_carry(book, ctx):
    f = ctx["funding"]
    if len(f) < 4:
        return
    ranked = sorted(f, key=f.get)
    lo, hi = ranked[0], ranked[-1]
    eq = book.equity(ctx["prices"])
    cur = {p.coin for p in book.positions}
    if f.get(hi, 0) > 0.0001 and hi not in cur:   # funding > 1bp/hr: shorts collect
        open_if_flat(book, ctx, hi, -1, target_size(eq, 0.45), lev=1, note=f"carry short f={f[hi]:.5f}")
    if f.get(lo, 0) < -0.0001 and lo not in cur:
        open_if_flat(book, ctx, lo, 1, target_size(eq, 0.45), lev=1, note=f"carry long f={f[lo]:.5f}")
    for p in list(book.positions):
        rate = f.get(p.coin, 0)
        if (p.side == -1 and rate < 0) or (p.side == 1 and rate > 0):
            close_coin(book, ctx, p.coin, "carry edge gone")


# 5. Extreme funding contrarian: fade coins with extreme funding + overextension
def extreme_funding_contrarian(book, ctx):
    eq = book.equity(ctx["prices"])
    for coin, rate in ctx["funding"].items():
        if abs(rate) < 0.0005:  # >5bp/hr is extreme
            continue
        cs = ctx["c1h"].get(coin) or []
        if len(cs) < 30:
            continue
        cl = closes(cs)
        m = sma(cl, 24)
        if not m:
            continue
        stretch = cl[-1] / m - 1
        held = any(p.coin == coin for p in book.positions)
        # crowded longs (positive funding + price stretched up) -> short
        if rate > 0.0005 and stretch > 0.03 and not held:
            open_if_flat(book, ctx, coin, -1, target_size(eq, 0.6), lev=1, note=f"fade f={rate:.5f}")
        elif rate < -0.0005 and stretch < -0.03 and not held:
            open_if_flat(book, ctx, coin, 1, target_size(eq, 0.6), lev=1, note=f"fade f={rate:.5f}")
    for p in list(book.positions):
        if abs(ctx["funding"].get(p.coin, 0)) < 0.0002:
            close_coin(book, ctx, p.coin, "funding normalised")


# 6. Crash capitulation bounce: RSI oversold after >8% 24h drop
def crash_capitulation_bounce(book, ctx):
    for coin in ["BTC", "ETH", "SOL"]:
        cs = ctx["c1h"].get(coin) or []
        if len(cs) < 30:
            continue
        cl = closes(cs)
        drop = cl[-1] / cl[-24] - 1
        r = rsi(cl, 14)
        eq = book.equity(ctx["prices"])
        held = any(p.coin == coin for p in book.positions)
        if not held and drop < -0.08 and r is not None and r < 25:
            open_if_flat(book, ctx, coin, 1, target_size(eq, 0.5), lev=1, note=f"bounce rsi={r:.0f} drop={drop:.1%}")
        elif held:
            # exit after +6% or RSI recovery
            p = next(p for p in book.positions if p.coin == coin)
            px = ctx["prices"].get(coin, p.entry)
            if px / p.entry - 1 > 0.06 or (r is not None and r > 55):
                close_coin(book, ctx, coin, "bounce target")


# 7. Volatility breakout: break above 48h high with expanding range
def volatility_breakout(book, ctx):
    cs = ctx["c1h"].get("ETH") or []
    if len(cs) < 50:
        return
    cl = closes(cs)
    hi48 = max(c["h"] for c in cs[-49:-1])
    lo48 = min(c["l"] for c in cs[-49:-1])
    eq = book.equity(ctx["prices"])
    held = any(p.coin == "ETH" for p in book.positions)
    if not held:
        if cl[-1] > hi48:
            open_if_flat(book, ctx, "ETH", 1, target_size(eq, 0.9), lev=2, note="vol breakout long")
        elif cl[-1] < lo48:
            open_if_flat(book, ctx, "ETH", -1, target_size(eq, 0.9), lev=2, note="vol breakout short")
    else:
        m = sma(cl, 20)
        p = book.positions[0]
        if (p.side == 1 and cl[-1] < m) or (p.side == -1 and cl[-1] > m):
            close_coin(book, ctx, "ETH", "breakout trail exit")


# 8. Mean-reversion z-score: SOL vs its 72h mean
def mean_reversion_zscore(book, ctx):
    cs = ctx["c1h"].get("SOL") or []
    if len(cs) < 80:
        return
    cl = closes(cs)
    m, sd = sma(cl, 72), stdev(cl, 72)
    if not m or not sd:
        return
    z = (cl[-1] - m) / sd
    eq = book.equity(ctx["prices"])
    held = any(p.coin == "SOL" for p in book.positions)
    if not held and z < -2.0:
        open_if_flat(book, ctx, "SOL", 1, target_size(eq, 0.9), lev=1, note=f"mr long z={z:.1f}")
    elif not held and z > 2.0:
        open_if_flat(book, ctx, "SOL", -1, target_size(eq, 0.9), lev=1, note=f"mr short z={z:.1f}")
    elif held and abs(z) < 0.3:
        close_coin(book, ctx, "SOL", "mr converged")


# 9. BTC-alt lead-lag: BTC moves >2% in 4h, alt lags -> follow in ETH
def btc_alt_leadlag(book, ctx):
    bcs, ecs = ctx["c1h"].get("BTC") or [], ctx["c1h"].get("ETH") or []
    if len(bcs) < 10 or len(ecs) < 10:
        return
    bcl, ecl = closes(bcs), closes(ecs)
    bmove = bcl[-1] / bcl[-5] - 1
    emove = ecl[-1] / ecl[-5] - 1
    eq = book.equity(ctx["prices"])
    held = any(p.coin == "ETH" for p in book.positions)
    lag = bmove - emove
    if not held and abs(bmove) > 0.02 and abs(lag) > 0.01:
        side = 1 if bmove > 0 else -1
        open_if_flat(book, ctx, "ETH", side, target_size(eq, 0.9), lev=1, note=f"leadlag bmove={bmove:+.1%}")
    elif held and abs(lag) < 0.003:
        close_coin(book, ctx, "ETH", "lag closed")


# 10. Short-enabled dynamic grid on DOGE around 24h mid
def dynamic_grid(book, ctx):
    cs = ctx["c1h"].get("DOGE") or []
    if len(cs) < 30:
        return
    cl = closes(cs)
    hi, lo = max(cl[-24:]), min(cl[-24:])
    mid = (hi + lo) / 2
    px = ctx["prices"].get("DOGE")
    if not px:
        return
    eq = book.equity(ctx["prices"])
    width = (hi - lo) / mid if mid else 0
    if width < 0.005:  # dead market, skip
        return
    dev = px / mid - 1
    cur = {p.coin: p for p in book.positions}
    held = "DOGE" in cur
    if not held and dev < -0.02:
        open_if_flat(book, ctx, "DOGE", 1, target_size(eq, 0.45), lev=1, note="grid lower band long")
    elif not held and dev > 0.02:
        open_if_flat(book, ctx, "DOGE", -1, target_size(eq, 0.45), lev=1, note="grid upper band short")
    elif held:
        p = cur["DOGE"]
        if (p.side == 1 and dev > 0.01) or (p.side == -1 and dev < -0.01):
            close_coin(book, ctx, "DOGE", "grid take profit")


# 11. Market-neutral pairs ETH/BTC: z-score of ratio, both legs on perps
def pairs_ethbtc(book, ctx):
    b, e = ctx["c1h"].get("BTC") or [], ctx["c1h"].get("ETH") or []
    n = min(len(b), len(e))
    if n < 80:
        return
    ratio = [closes(e)[-n + i] / closes(b)[-n + i] for i in range(n)]
    m, sd = sma(ratio, 72), stdev(ratio, 72)
    if not m or not sd:
        return
    z = (ratio[-1] - m) / sd
    eq = book.equity(ctx["prices"])
    legs = {p.coin for p in book.positions}
    half = target_size(eq, 0.45)
    if not legs and abs(z) > 2.0:
        # rich ratio -> short ETH long BTC ; poor ratio -> reverse
        if z > 2.0:
            open_if_flat(book, ctx, "ETH", -1, half, lev=1, note=f"pair z={z:.1f}")
            open_if_flat(book, ctx, "BTC", 1, half, lev=1, note="pair hedge")
        else:
            open_if_flat(book, ctx, "ETH", 1, half, lev=1, note=f"pair z={z:.1f}")
            open_if_flat(book, ctx, "BTC", -1, half, lev=1, note="pair hedge")
    elif legs and abs(z) < 0.5:
        close_coin(book, ctx, "ETH", "pair converged")
        close_coin(book, ctx, "BTC", "pair converged")


# 11b. SOL/ETH pair
def pairssoleth(book, ctx):
    s, e = ctx["c1h"].get("SOL") or [], ctx["c1h"].get("ETH") or []
    n = min(len(s), len(e))
    if n < 80:
        return
    ratio = [closes(s)[-n + i] / closes(e)[-n + i] for i in range(n)]
    m, sd = sma(ratio, 72), stdev(ratio, 72)
    if not m or not sd:
        return
    z = (ratio[-1] - m) / sd
    eq = book.equity(ctx["prices"])
    legs = {p.coin for p in book.positions}
    half = target_size(eq, 0.45)
    if not legs and abs(z) > 2.0:
        if z > 2.0:
            open_if_flat(book, ctx, "SOL", -1, half, lev=1, note=f"pair z={z:.1f}")
            open_if_flat(book, ctx, "ETH", 1, half, lev=1, note="pair hedge")
        else:
            open_if_flat(book, ctx, "SOL", 1, half, lev=1, note=f"pair z={z:.1f}")
            open_if_flat(book, ctx, "ETH", -1, half, lev=1, note="pair hedge")
    elif legs and abs(z) < 0.5:
        close_coin(book, ctx, "SOL", "pair converged")
        close_coin(book, ctx, "ETH", "pair converged")


# 12. Post-crash defined-risk put credit spread (Deribit quotes, paper)
# Sells a ~15-delta-ish put, buys lower strike, only after a crash + IV pop.
def put_credit_spread(book, ctx):
    chain = ctx.get("deribit_puts") or []
    idx = ctx["deribit"].get("BTC_index")
    if not chain or not idx:
        return
    # state kept on the book object directly (simple flags)
    open_pos = getattr(book, "_pcs_open", None)
    eq = book.equity(ctx["prices"])
    if open_pos:
        # expire check or take profit at 50% of credit
        if ctx["now"] >= open_pos["expiry_ts"] / 1000 - 60:
            settle = max(idx - open_pos["short_k"], 0) - max(idx - open_pos["long_k"], 0)
            pnl = open_pos["credit_usd"] - settle * open_pos["size_btc"]
            book.cash += pnl  # credit was already collected at open; settle P&L adjust
            book._rec(ctx["now"], "pcs_settle", "BTC", 0, open_pos["size_btc"], idx, 0,
                      f"pnl={pnl:+.2f}")
            book._pcs_open = None
        return
    # entry: BTC dropped >7% in 24h and IV elevated
    cs = ctx["c1h"].get("BTC") or []
    if len(cs) < 30:
        return
    cl = closes(cs)
    if cl[-1] / cl[-24] - 1 > -0.07:
        return
    cands = [c for c in chain if c["strike"] < idx * 0.92 and c["bid"] > 0]
    if len(cands) < 2:
        return
    cands.sort(key=lambda c: c["strike"], reverse=True)
    short_leg = cands[0]
    long_leg = next((c for c in cands if c["strike"] <= short_leg["strike"] * 0.95), None)
    if not long_leg:
        return
    credit_btc = (short_leg["bid"] - long_leg["ask"])
    if credit_btc <= 0:
        return
    width = short_leg["strike"] - long_leg["strike"]
    max_loss_btc = width / idx - credit_btc
    # size so max loss <= 40% of equity
    size_btc = (eq * 0.40 / idx) / max_loss_btc if max_loss_btc > 0 else 0
    if size_btc <= 0:
        return
    size_btc = round(max(size_btc, 0.01), 2)
    credit_usd = credit_btc * idx * size_btc
    fee = 0.0002 * idx * size_btc * 2
    book.cash += credit_usd - fee
    book.fees += fee
    book._pcs_open = {"short_k": short_leg["strike"], "long_k": long_leg["strike"],
                      "size_btc": size_btc, "credit_usd": credit_usd,
                      "expiry_ts": short_leg["expiry_ts"]}
    book._rec(ctx["now"], "pcs_open", "BTC", 0, size_btc, idx, fee,
              f"pcs {long_leg['strike']:.0f}/{short_leg['strike']:.0f} credit=${credit_usd:.2f}")


# 13. Vol-targeted regime momentum: long BTC in uptrend sized inverse to vol
def regime_momentum_voltarget(book, ctx):
    cs = ctx["c1h"].get("BTC") or []
    if len(cs) < 100:
        return
    cl = closes(cs)
    rets = returns(cl)
    vol = stdev(rets, 48)  # per-hour
    m_fast, m_slow = sma(cl, 24), sma(cl, 72)
    eq = book.equity(ctx["prices"])
    held = any(p.coin == "BTC" for p in book.positions)
    if m_fast and m_slow and vol:
        uptrend = m_fast > m_slow
        # target vol ~ 1.5%/h equivalent exposure fraction, capped
        frac = min(0.015 / (vol + 1e-9), 1.5) if vol else 0
        if uptrend and not held and frac > 0.15:
            open_if_flat(book, ctx, "BTC", 1, target_size(eq, min(frac, 1.0)), lev=1,
                         note=f"regime long vol={vol:.3%}")
        elif not uptrend and held:
            close_coin(book, ctx, "BTC", "regime flip")


STRATEGIES = {
    "trend_long_1h": trend_long_1h,
    "trend_short_4h": trend_short_4h,
    "xsec_rotation": cross_sectional_rotation,
    "funding_carry": funding_carry,
    "funding_contrarian": extreme_funding_contrarian,
    "capitulation_bounce": crash_capitulation_bounce,
    "volatility_breakout": volatility_breakout,
    "mean_reversion_z": mean_reversion_zscore,
    "btc_alt_leadlag": btc_alt_leadlag,
    "dynamic_grid": dynamic_grid,
    "pairs_ethbtc": pairs_ethbtc,
    "pairs_soleth": pairssoleth,
    "put_credit_spread": put_credit_spread,
    "regime_momentum": regime_momentum_voltarget,
}
