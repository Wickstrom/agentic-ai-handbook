# Exercises — Local LLMs and compute

**FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**

UiT The Arctic University of Norway · Week 4, Tuesday 26 January

## Part 1 — Run a model locally with LM Studio

**Goal:** run a small model on your own machine, check that it works offline,
and use it on a small document task.

> **Before you start:** a 3–4B model quantised to `Q4_K_M` is roughly 2–3 GB and
> runs on a laptop with 16 GB RAM (8 GB works with small models and short
> context). LM Studio requires Apple Silicon on macOS, x64/ARM64 on Windows, and
> an x64 AppImage on Linux (Ubuntu 20.04+). Don't download a model larger than
> about half your RAM.

1. Install **LM Studio** from [lmstudio.ai](https://lmstudio.ai) and open it
   once.
2. In the **Discover** tab, search for a small instruction-tuned model — e.g.
   Qwen3 4B Instruct, Granite 4 Micro, or Llama 3.2 3B Instruct — and download
   the **Q4_K_M** version. Wait for it to finish.
3. Go to **Chat**, select the model in the top bar, and send a message. Note the
   tokens/s shown. Then turn off Wi‑Fi and send another message — it still
   works, because the model is running on your laptop. Turn Wi‑Fi back on.
4. Load the model with a **context length of at least 8192** tokens (model load
   settings), so the exercise documents fit in the context window.
5. **Document task.** Open a new chat and attach the exercise PDFs (use the
   **+ / attach** button below the message box, or drag the files in). LM Studio
   accepts `.pdf`, `.docx`, `.txt`, and `.csv` — currently up to about five files
   and 30 MB combined. Keep the PDFs short and text-based; scanned image PDFs
   produce no text.
6. Paste the empty form template into the prompt and ask the model to extract
   the required fields from each PDF and fill it in, replying with **only** the
   filled JSON. For example:

   > Extract the fields in this template from each attached PDF and return only
   > the filled JSON:
   >
   > ```json
   > { "invoice_number": "", "date": "", "vendor": "", "total": "" }
   > ```

7. **Verify.** Compare every value in the model's output with the PDFs. Note
   any wrong or missing fields, and whether the JSON is valid. Short documents
   are added in full when they fit the context; longer ones trigger retrieval,
   which can miss fields.
8. **Start the local API server.** In the **Developer** tab (*Local Server* in
   older versions), load the model and toggle **Start server**. It listens on
   `http://localhost:1234` by default. You will connect a harness to this server
   in the next exercise.

The `lms` CLI ships with the app (available after LM Studio has been opened
once): `lms ls`, `lms ps`, `lms server start`.

> **Security note:** by default the server only binds to `localhost` and has no
> authentication. Do not expose it on the network (`--bind 0.0.0.0`) without
> enabling an API token.

> **Note:** Chat with Documents is not an agent — the model only sees the
> attached text and answers in the chat; it cannot read files from disk or write
> the filled form for you. That is what the next lecture adds.
