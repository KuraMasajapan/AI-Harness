"""Vectorized strategy triggers aligned to the first executable open."""

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class Signal:
    family: str
    variant: str
    sides: np.ndarray
    fields: dict[str, np.ndarray]
    long_rule: str
    short_rule: str


def build(m):
    close, high, low = (m[x] for x in "chl")
    signals = []

    def add(family, variant, long, short, fields, long_rule, short_rule, lag=True):
        side = long.astype("int8") - short.astype("int8")
        if lag:
            side = side.shift(1, fill_value=0)
            fields = {key: value.shift(1) for key, value in fields.items()}
        signals.append(Signal(family, variant, side.to_numpy(), {key: f.to_numpy() for key, f in fields.items()},
                              long_rule, short_rule))

    for n in (24, 72):
        upper = high.shift().rolling(n).max()
        lower = low.shift().rolling(n).min()
        add("breakout", f"{n}h", close > upper, close < lower, dict(close=close, upper=upper, lower=lower),
            "close > prior high", "close < prior low")

    for fast, slow in ((8, 32), (24, 96)):
        a, b = (close.rolling(n).mean() for n in (fast, slow))
        add("ma_cross", f"{fast}h_{slow}h", (a > b) & (a.shift() <= b.shift()),
            (a < b) & (a.shift() >= b.shift()), dict(fast=a, slow=b, prior_fast=a.shift(), prior_slow=b.shift()),
            "fast crosses above slow", "fast crosses below slow")

    delta = close.diff()
    for n, extreme in ((14, 30), (24, 25)):
        gains = delta.clip(lower=0).rolling(n).mean()
        losses = -delta.clip(upper=0).rolling(n).mean()
        rsi = 100 * gains / (gains + losses)
        add("rsi_fade", f"{n}h_{extreme}", rsi < extreme, rsi > 100 - extreme, {"rsi": rsi},
            f"RSI < {extreme}", f"RSI > {100 - extreme}")

    for n, extreme in ((24, 2), (72, 2.5)):
        mean = close.rolling(n).mean()
        std = close.rolling(n).std(ddof=0).replace(0, np.nan)
        z = (close - mean) / std
        add("band_fade", f"{n}h_{extreme}z", z < -extreme, z > extreme, dict(z=z, mean=mean, std=std),
            f"z < {-extreme}", f"z > {extreme}")

    funding = m["funding_known"]
    for extreme in (0.00005, 0.00015):
        high_rate, low_rate = funding > extreme, funding < -extreme
        add("funding_fade", f"{extreme:g}", low_rate, high_rate, {"settled_rate": funding},
            f"known rate < {-extreme:g}", f"known rate > {extreme:g}", lag=False)
        add("funding_follow", f"{extreme:g}", high_rate, low_rate, {"settled_rate": funding},
            f"known rate > {extreme:g}", f"known rate < {-extreme:g}", lag=False)

    for n in (12, 24):
        upper = high.shift().rolling(n).max()
        lower = low.shift().rolling(n).min()
        width = (upper - lower) / close.shift()
        cutoff = width.shift().rolling(96).quantile(0.25)
        compressed = width <= cutoff
        add("squeeze", f"{n}h_96h_q25", compressed & (close > upper), compressed & (close < lower),
            dict(close=close, upper=upper, lower=lower, width=width, cutoff=cutoff),
            "compressed range and close > prior high", "compressed range and close < prior low")

    for n, k in ((24, 1), (72, 2)):
        ret = close.pct_change(n, fill_method=None)
        rank = ret.rank(axis=1, method="average", ascending=False)
        add("rotation", f"{n}h_top{k}", rank <= k, rank > len(close.columns) - k,
            dict(momentum=ret, descending_rank=rank),
            f"momentum rank <= {k}", f"momentum rank > {len(close.columns) - k}")

    for name, hour in (("asia", 0), ("us", 13)):
        hour_grid = pd.DataFrame(np.broadcast_to((close.index.to_numpy() // 3_600_000 % 24)[:, None],
                                                 close.shape), index=close.index, columns=close.columns)
        within = hour_grid == hour
        add("session", name, within, within & False, {"utc_hour": hour_grid},
            f"entry UTC hour = {hour}", "disabled", lag=False)
        add("session", f"{name}_short", within & False, within, {"utc_hour": hour_grid},
            "disabled", f"entry UTC hour = {hour}", lag=False)
    return signals
