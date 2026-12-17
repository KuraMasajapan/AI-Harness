"""Cluster bootstrap, exact fold sign permutation, and approximate deflated Sharpe."""

from statistics import NormalDist

import numpy as np


def path_returns(path):
    nav = np.r_[1.0, path]
    return np.divide(nav[1:], nav[:-1], out=np.ones_like(nav[1:]), where=nav[:-1] > 0)-1


def ensemble_weights(paths, mode):
    volatility = np.array([
        np.std(np.concatenate([path_returns(within_fold) for within_fold in history]), ddof=1)
        for history in paths
    ])
    if not np.isfinite(volatility).all() or (volatility <= 1e-12).any():
        return np.array([0.5, 0.5]), volatility
    power = 1 if mode == "equal_risk" else 2
    inverse = volatility ** (-power)
    share = np.clip(inverse[0] / inverse.sum(), 0.25, 0.75)
    return np.array([share, 1-share]), volatility


def weekly_returns(paths):
    # 42-day windows: six nonoverlapping weeks per fold. Reset at window boundaries.
    result = []
    for nav in paths:
        ending = np.r_[1.0, nav[41::42]]
        result.extend(np.divide(ending[1:], ending[:-1], out=np.ones_like(ending[1:]), where=ending[:-1] > 0)-1)
    return np.array(result)


def dsr(weekly, trials):
    if len(weekly) < 4 or weekly.std(ddof=1) <= 1e-12:
        return np.nan, np.nan, np.nan
    normal = NormalDist()
    sr = weekly.mean() / weekly.std(ddof=1)
    standardized = (weekly-weekly.mean()) / weekly.std()
    skew = np.mean(standardized**3)
    kurt = np.mean(standardized**4)
    gamma = 0.5772156649015329
    benchmark = ((1-gamma)*normal.inv_cdf(1-1/trials)
                 + gamma*normal.inv_cdf(1-1/(trials*np.e))) / np.sqrt(len(weekly)-1)
    denom = max(1e-12, 1-skew*sr+(kurt-1)/4*sr**2)
    return sr*np.sqrt(52), benchmark*np.sqrt(52), normal.cdf((sr-benchmark)*np.sqrt((len(weekly)-1)/denom))


def uncertainty(windows, trials):
    n = len(windows)
    if not 1 <= n <= 20:
        raise ValueError("Exact permutation is limited to 1–20 folds.")
    totals = np.array([returns.sum() for returns, _, _ in windows])
    counts = np.array([len(returns) for returns, _, _ in windows])
    fold_returns = np.array([nav[-1]-1 for _, nav, _ in windows])
    selected = np.random.default_rng(20261217).integers(0, n, (10_000, n))
    active = counts[selected].sum(axis=1)
    boot = totals[selected].sum(axis=1)[active > 0] / active[active > 0]
    lo, hi = np.quantile(boot, (0.025, 0.975)) if len(boot) else (np.nan, np.nan)
    # Construct the full signed sum distribution without a large sign matrix.
    permuted = np.zeros(1)
    for observed in fold_returns:
        permuted = np.r_[permuted-observed, permuted+observed]
    p = np.mean(permuted >= fold_returns.sum()-1e-12)
    weekly = weekly_returns(nav for _, nav, _ in windows)
    sr, target, deflated = dsr(weekly, trials)
    return dict(expectancy_ci_low=lo, expectancy_ci_high=hi, fold_permutation_p=p, weekly_samples=len(weekly),
                annualized_sharpe=sr, deflated_benchmark_sharpe=target, deflated_sharpe_probability=deflated,
                trials_in_deflation=trials)
