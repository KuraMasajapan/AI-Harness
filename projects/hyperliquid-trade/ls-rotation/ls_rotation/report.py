"""Generate a compact honest research report from backtest outputs."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def generate_report(out_dir: str | Path) -> Path:
    out = Path(out_dir)
    results = json.loads((out / "walkforward_results.json").read_text(encoding="utf-8"))
    continuous = json.loads((out / "continuous_reference_metrics.json").read_text(encoding="utf-8"))
    benchmark_path = out / "benchmark_metrics.json"
    benchmarks = json.loads(benchmark_path.read_text(encoding="utf-8")) if benchmark_path.exists() else {}
    curves = pd.read_csv(out / "walkforward_oos_equity.csv", parse_dates=["timestamp"])

    # Fold test segments each start at $100 by construction. Chain their relative
    # performance to visualize what compounding the frozen OOS decisions would do.
    scale = 100.0
    chained_parts = []
    for fold in sorted(curves["fold"].unique()):
        part = curves[curves["fold"] == fold].sort_values("timestamp").copy()
        part["chained_equity"] = part["equity"] / part["equity"].iloc[0] * scale
        scale = float(part["chained_equity"].iloc[-1])
        chained_parts.append(part)
    chained = pd.concat(chained_parts, ignore_index=True)

    plt.figure(figsize=(10, 5))
    plt.plot(chained["timestamp"], chained["chained_equity"], linewidth=1.8)
    plt.axhline(100, color="gray", linewidth=0.8, alpha=0.6)
    plt.title("Walk-forward OOS chained equity ($100 start)")
    plt.xlabel("UTC time")
    plt.ylabel("USDC equity")
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(out / "walkforward_oos_equity.png", dpi=150)
    plt.close()

    agg = results["aggregate"]
    verdict = (
        "Primary verdict: **not yet acceptable for live trading**. "
        f"The fold-compounded OOS result is {agg['compounded_fold_return']:.2%}, "
        f"the worst fold returned {agg['worst_fold_return']:.2%}, and the worst fold drawdown was "
        f"{agg['worst_fold_max_drawdown']:.2%} with {agg['total_liquidations']:.0f} liquidations. "
        "Even where the headline return is positive, the risk-adjusted outcome is too unstable for real capital."
    )
    lines = [
        "# Walk-forward OOS results",
        "",
        verdict,
        "",
        "## Aggregate",
        "",
        "| Metric | Value |",
        "| --- | ---: |",
    ]
    for label, key, fmt in [
        ("OOS folds", "folds", "{:.0f}"),
        ("Mean fold return", "mean_fold_return", "{:.2%}"),
        ("Compounded fold return", "compounded_fold_return", "{:.2%}"),
        ("Mean fold Sharpe", "mean_fold_sharpe", "{:.2f}"),
        ("Worst fold return", "worst_fold_return", "{:.2%}"),
        ("Worst fold max drawdown", "worst_fold_max_drawdown", "{:.2%}"),
        ("OOS liquidations", "total_liquidations", "{:.0f}"),
    ]:
        lines.append(f"| {label} | {fmt.format(agg[key])} |")
    lines.extend(["", "## Fold detail", "", "| Fold | Test window | Parameters | OOS return | Max DD | Sharpe | Liquidations | Fees | Net funding paid |", "| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |"])
    for f in results["folds"]:
        p = f["params"]
        m = f["oos_metrics"]
        params = f"{p['lookback_hours']}h lookback / {p['rebalance_hours']}h rebalance / {p['legs']} legs / {p['gross_leverage']}x gross / {p['position_leverage']}x isolated"
        lines.append(
            f"| {f['fold']} | {f['train_end'][:10]} → {f['test_end'][:10]} | {params} | {m['total_return']:.2%} | {m['max_drawdown']:.2%} | {m['sharpe']:.2f} | {m['liquidations']:.0f} | ${m['fees_paid']:.2f} | ${m['net_funding_paid']:.2f} |"
        )
    if benchmarks:
        lines.extend(["", "## Same-span bear-market context", "", "| Benchmark | Buy-and-hold return |", "| --- | ---: |"])
        labels = {
            "BTC_buy_hold_return": "BTC",
            "ETH_buy_hold_return": "ETH",
            "SOL_buy_hold_return": "SOL",
            "universe_mean_buy_hold_return": "Mean of universe assets",
        }
        for key, label in labels.items():
            if key in benchmarks:
                lines.append(f"| {label} | {benchmarks[key]:.2%} |")
        lines.append("")
        lines.append("The long/short result must be judged against this collapse: capital preservation relative to buy-and-hold is the point of the track, but the large absolute drawdown still fails the risk bar.")

    cm = continuous["metrics"]
    worst_fold = min(results["folds"], key=lambda x: x["oos_metrics"]["total_return"])
    max_train = max(f["train_metrics"]["total_return"] for f in results["folds"])
    positive_folds = sum(1 for f in results["folds"] if f["oos_metrics"]["total_return"] > 0)
    lines.extend(
        [
            "",
            "## Continuous secondary reference",
            "",
            "This run uses the most frequently selected parameter set continuously across the whole OOS span. It is useful diagnostics, but it is **not** the primary walk-forward result.",
            "",
            f"- Return: {cm['total_return']:.2%} (${cm['start_equity']:.2f} → ${cm['final_equity']:.2f})",
            f"- Annualized return: {cm['annualized_return']:.2%}; Sharpe: {cm['sharpe']:.2f}",
            f"- Max drawdown: {cm['max_drawdown']:.2%}",
            f"- Fees paid: ${cm['fees_paid']:.2f}; net funding paid: ${cm['net_funding_paid']:.2f}; turnover: ${cm['turnover_notional']:.2f}",
            f"- Liquidations: {cm['liquidations']:.0f}",
            "",
            "## Honest interpretation",
            "",
            f"- {positive_folds} of {len(results['folds'])} folds were positive, but the worst fold lost {abs(worst_fold['oos_metrics']['total_return']):.2%} as the market deteriorated. That is exactly the regime this track was meant to survive.",
            "- Costs were not the main killer in the worst fold; adverse movement and liquidations appear to dominate. Fees still mattered: several dollars per $100 account per month is material.",
            f"- Positive training windows were extremely strong (up to {max_train:.2%} in a 90-day train), which is a warning sign of regime-dependent momentum and selection effects rather than evidence of a stable edge.",
            "- Universe selection uses today's liquid symbols, so even these poor results are optimistic because delisted or previously illiquid losers are underrepresented.",
            "- The model uses hourly candles, approximated maintenance margin, no order book, no latency, no downtime, and no exact liquidation auction mechanics.",
            "- Correct next step: paper-trade the frozen configuration and compare live fills/funding/liquidation behavior before any further optimization. Do not deploy real money on this evidence.",
            "",
            "![Walk-forward OOS chained equity](walkforward_oos_equity.png)",
        ]
    )
    path = out / "RESULTS.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path
