import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import NamedTemporaryFile

from config import (ASSETS, BAR, BOOK_CAPS, DAY, DELAY, FEE, FRESHNESS,
                    INITIAL_EQUITY, MIN_ORDER, PRIMARY, STRATEGIES, WARMUP, group)
from market_data import INFO


FUNDING_GRACE = 120_000
PROJECT = Path(__file__).resolve().parent


def identity():
    def git(*args):
        return subprocess.check_output(["git", "-C", str(PROJECT), *args], text=True).strip()
    return git("rev-parse", "HEAD"), bool(git("status", "--porcelain", "--", "."))


def run_directory(root, run_id):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}", run_id):
        raise ValueError("invalid run ID")
    path = (root / "paper-validation" / run_id).resolve()
    if {"paper-arena", "paper-arena-state"} & set(path.parts):
        raise ValueError("Paper Arena directories must not be used")
    return path


def preregister(run_id, mode, start, size_decimals, commit, dirty, verified=None):
    if start % BAR or (mode == "main" and start % DAY):
        raise ValueError("start must align to UTC 4h (verification) or midnight (main)")
    return {
        "schema": 1, "run_id": run_id, "mode": mode, "start_ms": start,
        "target_end_ms": start + (DAY if mode == "verify" else 90 * DAY),
        "maximum_end_ms": start + (DAY if mode == "verify" else 180 * DAY),
        "code_commit": commit, "uncommitted_project_changes": dirty, "verification": verified,
        "real_money_verdict": "NO-GO",
        "strategies": {
            k: {"sleeves": [list(s) for s in v], "group": group(k)} for k, v in STRATEGIES.items()
        },
        "signals": {"bar_ms": BAR, "regime_time_utc": "00:00", "warmup_bars": WARMUP,
                    "assets": list(ASSETS), "momentum_bars_per_day": 6, "cash_band": 0.01,
                    "strong_entry_band": 0.02, "annual_vol_bars": 120, "vol_target": 0.20,
                    "trail_of_entry_gross": 0.08, "book_entry_caps_bps": BOOK_CAPS,
                    "book_entry_cap_reference": "execution price vs best quote, in bps of mid"},
        "market": {"public_info_url": INFO, "data_types": ["meta", "candleSnapshot",
                   "fundingHistory", "l2Book"], "delay_ms": DELAY, "max_book_age_ms": FRESHNESS,
                   "entry_wait_after_delay_ms": FRESHNESS, "poll_seconds": 1,
                   "funding_publication_grace_ms": FUNDING_GRACE,
                   "funding_mark_proxy": "closed hourly candle at settlement"},
        "ledgers": {"A": {"initial_usd": INITIAL_EQUITY, "fractional": True},
                    "B": {"initial_usd": INITIAL_EQUITY, "min_notional_usd": MIN_ORDER,
                          "rounding": "down", "size_decimals": size_decimals,
                          "entry_fee_headroom": True, "min_notional_applies_to_entries": True}},
        "scoring": {
            "taker_rate_per_side": FEE, "stress": "double depth slippage on same fills; unchanged spread",
            "drawdown": "closed 4h candle marks; retain last known mark and flag data gaps",
            "win_rate": "wins / (wins + losses); null if zero denominator; exact-zero draw",
            "terminal": "mark open positions to the last closed 4h candle, no forced close",
            "weekly": "UTC ISO weeks, paired NAV changes vs CASH and BTC-HOLD; whole-week bootstrap",
            "primary": list(PRIMARY), "target_closes_per_primary_per_ledger": 100,
            "verify_scores_excluded": True, "historical_reserve_excluded": True,
        },
    }


def atomic_write(path, write):
    with NamedTemporaryFile(mode="w", encoding="utf-8", newline="", dir=path.parent,
                            delete=False) as stream:
        temporary = Path(stream.name)
        try:
            write(stream)
            stream.flush()
            os.fsync(stream.fileno())
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)


def write_json(path, value):
    atomic_write(path, lambda stream: json.dump(value, stream, ensure_ascii=False,
                                                allow_nan=False, sort_keys=True, indent=2))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))
