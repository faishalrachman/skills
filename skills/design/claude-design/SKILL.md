---
name: claude-design
description: Create multiple HTML artboards, one HTML file each, viewed in one canvas file with three modes - Mockup (zoomable, pannable canvas), Present (slides with a transcript) and Read (vertical scroll). Use when the user asks for artboards, multiple HTML designs side by side, a Figma-like canvas, an HTML presentation or slides with a transcript or speaker notes, a scrollable read version of a deck, or visual design iteration through chat rather than PPTX.
---

# Claude Design

Deliver a visual design as a set of standalone HTML files (one per artboard) plus a `design-canvas.html` that shows them all. The artboards are real HTML, not flattened screenshots or a PPTX.

## Modes

One canvas file, one set of artboards, three views. The viewer switches at any time and keeps their place.

| Mode | For | Shows |
|---|---|---|
| `mockup` | Comparing and iterating on designs | Every artboard on a canvas to pan and zoom |
| `present` | Speaking to an audience | One artboard at a time, transcript beside it, full screen, and a separate slide window to share |
| `read` | Reading alone, or sharing afterwards | Artboards stacked in a vertical scroll, transcript under each |

Set the opening view with `MODE`: `mockup` for screens and explorations, `present` for a talk or deck, `read` for something people read on their own. Do not ask which one unless the request is truly ambiguous. A link can open a view directly: `design-canvas.html#present-3`, `#read-2`, `#mockup`.

## Workflow

1. Collect the subject, audience, artboard count, opening mode, and any style references. Defaults: 3–4 artboards, 800×450 each. Preserve the user's language.
2. Copy this skill's `assets/canvas.html` into the project as `design-canvas.html`, and put one self-contained HTML file per artboard in `artboards/` next to it (e.g. `artboards/01-hero.html`). Name files by order and purpose.
3. Fill in the settings at the top of the script in `design-canvas.html`:

   ```js
   const FILES = [
     { name: 'Hero', src: 'artboards/01-hero.html', notes: `First paragraph of the transcript.

   Second paragraph.` },
     { name: 'Pricing', src: 'artboards/02-pricing.html' },
   ];

   const TITLE = 'Acme launch';
   const MODE = 'present';
   ```

4. Build one cohesive design system, then repeat its tokens (palette, type scale, spacing) in an inline `<style>` in each artboard file. Keep everything inline: CSS, SVG, and images as data URIs. A linked `base.css`, image, or font is blocked when the canvas is opened from disk, so the artboard shows up unstyled. Scripts never run in the preview. Each file must render standalone at the frame size without scrolling: `html,body{margin:0;width:800px;height:450px;overflow:hidden}`.
5. For `present` or `read`, write the transcript (below).
6. Preview in a browser when available, in every mode the user will use: layout, legibility, clipping inside the frame, label accuracy, transcript matching its artboard. At minimum validate HTML/JS syntax. Open `design-canvas.html` directly; if the browser blocks local iframes, serve the folder (`python3 -m http.server`). Check the canvas itself, not only the standalone files: blocked assets fail only there.
7. Revisions: edit the artboard file or its `FILES` entry, then reload. Artboards you did not touch stay unchanged.

## Transcript

`notes` is what the speaker says over that artboard, word for word, not a summary of it.

- Write for the ear, in the user's language and register. If a writing-style skill of the user's fits, follow it.
- The artboard carries what must be seen (a figure, a name, a diagram); the transcript carries the explanation. Never read the artboard aloud.
- In Read mode the same text is the article under the picture, so it must make sense without the speaker.
- Plain text only, with a blank line between paragraphs. Escape backticks and `${` inside the template string.
- Leave `notes` out for pure mockups. With no transcript anywhere, the Transcript button disappears.

## Presenting while reading the transcript

`Slide window` (or `S`) in Present opens a second window with the slide and nothing else. The first window becomes the presenter's: transcript in large type, current slide, next slide, and time elapsed. Moving in either window moves both. Tell the user how to use it when you deliver a deck:

1. Open Present, press `S`, and allow pop-ups if the browser asks.
2. In Zoom or Meet, share only the window titled "<TITLE> slides". On a projector, drag it there and press `F` in it.
3. Speak from the first window. Switching it to Mockup or Read leaves the shared slide where it is.

Without the slide window, the transcript is on the same screen as the slide: press `T` to hide it before sharing.

## Design floor

Adapted from [Hallmark](https://github.com/nutlope/hallmark) (MIT). If the `hallmark` skill is installed, use it to pick the direction, but keep the inline, fixed-size artboard format above.

- One idea per artboard, set big. The headline leads by scale, not by decoration.
- Declare every colour and font once as a token in `:root`; use only the tokens after that. One accent, used sparingly.
- Body text 4.5:1 contrast or better; large text and icons 3:1.
- No label above the headline that announces it, no tracked capitals, no strings joined with middle dots, no arrows glued to link text.
- No purple-to-blue gradient, no card inside a card, no emoji as icons, no single coloured or italic word in a headline.
- Never invent a metric, quote, logo, or testimonial. Preserve supplied facts exactly and flag uncertainty.

## Implementation notes

- Files are the only source of truth: no editor, no add-artboard UI, no persistence layer. Adding an artboard = adding a file + a `FILES` entry.
- Preview iframes are sandboxed with pointer events off; artboards are static previews (no hover/scroll/links). Keep the `sandbox=""` attribute, and avoid private data in deliverable HTML.
- Frame size is `W × H` in `design-canvas.html`; change those two constants, and the size in each artboard, if the user wants other dimensions. All artboards share one size. `COLS` sets how many sit in a row in Mockup (default 4).
- Keys: `M` `P` `R` switch modes, `T` toggles the transcript. Mockup: drag or scroll to pan, Ctrl/Cmd + scroll or pinch to zoom, `+` `-` `0`, double-click an artboard to present it. Present: arrows, Space, Page Up/Down, Home/End, click right or left on the slide, `S` slide window, `F` full screen, `Esc` back to Mockup.
- For a clickable prototype or one self-contained file, use `mockup-canvas` instead if it is installed.
