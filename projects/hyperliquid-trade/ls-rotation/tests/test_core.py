import math
import unittest

import numpy as np
import pandas as pd

from ls_rotation.backtest import StrategyParams, liquidation_price, target_quantities


class CoreModelTests(unittest.TestCase):
    def test_long_liquidation_price_is_below_entry(self):
        # 5x isolated leverage, 20% initial margin, 10% maintenance approximation.
        lp = liquidation_price(entry=100.0, qty=1.0, margin=20.0, maintenance_rate=0.10)
        self.assertTrue(math.isfinite(lp))
        self.assertLess(lp, 100.0)
        self.assertAlmostEqual(lp, 88.8888888888, places=6)

    def test_short_liquidation_price_is_above_entry(self):
        lp = liquidation_price(entry=100.0, qty=-1.0, margin=20.0, maintenance_rate=0.10)
        self.assertTrue(math.isfinite(lp))
        self.assertGreater(lp, 100.0)
        self.assertAlmostEqual(lp, 109.0909090909, places=6)

    def test_margin_budget_scales_dollar_neutral_targets(self):
        idx = pd.date_range("2026-01-01", periods=730, freq="h", tz="UTC")
        coins = ["A", "B", "C", "D", "E", "F"]
        base = np.full((730, 6), 100.0)
        # Distinct positive log-price displacement by coin creates a stable ranking.
        displacement = np.linspace(-0.30, 0.30, 6)
        trend = np.arange(730, dtype=float)[:, None] / 729.0
        logp = pd.DataFrame(np.log(base) + displacement * trend, index=idx, columns=coins)
        features = {
            "logp": logp,
            "vol": pd.DataFrame(0.8, index=idx, columns=coins),
            "liquidity": pd.DataFrame(100_000.0, index=idx, columns=coins),
        }
        params = StrategyParams(lookback_hours=720, legs=2, gross_leverage=4.0, position_leverage=5.0)
        qty = target_quantities(
            729,
            np.full(6, 100.0),
            features,
            params,
            equity=100.0,
            max_leverage=np.array([3.0, 3.0, 5.0, 5.0, 10.0, 10.0]),
        )
        notionals = qty * 100.0
        self.assertAlmostEqual(float(notionals.sum()), 0.0, places=8)
        used_margin = float(np.sum(np.abs(notionals) / np.minimum(np.array([3, 3, 5, 5, 10, 10]), 5.0)))
        self.assertLessEqual(used_margin, 80.000001)
        self.assertGreater(np.max(np.abs(notionals)), 0.0)


if __name__ == "__main__":
    unittest.main()
