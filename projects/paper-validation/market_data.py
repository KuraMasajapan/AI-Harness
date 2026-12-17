from dataclasses import dataclass
import json
from math import isfinite
from urllib.request import Request, urlopen

from config import ASSETS, BAR, HOUR, WARMUP
from orderbook import Book


INFO = "https://api.hyperliquid.xyz/info"


@dataclass(frozen=True)
class Candle:
    close_ms: int
    close: float


def closed_candles(rows, interval: int, now: int):
    candles = {}
    for row in rows:
        end = int(row["t"]) + interval
        if end > now or int(row["T"]) >= now:
            continue
        price = float(row["c"])
        if end % interval or int(row["T"]) != end - 1 or not isfinite(price) or price <= 0:
            raise ValueError("invalid candle")
        if end in candles and candles[end].close != price:
            raise ValueError("conflicting candles")
        candles[end] = Candle(end, price)
    return candles


def missing_candles(candles, end, interval=BAR, count=WARMUP):
    return [stamp for stamp in range(end - (count - 1) * interval, end + 1, interval)
            if stamp not in candles]


def funding_hours(rows, start, end):
    rates = {}
    for row in rows:
        stamp = int(row["time"])
        hour = stamp // HOUR * HOUR
        if start <= hour <= end:
            rate = float(row["fundingRate"])
            if not isfinite(rate) or (hour in rates and rates[hour] != rate):
                raise ValueError("invalid or conflicting funding")
            rates[hour] = rate
    return rates


class PublicMarket:
    def __init__(self, clock):
        self.clock = clock

    def _info(self, kind, **fields):
        if kind not in {"meta", "candleSnapshot", "fundingHistory", "l2Book"}:
            raise ValueError("unsupported public market data type")
        request = Request(INFO, data=json.dumps({"type": kind, **fields}).encode(),
                          headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=10) as response:
            return json.load(response)

    def size_decimals(self):
        data = self._info("meta")
        result = {row["name"]: int(row["szDecimals"]) for row in data["universe"]
                  if row["name"] in ASSETS and not row.get("isDelisted")}
        if set(result) != set(ASSETS) or any(not 0 <= value <= 6 for value in result.values()):
            raise ValueError("missing or invalid asset quantity metadata")
        return result

    def candles(self, asset, first_end, last_end, now, interval=BAR):
        raw = self._info("candleSnapshot", req={
            "coin": asset, "interval": "4h" if interval == BAR else "1h",
            "startTime": first_end - interval, "endTime": last_end,
        })
        return closed_candles(raw, interval, now)

    def funding(self, asset, start, end):
        rates = {}
        for first in range(start, end + 1, 400 * HOUR):
            last = min(end, first + 399 * HOUR)
            raw = self._info("fundingHistory", coin=asset, startTime=first,
                             endTime=last + HOUR - 1)
            rates.update(funding_hours(raw, first, last))
        return rates

    def book(self, asset):
        raw = self._info("l2Book", coin=asset)
        if not raw or raw["coin"] != asset:
            return None
        bids, asks = (tuple((float(row["px"]), float(row["sz"])) for row in levels)
                      for levels in raw["levels"])
        return Book(int(raw["time"]), self.clock(), bids, asks)
