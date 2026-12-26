"""Копия сайта для артефакта: две тысячи мелких файлов складываются в пачки p/*.bin,
pack.js достаёт из них картинки и модели. Код страниц тот же, что в hangar/.
Запуск: python3 tools/dist.py <пустая папка>"""
import base64, json, os, re, shutil, sys, urllib.parse

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
O = sys.argv[1].rstrip('/') + '/'
os.makedirs(O + 'p', exist_ok=True)

for d in ('js', 'data', 'snd'):
    shutil.copytree(S + d, O + d, dirs_exist_ok=True, ignore=shutil.ignore_patterns('*.md'))
for f in ('planes.json', 'arms.json', 'ids.json', 'sets.json'):
    shutil.copy(S + f, O + f)
os.makedirs(O + 'm', exist_ok=True)
shutil.copy(S + 'm/meta.json', O + 'm/meta.json')

# стили одним файлом, шрифты внутри него
font = lambda m: 'url(data:font/woff2;base64,' + base64.b64encode(open(S + 'fonts/' + m.group(1), 'rb').read()).decode() + ')'
os.makedirs(O + 'css', exist_ok=True)
open(O + 'css/fonts.css', 'w', encoding='utf-8').write(re.sub(r'url\(\.\./fonts/([\w-]+\.woff2)\)', font, open(S + 'css/fonts.css', encoding='utf-8').read()))
shutil.copy(S + 'css/app.css', O + 'css/app.css')

P = json.load(open(S + 'planes.json', encoding='utf-8'))
A = json.load(open(S + 'arms.json', encoding='utf-8'))
base = json.load(open(S + 'ids.json', encoding='utf-8'))['m']
order = sorted(P, key=lambda p: (-p['r'], -(p.get('g') or p['h'])))
IX, names = {}, []


def pack(prefix, groups, size):
    """группы файлов подряд, пока пачка не наберёт size байт"""
    buf, n = bytearray(), 0
    def flush():
        nonlocal buf, n
        if buf:
            open(O + 'p/' + names[-1] + '.bin', 'wb').write(buf)
        buf = bytearray()
    for g in groups:
        g = [f for f in g if os.path.exists(S + f) and f not in IX]
        if not g:
            continue
        w = sum(os.path.getsize(S + f) for f in g)
        if not buf or len(buf) + w > size:
            flush()
            names.append(prefix + str(n))
            n += 1
        for f in g:
            b = open(S + f, 'rb').read()
            IX[f] = [names[-1], len(buf), len(b)]
            buf += b
    flush()


ids = [p['id'] for p in order]
pack('s', [['img/s/%s.webp' % i] for i in ids], 190_000)
pack('b', [['img/b/%s.webp' % i] for i in ids], 460_000)
skins = {}
for i in ids:
    skins.setdefault(base[i], []).append('m/t/%s.webp' % i)
pack('m', [['m/g/%s.bin' % k, 'm/s/%s.bin' % k] + t for k, t in skins.items()], 620_000)
kind = {}
for i, a in enumerate(A):
    kind.setdefault(a['k'], []).append('img/w/%d.webp' % i)
guns = ['img/w/' + f for f in sorted(os.listdir(S + 'img/w')) if f.startswith('g_')]
pack('w', [[f] for k in kind for f in kind[k]] + [[f] for f in guns], 260_000)
pack('v', [['m/v/' + f] for f in sorted(os.listdir(S + 'm/v'))], 900_000)
pack('i', [['img/v/' + f] for f in sorted(os.listdir(S + 'img/v'))] + [['img/top/' + f] for f in sorted(os.listdir(S + 'img/top'))] + [['img/ground.webp'], ['img/ground.bin']], 700_000)

# всё ли попало
lost = [os.path.join(r, f)[len(S):] for d in ('img', 'm') for r, _, fs in os.walk(S + d) for f in fs]
lost = [f for f in lost if f not in IX and f != 'm/meta.json']
assert not lost, lost[:10]

num = {n: i for i, n in enumerate(names)}
tree = {}
for f, (n, o, l) in IX.items():
    d, x = f.rsplit('/', 1)
    tree.setdefault(d, {})[x] = [num[n], o, l]
js = open(S + 'tools/pack.js', encoding='utf-8').read()
open(O + 'pack.js', 'w', encoding='utf-8').write(js.replace('/*N*/[]', json.dumps(names, separators=(',', ':'))).replace('/*I*/{}', json.dumps(tree, ensure_ascii=False, separators=(',', ':'))))

h = open(S + 'index.html', encoding='utf-8').read()
h = re.sub(r'<link rel="preload"[^>]*>\n?', '', h)
h = h.replace('<link rel="stylesheet" href="css/fonts.css">', '<script src="pack.js"></script>\n<link rel="stylesheet" href="css/fonts.css">', 1)
assert 'pack.js' in h
open(O + 'index.html', 'w', encoding='utf-8').write(h)

L = [os.path.join(r, f) for r, _, fs in os.walk(O) for f in fs]
print(len(L), 'файлов', sum(map(os.path.getsize, L)) // 1024, 'КБ, пачек', len(names), 'самая большая', max(map(os.path.getsize, L)) // 1024, 'КБ')
