# Reference

## build.js output

```
built mockup.html — 4 boards, 46.5 KB
```

Errors (exit 1): missing `mockup.json`, invalid JSON, no boards, missing board file, duplicate board name, mixed explicit/auto layout, note without `x`/`y`, launch board not found.

Warnings: board without `<html>`, external `<script src>`, relative `src`/`href` assets that will not resolve inside `srcdoc`.

## Why srcdoc

One deliverable file, works from `file://`, no server, no CORS surprises for the boards themselves. Cost: relative URLs inside a board resolve against `about:srcdoc`, so **any** relative asset is broken — inline it (SVG markup, `data:` URI).

Nav bridge (injected before `</body>` by build.js):

```js
document.addEventListener('click', e => {
  const a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
  const h = a.getAttribute('href') || '';
  if (/^(?:[a-z]+:|\/\/|#)/i.test(h)) return;               // external / anchor: leave alone
  const m = h.match(/^([A-Za-z0-9_.-]+)\.html?(?:[?#].*)?$/); if (!m) return;
  e.preventDefault(); parent.postMessage({ mockupNav: m[1] }, '*');
});
```

So in a board: `href="02-deploy.html"` navigates; `href="#x"` and `href="https://…"` behave normally. Board names are basenames without extension — keep filenames unique across folders.

## Sandboxing

Preview iframes use `sandbox="allow-scripts"` (no `allow-same-origin`), which is why the parent cannot read their DOM. Play mode uses the same attribute. Keep it: boards render only what they ship.

Consequence for automated checks: to click through a prototype you must temporarily add `allow-same-origin`, or drive it via `postMessage`/screenshots only.

## Screenshotting

`node scripts/shot.js <mockup.html> <out.png> [w] [h]` drives Chrome over CDP, waits for iframes, prints `{boards, zoom, notes, overflow}` and writes the PNG. Chrome's plain `--screenshot` fires before boards lay out; this script exists to avoid that.

`overflow` counts notes whose content is wider than their box — must be 0.

To click through play mode you need to read the iframe DOM, which `sandbox="allow-scripts"` forbids. For a one-off check, copy the built file and add `allow-same-origin` to both `sandbox` attributes, then drive `document.getElementById('pf').contentDocument` over CDP; delete the copy afterward.

## Layout notes

`fit()` reserves 64px at the top for the toolbar and pads the world by 70px each side. Notes above the first row (negative `y`) are included in the fit bounds — give them the width they need or they will wrap into a narrow column at the far left.

Auto layout places boards in columns of equal width (`max(w)`), stacked by height, so mixed-height screens still align on the left edge.

## Copy conventions that read as a real product

- Titles name state: "Deploy — release in progress", not "Deploy screen".
- Numbers with units and tabular figures (`142 ms`, `0.03%`, `1.24 M`).
- Timestamps relative for feeds (`12m`, `1h`), absolute mono in logs (`14:02:11`).
- IDs and versions in mono (`v3.12.1`, `INC-2291`, `9f2ad41`).
- One primary action per screen; destructive actions visually separated.
