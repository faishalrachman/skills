#!/usr/bin/env node
'use strict';
// Builds a single offline mockup canvas: mockup.json + boards/*.html -> mockup.html
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(process.argv[2] || '.');
const cfgPath = path.join(ROOT, 'mockup.json');
const fail = (m) => { console.error('build: ' + m); process.exit(1); };
const warn = (m) => console.warn('warn: ' + m);

if (!fs.existsSync(cfgPath)) fail('no mockup.json in ' + ROOT);
let cfg;
try { cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8')); } catch (e) { fail('mockup.json invalid JSON: ' + e.message); }

const list = cfg.boards || [];
if (!list.length) fail('mockup.json has no boards');

const GAP = cfg.gap == null ? 80 : cfg.gap;
const COLS = Math.max(1, cfg.cols || 2);
const DEF_W = cfg.width || 1440;
const DEF_H = cfg.height || 900;

// A board that navigates elsewhere must do it with <a href="target.html"> — the bridge turns that into a message.
const BRIDGE =
  '<script>(function(){document.addEventListener("click",function(e){' +
  'var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;' +
  'var h=a.getAttribute("href")||"";' +
  'if(/^(?:[a-z]+:|\\/\\/|#)/i.test(h))return;' +
  'var m=h.match(/^([A-Za-z0-9_.-]+)\\.html?(?:[?#].*)?$/);if(!m)return;' +
  'e.preventDefault();parent.postMessage({mockupNav:m[1]},"*");},true);})();<\/script>';

const seen = new Set();
const names = [];
let html = {};

const boards = list.map((b, i) => {
  if (!b.file) fail('boards[' + i + '] has no file');
  const abs = path.resolve(ROOT, b.file);
  if (!fs.existsSync(abs)) fail('board not found: ' + b.file);
  const file = path.basename(b.file);
  const name = file.replace(/\.html?$/i, '');
  if (seen.has(name)) fail('duplicate board name: ' + name);
  seen.add(name); names.push(name);

  let src = fs.readFileSync(abs, 'utf8');
  if (!/<html[\s>]/i.test(src)) warn(b.file + ': no <html> element');
  if (/<script[^>]+src\s*=/i.test(src)) warn(b.file + ': external <script src> will not load offline');
  if (/<(?:img|link|source)[^>]+(?:src|href)\s*=\s*["'](?!data:|#|https?:|\/\/)/i.test(src))
    warn(b.file + ': relative asset paths break inside srcdoc — inline images/fonts as data: URIs');

  // Inject nav bridge right before </body> (or append if the doc is malformed).
  const at = src.toLowerCase().lastIndexOf('</body>');
  src = at === -1 ? src + BRIDGE : src.slice(0, at) + BRIDGE + src.slice(at);
  html[name] = src;

  return {
    name,
    title: b.title || name,
    w: b.w || DEF_W,
    h: b.h || DEF_H,
    x: b.x,
    y: b.y,
  };
});

// Layout: all explicit, or auto-fill shortest column.
const anySet = boards.some((b) => b.x != null || b.y != null);
const allSet = boards.every((b) => b.x != null && b.y != null);
if (anySet && !allSet) fail('set x/y on every board, or on none (mixed layout is ambiguous)');
if (!anySet) {
  const colW = Math.max.apply(null, boards.map((b) => b.w));
  const heights = Array.from({ length: Math.min(COLS, boards.length) }, () => 0);
  boards.forEach((b) => {
    let k = 0;
    heights.forEach((h, j) => { if (h < heights[k]) k = j; });
    b.x = k * (colW + GAP);
    b.y = heights[k];
    heights[k] += b.h + GAP;
  });
}

const notes = (cfg.notes || []).map((t, i) => {
  if (t.x == null || t.y == null) fail('notes[' + i + '] needs x and y');
  return { text: String(t.text || ''), x: t.x, y: t.y, w: t.w };
});

const launch = (cfg.launch || names[0] + '.html').replace(/\.html?$/i, '');
if (!seen.has(launch)) fail('launch board not found: ' + cfg.launch);

const json = (v) => JSON.stringify(v).replace(/<\/(script)/gi, '<\\/$1').replace(/<!--/g, '<\\!--');
const titleHtml = (cfg.title || 'Prototype').replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));

const tplPath = path.join(__dirname, '..', 'assets', 'canvas.html');
if (!fs.existsSync(tplPath)) fail('template missing: ' + tplPath);
const tpl = fs.readFileSync(tplPath, 'utf8');

const boardsJson = '{' + Object.keys(html).map((n) => json(n) + ':' + json(html[n])).join(',') + '}';
const meta = { title: cfg.title || 'Prototype', launch, boards, notes };

const out = tpl
  .replace('__TITLE__', titleHtml)
  .replace('__BOARDS_JSON__', boardsJson)
  .replace('__MOCKUP_JSON__', json(meta));

const outPath = path.resolve(ROOT, cfg.out || 'mockup.html');
fs.writeFileSync(outPath, out);
console.log('built ' + path.relative(ROOT, outPath) + ' — ' + boards.length + ' boards, ' + (out.length / 1024).toFixed(1) + ' KB');
