// node tools/test-hits.js ширина высота "адрес,адрес" — каждая видимая кнопка, ссылка и ползунок на экране: попадает ли по ним мышь или их что‑то закрывает
const { chromium } = require('playwright');
(async () => {
  const w = +process.argv[2] || 1440, h = +process.argv[3] || 860, L = process.argv[4].split(',');
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  await Promise.all(L.map(async r => {
    const c = await b.newContext({ viewport: { width: w, height: h }, ...(w < 600 ? { hasTouch: true, isMobile: true } : {}) }), p = await c.newPage(), er = [];
    p.on('pageerror', e => er.push(e.message)); await p.goto((process.env.U || 'http://127.0.0.1:8140/') + '#' + r); await p.waitForTimeout(+process.env.MS || 9000);
    const bad = await p.evaluate(() => { const o = []; let n = 0; document.querySelectorAll('button,a[href],input,select,label,[role=slider]').forEach(e => { const q = e.getBoundingClientRect(), s = getComputedStyle(e); if (q.width < 6 || q.height < 6 || s.visibility === 'hidden' || s.pointerEvents === 'none') return; let a = e, op = 1; while (a && a !== document.body) { const z = getComputedStyle(a); op *= +z.opacity; if (z.visibility === 'hidden') op = 0; a = a.parentElement; } if (op < .15) return; const x = q.left + q.width / 2, y = q.top + q.height / 2; if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) return; n++; const t = document.elementFromPoint(x, y); if (!t || !(e.contains(t) || t.contains(e) && t.tagName === 'LABEL' || e.tagName === 'INPUT' && t.closest('label') && t.closest('label').contains(e))) o.push((e.textContent.trim() || e.getAttribute('aria-label') || e.className).slice(0, 30) + ' ← ' + (t ? t.tagName + '.' + (t.className.baseVal != null ? t.className.baseVal : t.className) : 'пусто')); }); return [n, o]; });
    console.log(w, r, 'элементов', bad[0], bad[1].length ? 'ЗАКРЫТЫ: ' + bad[1].join(' | ') : 'все доступны', er.slice(0, 2).join(' ; ')); await c.close();
  })); await b.close();
})();
