# Exercises — Local LLMs and compute

**FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**

UiT The Arctic University of Norway · Week 4, Tuesday 26 January

## Part 1 — A local model with LM Studio

**Goal:** run a model on your own machine and call it through an
OpenAI-compatible API.

> **Before you start:** a 3–4B model quantised to `Q4_K_M` is roughly 2–3 GB and
> runs on a normal laptop. Don't download anything larger than about half your
> RAM.

1. Install **LM Studio** from [lmstudio.ai](https://lmstudio.ai) and open it
   once.
2. In the **Discover** tab, search for a small instruction-tuned model — e.g.
   Granite 4 Micro, Qwen3 4B, or Llama 3.2 3B Instruct — and download the
   **Q4_K_M** GGUF version. Wait for it to finish.
3. Go to **Chat**, select the model in the top bar, and send a message. Note the
   tokens/s. Then turn off Wi‑Fi and send another — it still works, because the
   model is on your laptop.
4. Open the **Developer** tab (*Local Server* in older versions), load the
   model, and toggle **Start server**. It listens on `http://localhost:1234` by
   default.
5. List the available model IDs in a terminal:

   ```bash
   curl http://localhost:1234/v1/models
   ```

   Copy the `id` from the response; you'll need it below.

6. Send a chat completion:

   ```bash
   curl http://localhost:1234/v1/chat/completions \
     -H "Content-Type: application/json" \
     -d '{
       "model": "<id from step 5>",
       "messages": [{"role": "user", "content": "Explain what a local LLM is in two sentences."}]
     }'
   ```

7. Call the same endpoint from Python with the standard `openai` client:

   ```python
   from openai import OpenAI

   client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

   reply = client.chat.completions.create(
       model="<id from step 5>",
       messages=[{"role": "user", "content": "Hello from Python!"}],
   )
   print(reply.choices[0].message.content)
   ```

   No OpenAI account is needed — any non-empty `api_key` is accepted unless you
   enable authentication in LM Studio.

8. **Observe:** watch the requests in the server log (`lms log stream`, or the
   Developer tab). Where did your prompt go? Compare response time and tokens/s
   against a hosted model.

The `lms` CLI ships with the app (works after LM Studio has been opened once):
`lms ls`, `lms load <model>`, `lms server start`, `lms ps`.

> **Security note:** by default the server only binds to `localhost` and has no
> authentication. Do not expose it on the network (`--bind 0.0.0.0`) without
> enabling an API token.
