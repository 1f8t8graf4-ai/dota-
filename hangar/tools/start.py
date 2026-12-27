"""«Купил? Начни тут»: берёт комплекты из vykatka/start-6.json, проверяет их по данным игры и собирает data/start.js.
Порядок в файле — это порядок на сайте: первый комплект показываем как «С чего начать».
Проверяем точку, количество, взаимные запреты, общий вес и перекос. Ошибка в одном комплекте останавливает сборку.
Запуск: python3 tools/start.py <start-6.json>"""
import json, os, sys

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
load = lambda f: json.load(open(S + f, encoding='utf8'))
PY, PL, AR = load('pyl.json'), {p['id']: p for p in load('planes.json')}, load('arms.json')
AR = AR['a'] if isinstance(AR, dict) and 'a' in AR else AR


def check(pid, W):
    """W: [[точка, id, сколько], …]. Возвращает вес или бросает ошибку"""
    q = PY[pid]
    op = {s[0]: s[1] for s in q['s']}
    lim, by, L = q['m'], {}, {}
    for t, i, n in W:
        by.setdefault(t, []).append([i, n])
    for t, items in by.items():
        k = [n for n, o in enumerate(op.get(t, [])) if sorted(o[0]) == sorted(items)]
        assert k, f'{pid}: на точку {t} нельзя повесить {items}'
        L[t] = k[0]
    for t, k in L.items():
        o = op[t][k]
        for b in (o[3] if len(o) > 3 and o[3] else []):
            assert L.get(b[0]) != b[1], f'{pid}: точка {t} не дружит с {b[0]}'
        if len(o) > 4 and o[4]:
            assert any(L.get(d[0]) == d[1] for d in o[4]), f'{pid}: точке {t} нужна другая точка {o[4]}'
    mass = {t: op[t][k][2] for t, k in L.items()}
    left, right = sum(v for t, v in mass.items() if t < 6), sum(v for t, v in mass.items() if t > 6)
    assert not lim[0] or sum(mass.values()) <= lim[0], f'{pid}: перевес {sum(mass.values())}'
    assert not lim[3] or abs(left - right) <= lim[3], f'{pid}: перекос {left}/{right}'
    have = {w[0]: w[1] for w in PL[pid]['w']}
    for t, i, n in W:
        assert i in have, f'{pid}: нет оружия {i}'
    return sum(mass.values())


def main(src):
    out = {}
    for j in json.load(open(src, encoding='utf8')):
        pid, T = j['plane'], []
        for t in j['tasks']:
            sets = []
            for s in t['sets']:
                kg = check(pid, s['w'])
                assert s['why'] and len(s['how']) <= 4
                gd = [u for u in s['src'] if 'wiki.warthunder.com' in u and '/unit/' not in u]
                sets.append({'n': s['n'], 'y': s['why'], 'h': 1 if s.get('hard') else 0, 'u': gd[0] if gd else None, 'w': s['w'], 'kg': kg, 'who': s['who'], 'when': s['when'], 'how': s['how'],
                             'fear': s['fear'], 'need': s['need'], 'swap': s['swap']})
                print(pid, t['k'], s['n'], kg, 'кг')
            T.append({'k': t['k'], 'n': t['n'], 's': sets})
        for z in j['no']:
            assert str(z['w']) and AR[z['w']]
        out[pid] = {'t': T, 'no': [[z['w'], z['why']] for z in j['no']]}
    open(S + 'data/start.js', 'w', encoding='utf8').write(
        '/* «Купил? Начни тут». Собрано tools/start.py, руками не править */\nwindow.START=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print('машин', len(out))


if __name__ == '__main__':
    main(sys.argv[1])
