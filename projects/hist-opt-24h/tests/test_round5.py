import json
import unittest
from types import SimpleNamespace

import numpy as np
import pandas as pd

from round4.data import BAR
from round5.execution import Market
from round5.run import select
from round5.signals import Rules, features
from sim.data import HOUR, ROOT


class Round5Test(unittest.TestCase):
    def test_features_do_not_use_current_candle_or_hour(self):
        t = np.arange(48)*BAR
        prices = pd.DataFrame({"BTC": np.linspace(100., 150., len(t))}, index=t)
        h = np.arange(48*4)*HOUR
        funding = pd.DataFrame({"t": h, "time": h+5, "coin": "BTC", "fundingRate": 0.0001})
        earlier = features({"c": prices}, funding)
        prices.loc[t[40]:, "BTC"] = 500.
        funding.loc[funding.t >= t[40], "fundingRate"] = 0.7
        later = features({"c": prices}, funding)
        np.testing.assert_allclose(earlier["trend"][1][:41], later["trend"][1][:41])
        np.testing.assert_allclose(earlier["fund"][3][:41], later["fund"][3][:41])
        self.assertNotEqual(earlier["fund"][3][41, 0], later["fund"][3][41, 0])

    def test_carry_requires_cost_clearance_and_uses_entry_beta_weights(self):
        rules = Rules.__new__(Rules)
        rules.assets = ["BTC", "ETH"]
        rules.f = {"fund": {3: np.array([[0., 0.0001], [0., 0.00002]])},
                   "beta": np.array([[1., 2.], [1., 2.]])}
        rules.cost = np.array([0.001, 0.001])
        cfg = {"hedge": "beta", "carry_days": 3, "multiple": 2.}
        (_, weights, _), details = rules.carry(0, cfg)
        self.assertAlmostEqual(weights @ np.array([1., 2.]), 0.)
        self.assertGreaterEqual(details["projected_funding"], 2.*details["roundtrip_cost"])
        self.assertIsNone(rules.carry(1, cfg)[0])

    def test_funding_open_exit_ignores_later_events_and_wicks(self):
        t = np.arange(7)*BAR
        p = pd.DataFrame({"BTC": np.full(7, 100.)}, index=t)
        high, low = p.copy(), p.copy()
        low.iloc[6, 0] = 0.
        opening_funding, inside_funding = p*0, p*0
        opening_funding.iloc[[0, 6], 0] = 0.0003
        inside_funding.iloc[[0, 6], 0] = 0.0006
        rules = SimpleNamespace(assets=["BTC"], btc=0, trend=lambda j, _: (
            (np.array([0]), np.ones(1), 1.) if j == 0 else None, {}))
        meta = {"holdout_start_ms": 7*BAR, "assets": {"BTC": {"max_leverage_at_capture": 40}}}
        market = Market(dict(o=p,h=high,l=low,c=p,fund_open=opening_funding,fund_inside=inside_funding), meta, rules)
        _, trades, _ = market.run({"family": "trend", "trail": 0.08}, 0, 7)
        self.assertEqual(trades[0]["exit_reason"], "trend_to_cash_or_flip")
        self.assertEqual(trades[0]["exit_phase"], "open")
        self.assertAlmostEqual(trades[0]["funding_return"], -0.0009/1.0002)
        market.holdout -= 1
        with self.assertRaises(ValueError):
            market.run({"family": "trend", "trail": 0.08}, 0, 7)

    def test_selection_ignores_test_fold_and_can_go_to_cash(self):
        def run(ret):
            return ((np.array([ret]), np.array([1+ret]), 0), [], [])
        a = {i: run(r) for i, r in enumerate([0.01, 0.02, -0.01, -0.5])}
        b = {i: run(r) for i, r in enumerate([-0.01, 0.04, -0.01, 0.5])}
        self.assertEqual(select({"a": a, "b": b}, ["a", "b"], 3), ("a", 1))
        self.assertEqual(select({"b": b}, ["b"], 3), ("baseline/cash", 0))

    def test_all_config_folds_trade_pnl_and_sealed_reserve(self):
        d = ROOT/"round5/logs"
        w = pd.read_csv(d/"windows.csv")
        pd.testing.assert_frame_equal(w, pd.read_csv(ROOT/"round4/logs/windows.csv"))
        c = pd.read_csv(d/"config_windows.csv")
        folds = set(w.loc[w.test_window, "window"])
        self.assertEqual(len(folds), 16)
        for _, rows in c.groupby("config_id"):
            self.assertEqual(set(rows.loc[rows.test_window, "window"]), folds)
        t = pd.read_csv(d/"trades.csv.gz")
        l = pd.read_csv(d/"legs.csv.gz")
        self.assertGreater(len(t), 0)
        holdout = json.loads((ROOT/"logs/protocol.json").read_text())["holdout_start_ms"]
        trades = t.merge(w, on="window", validate="many_to_one")
        self.assertTrue(((trades.entry_ms >= trades.start_ms) & (trades.entry_ms <= trades.exit_bar_ms) &
                         (trades.exit_bar_ms+BAR <= trades.end_ms_exclusive) &
                         (trades.exit_bar_ms+BAR <= holdout)).all())
        k = ["config_id", "window", "basket_id"]
        money = ["gross_return", "slippage_return", "fee_return", "funding_return",
                 "isolation_adjustment", "net_return"]
        a, b = t.set_index(k)[money].sort_index(), l.groupby(k)[money].sum()
        pd.testing.assert_frame_equal(a, b, atol=1e-12, rtol=0)
        np.testing.assert_allclose(t.gross_return-t.slippage_return-t.fee_return+t.funding_return+
                                   t.isolation_adjustment, t.net_return, atol=1e-12, rtol=0)
        returns = t.groupby(k[:2]).pnl_over_fold_start_equity.sum()
        c = c.set_index(k[:2])
        np.testing.assert_allclose(returns.reindex(c.index, fill_value=0), c["return"], atol=1e-12, rtol=0)
