"""Plot the stitched out-of-sample equity curve produced by backtest.py."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

out = Path("results")
equity = pd.read_csv(out / "oos_equity.csv", parse_dates=["timestamp"])
fig, ax = plt.subplots(figsize=(11, 5.5))
ax.plot(equity["timestamp"], equity["equity"], linewidth=1.8, color="#1464a0")
ax.axhline(100, color="#777", linewidth=1, linestyle="--", alpha=0.7)
ax.set_title("Hyperliquid funding/crash-bounce stitched OOS paper equity")
ax.set_ylabel("Equity (USDC, compounded across folds)")
ax.set_xlabel("UTC time")
ax.grid(alpha=0.25)
fig.tight_layout()
fig.savefig(out / "oos_equity.png", dpi=160)
print(out / "oos_equity.png")
