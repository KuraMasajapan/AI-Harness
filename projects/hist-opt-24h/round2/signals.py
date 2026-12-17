"""Round 2 decisions from fully closed, UTC-aligned slower candles."""

import itertools
import json

import numpy as np
import pandas as pd

from sim.data import HOUR, digest, validate


FAMILIES = ("session_short", "relative_long", "relative_short", "relative_ls", "spread_pair")
TIMEFRAMES = (4, 12, 24)


def research_market(data, holdout_start, *, volume=False):
    original = json.loads((data / "manifest.json").read_text())
    start, end = original["start_ms"], original["end_ms_exclusive"]
    if not start < holdout_start < end or (holdout_start - start) % HOUR or end - holdout_start != 600 * HOUR:
        raise ValueError("Round 2 requires the original 600-hour reserve.")
    names = ["candles_1h.csv.gz", "funding_1h.csv.gz"]
    for name in names:
        if digest(data / name) != original["files"][name]["sha256"]:
            raise ValueError(f"Snapshot hash mismatch: {name}")
    hours = (holdout_start - start) // HOUR
    assets = list(original["assets"])
    candles, funding = (pd.read_csv(data / name, nrows=hours * len(assets)) for name in names)
    if candles["t"].max() >= holdout_start or funding["t"].max() >= holdout_start:
        raise ValueError("Snapshot order would expose reserved rows.")
    validate(candles, funding, dict(original, end_ms_exclusive=holdout_start, hours=hours))
    market = {key: candles.pivot(index="t", columns="s", values=key)[assets] for key in ("ohlcv" if volume else "ohlc")}
    market["funding"] = funding.pivot(index="t", columns="coin", values="fundingRate")[assets]
    published = funding.pivot(index="t", columns="coin", values="time")[assets]
    market["known"] = market["funding"].shift().where(published.shift().lt(published.index, axis=0))
    return original, market


def candidates(market, hours, family):
    close = market["c"]
    anchor = 13 if family == "session_short" else 0
    active = (close.index // HOUR - anchor) % hours == 0
    active_rows = np.flatnonzero(active)
    index = close.index[active]
    c = close.shift().loc[index]
    high = market["h"].shift().rolling(hours).max().loc[index]
    low = market["l"].shift().rolling(hours).min().loc[index]
    # Incomplete initial bars must not contribute to feature warm-up.
    c = c.where(high.notna())
    prev = c.shift()
    tr = np.maximum(high - low, np.maximum((high - prev).abs(), (low - prev).abs()))
    atr = (tr.rolling(12).mean() / c).to_numpy()
    momentum = c.pct_change(8, fill_method=None).to_numpy()
    returns = c.pct_change(fill_method=None)
    btc = c["BTC"]
    baseline = btc.rolling(16).mean()
    btc_vol = returns["BTC"].rolling(12).std() * np.sqrt(365 * 24 / hours)
    regime_vol = btc_vol.shift().rolling(24).median()
    assets = list(c.columns)
    known = market["known"].loc[index].to_numpy()
    pair_cols = list(itertools.combinations(range(len(assets)), 2))
    if family == "spread_pair":
        left, right = np.array(pair_cols).T
        spread = pd.DataFrame(np.log(c.to_numpy()[:, left] / c.to_numpy()[:, right]), index=index)
        prior = spread.shift().rolling(20)
        zscores = ((spread - prior.mean()) / prior.std(ddof=0).replace(0, np.nan)).to_numpy()
    else:
        zscores = None
    results = []
    for i, pos in enumerate(active_rows):
        if i < 12 or not np.isfinite(atr[i]).all() or not np.isfinite(known[i]).all():
            continue
        w = np.zeros(len(assets))
        fields = {}
        if family == "session_short":
            if index[i] // HOUR % 24 != 13:
                continue
            w[:] = -1 / len(assets)
            fields["utc_hour"] = 13
        elif family == "spread_pair":
            scores = zscores[i]
            if not np.isfinite(scores).any():
                continue
            pair_id = np.nanargmax(np.abs(scores))
            z = scores[pair_id]
            if abs(z) < 1.75:
                continue
            left, right = pair_cols[pair_id]
            w[left], w[right] = -np.sign(z) * 0.5, np.sign(z) * 0.5
            fields.update(pair=f"{assets[left]}/{assets[right]}", spread_z=z, min_abs_spread_z=1.75)
        else:
            if not np.isfinite(momentum[i]).all():
                continue
            rank = np.argsort(momentum[i], kind="stable")
            top, bottom = rank[-2:], rank[:2]
            if family in ("relative_long", "relative_ls"):
                w[top] = 0.25 if family == "relative_ls" else 0.5
            if family in ("relative_short", "relative_ls"):
                w[bottom] = -0.25 if family == "relative_ls" else -0.5
            fields["momentum_8"] = {a: v for a, v in zip(assets, momentum[i])}
        vol = np.std(returns.iloc[i-11:i+1].to_numpy() @ w, ddof=1) * np.sqrt(365 * 24 / hours)
        if not np.isfinite(vol):
            continue
        ids = np.flatnonzero(w)
        atr_pct = np.abs(w) @ atr[i]
        if atr_pct <= 0:
            continue
        net_side = np.sign(w.sum())
        trend_ok = btc.iloc[i] < baseline.iloc[i] if net_side < 0 else btc.iloc[i] > baseline.iloc[i]
        cost = w @ known[i]
        fields.update(btc_close=btc.iloc[i], btc_sma16=baseline.iloc[i], btc_vol12=btc_vol.iloc[i],
                      btc_prior_vol_median=regime_vol.iloc[i], basket_atr=atr_pct, basket_vol12=vol,
                      projected_funding_cost=cost, signed_weights={assets[j]: w[j] for j in ids},
                      leg_atr={assets[j]: atr[i, j] for j in ids},
                      known_funding={assets[j]: known[i, j] for j in ids})
        fields = {key: (None if isinstance(value, float) and not np.isfinite(value) else value)
                  for key, value in fields.items()}
        results.append((pos, ids, w[ids], atr_pct, vol, bool(trend_ok),
                        bool(btc_vol.iloc[i] <= regime_vol.iloc[i]), cost, fields))
    return results
