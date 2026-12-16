"""Small Hyperliquid public-info API client.

Only unauthenticated market-data endpoints are used. No wallet, key, or order
authority is required for research or paper trading.
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from typing import Any

API_URL = "https://api.hyperliquid.xyz/info"


class HyperliquidPublicClient:
    def __init__(self, url: str = API_URL, timeout: float = 30.0, pause: float = 0.06):
        self.url = url
        self.timeout = timeout
        self.pause = pause

    def post(self, payload: dict[str, Any]) -> Any:
        body = json.dumps(payload, separators=(",", ":")).encode()
        req = urllib.request.Request(
            self.url,
            data=body,
            headers={"Content-Type": "application/json", "User-Agent": "ai-harness-ls-rotation/0.1"},
        )
        last_error: Exception | None = None
        for attempt in range(8):
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    out = json.load(resp)
                time.sleep(self.pause)
                return out
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
                last_error = exc
                # Hyperliquid rate-limits bursts. Back off patiently; public-data
                # reproducibility is more important than scraping speed.
                time.sleep(min(20.0, 1.0 * (2**attempt)))
        raise RuntimeError(f"Hyperliquid info request failed after retries: {payload!r}") from last_error

    def meta_and_asset_contexts(self) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
        meta, contexts = self.post({"type": "metaAndAssetCtxs"})
        return meta["universe"], contexts

    def candles(self, coin: str, start_ms: int, end_ms: int, interval: str = "1h") -> list[dict[str, Any]]:
        """Fetch all candles in inclusive time range, chunking around the 5000-row cap."""
        interval_ms = {"15m": 900_000, "1h": 3_600_000, "4h": 14_400_000, "1d": 86_400_000}[interval]
        rows: list[dict[str, Any]] = []
        cursor = start_ms
        # 4500 bars leaves headroom for exchange-side boundary behavior.
        span = 4500 * interval_ms
        while cursor <= end_ms:
            chunk_end = min(end_ms, cursor + span - 1)
            batch = self.post(
                {
                    "type": "candleSnapshot",
                    "req": {"coin": coin, "interval": interval, "startTime": cursor, "endTime": chunk_end},
                }
            )
            if not batch:
                break
            rows.extend(batch)
            last_t = max(int(x["t"]) for x in batch)
            next_cursor = last_t + interval_ms
            if next_cursor <= cursor:
                raise RuntimeError(f"candle pagination did not advance for {coin}")
            cursor = next_cursor
        # Deduplicate overlapping chunk boundaries while preserving time order.
        dedup = {int(row["t"]): row for row in rows}
        return [dedup[k] for k in sorted(dedup)]

    def funding_history(self, coin: str, start_ms: int, end_ms: int) -> list[dict[str, Any]]:
        """Fetch funding rows, paginating the endpoint's 500-row cap."""
        rows: list[dict[str, Any]] = []
        cursor = start_ms
        while cursor <= end_ms:
            batch = self.post({"type": "fundingHistory", "coin": coin, "startTime": cursor, "endTime": end_ms})
            if not batch:
                break
            rows.extend(batch)
            last_time = max(int(x["time"]) for x in batch)
            next_cursor = last_time + 1
            if len(batch) < 500 or next_cursor <= cursor:
                break
            cursor = next_cursor
        dedup = {int(row["time"]): row for row in rows}
        return [dedup[k] for k in sorted(dedup)]
