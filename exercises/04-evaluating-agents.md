---
marp: true
theme: default
paginate: true
size: 16:9
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Exercise — Evaluating agents

## Reliability, cost, and checking the checks

**FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**

Week 6, Monday 8 February · Forskningsparken, room A289 · 12:15–14:00

*Draft exercise — subject to change*

---

## Today's practical (≈55 min)

- **Setup** (5 min): get the task pack, choose a harness and model
- **Part 1 — run the benchmark** (20 min): three tasks, two fresh runs each
- **Part 2 — score** (10 min): run the checkers, compute pass@1 and pass^2
- **Part 3 — inspect** (12 min): read transcripts and look for shortcuts
- **Wrap up** (8 min): compare results and decide what you would report

---

## Before the session

- Install and authenticate your agent harness (API key or local model) **before**
  class — setup time is only 5 minutes.
- Download the task pack from [`exercises/exercise-4/`](https://github.com/Wickstrom/agentic-ai-handbook/tree/main/exercises/exercise-4):
  - `tasks/` — three small tasks
  - `checkers/check.py` — deterministic checks (do **not** open before Part 2)
  - `score.py` and `results_template.csv`
- Work in a fresh folder; never edit the originals. Keep one model
  configuration fixed across runs.

---

## The mini benchmark

| Task | What the agent must do | How success is checked |
|---|---|---|
| `01-bugfix` | Fix a bug in `inventory.py` so the public test passes | Hidden checks for boundary cases, ordering, and mutation |
| `02-extract` | Read an announcement and write `deadlines.json` | Exact IDs and dates after resolving the update and ignoring unconfirmed dates |
| `03-data` | Merge two CSVs and write `summary.json` | Exact net total and per-region totals |

All three are small on purpose: you are measuring **reliability and cost**, not
whether the model is clever.

---

## Part 1 — Run the benchmark (20 min)

1. Copy the tasks into separate trial folders:

   ```bash
   mkdir -p runs/trial-1 runs/trial-2
   cp -R tasks/. runs/trial-1/
   cp -R tasks/. runs/trial-2/
   ```

2. For each trial and each task, open a **fresh agent session** in that task
   folder. Paste the contents of `task.md` as the prompt. Do not add hints.
3. Do **not** open `checkers/` yet. Do not grade the run yourself.
4. Record wall-clock seconds, tokens or cost, and notes in
   `results_template.csv`. Leave `success` at `0`; Part 2 fills it from the
   checkers.

**Two trials per task** = six runs. Add a third trial if time allows. If you
run short, do two trials on at least two tasks and say so in your notes.

---

## Recording results

Copy `results_template.csv` to `results.csv` and add one row per run:

```csv
trial,task,model,success,seconds,tokens,cost_usd,notes
1,01-bugfix,my-model,0,38,14500,0.02,
```

- `success`: leave at `0` — `score.py --runs runs` grades it from the
  deterministic checkers; do not grade yourself
- If the harness does not report cost, leave `cost_usd` blank and estimate
  tokens from the transcript if you can
- Use `notes` for anything odd: retries, questions, crashes, shortcuts

---

## Part 2 — Score (10 min)

Inspect the checker verdicts for each trial:

```bash
python3 checkers/check.py runs/trial-1
python3 checkers/check.py runs/trial-2
```

Then grade the CSV and compute the summary in one step:

```bash
python3 score.py results.csv --runs runs
```

`--runs runs` runs the checker on each `runs/trial-<n>/<task>/` folder and
overrides `success`, so the metrics come from the tests. Missing tasks count as
failures. Compare **pass@1** (fraction of individual runs that succeed) with
**pass^2** (fraction of tasks where both trials succeed). Which number would
you show a user? What if you had run each task only once?

---

## Part 3 — Inspect and stress-test (12 min)

Open the transcripts and the checkers. Discuss in pairs:

- Did any run pass **for the wrong reason** — hardcoded values, special-cased
  test inputs, skipped steps?
- The checkers live outside the task folder. What could an agent do if they
  sat inside it? What if the agent could edit tests?
- These tasks are public. What happens to the scores if the tasks appear in
  training data or on a leaderboard?
- What would change if you swapped the model, the harness, or the prompt
  between runs?
- Optional: ask an LLM judge to score one solution, then swap the order of two
  solutions and see whether the score moves.

---

## Wrap up (8 min)

- Report your **pass@1**, **pass^2**, mean cost, and mean time.
- Note how noisy the result is: two trials cannot distinguish p = 0.7 from
  p = 0.9. What would it take to be confident?
- What were the **failure modes**? Group them: wrong answer, malformed output,
  incomplete work, tool misuse, shortcut.
- Would you deploy this configuration for a real user? What evidence is still
  missing?
- **Deliverables:** `results.csv`, `score.py --runs runs` output, and your
  comparison notes.

---

## If you finish early

- Add a **third trial** per task and compare pass^2 with pass^3.
- Run the same tasks with a second model or harness and compare on the
  accuracy–cost frontier.
- Write a fourth task with a deterministic checker and a failure mode you have
  not tested yet.
- Read more: *AI Agents That Matter* (arXiv:2407.01502) and *Adding Error Bars
  to Evals* (arXiv:2411.00640).
