from dataclasses import dataclass
from math import isclose, isfinite

from config import FRESHNESS


@dataclass(frozen=True)
class Book:
    timestamp: int
    observed: int
    bids: tuple
    asks: tuple

    def fresh(self, eligible):
        return self.timestamp >= eligible and 0 <= self.observed - self.timestamp <= FRESHNESS

    @property
    def mid(self):
        for levels, reverse in ((self.bids, True), (self.asks, False)):
            prices = [price for price, _ in levels]
            if not prices or prices != sorted(prices, reverse=reverse):
                return None
            if any(not (isfinite(p) and isfinite(q) and p > 0 and q > 0) for p, q in levels):
                return None
        bid, ask = self.bids[0][0], self.asks[0][0]
        return (bid + ask) / 2 if bid <= ask else None


def walk(book, side, quantity):
    mid = book.mid
    if mid is None or quantity <= 0:
        return None
    levels = book.asks if side == 1 else book.bids
    amount = 0.0
    remaining = quantity
    for price, size in levels:
        take = min(remaining, size)
        amount += take * price
        remaining -= take
        if isclose(remaining, 0, abs_tol=quantity * 1e-12):
            fill = amount / (quantity - remaining)
            touch = levels[0][0]
            return {
                "price": fill, "mid": mid, "quantity": quantity, "side": side,
                "book_ms": book.timestamp, "fill_ms": book.observed,
                "spread_bps": (book.asks[0][0] - book.bids[0][0]) / mid * 10_000,
                "depth_slippage_bps": max(0, side * (fill - touch) / mid * 10_000),
                "slippage_bps": max(0, side * (fill - mid) / mid * 10_000),
            }
    return None


def quantity_within_quote(book, side, quote):
    quantity = 0.0
    for price, size in (book.asks if side == 1 else book.bids):
        take = min(size, quote / price)
        quantity += take
        quote -= take * price
        if quote <= 0:
            break
    return quantity
