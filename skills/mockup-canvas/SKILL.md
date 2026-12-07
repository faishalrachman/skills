---
name: mockup-canvas
description: Build multi-screen HTML mockups that ship as one self-contained file — every screen a real 1440×900 HTML page, laid out on a pannable/zoomable canvas with labels, section notes, and a "Play prototype" mode that follows links between screens. Use when the user asks for mockups, screen designs, a prototype, "like this html", UI explorations, or a clickable design canvas; also when they point at an existing mockup canvas HTML and want the same output.
---

# Mockup canvas

Output = **one offline `mockup.html`** + editable sources. Screens are real HTML documents, not screenshots. The canvas renders each inside a sandboxed `iframe[srcdoc]`, so nothing loads from the network.

## Files

```
<project>/
├─ mockup.json            # boards, titles, layout, notes, launch screen
├─ boards/01-*.html       # one self-contained HTML page per screen
├─ boards/02-*.html
└─ mockup.html            # generated, single deliverable
```

`scripts/build.js` inlines every board into `mockup.html` (template: `assets/canvas.html`). Rebuild after each edit — one command, no bundler, no deps.

## Workflow

1. **Scope.** Product, audience, screen list, and screen size (`width`/`height`, default 1440×900). Infer from the codebase/PRD/brand when not stated; state the list before building. 4–8 boards is typical; a flow (list → detail → action → confirmation) beats a pile of unrelated pages.
2. **Design system first.** Decide tokens once — palette, one accent, radii, type scale, mono font for IDs — then express them in every board through a shared `<style>` per file (self-contained; no shared CSS file, since boards are inlined).
3. **Write boards.** Each `boards/NN-name.html` is a complete document sized exactly `width × height` with `overflow:hidden`. Links between screens are plain `<a href="02-deploy.html">` — the build injects a bridge that turns those clicks into canvas navigation. Everything else (hovers, focus, fake state) is static CSS.
4. **Declare in `mockup.json`** (see below), run `node scripts/build.js <dir>`.
5. **Verify visually.** Screenshot the built file headless and inspect every board: content inside the frame, no clipping, no scrollbars, labels accurate, notes not overlapping boards.

```bash
node scripts/build.js examples/harbor          # -> examples/harbor/mockup.html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new \
  --window-size=1600,1000 --virtual-time-budget=20000 --hide-scrollbars \
  --screenshot=/tmp/canvas.png "file://$PWD/examples/harbor/mockup.html"
```

Screenshot at 2× the frame size to read text. Check each board standalone too (`.../boards/03-incident.html`) before judging the assembled canvas — iframes need a few seconds to lay out at canvas scale.

## mockup.json

```json
{
  "title": "Harbor — deploy console",
  "width": 1440, "height": 900,
  "cols": 2, "gap": 90,
  "launch": "01-overview.html",
  "out": "mockup.html",
  "boards": [
    { "file": "boards/01-overview.html", "title": "Overview — all services healthy" },
    { "file": "boards/02-deploy.html",   "title": "Deploy — release in progress", "x": 1440, "y": 0 }
  ],
  "notes": [
    { "text": "Harbor", "x": 0, "y": -230, "w": 520 },
    { "text": "One flow: detect, deploy, recover", "x": 0, "y": -160, "w": 700 }
  ]
}
```

- `boards[].title` appears above the frame and in play mode — write the screen's *state*, not just its name ("Incident — rollback offered").
- Layout: all `x`/`y` given, or none (auto-fills shortest column across `cols`). Mixed → build error.
- `notes` are big bold canvas annotations placed in world coordinates; negatives sit above the first row. Give `w` (wraps) or omit it (single line, nowrap).
- `launch` = the in-frame click the prototype starts at.

## Canvas behavior (already implemented)

Drag to pan · ⌘/Ctrl+wheel or toolbar to zoom · `Fit` / `100%` · click a board to focus it (highlight flash) · double-click or `Play prototype` to run a board full-frame with Back/Restart/Esc · links inside a running board navigate and build history.

## Board rules

- **Sized exactly.** `html,body{height:<H>px;overflow:hidden;margin:0}` and a grid shell. Do not rely on the frame scrolling.
- **Self-contained.** Inline CSS, inline SVG, data-URI images. No CDN fonts, no external `<script src>`, no relative asset paths (they die inside `srcdoc`). System font stacks only.
- **Realistic content.** Real-ish names, numbers, timestamps, version strings, copy lengths — not lorem ipsum. Density and hierarchy over decoration.
- **One state per screen.** A modal screen includes the dimmed page behind it. A loading state is a screen.
- **Legible type.** Body ≥13px, table ≥12.5px, generous line-height; when a 1440 canvas is fit to a laptop the screen sits near 50%, so keep the hierarchy coarse.
- **Nav consistency.** Same rail/header across boards, current item highlighted, links to sibling files.

## Design quality bar

Check before delivering: one accent used sparingly; spacing on a 4px grid; numbers tabular; no pure black/white panels (use tinted surfaces); no dead space that reads as a bug — either fill it or shrink the container; every status is a pill/dot with the same shape everywhere; a single obvious primary action per screen.

## Revisions

Edit a board file, rebuild, re-screenshot. Adding a screen = new file + one `boards[]` entry. Retitle = edit `mockup.json` only.

## Resources

- `scripts/build.js` — inline + layout + validate.
- `assets/canvas.html` — canvas template (`__TITLE__`, `__BOARDS_JSON__`, `__MOCKUP_JSON__`).
- `examples/harbor/` — 4-board reference output (dark deploy-console flow).
- `reference.md` — build errors, srcdoc pitfalls, checking play mode over CDP.
