"""Paper-arena runner.

Modes:
  python3 run_arena.py --once            one tick, then exit (CI / cron)
  python3 run_arena.py                   continuous loop, tick every --interval seconds
  python3 run_arena.py --smoke-ticks 3   smoke mode: 3 quick ticks back to back

State lives in --state-dir (default projects/paper-arena/state):
  state.json       book positions/cash per strategy
  trades.csv       append-only trade ledger
  LEADERBOARD.md   live markdown leaderboard
"""
import argparse
import csv
import json
import os
import sys
import time
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import quotes as Q
from engine import Book
from strategies import STRATEGIES

CAPITAL = 100.0


def load_state(state_dir):
    path = os.path.join(state_dir, "state.json")
    if not os.path.exists(path):
        return {}
    with open(path) as f:
        raw = json.load(f)
    books = {}
    for name, d in raw.items():
        b = Book.from_dict(d)
        if "_pcs_open" in d:
            b._pcs_open = d["_pcs_open"]
        books[name] = b
    return books


def save_state(state_dir, books):
    os.makedirs(state_dir, exist_ok=True)
    out = {}
    for name, b in books.items():
        d = b.to_dict()
        if getattr(b, "_pcs_open", None):
            d["_pcs_open"] = b._pcs_open
        out[name] = d
    with open(os.path.join(state_dir, "state.json"), "w") as f:
        json.dump(out, f, indent=1)


def append_trades(state_dir, rows):
    if not rows:
        return
    path = os.path.join(state_dir, "trades.csv")
    new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["ts", "strategy", "action", "coin",
                                          "side", "qty", "px", "fee", "note"])
        if new:
            w.writeheader()
        for r in rows:
            w.writerow(r)


def write_leaderboard(state_dir, books, ctx, history):
    rows = []
    for name, b in books.items():
        eq = b.equity(ctx["prices"])
        rows.append((name, eq, eq - CAPITAL, len(b.positions),
                     b.fees, b.funding_paid, b.liquidations))
    rows.sort(key=lambda r: r[2], reverse=True)
    # sparkline-less history: track equity per strategy in history list
    lines = ["# Paper Arena Leaderboard", "",
             f"Last tick: {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(ctx['now']))} "
             f"· tick #{len(history)} · bankroll $100/strategy", "",
             "| # | Strategy | Equity | P&L | Open pos | Fees | Funding net | Liqs |",
             "|---|---|---|---|---|---|---|---|"]
    for i, (name, eq, pnl, npos, fees, fund, liqs) in enumerate(rows, 1):
        lines.append(f"| {i} | {name} | ${eq:.2f} | {pnl:+.2f} | {npos} | "
                     f"${fees:.2f} | ${-fund:+.2f} | {liqs} |")
    lines += ["",
              "## Market snapshot",
              "",
              "| Coin | Mark | Funding/hr |",
              "|---|---|---|"]
    for c in sorted(ctx["prices"])[:12]:
        lines.append(f"| {c} | {ctx['prices'][c]:,.4f} | {ctx['funding'].get(c, 0)*100:+.3f}% |")
    if ctx.get("cb"):
        lines += ["", "## Coinbase spot", ""]
        for p, q in ctx["cb"].items():
            lines.append(f"- {p}: {q['price']:,.2f} (bid {q['bid']:,.2f} / ask {q['ask']:,.2f})")
    if ctx.get("errors"):
        lines += ["", "## Feed errors this tick", ""]
        lines += [f"- {e}" for e in ctx["errors"]]
    lines += ["", "_Paper trading only. Hyperliquid perp marks/funding, "
                   "Coinbase spot, Deribit option quotes. Taker fees + slippage "
                   "+ hourly funding + isolated liquidation modeled._"]
    with open(os.path.join(state_dir, "LEADERBOARD.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    return rows


def tick(state_dir, fetch_options=False):
    now = int(time.time())
    q = Q.fetch_all_quotes()
    books = load_state(state_dir)
    for name in STRATEGIES:
        if name not in books:
            books[name] = Book(name, CAPITAL)

    prices = {c: d["mark"] for c, d in q["hl"].items()}
    funding = {c: d["funding"] for c, d in q["hl"].items()}
    ctx = {"now": now, "prices": prices, "funding": funding,
           "c1h": q.get("candles_1h", {}), "c4h": q.get("candles_4h", {}),
           "cb": q.get("cb", {}), "deribit": q.get("deribit", {}),
           "errors": q.get("errors", []), "deribit_puts": []}
    if fetch_options or "put_credit_spread" in books:
        # cheap guard: fetch chain only when BTC had a recent drop or a spread is open
        pcs_book = books.get("put_credit_spread")
        need = getattr(pcs_book, "_pcs_open", None) is not None
        if not need:
            cs = ctx["c1h"].get("BTC") or []
            if len(cs) >= 25:
                cl = [c["c"] for c in cs]
                need = cl[-1] / cl[-24] - 1 < -0.05
        if need:
            try:
                ctx["deribit_puts"] = Q.deribit_put_chain("BTC")
            except Exception as e:
                ctx["errors"].append(f"deribit_puts: {e}")

    all_trades = []
    errors = []
    for name, strat in STRATEGIES.items():
        b = books[name]
        try:
            b.apply_funding(funding, prices, now)
            b.check_liquidations(prices, ts=now)
            strat(b, ctx)
        except Exception:
            errors.append(f"{name}: {traceback.format_exc(limit=2)}")
        all_trades.extend(b.flush_trades())

    # history: append one line of equity summary
    hist_path = os.path.join(state_dir, "history.json")
    history = []
    if os.path.exists(hist_path):
        try:
            history = json.load(open(hist_path))
        except Exception:
            history = []
    eqsnap = {n: round(b.equity(prices), 2) for n, b in books.items()}
    history.append({"ts": now, "equity": eqsnap})
    os.makedirs(state_dir, exist_ok=True)
    json.dump(history[-3000:], open(hist_path, "w"))

    append_trades(state_dir, all_trades)
    rows = write_leaderboard(state_dir, books, ctx, history)
    save_state(state_dir, books)
    return rows, all_trades, errors, ctx


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--interval", type=int, default=900, help="seconds between ticks (default 15m)")
    ap.add_argument("--state-dir", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "state"))
    ap.add_argument("--smoke-ticks", type=int, default=0)
    args = ap.parse_args()

    if args.smoke_ticks:
        for i in range(args.smoke_ticks):
            rows, trades, errors, ctx = tick(args.state_dir)
            print(f"--- smoke tick {i+1}: {len(trades)} trades")
            for t in trades[:10]:
                print("  ", t)
            if errors:
                print("errors:", errors)
        rows, *_ = rows, None
        print_leaderboard(rows)
        return

    if args.once:
        rows, trades, errors, ctx = tick(args.state_dir)
        print(f"tick done: {len(trades)} trades")
        for e in errors:
            print("STRATEGY ERROR:", e)
        print_leaderboard(rows)
        return

    print(f"continuous arena, tick every {args.interval}s, state in {args.state_dir}")
    while True:
        try:
            rows, trades, errors, ctx = tick(args.state_dir)
            print(f"{time.strftime('%H:%M:%S')} tick: {len(trades)} trades, "
                  f"leader {rows[0][0]} at ${rows[0][1]:.2f}")
        except Exception:
            traceback.print_exc()
        time.sleep(args.interval)


def print_leaderboard(rows):
    print("\nLEADERBOARD")
    for i, (name, eq, pnl, npos, fees, fund, liqs) in enumerate(rows, 1):
        print(f"{i:2d}. {name:24s} ${eq:8.2f} ({pnl:+.2f}) pos={npos} fees=${fees:.2f}")


if __name__ == "__main__":
    main()
