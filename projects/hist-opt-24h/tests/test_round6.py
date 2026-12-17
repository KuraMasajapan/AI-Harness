import json
import subprocess
import unittest

import numpy as np
import pandas as pd

from round4.data import BAR
from round6.reserve import HOLD, INPUTS, PRE, RESULTS, verdict
from round6.trend import TrendFeatures
from sim.data import HOUR, ROOT, digest


class Round6Test(unittest.TestCase):
    def test_trend_ignores_unclosed_prices_and_requires_listing_history(self):
        close = pd.DataFrame({"BTC": np.linspace(100., 150., 200), "HYPE": np.r_[np.full(50, np.nan),
                             np.linspace(25., 80., 150)]})
        cfg = dict(asset="HYPE", days=7, cash_band=0.01, vol_target=0.20)
        before = TrendFeatures({"c": close})
        self.assertIsNone(before.trend(170, cfg)[0])
        first, report = before.trend(171, cfg)
        self.assertIsNotNone(first)
        close.loc[171:, "HYPE"] = 9999.
        _, changed = TrendFeatures({"c": close}).trend(171, cfg)
        self.assertEqual(report, changed)

    def test_no_earlier_execution_touches_reserved_hours(self):
        plan = json.loads(PRE.read_text())
        for sub, bar in (("logs", HOUR), ("round2/logs", HOUR), ("round3/logs", HOUR),
                         ("round4/logs", BAR), ("round5/logs", BAR), ("round6/logs", BAR)):
            with self.subTest(round=sub):
                times = pd.read_csv(ROOT/sub/"trades.csv.gz", usecols=["entry_ms", "exit_bar_ms"])
                self.assertTrue((times.entry_ms <= times.exit_bar_ms).all())
                self.assertEqual(int((times.exit_bar_ms+bar > plan["start_ms"]).sum()), 0)
        windows = pd.read_csv(ROOT/"round6/logs/config_windows.csv")
        self.assertEqual(windows.groupby("config_id").window.nunique().tolist(), [16]*8)

    def test_holdout_is_full_length_and_bound_to_committed_plan(self):
        plan = json.loads(PRE.read_text())
        protocol = json.loads((RESULTS/"protocol.json").read_text())
        self.assertEqual(protocol["preregistration_sha256"], digest(HOLD/"PREREGISTRATION.md"))
        self.assertEqual(protocol["config_sha256"], digest(PRE))
        self.assertEqual(protocol["input_manifest_sha256"], digest(INPUTS/"manifest.json"))
        sha = protocol["preregistration_commit"]
        for path in (PRE, HOLD/"PREREGISTRATION.md"):
            repo_rel = path.relative_to(ROOT.parents[1])
            committed = subprocess.check_output(["git", "-C", ROOT, "show", f"{sha}:{repo_rel}"])
            self.assertEqual(committed, path.read_bytes())
        bars = pd.read_csv(RESULTS/"bars.csv")
        span = bars.end_ms_exclusive-bars.start_ms
        self.assertEqual(bars.start_ms.iloc[0], plan["start_ms"])
        self.assertEqual(bars.end_ms_exclusive.iloc[-1], plan["end_ms_exclusive"])
        np.testing.assert_array_equal(bars.end_ms_exclusive.iloc[:-1], bars.start_ms.iloc[1:])
        self.assertEqual(span.sum(), 600*HOUR)
        self.assertEqual((span.iloc[0], span.iloc[-1]), (HOUR, 3*HOUR))
        trades = pd.read_csv(RESULTS/"trades.csv.gz")
        self.assertTrue(trades.entry_ms.isin(bars.start_ms).all())
        self.assertTrue(trades.exit_bar_ms.isin(bars.start_ms).all())
        self.assertTrue((trades.entry_ms <= trades.exit_bar_ms).all())

    def test_costs_and_allocations_reconcile_in_exploration_and_reserve(self):
        for source, scorefile, by in ((ROOT/"round6/logs", "config_windows.csv", ["config_id", "window"]),
                                      (RESULTS, "summary.csv", ["config_id"])):
            t = pd.read_csv(source/"trades.csv.gz")
            l = pd.read_csv(source/"legs.csv.gz")
            scores = pd.read_csv(source/scorefile).set_index(by)
            key = ["config_id", "window", "basket_id"]
            cols = ["gross_return", "slippage_return", "fee_return", "funding_return", "isolation_adjustment",
                    "net_return"]
            pd.testing.assert_frame_equal(t.set_index(key)[cols].sort_index(), l.groupby(key)[cols].sum(),
                                          atol=1e-12, rtol=0)
            np.testing.assert_allclose(t.gross_return-t.slippage_return-t.fee_return+t.funding_return+
                                       t.isolation_adjustment, t.net_return, atol=1e-12, rtol=0)
            pnl = t.groupby(by).pnl_over_fold_start_equity.sum()
            np.testing.assert_allclose(pnl.reindex(scores.index, fill_value=0), scores["return"], atol=1e-12, rtol=0)

    def test_go_requires_both_threshold_sets(self):
        plan = json.loads(PRE.read_text())
        oos = dict(return_=0.1, expectancy_ci_low=0.01, fold_permutation_p=0.01,
                   deflated_sharpe_probability=0.98)
        oos["return"] = oos.pop("return_")
        hold = {"return": 0.03, "max_dd": 0.03, "liquidations": 0, "trades": 5}
        self.assertEqual(verdict(hold, oos, 0.02, plan), (True, True))
        self.assertEqual(verdict(hold, dict(oos, fold_permutation_p=0.2), 0.02, plan), (False, True))
        self.assertEqual(verdict(hold, oos, 0.04, plan), (True, False))
