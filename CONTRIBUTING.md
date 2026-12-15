# Contributing

This repository holds the lecture decks for **FYS 3810 / FYS 8810 — Special
Curriculum in Agentic AI**. It is course material, not a software library, but
the same rules apply: small changes, reviewable diffs, and no secrets.

## Adding or editing a lecture

1. Every lecture is one file in `slides/`, named `<nn>-<slug>.md`. Copy the
   closest existing deck as a template.
2. A deck starts with the Marp frontmatter and uses `---` on its own line to
   separate slides:

   ```markdown
   ---
   marp: true
   theme: default
   paginate: true
   size: 16:9
   ---

   <!-- _class: lead -->
   <!-- _paginate: false -->

   # Lecture title

   **FYS 3810 / FYS 8810 — Special Curriculum in Agentic AI**

   UiT The Arctic University of Norway · Week N, weekday date
   Forskningsparken, room A289/B281 · 12:15–14:00
   ```

3. Register the lecture in **both** places:
   - the **Content** table in `README.md` (slides link and exercises status),
   - the lecture list in `index.html`.
4. Preview and build before committing:

   ```bash
   npm run preview
   ./scripts/build_slides.sh
   ```

## Writing conventions

- **One idea per slide.** If it needs scrolling, split it.
- **Plain Markdown first.** Tables, bullet lists, and fenced code blocks are
  all fine. Marp renders them.
- **Keep decks self-contained.** No remote fonts, scripts, or images. Put any
  local image in `slides/media/` and reference it relative to the slide; the
  build script passes `--allow-local-files`.
- **Speaker notes** go in an HTML comment at the end of a slide.
- **Placeholders are honest.** A deck that is not written yet says
  `*Slides in preparation*` and carries the planned topic in a note.
- **No secrets.** Read API keys from environment variables; never paste them
  into a slide, an output, or a commit.
- **Cite.** Papers, documentation, and model versions go on the recap slide.
  The field changes quickly; an uncited claim ages badly.
- **Be explicit about uncertainty.** Numbers in slides are estimates; say what
  they assume.

## Exercises

Exercises are listed per lecture in the README table. When an exercise sheet is
ready, create it under `exercises/` and replace **In preparation** in the table
with a link to it.

## Commits

Keep the subject line in the imperative mood (`Add lecture on evaluating
agents`) and mention the lecture file in the body when the change is localised.
