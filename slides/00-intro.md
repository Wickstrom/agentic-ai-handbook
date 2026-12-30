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

## From prediction to action

Jonas emails the workshop organiser.

> “I can only come on Monday. I teach on Tuesday.”

- A **classifier** labels his email as “Monday only”.
- A **large language model** (LLM) can write a reply to Jonas.
- An **agent** can check the inbox for a newer email from Jonas.

Can we tell from this email alone if Jonas later changed his plans?

<!--
Notes
• Ask whether Jonas needs lunch on Tuesday. He mentions Tuesday because he teaches that day.
• His email tells us what he planned when he wrote it. To find out if he changed his plans, we need to check for a newer message.
• The same model could do all three jobs if we give it the right tools. A script can check an inbox too. The next question is who decides when to check.


Sources
• This example uses a shorter version of Jonas’s email from Exercise 01. https://github.com/Wickstrom/agentic-ai-handbook/blob/main/exercises/exercise-1/registration_02.txt
• Yao et al., ReAct, ICLR 2023. https://arxiv.org/abs/2210.03629
-->

---

## Is this an agent?

Vote **yes**, **no** or **it depends** for each example.

1. A spam filter marks an email as spam.
2. ChatGPT answers a physics question.
3. A script downloads the weather forecast every morning.
4. A coding assistant changes the code after a test fails.
5. A research assistant reads a paper and tries a new search.

If your votes differ, discuss one question together.
**Did the AI choose the next step, or did it follow a fixed rule?**

<!--
Notes
• Take a vote on the weather script. Does running every morning make it an agent? A timer could start the same task each day.
• Ask what happens when the test fails. Does the program always try the same fix, or does the model use the error message to choose a fix?
• In this course, we call it an LLM agent when the model uses what it learns to choose its next step. Sometimes we need to see how the system works before we can tell.


Sources
• Anthropic, Building effective agents, “What are agents?” https://www.anthropic.com/research/building-effective-agents
-->

---

## Chatbot, workflow or agent?

Three people sign up for a workshop. We need to count Tuesday lunches.

Aisha writes, “My plans changed. See email U7 for my new dates.”

| System | How it gets Aisha’s update |
|---|---|
| Chatbot | **You** find U7 and paste it into the chat. |
| Fixed workflow | **The programmer** tells the script to check everyone’s latest email. |
| AI agent | **The model** reads Aisha’s note and chooses to open U7. |

Which system checks for updates every time, even if nobody mentions a change?

<!--
Notes
• The fixed workflow checks every time because the programmer wrote that rule in advance. In this example, U7 is Aisha’s latest email.
• The agent has a goal and a tool for reading emails. The model chooses to open U7 after reading Aisha’s note. If the note gave her final dates, the model could stop there.
• A programmer could also write a rule to follow any email number in a message. That would still be a fixed workflow. Seeing both systems open U7 tells us what they did. We also need to know who chose that step.
• Here the chatbot only sees what you paste into it. Some chatbots can use tools too.


Sources
• Anthropic, Building effective agents, “What are agents?” https://www.anthropic.com/research/building-effective-agents
-->

---

## How does the agent read an email?

Maja can come on Tuesday. The agent now checks Jonas’s email, R2.

```text
Model     Asks to open Jonas’s email with read(R2)
Program   Checks that the agent may open it
Tool      Opens the email and returns the text
Result    “I can only come on Monday. I teach on Tuesday.”
```

The agent keeps track of what it learns in its **working memory**.

So far, Maja needs lunch on Tuesday. Jonas doesn’t. What about Aisha?

<!--
Notes
• The inbox is the agent’s environment. Each email has a short label. R2 means the second registration email.
• The model asks for an email. The program checks the request. The tool reads the email. The text that comes back is the observation.
• Ask why the agent needs to remember Maja’s answer while it reads Jonas’s. It needs that information until it finishes counting.
• The tool can only read emails. The agent cannot order lunch.


Sources
• Yao et al., ReAct, ICLR 2023. https://arxiv.org/abs/2210.03629
• The names come from Exercise 01. https://github.com/Wickstrom/agentic-ai-handbook/tree/main/exercises/exercise-1
-->

---

## Today and next session

- **Today:** what makes a system agentic — and a first end-to-end agent
- **Practical:** call a hosted model, add one tool, break the loop
- **Next session:** local LLMs and compute — running a model on your own machine
