# Marimo archive

Original full-length Marimo notebooks, written before the course switched to
Marp Markdown decks. They are kept for reference and are **not built or
published**.

| File | Lecture |
|---|---|
| `00/intro.py` | Introduction to agentic AI |
| `01/local_llms.py` | Local LLMs and compute |

Each notebook carries PEP 723 inline metadata, so `uv` resolves its own
dependencies. Run or edit one from the repository root with:

```bash
uv run marimo edit archive/marimo/00/intro.py
uv run marimo edit archive/marimo/01/local_llms.py
```

`<nn>/layouts/*.slides.json` stores the slide layout for `marimo edit`. The
current published decks live in `slides/`; these versions include the
interactive calculators that were removed when moving to Markdown.
