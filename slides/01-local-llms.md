---
marp: true
theme: default
paginate: true
size: 16:9
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Local LLMs and compute

**FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**

UiT The Arctic University of Norway · Week 4, Tuesday 26 January
Forskningsparken, room B281 · 12:15–14:00

*Draft — subject to change*

---

## From an API call to a file on disk

Yesterday an agent was a model behind an API. Today the model is:

- **weights** — a file measured in gigabytes,
- **memory** — weights, KV cache, and runtime overhead,
- **compute** — tokens per second you can estimate before running.

By the end of the session you should be able to predict whether a model
fits, how fast it will decode, and when local inference is worth it.

---

## Why run a model yourself?

| Concern | Hosted API | Local model |
|---|---|---|
| Capability | Frontier models | Usually one generation behind, sometimes close |
| Privacy | Prompts leave the machine | Prompts stay local if telemetry/cloud features are off |
| Marginal cost | Per token, forever | Electricity + hardware |
| Latency | Network + queue | No network, but slower decode |
| Availability | Needs connectivity | Works offline |
| Control | Provider chooses versions and limits | You pin the weights |
| Operations | None | You own the stack |

**Three honest reasons:** confidential data, high steady volume, and reproducibility.  
*"Local is cheaper"* is false at low volume once you count your own time.

---

## What "running a model" actually means

A model is a stack of matrix multiplications. Three numbers decide whether it fits:

- **Parameters** — how many weights, in billions (8B, 70B).
- **Precision** — bits per weight (FP16 = 16, Q4 ≈ 4.5).
- **Context** — how many tokens of history are live at once.

```
weights (GB) ≈ parameters (B) × bits per weight / 8
```

An 8B model is ~16 GB at FP16 and ~4.5 GB at 4-bit.

The **KV cache** stores attention keys and values for every live token. For
Llama 3.1 8B it is ~128 KiB per token at FP16: about **1 GB at 8k context**,
and over **4 GB at 32k** — often the term that runs you out of memory.

---

## Quantisation: trading precision for memory

Quantisation stores weights with fewer bits; the model keeps its parameters,
but the file shrinks.

| Format | Bits/weight (approx.) | 8B model | 70B model | Typical quality |
|---|---|---|---|---|
| FP16 / BF16 | 16 | 16 GB | 141 GB | Reference |
| FP8 | 8 | 8 GB | 71 GB | Near-lossless |
| Q8_0 | 8.5 | 8.5 GB | 75 GB | Near-lossless |
| **Q5_K_M** | ~5.7 | 5.7 GB | 48 GB | Very small loss |
| **Q4_K_M** | ~4.8 | 4.8 GB | 40 GB | Good default |
| Q3_K_M | ~3.9 | 3.9 GB | 33 GB | Noticeable degradation |
| Q2_K | ~3.4 | 3.4 GB | 29 GB | Degraded; last resort |

4–5 bits is the sweet spot. Agentic use punishes quantisation: a model that is
2% worse on multiple choice can be much worse at emitting valid tool-call JSON.
**Test the quantised model on your own task.**

---

## Inference engines

The weights are the same; the engine decides how efficiently they are executed.

| Engine | Formats | Best for | Notes |
|---|---|---|---|
| **Ollama** | GGUF | Laptops, quick start | Wraps llama.cpp, manages models, OpenAI-compatible API |
| **llama.cpp** | GGUF | CPU, Apple Silicon, edge | Maximum control, quantisation built in |
| **vLLM** | HF safetensors, AWQ, GPTQ | GPU servers, many users | PagedAttention, continuous batching |
| **MLX** | MLX quantised | Apple Silicon | Unified memory, fast on M-series |
| **SGLang** | HF, quantised | High-throughput serving | Radix attention for shared prefixes |
| **Transformers** | HF safetensors | Research, fine-tuning | Flexible, not a serving engine |

Start with **Ollama** to get a working endpoint in one command. Move to
**vLLM** when you need throughput, not before.

---

## The real bottleneck: memory bandwidth

Generating a token requires reading **every weight** once. Decode speed is
bounded by how fast memory feeds the compute units, not by FLOPs:

```
tokens/second  ≈  memory bandwidth (GB/s) / model size in memory (GB)
```

| Hardware | Memory | Bandwidth | 8B Q4 (~5 GB), ideal |
|---|---|---|---|
| M-series laptop | Unified, 16–128 GB | 70–540 GB/s | ~15–110 tok/s |
| RTX 4090 | 24 GB GDDR6X | ~1000 GB/s | ~190 tok/s |
| A100 80 GB | 80 GB HBM2e | ~2000 GB/s | ~390 tok/s |
| H100 80 GB | 80 GB HBM3 | ~3350 GB/s | ~650 tok/s |

Ideal numbers assume perfect utilisation; **50–70% is realistic**. A 70B model
at 4 bits (40 GB) does not fit a 24 GB GPU at all — offloading to system RAM
collapses throughput.

---

## Prefill, decode, and batching

Two phases, two bottlenecks:

- **Prefill** — process the prompt. Compute-bound and parallel; a long prompt is
  expensive once, then cached.
- **Decode** — generate tokens one at a time. Bandwidth-bound and serial.

Batching serves 32 requests by reading the weights once for 32 tokens.
**Throughput rises sharply while per-token latency rises slightly.**

| Goal | Metric | Technique |
|---|---|---|
| Snappy chat | Time to first token, tok/s | Small model, short prompt, no batching |
| Many users | Aggregate tokens/s | Continuous batching (vLLM, SGLang) |
| Long documents | Prefill cost | Prompt caching, chunking |
| Agents | Cost per task | Fewer steps, smaller model, cached prefix |

An agent is a **latency multiplication machine**: ten sequential calls at two
seconds each is twenty seconds before any work is visible.

---

## Local versus hosted cost

Example: 4,000 USD machine over 2 years, 300 W for 8 h/day at 0.15 USD/kWh.

- Hardware: 4,000 / 730 ≈ **5.5 USD/day**
- Electricity: 0.3 kW × 8 h × 0.15 ≈ **0.36 USD/day**
- Local total: **~5.8 USD/day**, before your time

At 3 USD per million output tokens:

- 1M tokens/day → API costs **3 USD/day**: hosted wins.
- 10M tokens/day → API costs **30 USD/day**: local pays back in under a year.

This ignores that a hosted model may solve in one call what a local model needs
five attempts to solve. **Cost per task, not cost per token, is the number that
matters.**

---

## The capability gap is not uniform

Local models are weakest exactly where agents need them most.

| Task | Local 8B at Q4 | Frontier hosted |
|---|---|---|
| Summarise a document | Good | Excellent |
| Extract fields into JSON | Good with a schema | Excellent |
| Classify / route | Often sufficient | Overkill |
| Multi-step tool use | Fragile | Reliable |
| Long-horizon planning | Poor | Usable |
| Code changes across files | Weak | Strong |

Design implication: **put the local model where the task is narrow**, and keep
the agent loop short. If you need twenty reliable steps, use a frontier model
or restructure into a workflow with fewer decisions.

---

## What to measure in the practical

| Quantity | How to obtain it | Why it matters |
|---|---|---|
| Model size in memory | `ollama ps`, or weights + KV estimate | Predicts fit on other hardware |
| Decode speed | completion tokens / decode seconds | User experience |
| Time to first token | client timer | Perceived responsiveness |
| Cost per task | tokens × price, or kWh × price | Comparison with hosted |
| Quality | rubric, same prompts, repeated | The only thing that justifies the cost |
| Failure modes | read the transcripts | Quantisation and context limits show up here |

A useful conclusion: *"At 12 tok/s the local 8B model matched hosted on
extraction (18/20 vs 19/20) but failed 6/20 multi-step tool calls, mostly by
emitting malformed JSON. Use it for extraction, not for the agent loop."*

---

## Today's practical

- Install **LM Studio** and download a small model (Qwen3 4B, Q4_K_M).
- Run it offline, note tokens/s, and extract three free-text registrations
  into a clean CSV.
- Install **Ollama**, run a model from the terminal, and try sharing it with a
  classmate.
- Watch a short **vLLM** demo.

**[Exercise — Local LLMs](https://wickstrom.github.io/agentic-ai-handbook/exercises/01-local-llms.html)**

---

## Recap

- **Memory is the first constraint**: weights ≈ parameters × bits / 8, and the
  KV cache grows with context.
- **4–5 bit quantisation** is the practical default; below that, agentic
  reliability degrades before benchmark scores do.
- **Decode is bandwidth-bound**: tokens/second ≈ bandwidth / model size.
- **Batching trades latency for throughput**; agents multiply latency.
- **Local is rarely cheaper at low volume.** Choose it for privacy, control,
  and reproducibility — and compare cost per *task*.

**Next session:** prompting and context engineering.

---

## Reading

- Kwon et al. (2023), *PagedAttention*, arXiv:2309.06180.
- llama.cpp, *Quantisation* README (`Q4_K_M`, `Q5_K_M`, K-quants).
- Ollama documentation, *OpenAI compatibility* and *FAQ*.

<!--
Notes: keep the arithmetic on slides 3, 7 and 9 interactive — ask students to
estimate before revealing. The practical starts immediately after the lecture,
so leave the final slide up while students open LM Studio.
-->
