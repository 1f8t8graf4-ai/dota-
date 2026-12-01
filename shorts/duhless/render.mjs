// node render.mjs shots t1,t2,…   |   node render.mjs video [fps] [вкладок]
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
import { spawn } from 'child_process';
import fs from 'fs';
const DIR = new URL('.', import.meta.url).pathname;
const [mode = 'shots', arg = '1', par = '4'] = process.argv.slice(2);
const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
async function page() { const p = await browser.newPage({ viewport: { width: 1080, height: 1920 } }); const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text())); await p.goto('file://' + DIR + 'scene.html'); await p.evaluate(() => window.ready); if (errs.length) { console.log('ОШИБКИ:', errs); process.exit(1); } return [p, errs]; }
async function frame(p, t) { const b64 = await p.evaluate(t => { draw(t); return document.getElementById('cv').toDataURL('image/jpeg', .94).slice(23); }, t); return Buffer.from(b64, 'base64'); }
fs.mkdirSync(DIR + 'out', { recursive: true });
if (mode === 'shots') {
  const [p, errs] = await page();
  for (const t of arg.split(',').map(Number)) fs.writeFileSync(`${DIR}out/f_${t.toFixed(2)}.jpg`, await frame(p, t));
  
} else {
  const fps = Number(arg) || 30, n = Math.ceil((await (await page())[0].evaluate(() => DUR)) * fps), P = Number(par);
  const per = Math.ceil(n / P); const t0 = Date.now();
  await Promise.all([...Array(P)].map(async (_, k) => {
    const [p, errs] = await page(); const a = k * per, b = Math.min(n, a + per);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', `${DIR}out/part${k}.mp4`]);
    for (let i = a; i < b; i++) { const buf = await frame(p, i / fps); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); if (k === 0 && i % 150 === 0) console.log(`кадр ${i}/${b} · ${((Date.now() - t0) / 1000).toFixed(0)} с`); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); if (errs.length) console.log('ОШИБКИ', k, errs.slice(0, 3));
  }));
  fs.writeFileSync(DIR + 'out/list.txt', [...Array(P)].map((_, k) => `file 'part${k}.mp4'`).join('\n'));
  console.log('готово', ((Date.now() - t0) / 1000).toFixed(0), 'с');
}
await browser.close();
