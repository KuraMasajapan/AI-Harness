"""Vectorized candidate executions with non-overlapping, isolated coin sleeves."""

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Risk:
    tp: float
    sl: float
    max_bars: int
    leverage: int


FEE = 0.00045
SLIP = {"BTC": 0.0002, "ETH": 0.0002, "SOL": 0.0004, "HYPE": 0.0006,
        "DOGE": 0.0006, "XRP": 0.0006, "AVAX": 0.0008, "LINK": 0.0008}
REASONS = ("liquidation_gap", "stop_gap", "target_gap", "stop", "liquidation", "target",
           "time_stop", "window_end")


def simulate(ohlcf, sides, assets, maintenance, risk, restriction):
    """Return realized trades and close-by-close equity for the supplied flat-start window."""
    opens, highs, lows, closes, funding = ohlcf
    size = len(opens)
    sleeves = np.ones((size, len(assets)))
    trades = []
    offsets = np.arange(risk.max_bars)[None, :]
    for coin_idx, coin in enumerate(assets):
        sleeve = sleeves[:, coin_idx]
        o, h, l, c, f, sig = (x[:, coin_idx] for x in (*ohlcf, sides))
        allowed = (sig != 0) if restriction == "both" else (sig == (1 if restriction == "long" else -1))
        starts = np.flatnonzero(allowed)
        if not len(starts):
            continue
        side = sig[starts, None]
        slip = SLIP[coin]
        entry = o[starts, None] * (1 + slip * side)
        indexes = starts[:, None] + offsets
        bars = indexes.clip(max=size - 1)
        open_, high, low, close = (a[bars] for a in (o, h, l, c))
        funding_cum = np.cumsum(f * o)
        funding_unit = -side * (funding_cum[bars] - funding_cum[starts, None])
        margin = entry / risk.leverage
        liq = (side * entry - margin + entry * FEE - funding_unit) / (side - maintenance[coin])
        stop = entry * (1 - side * risk.sl)
        target = entry * (1 + side * risk.tp)
        adverse, favorable = np.where(side == 1, low, high), np.where(side == 1, high, low)
        gap_liq = side * (open_ - liq) <= 0
        gap_stop = side * (open_ - stop) <= 0
        gap_target = side * (open_ - target) >= 0
        touch_stop = (side * (adverse - stop) <= 0) & (side * (stop - liq) > 0)
        touch_liq = side * (adverse - liq) <= 0
        touch_target = side * (favorable - target) >= 0
        # On a continuous move the nearer adverse barrier triggers first; adverse wins ambiguous bars.
        reason = np.select(
            [gap_liq, gap_stop, gap_target, touch_stop, touch_liq, touch_target,
             offsets == risk.max_bars - 1, indexes == size - 1],
            range(len(REASONS)), default=-1,
        )
        exit_at = (reason >= 0).argmax(axis=1)
        rows = np.arange(len(starts))
        exits = bars[rows, exit_at]
        codes = reason[rows, exit_at]
        raw_exit = np.select([codes < 3, codes == 3, codes == 4, codes == 5],
                             [open_[rows, exit_at], stop[:, 0], liq[rows, exit_at], target[:, 0]],
                             default=close[rows, exit_at])
        ends = raw_exit * (1 - slip * side[:, 0])
        fees = (ends + entry[:, 0]) * FEE
        gross = side[:, 0] * (ends - entry[:, 0])
        funding_net = funding_unit[rows, exit_at]
        net_unfloored = gross - fees + funding_net
        isolated = np.where((codes == 0) | (codes == 4), -margin[:, 0],
                            np.maximum(net_unfloored, -margin[:, 0]))
        returns = isolated / entry[:, 0]
        cap = 1.0
        next_free = 0
        for i, (start, end) in enumerate(zip(starts, exits)):
            # Liquidated isolated sleeves cannot receive new orders until the next window.
            if start < next_free or cap == 0:
                continue
            sleeve[next_free:start] = cap
            length = exit_at[i]
            marked_fill = c[start:end] * (1 - slip * side[i, 0])
            marked = (side[i, 0] * (marked_fill - entry[i, 0]) - (marked_fill + entry[i, 0]) * FEE
                      + funding_unit[i, :length]) / entry[i, 0]
            sleeve[start:end] = cap * np.maximum(0, 1 + risk.leverage * marked)
            cap *= 0 if isolated[i] == -margin[i, 0] else 1 + risk.leverage * returns[i]
            sleeve[end] = cap
            next_free = end + 1
            inv = 1 / entry[i, 0]
            trades.append((coin_idx, start, end, side[i, 0], REASONS[codes[i]], o[start], entry[i, 0],
                           raw_exit[i], ends[i], o[end], h[end], l[end], c[end], stop[i, 0], target[i, 0],
                           liq[i, exit_at[i]], funding_net[i] * inv, fees[i] * inv, gross[i] * inv,
                           (isolated[i] - net_unfloored[i]) * inv, returns[i]))
        sleeve[next_free:] = cap
    return trades, sleeves.mean(axis=1)
