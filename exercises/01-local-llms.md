---
marp: true
theme: default
paginate: true
size: 16:9
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Exercise — Local LLMs and compute

## From chat to structured data

**FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**

Week 4, Tuesday 26 January · Forskningsparken, room B281 · 12:15–14:00

*Draft exercise — subject to change*

---

## Today's practical (≈55 min)

- **Setup** (5 min): install LM Studio and download a small model
- **Part 1 — offline chat** (8 min): run a model, note tokens/s
- **Part 2 — structured extraction** (20 min): turn free text into a CSV
- **Check** (5 min): compare your table with the source texts
- **Part 3 — Ollama** (12 min): run from the terminal and share with a classmate
- **vLLM demo** (5 min)

---

## You need

- **LM Studio**: [lmstudio.ai/docs/app/basics](https://lmstudio.ai/docs/app/basics)
- A small model, e.g. **Qwen3 4B** at **Q4_K_M**
- The three sample registrations:
  - [registration_01.txt](https://github.com/Wickstrom/agentic-ai-handbook/raw/main/exercises/exercise-1/registration_01.txt)
  - [registration_02.txt](https://github.com/Wickstrom/agentic-ai-handbook/raw/main/exercises/exercise-1/registration_02.txt)
  - [registration_03.txt](https://github.com/Wickstrom/agentic-ai-handbook/raw/main/exercises/exercise-1/registration_03.txt)
- Work on **copies** in a new folder, e.g. `local-llm-lab/`

---

## Part 1 — Predict, then test offline (8 min)

1. Before running, estimate **weights** (parameters × bits / 8) plus a rough
   **KV cache** for your context length. Write down the estimate.
2. Open **Chat**, select the downloaded model, send a message. Note the
   **tokens/s** and compare with the estimate from the lecture:
   `tokens/s ≈ memory bandwidth / model size in memory`.
3. Turn off Wi‑Fi and ask another question — it still works.
4. Try a larger context or larger model if time allows: what changes, speed or
   memory? Check memory use against your estimate.

Keep a short note of model name, quantisation, tokens/s, and estimate versus
measured for the wrap-up.

---

## Part 2 — First simple task (20 min)

The information is in free-text documents, but the workshop needs structured
data. Use your local LLM to extract the registration details and fill in a
`.csv` file.

Open a new chat, paste the three registration texts, and ask for CSV. Start
with a prompt like this, then check and correct the output by hand:

> The registration texts are below. Extract one row per person into CSV with
> columns: `Name, Email, Role, Institution, Attendance, Diet, Shirt`.
> Use the wording from the text, do not invent missing values, and leave a
> field blank if it is not stated. Attendance should be `Monday`, `Tuesday`,
> or `Both`. Return only CSV with a header row.

Save the result as `registrations.csv`. Is the output valid CSV? Are all three
rows present? Did the model invent a shirt size or infer a diet it was not told?

---

## Check your CSV

- **3 rows**, one per person
- Names: Maja Solberg, Jonas Lindqvist, Aisha N. Rahman
- Roles: PhD student, Postdoc, Research engineer
- Institutions: UiT The Arctic University of Norway, Stockholm University, NORCE
- Attendance: Both, Monday, Tuesday
- Diets: vegetarian, vegan, halal (lactose intolerant, no pork)
- Shirts: medium, large, small

Exact labels can vary, but they must be **consistent and faithful to the text**.

---

## Part 3 — Ollama (12 min)

- Install from [ollama.com](https://ollama.com)
- Run a model locally: `ollama run qwen3:4b`
- Exit with `/bye`

**Remote access — safely**

Ollama has **no authentication**. Never expose it on `0.0.0.0` on a shared
network: anyone could use your compute, delete models, or read prompts.

- Keep Ollama on its default `127.0.0.1:11434`.
- Demo remote access with an SSH tunnel from the client machine:
  `ssh -N -L 11434:localhost:11434 user@<host-ip>`
- Then connect to `http://localhost:11434` **on the client**; close the tunnel
  when done and check `OLLAMA_HOST` is unset.
- If SSH is unavailable, the instructor demonstrates it instead.

---

## vLLM demo (5 min)

- Instructor demo of a serving engine built for throughput
- We will connect to it in a later lecture

---

## Wrap up

- What did the local model do well, and where did it fail?
- How fast was it, and how much memory did it use?
- Would you use it for this extraction task in production? Why?
- **Deliverable:** `registrations.csv` plus your notes on model, speed, and
  failure modes.

If you finish early: repeat the extraction with a different prompt or a
larger model, and compare the rows side by side.
