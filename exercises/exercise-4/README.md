# Exercise 4 — Evaluating agents

> **Draft:** these tasks, checkers, and the associated exercise are still being
> developed and may change before the session.

Files:

- `tasks/` — three small tasks (`01-bugfix`, `02-extract`, `03-data`)
- `checkers/check.py` — deterministic checks; run them **after** each trial
- `score.py` — grades runs with the checkers (with `--runs`) and computes
  pass@1 and pass^k from a results CSV
- `results_template.csv` — one row per run

The exercise slides are in `exercises/04-evaluating-agents.md`.

## Quick start

```bash
mkdir -p runs/trial-1 runs/trial-2
cp -R tasks/. runs/trial-1/
cp -R tasks/. runs/trial-2/
```

Run the agent in each task folder, then grade and score:

```bash
python3 checkers/check.py runs/trial-1
python3 checkers/check.py runs/trial-2
python3 score.py results.csv --runs runs
```

`--runs runs` grades each trial folder with the deterministic checkers and
overrides the `success` column, so the metrics are not self-reported. Missing
tasks count as failures.

The checkers are deliberately outside the task folders. In a real evaluation,
keep them out of the agent's workspace and run them on a fresh copy of the
output — otherwise the agent can edit or special-case the check.
