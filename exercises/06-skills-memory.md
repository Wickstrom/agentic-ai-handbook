---
marp: true
theme: default
paginate: true
size: 16:9
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Exercise — Skills and memory

## Messy spreadsheets: with and without a skill

**FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**

Week 7, Monday 15 February · Forskningsparken, room A289 · 12:15–14:00

*Draft exercise — subject to change*

---

## Today's practical (≈55 min)

- **Setup** (3 min): download the workbook and open your agent harness
- **Part 1 — without a skill** (10 min): clean a messy workbook
- **Install the skill** (7 min): add Anthropic's `xlsx` skill
- **Part 2 — with the skill** (10 min): same task, fresh session
- **Compare** the two runs (5 min)
- **Part 3 — memory** (12 min): test what survives across sessions
- **Wrap-up** (5 min)

---

## You need

- An agent harness with file and Python/shell access (Claude Code, Codex, or similar)
- The workbook files from [`exercises/exercise-6/`](https://github.com/Wickstrom/agentic-ai-handbook/tree/main/exercises/exercise-6):
  - [messy_registrations.xlsx](https://github.com/Wickstrom/agentic-ai-handbook/raw/main/exercises/exercise-6/messy_registrations.xlsx)
  - [messy_followup.xlsx](https://github.com/Wickstrom/agentic-ai-handbook/raw/main/exercises/exercise-6/messy_followup.xlsx)
- Work on **copies** — never edit the originals
- Use a **fresh folder and fresh session** for each run

---

## The workbook

`messy_registrations.xlsx` has three sheets:

- **Sign-ups** — the main export: title rows, merged cells, blank rows, duplicates, mixed date formats, inconsistent labels, footer notes
- **Late sign-ups** — six additional people, with different column names and order
- **Categories** — canonical labels and date format to use

Ignore the `Comments` column and footer notes. Do not invent missing data.

**Privacy note:** this workbook is synthetic. With real names, emails, or
dietary details, check the data policy and consider a local model (week 4)
before uploading it to a hosted agent.

---

## The task (same prompt both runs)

> Clean the registrations into one tidy table with columns:
> **Date, Name, Email, Role, Institution, Attendance, Diet, Shirt**.
> Add a summary sheet with counts by role, diet, and attendance.
> Use formulas where appropriate and export the clean table as CSV.

Rules: one row per person after removing duplicates; normalize values using `Categories`; dates as `YYYY-MM-DD`; a blank or `-` diet becomes `Not specified`.

---

## Normalization conventions

| Field | Variants to map to the canonical value |
|---|---|
| Role | PhD / ph.d. / PhD candidate → PhD student; post-doc / Postdoctoral researcher → Postdoc; MSc / master student → Master's student; Forsker / researcher / Senior researcher → Researcher |
| Institution | uit / UiT - ... → UiT The Arctic University of Norway; UiB → University of Bergen; UiO → University of Oslo; ntnu / Norwegian University... → NTNU; SINTEF Digital → SINTEF; Stockholm Univ. → Stockholm University |
| Attendance | Mon / Mon only / Monday only → Monday; Tues / Tue / Tuesday only → Tuesday; Mon + Tue / Mon/Tue / both days → Both |
| Diet | veg → Vegetarian; omnivore / none → No restrictions; Coeliac → Gluten-free; blank or `-` → Not specified |
| Shirt | large → L; Medium → M; Small / s → S; X-Large → XL; 2XL / XXL → XXL |

Use the same conventions in both runs and when checking your table.

---

## Part 1 — Without the skill (10 min)

1. Copy `messy_registrations.xlsx` into `run_without/`.
2. Open your agent harness in that folder.
3. Start a fresh session — make sure **no spreadsheet skill is active** (disable or uninstall it if your harness ships one).
4. Paste the task prompt. Do not add extra hints.
5. Save the outputs. Note the time, questions, and assumptions.

If you run over, save what you have and move on — the comparison matters more
than a perfect workbook.

---

## Install the `xlsx` skill (7 min)

Official Anthropic skill: [github.com/anthropics/skills/tree/main/skills/xlsx](https://github.com/anthropics/skills/tree/main/skills/xlsx) (Apache 2.0)

```bash
npx skills add https://github.com/anthropics/skills --skill xlsx
```

Or copy the `skills/xlsx/` folder from the repository into your harness skills directory.

**Inspect before you install.** A skill is instructions plus executable
scripts. Read `SKILL.md` and the scripts before running them; only install
skills from sources you trust.

Open its `SKILL.md` and skim what it adds: guidance for `openpyxl`/`pandas`, formulas instead of hardcoded values, recalculation, error checks, and documentation of assumptions.

---

## Part 2 — With the skill (10 min)

1. Copy the original `messy_registrations.xlsx` into `run_with/`.
2. Start a **fresh session** with the `xlsx` skill installed.
3. Paste the **exact same task prompt** as Part 1.
4. Save the outputs.
5. Note what changed in the agent's **approach**, not just the appearance of the result.

---

## Compare the two runs (5 min)

Look for differences in:

- correct row count and duplicate handling
- consistent dates, roles, institutions, diets, and attendance labels
- formulas in the summary vs hardcoded numbers
- readable formatting and a clean CSV export
- whether the agent asked questions, stated assumptions, or verified its work
- time taken and how much you had to intervene

---

## Check your clean table

- Raw rows: 26 in `Sign-ups` + 6 in `Late sign-ups` = 32; remove 4 duplicates → **28 unique people**
- **Role:** PhD student 9 · Postdoc 6 · Master's student 6 · Researcher 7
- **Diet:** Vegetarian 7 · Vegan 4 · No restrictions 9 · Halal 2 · Gluten-free 3 · Not specified 3
- **Attendance:** Monday 9 · Tuesday 8 · Both 11
- **Follow-up workbook:** 7 rows incl. 1 duplicate → **6 unique people**

---

## Part 3 — Memory across sessions (12 min)

1. In your `run_with/` session, ask the agent to write `memory.md` with the conventions it used: date format, canonical labels, duplicate rule, output columns, summary layout.
2. In a fresh folder `run_memory_without/` with only `messy_followup.xlsx`, ask: *"Clean this follow-up workbook using the same conventions as before."* Observe.
3. In a fresh folder `run_memory_with/` with `messy_followup.xlsx` and `memory.md` (or your harness's memory feature), repeat the same prompt. Compare.
4. Store **rules, not personal data** — no names, emails, or dietary details in `memory.md`.

---

## Discuss and wrap up (5 min)

- What did the skill change: the process, the output, or both?
- Did the agent verify its work, or just sound confident?
- What belongs in a **skill**, what belongs in **memory**, and what belongs in the **context window**?
- Where could memory go wrong? (stale facts, overgeneralization, private data)
- **Deliverables:** outputs from both runs, `memory.md`, and your comparison notes.

---

## If you finish early

- Try a different model, or remove the skill's description/trigger and see whether it still activates.
- Add a chart or pivot summary using formulas.
- Compare a `memory.md` file with your harness's native memory feature.
- Read more: [Agent Skills documentation](https://agentskills.io/) and the [Anthropic skills repository](https://github.com/anthropics/skills).
