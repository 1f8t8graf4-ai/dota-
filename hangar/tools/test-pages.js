// node tools/test-pages.js ширина "адрес,адрес" — ошибки, вылеты за край, битые картинки (3D отключено, чтобы было быстро)
// без списка адресов — все страницы: самолёты, оружие, пушки, моторы, фирмы, словарь
const { chromium } = require('playwright');
(async () => {
  const w = +process.argv[2] || 860, b = await chromium.launch();
  const ctx = async () => {
    const c = await b.newContext({ viewport: { width: w, height: w < 500 ? 844 : 760 } });
    await c.addInitScript(() => { localStorage.setItem('vk3_hn', '0'); const g = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (t, o) { return /webgl/.test(t) ? null : g.call(this, t, o); }; });
    return c;
  };
  let L = process.argv[3] ? process.argv[3].split(',') : null;
  if (!L) {
    const c = await ctx(), p = await c.newPage(); await p.goto('http://127.0.0.1:8140/#keys'); await p.waitForFunction(() => window.K && K.P && K.bin);
    L = await p.evaluate(() => { const e = encodeURIComponent, g = new Set(); K.P.forEach(p => p.guns.forEach(q => g.add(q[0]))); return ['home', 'planes', 'arms', 'learn', 'dict', 'keys'].concat(['t72', 'leo', 'abrams', 'pantsir', 'tung'].map(v => 'v/' + v), K.P.map(p => 'p/' + p.id), K.A.map((a, i) => 'w/' + i), [...g].map(q => 'w/g:' + e(q)), EN.map(q => 'e/' + e(q[0])), Object.keys(MK).map(q => 'f/' + e(q)), Object.keys(DICT).map(q => 'dict/' + q)); });
    await c.close();
  }
  let q = 0, bad = 0;
  const run = async () => {
    const c = await ctx();
    while (q < L.length) {
      const u = L[q++], p = await c.newPage(), er = [];
      p.on('pageerror', e => { if (!/WebGL|getExtension|null \(reading/.test(e.message)) er.push(e.message.slice(0, 200)); });
      p.on('response', r => { if (r.status() >= 400) er.push(r.status() + ' ' + decodeURIComponent(r.url().slice(22))); });
      await p.goto('http://127.0.0.1:8140/#' + u); await p.waitForTimeout(420);
      const h = await p.evaluate(async () => {
        const H = document.documentElement.scrollHeight; for (let y = 0; y < H; y += 700) { scrollTo(0, y); await new Promise(r => setTimeout(r, 10)); } await new Promise(r => setTimeout(r, 120));
        const o = [], W = innerWidth;
        document.querySelectorAll('#main *').forEach(e => { const r = e.getBoundingClientRect(); if (!r.width || r.right <= W + 2) return; for (let s = e.parentElement; s && s.id !== 'main'; s = s.parentElement) if (/auto|scroll|hidden|clip/.test(getComputedStyle(s).overflowX)) return; o.push((typeof e.className === 'string' && e.className || e.tagName) + ' ' + Math.round(r.right)); });
        return { sw: document.documentElement.scrollWidth, o: o.slice(0, 4), br: [...document.images].filter(i => i.src && i.complete && !i.naturalWidth).map(i => i.src.slice(22)).slice(0, 3), em: [...document.querySelectorAll('#main h1,#main h2,#main h3,#main p')].filter(e => /undefined|NaN|\[object/.test(e.textContent)).map(e => e.textContent.slice(0, 80)).slice(0, 3) };
      });
      const m = []; if (h.sw > w) m.push('шире: ' + h.sw); if (h.o.length) m.push('край: ' + h.o.join('; ')); if (h.br.length) m.push('картинки: ' + h.br.join(' ')); if (h.em.length) m.push('текст: ' + h.em.join(' / ')); if (er.length) m.push([...new Set(er)].slice(0, 3).join(' | '));
      if (m.length) { bad++; console.log('#' + u, m.join(' ‖ ')); }
      await p.close();
    }
    await c.close();
  };
  await Promise.all([run(), run(), run(), run()]); console.log(w + ' px: проверено ' + L.length + ', с ошибками ' + bad); await b.close(); process.exitCode = bad ? 1 : 0;
})();
