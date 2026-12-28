---
name: claude-design
description: Create multiple HTML artboards, one HTML file each, previewed together on a zoomable, pannable design canvas. Use when the user asks for artboards, multiple HTML designs side by side, a Figma-like canvas, or visual design iteration through chat rather than PPTX.
---

# Claude Design

Deliver a visual design as a set of standalone HTML files (one per artboard) plus a `canvas.html` that loads them all side by side on a pannable, zoomable surface. The artboards are real HTML — not flattened screenshots or a slide deck.

## Workflow

1. Collect the subject, audience, artboard count, and any style references. Defaults: 3–4 artboards, 800×450 each. Preserve the user's language.
2. Copy this skill's `assets/canvas.html` into the project as `design-canvas.html`, and put one self-contained HTML file per artboard in `artboards/` next to it (e.g. `artboards/01-hero.html`). Name files by order and purpose.
3. Register each file in the `FILES` array at the bottom of `design-canvas.html`:

   ```js
   const FILES = [
     { name: 'Hero', src: 'artboards/01-hero.html' },
     { name: 'Pricing', src: 'artboards/02-pricing.html' },
   ];
   ```

4. Build one cohesive design system, then repeat its tokens (palette, type scale, spacing) in an inline `<style>` in each artboard file. Keep everything inline: CSS, SVG, and images as data URIs. A linked `base.css`, image, or font is blocked when the canvas is opened from disk, so the artboard shows up unstyled. Scripts never run in the preview. Each file must render standalone at the frame size without scrolling: `html,body{margin:0;width:800px;height:450px;overflow:hidden}`.
5. Preview in a browser when available: layout, legibility, clipping inside the frame, label accuracy, pan, zoom, fit. At minimum validate HTML/JS syntax. Open `design-canvas.html` directly; if the browser blocks local iframes, serve the folder (`python3 -m http.server`). Check the canvas itself, not only the standalone files: blocked assets fail only there.
6. Revisions: edit the artboard file, then reload the canvas. Frames you did not touch stay unchanged.

## Implementation notes

- Files are the only source of truth: no editor, no add-artboard UI, no persistence layer. Adding an artboard = adding a file + a `FILES` entry.
- Preview iframes are sandboxed with pointer events off, so canvas panning works over them; artboards are static previews (no hover/scroll/links).
- Frame size is `W × H` in `design-canvas.html`; change those two constants, and the size in each artboard, if the user wants other dimensions. All artboards share one size. `COLS` sets how many sit in a row (default 4).
- Controls: drag or scroll to pan, Ctrl/Cmd + scroll or pinch to zoom, `Fit` to show everything.
- For a clickable prototype or one self-contained file, use `mockup-canvas` instead if it is installed.
- Treat untrusted HTML as untrusted: keep the `sandbox=""` attribute. Avoid private data in deliverable HTML.
- Preserve supplied facts exactly and flag uncertainty. Prioritize legible typography at full artboard size over decoration.
