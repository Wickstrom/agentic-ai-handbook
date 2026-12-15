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
