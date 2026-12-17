import argparse
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import sys
import time

from config import BAR, DAY
from engine import Engine
from manifest import PROJECT, identity, preregister, read_json, run_directory, write_json
from market_data import PublicMarket
from reporting import summarize, write_reports
from runner import Runner, preflight


def clock():
    return time.time_ns() // 1_000_000


def start_ms(value, now, interval):
    if value is None:
        return (now // interval + 1) * interval
    start = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if start.tzinfo is None:
        raise ValueError("--start must include a UTC offset")
    return int(start.timestamp() * 1000)


def accepted_verification(root, run_id, commit, start):
    path = run_directory(root, run_id)
    manifest = read_json(path / "manifest.json")
    state = read_json(path / "state.json")
    summary, _ = summarize(manifest, state)
    if (manifest["mode"] != "verify" or manifest["uncommitted_project_changes"] or
            manifest["code_commit"] != commit or state["end_ms"] > start or
            summary["verification_gate"] != "eligible_for_operator_review"):
        raise ValueError("main trial needs a completed, eligible 24h verification on the same clean commit")
    return {"run_id": run_id, "end_ms": state["end_ms"], "operator_accepted": True}


def open_run(args, directory, market):
    path = directory / "manifest.json"
    commit, dirty = identity()
    if path.exists():
        manifest = read_json(path)
        if (args.mode == "verify" and manifest["mode"] != "verify" or
                args.start is not None or args.verified_run_id is not None):
            raise ValueError("existing run manifest cannot be overridden")
        if manifest["code_commit"] != commit or manifest["uncommitted_project_changes"] != dirty:
            raise ValueError("checked-out code does not match the run manifest")
        state_path = directory / "state.json"
        return Engine(manifest, read_json(state_path) if state_path.exists() else None)
    mode = "main" if args.verified_run_id else "verify"
    if args.mode == "verify" and mode != "verify":
        raise ValueError("use --mode live with --verified-run-id for a main trial")
    if dirty and mode == "main":
        raise ValueError("main trial requires a clean committed project")
    now = clock()
    start = start_ms(args.start, now, DAY if mode == "main" else BAR)
    verified = accepted_verification(args.state_dir, args.verified_run_id, commit, start) if mode == "main" else None
    decimals = market.size_decimals()
    check = preflight(market, clock())
    print("Public data preflight:", json.dumps(check, sort_keys=True), flush=True)
    if start <= clock():
        raise ValueError("preregistration must complete before the start")
    manifest = preregister(args.run_id, mode, start, decimals, commit, dirty, verified)
    engine = Engine(manifest)
    write_json(path, manifest)
    write_json(directory / "state.json", engine.state)
    return engine


def main(argv=None):
    parser = argparse.ArgumentParser(description="Hyperliquid public-data paper validation")
    parser.add_argument("--mode", choices=("verify", "live"), required=True)
    parser.add_argument("--once", action="store_true")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--state-dir", type=Path, default=PROJECT / "runs")
    parser.add_argument("--start", help="future ISO-8601 start with timezone")
    parser.add_argument("--verified-run-id", help="accept this eligible verification for a new main trial")
    parser.add_argument("--report", action="store_true", help="write audit and report files at startup")
    args = parser.parse_args(argv)
    try:
        directory = run_directory(args.state_dir, args.run_id)
        directory.mkdir(parents=True, exist_ok=True)
        with (directory / "run.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            market = PublicMarket(clock)
            engine = open_run(args, directory, market)
            runner = Runner(directory, engine, market, clock)
            print(f"{engine.manifest['mode']} {args.run_id}; "
                  f"start={datetime.fromtimestamp(engine.manifest['start_ms'] / 1000, timezone.utc).isoformat()}; "
                  f"state={directory}; real money: NO-GO", flush=True)
            runner.tick()
            if args.report or engine.state["complete"]:
                write_reports(directory, engine.manifest, engine.state)
            if args.once:
                print(f"Public-data tick complete; observed_bars={engine.state['observed_bars']}", flush=True)
                return 0
            while not engine.state["complete"]:
                time.sleep(engine.manifest["market"]["poll_seconds"])
                runner.tick()
            write_reports(directory, engine.manifest, engine.state)
            return 0
    except (OSError, ValueError) as error:
        print(f"Paper validation stopped: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
