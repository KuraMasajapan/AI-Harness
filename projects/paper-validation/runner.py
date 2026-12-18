from concurrent.futures import ThreadPoolExecutor

from config import ASSETS, BAR, DELAY, FRESHNESS, HOUR, WARMUP
from manifest import FUNDING_GRACE, write_json
from market_data import missing_candles


def gather(assets, read):
    assets = sorted(assets)
    with ThreadPoolExecutor(max_workers=len(ASSETS)) as pool:
        return dict(zip(assets, pool.map(read, assets)))


def preflight(market, now):
    end = now // BAR * BAR
    candles = gather(ASSETS, lambda asset: market.candles(
        asset, end - (WARMUP - 1) * BAR, end, now))
    counts = {asset: WARMUP - len(missing_candles(candles[asset], end)) for asset in ASSETS}
    if any(count < WARMUP for count in counts.values()):
        raise ValueError(f"preflight needs {WARMUP} consecutive closed candles: {counts}")
    books = gather(ASSETS, market.book)
    if any(book is None or book.mid is None or not book.fresh(now - FRESHNESS)
           for book in books.values()):
        raise ValueError("preflight needs a fresh public book for all four assets")
    end = (now - FUNDING_GRACE) // HOUR * HOUR
    funding = gather(ASSETS, lambda asset: market.funding(asset, end, end))
    if any(end not in rates for rates in funding.values()):
        raise ValueError("preflight needs a published funding rate for all four assets")
    return {"closed_4h": counts, "book_timestamps": {a: b.timestamp for a, b in books.items()},
            "funding_hour_ms": end}


class Runner:
    def __init__(self, directory, engine, market, clock):
        self.directory = directory
        self.engine = engine
        self.market = market
        self.clock = clock

    def _save(self):
        write_json(self.directory / "state.json", self.engine.state)

    def _bars(self, now):
        state = self.engine.state
        first = state["bar_ms"] + BAR
        end = min(now // BAR * BAR, state["end_ms"])
        if first > end:
            return
        history = gather(ASSETS, lambda asset: self.market.candles(
            asset, first - (WARMUP - 1) * BAR, end, now))
        observed = self.clock()
        for stamp in range(first, end + BAR, BAR):
            if observed < stamp + DELAY and any(stamp not in history[a] for a in ASSETS):
                break
            self.engine.advance_bar(stamp, history, observed)
        if state["bar_ms"] >= first:
            self._save()

    def _books(self):
        now = self.clock()
        state = self.engine.state
        if not any(x["pending"] for x in state["sleeves"].values()):
            return
        books = gather(self.engine.book_assets(now), self.market.book)
        before = len(state["decisions"])
        self.engine.process_books(books, self.clock())
        if len(state["decisions"]) != before:
            self._save()

    def _funding(self, now):
        state = self.engine.state
        first = state["funding_ms"] + HOUR
        end = min((now - FUNDING_GRACE) // HOUR * HOUR, state["end_ms"])
        if first > end:
            return

        def funding(asset):
            return (self.market.funding(asset, first, end),
                    self.market.candles(asset, first, end, now, interval=HOUR))

        data = gather(ASSETS, funding)
        for hour in range(first, end + HOUR, HOUR):
            marks = {a: candles[hour].close for a, (_, candles) in data.items() if hour in candles}
            rates = {a: series[hour] for a, (series, _) in data.items() if hour in series}
            self.engine.settle(hour, rates, marks)
        self._save()

    def tick(self):
        state = self.engine.state
        if state["complete"]:
            return
        self._bars(self.clock())
        self._books()
        self._funding(self.clock())
        if state["bar_ms"] == state["funding_ms"] == state["end_ms"]:
            self.engine.finish()
            self._save()
