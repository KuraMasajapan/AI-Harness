"""Fixed equal-budget, volatility-targeted coin and horizon sleeves."""

from itertools import product

import numpy as np

from round5.execution import Market
from sim.engine import FEE


ASSETS = ("BTC", "ETH", "SOL", "HYPE")
DAYS = (7, 14, 21)
FEES = {"taker": FEE, "maker_fee_only": 0.00015}


def grid():
    return {f"trend/{label}/{fee}": dict(family="multi_trend", days=list(days), assets=list(ASSETS),
                                        fee=fee, vol_target=0.20, trail=0.08, cash_band=0.01)
            for label, days in (("7d", (7,)), ("14d", (14,)), ("21d", (21,)), ("blend", DAYS))
            for fee in FEES}


class TrendFeatures:
    def __init__(self, data):
        close = data["c"].shift()
        self.assets = close.columns.tolist()
        self.vol = (close.pct_change(fill_method=None).rolling(120).std()*np.sqrt(365*6)).to_numpy()
        self.momentum = {d: close.pct_change(6*d, fill_method=None).to_numpy() for d in DAYS}

    def trend(self, j, cfg):
        asset, days = cfg["asset"], cfg["days"]
        col = self.assets.index(asset)
        momentum, vol = self.momentum[days][j, col], self.vol[j, col]
        band = cfg["cash_band"]
        side = 1 if momentum > band else -1 if momentum < -band else 0
        detail = dict(asset=asset, days=days, momentum=momentum, annual_vol=vol,
                      vol_target=cfg["vol_target"], cash_band=band, desired_side=side)
        if not side or not np.isfinite(vol) or vol <= 0:
            return None, detail
        return (np.array([col]), np.array([float(side)]), min(1., cfg["vol_target"]/vol)), detail


def multi_run(data, manifest, rules, cfg, lo, hi, ends=None):
    engine = Market(data, manifest, rules, fee=FEES[cfg["fee"]], ends=ends)
    sleeves = list(product(cfg["assets"], cfg["days"]))
    weight = 1/len(sleeves)
    paths, baskets, legs, decisions = [], [], [], []
    for asset, days in sleeves:
        sleeve = f"{asset}/{days}d"

        def note(j, action, indicators):
            decisions.append(dict(bar_ms=int(engine.t[j]), sleeve=sleeve, action=action,
                                  indicators=indicators.copy()))

        p, trades, fills = engine.run(dict(cfg, family="trend", asset=asset, days=days), lo, hi, decision=note)
        offset = len(baskets)
        paths.append(p)
        for trade in trades:
            trade["basket_id"] += offset
            trade["sleeve"] = sleeve
            for col in ("notional_over_fold_start_equity", "pnl_over_fold_start_equity"):
                trade[col] *= weight
        for fill in fills:
            fill["basket_id"] += offset
        baskets.extend(trades)
        legs.extend(fills)
    return np.mean(paths, axis=0), baskets, legs, decisions
