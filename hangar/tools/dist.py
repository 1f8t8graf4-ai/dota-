"""Сборка для артефакта: картинки листами (меньше файлов), остальное — как в hangar/."""
import json, os, shutil, re
from PIL import Image
S = '/home/user/dota-/hangar/'; O = '/tmp/claude-0/s/453823779606/scratchpad/dist/'; U = '/tmp/claude-0/s/453823779606/scratchpad/wt/up/'

# один крючок в app.js: где брать картинку
t = open(S + 'app.js', encoding='utf-8').read()
a = "im = (p, big) => p.img ? `img/${big ? 'b' : 's'}/${p.id}.webp` : 'img/none.svg';"
if a in t:
    t = t.replace(a, "im = (p, big) => !p.img ? 'img/none.svg' : window.PACK ? PACK.src(p.id, big) : `img/${big ? 'b' : 's'}/${p.id}.webp`;")
    x = "const load = p => { const a = new Image(); a.src = im(p, 1); return a.decode().catch(() => { }); };"
    assert x in t; t = t.replace(x, "const load = async p => { if (window.PACK) await PACK.pull(p.id, 1); const a = new Image(); a.src = im(p, 1); return a.decode().catch(() => { }); };")
    y = "n.decode ? n.decode().then(go, go) : go(); };"
    assert y in t; t = t.replace(y, "(window.PACK ? PACK.pull(p.id, 1).then(() => { n.src = im(p, 1); return n.decode(); }) : n.decode()).then(go, go); };")
    open(S + 'app.js', 'w', encoding='utf-8').write(t)

os.makedirs(O + 'img', exist_ok=True)
P = [p for p in json.load(open(S + 'planes.json', encoding='utf-8')) if p['img']]
ids = {p['id'] for p in P}; g = open(S + 'guide.js', encoding='utf-8').read()
first = re.findall(r"'([a-z0-9_\-]+)'", re.search(r"const SHOW = \[(.*?)\]", t).group(1))
first += re.findall(r"\['([a-z0-9_\-]+)', '", g[g.index('ussr: {'):]) + ['mig_25pd', 'f-104s_cb', 'po-2m'] + [p['id'] for p in P if (p['p'].get('usd') or {}).get('old')]
order = [i for i in dict.fromkeys(first) if i in ids]; order += [p['id'] for p in sorted(P, key=lambda p: -p['h']) if p['id'] not in order]
M = {}
def sheet(kind, w, h, cols, rows, q):
    n = cols * rows
    for s in range(0, len(order), n):
        part = order[s:s + n]; name = f'{kind}{s // n:02d}'; R = -(-len(part) // cols)
        im = Image.new('RGBA', (cols * w, R * h))
        for i, x in enumerate(part):
            im.paste(Image.open(f'{U}{x}.webp').convert('RGBA').resize((w, h), Image.LANCZOS), (i % cols * w, i // cols * h)); M[kind + '/' + x] = [name, i % cols * w, i // cols * h]
        im.save(f'{O}img/{name}.webp', quality=78, alpha_quality=80, method=4)
sheet('s', 440, 220, 4, 8, 76); sheet('b', 1280, 640, 2, 2, 80)
json.dump(M, open(O + 'sheets.json', 'w'), separators=(',', ':'))
for f in ('style.css', 'app.js', 'guide.js', 'keys.js', 'attack.js', 'planes.json'): shutil.copy(S + f, O + f)
shutil.copy(S + 'img/none.svg', O + 'img/none.svg')
open(O + 'pack.js', 'w', encoding='utf-8').write('''// Картинки лежат листами по 32 (мелкие) и по 4 (крупные). Вырезаем нужную и подставляем.
(function () {
  const BL = 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7', S = { s: [440, 220], b: [1280, 640] }, url = new Map(), wait = new Map(), sheet = new Map();
  const map = fetch('sheets.json').then(r => r.json());
  const pull = (id, big) => {
    const k = (big ? 'b/' : 's/') + id; if (wait.has(k)) return wait.get(k);
    const job = (async () => {
      const [f, x, y] = (await map)[k], [w, h] = S[k[0]]; if (!sheet.has(f)) sheet.set(f, fetch('img/' + f + '.webp').then(r => r.blob()).then(b => createImageBitmap(b)));
      const c = document.createElement('canvas'); c.width = w; c.height = h; c.getContext('2d').drawImage(await sheet.get(f), x, y, w, h, 0, 0, w, h);
      const b = await new Promise(r => c.toBlob(r, 'image/webp', .9)); url.set(k, URL.createObjectURL(b));
    })().catch(() => { wait.delete(k); }); wait.set(k, job); return job;
  };
  const src = (id, big) => url.get((big ? 'b/' : 's/') + id) || BL + '#' + (big ? 'b/' : 's/') + id;
  const put = async e => { const v = e.getAttribute('src'), k = v.slice(BL.length + 1), id = k.slice(2), big = k[0] === 'b'; if (big && url.has('s/' + id)) { const m = url.get('s/' + id); e.src = m; await pull(id, 1); if (e.getAttribute('src') === m && url.has(k)) e.src = url.get(k); return; } await pull(id, big); if (e.getAttribute('src') === v && url.has(k)) e.src = url.get(k); };
  const io = new IntersectionObserver(L => L.forEach(x => { if (x.isIntersecting) { io.unobserve(x.target); look(x.target, 1); } }), { rootMargin: '500px' });
  const look = (e, now) => { const v = e.getAttribute('src'); if (!v || !v.startsWith(BL + '#')) return; if (!now && e.loading === 'lazy') io.observe(e); else put(e); };
  new MutationObserver(L => L.forEach(m => { if (m.type === 'attributes') look(m.target, 1); else m.addedNodes.forEach(n => { if (n.nodeType !== 1) return; if (n.tagName === 'IMG') look(n); n.querySelectorAll('img').forEach(e => look(e)); }); })).observe(document.documentElement, { childList: true, subtree: true, attributes: true, attributeFilter: ['src'] });
  window.PACK = { src, pull };
})();
''')
h = open(S + 'index.html', encoding='utf-8').read(); assert '<script src="guide.js">' in h
open(O + 'index.html', 'w', encoding='utf-8').write(h.replace('<script src="guide.js">', '<script src="pack.js"></script>\n<script src="guide.js">', 1))
F = sorted(os.listdir(O + 'img')); print(len(F), 'файлов картинок', sum(os.path.getsize(O + 'img/' + f) for f in F) // 1024, 'КБ', F[0], F[-1], os.path.getsize(O + 'sheets.json'))
