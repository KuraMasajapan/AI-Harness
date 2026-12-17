"""Multi-pair breadth, ranked baskets, cross-coin carry, and crash reversals."""

import itertools

import numpy as np
import pandas as pd

from round2.signals import candidates as round2_candidates
from sim.data import HOUR


def slower(market, hours):
    idx = market["c"].index
    positions = np.flatnonzero(idx // HOUR % hours == 0)
    at = idx[positions]
    high = market["h"].shift().rolling(hours).max().loc[at]
    low = market["l"].shift().rolling(hours).min().loc[at]
    close = market["c"].shift().loc[at].where(high.notna())
    volume = market["v"].shift().rolling(hours).sum().loc[at]
    prev = close.shift()
    tr = np.maximum(high - low, np.maximum((high - prev).abs(), (low - prev).abs()))
    return positions, close, high, volume, tr


def pair_weights(scores, pairs, count, width, threshold):
    w = np.zeros(width)
    order = np.argsort(-np.abs(scores), kind="stable")
    chosen = []
    for k in order:
        score = scores[k]
        if not np.isfinite(score) or abs(score) < threshold:
            break
        a, b = pairs[k]
        if w[a] or w[b]:
            continue
        w[a], w[b] = -np.sign(score), np.sign(score)
        chosen.append((a, b, score))
        if len(chosen) == count:
            break
    return (w / (2 * len(chosen)) if chosen else w), chosen


def carry_weights(low, high, beta, hedge, width):
    w = np.zeros(width)
    if hedge == "btc_beta":
        a, b = beta[low], beta[high]
        if not np.isfinite([a, b]).all() or min(a, b) <= 0:
            return w
        fraction = b / (a + b)
        if not 0.25 <= fraction <= 0.75:
            return w
    else:
        fraction = 0.5
    w[[low, high]] = (fraction, -(1 - fraction))
    return w


def clean_fields(fields):
    if isinstance(fields, dict):
        return {k: clean_fields(v) for k, v in fields.items()}
    if isinstance(fields, float) and not np.isfinite(fields):
        return None
    return fields


def candidates(market, cfg):
    family, hours, breadth, trigger = (cfg[k] for k in ("family", "hours", "breadth", "trigger"))
    if family == "spread_pair" and breadth == 1 and trigger == "original":
        return round2_candidates(market, hours, family)
    if family == "relative_ls" and breadth == 2:
        return round2_candidates(market, hours, family)

    positions, close, high, volume, tr = slower(market, hours)
    n = len(close.columns)
    assets = list(close.columns)
    ret = close.pct_change(fill_method=None)
    return_array = ret.to_numpy()
    close_array = close.to_numpy()
    atr = (tr.rolling(12).mean() / close).to_numpy()
    btc = close["BTC"]
    ma = btc.rolling(16).mean().to_numpy()
    btc_vol = ret["BTC"].rolling(12).std() * np.sqrt(365 * 24 / hours)
    prior_vol = btc_vol.shift().rolling(24).median().to_numpy()
    btc_vol = btc_vol.to_numpy()
    known = market["known"].iloc[positions].to_numpy()
    btc_col = assets.index("BTC")
    if family == "spread_pair":
        pairs = list(itertools.combinations(range(n), 2))
        a, b = np.array(pairs).T
        spread = pd.DataFrame(np.log(close_array[:, a] / close_array[:, b]))
        history = spread.shift().rolling(20)
        z = ((spread - history.mean()) / history.std(ddof=0).replace(0, np.nan)).to_numpy()
    elif family == "relative_ls":
        momentum = close.pct_change(8, fill_method=None).to_numpy()
    elif family == "funding_carry":
        funding = market["known"].rolling(8).mean().iloc[positions].to_numpy()
        beta = (ret.rolling(30).cov(ret["BTC"]) / ret["BTC"].rolling(30).var().values[:, None]).to_numpy()
    elif family == "capitulation":
        drawdown = (close / high.shift().rolling(6).max() - 1).to_numpy()
        vratio = (volume / volume.shift().rolling(20).median().replace(0, np.nan)).to_numpy()
        trratio = (tr / tr.shift().rolling(12).mean().replace(0, np.nan)).to_numpy()

    out = []
    for i, pos in enumerate(positions):
        if i < 12 or not np.isfinite(atr[i]).all() or not np.isfinite(known[i]).all():
            continue
        w = np.zeros(n)
        fields = {}
        if family == "spread_pair":
            threshold = 1.75 if trigger == "original" else 1.25
            w, chosen = pair_weights(z[i], pairs, breadth, n, threshold)
            fields.update(pairs={f"{assets[a]}/{assets[b]}": val for a, b, val in chosen}, min_abs_spread_z=threshold)
        elif family == "relative_ls":
            if not np.isfinite(momentum[i]).all():
                continue
            rank = np.argsort(momentum[i], kind="stable")
            w[rank[:breadth]], w[rank[-breadth:]] = -0.5/breadth, 0.5/breadth
            fields["momentum_8"] = dict(zip(assets, momentum[i]))
        elif family == "funding_carry":
            rates = funding[i]
            if not np.isfinite(rates).all():
                continue
            low, high_ = int(rates.argmin()), int(rates.argmax())
            gap = 0.00005 if trigger == "moderate" else 0.00010
            if rates[low] > 0.0000125 or rates[high_] < 0.00005 or rates[high_] - rates[low] < gap:
                continue
            w = carry_weights(low, high_, beta[i], cfg["hedge"], n)
            fields.update(funding_mean8=dict(zip(assets, rates)),
                          btc_beta30={assets[j]: beta[i, j] for j in (low, high_)}, funding_gap=rates[high_]-rates[low],
                          beta_exposure=w[low]*beta[i, low] + w[high_]*beta[i, high_], min_funding_gap=gap)
        elif family == "capitulation":
            limit, dd = (-0.03, -0.06) if trigger == "moderate" else (-0.05, -0.10)
            mask = (return_array[i] <= limit) & (drawdown[i] <= dd) & (vratio[i] >= 1.5) & (trratio[i] >= 1.5)
            matching = np.flatnonzero(mask)
            if not len(matching):
                continue
            ranked = matching[np.argsort(drawdown[i, matching], kind="stable")][:breadth]
            w[ranked] = 1 / len(ranked)
            fields.update(crash_return={assets[j]: return_array[i, j] for j in ranked},
                          drawdown_6={assets[j]: drawdown[i, j] for j in ranked},
                          relative_volume={assets[j]: vratio[i, j] for j in ranked},
                          tr_to_prior_atr={assets[j]: trratio[i, j] for j in ranked}, max_crash_return=limit,
                          max_drawdown=dd, min_relative_volume=1.5, min_tr_to_prior_atr=1.5)
        ids = np.flatnonzero(w)
        if not len(ids):
            continue
        vol = np.std(return_array[i-11:i+1] @ w, ddof=1) * np.sqrt(365 * 24 / hours)
        atr_pct = np.abs(w) @ atr[i]
        if not np.isfinite(vol) or atr_pct <= 0:
            continue
        btc_close = close_array[i, btc_col]
        trend = btc_close < ma[i] if w.sum() < -1e-12 else btc_close > ma[i]
        cost = w @ known[i]
        fields.update(btc_close=btc_close, btc_sma16=ma[i], btc_vol12=btc_vol[i], btc_prior_vol_median=prior_vol[i],
                      basket_atr=atr_pct, basket_vol12=vol, projected_funding_cost=cost,
                      signed_weights={assets[j]: w[j] for j in ids}, leg_atr={assets[j]: atr[i,j] for j in ids},
                      known_funding={assets[j]: known[i,j] for j in ids})
        out.append((pos, ids, w[ids], atr_pct, vol, bool(trend), bool(btc_vol[i] <= prior_vol[i]), cost,
                    clean_fields(fields)))
    return out
