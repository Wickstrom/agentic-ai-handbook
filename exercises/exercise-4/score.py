#!/usr/bin/env python3
"""Summarise a results CSV from the Exercise 4 mini benchmark.

Usage:
    python score.py results.csv
    python score.py results.csv --k 2

Expected columns: trial,task,model,success,seconds,tokens,cost_usd,notes
`success` accepts 1/0, true/false, yes/no, pass/fail.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

TRUE_VALUES = {"1", "true", "yes", "y", "pass"}
FALSE_VALUES = {"0", "false", "no", "n", "fail"}


def parse_success(value: str) -> bool:
    text = (value or "").strip().lower()
    if text in TRUE_VALUES:
        return True
    if text in FALSE_VALUES:
        return False
    raise ValueError(f"cannot parse success value: {value!r}")


def parse_float(value: str) -> float:
    text = (value or "").strip()
    if not text:
        return 0.0
    try:
        return float(text)
    except ValueError:
        return 0.0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument(
        "--k",
        type=int,
        default=None,
        help="trials per task to include (default: fewest runs for any task)",
    )
    args = parser.parse_args()

    if not args.results.exists():
        print(f"error: {args.results} not found", file=sys.stderr)
        return 2

    with args.results.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    if not rows:
        print("error: results CSV is empty", file=sys.stderr)
        return 2

    by_model: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_model[(row.get("model") or "unknown").strip()].append(row)

    for model, model_rows in by_model.items():
        by_task: dict[str, list[dict]] = defaultdict(list)
        for row in model_rows:
            task = (row.get("task") or "").strip()
            if task:
                by_task[task].append(row)

        if not by_task:
            print(f"model: {model} — no rows with a task")
            continue

        trial_counts = [len(task_rows) for task_rows in by_task.values()]
        k = args.k if args.k is not None else min(trial_counts)
        if k < 1:
            print(f"error: invalid k={k} for model {model}", file=sys.stderr)
            return 2

        print(f"\nmodel: {model}  (k={k} trials per task)")
        print(f"{'task':<14} {'runs':>4} {'succ':>4} {'pass@1':>7} {'pass^k':>7}")
        print("-" * 44)

        included_runs = 0
        included_success = 0
        all_success_tasks = 0
        for task in sorted(by_task):
            task_rows = sorted(
                by_task[task], key=lambda r: parse_float(r.get("trial", "0"))
            )[:k]
            if len(task_rows) < k:
                print(
                    f"error: task {task} has only {len(task_rows)} runs, need {k}",
                    file=sys.stderr,
                )
                return 2
            successes = sum(parse_success(r.get("success", "")) for r in task_rows)
            pass_at_k = successes / k
            pass_pow_k = 1.0 if successes == k else 0.0
            included_runs += k
            included_success += successes
            all_success_tasks += int(successes == k)
            print(
                f"{task:<14} {k:>4} {successes:>4} {pass_at_k:>7.2f} {pass_pow_k:>7.2f}"
            )

        pass_at_1 = included_success / included_runs
        pass_pow_k_overall = all_success_tasks / len(by_task)
        total_seconds = sum(parse_float(r.get("seconds", "")) for r in model_rows)
        total_tokens = sum(parse_float(r.get("tokens", "")) for r in model_rows)
        total_cost = sum(parse_float(r.get("cost_usd", "")) for r in model_rows)
        n_runs = len(model_rows)

        print("-" * 44)
        print(f"overall pass@1: {pass_at_1:.2f}")
        print(f"overall pass^{k}: {pass_pow_k_overall:.2f}")
        if n_runs:
            print(f"mean seconds per run: {total_seconds / n_runs:.1f}")
            print(f"mean tokens per run: {total_tokens / n_runs:.0f}")
            print(f"total cost (USD): {total_cost:.4f}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
