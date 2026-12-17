// Accessibility check: runs axe-core (WCAG 2.0, 2.1 and 2.2, levels A and AA) against the built site in
// headless Chrome, in light and dark mode. Fails the build on any violation.
// No browser package needed: it drives the Chrome already installed on the CI runner (or CHROME_PATH)
// over the DevTools protocol with Node's built-in WebSocket. Approved by Steven 2026-12-15 (review item N3).
//
// Pages checked: those on the v3 design. Add each internal page here once its template is redesigned.
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { spawn } from 'node:child_process';
import { join, extname } from 'node:path';
import { createRequire } from 'node:module';

const PAGES = ['/', '/about/', '/blog/', '/how-we-work/', '/industries/', '/work/', '/services/', '/services/seo/', '/services/media-production/'];
const DIST = new URL('../dist/', import.meta.url).pathname;
const require = createRequire(import.meta.url);
const AXE = await readFile(require.resolve('axe-core/axe.min.js'), 'utf8');
const CHROME = process.env.CHROME_PATH || '/usr/bin/google-chrome';
// Third-party widget (EqualBrowse) is outside our code; checked by its vendor.
const EXCLUDE = [['[class*="equalbrowsify"]'], ['[id*="equalbrowsify"]']];

const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.avif': 'image/avif', '.json': 'application/json', '.txt': 'text/plain', '.xml': 'application/xml' };
const server = createServer(async (req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (p.endsWith('/')) p += 'index.html';
  const file = join(DIST, p);
  try {
    const s = await stat(file);
    if (!s.isFile()) throw 0;
    res.writeHead(200, { 'Content-Type': types[extname(file)] ?? 'application/octet-stream' });
    res.end(await readFile(file));
  } catch { res.writeHead(404); res.end('not found'); }
}).listen(0, '127.0.0.1');
await new Promise((r) => server.once('listening', r));
const base = `http://127.0.0.1:${server.address().port}`;

const port = 9333;
const chrome = spawn(CHROME, ['--headless=new', '--no-sandbox', '--disable-gpu', `--remote-debugging-port=${port}`, '--window-size=1280,900', 'about:blank'], { stdio: 'ignore' });
let target;
for (let i = 0; i < 50 && !target; i++) {
  await new Promise((r) => setTimeout(r, 200));
  try { target = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find((t) => t.type === 'page'); } catch {}
}
if (!target) { console.error('Could not start Chrome at', CHROME); process.exit(2); }

const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
let seq = 0; const pending = new Map(); const waiters = [];
ws.onmessage = (m) => {
  const msg = JSON.parse(m.data);
  if (msg.id && pending.has(msg.id)) { pending.get(msg.id)(msg); pending.delete(msg.id); }
  else if (msg.method) waiters.filter((w) => w.method === msg.method).forEach((w) => w.resolve(msg));
};
const send = (method, params = {}) => new Promise((resolve) => { const id = ++seq; pending.set(id, resolve); ws.send(JSON.stringify({ id, method, params })); });
const once = (method) => new Promise((resolve) => { const w = { method, resolve: (m) => { waiters.splice(waiters.indexOf(w), 1); resolve(m); } }; waiters.push(w); });

await send('Page.enable');
let failures = 0;
for (const path of PAGES) {
  for (const scheme of ['light', 'dark']) {
    await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: scheme }, { name: 'prefers-reduced-motion', value: 'reduce' }] });
    const loaded = once('Page.loadEventFired');
    await send('Page.navigate', { url: base + path });
    await loaded;
    await new Promise((r) => setTimeout(r, 500));
    await send('Runtime.evaluate', { expression: AXE });
    const res = await send('Runtime.evaluate', {
      expression: `axe.run({ exclude: ${JSON.stringify(EXCLUDE)} }, { runOnly: { type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa'] } }).then(r => r.violations.map(v => ({ id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.slice(0, 5).map(n => n.target.join(' ') + ' :: ' + (n.failureSummary || '').split('\\n').slice(1, 2).join(' ')) })))`,
      awaitPromise: true, returnByValue: true,
    });
    const violations = res.result?.result?.value;
    if (!Array.isArray(violations)) { console.error(`${path} (${scheme}): axe did not run`, JSON.stringify(res.result).slice(0, 300)); failures++; continue; }
    if (violations.length === 0) { console.log(`ok   ${path} (${scheme})`); continue; }
    failures += violations.length;
    console.log(`FAIL ${path} (${scheme}): ${violations.length} rule(s)`);
    for (const v of violations) { console.log(`  - [${v.impact}] ${v.id}: ${v.help}`); v.nodes.forEach((n) => console.log(`      ${n}`)); }
  }
}
ws.close(); chrome.kill(); server.close();
if (failures) { console.error(`\n${failures} accessibility problem(s). See above.`); process.exit(1); }
console.log('\nNo axe-core violations (WCAG 2.2 A/AA).');
