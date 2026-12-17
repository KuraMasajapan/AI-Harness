import json
import unittest

import numpy as np
import pandas as pd

from round3.data import DEST, load
from round3.run import checked_trade, experiment, select
from round3.signals import candidates, carry_weights, pair_weights
from sim.data import HOUR, ROOT


class Round3Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.holdout = json.loads((ROOT / "logs/protocol.json").read_text())["holdout_start_ms"]
        _, cls.markets = load(ROOT / "data", DEST, cls.holdout)
        cls.configs, cls.ablation, cls.refs = experiment()

    def test_ablation_changes_exactly_one_config_factor(self):
        keys = ("hours", "exit_rule", "funding", "leverage")
        baseline = self.configs[self.ablation["baseline"]]
        for factor, key in zip(("timeframe", "exit_rule", "funding_gate", "leverage"), keys):
            treatment = self.configs[self.ablation[factor]]
            self.assertEqual([k for k in baseline if k != "config_id" and baseline[k] != treatment[k]], [key])

    def test_rank_only_ablation_keeps_eligibility_constant(self):
        rows = {
            "steady": dict(eligible=True, worst_expectancy=0.003, wilson_win_lb=0.4),
            "more_wins": dict(eligible=True, worst_expectancy=0.001, wilson_win_lb=0.5),
            "excluded": dict(eligible=False, worst_expectancy=0.1, wilson_win_lb=0.9),
        }
        for row in rows.values():
            row.update(trades=25, **{"return": 0.04}, expectancy=0.002, worst_return=0.01,
                       penalized_return=0.01, max_dd=0.05)
        self.assertEqual(select("stability", rows, rows), ("steady", 2))
        self.assertEqual(select("wilson_shared_gate", rows, rows), ("more_wins", 2))
        self.assertEqual(select("round1", rows, rows), (None, 0))

    def test_dataset_and_emitted_trades_stop_before_holdout(self):
        for name, market in self.markets.items():
            for frame in market.values():
                self.assertEqual(frame.shape, (4200, 8 if name == "core8" else 12))
                self.assertEqual(frame.index[-1] + HOUR, self.holdout)
        t = np.array([self.holdout - HOUR, self.holdout])
        checked_trade(t, self.holdout, 0, 1, 0, 0, 0)
        with self.assertRaises(ValueError):
            checked_trade(t, self.holdout, 0, 2, 0, 0, 1)
        audit = pd.read_csv(ROOT / "round3/logs/trades.csv.gz", usecols=["entry_ms", "exit_bar_ms"])
        self.assertGreater(len(audit), 0)
        self.assertEqual(int((audit >= self.holdout).any(axis=1).sum()), 0)

    def test_round2_baselines_reproduced(self):
        r2 = pd.read_csv(ROOT / "round2/logs/fixed_oos.csv").set_index("config_id")
        r3 = pd.read_csv(ROOT / "round3/logs/fixed_oos.csv").set_index("config_id")
        for name, match in [("R2 spread pair", "spread_pair/4/btc_trend/atr_trail/fixed/nonpaying"),
                            ("R2 relative L/S fixed", "relative_ls/12/btc_lowvol/atr_trail/fixed/ignore")]:
            keys = ["trades", "win_rate", "expectancy", "return", "max_dd", "positive_windows"]
            np.testing.assert_allclose(r2.loc[match, keys].to_numpy(dtype=float),
                                       r3.loc[self.refs[name], keys].to_numpy(dtype=float), atol=1e-13)

    def test_pair_breadth_has_disjoint_gross_equal_legs(self):
        weights, pairs = pair_weights(np.array([2.5, 2.4, -2.3]), [(0,1), (0,2), (2,3)], 3, 4, 1.75)
        self.assertEqual(len(pairs), 2)
        np.testing.assert_allclose(weights, [-0.25, 0.25, 0.25, -0.25])

    def test_carry_hedges_match_the_requested_neutrality(self):
        beta = np.array([0.5, 1.2])
        w = carry_weights(0, 1, beta, "btc_beta", 2)
        self.assertAlmostEqual(w @ beta, 0)
        self.assertAlmostEqual(np.abs(w).sum(), 1)
        self.assertAlmostEqual(carry_weights(0, 1, beta, "equal_dollar", 2).sum(), 0)

    def test_capitulation_signals_have_all_four_observed_gates(self):
        cfg = next(c for c in self.configs.values() if c["family"] == "capitulation" and c["trigger"] == "moderate")
        signals = candidates(self.markets[cfg["universe"]], cfg)
        self.assertGreater(len(signals), 0)
        for *_, fields in signals:
            for key, bound, function in [("crash_return", -0.03, self.assertLessEqual),
                                         ("drawdown_6", -0.06, self.assertLessEqual),
                                         ("relative_volume", 1.5, self.assertGreaterEqual),
                                         ("tr_to_prior_atr", 1.5, self.assertGreaterEqual)]:
                for value in fields[key].values():
                    function(value, bound)
