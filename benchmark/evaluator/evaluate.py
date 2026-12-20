#!/usr/bin/env python3
"""Run evaluator commands against a candidate worktree and write a result record.

The hidden test command is supplied by the evaluator operator, never by the agent.
"""
from __future__ import annotations
import argparse, json, subprocess, time
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--task", required=True)
    parser.add_argument("--command", required=True, help="trusted evaluator command")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--arm", required=True)
    parser.add_argument("--rep", type=int, required=True)
    parser.add_argument("--tokens", type=int, default=None)
    args = parser.parse_args()

    started = time.monotonic()
    proc = subprocess.run(args.command, cwd=args.candidate, shell=True, text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    record = {
        "version": 1,
        "task": args.task,
        "arm": args.arm,
        "rep": args.rep,
        "candidate": str(args.candidate.resolve()),
        "passed": proc.returncode == 0,
        "exit_code": proc.returncode,
        "wall_seconds": round(time.monotonic() - started, 3),
        "tokens_total": args.tokens,
        "output": proc.stdout[-20000:]
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({k: record[k] for k in ("task", "arm", "rep", "passed", "wall_seconds", "tokens_total")}))
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
