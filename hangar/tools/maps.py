# Карты для страницы «Маршрут»: респы и точки захвата из миссий игры (режим «Превосходство», РБ).
# python3 tools/maps.py <папка с *_dom.json и missions_locations.csv> → data/maps.js
import csv
import glob
import io
import json
import os
import sys

D = sys.argv[1]
names = {}
with io.open(os.path.join(D, 'missions_locations.csv'), encoding='utf-8-sig') as f:
    R = list(csv.reader(f, delimiter=';'))
ru = [i for i, h in enumerate(R[0]) if 'Russian' in h][0]
for r in R[1:]:
    if len(r) > ru:
        names[r[0]] = r[ru].replace('\\t', ' ').replace('\u00a0', ' ').strip()


def one(x):
    return x if isinstance(x, list) else [x]


out = []
for f in sorted(glob.glob(os.path.join(D, '*_dom.json'))):
    if os.path.getsize(f) < 100:
        continue
    m = json.load(open(f, encoding='utf-8'))
    q = m['mission_settings']
    A = m['areas']
    S = one(q['briefing']['part']['slide'])
    s = [z for z in S if z.get('difficulty') == 'realistic'] or S
    k = os.path.basename(f)[:-9]
    lv = os.path.basename(q['mission']['level'])[:-4]
    n = names.get('location/' + lv) or names.get(k + '/name')
    z, a, b = [], [], []
    for i in one(s[0].get('icon', [])):
        t = A.get(i['target'])
        if not t:
            continue
        x, _, y = t['tm'][3]
        if i['icontype'].startswith('basezone'):
            z.append([i['icontype'][-1], round(x), round(y), round(t['tm'][0][0] if abs(t['tm'][0][0]) > 5 else 45)])
        elif i['icontype'] == 'tank':
            (a if i['side'] == 'ally' else b).append([round(x), round(y)])
    if not n or len(z) < 2 or not a or not b:
        print('пропуск', k, n, len(z), len(a), len(b))
        continue
    out.append({'k': k, 'n': n, 'z': z, 'a': a, 'b': b})
out.sort(key=lambda o: o['n'])
p = os.path.join(os.path.dirname(__file__), '..', 'data', 'maps.js')
with open(p, 'w', encoding='utf-8') as f:
    f.write('/* Карты: точки захвата и респы из файлов игры, «Превосходство», РБ. Собирает tools/maps.py */\nwindow.WMAP=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
for o in out:
    print(o['n'], len(o['z']), len(o['a']), len(o['b']))
