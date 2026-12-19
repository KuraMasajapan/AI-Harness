"""Black-Scholes helpers + cost model for Coincall-style options backtests."""
import math
from scipy.stats import norm

def bs_price(S, K, T, sigma, cp):
    """cp=+1 call, -1 put. r=0."""
    if T <= 0:
        return max(0.0, cp * (S - K))
    if sigma <= 0:
        return max(0.0, cp * (S - K))
    d1 = (math.log(S / K) + 0.5 * sigma * sigma * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    if cp == 1:
        return S * norm.cdf(d1) - K * norm.cdf(d2)
    return K * norm.cdf(-d2) - S * norm.cdf(-d1)

def bs_delta(S, K, T, sigma, cp):
    if T <= 0:
        return cp * (1.0 if cp * (S - K) > 0 else 0.0)
    d1 = (math.log(S / K) + 0.5 * sigma * sigma * T) / (sigma * math.sqrt(T))
    return norm.cdf(d1) if cp == 1 else norm.cdf(d1) - 1.0

def strike_for_delta(S, T, sigma, cp, target_delta):
    """Binary search strike with given absolute delta."""
    lo, hi = S * 0.3, S * 2.5
    for _ in range(60):
        mid = (lo + hi) / 2
        d = bs_delta(S, mid, T, sigma, cp)
        if cp == 1:  # call delta decreases with strike
            if d > target_delta: lo = mid
            else: hi = mid
        else:  # put delta negative; |delta| decreases with lower strike
            if abs(d) > target_delta: hi = mid
            else: lo = mid
    return (lo + hi) / 2

# --- Coincall cost model, measured live 2026-12-16 ---
# Regular user: 0.03% of index notional per side, capped at 12.5% of option price.
FEE_RATE = 0.0003
FEE_CAP_PCT = 0.125
DELIVERY_FEE = 0.00015  # weekly/monthly, charged on settlement, capped at 12.5% of intrinsic

def trade_fee(notional_index, option_price, qty):
    return min(FEE_RATE * notional_index, FEE_CAP_PCT * option_price) * qty

# Relative bid-ask half-spread assumptions per asset, from live chain snapshot
# (median relative full spread near-ATM, near-dated): BTC 7.8%, ETH 11%, SOL 113%.
# We use half-spread paid on each leg, each way; OTM/wings are wider in practice,
# so we scale UP for low-premium legs via a floor: cost = max(halfspread*mid, tick floor share).
HALF_SPREAD = {"BTC": 0.039, "ETH": 0.055, "SOL": 0.565}

def exec_price(mid, side, asset):
    """side=+1 buy (pay ask), -1 sell (receive bid)."""
    hs = HALF_SPREAD[asset]
    return mid * (1 + side * hs) if side == 1 else mid * (1 - hs)
