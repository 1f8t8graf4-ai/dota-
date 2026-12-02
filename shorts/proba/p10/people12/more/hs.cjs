// Рендер кадров всех стилей huashu: node hs.mjs <film> <t> <outdir>
const { chromium } = require('playwright');
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
(async () => {
const ROOT = process.env.HOME + '/.claude/skills/huashu-art-motion/scripts/engine';
const [film, T, out] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.otf': 'font/otf', '.svg': 'image/svg+xml', '.mp3': 'audio/mpeg' };
const srv = http.createServer((q, r) => {
  const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); r.end(); return; }
  r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(r);
}).listen(0);
await new Promise(r => srv.on('listening', r));
const port = srv.address().port;
const b = await chromium.launch({ args: ['--use-gl=swiftshader'] });
const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
pg.on('pageerror', e => console.log('[pageerror]', String(e).slice(0, 200)));
await pg.goto(`http://127.0.0.1:${port}/index.html?render=1&film=${film}`);
await pg.waitForFunction('window.__ready === true || !!window.__bootFailed', null, { timeout: 180000 });
const bf = await pg.evaluate('window.__bootFailed || null');
if (bf) { console.log('boot failed', bf); process.exit(1); }
const ids = await pg.evaluate('ERAS.map(e => e.id)');
for (const id of ids) {
  try {
    const d = await pg.evaluate(async ([id, t]) => { const e = ERAS.find(x => x.id === id); if (window.prepare) await window.prepare(e.t0 + t); window.renderSolo(id, t, { counter: false }); return window.__canvas.toDataURL('image/jpeg', 0.85).split(',')[1]; }, [id, +T]);
    fs.writeFileSync(`${out}/${id}.jpg`, Buffer.from(d, 'base64'));
    console.log('ok', id);
  } catch (e) { console.log('fail', id, String(e).slice(0, 160)); }
}
await b.close(); srv.close();
})();
