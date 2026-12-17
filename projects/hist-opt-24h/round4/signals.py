"""Frozen Round 3 entry features on native 4h history."""

import numpy as np

from sim.data import COINS


def frozen(market, family, universe):
    assets = list(market["c"].columns)
    in_universe = np.array([universe == "expanded12" or a in COINS for a in assets])
    close = market["c"]
    high, low, volume = (market[key] for key in "hlv")
    if family == "relative_ls":
        # Aggregate only complete, UTC-aligned sets of three closed 4h candles.
        at = close.index[close.index // 3_600_000 % 12 == 0]
        c = close.shift().loc[at]
        h = high.shift().rolling(3).max().loc[at]
        l = low.shift().rolling(3).min().loc[at]
        c = c.where(h.notna())
    else:
        at = close.index
        c, h, l = (x.shift() for x in (close, high, low))
    prev = c.shift()
    tr = np.maximum(h-l, np.maximum((h-prev).abs(), (l-prev).abs()))
    atr = (tr.rolling(12).mean() / c).to_numpy()
    known = market["known"].loc[at].to_numpy()
    if family == "relative_ls":
        momentum = c.pct_change(8, fill_method=None).to_numpy()
        btc_vol = (c.BTC.pct_change(fill_method=None).rolling(12).std() * np.sqrt(365*2))
        btc_limit = btc_vol.shift().rolling(24).median()
        calm = btc_vol <= btc_limit
    else:
        crash = c.pct_change(fill_method=None).to_numpy()
        dd = (c / h.shift().rolling(6).max() - 1).to_numpy()
        v = volume.shift()
        vol_ratio = (v / v.shift().rolling(20).median().replace(0, np.nan)).to_numpy()
        tr_ratio = (tr / tr.shift().rolling(12).mean().replace(0, np.nan)).to_numpy()
    result = []
    for i, j in enumerate(close.index.get_indexer(at)):
        eligible = in_universe & np.isfinite(atr[i]) & (atr[i] > 0) & np.isfinite(known[i])
        if family == "relative_ls":
            eligible &= np.isfinite(momentum[i])
            if not calm.iloc[i] or eligible.sum() < 4:
                continue
            available = np.flatnonzero(eligible)
            order = available[np.argsort(momentum[i, available], kind="stable")]
            ids = np.r_[order[-2:], order[:2]]
            weights = np.array([0.25, 0.25, -0.25, -0.25])
            fields = dict(momentum_8={assets[j]: momentum[i,j] for j in available},
                          btc_vol12=btc_vol.iloc[i], btc_prior_vol_median=btc_limit.iloc[i])
        else:
            eligible &= (crash[i] <= -0.03) & (dd[i] <= -0.06) & (vol_ratio[i] >= 1.5) & (tr_ratio[i] >= 1.5)
            qualified = np.flatnonzero(eligible)
            if not len(qualified):
                continue
            ids = qualified[np.argsort(dd[i, qualified], kind="stable")][:2]
            weights = np.full(len(ids), 1/len(ids))
            fields = dict(crash_return={assets[x]: crash[i,x] for x in ids}, drawdown_6={assets[x]: dd[i,x] for x in ids},
                          relative_volume={assets[x]: vol_ratio[i,x] for x in ids},
                          tr_to_prior_atr={assets[x]: tr_ratio[i,x] for x in ids})
        cost = float(weights @ known[i,ids])
        basket_atr = float(np.abs(weights) @ atr[i,ids])
        fields.update(projected_funding_cost=cost, basket_atr=basket_atr,
                      signed_weights={assets[x]: w for x, w in zip(ids, weights)},
                      known_funding={assets[x]: known[i,x] for x in ids},
                      leg_atr={assets[x]: atr[i,x] for x in ids})
        result.append((j, ids, weights, basket_atr, cost, fields))
    return result
