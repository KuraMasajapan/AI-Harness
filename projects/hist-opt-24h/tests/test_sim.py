import unittest

import numpy as np
import pandas as pd

from sim.data import HOUR, ROOT, load
from sim.engine import FEE, SLIP, Risk, simulate
from sim.run import eligible, stats, windows_for
from sim.strategies import build


class SimulationTest(unittest.TestCase):
    def simulate(self, rows, sides, risk=Risk(0.05, 0.04, 3, 2)):
        market = np.array(rows, dtype=float)
        return simulate(tuple(market[:, i:i+1] for i in range(5)), np.array(sides)[:, None],
                        ["BTC"], {"BTC": 0.0125}, risk, "both")

    def test_cost_and_funding_on_preexisting_sleeves_only(self):
        trades, path = self.simulate([(100, 101, 99, 100, 0.005), (100, 101, 99, 100, 0.002)],
                                     [1, 1])
        self.assertEqual(len(trades), 1)
        self.assertEqual(trades[0][1:5], (0, 1, 1, "window_end"))
        fill_in, fill_out = 100 * (1 + SLIP["BTC"]), 100 * (1 - SLIP["BTC"])
        expected = (fill_out - fill_in - (fill_in + fill_out) * FEE - 0.2) / fill_in
        self.assertAlmostEqual(trades[0][-1], expected)
        self.assertAlmostEqual(path[-1], 1 + 2 * expected)
        short, _ = self.simulate([(100, 101, 99, 100, 0.005), (100, 101, 99, 100, 0.002)], [-1, 0])
        self.assertGreater(short[0][-5], 0)

    def test_intrabar_stop_has_priority_over_target_and_far_liquidation(self):
        trades, _ = self.simulate([(100, 107, 50, 100, 0)], [1], Risk(0.05, 0.04, 3, 5))
        self.assertEqual(trades[0][4], "stop")
        self.assertAlmostEqual(trades[0][7], trades[0][6] * 0.96)

    def test_open_gap_can_liquidate_and_prevents_reentry(self):
        trades, path = self.simulate([(100, 105, 99, 100, 0), (70, 80, 63, 75, 0), (80, 82, 78, 80, 0)],
                                     [1, 0, 1], Risk(0.09, 0.04, 3, 5))
        self.assertEqual(len(trades), 1)
        self.assertEqual(trades[0][4], "liquidation_gap")
        self.assertAlmostEqual(trades[0][-1], -0.2)
        np.testing.assert_allclose(path[1:], 0)

    def test_short_stop_gap_fills_at_open_plus_slippage(self):
        trades, _ = self.simulate([(100, 101, 99, 100, 0), (109, 110, 102, 104, 0)], [-1, 0])
        self.assertEqual(trades[0][4], "stop_gap")
        self.assertAlmostEqual(trades[0][8], 109 * (1 + SLIP["BTC"]))

    def test_time_stop_and_direction_filter(self):
        market = np.repeat([[100., 101., 99., 100., 0.]], 4, axis=0)
        trades, _ = simulate(tuple(market[:, i:i+1] for i in range(5)), np.array([-1, 1, 1, 0])[:, None],
                             ["BTC"], {"BTC": 0.0125}, Risk(0.05, 0.04, 2, 2), "long")
        self.assertEqual(len(trades), 1)
        self.assertEqual(trades[0][1:5], (1, 2, 1, "time_stop"))

    def test_close_signal_for_next_open_only_and_no_future_influence(self):
        frame = pd.DataFrame({"BTC": [100.] * 50}, index=np.arange(50) * HOUR)
        m = {k: frame.copy() for k in "chl"}
        m["funding_known"] = frame * 0
        m["c"].iloc[35, 0] = 120
        base = build(m)[0]
        self.assertEqual(base.sides[35, 0], 0)
        self.assertEqual(base.sides[36, 0], 1)
        m["c"].iloc[40:, 0] = 200
        changed = build(m)[0]
        np.testing.assert_array_equal(base.sides[:41], changed.sides[:41])

    def test_snapshot_is_complete_and_released_funding_is_lagged(self):
        manifest, market = load(ROOT / "data")
        self.assertEqual(len(market["c"]), manifest["hours"])
        self.assertEqual(market["c"].index[-1] + HOUR, manifest["end_ms_exclusive"])
        pd.testing.assert_frame_equal(market["funding_known"], market["funding"].shift(1))

    def test_evaluation_reserves_final_block_and_uses_actual_losses(self):
        self.assertEqual(windows_for(4800, 600, 2, 600), 7)
        result = stats([(np.array([0.009, 0.009, -0.03]), np.array([0.94]), 0)])
        self.assertAlmostEqual(result["win_rate"], 2 / 3)
        self.assertAlmostEqual(result["expectancy"], -0.004)
        self.assertAlmostEqual(result["max_dd"], 0.06)
        self.assertFalse(eligible(result, 1))


if __name__ == "__main__":
    unittest.main()
