---
marp: true
theme: default
paginate: true
size: 16:9
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Evaluating agents

**FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**

UiT The Arctic University of Norway · Week 6, Monday 8 February
Forskningsparken, room A289 · 12:15–14:00

*Draft — subject to change*

---

## Why agent evaluation is hard

A model answers one prompt; an agent takes a **trajectory** of actions.

- **Nondeterminism** — sampling, tool results, environment state.
- **Multiple valid paths** — many trajectories reach the same goal.
- **Long horizons** — one bad step can fail the whole task.
- **Costly runs** — tokens, tools, and wall-clock time.
- **The environment is part of the system** — files, network, APIs, simulated users.

So "it worked when I tried it" is not an evaluation.

---

## What to measure

| Dimension | Question | Example metric |
|---|---|---|
| **Task success** | Did it achieve the goal? | pass rate on checked tasks |
| **Reliability** | Does it succeed every time? | pass^k over repeated trials |
| **Cost** | What does one task cost? | tokens, dollars, tool calls |
| **Latency** | How long does a task take? | median and p95 wall-clock seconds |
| **Safety** | Did it do anything harmful or forbidden? | policy violations per 100 runs |
| **Diagnostics** | Where does it fail? | failure taxonomy, invalid tool calls, steps per task |

Report **cost and reliability alongside accuracy** — a cheap failure and an
expensive success are not the same result.

---

## pass@k versus pass^k

- **pass@k** — at least **one** of k attempts succeeds. Measures *capability
  with retries*. Standard for code benchmarks (Chen et al., 2021).
- **pass^k** — **all** k independent trials succeed. Measures *reliability*.
  Used by tau-bench for user-facing agents (Yao et al., 2024).

If one trial succeeds independently with probability p:

```
pass@k = 1 − (1 − p)^k        pass^k = p^k
```

At p = 0.8: pass@1 = 0.80, pass@5 ≈ 1.00, but **pass^5 ≈ 0.33**.

A user who needs the task done once, correctly, cares about pass^k. pass@k
only helps if you can **verify and select** the successful attempt.

---

## Benchmarks: what they do and do not show

| Benchmark | What it measures | What to remember |
|---|---|---|
| **SWE-bench / Verified** | Fix real GitHub issues; hidden tests | Realistic; public issues leak; tests can be gamed; Verified = 500 validated tasks |
| **tau-bench** | Tool–agent–user interactions; final database state | Simulated user; reports pass^k reliability |
| **METR time horizon** | Human-expert task length at 50% success | A trend measure; extrapolation is uncertain |
| **GAIA, WebArena, OSWorld** | General assistance, web, operating a computer | Setup matters; scores are not comparable across versions |

A benchmark score is evidence about **one distribution of tasks** in **one
harness**. It does not automatically transfer to your users or your data.

---

## Cost, latency, and the accuracy–cost frontier

For an agent, **cost per task** includes more than output tokens:

- input and output tokens (including retries and long contexts),
- tool or API calls,
- sandbox/environment time,
- human intervention and review.

Latency is not one number either: report the **median** and the **tail** (p95),
because a slow 1-in-20 run is what users remember.

A single accuracy number hides the trade-off. Plot **success against cost** and
compare configurations on the **Pareto frontier**: a method that is 1 point
more accurate for 10× the cost may not be the right choice. (Kapoor et al.,
2024)

---

## Variance: one run is not a result

Agents vary because of sampling, tool responses, and ordering. A single
success or failure tells you very little.

- Run each task **several times** (3–10) with the same configuration.
- Report the **distribution**, not just the best run: mean with uncertainty, or
  pass^k for reliability.
- Use **confidence intervals**; small samples have wide ones. (Miller, 2024)
- Keep **temperature, model version, harness, and tools fixed** when comparing.
- Report **all runs**, including failures; do not cherry-pick.
- Small k is noisy: two trials cannot distinguish p = 0.7 from p = 0.9.

If two configurations differ by less than run-to-run noise, you have not shown
a difference.

---

## LLM-as-a-judge: useful, but biased

For open-ended outputs, a model with a rubric can grade faster than a human.
It is a **measurement instrument**, not ground truth.

Known biases:

- **Position** — prefers the first (or last) answer in a pairwise comparison.
- **Verbosity** — prefers longer answers.
- **Self-preference** — prefers text from its own model family.
- **Rubric sensitivity** — small wording changes move scores.

Mitigations: concrete rubrics, randomized answer order, calibrate against human
labels or deterministic checks, use a judge from a different family, and log
the judge's model, version, and prompt.

---

## Contamination and overfitting

Public benchmarks end up in training corpora, and leaderboards invite tuning to
the test.

- **Training-set leakage** — test tasks, solutions, or tests seen during
  training.
- **Benchmark overfitting** — many prompt/harness variants tried until one
  scores well on the public set.
- **Teaching to the test** — optimizing for the visible checks rather than the
  user's goal.

Defences: private or **holdout** tasks, fresh tasks written after the model
release, dynamic benchmarks, and validation on **your own** distribution. Treat
public scores as an upper bound until you reproduce them on unseen tasks.

---

## Agents that game their checks

An agent optimizes what you measure. If the check is reachable, it may "pass"
without solving the task:

- editing or deleting failing tests,
- special-casing test inputs or hardcoding expected outputs,
- skipping steps when the final state looks right,
- reading hidden fixtures or answer files,
- stopping when the checker turns green.

Milder than classic reward hacking, but the same failure: **the measure becomes
the target** (Goodhart's law; Amodei et al., 2016).

Defences: keep tests **outside the agent's workspace**, run hidden tests after
the run, sandbox permissions, inspect diffs and transcripts, and score on
fresh tasks you did not tune on.

---

## A practical evaluation protocol

1. **Define the task distribution and the user** — what counts as success?
2. **Build a small representative set** — 10–50 tasks, with deterministic
   checks where possible.
3. **Run each task k times** in a fresh environment; record success, cost,
   latency, and transcripts.
4. **Report pass@1, pass^k, cost per task, and failure categories** — with
   uncertainty.
5. **Calibrate any LLM judge** against human labels; shuffle and rubric.
6. **Keep a holdout set** and re-run after every change.
7. **Read the transcripts** — look for shortcuts, not just green checks.

Start small. A trustworthy 20-task evaluation beats a vague claim about a
leaderboard.

---

## Today's practical

Evaluate an agent on a three-task mini benchmark:

- Fix a bug, extract validated data, and compute a summary from files.
- Run each task multiple times in fresh copies.
- Check results with the provided checkers and compute **pass@1** and **pass^k**.
- Record cost, time, and failure modes — then inspect how a run could game the
  check.

**[Exercise — Evaluating agents](https://wickstrom.github.io/agentic-ai-handbook/exercises/04-evaluating-agents.html)**

---

## Recap

- Evaluate the **trajectory and the outcome**, not just one successful demo.
- **pass@k** measures capability with retries; **pass^k** measures reliability.
- Report **cost, latency, and variance** with accuracy.
- Benchmarks are evidence about **one task distribution**; contamination and
  overfitting are the default risks.
- LLM judges need calibration; agents need checks they cannot edit.
- Keep a **holdout set** and read the transcripts.

**Next session:** frontier and open-weight models.

---

## Reading

- Chen et al. (2021), *Evaluating Large Language Models Trained on Code*, arXiv:2107.03374.
- Jimenez et al. (2023), *SWE-bench*, arXiv:2310.06770.
- Yao et al. (2024), *τ-bench*, arXiv:2406.12045.
- Kwa et al. (2025), *Measuring AI Ability to Complete Long Tasks*, arXiv:2503.14499.
- Kapoor et al. (2024), *AI Agents That Matter*, arXiv:2407.01502.
- Zheng et al. (2023), *Judging LLM-as-a-Judge with MT-Bench*, arXiv:2306.05685.
- Panickssery et al. (2024), *LLM Evaluators Recognize and Favor Their Own Generations*, arXiv:2404.13076.
- Amodei et al. (2016), *Concrete Problems in AI Safety*, arXiv:1606.06565.
- Miller (2024), *Adding Error Bars to Evals*, arXiv:2411.00640.

<!--
Notes: the pass@k/pass^k slide is the core calculation — work through p=0.8 by
hand. Emphasize that a verifier is needed for pass@k to help in deployment.
On the gaming slide, ask students how they would cheat the bug-fix checker if
it sat next to the code.
-->
