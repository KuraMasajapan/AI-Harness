"""Minimal Hyperliquid public API client (stdlib only).

Endpoints used:
- POST https://api.hyperliquid.xyz/info           (clearinghouseState, userFills, vaultDetails, allMids)
- GET  https://stats-data.hyperliquid.xyz/Mainnet/leaderboard
- GET  https://stats-data.hyperliquid.xyz/Mainnet/vaults
"""
import json
import time
import urllib.request
import urllib.error

INFO_URL = "https://api.hyperliquid.xyz/info"
LEADERBOARD_URL = "https://stats-data.hyperliquid.xyz/Mainnet/leaderboard"
VAULTS_URL = "https://stats-data.hyperliquid.xyz/Mainnet/vaults"


def _post(body, retries=3, timeout=30):
    data = json.dumps(body).encode()
    for attempt in range(retries):
        try:
            req = urllib.request.Request(INFO_URL, data=data, headers={"Content-Type": "application/json"})
            return json.load(urllib.request.urlopen(req, timeout=timeout))
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError):
            if attempt == retries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def _get(url, retries=3, timeout=40):
    for attempt in range(retries):
        try:
            return json.load(urllib.request.urlopen(url, timeout=timeout))
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError):
            if attempt == retries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def leaderboard():
    return _get(LEADERBOARD_URL)["leaderboardRows"]


def vaults():
    return _get(VAULTS_URL)


def clearinghouse_state(user):
    return _post({"type": "clearinghouseState", "user": user})


def user_fills(user):
    return _post({"type": "userFills", "user": user})


def vault_details(vault_address):
    return _post({"type": "vaultDetails", "vaultAddress": vault_address})


def all_mids():
    return _post({"type": "allMids"})


def perf_map(row):
    """leaderboard row -> {window: {pnl, roi, vlm}}"""
    return {w: p for w, p in row.get("windowPerformances", [])}
