#!/usr/bin/env python3
"""Summarise a results CSV from the Exercise 4 mini benchmark.

Usage:
    python3 score.py results.csv --runs runs
    python3 score.py results.csv
    python3 score.py results.csv --k 2

With --runs, each `trial,task` row is graded by the deterministic checker in
`checkers/check.py` against `runs/trial-<trial>/<task>/`. The checker verdict
overrides the `success` column, so the headline metrics come from the tests,
not from self-assessment.

Expected columns: trial,task,model,success,seconds,tokens,cost_usd,notes
`success` accepts 1/0, true/false, yes/no, pass/fail. Missing tasks count as
failures.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

from checkers.check import CHECKERS, TASKS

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


def grade_row(row: dict[str, str], runs_dir: Path) -> tuple[bool | None, str]:
    """Grade one row from its run folder. Returns (success, message)."""
    trial = (row.get("trial") or "").strip()
    task = (row.get("task") or "").strip()
    if not trial:
        return None, "missing trial value"
    if task not in CHECKERS:
        return None, f"unknown task {task!r}"
    task_dir = runs_dir / f"trial-{trial}" / task
    if not task_dir.is_dir():
        return False, f"missing directory {task_dir}"
    errors = CHECKERS[task](task_dir)
    if errors:
        return False, "FAIL: " + "; ".join(errors)
    return True, "PASS"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument(
        "--runs",
        type=Path,
        default=None,
        help="grade each row with the checkers in runs/trial-<n>/<task>/",
    )
    parser.add_argument(
        "--k",
        type=int,
        default=None,
        help="number of trials used for pass^k (default: fewest runs for any present task)",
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

    if args.runs is not None:
        for row in rows:
            success, message = grade_row(row, args.runs)
            if success is None:
                print(
                    f"error: trial {row.get('trial')!r} task {row.get('task')!r}: {message}",
                    file=sys.stderr,
                )
                return 2
            row["success"] = "1" if success else "0"
            print(
                f"graded trial {row.get('trial')} {row.get('task')}: "
                f"{'PASS' if success else 'FAIL'}"
            )
            if not success:
                print(f"  {message}")

    # Validate success values before grouping, with row numbers for debugging.
    parsed_rows: list[dict] = []
    for row_number, row in enumerate(rows, start=2):
        task = (row.get("task") or "").strip()
        if task not in TASKS:
            print(f"error: row {row_number}: unknown task {task!r}", file=sys.stderr)
            return 2
        try:
            success = parse_success(row.get("success", ""))
        except ValueError as exc:
            print(f"error: row {row_number}: {exc}", file=sys.stderr)
            return 2
        parsed_rows.append({"row": row, "task": task, "success": success})

    by_model: dict[str, list[dict]] = defaultdict(list)
    for parsed in parsed_rows:
        model = (parsed["row"].get("model") or "unknown").strip()
        parsed["model"] = model
        by_model[model].append(parsed)

    for model, model_rows in by_model.items():
        by_task: dict[str, list[dict]] = defaultdict(list)
        for parsed in model_rows:
            by_task[parsed["task"]].append(parsed)

        present_tasks = [task for task in TASKS if by_task.get(task)]
        if not present_tasks:
            print(f"\nmodel: {model} — no rows for any expected task")
            continue
        k = args.k if args.k is not None else min(len(by_task[t]) for t in present_tasks)
        if k < 1:
            print(f"error: invalid k={k} for model {model}", file=sys.stderr)
            return 2

        print(f"\nmodel: {model}  (k={k} trials per task)")
        print(
            f"{'task':<14} {'runs':>4} {'succ':>4} {'pass@1':>7} {'pass^k':>7}"
        )
        print("-" * 44)

        total_successes = 0
        total_runs = 0
        all_success_tasks = 0
        for task in TASKS:
            task_rows = by_task.get(task, [])
            if not task_rows:
                total_runs += k  # missing task counts as k failures
                print(f"{task:<14} {'0':>4} {'0':>4} {'0.00':>7} {'0.00':>7}  missing")
                continue

            task_rows_sorted = sorted(
                task_rows,
                key=lambda item: parse_float(item["row"].get("trial", "0")),
            )
            successes_all = sum(item["success"] for item in task_rows_sorted)
            pass_at_1 = successes_all / len(task_rows_sorted)
            first_k = task_rows_sorted[:k]
            if len(first_k) < k:
                print(
                    f"error: task {task} has only {len(first_k)} runs, need {k}",
                    file=sys.stderr,
                )
                return 2
            pass_pow_k = 1.0 if all(item["success"] for item in first_k) else 0.0

            total_successes += successes_all
            total_runs += len(task_rows_sorted)
            all_success_tasks += int(pass_pow_k == 1.0)
            print(
                f"{task:<14} {len(task_rows_sorted):>4} {successes_all:>4} "
                f"{pass_at_1:>7.2f} {pass_pow_k:>7.2f}"
            )

        pass_at_1_overall = total_successes / total_runs if total_runs else 0.0
        pass_pow_k_overall = all_success_tasks / len(TASKS)
        total_seconds = sum(
            parse_float(item["row"].get("seconds", "")) for item in model_rows
        )
        total_tokens = sum(
            parse_float(item["row"].get("tokens", "")) for item in model_rows
        )
        total_cost = sum(
            parse_float(item["row"].get("cost_usd", "")) for item in model_rows
        )
        n_runs = len(model_rows)

        print("-" * 44)
        print(f"overall pass@1: {pass_at_1_overall:.2f}")
        print(f"overall pass^{k}: {pass_pow_k_overall:.2f}")
        if n_runs:
            print(f"mean seconds per run: {total_seconds / n_runs:.1f}")
            print(f"mean tokens per run: {total_tokens / n_runs:.0f}")
            print(f"total cost (USD): {total_cost:.4f}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
