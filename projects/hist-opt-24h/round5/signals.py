"""Features available at each order open and fixed daily decision rules."""

import numpy as np
import pandas as pd

from round4.execution import SLIPPAGE
from sim.data import HOUR
from sim.engine import FEE


TREND_DAYS = (1, 3, 7)
CARRY_DAYS = (3, 7)
MACRO_DAYS = (30, 60)


def features(market, funding):
    close = market["c"].shift()
    moves = close.pct_change(fill_method=None)
    btc = moves.BTC
    volatility = btc.rolling(120).std() * np.sqrt(365*6)
    result = {
        "trend": {d: close.BTC.pct_change(d*6, fill_method=None).to_numpy() for d in TREND_DAYS},
        "vol": volatility.to_numpy(),
        "rank": volatility.rolling(360, min_periods=360).rank(pct=True).to_numpy(),
        "macro": {d: close.BTC.pct_change(d*6, fill_method=None).to_numpy() for d in MACRO_DAYS},
        "beta": moves.rolling(180).cov(btc).div(btc.rolling(180).var(), axis=0).to_numpy(),
    }
    if (funding["time"] >= funding.t+HOUR).any():
        raise ValueError("Hourly funding availability assumption invalid.")
    hourly = funding.pivot(index="t", columns="coin", values="fundingRate")[close.columns]
    result["fund"] = {d: hourly.rolling(d*24).mean().reindex(close.index-HOUR).to_numpy() for d in CARRY_DAYS}
    return result


class Rules:
    def __init__(self, market, funding):
        self.f = features(market, funding)
        self.assets = list(market["c"].columns)
        self.btc = self.assets.index("BTC")
        self.cost = np.array([2*(FEE+SLIPPAGE[a]) for a in self.assets])

    def trend(self, j, cfg):
        momentum, vol = self.f["trend"][cfg["trend_days"]][j], self.f["vol"][j]
        detail = dict(momentum=momentum, annual_vol=vol, vol_target=cfg["vol_target"],
                      trend_days=cfg["trend_days"], cash_band=0.01)
        side = 1 if momentum > 0.01 else -1 if cfg["short"] and momentum < -0.01 else 0
        if not np.isfinite(vol) or vol <= 0 or not side:
            return None, detail
        return (np.array([self.btc]), np.array([float(side)]), min(1., cfg["vol_target"]/vol)), detail

    def carry_values(self, j, cfg, ids, w):
        d = cfg["carry_days"]
        rates = self.f["fund"][d][j, ids]
        projected = -(w @ rates)*24*d
        cost = np.abs(w) @ self.cost[ids]
        detail = dict(lookback_days=d, projected_funding=projected, roundtrip_cost=cost,
                      funding_hourly=dict(zip((self.assets[k] for k in ids), rates)),
                      entry_multiple=cfg["multiple"], normalization_multiple=0.5)
        return projected, cost, detail

    def carry(self, j, cfg):
        d = cfg["carry_days"]
        rates, beta = self.f["fund"][d][j], self.f["beta"][j]
        valid = np.isfinite(rates)
        if cfg["hedge"] == "beta":
            valid &= np.isfinite(beta) & (beta > 0)
        ids = np.flatnonzero(valid)
        if len(ids) < 2:
            return None, dict(rejection="insufficient_eligible_assets", eligible_assets=len(ids))
        a, b = np.meshgrid(ids, ids, indexing="ij")
        long = beta[b]/(beta[a]+beta[b]) if cfg["hedge"] == "beta" else np.full(a.shape, 0.5)
        projected = (rates[b]*(1-long)-rates[a]*long)*24*d
        cost = long*self.cost[a]+(1-long)*self.cost[b]
        hedgeable = (a != b) & (long >= 0.25) & (long <= 0.75)
        edge = np.where(hedgeable & (projected >= cfg["multiple"]*cost), projected-cost, -np.inf)
        row, col = np.unravel_index(edge.argmax(), edge.shape)
        if not np.isfinite(edge[row, col]):
            if not hedgeable.any():
                return None, dict(rejection="no_hedgeable_pair")
            row, col = np.unravel_index(np.where(hedgeable, projected/cost, -np.inf).argmax(), edge.shape)
            pair = [self.assets[a[row, col]], self.assets[b[row, col]]]
            return None, dict(rejection="projected_funding_below_cost_gate", closest_pair=pair,
                              projected_funding=projected[row, col], roundtrip_cost=cost[row, col],
                              entry_multiple=cfg["multiple"])
        pair, w = np.array([a[row, col], b[row, col]]), np.array([long[row, col], long[row, col]-1])
        _, _, detail = self.carry_values(j, cfg, pair, w)
        detail.update(hedge=cfg["hedge"], entry_btc_betas=dict(zip((self.assets[k] for k in pair), beta[pair])))
        return (pair, w, 1.), detail

    def route(self, j, cfg):
        slow = self.f["macro"][cfg["macro_days"]][j]
        rank = self.f["rank"][j]
        report = dict(btc_macro_return=slow, macro_days=cfg["macro_days"],
                      btc_vol_percentile=rank, vol_percentile_cap=cfg["vol_cap"], macro_trend_band=0.05)
        if not np.isfinite(slow+rank) or rank > cfg["vol_cap"]:
            return "cash", report
        return ("trend" if abs(slow) >= 0.05 else "carry"), report
