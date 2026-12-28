#!/usr/bin/env node
'use strict';
// Render every .mmd in a directory to a 2x PNG: node scripts/render.js <dir> [outDir]
// Wraps mermaid-cli through npx and uses the Chrome already on the machine.
// Set CHROME_PATH if Chrome is somewhere else. Exits 1 if any diagram fails.
const { spawnSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');

const CHROME = [
  process.env.CHROME_PATH,
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/usr/bin/google-chrome',
  '/usr/bin/chromium',
  '/opt/pw-browsers/chromium',
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
].find((p) => p && fs.existsSync(p));
if (!CHROME) { console.error('render: no Chrome found, set CHROME_PATH'); process.exit(1); }

const dir = path.resolve(process.argv[2] || '.');
const out = path.resolve(process.argv[3] || dir);
const files = fs.readdirSync(dir).filter((f) => f.endsWith('.mmd')).sort();
if (!files.length) { console.error('render: no .mmd files in ' + dir); process.exit(1); }
fs.mkdirSync(out, { recursive: true });

const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'trd-render-'));
const browser = path.join(tmp, 'browser.json');
const theme = path.join(tmp, 'mermaid.json');
// Chrome refuses its sandbox as root (containers); keep the sandbox everywhere else.
const root = process.getuid && process.getuid() === 0;
fs.writeFileSync(browser, JSON.stringify({ executablePath: CHROME, args: root ? ['--no-sandbox'] : [] }));
fs.writeFileSync(theme, JSON.stringify({ theme: 'default', sequence: { useMaxWidth: false, wrap: true, width: 170 } }));

const win = process.platform === 'win32';
const q = (s) => (win ? `"${s}"` : s);
let failed = 0;
for (const f of files) {
  const png = path.join(out, f.replace(/\.mmd$/, '.png'));
  const r = spawnSync('npx', ['-y', '@mermaid-js/mermaid-cli@11', '-i', q(path.join(dir, f)), '-o', q(png),
    '-p', q(browser), '-c', q(theme), '-b', 'white', '-s', '2', '-q'], {
    encoding: 'utf8', shell: win, env: { ...process.env, PUPPETEER_SKIP_DOWNLOAD: 'true' },
  });
  if (r.status !== 0 || !fs.existsSync(png)) {
    failed++;
    console.error(`FAIL ${f}\n${r.stderr || r.error || ''}`);
    continue;
  }
  const b = fs.readFileSync(png); // PNG header holds the size
  console.log(`${path.basename(png)} ${b.readUInt32BE(16)}x${b.readUInt32BE(20)}`);
}
fs.rmSync(tmp, { recursive: true, force: true });
process.exit(failed ? 1 : 0);
