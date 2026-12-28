---
name: claude-design
description: Create multiple HTML artboards, one HTML file each, previewed together on a zoomable, pannable design canvas. Use when the user asks for artboards, multiple HTML designs side by side, a Figma-like canvas, or visual design iteration through chat rather than PPTX.
---

# Claude Design

Deliver a visual design as a set of standalone HTML files (one per artboard) plus a `canvas.html` that loads them all side by side on a pannable, zoomable surface. The artboards are real HTML — not flattened screenshots or a slide deck.

## Workflow

1. Collect the subject, audience, artboard count, and any style references. Defaults: 3–4 artboards, 800×450 each. Preserve the user's language.
2. Copy `assets/canvas.html` into the project (repo root) as `design-canvas.html`, and put one self-contained HTML file per artboard in `artboards/` (e.g. `artboards/01-hero.html`). Name files by order and purpose.
3. Register each file in the `FILES` array at the bottom of `design-canvas.html`:

   ```js
   const FILES = [
     { name: 'Hero', src: 'artboards/01-hero.html' },
     { name: 'Pricing', src: 'artboards/02-pricing.html' },
   ];
   ```

4. Build one cohesive design system, then express it in each artboard file — inline styles or a shared `artboards/base.css` linked relatively. Each file must render standalone at 800×450 without scrolling or external network assets.
5. Preview in a browser when available: layout, legibility, clipping inside the 800×450 frame, label accuracy, pan, zoom, fit. At minimum validate HTML/JS syntax. Open `design-canvas.html` directly; if the browser blocks local iframes, serve the folder (`python3 -m http.server`).
6. Revisions: edit the artboard file, then reload the canvas. Frames you did not touch stay unchanged.

## Implementation notes

- Files are the only source of truth: no editor, no add-artboard UI, no persistence layer. Adding an artboard = adding a file + a `FILES` entry.
- Preview iframes are sandboxed with pointer events off, so canvas panning works over them; artboards are static previews (no hover/scroll/links) unless the user asks for an interactive mode.
- Frame size is `W × H` in `design-canvas.html`; change those two constants if the user wants other dimensions.
- Treat untrusted HTML as untrusted: keep the `sandbox=""` attribute. Avoid private data in deliverable HTML.
- Preserve supplied facts exactly and flag uncertainty. Prioritize legible typography at full artboard size over decoration.
