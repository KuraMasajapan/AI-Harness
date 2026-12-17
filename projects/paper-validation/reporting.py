from collections import Counter, defaultdict
import csv
from datetime import datetime, timezone
import json
from random import Random
from statistics import mean

from config import BAR, DAY, INITIAL_EQUITY, PRIMARY, STRATEGIES, group
from manifest import atomic_write, write_json


def week(stamp):
    year, number, _ = datetime.fromtimestamp(stamp / 1000, timezone.utc).isocalendar()
    return f"{year}-W{number:02}"


def closed_metrics(trades):
    net = [trade["net_pnl"] for trade in trades]
    win = sum(x > 0 for x in net)
    loss = sum(x < 0 for x in net)
    return dict(closed=len(net), win=win, loss=loss, draw=len(net) - win - loss,
                win_rate=win / (win + loss) if win + loss else None,
                avg_trade_pnl=mean(net) if net else None, closed_net_pnl=sum(net))


def interval(rows, statistic):
    if len(rows) < 2:
        return None
    random = Random(0)
    samples = [statistic(random.choices(rows, k=len(rows))) for _ in range(2000)]
    samples = sorted(x for x in samples if x is not None)
    return None if not samples else [samples[int((len(samples) - 1) * q)] for q in (0.025, 0.975)]


def expectancy(weeks):
    count = sum(x["closed"] for x in weeks)
    return sum(x["closed_net_pnl"] for x in weeks) / count if count else None


def _has_prefix(item, key):
    return item["sleeve"] == key or item["sleeve"].startswith(key + "/")


def costs(fills, funding):
    return dict(fees=sum(x["fee"] for x in fills), funding=sum(x["amount"] for x in funding),
                spread=sum(x["spread_cost"] for x in fills),
                slippage=sum(x["depth_slippage"] for x in fills),
                buy_fills=sum(x["side"] == 1 for x in fills), sell_fills=sum(x["side"] == -1 for x in fills))


def drawdown(marks, opening):
    peak = opening
    worst = 0.0
    for nav in marks:
        peak = max(peak, nav)
        if peak > 0:
            worst = max(worst, (peak - nav) / peak * 100)
    return worst


def mark_week(stamp, start):
    return week(stamp - 1 if stamp > start else stamp)


def reasons(decisions, gaps):
    skips = Counter(x["reason"] for x in decisions if x["action"] in ("skip", "exit_deferred"))
    return dict(skips=dict(skips), data_gaps=dict(Counter(x["kind"] for x in gaps)),
                book_missing_or_stale=skips["book_missing_or_stale"])


def summarize(manifest, state):
    summary = {k: manifest[k] for k in ("run_id", "mode", "real_money_verdict", "start_ms")}
    summary.update(end_ms=state["end_ms"], complete=state["complete"], extended=state["extended"],
                   data_gaps=len(state["data_gaps"]), observed_bars=state["observed_bars"])
    summary["verification_gate"] = (
        "eligible_for_operator_review" if manifest["mode"] == "verify" and state["complete"]
        and state["observed_bars"] == DAY // BAR + 1 and not state["data_gaps"]
        and all(state["sleeves"][f"{ledger}/BTC-HOLD/BTC/0"]["position"]
                for ledger in ("A", "B"))
        else "not_eligible" if manifest["mode"] == "verify" else "not_applicable")
    summary["conditions"] = {}
    weekly = []
    for ledger in ("A", "B"):
        navs = defaultdict(lambda: defaultdict(list))
        for row in state["equity"]:
            for strategy in STRATEGIES:
                navs[mark_week(row["stamp_ms"], manifest["start_ms"])][strategy].append(
                    row["equity"][f"{ledger}/{strategy}"])
        totals = defaultdict(dict)
        opening = dict.fromkeys(STRATEGIES, INITIAL_EQUITY)
        for label, values in sorted(navs.items()):
            for strategy, marks in values.items():
                totals[label][strategy] = marks[-1] - opening[strategy]
                opening[strategy] = marks[-1]
        for strategy in STRATEGIES:
            key = f"{ledger}/{strategy}"
            assets = {item[0] for item in STRATEGIES[strategy]}
            trades = [x for x in state["trades"] if _has_prefix(x, key) and not x["forced"]]
            forced = [x for x in state["trades"] if _has_prefix(x, key) and x["forced"]]
            fills = [x for x in state["fills"] if _has_prefix(x, key)]
            funding = [x for x in state["funding"] if _has_prefix(x, key)]
            decisions = [x for x in state["decisions"] if _has_prefix(x, key)]
            gaps = [x for x in state["data_gaps"] if x["asset"] in assets
                    and ("sleeve" not in x or _has_prefix(x, key))]
            nav = state["equity"][-1]["equity"][key] if state["equity"] else INITIAL_EQUITY
            cost = costs(fills, funding)
            result = dict(
                **closed_metrics(trades), ledger=ledger, strategy=strategy, group=group(strategy),
                forced_closes=len(forced), forced_net_pnl=sum(x["net_pnl"] for x in forced),
                open_positions=sum(bool(x["position"]) for k, x in state["sleeves"].items()
                                   if k.startswith(key + "/")),
                ending_equity=nav, equity_change_pct=(nav / INITIAL_EQUITY - 1) * 100,
                max_drawdown_pct=drawdown((x["equity"][key] for x in state["equity"]), INITIAL_EQUITY),
                stress_pnl=nav - INITIAL_EQUITY - cost["slippage"],
                closed_stress_pnl=sum(x["stress_pnl"] for x in trades),
                **cost, **reasons(decisions, gaps),
                long=closed_metrics([x for x in trades if x["side"] == 1]),
                short=closed_metrics([x for x in trades if x["side"] == -1]))
            condition_weeks = []
            opening_nav = INITIAL_EQUITY
            for label, values in sorted(totals.items()):
                delta = values[strategy]
                week_trades = [x for x in trades if week(x["exit"]["fill_ms"]) == label]
                week_cost = costs([x for x in fills if week(x["fill_ms"]) == label],
                                  [x for x in funding if mark_week(x["hour_ms"], manifest["start_ms"]) == label])
                week_reasons = reasons([x for x in decisions if week(x["bar_ms"]) == label],
                                       [x for x in gaps if mark_week(x["stamp_ms"], manifest["start_ms"]) == label])
                condition_weeks.append(dict(
                    week=label, ledger=ledger, strategy=strategy, group=group(strategy), nav_change=delta,
                    equity_change_pct=delta / opening_nav * 100 if opening_nav > 0 else None,
                    max_drawdown_pct=drawdown(navs[label][strategy], opening_nav),
                    stress_pnl=delta - week_cost["slippage"],
                    vs_cash=delta - values["CASH"], vs_btc_hold=delta - values["BTC-HOLD"],
                    **closed_metrics(week_trades), **week_cost, **week_reasons,
                    long=closed_metrics([x for x in week_trades if x["side"] == 1]),
                    short=closed_metrics([x for x in week_trades if x["side"] == -1])))
                opening_nav = navs[label][strategy][-1]
            result["weekly_95pct_ci"] = dict(
                avg_trade_pnl=interval(condition_weeks, expectancy),
                mean_vs_cash=interval(condition_weeks, lambda rows: mean(x["vs_cash"] for x in rows)),
                mean_vs_btc_hold=interval(condition_weeks, lambda rows: mean(x["vs_btc_hold"] for x in rows)),
            )
            summary["conditions"][key] = result
            weekly.extend(condition_weeks)
    if manifest["mode"] == "main":
        summary["collection_status"] = (
            "collecting" if not state["complete"] else "insufficient_closes"
            if any(summary["conditions"][f"{l}/{s}"]["closed"] < 100
                   for l in ("A", "B") for s in PRIMARY) else "ready_for_review")
    return summary, weekly


def csv_file(path, rows, fields):
    def write(stream):
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    atomic_write(path, write)


def write_reports(directory, manifest, state):
    summary, weekly = summarize(manifest, state)

    def decisions(stream):
        for row in state["decisions"]:
            stream.write(json.dumps(row, allow_nan=False) + "\n")

    atomic_write(directory / "decisions.jsonl", decisions)
    fill_fields = ("sleeve", "bar_ms", "kind", "reason", "side", "quantity", "price", "mid",
                   "book_ms", "fill_ms", "delay_ms", "spread_bps", "slippage_bps", "depth_slippage_bps",
                   "spread_cost", "depth_slippage", "fee")
    csv_file(directory / "fills.csv", state["fills"], fill_fields)
    trade_fields = ("sleeve", "ledger", "strategy", "asset", "side", "entry_ms", "exit_ms", "gross_pnl",
                    "net_pnl", "fees", "funding", "spread", "slippage", "stress_pnl", "forced")
    trades = [{**{k: v for k, v in x.items() if k not in ("entry", "exit")},
               "entry_ms": x["entry"]["fill_ms"], "exit_ms": x["exit"]["fill_ms"]} for x in state["trades"]]
    csv_file(directory / "trades.csv", trades, trade_fields)
    csv_file(directory / "funding.csv", state["funding"],
             ("sleeve", "asset", "hour_ms", "rate", "mark", "amount", "entry_ms"))
    csv_file(directory / "data_gaps.csv", state["data_gaps"], ("asset", "stamp_ms", "kind", "sleeve"))
    csv_file(directory / "weekly_summary.csv",
             [{k: json.dumps(v) if isinstance(v, dict) else v for k, v in row.items()} for row in weekly],
             ("week", "ledger", "strategy", "group", "nav_change", "equity_change_pct",
              "max_drawdown_pct", "stress_pnl", "vs_cash", "vs_btc_hold", *closed_metrics([]),
              *costs([], []), *reasons([], []), "long", "short"))
    write_json(directory / "summary.json", summary)

    def markdown(stream):
        stream.write(f"# {manifest['run_id']} — {manifest['mode']}\n\n")
        stream.write(f"Complete: {summary['complete']}. Real-money verdict: **NO-GO**.\n\n")
        if manifest["mode"] == "verify":
            stream.write(f"Verification: {summary['verification_gate']}; not included in main scores.\n\n")
        else:
            stream.write(f"Collection: {summary['collection_status']}.\n\n")
        for kind in ("primary", "exploratory", "comparison", "control"):
            stream.write(f"## {kind.title()}\n\n")
            stream.write("| Ledger | Strategy | Closed | W/L/D | Net win rate | Avg. trade ($) "
                         "| NAV change | Max DD | Fees | Funding | Slippage | Stress ($) | Open |\n")
            stream.write("|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|\n")
            for r in summary["conditions"].values():
                if r["group"] != kind:
                    continue
                rate = "N/A" if r["win_rate"] is None else f"{r['win_rate']:.1%}"
                avg = "N/A" if r["avg_trade_pnl"] is None else f"{r['avg_trade_pnl']:.4f}"
                stream.write(f"| {r['ledger']} | {r['strategy']} | {r['closed']} | "
                             f"{r['win']}/{r['loss']}/{r['draw']} | {rate} | {avg} | "
                             f"{r['equity_change_pct']:.2f}% | {r['max_drawdown_pct']:.2f}% | "
                             f"{r['fees']:.4f} | {r['funding']:.4f} | {r['slippage']:.4f} | "
                             f"{r['stress_pnl']:.4f} | {r['open_positions']} |\n")
            stream.write("\n")
        stream.write("See summary.json for direction, spreads, skips, data gaps, and whole-week intervals; "
                     "weekly_summary.csv for paired UTC-week comparisons. No forced closes.\n")
    atomic_write(directory / "summary.md", markdown)
