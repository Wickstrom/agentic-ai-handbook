# Agentic AI

Material for the course **FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**
at UiT The Arctic University of Norway.

Agentic AI is the engineering of systems in which large language models are given
tools, memory, and the ability to plan and act over multiple steps. The course
combines short presentations with hands-on sessions, and is examined through a
project where students design, implement, and evaluate an agentic system and
analyse its results, limitations, failure modes, and ethical and security
implications.

The lectures are written as plain **Markdown** files using
[Marp](https://marp.app/). Each file is one deck; GitHub Actions renders every
deck to a standalone HTML page and publishes it on GitHub Pages.

**Slides:** [wickstrom.github.io/agentic-ai-handbook](https://wickstrom.github.io/agentic-ai-handbook/)

> **Status:** draft. Every scheduled lecture has its own deck; all but the first
> are title-slide placeholders carrying the planned topic. Exercises are being
> prepared and are listed in the table below.

## 📑 Content

Spring 2027. Lectures are held **Mondays and Tuesdays, 12:15–14:00**, in
**Forskningsparken** — room A289 on Mondays and B281 on Tuesdays. Weeks 4–7 have
a session on both days; from week 8 onwards the course meets on Tuesdays only.

| # | Week | Date | Room | Lecture | Responsible | Slides | Exercises |
|---:|---|---|---|---|---|---|---|
| 1 | 4 | Mon 25 January | A289 | [Introduction to agentic AI](slides/00-intro.md) | Benjamin, Georgios, Kristoffer | [View](https://wickstrom.github.io/agentic-ai-handbook/00-intro.html) | In preparation |
| 2 | 4 | Tue 26 January | B281 | [Local LLMs and compute](slides/01-local-llms.md) | Kristoffer | [View](https://wickstrom.github.io/agentic-ai-handbook/01-local-llms.html) | In preparation |
| 3 | 5 | Mon 1 February | A289 | [Prompting and context engineering](slides/02-prompting-context.md) | Benjamin | [View](https://wickstrom.github.io/agentic-ai-handbook/02-prompting-context.html) | In preparation |
| 4 | 5 | Tue 2 February | B281 | [Agent harnesses, tool use, and agent loops](slides/03-harnesses-tools.md) | Benjamin, Daniel (tbc) | [View](https://wickstrom.github.io/agentic-ai-handbook/03-harnesses-tools.html) | In preparation |
| 5 | 6 | Mon 8 February | A289 | [Evaluating agents](slides/04-evaluating-agents.md) | Kristoffer | [View](https://wickstrom.github.io/agentic-ai-handbook/04-evaluating-agents.html) | In preparation |
| 6 | 6 | Tue 9 February | B281 | [Frontier and open-weight models](slides/05-frontier-models.md) | Georgios | [View](https://wickstrom.github.io/agentic-ai-handbook/05-frontier-models.html) | In preparation |
| 7 | 7 | Mon 15 February | A289 | [Skills and MCP](slides/06-skills-mcp.md) | Kristoffer | [View](https://wickstrom.github.io/agentic-ai-handbook/06-skills-mcp.html) | In preparation |
| 8 | 7 | Tue 16 February | B281 | [Multi-agent systems and orchestration](slides/07-multi-agent.md) | Benjamin | [View](https://wickstrom.github.io/agentic-ai-handbook/07-multi-agent.html) | In preparation |
| 9 | 8 | Tue 23 February | B281 | [Cyber security](slides/08-cyber-security.md) | Georgios | [View](https://wickstrom.github.io/agentic-ai-handbook/08-cyber-security.html) | In preparation |
| 10 | 9 | Tue 2 March | B281 | [Personal assistance](slides/09-personal-assistance.md) | Georgios | [View](https://wickstrom.github.io/agentic-ai-handbook/09-personal-assistance.html) | In preparation |
| 11 | 10 | Tue 9 March | B281 | [Forming teams and planning projects](slides/10-teams-projects.md) | Georgios, Benjamin, Kristoffer | [View](https://wickstrom.github.io/agentic-ai-handbook/10-teams-projects.html) | In preparation |
| 12 | 13 | Tue 30 March | B281 | [Ethics, legal, and regulatory use](slides/11-ethics-regulation.md) | Kristoffer | [View](https://wickstrom.github.io/agentic-ai-handbook/11-ethics-regulation.html) | In preparation |
| 13 | 14 | Tue 6 April | B281 | [Advanced topics](slides/12-advanced-topics.md) | Benjamin | [View](https://wickstrom.github.io/agentic-ai-handbook/12-advanced-topics.html) | In preparation |
| 14 | 15 | Tue 13 April | B281 | [Project presentations and feedback](slides/13-project-feedback-1.md) | Georgios | [View](https://wickstrom.github.io/agentic-ai-handbook/13-project-feedback-1.html) | In preparation |
| 15 | 17 | Tue 27 April | B281 | [Project presentations and feedback](slides/14-project-feedback-2.md) | Kristoffer | [View](https://wickstrom.github.io/agentic-ai-handbook/14-project-feedback-2.html) | In preparation |

The **Lecture** column links to the Markdown source. The **Slides** link opens
the rendered deck. The **Responsible** column lists the instructor(s) for each
session; the week 4 introduction and week 10 session are shared, and Daniel's
co-teaching in week 5 is still to be confirmed. Week 11, week 12 (Easter), week
16, and the examination in week 19 have no teaching.

## 🗂 Repository layout

```
slides/
├── 00-intro.md                  # Lecture 1 — four-slide intro deck
├── 01-local-llms.md             # Lecture 2 — title-slide placeholder
└── ...                          # one file per scheduled lecture (15 total)
archive/marimo/                  # original Marimo notebooks (lectures 1–2)
index.html                       # landing page for the published site
scripts/build_slides.sh          # render every deck to _slides/ with Marp
package.json / package-lock.json # pinned Marp CLI
.github/workflows/publish-slides.yml
```

Each `slides/<name>.md` file is a Marp deck: YAML frontmatter enables Marp, and
`---` on its own line separates slides. The rendered HTML is generated at build
time and is not committed.

## ✍️ Writing and previewing slides

Edit the Markdown directly. To preview with live reload while editing:

```bash
npm ci
npm run preview          # opens slides/00-intro.md in the browser and watches it
```

Or install the **Marp for VS Code** extension and use its preview pane. Anything
valid in Markdown works, including tables, code fences and `<!-- comments -->`
for speaker notes. Marp supports `<!-- _class: lead -->` for a title slide and
`paginate: true` for slide numbers.

To build every deck to HTML and check the result locally:

```bash
./scripts/build_slides.sh
python3 -m http.server -d _slides 8000   # then open http://localhost:8000
```

The script renders each `slides/*.md` to `_slides/<name>.html` and copies
`index.html` alongside it.

## 🚀 Publishing

Every push to `main` runs `.github/workflows/publish-slides.yml`: it installs the
locked Node dependencies, runs `scripts/build_slides.sh`, and deploys `_slides/`
to GitHub Pages. Both the repository and the site are public.

## ✍️ Adding or updating a lecture

1. Create `slides/<nn>-<slug>.md` (copy a placeholder as the template).
2. Put the title, course line, and week/date on the first slide; replace
   `*Slides in preparation*` with the real content as the lecture is written.
3. Add the row to the **Content** table in this README and to the lecture list
   in `index.html`.
4. Run `./scripts/build_slides.sh` before committing.

Exercises are listed in the README table next to each lecture. When an exercise
sheet is ready, create it under `exercises/` and replace **In preparation** with
a link to it.

## 📦 Archive

`archive/marimo/` holds the original full-length Marimo notebooks for
*Introduction to agentic AI* and *Local LLMs and compute*, including their
interactive calculators. They are kept for reference and are no longer built or
published. Run one with:

```bash
uv run marimo edit archive/marimo/00/intro.py
```

See `archive/marimo/README.md` for details.

## 🙏 Acknowledgements

The course and repository layout follow the
[Pattern Recognition handbook](https://github.com/Wickstrom/pattern-recognition-handbook)
and, upstream of it, [Time Series Analysis with Python](https://github.com/FilippoMB/python-time-series-handbook).
