---
marp: true
theme: default
paginate: true
size: 16:9
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Introduction to agentic AI

**FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**

UiT The Arctic University of Norway · Week 4, Monday 25 January

Forskningsparken, room A289 · 12:15–14:00

*Draft — subject to change*

---

## What is agentic AI?

An LLM that **acts**, not just answers.

- **Tools** — search, code, files, APIs
- **Memory** — state across steps and sessions
- **A control loop** — decide, act, observe, repeat
- **Autonomy** — the system chooses its own steps

---

## The agent loop

```text
goal ──▶ model ──▶ tool call ──▶ tools
          ▲                        │
          └────── observation ◀────┘
          │
          ▼
     final answer
```

The model chooses the next action until the goal is reached or a budget runs out.

---

## Today and next session

- **Today:** what makes a system agentic — and a first end-to-end agent
- **Practical:** call a hosted model, add one tool, break the loop
- **Next session:** local LLMs and compute — running a model on your own machine
