"""Close-confirmed native 4h exits and hourly funding attribution."""

import numpy as np

from round3.data import EXTRA_SLIP
from sim.engine import FEE, SLIP


SLIPPAGE = SLIP | EXTRA_SLIP


def order(prices, entry, ids, weights, assets, mmr, atr, duration, end):
    last = min(entry+duration, end-1)
    o, h, l, c, open_funding, inside_funding = (x[entry:last+1, ids] for x in prices)
    side, abs_w = np.sign(weights), np.abs(weights)
    slip = np.array([SLIPPAGE[assets[j]] for j in ids])
    maintenance = np.array([mmr[assets[j]] for j in ids])
    entry_fill = o[0] * (1 + side*slip)
    marked_notional = weights * o / entry_fill
    fp_open = -marked_notional * open_funding
    fp_open[0] = 0
    fp_inside = -marked_notional * inside_funding
    fp_close = np.cumsum(fp_open+fp_inside, axis=0)
    paid_at_open = fp_close - fp_inside
    # Use only settled-through-open funding for the intrabar liquidation proxy.
    liq = entry_fill * (side-1+FEE-paid_at_open/abs_w)/(side-maintenance)
    gap = (o-liq)*side <= 0
    touch = (np.where(side > 0, l, h)-liq)*side <= 0

    gross_mark = (c/entry_fill-1) @ weights
    peak = np.maximum.accumulate(np.r_[0, gross_mark])[1:]
    stop, activate = -1.5*atr, 1.25*atr
    trigger = np.select([gross_mark <= stop, (peak >= activate) & (gross_mark <= peak-atr)],
                        ["atr_stop", "atr_trail"], default="")
    decisions = np.flatnonzero(trigger[:-1] != "")
    exit_ = int(decisions[0]+1) if len(decisions) else last-entry
    decision = exit_-1 if len(decisions) or entry+duration <= end-1 else exit_
    reason = trigger[decision] if len(decisions) else ("time_stop" if decision < exit_ else "window_end")
    at_open = reason != "window_end"
    signal, high_water = gross_mark[decision], peak[decision]
    bad = np.zeros(len(ids), dtype=bool)
    liquid = np.flatnonzero(gap.any(axis=1) | touch.any(axis=1))
    if len(liquid) and (liquid[0] < exit_ or liquid[0] == exit_ and (not at_open or gap[exit_].any())):
        exit_ = decision = int(liquid[0])
        at_open = gap[exit_].any()
        bad = gap[exit_] if at_open else touch[exit_]
        reason = "leg_liquidation"
        signal = (o[exit_]/entry_fill-1) @ weights if at_open else None
        high_water = peak[exit_-1] if exit_ else 0
    raw_exit = o[exit_] if at_open else np.where(bad, liq[exit_], c[exit_])
    exit_fill = raw_exit*(1-side*slip)
    fund = paid_at_open[exit_] if at_open else np.where(bad, paid_at_open[exit_], fp_close[exit_])
    gross = weights*(exit_fill/entry_fill-1)
    fee = abs_w*FEE*(1+exit_fill/entry_fill)
    before_floor = gross-fee+fund
    net = np.where(bad, -abs_w, np.maximum(before_floor, -abs_w))
    marked = c[:exit_]*(1-side*slip)
    nav_net = np.maximum(weights*(marked/entry_fill-1)-abs_w*FEE*(1+marked/entry_fill)+fp_close[:exit_],
                         -abs_w).sum(axis=1)
    phase = "open" if at_open else ("intrabar_or_close" if reason == "leg_liquidation" else "close")
    info = (entry+decision, entry+exit_, reason, phase, signal, high_water, stop, activate, high_water-atr)
    legs = list(zip(ids, weights, o[0], entry_fill, raw_exit, exit_fill, o[exit_], h[exit_], l[exit_], c[exit_],
                    liq[exit_], gross, fee, fund, net-before_floor, net, bad))
    return info, legs, np.r_[nav_net, net.sum()]


def sleeve(prices, signals, cfg, assets, mmr, start, end):
    nav = np.ones(end-start)
    trades = []
    next_free, equity = start, 1.0
    duration = cfg["max_hold_bars"]
    exposure = cfg["exposure"]
    for j, ids, weights, atr, projected, fields in signals:
        if not next_free <= j < end or projected > cfg["funding_cap"] + 1e-15 or equity <= 0:
            continue
        info, legs, path = order(prices, j, ids, weights, assets, mmr, atr, duration, end)
        close = info[1]
        nav[next_free-start:j-start] = equity
        nav[j-start:close-start+1] = equity*np.maximum(0, 1+exposure*path)
        trades.append((j, info, exposure, fields, legs, path[-1], equity))
        equity = nav[close-start]
        next_free = close+1
    nav[next_free-start:] = equity
    return trades, nav
