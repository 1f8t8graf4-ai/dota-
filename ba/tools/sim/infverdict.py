# -*- coding: utf-8 -*-
"""Сила пехоты → «Надо» и вердикт (правила старого расчёта, часть 3) + сверка со старыми вердиктами."""
import sys, os, math, pickle, collections, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
W_INF = {'Расчёты ПТУР': 0.2, 'Пехота с ПТУР': 0.6}   # доля боёв с пехотой; остальное — техника
WIDE = ('Расчёты ПТУР', 'Снайперы', 'ПЗРК')            # погрешность около 10 очков

def r5(x): return int(5 * round(x / 5))

def price_inf(I):
    by = collections.defaultdict(list)
    for x in I:
        if x['cls'] == 'ПЗРК': x['v'] = 'Не считал'; x['need'] = None; continue
        wi = W_INF.get(x['cls'], 0.75)
        parts = [(x['pi'], wi), (x['pv'], 1 - wi)]
        parts = [(p, w) for p, w in parts if p is not None]
        if not parts: x['v'] = 'Не считал'; x['need'] = None; continue
        x['pow'] = sum(p * w for p, w in parts) / sum(w for _, w in parts)
        by[x['cls']].append(x)
    for cls, L in by.items():
        X = np.array([x['pow'] for x in L]); Y = np.array([math.log(x['price']) for x in L])
        b, a = np.polyfit(X, Y, 1) if len(L) > 2 else (1.0, 0.0)
        b = max(b, 0.3); a = float(np.mean(Y - b * X))
        print(f'{cls:18s} n={len(L):3d}  наклон {b:.2f}')
        for x in L:
            p = x['price']; pred = math.exp(a + b * x['pow']); x['pred'] = pred
            tol = 10 if cls in WIDE else max(6.5, 0.13 * p)
            need = p + 0.8 * (pred - p)
            need = min(max(need, 0.7 * p), 1.4 * p)
            n5 = r5(need)
            if abs(pred - p) < tol or abs(n5 - p) < 5:
                x['v'] = 'Норма'; x['need'] = p; continue
            x['need'] = n5
            if n5 > p: x['v'] = 'Имба' if n5 >= 1.3 * p and n5 - p >= 10 else 'Выгодный'
            else: x['v'] = 'Переплата' if n5 <= 0.75 * p and p - n5 >= 10 else 'Дороговат'

if __name__ == '__main__':
    I = pickle.load(open(os.path.join(HERE, sys.argv[1] if len(sys.argv) > 1 else 'infpower.pkl'), 'rb'))
    price_inf(I)
    ok = [x for x in I if x['old_v'] not in (None, 'Не считал') and x['v'] != 'Не считал']
    sgn = lambda v: {'Имба': 2, 'Выгодный': 1, 'Норма': 0, 'Дороговат': -1, 'Переплата': -2}[v]
    same = sum(1 for x in ok if x['v'] == x['old_v'])
    near = sum(1 for x in ok if abs(sgn(x['v']) - sgn(x['old_v'])) <= 1)
    flip = [x for x in ok if sgn(x['v']) * sgn(x['old_v']) < 0]
    print(f'сверка: {len(ok)} отрядов; вердикт тот же {same} ({same/len(ok):.0%}), рядом (±1 ступень) {near} ({near/len(ok):.0%}), наоборот {len(flip)}')
    order = ['Имба', 'Выгодный', 'Норма', 'Дороговат', 'Переплата']
    cm = collections.Counter((x['old_v'], x['v']) for x in ok)
    print('было \\ стало', *[o[:6] for o in order])
    for o in order: print(f'{o:10s}', *[f'{cm[(o, n)]:6d}' for n in order])
    for x in flip: print('  наоборот:', x['name'], x['cls'], x['price'], 'было', x['old_v'], x['old_need'], '→', x['v'], x['need'], round(x['pred']))
    pickle.dump(I, open(os.path.join(HERE, 'infverdict.pkl'), 'wb'))
