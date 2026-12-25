const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 900 } }); p.on('pageerror', e => console.log('ERR', e.message)); p.on('response', r => r.status() >= 400 && console.log(r.status(), r.url()));
  await p.goto('http://localhost:8123/index.html#pick'); await p.waitForTimeout(1500);
  for (const [w, br, buy] of [['land', 11.7, 'any'], ['land', 11.7, 'gold'], ['land', 9.3, 'any'], ['land', 9.3, 'gold'], ['land', 9.3, 'free'], ['land', 5.3, 'gold'], ['land', 13, 'sale'], ['air', 11.7, 'any'], ['air', 11.7, 'gold'], ['air', 9.3, 'free'], ['air', 5.3, 'gold'], ['air', 13, 'sale'], ['air', 2.7, 'any'], ['land', 8.3, 'mk']]) {
    await p.selectOption('[data-q=what]', w); await p.selectOption('[data-q=br]', String(br)); await p.selectOption('[data-q=buy]', buy); await p.waitForTimeout(60);
    console.log(w, br, buy, '→', (await p.$$eval('.fd', e => e.map(x => x.querySelector('.nm').textContent + ' ' + x.querySelector('.pr').textContent))).join(' | '));
  }
  // все страницы самолётов открываются без ошибок
  const ids = await p.evaluate(() => fetch('planes.json').then(r => r.json()).then(d => d.map(x => x.id.replace(/_/g, '-'))));
  const pages = await Promise.all([0, 1, 2, 3].map(async k => { const q = await b.newPage({ viewport: { width: 1280, height: 800 }, reducedMotion: 'reduce' }); q.on('pageerror', e => console.log('ERR', q.url(), e.message)); q.on('response', r => r.status() >= 400 && console.log(r.status(), r.url())); await q.goto('http://localhost:8123/index.html#hangar'); await q.waitForTimeout(800); let bad = 0; for (let i = k; i < ids.length; i += 4) { const ok = await q.evaluate(async id => { location.hash = '#p-' + id; await new Promise(r => setTimeout(r, 30)); return document.querySelector('.v-plane .v') && !/undefined|NaN|null/.test(document.querySelector('#view').innerText) && document.documentElement.scrollWidth <= innerWidth; }, ids[i]); if (!ok) { bad++; console.log('плохо', ids[i]); } } return bad; }));
  console.log('страниц', ids.length, 'плохих', pages); await b.close();
})();
