import ast
import csv
from decimal import Decimal
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest


PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT))

from cli import accepted_verification
from config import ASSETS, BAR, DAY, DELAY, FEE, FRESHNESS, HOUR, STRATEGIES
from engine import Engine, direction, indicators
from manifest import FUNDING_GRACE, preregister, read_json, run_directory, write_json
from market_data import Candle, PublicMarket, closed_candles, funding_hours, missing_candles
from orderbook import Book, walk
from reporting import closed_metrics, summarize, write_reports
from runner import Runner, preflight


START = 21_003 * DAY
DECIMALS = dict.fromkeys(ASSETS, 3)


def price(stamp):
    step = (stamp - START) // BAR
    if step == 1:
        return 80.0
    return 115 + step / 5 + (step % 2) / 10


def sample_book(stamp, mark=115, quantity=100, width=0.01):
    return Book(stamp, stamp, ((mark - width, quantity),), ((mark + width, quantity),))


class FixtureMarket:
    def __init__(self):
        self.now = START - HOUR

    def clock(self):
        return self.now

    def candles(self, asset, first, last, now, interval=BAR):
        return {t: Candle(t, price(t)) for t in range(first, last + 1, interval) if t <= now}

    def funding(self, asset, start, end):
        return dict.fromkeys(range(start, end + 1, HOUR), 0.001)

    def book(self, asset):
        return sample_book(self.now, price(self.now))


def spec(mode="verify"):
    return preregister("fixture", mode, START, DECIMALS, "fixture-commit", False)


class MarketTests(unittest.TestCase):
    def test_only_final_4h_candles_and_contiguous_warmup(self):
        rows = [{"t": START - BAR, "T": START - 1, "c": "100"},
                {"t": START, "T": START + BAR - 1, "c": "999"}]
        self.assertEqual(closed_candles(rows, BAR, START), {START: Candle(START, 100)})
        self.assertEqual(missing_candles(closed_candles(rows, BAR, START), START, count=2), [START - BAR])
        self.assertEqual(closed_candles(rows, BAR, START - 1), {})
        with self.assertRaisesRegex(ValueError, "invalid candle"):
            closed_candles([{**rows[0], "c": "NaN"}], BAR, START)

    def test_confirmed_funding_normalizes_millisecond_offset(self):
        rows = [{"time": START + 42, "fundingRate": "0.001"},
                {"time": START + HOUR + 42, "fundingRate": "0.002"}]
        self.assertEqual(funding_hours(rows, START, START), {START: 0.001})
        self.assertEqual(funding_hours([], START, START), {})

    def test_walk_separates_spread_and_depth_and_rejects_insufficient_book(self):
        book = Book(5, 6, ((99, 2), (98, 2)), ((101, 2), (102, 2)))
        self.assertEqual(walk(book, 1, 4)["price"], 101.5)
        self.assertEqual(walk(book, -1, 4)["price"], 98.5)
        self.assertEqual(walk(book, 1, 4)["spread_bps"], 200)
        self.assertEqual(walk(book, 1, 4)["depth_slippage_bps"], 50)
        self.assertIsNone(walk(book, 1, 5))
        self.assertIsNone(walk(Book(1, 1, (), ()), 1, 1))
        self.assertFalse(Book(5, FRESHNESS + 6, book.bids, book.asks).fresh(5))

    def test_preflight_covers_four_assets_and_rejects_empty_history(self):
        fixture = FixtureMarket()
        self.assertEqual(preflight(fixture, fixture.now)["closed_4h"], dict.fromkeys(ASSETS, 200))
        fixture.candles = lambda *args, **kwargs: {}
        with self.assertRaisesRegex(ValueError, "200 consecutive"):
            preflight(fixture, fixture.now)

    def test_public_connector_has_no_private_or_execution_route(self):
        module = ast.parse((PROJECT / "market_data.py").read_text())
        urls = [node.value for node in ast.walk(module)
                if isinstance(node, ast.Constant) and isinstance(node.value, str)
                and node.value.startswith("https://")]
        self.assertEqual(urls, ["https://api.hyperliquid.xyz/info"])
        for path in PROJECT.glob("*.py"):
            tree = ast.parse(path.read_text())
            self.assertFalse(any(isinstance(node, ast.Constant) and isinstance(node.value, str)
                                 and any(part in node.value.lower() for part in
                                         ("/exchange", "privatekey", "mnemonic", "walletconnect"))
                                 for node in ast.walk(tree)), path.name)
        with self.assertRaisesRegex(ValueError, "unsupported public"):
            PublicMarket(lambda: 0)._info("order")


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.market = FixtureMarket()
        self.engine = Engine(spec())

    def advance(self, stamp, engine=None):
        target = self.engine if engine is None else engine
        candles = self.market.candles("BTC", stamp - 199 * BAR, stamp, stamp)
        target.advance_bar(stamp, dict.fromkeys(ASSETS, candles), stamp + 1000)

    def books(self, delay=DELAY, **kwargs):
        return dict.fromkeys(ASSETS, sample_book(START + delay, **kwargs))

    def test_fixed_strict_bands_and_missing_history(self):
        candles = self.market.candles("BTC", START - 199 * BAR, START, START)
        self.assertIsNotNone(indicators(candles, START, 21))
        del candles[START - 37 * BAR]
        self.assertIsNone(indicators(candles, START, 21))
        for band in ("0.01", "0.02"):
            self.assertEqual(direction(Decimal(band), band), 0)
            self.assertEqual(direction(-Decimal(band), band), 0)
        self.assertEqual(direction(Decimal("0.015"), "0.01"), 1)
        self.assertEqual(direction(Decimal("0.015"), "0.02"), 0)
        self.assertEqual(direction(Decimal("-0.021"), "0.02"), -1)

    def test_strategy_entry_filters_skip_weak_signal_and_expensive_book(self):
        candles = self.market.candles("BTC", START - 199 * BAR, START, START)
        candles[START - 42 * BAR] = Candle(START - 42 * BAR, 113.3)
        self.engine.advance_bar(START, dict.fromkeys(ASSETS, candles), START)
        sleeves = self.engine.state["sleeves"]
        self.assertIsNone(sleeves["A/T7-STRONG/BTC/7"]["pending"])
        self.assertIsNotNone(sleeves["A/T7/BTC/7"]["pending"])
        when = START + DELAY
        book = Book(when, when, ((114.99, 100),), ((115.01, 0.01), (115.20, 100)))
        self.engine.process_books(dict.fromkeys(ASSETS, book), when)
        self.assertIsNotNone(sleeves["A/T7/BTC/7"]["position"])
        self.assertIsNone(sleeves["A/T7-BOOK/BTC/7"]["position"])
        self.assertIn("book_slippage_cap", {x["reason"] for x in self.engine.state["decisions"]})

    def test_strong_holds_at_base_band_and_exits_to_cash(self):
        self.engine = Engine(spec("main"))
        self.advance(START)
        self.engine.process_books(self.books(), START + DELAY)
        key = "A/T7-STRONG/BTC/7"
        pocket = self.engine.state["sleeves"][key]
        self.assertIsNotNone(pocket["position"])
        for index in range(1, 13):
            stamp = START + index * BAR
            candles = self.market.candles("BTC", stamp - 199 * BAR, stamp, stamp)
            candles[stamp] = Candle(stamp, 115)
            candles[stamp - 42 * BAR] = Candle(stamp - 42 * BAR, 113.3 if index <= 6 else 115)
            self.engine.advance_bar(stamp, dict.fromkeys(ASSETS, candles), stamp)
        records = [d for d in self.engine.state["decisions"] if d["sleeve"] == key]
        self.assertEqual(records[-2]["reason"], "same_direction")
        self.assertEqual(records[-1]["reason"], "trend_to_cash_or_flip")
        self.assertEqual(pocket["pending"]["kind"], "exit")

    def test_idempotent_ticks_and_min_order(self):
        self.advance(START)
        self.engine.process_books(self.books(), START + DELAY)
        self.engine.settle(START + HOUR, dict.fromkeys(ASSETS, 0.001), dict.fromkeys(ASSETS, 115))
        before = [len(self.engine.state[key]) for key in ("decisions", "fills", "funding")]
        self.advance(START)
        self.engine.process_books(self.books(), START + DELAY)
        self.engine.settle(START + HOUR, {}, {})
        self.assertEqual([len(self.engine.state[key]) for key in ("decisions", "fills", "funding")], before)
        fills = self.engine.state["fills"]
        self.assertEqual(len([x for x in fills if x["sleeve"].startswith("A/BLEND/")]), 12)
        self.assertFalse(any(x["sleeve"].startswith("B/BLEND/") for x in fills))
        rejects = [x for x in self.engine.state["decisions"] if x["reason"] == "below_min_order"]
        self.assertEqual(len([x for x in rejects if x["sleeve"].startswith("B/BLEND/")]), 12)
        for fill in fills:
            if fill["sleeve"].startswith("B/"):
                self.assertGreaterEqual(fill["price"] * fill["quantity"], 10)
                self.assertAlmostEqual(fill["quantity"] * 1000, round(fill["quantity"] * 1000))
                if fill["sleeve"].startswith("B/BTC-HOLD/"):
                    self.assertLessEqual(fill["quantity"] * fill["price"] * (1 + FEE), 100)

    def test_stale_and_missing_rejected_depth_distinct_and_exit_deferred(self):
        self.advance(START)
        self.engine.process_books(self.books(DELAY - 1), START + DELAY)
        self.assertEqual(self.engine.state["fills"], [])
        stale = Book(START + DELAY, START + DELAY + FRESHNESS + 1, ((114, 100),), ((116, 100),))
        self.engine.process_books({**self.books(), "ETH": stale,
                                   "HYPE": sample_book(START + DELAY, quantity=0.001),
                                   "SOL": None}, START + DELAY + FRESHNESS)
        by_asset = {x["sleeve"]: x["reason"] for x in self.engine.state["decisions"] if x["action"] == "skip"}
        self.assertEqual(by_asset["A/T7/ETH/7"], "book_missing_or_stale")
        self.assertEqual(by_asset["A/T7/HYPE/7"], "book_insufficient_depth")
        self.assertEqual(by_asset["A/T7/SOL/7"], "book_missing_or_stale")
        self.advance(START + BAR)
        self.engine.process_books({}, START + BAR + DELAY)
        self.assertFalse(self.engine.state["trades"])
        when = START + BAR + DELAY + FRESHNESS + 50
        self.engine.process_books({"BTC": sample_book(when, 80)}, when)
        trade = next(x for x in self.engine.state["trades"] if x["sleeve"] == "A/T7/BTC/7")
        self.assertEqual(trade["exit"]["delay_ms"], DELAY + FRESHNESS + 50)
        self.assertEqual(trade["exit"]["reason"], "trailing_stop")
        self.assertTrue(any(x["action"] == "exit_deferred" for x in self.engine.state["decisions"]))
        self.assertFalse(any(x["bar_ms"] == START + BAR and x["kind"] == "entry"
                             for x in self.engine.state["fills"]))

    def test_report_win_loss_draw_and_90_day_extension(self):
        self.assertIsNone(closed_metrics([{"net_pnl": 0}])["win_rate"])
        stats = closed_metrics([{"net_pnl": x} for x in (1, 2, 0, -4)])
        self.assertEqual((stats["win"], stats["loss"], stats["draw"]), (2, 1, 1))
        self.assertAlmostEqual(stats["win_rate"], 2 / 3)
        engine = Engine(spec("main"))
        cutoff = engine.state["end_ms"]
        engine.state["bar_ms"] = cutoff - BAR
        self.advance(cutoff, engine)
        self.assertEqual(engine.state["end_ms"], START + 180 * DAY)
        self.assertTrue(engine.state["extended"])
        self.assertEqual(summarize(engine.manifest, engine.state)[0]["collection_status"], "collecting")

    def test_full_24h_restart_replay_reports_and_reconciliation(self):
        manifest = self.engine.manifest
        self.assertEqual(len(STRATEGIES), 9)
        with TemporaryDirectory() as work:
            root = Path(work)
            original = run_directory(root, "fixture")
            resumed = run_directory(root, "resume")
            for path in (original, resumed):
                path.mkdir(parents=True)
                write_json(path / "manifest.json", manifest)
            other = Engine(manifest)
            when = {START, START + DELAY}
            for hour in range(START + HOUR, START + DAY + HOUR, HOUR):
                when.add(hour + FUNDING_GRACE)
                if hour % BAR == 0:
                    when.update({hour, hour + DELAY})
            for stamp in sorted(when):
                self.market.now = stamp
                Runner(original, self.engine, self.market, self.market.clock).tick()
                Runner(resumed, other, self.market, self.market.clock).tick()
                if stamp == START + BAR:
                    other = Engine(manifest, read_json(resumed / "state.json"))
            self.assertEqual(self.engine.state, other.state)
            state = self.engine.state
            self.assertTrue(state["complete"])
            self.assertEqual(state, read_json(original / "state.json"))
            write_reports(original, manifest, state)
            self.assertEqual({x.name for x in original.iterdir()}, {
                "manifest.json", "state.json", "fills.csv", "trades.csv", "funding.csv", "decisions.jsonl",
                "summary.json", "summary.md", "weekly_summary.csv", "data_gaps.csv"})
            summary = read_json(original / "summary.json")
            self.assertEqual(summary["verification_gate"], "eligible_for_operator_review")
            self.assertEqual(summary["real_money_verdict"], "NO-GO")
            self.assertEqual(len(summary["conditions"]), 18)
            self.assertEqual(accepted_verification(root, "fixture", "fixture-commit", START + 2 * DAY)["run_id"],
                             "fixture")
            with self.assertRaisesRegex(ValueError, "completed, eligible 24h"):
                accepted_verification(root, "fixture", "another-commit", START + 2 * DAY)
            with (original / "weekly_summary.csv").open() as stream:
                self.assertTrue({"vs_btc_hold", "vs_cash", "skips", "fees"}.issubset(next(csv.DictReader(stream))))
            for ledger in ("A", "B"):
                hold = summary["conditions"][f"{ledger}/BTC-HOLD"]
                self.assertIsNone(hold["win_rate"])
                self.assertEqual(hold["open_positions"], 1)
                self.assertLess(hold["funding"], 0)
                t7 = summary["conditions"][f"{ledger}/T7"]
                trades = [x for x in state["trades"] if x["sleeve"].startswith(f"{ledger}/T7/")]
                flow = sum(x["amount"] for x in state["funding"] if x["sleeve"].startswith(f"{ledger}/T7/"))
                self.assertEqual(len(trades), 4)
                self.assertEqual(t7["loss"], 4)
                self.assertAlmostEqual(t7["funding"], flow)
                self.assertAlmostEqual(t7["closed_net_pnl"], sum(x["gross_pnl"] - x["fees"] for x in trades) + flow)
                self.assertAlmostEqual(t7["ending_equity"], 100 + t7["closed_net_pnl"])

    def test_multiday_replay_uses_paired_calendar_weeks(self):
        engine = Engine(spec("main"))
        with TemporaryDirectory() as work:
            runner = Runner(Path(work), engine, self.market, self.market.clock)
            self.market.now = START
            runner.tick()
            self.market.now += DELAY
            runner.tick()
            for hour in range(START + HOUR, START + 2 * DAY + HOUR, HOUR):
                if hour % BAR == 0:
                    self.market.now = hour
                    runner.tick()
                    self.market.now += DELAY
                    runner.tick()
                self.market.now = hour + FUNDING_GRACE
                runner.tick()
            write_reports(Path(work), engine.manifest, engine.state)
            summary, weekly = summarize(engine.manifest, engine.state)
            self.assertEqual(len(weekly), 36)
            self.assertEqual(summary["verification_gate"], "not_applicable")
            for key, condition in summary["conditions"].items():
                ledger, strategy = key.split("/")
                paired = [x for x in weekly if x["ledger"] == ledger and x["strategy"] == strategy]
                self.assertNotEqual(paired[0]["week"], paired[1]["week"])
                self.assertAlmostEqual(sum(x["nav_change"] for x in paired), condition["ending_equity"] - 100)
                self.assertAlmostEqual(sum(x["funding"] for x in paired), condition["funding"])
                cash = next(x for x in weekly if x["ledger"] == ledger and x["strategy"] == "CASH"
                            and x["week"] == paired[1]["week"])
                self.assertAlmostEqual(paired[1]["vs_cash"], paired[1]["nav_change"] - cash["nav_change"])


if __name__ == "__main__":
    unittest.main()
