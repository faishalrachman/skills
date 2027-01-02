# faishal-skills

[![skills.sh](https://skills.sh/b/faishalrachman/my-skills)](https://skills.sh/faishalrachman/my-skills)

Faishal's agent skills for Claude Code — for shipping small, sellable products without over-building.

These skills lean two directions: **build less** (write the minimum code that works, say it in fewer tokens) and **sell first** (find a paid-for problem, pressure-test the idea, scope the smallest version someone will pay for). They're compact, model-agnostic, and meant to be forked and tuned.

## Quickstart

**Via [skills.sh](https://skills.sh) (per-project):**

```bash
npx skills@latest add faishalrachman/my-skills
```

Select the skills and coding agents you want, and you're ready.

**Via Claude Code marketplace:**

```
/plugin marketplace add faishalrachman/my-skills
/plugin install faishal-skills
```

## Reference

### Engineering

Skills for code work.

- **[yagni](./skills/engineering/yagni/SKILL.md)** — Laziest-solution-that-works mode in caveman speak. Build the minimum code that fully solves the real task, and say it in ultracave fragments with full technical accuracy. Levels: `lite`, `full`, `ultra`. Triggers on `/yagni`, "be lazy", "simplest solution", or complaints about over-engineering.
- **[data-analytics](./skills/engineering/data-analytics/SKILL.md)** — Generic SQL analytics over any data source: remote DB via MCP, or CSV/Excel/Parquet/SQLite/local Postgres/MySQL via DuckDB. Caches a relation/field map to `data/db-relations.md` on first use, then pulls data or hunts anomalies by business logic and writes every result to `data/<slug>.md` + `.xlsx`.
- **[trd](./skills/engineering/trd/SKILL.md)** — Write a TRD from a PRD and the real code: database design, one sequence diagram per scenario, API and event contracts with owners, and changes per service. `scripts/render.js` turns Mermaid files into PNGs; the source stays in an expand below each image. Saves to Confluence as a draft or to Markdown. Triggers on `/trd`, "buatin TRD", "tech spec", "technical design".

### Product

Skills for finding, validating, and scoping what to build.

- **[find-problem](./skills/product/find-problem/SKILL.md)** — Surprise you with 5–7 monetizable B2B problem wedges, each drilled to its root cause with 5-Whys so the wedge targets the cause, not the symptom. Search-backed.
- **[product-research](./skills/product/product-research/SKILL.md)** — Research a problem into a monetizable wedge a solo technical founder can sell. Segments the pain, finds demand signals and existing pricing, ranks angles, then hands the top wedge to grilling.
- **[mvp](./skills/product/mvp/SKILL.md)** — Write a lean PRD for the smallest *sellable* version — shippable in ~2 weeks, ruthlessly cut. Anything not required to charge money is out of scope for v1.
- **[grill-business](./skills/product/grill-business/SKILL.md)** — Adversarial angel-investor pressure-test of an idea. Hunts the weakest link fastest — paying buyer, willingness to pay, distribution — and forces evidence, not vibes.
- **[grill-me](./skills/product/grill-me/SKILL.md)** — Relentless one-at-a-time interview that walks a plan or design down its decision tree, recommending an answer at each branch.
- **[grill-with-docs](./skills/product/grill-with-docs/SKILL.md)** — Grill a plan against your BRD/PRD/TRD + glossary, sharpening terminology and updating those docs inline as decisions crystallise.

### Design

Skills for visual design work.

- **[claude-design](./skills/design/claude-design/SKILL.md)** — Build multiple HTML/CSS artboards, one file each, and view them in one file with three modes: Mockup (zoomable, pannable canvas), Present (slides with a transcript, plus a linked slide-only window to share while you read) and Read (vertical scroll). The viewer ships in [`assets/canvas.html`](./skills/design/claude-design/assets/canvas.html); its look and design rules are adapted from [Hallmark](https://github.com/nutlope/hallmark). Triggers on `/claude-design`, "artboards", "multiple HTML designs side by side", "design canvas", "slides with a transcript".
- **[mockup-canvas](./skills/design/mockup-canvas/SKILL.md)** — Turn an app idea into a single offline `mockup.html`: every screen a real 1440×900 HTML page on a pannable, zoomable canvas with labels and notes, plus a "Play prototype" mode that follows links between screens. `scripts/build.js` inlines the boards, `scripts/shot.js` screenshots them headless. Triggers on "mockup", "screen designs", "prototype like this html", "design canvas".

### Writing

Skills for writing.

- **[nulis](./skills/writing/nulis/SKILL.md)** — Academic technical writing in the author's own Indonesian/English voice, calibrated from their thesis corpus plus the strongest traits of the papers they cite. Style only: topic and outline come from you. Triggers on `/nulis`, "tulis skripsi", "revisi TA", "abstrak", "write paper".
- **[writing-style](./skills/writing/writing-style/SKILL.md)** — Faishal's Indonesian style for theses, paper reviews, and technical prose, plus an AI-slop detection mode.
- **[humanizer-cs](./skills/writing/humanizer-cs/SKILL.md)** — Humanizer for computer science writing in natural Indonesian-English. CS terms stay in English. Four personas: researcher, student, speaker, website. `scripts/cek.py` flags common violations.
- **[essay-style](./skills/writing/essay-style/SKILL.md)** — Explanatory essays, video scripts, posts, and talks in the style of Ferry Irwandi's Docuvlog: one "kok bisa?" question, cause-and-effect chains, concrete numbers. Triggers on `/essay-style`.
- **[naskah-shorts](./skills/writing/naskah-shorts/SKILL.md)** — Indonesian scripts for Shorts, Reels, and TikTok where the viewer does the building: the obvious way breaks, a part fixes it, until "Selamat, kamu udah bikin truk". Three patterns with three source scripts as examples. Every factual line needs a reference that was actually opened; `scripts/cek_naskah.py` checks style, missing references, and whether each quote is on its page. Triggers on `/naskah-shorts`, "naskah shorts", "skrip reels".

### Study

Skills for a master's degree. `metodologi-riset` and `thesis-law` point to files in the private `kuliah-s2` repo, so they are only fully useful there.

- **[tugas-kuliah](./skills/study/tugas-kuliah/SKILL.md)** — LaTeX templates and workflow for course papers and slides (Indonesian or English), with source tracing and a runnable checklist. Install `humanizer-cs` alongside it: the checker calls its script.
- **[metodologi-riset](./skills/study/metodologi-riset/SKILL.md)** — Map of the Research Methodology course material.
- **[thesis-law](./skills/study/thesis-law/SKILL.md)** — Working context for the LAW thesis (ontology-guided graph retrieval of Indonesian legal provisions): locked decisions, scope, and update rules.

## Add a skill

1. `mkdir -p skills/<group>/<name>` — groups: `engineering`, `product`, `design`, `writing`, `study`
2. Write `skills/<group>/<name>/SKILL.md` with frontmatter (`name`, `description` — the description holds the trigger words).
3. Add `"./skills/<group>/<name>"` to the `skills` array in [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json).
4. List it under its group in this README.

## License

[MIT](./LICENSE)
