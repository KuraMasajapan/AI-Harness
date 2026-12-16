"""Live quote sources: Hyperliquid perps, Coinbase spot, Deribit options.

All public REST, no auth. Everything is best-effort: a failed source returns
what it could fetch; the engine runs strategies on whatever prices exist.
"""
import json
import time
import urllib.request
import urllib.error

UA = {"User-Agent": "paper-arena/1.0"}


def _post(url, payload, timeout=15):
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(),
        headers={**UA, "Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def _get(url, timeout=15):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


HL_INFO = "https://api.hyperliquid.xyz/info"

# Universe of perp names on Hyperliquid (also used for coinbase spot where present)
UNIVERSE = ["BTC", "ETH", "SOL", "XRP", "DOGE", "ARB", "AVAX", "LINK",
            "SUI", "NEAR", "LTC", "BNB"]


def hl_meta_ctxs():
    """-> {coin: {mark, funding, day_vol, oi}}"""
    data = _post(HL_INFO, {"type": "metaAndAssetCtxs"})
    meta, ctxs = data[0], data[1]
    out = {}
    for asset, ctx in zip(meta["universe"], ctxs):
        out[asset["name"]] = {
            "mark": float(ctx["markPx"]),
            "funding": float(ctx["funding"]),          # hourly rate
            "day_vol": float(ctx.get("dayNtlVlm", 0)),
            "oi": float(ctx.get("openInterest", 0)),
        }
    return out


def hl_candles(coin, interval="1h", lookback=200):
    """list of {t,o,h,l,c,v} oldest-first."""
    now = int(time.time() * 1000)
    step = {"1h": 3600_000, "4h": 4 * 3600_000, "15m": 900_000}[interval]
    data = _post(HL_INFO, {"type": "candleSnapshot", "req": {
        "coin": coin, "interval": interval,
        "startTime": now - lookback * step, "endTime": now}})
    return [{"t": int(c["t"]), "o": float(c["o"]), "h": float(c["h"]),
             "l": float(c["l"]), "c": float(c["c"]), "v": float(c["v"])}
            for c in data]


CB_BASE = "https://api.exchange.coinbase.com"


def coinbase_spot(pairs=("BTC-USDC", "ETH-USDC", "SOL-USDC")):
    """-> {pair: {bid, ask, price}} best effort"""
    out = {}
    for p in pairs:
        try:
            t = _get(f"{CB_BASE}/products/{p}/ticker")
            out[p] = {"bid": float(t["bid"]), "ask": float(t["ask"]),
                      "price": float(t["price"])}
        except Exception:
            pass
    return out


DERIBIT = "https://www.deribit.com/api/v2"


def deribit_index(currency="BTC"):
    r = _get(f"{DERIBIT}/public/get_index_price?index_name={currency.lower()}_usd")
    return float(r["result"]["index_price"])


def deribit_put_chain(currency="BTC", max_instruments=40):
    """Live put options for the nearest expiry. -> list of
    {name, strike, expiry_ts, bid, ask, mark, iv} sorted by strike."""
    ins = _get(f"{DERIBIT}/public/get_instruments?currency={currency}"
               f"&kind=option&expired=false")["result"]
    puts = [i for i in ins if i["option_type"] == "put"]
    if not puts:
        return []
    expiry = min(i["expiration_timestamp"] for i in puts)
    puts = [i for i in puts if i["expiration_timestamp"] == expiry][:max_instruments]
    out = []
    for i in puts:
        try:
            t = _get(f"{DERIBIT}/public/ticker?instrument_name={i['instrument_name']}")["result"]
            out.append({
                "name": i["instrument_name"], "strike": float(i["strike"]),
                "expiry_ts": expiry,
                "bid": float(t.get("best_bid_price") or 0),
                "ask": float(t.get("best_ask_price") or 0),
                "mark": float(t.get("mark_price") or 0),
                "iv": float(t.get("mark_iv") or 0),
            })
        except Exception:
            pass
    out.sort(key=lambda x: x["strike"])
    return out


def fetch_all_quotes(coins=UNIVERSE):
    """One consolidated quote bundle. Never raises."""
    q = {"ts": int(time.time()), "hl": {}, "cb": {}, "deribit": {}, "errors": []}
    try:
        q["hl"] = hl_meta_ctxs()
    except Exception as e:
        q["errors"].append(f"hl_meta: {e}")
    for coin in coins:
        try:
            q.setdefault("candles_1h", {})[coin] = hl_candles(coin, "1h", 120)
        except Exception as e:
            q["errors"].append(f"c1h {coin}: {e}")
        try:
            q.setdefault("candles_4h", {})[coin] = hl_candles(coin, "4h", 120)
        except Exception as e:
            q["errors"].append(f"c4h {coin}: {e}")
    try:
        q["cb"] = coinbase_spot()
    except Exception as e:
        q["errors"].append(f"cb: {e}")
    try:
        q["deribit"] = {"BTC_index": deribit_index("BTC"),
                        "ETH_index": deribit_index("ETH")}
    except Exception as e:
        q["errors"].append(f"deribit_idx: {e}")
    return q
