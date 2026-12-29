---
marp: true
theme: default
paginate: true
size: 16:9
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Exercise — Local LLMs

## LM Studio

*Draft exercise — subject to change*

---

---

## 1. Get started

- Follow the guide: [lmstudio.ai/docs/app/basics](https://lmstudio.ai/docs/app/basics)
- Install LM Studio and download a small model (e.g. Qwen3 4B, Q4_K_M)

---

## 2. Test offline

- Open **Chat**, select the model, send a message
- Note the tokens/s
- Turn off Wi‑Fi — it still works

---

## First simple task

- Information is in free-text documents, but the registration form needs structured data
- Use your locally hosted LLM to extract the information and fill in a `.csv` file

---

## Ollama

- Install from [ollama.com](https://ollama.com)
- Run a model locally: `ollama run qwen3:4b`
- Exit with `/bye`

---

## Share with another student

- Ollama listens on `localhost:11434` by default
- Expose it: `OLLAMA_HOST=0.0.0.0:11434` (see [FAQ](https://docs.ollama.com/faq))
- Classmate connects to `http://<your-ip>:11434`
- No authentication — stop sharing afterwards

---

## vLLM

- Instructor demo
- We will connect in a later lecture
