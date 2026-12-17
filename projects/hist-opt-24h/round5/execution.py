"""Single-sleeve 4h marking, causal exits and full execution accounting."""

import numpy as np

from round4.data import BAR
from round4.execution import SLIPPAGE
from sim.engine import FEE


class Position:
    def __init__(self, j, family, target, detail, equity, opening, slip, fee=FEE):
        self.j, self.family, self.detail, self.equity = j, family, detail, equity
        self.ids, self.w, self.exposure = target
        self.side, self.a = np.sign(self.w), np.abs(self.w)
        self.opening = opening[self.ids]
        self.slip = slip[self.ids]
        self.fee = fee
        self.fill = self.opening*(1+self.side*self.slip)
        self.funding = np.zeros_like(self.w)
        self.peak, self.mark = 0., 0.

    def apply_funding(self, opening, rates):
        self.funding -= self.w*opening*rates/self.fill

    def liquidation(self, maintenance):
        return self.fill*(self.side-1+self.fee-self.funding/self.a)/(self.side-maintenance[self.ids])

    def pnl(self, reference, liquidated):
        fill = reference*(1-self.side*self.slip)
        gross = self.w*(fill/self.fill-1)
        mid_gross = self.w*(reference/self.opening-1)
        fees = self.a*self.fee*(1+fill/self.fill)
        before = gross-fees+self.funding
        net = np.where(liquidated, -self.a, np.maximum(before, -self.a))
        return fill, mid_gross, mid_gross-gross, fees, self.funding.copy(), net-before, net


class Market:
    def __init__(self, market, manifest, rules, *, fee=FEE, ends=None):
        self.rules = rules
        self.assets = rules.assets
        self.t = market["c"].index.to_numpy()
        self.daily = (self.t//BAR)%6 == 0
        self.ends = self.t+BAR if ends is None else ends
        self.fee = fee
        self.o, self.h, self.l, self.c, self.fo, self.fi = (
            market[k].to_numpy() for k in ("o", "h", "l", "c", "fund_open", "fund_inside"))
        self.slip = np.array([SLIPPAGE[a] for a in self.assets])
        self.mmr = np.array([0.5/manifest["assets"][a]["max_leverage_at_capture"] for a in self.assets])
        self.holdout = manifest["holdout_start_ms"]

    def run(self, cfg, lo, hi, *, decision=None):
        if not 0 <= lo < hi <= len(self.t) or self.ends[hi-1] > self.holdout:
            raise ValueError("Fold touches the reserved holdout or falls outside the snapshot.")
        family = cfg["family"]
        nav, baskets, legs = np.ones(hi-lo), [], []
        equity, pos = 1., None
        if family == "cash":
            return nav, baskets, legs

        for j in range(lo, hi):
            liquidated, reason, phase, exit_detail = False, None, "open", {}
            review = {}
            entered = False
            route = family
            regime = {}
            if self.daily[j] and family == "macro":
                route, regime = self.rules.route(j, cfg)
            if pos is not None:
                opening = self.o[j, pos.ids]
                pos.apply_funding(opening, self.fo[j, pos.ids])
                liq = pos.liquidation(self.mmr)
                liquidated = (opening-liq)*pos.side <= 0
                if liquidated.any():
                    reason, exit_detail = "liquidation_gap", {"liquidation_levels": liq.tolist()}
                elif pos.family == "trend" and pos.peak-pos.mark >= cfg["trail"]:
                    reason = "trailing_stop"
                    exit_detail = dict(previous_close_mark=pos.mark, trailing_peak=pos.peak, trail=cfg["trail"])
                elif self.daily[j]:
                    if route != pos.family:
                        reason, exit_detail = "macro_route_change", dict(regime, next_route=route)
                    elif pos.family == "trend":
                        target, exit_detail = self.rules.trend(j, cfg)
                        review = exit_detail
                        if target is None or target[1][0] != pos.w[0]:
                            reason = "trend_to_cash_or_flip"
                    elif pos.family == "carry":
                        projected, cost, exit_detail = self.rules.carry_values(j, cfg, pos.ids, pos.w)
                        review = exit_detail
                        if not np.isfinite(projected) or projected <= 0.5*cost:
                            reason = "funding_normalized"
                if reason:
                    exit_detail.update(regime)
                    reference = opening
            elif equity > 0 and family == "btc_hold" and j == lo:
                target = np.array([self.rules.btc]), np.ones(1), 1.
                pos = Position(j, family, target, {"benchmark": "BTC perpetual"}, equity, self.o[j], self.slip, self.fee)
                entered = True
            elif equity > 0 and self.daily[j] and j < hi-1 and route in ("trend", "carry"):
                action = self.rules.trend if route == "trend" else self.rules.carry
                target, detail = action(j, cfg)
                review = detail
                if target is not None:
                    pos = Position(j, route, target, dict(detail, **regime), equity, self.o[j], self.slip, self.fee)
                    entered = True

            if pos is None:
                if decision is not None and self.daily[j]:
                    decision(j, "stay_cash", review)
                nav[j-lo] = equity
                continue
            if not reason:
                opening, closing = self.o[j, pos.ids], self.c[j, pos.ids]
                liq = pos.liquidation(self.mmr)
                adverse = np.where(pos.side > 0, self.l[j, pos.ids], self.h[j, pos.ids])
                liquidated = (adverse-liq)*pos.side <= 0
                pos.apply_funding(opening, np.where(liquidated, 0., self.fi[j, pos.ids]))
                pos.mark = float(pos.w @ (closing/pos.fill-1))
                pos.peak = max(pos.peak, pos.mark)
                reference = np.where(liquidated, liq, closing)
                if liquidated.any():
                    reason, phase = "liquidation_wick", "intrabar_or_close"
                    exit_detail = {"liquidation_levels": liq.tolist()}
                elif j == hi-1:
                    reason, phase = "fold_end", "close"
                    exit_detail = dict(close_mark=pos.mark, trailing_peak=pos.peak)

            fill, gross, slip, fee, fund, isolation, net = pos.pnl(reference, liquidated)
            total = float(net.sum())
            nav[j-lo] = pos.equity*(1+pos.exposure*total)
            if decision is not None:
                if entered:
                    decision(j, "enter", pos.detail)
                if reason:
                    decision(j, reason, exit_detail)
                elif not entered and self.daily[j]:
                    decision(j, "hold", review)
            if reason:
                equity = nav[j-lo]
                basket = len(baskets)
                notional = pos.equity*pos.exposure
                baskets.append(dict(basket_id=basket, entry_ms=int(self.t[pos.j]), exit_bar_ms=int(self.t[j]),
                    sleeve=pos.family, entry_reason={"trend": "momentum_and_vol_target",
                        "carry": "persistent_funding_above_cost", "btc_hold": "benchmark_fold_open"}[pos.family],
                    exit_reason=reason, exit_phase=phase, entry_indicators=pos.detail, exit_indicators=exit_detail,
                    exposure=pos.exposure, gross_return=gross.sum(), slippage_return=slip.sum(), fee_return=fee.sum(),
                    funding_return=fund.sum(), isolation_adjustment=isolation.sum(), net_return=total,
                    notional_over_fold_start_equity=notional, pnl_over_fold_start_equity=notional*total))
                for i, asset in enumerate(pos.ids):
                    legs.append(dict(basket_id=basket, coin=self.assets[asset], signed_weight=pos.w[i],
                        entry_open=pos.opening[i], entry_fill=pos.fill[i], exit_reference=reference[i],
                        exit_fill=fill[i], gross_return=gross[i], slippage_return=slip[i], fee_return=fee[i],
                        funding_return=fund[i], isolation_adjustment=isolation[i], net_return=net[i],
                        liquidated=bool(liquidated[i])))
                pos = None
        return nav, baskets, legs
