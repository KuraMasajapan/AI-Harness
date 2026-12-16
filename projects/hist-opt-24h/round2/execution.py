"""Hourly basket execution, marked NAV, and leg-level cash-flow accounting."""

import numpy as np

from sim.engine import FEE, SLIP


EXIT_RULES = {"atr_static": (6, 2.5), "atr_trail": (10, 1.25)}


def basket(prices, start, ids, weights, assets, maintenance, atr, hours, exit_rule, end):
    """Return one trade and its NAV mark series; end is an exclusive window bound."""
    max_bars, profit_multiple = EXIT_RULES[exit_rule]
    limit = min(start + hours * max_bars, end - 1)
    o, h, l, c, f = (m[start:limit+1, ids] for m in prices)
    side = np.sign(weights)
    slip = np.array([SLIP[assets[j]] for j in ids])
    fill = o[0] * (1 + side * slip)
    fund_steps = -weights * (o / fill) * f
    fund_steps[0] = 0
    fund = np.cumsum(fund_steps, axis=0)
    # Fully collateralized, isolated leg. Keep the liquidity estimate separate
    # from signal exits, which use completed hourly closes.
    mmr = np.array([maintenance[assets[j]] for j in ids])
    liq = fill * (side - 1 + FEE - fund / np.abs(weights)) / (side - mmr)
    gap = (o - liq) * side <= 0
    touch = (np.where(side > 0, l, h) - liq) * side <= 0
    movement = (c / fill - 1) @ weights
    peak = np.maximum.accumulate(np.r_[0, movement])[1:]
    static_stop = movement <= -1.5 * atr
    target = movement >= profit_multiple * atr
    trail_exit = (peak >= profit_multiple * atr) & (movement <= peak - atr)
    trigger = np.select([static_stop, target if exit_rule == "atr_static" else trail_exit],
                        ["atr_stop", "atr_target" if exit_rule == "atr_static" else "atr_trail"], default="")
    decisions = np.flatnonzero(trigger[:-1] != "")
    event = int(decisions[0] + 1) if len(decisions) else len(o)-1
    decision = event - 1 if len(decisions) else (
        event-1 if start + hours * max_bars <= end-1 else event)
    reason = trigger[decision] if len(decisions) else ("time_stop" if decision < event else "window_end")
    at_open = reason != "window_end"
    liquid = np.flatnonzero(gap.any(axis=1) | touch.any(axis=1))
    bad = np.zeros(len(ids), dtype=bool)
    decision_move, decision_peak = movement[decision], peak[decision]
    if len(liquid) and (liquid[0] < event or liquid[0] == event and (not at_open or gap[event].any())):
        event = decision = int(liquid[0])
        at_open = gap[event].any()
        bad = gap[event] if at_open else touch[event]
        decision_move = ((o[event] / fill - 1) @ weights) if at_open else None
        decision_peak = peak[event-1] if event else 0.0
        reason = "leg_liquidation"
    if reason == "leg_liquidation":
        raw = o[event] if at_open else np.where(bad, liq[event], c[event])
    else:
        raw = o[event] if at_open else c[event]
    exit_fill = raw * (1 - side * slip)
    gross = weights * (exit_fill / fill - 1)
    fees = np.abs(weights) * FEE * (1 + exit_fill / fill)
    unfloored = gross - fees + fund[event]
    net = np.where(bad, -np.abs(weights), np.maximum(unfloored, -np.abs(weights)))
    marks = c[:event] * (1 - side * slip)
    marked = np.maximum(weights * (marks / fill - 1) - np.abs(weights) * FEE * (1 + marks / fill) + fund[:event],
                        -np.abs(weights)).sum(axis=1)
    path = np.r_[marked, net.sum()]
    info = (decision + start, event + start, reason, "open" if at_open else
            ("intrabar_or_close" if reason == "leg_liquidation" else "close"),
            decision_move, decision_peak, -1.5 * atr, profit_multiple * atr,
            decision_peak - atr if exit_rule == "atr_trail" else None)
    legs = list(zip(ids, weights, o[0], fill, raw, exit_fill, o[event], h[event], l[event], c[event], liq[event],
                    gross, fees, fund[event], net-unfloored, net, bad))
    return info, legs, path


def simulate(prices, candidates, config, assets, maintenance, begin, end):
    trades = []
    nav = np.ones(end-begin)
    next_free = begin
    equity = 1.0
    for signal in candidates:
        pos, ids, weights, atr, vol, trend, calm, carry, indicators = signal
        if not next_free <= pos < end or equity <= 0:
            continue
        if config["regime"] == "btc_trend" and not trend or config["regime"] == "btc_lowvol" and not calm:
            continue
        if config["funding"] == "nonpaying" and carry > 0:
            continue
        size = 1.0 if config["sizing"] == "fixed" else float(np.clip(0.35 / max(vol, 1e-12), 0.25, 1.0))
        info, legs, path = basket(prices, pos, ids, weights, assets, maintenance, atr, config["hours"],
                                  config["exit_rule"], end)
        exit_ = info[1]
        nav[next_free-begin:pos-begin] = equity
        nav[pos-begin:exit_-begin+1] = equity * (1 + size * path)
        equity = nav[exit_-begin]
        next_free = exit_ + 1
        trades.append((pos, info, size, indicators, legs, path[-1]))
    nav[next_free-begin:] = equity
    return trades, nav
