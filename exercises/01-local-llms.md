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

---

## 1. Install and download

- Install [LM Studio](https://lmstudio.ai)
- Download a small model: Qwen3 4B, Granite 4 Micro, or Llama 3.2 3B
- Pick **Q4_K_M** (2–3 GB)

---

## 2. Test offline

- Open **Chat**, select the model, send a message
- Note the tokens/s
- Turn off Wi‑Fi — it still works

---

## 3. Extract PDFs into a form

- Set context length to at least 8192
- Attach the exercise PDFs
- Paste the form template and ask for filled JSON only
- Verify every value against the PDFs

---

## 4. Start the local server

- **Developer** → load model → **Start server**
- Listens on `http://localhost:1234`
- Keep it running for the next exercise
