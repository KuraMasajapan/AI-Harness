import json
import unittest
from unittest.mock import patch

import numpy as np
import pandas as pd

from round2.execution import basket
from round2.run import choose, grid, stability
from round2.signals import candidates, research_market
from sim.data import HOUR, ROOT


class Round2Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.holdout = json.loads((ROOT / "logs/protocol.json").read_text())["holdout_start_ms"]
        with patch("round2.signals.pd.read_csv", wraps=pd.read_csv) as read:
            cls.manifest, cls.market = research_market(ROOT / "data", cls.holdout)
        cls.rows = [call.kwargs["nrows"] for call in read.call_args_list]

    def test_loader_never_parses_reserved_market_rows(self):
        self.assertEqual(self.rows, [4200 * 8, 4200 * 8])
        for frame in self.market.values():
            self.assertEqual(frame.index[-1] + HOUR, self.holdout)
        with self.assertRaises(ValueError):
            research_market(ROOT / "data", self.holdout + HOUR)

    def test_slower_signal_is_causal_and_neutral(self):
        for hours in (4, 12, 24):
            base = candidates(self.market, hours, "relative_ls")
            pos = base[-4][0]
            market = {key: frame.copy() for key, frame in self.market.items()}
            for key in "ohlc":
                market[key].iloc[pos:] *= 1.5
            changed = {s[0]: s for s in candidates(market, hours, "relative_ls")}
            np.testing.assert_array_equal(base[-4][2], changed[pos][2])
            for key, value in base[-4][-1].items():
                other = changed[pos][-1][key]
                if isinstance(value, dict):
                    self.assertEqual(value.keys(), other.keys())
                    np.testing.assert_allclose(list(value.values()), list(other.values()), atol=1e-14)
                else:
                    self.assertAlmostEqual(value, other, places=12)
            self.assertAlmostEqual(base[-4][2].sum(), 0)
            self.assertAlmostEqual(np.abs(base[-4][2]).sum(), 1)

    def test_next_open_stop_and_cost_breakdown(self):
        close = np.array([[100.], [96.], [80.]])
        opens = np.array([[100.], [100.], [94.]])
        funding = np.full_like(opens, 0.0001)
        info, legs, path = basket((opens, np.maximum(opens, close), np.minimum(opens, close), close, funding),
                                  0, np.array([0]), np.array([1.]), ["BTC"], {"BTC": 0.0125},
                                  0.01, 4, "atr_static", 3)
        self.assertEqual(info[:4], (1, 2, "atr_stop", "open"))
        self.assertEqual(legs[0][4], 94.)
        self.assertLess(legs[0][13], 0)
        self.assertAlmostEqual(path[-1], legs[0][11] - legs[0][12] + legs[0][13] + legs[0][14])

    def test_trailing_threshold_uses_confirmed_peak(self):
        close = np.array([[102.], [104.], [101.], [100.]])
        opening = np.array([[100.], [102.], [104.], [100.]])
        info, _, _ = basket((opening, np.maximum(opening, close), np.minimum(opening, close),
                             close, np.zeros_like(close)), 0, np.array([0]), np.array([1.]), ["BTC"], {"BTC": 0.0125},
                            0.01, 4, "atr_trail", 4)
        self.assertEqual(info[:4], (2, 3, "atr_trail", "open"))
        self.assertAlmostEqual(info[-1], info[5] - 0.01)

    def test_adverse_wick_cannot_liquidate_after_pending_open_exit(self):
        o = np.full((3, 1), 100.)
        c = np.array([[100.], [104.], [100.]])
        h = np.array([[100.], [104.], [220.]])
        info, legs, _ = basket((o, h, o, c, np.zeros_like(o)), 0, np.array([0]), np.array([-1.]), ["BTC"],
                               {"BTC": 0.0125}, 0.01, 4, "atr_static", 3)
        self.assertEqual(info[:4], (1, 2, "atr_stop", "open"))
        self.assertFalse(legs[0][-1])

    def test_selector_rejects_large_but_inconsistent_peak(self):
        def window(return_):
            return np.full(8, return_), np.array([1 + return_]), 0

        peak = stability([window(0.40), window(-0.01)])
        steady = stability([window(0.04), window(0.05)])
        thin = stability([window(0.02), window(0.30)])
        self.assertFalse(peak["eligible"])
        self.assertEqual(choose(["peak", "steady", "thin"], locals()), ("steady", 2))
        self.assertEqual(len(grid()), 360)
