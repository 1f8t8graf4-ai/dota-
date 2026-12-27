"""Копия сайта для артефакта. Две тысячи мелких файлов ужимаются в две сотни:
картинки складываются в листы p/*.webp, модели — в пачки p/g*.bin. Обратно их разбирает pack.js.
Код страниц тот же, что в hangar/. Запуск: python3 tools/dist.py <папка>"""
import base64, json, os, re, shutil, sys
from multiprocessing import Pool
from PIL import Image

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
HEAD = b'VKTK-MODELS-1\n\0\0'  # 16 байт: своя метка формата


def sheet(job):
    """лист картинок: имя, колонок, размер клетки, файлы, качество, папка"""
    name, cols, (cw, ch), files, q, out = job
    rows = -(-len(files) // cols)
    alpha = Image.open(S + files[0]).mode == 'RGBA'
    W = Image.new('RGBA' if alpha else 'RGB', (cols * cw, rows * ch))
    for i, f in enumerate(files):
        m = Image.open(S + f)
        if m.size != (cw, ch):
            m = m.resize((cw, ch), Image.LANCZOS)
        W.paste(m, (i % cols * cw, i // cols * ch))
    W.save(out + 'p/' + name + '.webp', quality=q, method=4, alpha_quality=95)


def main():
    O = sys.argv[1].rstrip('/') + '/'
    os.makedirs(O + 'p', exist_ok=True)
    for d in ('js', 'data', 'snd', 'img/v', 'img/top', 'img/h', 'img/eng/s'):
        shutil.copytree(S + d, O + d, dirs_exist_ok=True, ignore=shutil.ignore_patterns('*.md'))
    for f in ('planes.json', 'pyl.json', 'arms.json', 'ids.json', 'sets.json', 'img/ground.webp', 'img/ground.bin'):
        shutil.copy(S + f, O + f)
    os.makedirs(O + 'm/v', exist_ok=True)
    shutil.copy(S + 'm/meta.json', O + 'm/meta.json')

    # стили, шрифты внутри них
    font = lambda m: 'url(data:font/woff2;base64,' + base64.b64encode(open(S + 'fonts/' + m.group(1), 'rb').read()).decode() + ')'
    os.makedirs(O + 'css', exist_ok=True)
    open(O + 'css/fonts.css', 'w', encoding='utf-8').write(re.sub(r'url\(\.\./fonts/([\w-]+\.woff2)\)', font, open(S + 'css/fonts.css', encoding='utf-8').read()))
    shutil.copy(S + 'css/app.css', O + 'css/app.css')

    P = json.load(open(S + 'planes.json', encoding='utf-8'))
    A = json.load(open(S + 'arms.json', encoding='utf-8'))
    base = json.load(open(S + 'ids.json', encoding='utf-8'))['m']
    order = sorted(P, key=lambda p: (-p['r'], -(p.get('g') or p['h'])))
    # сначала то, что страница показывает сразу: первые ряды каждого ранга
    seen, top, rest = {}, [], []
    for p in order:
        n = seen[p['r']] = seen.get(p['r'], 0) + 1
        (top if n <= 8 else rest).append(p['id'])
    ids = top + rest

    IX, names, jobs = {}, [], []

    def sheets(prefix, files, cols, rows, cell, q):
        for k in range(0, len(files), cols * rows):
            part = files[k:k + cols * rows]
            names.append(prefix + str(k // (cols * rows)))
            for i, f in enumerate(part):
                IX[f] = [names[-1], i % cols * cell[0], i // cols * cell[1], cell[0], cell[1]]
            jobs.append((names[-1], cols, cell, part, q, O))

    sheets('s', ['img/s/%s.webp' % i for i in ids], 4, 6, (440, 220), 86)
    sheets('b', ['img/b/%s.webp' % i for i in ids], 3, 5, (880, 440), 86)
    kind = {}
    for i, a in enumerate(A):
        kind.setdefault(a['k'], []).append('img/w/%d.webp' % i)
    guns = ['img/w/' + f for f in sorted(os.listdir(S + 'img/w')) if f.startswith('g_')]
    sheets('w', [f for k in kind for f in kind[k]] + guns, 4, 7, (480, 176), 88)
    skins = {}
    for i in ids:
        skins.setdefault(base[i], []).append('m/t/%s.webp' % i)
    sheets('t', [f for t in skins.values() for f in t], 3, 3, (1024, 1024), 88)
    sheets('e', ['img/eng/' + f for f in sorted(os.listdir(S + 'img/eng')) if f.endswith('.webp')], 3, 4, (720, 450), 86)
    sheets('v', ['m/v/' + f for f in sorted(os.listdir(S + 'm/v')) if f.endswith('.webp')], 3, 2, (1024, 1024), 88)

    # модели и начинка
    buf = bytearray()
    def flush():
        nonlocal buf
        if buf:
            open(O + 'p/' + names[-1] + '.bin', 'wb').write(buf)
        buf = bytearray()
    n = 0
    for g in [['m/v/' + f for f in sorted(os.listdir(S + 'm/v')) if f.endswith('.bin')]] + [['m/g/%s.bin' % k, 'm/s/%s.bin' % k] for k in skins]:
        g = [f for f in g if os.path.exists(S + f)]
        if not buf or len(buf) + sum(os.path.getsize(S + f) for f in g) > 520_000:
            flush(); names.append('g' + str(n)); n += 1; buf = bytearray(HEAD)
        for f in g:
            b = open(S + f, 'rb').read()
            IX[f] = [names[-1], len(buf), len(b)]
            buf += b
    flush()

    # номера версий в адресах тут не нужны: у артефакта каждая версия и так своя
    c = open(O + 'js/core.js', encoding='utf-8').read()
    assert c.count("u + '?' + V") == 2
    open(O + 'js/core.js', 'w', encoding='utf-8').write(c.replace("u + '?' + V", 'u'))

    lost = [os.path.join(r, f)[len(S):] for d in ('img', 'm') for r, _, fs in os.walk(S + d) for f in fs]
    lost = [f for f in lost if f not in IX and not os.path.exists(O + f)]
    assert not lost, lost[:10]
    with Pool(4) as pool:
        pool.map(sheet, jobs, chunksize=1)

    num = {n: i for i, n in enumerate(names)}
    tree = {}
    for f, q in IX.items():
        d, x = f.rsplit('/', 1)
        tree.setdefault(d, {})[x] = [num[q[0]]] + q[1:]
    js = open(S + 'tools/pack.js', encoding='utf-8').read()
    dump = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
    open(O + 'pack.js', 'w', encoding='utf-8').write(js.replace('/*N*/[]', dump(names)).replace('/*I*/{}', dump(tree)))

    h = open(S + 'index.html', encoding='utf-8').read()
    h = re.sub(r'<link rel="preload"[^>]*>\n?', '', h)
    h = h.replace('<link rel="stylesheet" href="css/fonts.css">', '<script src="pack.js"></script>\n<link rel="stylesheet" href="css/fonts.css">', 1)
    assert 'pack.js' in h
    open(O + 'index.html', 'w', encoding='utf-8').write(h)

    L = [os.path.join(r, f) for r, _, fs in os.walk(O) for f in fs]
    print(len(L), 'файлов', sum(map(os.path.getsize, L)) // 1024, 'КБ, листов и пачек', len(names), 'самый большой', max(map(os.path.getsize, L)) // 1024, 'КБ')


if __name__ == '__main__':
    main()
