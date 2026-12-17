from collections import Counter
from decimal import Decimal, ROUND_DOWN
from math import sqrt
from statistics import stdev

from config import (ASSETS, BAR, BOOK_CAPS, DAY, DELAY, FEE, FRESHNESS, HOUR,
                    INITIAL_EQUITY, MIN_ORDER, PRIMARY, STRATEGIES)
from market_data import missing_candles
from orderbook import quantity_within_quote, walk


def indicators(candles, end, days):
    if missing_candles(candles, end, count=max(121, days * 6 + 1)):
        return None
    closes = [candles[t].close for t in range(end - 120 * BAR, end + BAR, BAR)]
    previous = Decimal(str(candles[end - days * 6 * BAR].close))
    momentum = Decimal(str(closes[-1])) / previous - 1
    vol = stdev(b / a - 1 for a, b in zip(closes, closes[1:])) * sqrt(365 * 6)
    return momentum, vol


def direction(momentum, band):
    band = Decimal(band)
    return 1 if momentum > band else -1 if momentum < -band else 0


def initial_state(manifest):
    start = manifest["start_ms"]
    sleeves = {}
    for ledger in ("A", "B"):
        for strategy, fields in manifest["strategies"].items():
            for asset, days in fields["sleeves"]:
                key = f"{ledger}/{strategy}/{asset}/{days}"
                sleeves[key] = {
                    "ledger": ledger, "strategy": strategy, "asset": asset, "days": days,
                    "balance": INITIAL_EQUITY / len(fields["sleeves"]), "position": None,
                    "pending": None, "last_exit_bar": None,
                }
    return {
        "sleeves": dict(sorted(sleeves.items())), "bar_ms": start - BAR, "funding_ms": start,
        "end_ms": manifest["target_end_ms"], "extended": False, "complete": False,
        "marks": {}, "equity": [], "decisions": [], "fills": [], "trades": [],
        "funding": [], "data_gaps": [], "observed_bars": 0,
    }


class Engine:
    def __init__(self, manifest, state=None):
        self.manifest = manifest
        self.state = initial_state(manifest) if state is None else state

    def _note(self, key, stamp, action, reason, **details):
        self.state["decisions"].append(dict(sleeve=key, bar_ms=stamp, action=action,
                                             reason=reason, **details))

    def _request(self, key, sleeve, stamp, kind, reason, side, **details):
        if kind == "entry" and sleeve["ledger"] == "B":
            balance = sleeve["balance"]
            if min(balance * details["fraction"], balance / (1 + FEE)) < MIN_ORDER:
                self._note(key, stamp, "skip", "below_min_order", side=side, **details)
                return
        sleeve["pending"] = dict(kind=kind, bar_ms=stamp, side=side, reason=reason, **details)
        self._note(key, stamp, kind + "_requested", reason, side=side, **details)

    def _decide(self, key, sleeve, stamp, candles):
        daily = stamp % DAY == 0
        position = sleeve["position"]
        if sleeve["pending"] is not None:
            if daily:
                self._note(key, stamp, "hold" if position else "skip", "execution_pending")
            return
        if sleeve["strategy"] == "BTC-HOLD":
            if stamp == self.manifest["start_ms"]:
                self._request(key, sleeve, stamp, "entry", "benchmark_open", 1, fraction=1)
            return
        item = candles.get(stamp)
        if position is not None and item is not None:
            entry = position["entry"]
            mark = entry["side"] * (item.close / entry["price"] - 1)
            position["peak"] = max(position["peak"], mark)
            if position["peak"] - mark >= 0.08:
                self._request(key, sleeve, stamp, "exit", "trailing_stop", -entry["side"],
                              mark=mark, peak=position["peak"])
                return
        if not daily:
            return
        if sleeve["last_exit_bar"] == stamp:
            self._note(key, stamp, "skip", "same_bar_exit_cooldown")
            return
        values = indicators(candles, stamp, sleeve["days"])
        if values is None:
            self._note(key, stamp, "hold" if position else "skip", "missing_history")
            return
        momentum, vol = values
        details = dict(momentum=float(momentum), annual_vol=vol)
        if position:
            desired = direction(momentum, "0.01") if vol > 0 else 0
            side = position["entry"]["side"]
            if desired != side:
                self._request(key, sleeve, stamp, "exit", "trend_to_cash_or_flip", -side, **details)
            else:
                self._note(key, stamp, "hold", "same_direction", **details)
            return
        band = "0.02" if sleeve["strategy"] == "T7-STRONG" else "0.01"
        side = direction(momentum, band)
        if side == 0 or vol <= 0:
            self._note(key, stamp, "skip", "no_signal", **details)
        elif sleeve["balance"] <= 0:
            self._note(key, stamp, "skip", "no_equity", **details)
        else:
            self._request(key, sleeve, stamp, "entry", "trend_signal", side,
                          fraction=min(1, 0.20 / vol), **details)

    def _extend_if_needed(self, stamp):
        if (stamp != self.state["end_ms"] or self.state["extended"]
                or self.manifest["mode"] != "main"):
            return
        counts = Counter((x["ledger"], x["strategy"]) for x in self.state["trades"]
                         if x["exit"]["fill_ms"] < stamp)
        if any(counts[ledger, strategy] < 100 for ledger in ("A", "B") for strategy in PRIMARY):
            self.state["end_ms"] = self.manifest["maximum_end_ms"]
            self.state["extended"] = True

    def advance_bar(self, stamp, candles, observed):
        if stamp <= self.state["bar_ms"]:
            return
        if stamp != self.state["bar_ms"] + BAR:
            raise ValueError("bars must be processed in order")
        self._extend_if_needed(stamp)
        if stamp > self.state["end_ms"]:
            return
        missing = []
        for asset in ASSETS:
            if stamp in candles[asset]:
                self.state["marks"][asset] = candles[asset][stamp].close
            else:
                missing.append(asset)
                self.state["data_gaps"].append(dict(asset=asset, stamp_ms=stamp, kind="candle"))
        if not missing and observed < stamp + DELAY + FRESHNESS:
            self.state["observed_bars"] += 1
        if stamp < self.state["end_ms"]:
            for ledger in ("A", "B"):
                if stamp % DAY == 0 or stamp == self.manifest["start_ms"]:
                    self._note(f"{ledger}/CASH", stamp, "hold", "cash_control")
            for key, sleeve in self.state["sleeves"].items():
                pending = sleeve["pending"]
                if pending and pending["kind"] == "entry" and pending["bar_ms"] != stamp:
                    self._note(key, pending["bar_ms"], "skip", "book_missing_or_stale",
                               observed_ms=observed)
                    sleeve["pending"] = None
                self._decide(key, sleeve, stamp, candles[sleeve["asset"]])
        self.state["bar_ms"] = stamp
        self.mark_equity(stamp)

    def book_assets(self, now):
        return {sleeve["asset"] for sleeve in self.state["sleeves"].values()
                if sleeve["pending"] is not None and
                sleeve["pending"]["bar_ms"] + DELAY <= now < self.state["end_ms"] and
                (sleeve["pending"]["kind"] == "exit" or
                 now <= sleeve["pending"]["bar_ms"] + DELAY + FRESHNESS)}

    def _entry_fill(self, sleeve, pending, book):
        side = pending["side"]
        balance = sleeve["balance"]
        budget = balance * pending["fraction"]
        step = None
        if sleeve["ledger"] == "B":
            step = self.manifest["ledgers"]["B"]["size_decimals"][sleeve["asset"]]
            budget = min(budget, balance / (1 + FEE))
            if budget < MIN_ORDER:
                return None, "below_min_order"

        def rounded(qty):
            if step is None:
                return qty
            return float(Decimal(str(qty)).quantize(Decimal(1).scaleb(-step), rounding=ROUND_DOWN))

        quantity = rounded(budget / book.mid)
        if quantity <= 0:
            return None, "below_min_order"
        fill = walk(book, side, quantity)
        if fill is not None and fill["price"] * quantity > budget:
            quantity = rounded(quantity_within_quote(book, side, budget))
            if quantity <= 0:
                return None, "below_min_order"
            fill = walk(book, side, quantity)
        if fill is None:
            return None, "book_insufficient_depth"
        if step is not None and fill["price"] * quantity < MIN_ORDER:
            return None, "below_min_order"
        return fill, None

    def process_books(self, books, observed):
        for key, sleeve in self.state["sleeves"].items():
            pending = sleeve["pending"]
            if pending is None or observed >= self.state["end_ms"]:
                continue
            eligible = pending["bar_ms"] + DELAY
            if observed < eligible:
                continue
            opening = pending["kind"] == "entry"
            book = books.get(sleeve["asset"])
            reason = "book_missing_or_stale"
            fill = None
            if (book is not None and book.observed <= observed and book.observed < self.state["end_ms"]
                    and book.fresh(eligible) and book.mid is not None
                    and (not opening or book.observed <= eligible + FRESHNESS)):
                if opening:
                    fill, reason = self._entry_fill(sleeve, pending, book)
                    if fill and sleeve["strategy"] == "T7-BOOK":
                        cap = BOOK_CAPS[sleeve["asset"]]
                        if fill["depth_slippage_bps"] > cap:
                            self._note(key, pending["bar_ms"], "skip", "book_slippage_cap",
                                       observed_ms=observed, cap_bps=cap, candidate=fill)
                            sleeve["pending"] = None
                            continue
                else:
                    fill = walk(book, pending["side"], sleeve["position"]["entry"]["quantity"])
                    reason = "book_insufficient_depth"
            if fill is None:
                if opening and (reason != "book_missing_or_stale" or observed >= eligible + FRESHNESS):
                    self._note(key, pending["bar_ms"], "skip", reason, observed_ms=observed)
                    sleeve["pending"] = None
                elif not opening:
                    if pending.get("last_deferral") != reason:
                        self._note(key, pending["bar_ms"], "exit_deferred", reason, observed_ms=observed)
                        pending["last_deferral"] = reason
                continue
            self._record_fill(key, sleeve, pending, fill)

    def _record_fill(self, key, sleeve, pending, fill):
        stamp = pending["bar_ms"]
        fill.update(sleeve=key, bar_ms=stamp, kind=pending["kind"], reason=pending["reason"],
                    fee=fill["quantity"] * fill["price"] * FEE)
        fill["spread_cost"] = fill["quantity"] * fill["mid"] * fill["spread_bps"] / 20_000
        fill["depth_slippage"] = fill["quantity"] * fill["mid"] * fill["depth_slippage_bps"] / 10_000
        fill["delay_ms"] = fill["fill_ms"] - stamp
        self.state["fills"].append(fill)
        sleeve["balance"] -= fill["fee"]
        if pending["kind"] == "entry":
            sleeve["position"] = dict(entry=fill, peak=0.0, funding=0.0)
        else:
            position = sleeve["position"]
            entry = position["entry"]
            gross = entry["side"] * entry["quantity"] * (fill["price"] - entry["price"])
            fees = entry["fee"] + fill["fee"]
            depth = entry["depth_slippage"] + fill["depth_slippage"]
            net = gross - fees + position["funding"]
            self.state["trades"].append(dict(
                sleeve=key, ledger=sleeve["ledger"], strategy=sleeve["strategy"], asset=sleeve["asset"],
                side=entry["side"], entry=entry, exit=fill, fees=fees, funding=position["funding"],
                spread=entry["spread_cost"] + fill["spread_cost"], slippage=depth,
                gross_pnl=gross, net_pnl=net, stress_pnl=net - depth, forced=False))
            sleeve["balance"] += gross
            sleeve["position"] = None
            sleeve["last_exit_bar"] = fill["fill_ms"] // BAR * BAR
        self._note(key, stamp, pending["kind"] + "_filled", pending["reason"], delay_ms=fill["delay_ms"])
        sleeve["pending"] = None

    def settle(self, hour, rates, marks):
        if hour <= self.state["funding_ms"]:
            return
        if hour != self.state["funding_ms"] + HOUR:
            raise ValueError("funding must be processed in order")
        self.state["funding_ms"] = hour
        for trade in self.state["trades"]:
            if trade["entry"]["fill_ms"] < hour <= trade["exit"]["fill_ms"]:
                pocket = self.state["sleeves"][trade["sleeve"]]
                self._fund(trade["sleeve"], pocket, trade, hour, rates, marks, closed=True)
        for key, sleeve in self.state["sleeves"].items():
            position = sleeve["position"]
            if position is not None and position["entry"]["fill_ms"] < hour:
                self._fund(key, sleeve, position, hour, rates, marks)

    def _fund(self, key, sleeve, position, hour, rates, marks, closed=False):
        asset = sleeve["asset"]
        rate, mark = rates.get(asset), marks.get(asset)
        if rate is None or mark is None:
            missing = "funding_rate" if rate is None else "funding_mark"
            self.state["data_gaps"].append(dict(asset=asset, stamp_ms=hour, kind=missing, sleeve=key))
            return
        entry = position["entry"]
        amount = -entry["side"] * entry["quantity"] * mark * rate
        self.state["funding"].append(dict(sleeve=key, asset=asset, hour_ms=hour, rate=rate,
                                          mark=mark, amount=amount, entry_ms=entry["fill_ms"]))
        position["funding"] += amount
        sleeve["balance"] += amount
        equity_key = f'{sleeve["ledger"]}/{sleeve["strategy"]}'
        for row in reversed(self.state["equity"]):
            if row["stamp_ms"] < hour:
                break
            row["equity"][equity_key] += amount
        if closed:
            position["net_pnl"] += amount
            position["stress_pnl"] += amount

    def mark_equity(self, stamp):
        row = {"stamp_ms": stamp, "equity": {f"{ledger}/{strategy}": 0.0
               for ledger in ("A", "B") for strategy in STRATEGIES}}
        for ledger in ("A", "B"):
            row["equity"][f"{ledger}/CASH"] = INITIAL_EQUITY
        for sleeve in self.state["sleeves"].values():
            equity = sleeve["balance"]
            if sleeve["position"] is not None:
                entry = sleeve["position"]["entry"]
                mark = self.state["marks"].get(sleeve["asset"], entry["mid"])
                equity += entry["side"] * entry["quantity"] * (mark - entry["price"])
            row["equity"][f'{sleeve["ledger"]}/{sleeve["strategy"]}'] += equity
        if self.state["equity"] and self.state["equity"][-1]["stamp_ms"] == stamp:
            self.state["equity"][-1] = row
        else:
            self.state["equity"].append(row)

    def finish(self):
        if self.state["complete"]:
            return
        stamp = self.state["end_ms"]
        if self.state["bar_ms"] != stamp or self.state["funding_ms"] != stamp:
            raise ValueError("cannot finalize before the terminal mark and funding")
        for key, sleeve in self.state["sleeves"].items():
            if sleeve["pending"] is not None:
                pending = sleeve["pending"]
                self._note(key, pending["bar_ms"], "skip", "run_ended", observed_ms=stamp)
                sleeve["pending"] = None
        self.mark_equity(stamp)
        self.state["complete"] = True
