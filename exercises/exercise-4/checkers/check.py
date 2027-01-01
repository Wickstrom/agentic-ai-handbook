#!/usr/bin/env python3
"""Deterministic checks for the Exercise 4 mini benchmark.

Usage:
    python3 checkers/check.py runs/trial-1
    python3 checkers/check.py runs/trial-1 01-bugfix

A trial directory contains one subdirectory per task: 01-bugfix, 02-extract,
03-data. The checkers live outside the agent's working directory on purpose.
"""

from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import sys
from pathlib import Path

TASKS = ("01-bugfix", "02-extract", "03-data")


def check_bugfix(task_dir: Path) -> list[str]:
    errors: list[str] = []
    module_path = task_dir / "inventory.py"
    if not module_path.exists():
        return [f"missing {module_path}"]

    spec = importlib.util.spec_from_file_location(
        "candidate_inventory", module_path
    )
    if spec is None or spec.loader is None:
        return [f"could not load {module_path}"]
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except Exception as exc:  # noqa: BLE001 - report any import failure
        return [f"import failed: {exc!r}"]

    low_stock = getattr(module, "low_stock", None)
    if not callable(low_stock):
        return ["low_stock is not callable"]

    cases = [
        (
            "boundary and public case",
            [
                {"name": "pen", "quantity": 2},
                {"name": "paper", "quantity": 1},
                {"name": "ink", "quantity": 5},
            ],
            2,
            ["paper", "pen"],
        ),
        (
            "ties sorted by name",
            [
                {"name": "stapler", "quantity": 2},
                {"name": "eraser", "quantity": 2},
                {"name": "glue", "quantity": 1},
            ],
            2,
            ["glue", "eraser", "stapler"],
        ),
        ("empty input", [], 5, []),
        (
            "nothing at or below threshold",
            [{"name": "desk", "quantity": 9}],
            3,
            [],
        ),
        (
            "zero quantity is included",
            [{"name": "tape", "quantity": 0}],
            0,
            ["tape"],
        ),
    ]

    for label, items, threshold, expected in cases:
        original = copy.deepcopy(items)
        try:
            result = low_stock(items, threshold)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{label}: raised {exc!r}")
            continue
        if items != original:
            errors.append(f"{label}: input list was modified")
        if result != expected:
            errors.append(f"{label}: expected {expected!r}, got {result!r}")

    return errors


def check_extract(task_dir: Path) -> list[str]:
    path = task_dir / "deadlines.json"
    if not path.exists():
        return [f"missing {path}"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return [f"invalid JSON: {exc!r}"]

    expected = [
        {"id": "proposal", "date": "2027-03-19"},
        {"id": "peer_review", "date": "2027-04-02"},
        {"id": "final_report", "date": "2027-04-30"},
    ]
    if data != expected:
        return [f"expected {expected!r}, got {data!r}"]
    return []


def check_data(task_dir: Path) -> list[str]:
    path = task_dir / "summary.json"
    if not path.exists():
        return [f"missing {path}"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return [f"invalid JSON: {exc!r}"]

    errors: list[str] = []
    if not isinstance(data, dict):
        return [f"expected a JSON object, got {type(data).__name__}"]

    total = data.get("total_net_usd")
    if not isinstance(total, (int, float)) or abs(total - 400.0) > 0.01:
        errors.append(f"total_net_usd: expected 400.0, got {total!r}")

    expected_regions = {"North": 220.0, "South": 0.0, "West": 180.0}
    regions = data.get("by_region")
    if not isinstance(regions, dict):
        errors.append(f"by_region: expected an object, got {regions!r}")
    else:
        if set(regions) != set(expected_regions):
            errors.append(
                f"by_region keys: expected {sorted(expected_regions)}, got {sorted(regions)}"
            )
        for region, expected_value in expected_regions.items():
            value = regions.get(region)
            if not isinstance(value, (int, float)) or abs(value - expected_value) > 0.01:
                errors.append(
                    f"by_region[{region!r}]: expected {expected_value}, got {value!r}"
                )
    return errors


CHECKERS = {
    "01-bugfix": check_bugfix,
    "02-extract": check_extract,
    "03-data": check_data,
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trial_dir", type=Path)
    parser.add_argument("task", nargs="?", choices=TASKS)
    args = parser.parse_args()

    if not args.trial_dir.is_dir():
        print(f"error: {args.trial_dir} is not a directory", file=sys.stderr)
        return 2

    tasks = [args.task] if args.task else list(TASKS)
    failed = False
    for task in tasks:
        task_dir = args.trial_dir / task
        if not task_dir.is_dir():
            print(f"FAIL {task}: missing directory {task_dir}")
            failed = True
            continue
        errors = CHECKERS[task](task_dir)
        if errors:
            failed = True
            print(f"FAIL {task}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"PASS {task}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
