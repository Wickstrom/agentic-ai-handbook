---
marp: true
theme: default
paginate: true
size: 16:9
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Skills and memory

**FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**

UiT The Arctic University of Norway · Week 7, Monday 15 February
Forskningsparken, room A289 · 12:15–14:00

*Draft — subject to change*

---

## The context window is not memory

Every session starts from a blank context window, and that window is finite.

An agent needs two things the window cannot give it for free:

- **Reusable procedures** — how to do a class of tasks well, the same way each
  time. We package these as **skills**.
- **Persistent state** — facts, preferences, and past events that survive
  across steps and sessions. We call this **memory**.

Today: how skills and memory are represented, how they fail, and how to choose
between them.

---

## What is a skill?

A skill is a folder of instructions, scripts, and resources that an agent loads
when a task matches.

```text
xlsx/
├── SKILL.md      # name, description, instructions
├── scripts/      # deterministic helpers
├── references/   # documentation loaded on demand
└── assets/       # templates, examples
```

**Progressive disclosure**

1. At startup, the agent sees only the skill's **name and description**.
2. When the task matches, it loads **SKILL.md**.
3. It opens scripts or references only when needed.

That keeps the context window small while making procedures reusable and
inspectable.

---

## A skill you will use today: `xlsx`

Anthropic's official `xlsx` skill (Apache 2.0) packages know-how for working
with spreadsheets:

- when to use `openpyxl` versus `pandas`,
- writing **formulas** instead of hardcoded numbers,
- recalculating and checking for errors,
- documenting assumptions and formatting the result.

It is not a new model capability. It is **instructions plus tooling** that make
an existing model follow a better process.

In today's practical you will clean the same messy workbook twice: once without
the skill, once with it, in a fresh session.

---

## Skills, tools, and MCP

| Concept | What it is | Role |
|---|---|---|
| **Tool** | A callable function with a schema and implementation | Lets the model act |
| **MCP** | An open protocol for connecting agents to tools and data | Standardises access |
| **Skill** | Packaged instructions, scripts, and assets loaded when relevant | Encodes *how* to do a class of tasks |

They compose: an MCP server may provide a tool, and a skill may tell the agent
*when* and *how* to use that tool, with the right checks and conventions.

A good skill has a clear trigger, a short procedure, deterministic scripts where
possible, tests, and only the permissions it needs.

---

## Skills as procedural memory

Voyager (Wang et al., 2023) stored successful action sequences as a growing
**skill library**; later tasks retrieved and reused them. Modern skills are the
same idea, packaged for a general agent.

- **Versioned** — a skill changes like code; test it before sharing.
- **Composable** — small skills combine better than one huge prompt.
- **Evaluated** — measure the outcome with and without the skill.
- **Bounded** — a skill grants procedure, not blanket permission.

A skill is **procedural memory**: knowing *how* to do something. Memory proper
is more often *what* happened or *what is true*.

---

## Memory: four useful categories

| Type | What it holds | Example |
|---|---|---|
| **Working** | State of the current task | Conversation, open files, tool outputs |
| **Episodic** | Specific past events | "Last session we agreed on `YYYY-MM-DD`" |
| **Semantic** | Facts, preferences, conventions | Canonical labels, project rules, user role |
| **Procedural** | How to perform tasks | Skills, prompts, scripts |

This taxonomy comes from CoALA (Sumers et al., 2023); see also the memory
survey by Zhang et al. (2024). Most real systems combine several types — and
the boundaries are pragmatic, not rigid.

---

## Memory in practice

- **Working context** — the live window. Summarise or compact before it
  overflows. MemGPT pages between a small main context and external storage.
- **External files** — `memory.md`, notes, databases. Simple, inspectable, easy
  to version and delete.
- **Retrieval** — embed or index past items and fetch the relevant ones (RAG;
  Lewis et al., 2020).
- **Reflection** — periodically turn episodes into higher-level facts or
  lessons (Generative Agents; Reflexion).
- **Skill library** — keep reusable procedures separate from facts (Voyager).

Example `memory.md` — **rules, not personal data**:

```markdown
# Spreadsheet conventions
- Dates: YYYY-MM-DD
- Diet labels: use the Categories sheet
- Duplicates: keep first, merge blank fields
```

---

## Retrieval: what to bring back

More memory is not better memory. Retrieval is a ranking and budgeting problem:

1. **Candidates** — search files, embeddings, or structured stores.
2. **Rank** — combine relevance, recency, and importance. Generative Agents
   score all three; a stale fact with high relevance can still be wrong.
3. **Fit the budget** — include the few items the task needs, with provenance.

**Lost in the middle** (Liu et al., 2023): models use information at the start
and end of a long context better than the middle. Put the essential memory
early, keep context focused, and don't paste the whole history.

Evaluate retrieval separately: did the right memory appear, and did the agent
use it?

---

## Forgetting and consolidation

Memory that only grows becomes stale, expensive, and risky.

- **Write policy** — what is worth storing? Who decides? Prefer stable rules and
  preferences over every utterance.
- **Consolidate** — summarise episodes into semantic facts; deduplicate; resolve
  conflicts using timestamps and sources.
- **Expire** — use time-to-live, allow "forget this", and re-check facts that
  may have changed. MemoryBank models strengthening on recall and decay over
  time.
- **Keep provenance** — record where a memory came from and when, so it can be
  audited and corrected.

A confident stale memory is worse than no memory.

---

## Risks: memory is a trust boundary

- **Memory poisoning** — untrusted web or tool output gets written as an
  instruction and retrieved later. Validate before writing, and label
  instructions as untrusted.
- **Privacy** — names, emails, health details, or credentials persist beyond
  their purpose. Minimise, obtain consent, support deletion, and keep tenants
  separate.
- **Staleness and conflict** — an old preference overrides a new one; store
  timestamps and let newer evidence supersede.
- **Overgeneralization** — a one-off exception becomes a rule; record scope and
  confidence.
- **Retrieval failure** — the right memory is missing or ignored; test it.

In the practical: `memory.md` stores **conventions**, never attendee details.

---

## Risks: a skill is executable instructions

A skill is not just text. Its `SKILL.md` enters the model's context, and its
scripts run with **your** permissions.

- **Skill supply chain** — install only from trusted sources; a compromised
  skill combines prompt injection with code execution.
- **Read before running** — inspect `SKILL.md` and every script; prefer small,
  auditable skills over opaque bundles.
- **Least privilege** — grant filesystem and network access the task needs,
  no more; pin versions and review updates like code.

In the practical: skim `skills/xlsx/SKILL.md` and its scripts before installing
— and never run an unknown skill just because it has a nice description.

---

## Choosing the right mechanism

| Need | Mechanism |
|---|---|
| State for the current task | Working context / scratchpad |
| Reusable procedure for a class of tasks | Skill |
| Fact or preference across sessions | Memory file or database with a schema |
| Large collection of documents | Retrieval (RAG) |
| Connection to an external system | Tool or MCP server |

Ask first: *does this need to survive the session?* If not, keep it in context.
If it is a *how*, write a skill. If it is a *what*, write memory with a policy.

---

## Today's practical

- **Without a skill:** clean `messy_registrations.xlsx` with a fresh agent.
- **With the skill:** install Anthropic's `xlsx` skill and repeat the exact same
  task in a fresh session. Compare process and output.
- **Memory:** write `memory.md` with the conventions you used, then clean a
  follow-up workbook with and without it.

Store **rules, not personal data** — and note what belongs in a skill, in
memory, and in the current context.

**[Exercise — Skills and memory](https://wickstrom.github.io/agentic-ai-handbook/exercises/06-skills-memory.html)**

---

## Recap

- The context window is **working memory**, not long-term memory.
- A **skill** packages procedural knowledge as instructions, scripts, and
  assets, loaded progressively.
- Memory types: **working, episodic, semantic, procedural**.
- Retrieval must rank by relevance, recency, and importance — and fit the
  budget; beware **lost in the middle**.
- Successful memory needs a **write policy, provenance, expiry, and privacy**.
- **Memory poisoning** makes memory a security boundary, not just a storage
  feature.

**Next session:** multi-agent systems and orchestration.

---

## Reading — skills and core memory

- Anthropic, *Agent Skills* documentation — [agentskills.io](https://agentskills.io/)
- Anthropic, [`anthropics/skills`](https://github.com/anthropics/skills) repository (Apache 2.0), especially `skills/xlsx`
- Sumers et al. (2023), *Cognitive Architectures for Language Agents*, arXiv:2309.02427.
- Zhang et al. (2024), *A Survey on the Memory Mechanism of LLM-based Agents*, arXiv:2404.13501.
- Packer et al. (2023), *MemGPT*, arXiv:2310.08560.

---

## Reading — memory in practice

- Park et al. (2023), *Generative Agents*, arXiv:2304.03442.
- Shinn et al. (2023), *Reflexion*, arXiv:2303.11366.
- Wang et al. (2023), *Voyager*, arXiv:2305.16291.
- Lewis et al. (2020), *Retrieval-Augmented Generation*, arXiv:2005.11401.
- Liu et al. (2023), *Lost in the Middle*, arXiv:2307.03172.
- Zhong et al. (2023), *MemoryBank*, arXiv:2305.10250.

<!--
Notes: the practical starts right after this deck. Emphasize the comparison:
skills change the process (deterministic scripts, formulas, checks), memory
changes what persists between sessions. During the exercise, ask students which
differences came from the skill's instructions and which from the model already
knowing how to use spreadsheets.
-->
