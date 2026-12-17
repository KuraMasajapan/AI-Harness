import json
import unittest

import numpy as np
import pandas as pd

from round4.data import BAR, align_asset
from round4.execution import order
from round4.inference import ensemble_weights, uncertainty
from round4.run import verify_times
from sim.data import HOUR, ROOT
from sim.engine import SLIP


class Round4Test(unittest.TestCase):
    def test_partial_listing_bar_is_trimmed_not_filled(self):
        bars = pd.DataFrame({"t": np.arange(3)*BAR})
        funding = pd.DataFrame({"t": np.arange(2, 12)*HOUR})
        b, f, trim = align_asset(bars, funding)
        self.assertEqual(trim["excluded_initial_bars"], 1)
        self.assertEqual(trim["bars_missing_funding"], 1)
        np.testing.assert_array_equal(b.t, [BAR, 2*BAR])
        np.testing.assert_array_equal(f.t, np.arange(4, 12)*HOUR)

    def test_charged_interior_funding_only_while_exposed(self):
        p = np.full((3, 1), 100.)
        opening_events = np.array([[0.001], [0.002], [0.003]])
        inside_events = np.array([[0.004], [0.005], [0.006]])
        market = (p, p, p, p, opening_events, inside_events)
        args = (market, 0, np.array([0]), np.array([1.]), ["BTC"], {"BTC": 0.0125}, 0.1)
        reason, legs, _ = order(*args, 1, 3)
        self.assertEqual(reason[:4], (0, 1, "time_stop", "open"))
        self.assertAlmostEqual(legs[0][13], -(0.004+0.002)/(1+SLIP["BTC"]))
        reason, legs, _ = order(*args, 4, 2)
        self.assertEqual(reason[:4], (1, 1, "window_end", "close"))
        self.assertAlmostEqual(legs[0][13], -(0.004+0.002+0.005)/(1+SLIP["BTC"]))

    def test_future_candle_wick_does_not_override_open_exit(self):
        o = np.full((3, 1), 100.)
        h = np.array([[100.], [108.], [210.]])
        c = np.array([[100.], [108.], [150.]])
        info, legs, _ = order((o, h, o, c, o*0, o*0), 0, np.array([0]), np.array([-1.]), ["BTC"],
                              {"BTC": 0.0125}, 0.02, 6, 3)
        self.assertEqual(info[:4], (1, 2, "atr_stop", "open"))
        self.assertFalse(legs[0][-1])

    def test_ensemble_allocations_are_long_only_clipped_and_risk_differentiated(self):
        paths = [[np.array([1., 1.005, 1.0, 1.005])], [np.array([1., 1.01, 1., 1.01])]]
        risk_parity, forecast = ensemble_weights(paths, "equal_risk")
        self.assertAlmostEqual(risk_parity.sum(), 1)
        self.assertAlmostEqual(risk_parity[0]*forecast[0], risk_parity[1]*forecast[1])
        vol_weighted, _ = ensemble_weights(paths, "vol_weighted")
        self.assertAlmostEqual(vol_weighted[0], 0.75)
        np.testing.assert_array_equal(ensemble_weights([[np.ones(4)], paths[1]], "equal_risk")[0], [0.5, 0.5])

    def test_fold_cluster_inference_uses_exact_sign_permutation(self):
        nav = np.linspace(1, 1.01, 252)
        result = uncertainty([(np.array([0.01, 0.02]), nav, 0)]*4, 1014)
        self.assertAlmostEqual(result["expectancy_ci_low"], 0.015)
        self.assertAlmostEqual(result["expectancy_ci_high"], 0.015)
        self.assertEqual(result["fold_permutation_p"], 1/16)
        self.assertEqual(result["weekly_samples"], 24)
        self.assertGreaterEqual(result["deflated_sharpe_probability"], 0)
        self.assertLessEqual(result["deflated_sharpe_probability"], 1)

    def test_round4_emitted_baskets_and_fold_weights_respect_time(self):
        folder = ROOT/"round4/logs"
        protocol = json.loads((ROOT/"logs/protocol.json").read_text())
        holdout = protocol["holdout_start_ms"]
        timestamps = np.array([holdout-7*HOUR, holdout-3*HOUR])
        verify_times(timestamps, holdout, 0, 1, 0, 0, 0)
        with self.assertRaises(ValueError):
            verify_times(timestamps, holdout, 0, 2, 0, 0, 1)
        trades = pd.read_csv(folder/"trades.csv.gz")
        self.assertGreater(len(trades), 0)
        self.assertEqual(int((trades.exit_bar_ms + BAR > holdout).sum()), 0)
        weights = pd.read_csv(folder/"ensemble_weights.csv")
        np.testing.assert_array_equal(weights.training_last_window+1, weights.window)
        windows = pd.read_csv(folder/"windows.csv")
        self.assertGreaterEqual(windows.test_window.sum(), 10)
        self.assertEqual(windows.loc[windows.test_window, "venue"].unique().tolist(), ["Hyperliquid"])
