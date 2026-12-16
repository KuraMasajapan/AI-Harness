import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from backtest import Params, load_market, signal_for, simulate


class FundingCrashSmokeTest(unittest.TestCase):
    def synthetic_market(self):
        rows = []
        base = pd.Timestamp("2026-01-01", tz="UTC")
        price = 100.0
        for i in range(120):
            if i == 80:
                price *= 0.84
            elif i > 80:
                price *= 1.005
            rows.append({
                "timestamp": base + pd.Timedelta(hours=i),
                "t": int((base + pd.Timedelta(hours=i)).timestamp() * 1000),
                "s": "TEST", "i": "1h", "o": price, "h": price * 1.01, "l": price * 0.99,
                "c": price, "v": 1000 if i != 80 else 3000, "n": 10,
                "cost_rate": -0.0002 if i == 82 else 0.00001,
                "fundingRate": -0.0002 if i == 81 else 0.00001,
                "premium": 0.0,
            })
        df = pd.DataFrame(rows)
        close = df["c"]
        volume = df["v"]
        df["ret24"] = close.pct_change(24)
        df["dd48"] = close / close.rolling(48, min_periods=10).max() - 1
        df["vol_z"] = (volume - volume.rolling(72, min_periods=24).mean()) / volume.rolling(72, min_periods=24).std()
        from backtest import rsi
        df["rsi14"] = rsi(close)
        df["fund_abs"] = df["fundingRate"].abs()
        df["funding_z"] = 0.0
        return {"TEST": df.dropna().reset_index(drop=True)}

    def test_signal_closed_candle_shape(self):
        market = self.synthetic_market()
        df = market["TEST"]
        self.assertIn("fundingRate", df.columns)
        sig = signal_for(df.iloc[-1], Params())
        self.assertTrue(sig is None or sig[0] in (-1, 1))

    def test_simulator_produces_audit_fields(self):
        result = simulate(self.synthetic_market(), Params(crash_dd=-0.08, crash_vol_z=0.0, crash_rsi=50), initial_equity=100)
        self.assertGreater(result["final_equity"], 0)
        self.assertIn("equity_curve", result)
        self.assertIn("trade_log", result)

    def test_live_api_smoke_subprocess(self):
        with tempfile.TemporaryDirectory() as tmp:
            audit = Path(tmp) / "events.csv"
            proc = subprocess.run(
                [sys.executable, str(ROOT / "paper_trade.py"), "--smoke-test", "--audit", str(audit)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                timeout=60,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("smoke ok", proc.stdout)
            self.assertIn("smoke_test", audit.read_text())


if __name__ == "__main__":
    unittest.main()
