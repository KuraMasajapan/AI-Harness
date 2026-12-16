"""Discover and rank Hyperliquid leaderboard traders and vaults.

Example: python discover.py --limit 25 --out data/candidates.json
Ranking intentionally requires both month and all-time performance and penalizes
large short-window losses; this is a filter, not investment advice.
"""
import argparse
import json
import os
import statistics
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(__file__))
from hl_api import leaderboard, vaults, perf_map


def score(row):
    p = perf_map(row)
    month = p.get("month", {})
    week = p.get("week", {})
    all_time = p.get("allTime", {})
    roi_m = float(month.get("roi", 0))
    roi_w = float(week.get("roi", 0))
    roi_a = float(all_time.get("roi", 0))
    # Public leaderboard has no full return series, so do not invent Sharpe.
    # This score favors persistence and penalizes a weak recent window.
    consistency = min(roi_m, roi_w, roi_a)
    score_value = 0.5 * roi_m + 0.3 * roi_a + 0.2 * roi_w
    return score_value, consistency


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--out", default="data/candidates.json")
    args = ap.parse_args()
    rows = leaderboard()
    ranked = []
    for row in rows:
        p = perf_map(row)
        if not all(k in p for k in ("week", "month", "allTime")):
            continue
        s, consistency = score(row)
        # Avoid one-shot high ROI: require a positive month and all-time return.
        if float(p["month"].get("roi", 0)) <= 0 or float(p["allTime"].get("roi", 0)) <= 0:
            continue
        ranked.append({
            "address": row["ethAddress"],
            "account_value": float(row.get("accountValue", 0)),
            "score": round(s, 8),
            "consistency": round(consistency, 8),
            "windows": p,
        })
    ranked.sort(key=lambda x: (x["score"], x["consistency"]), reverse=True)
    result = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": "Hyperliquid public leaderboard",
        "limitations": [
            "Leaderboard exposes window aggregates, not daily return series; Sharpe/Sortino and max drawdown are not fabricated.",
            "A 30d/90d track record is approximated by month/allTime windows where available.",
            "Validate current positions immediately before copying; past performance is not predictive.",
        ],
        "candidates": ranked[: args.limit],
    }
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w") as f:
        json.dump(result, f, indent=2)
    print(f"wrote {len(result['candidates'])} candidates to {args.out}")
    for i, c in enumerate(result["candidates"][:10], 1):
        print(i, c["address"], f"score={c['score']:.4f}", f"month={c['windows']['month']['roi']}")


if __name__ == "__main__":
    main()
