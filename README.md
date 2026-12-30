# Agentic AI

Material for the course **FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**
at UiT The Arctic University of Norway.

Agentic AI is the engineering of systems in which large language models are given
tools, memory, and the ability to plan and act over multiple steps. The course
combines short presentations with hands-on sessions, and is examined through a
project where students design, implement, and evaluate an agentic system and
analyse its results, limitations, failure modes, and ethical and security
implications.

> **Draft:** this handbook, its slides, and its exercises are under active
> development. Content and the schedule may change.

## 📑 Content

Spring 2027. Lectures are held **Mondays and Tuesdays, 12:15–14:00**, in
**Forskningsparken** — room A289 on Mondays and B281 on Tuesdays. Weeks 4–7 have
a session on both days; from week 8 onwards the course meets on Tuesdays only.

| Week | Date | Room | Lecture | Responsible | Exercises |
|---|---|---|---|---|---|
| 4 | Mon 25 January | A289 | [Introduction to agentic AI](https://wickstrom.github.io/agentic-ai-handbook/00-intro.html) | Benjamin, Georgios, Kristoffer | In preparation |
| 4 | Tue 26 January | B281 | [Local LLMs and compute](https://wickstrom.github.io/agentic-ai-handbook/01-local-llms.html) | Kristoffer | [Exercises](https://wickstrom.github.io/agentic-ai-handbook/exercises/01-local-llms.html) |
| 5 | Mon 1 February | A289 | [Prompting and context engineering](https://wickstrom.github.io/agentic-ai-handbook/02-prompting-context.html) | Benjamin | In preparation |
| 5 | Tue 2 February | B281 | [Agent harnesses, tool use, and agent loops](https://wickstrom.github.io/agentic-ai-handbook/03-harnesses-tools.html) | Benjamin, Daniel (tbc) | In preparation |
| 6 | Mon 8 February | A289 | [Evaluating agents](https://wickstrom.github.io/agentic-ai-handbook/04-evaluating-agents.html) | Kristoffer | [Exercises](https://wickstrom.github.io/agentic-ai-handbook/exercises/04-evaluating-agents.html) |
| 6 | Tue 9 February | B281 | [Frontier and open-weight models](https://wickstrom.github.io/agentic-ai-handbook/05-frontier-models.html) | Georgios | In preparation |
| 7 | Mon 15 February | A289 | [Skills and memory](https://wickstrom.github.io/agentic-ai-handbook/06-skills-memory.html) | Kristoffer | [Exercises](https://wickstrom.github.io/agentic-ai-handbook/exercises/06-skills-memory.html) |
| 7 | Tue 16 February | B281 | [Multi-agent systems and orchestration](https://wickstrom.github.io/agentic-ai-handbook/07-multi-agent.html) | Benjamin | In preparation |
| 8 | Tue 23 February | B281 | [Cyber security](https://wickstrom.github.io/agentic-ai-handbook/08-cyber-security.html) | Georgios | In preparation |
| 9 | Tue 2 March | B281 | [Personal assistance](https://wickstrom.github.io/agentic-ai-handbook/09-personal-assistance.html) | Georgios | In preparation |
| 10 | Tue 9 March | B281 | [Forming teams and planning projects](https://wickstrom.github.io/agentic-ai-handbook/10-teams-projects.html) | Georgios, Benjamin, Kristoffer | In preparation |
| 13 | Tue 30 March | B281 | [Ethics, legal, and regulatory use](https://wickstrom.github.io/agentic-ai-handbook/11-ethics-regulation.html) | Kristoffer | In preparation |
| 14 | Tue 6 April | B281 | [Advanced topics](https://wickstrom.github.io/agentic-ai-handbook/12-advanced-topics.html) | Benjamin | In preparation |
| 15 | Tue 13 April | B281 | [Project presentations and feedback](https://wickstrom.github.io/agentic-ai-handbook/13-project-feedback-1.html) | Georgios | In preparation |
| 17 | Tue 27 April | B281 | [Project presentations and feedback](https://wickstrom.github.io/agentic-ai-handbook/14-project-feedback-2.html) | Kristoffer | In preparation |

The **Lecture** column opens the rendered deck. The Markdown source lives in
`slides/`. The **Responsible** column lists the instructor(s) for each
session; the week 4 introduction and week 10 session are shared, and Daniel's
co-teaching in week 5 is still to be confirmed. Week 11, week 12 (Easter), week
16, and the examination in week 19 have no teaching.

## 🗂 Repository layout

```
slides/
├── 00-intro.md                  # Lecture 1 — four-slide intro deck
├── 01-local-llms.md             # Lecture 2 — local LLMs and compute
└── ...                          # one file per scheduled lecture (15 total)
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

Create `slides/<nn>-<slug>.md`, add it to the **Content** table above and to the
lecture list in `index.html`, then run `./scripts/build_slides.sh`. See
[`CONTRIBUTING.md`](CONTRIBUTING.md) for the deck template and writing
conventions.

Exercises are listed in the README table next to each lecture. When an exercise
sheet is ready, create it under `exercises/` and replace **In preparation** with
a link to it.

## 📝 Citation

If you are using this material in your courses or in your research, please
consider citing it as follows:

````bibtex
@misc{wickstrom2027agenticai,
  author       = {Kristoffer Wickstrøm and Benjamin Ricaud and Georgios Leontidis},
  title        = {Agentic AI Course},
  year         = {2027},
  howpublished = {Online},
  url          = {https://github.com/Wickstrom/agentic-ai-handbook}
}
````

This course and repository layout are inspired by the
[Pattern Recognition handbook](https://github.com/Wickstrom/pattern-recognition-handbook)
and, upstream of it, [Time Series Analysis with Python](https://github.com/FilippoMB/python-time-series-handbook)
by Filippo Maria Bianchi. If you find this repository useful, please head over
there and give them a star.

````bibtex
@misc{bianchi2024tsbook,
  author       = {Filippo Maria Bianchi},
  title        = {Time Series Analysis with Python},
  year         = {2024},
  howpublished = {Online},
  url          = {https://github.com/FilippoMB/python-time-series-handbook}
}
````
