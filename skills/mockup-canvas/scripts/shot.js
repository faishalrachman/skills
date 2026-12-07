#!/usr/bin/env node
'use strict';
// Headless screenshot of a built mockup: node scripts/shot.js <mockup.html> <out.png> [width] [height]
// Uses Chrome over CDP because --screenshot alone fires before iframes finish laying out.
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const CHROME = [
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/usr/bin/google-chrome',
  '/usr/bin/chromium',
].find((p) => fs.existsSync(p));
if (!CHROME) { console.error('shot: no Chrome found'); process.exit(1); }

const file = path.resolve(process.argv[2] || 'mockup.html');
const out = path.resolve(process.argv[3] || 'shot.png');
const W = +(process.argv[4] || 1600);
const H = +(process.argv[5] || 1000);
const port = 9200 + Math.floor(Math.random() * 500);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const p = spawn(CHROME, ['--headless=new', '--disable-gpu', `--remote-debugging-port=${port}`,
    `--window-size=${W},${H}`, '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
  const kill = () => { try { p.kill(); } catch (e) {} };
  try {
    let list;
    for (let i = 0; i < 60; i++) {
      try { list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); break; }
      catch (e) { await sleep(200); }
    }
    if (!list) throw new Error('chrome did not start');
    const target = list.find((t) => t.type === 'page');
    const ws = new WebSocket(target.webSocketDebuggerUrl);
    let id = 0; const pending = new Map();
    ws.onmessage = (e) => {
      const d = JSON.parse(e.data);
      if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); }
    };
    await new Promise((r) => (ws.onopen = r));
    const send = (method, params = {}) => new Promise((r) => {
      const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params }));
    });
    const ev = async (expr) => {
      const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
      return r.result && r.result.result ? r.result.result.value : null;
    };

    await send('Page.enable');
    await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1 });
    await send('Page.navigate', { url: 'file://' + file });
    await sleep(2500);
    const stats = await ev(
      "({boards:document.querySelectorAll('.board').length," +
      "zoom:document.getElementById('zl').textContent," +
      "notes:document.querySelectorAll('.note').length," +
      "overflow:[...document.querySelectorAll('.note')].filter(n=>n.scrollWidth>n.clientWidth+1).length})"
    );
    console.log('canvas:', JSON.stringify(stats));
    const errs = await ev('window.__errs || null');
    if (errs) console.log('page errors:', errs);
    const shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(out, Buffer.from(shot.result.data, 'base64'));
    console.log('wrote ' + path.relative(process.cwd(), out));
    ws.close();
  } finally { kill(); }
})().catch((e) => { console.error('shot: ' + e.message); process.exit(1); });
