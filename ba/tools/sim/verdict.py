# -*- coding: utf-8 -*-
"""Сила → «Надо» и вердикт техники (правила старого расчёта) + сверка со старыми вердиктами."""
import sys, os, math, pickle, collections, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))

def verdict(now, need):
    r, d = need / now, need - now
    if r >= 1.22 and d >= 9: return 'Имба'
    if r >= 1.1 and d >= 3.4: return 'Выгодный'
    if r <= 0.78 and d <= -12: return 'Переплата'
    if r <= 0.9 and d <= -3.4: return 'Дороговат'
    return 'Норма'

def r5(x): return int(5 * round(x / 5))

FEAT = ('оптика', 'скрытность', 'места', 'скорость', 'дым')

def _feats(x, sp):
    return [math.log(max(x.get('optics') or 1000, 500) / 1000), 1 - (x.get('stealth') or 1), (x.get('seats') or 0) / 8,
            (x['speed'] - sp) / 100, 1.0 if x['smoke'] else 0.0]

def price_all(V, w_pow=0.6, quiet=False):
    """Сила → цена: регрессия цены на силу внутри класса + надбавки, которые берёт сам мод
    (оптика, скрытность, места, скорость, дым — общие для всех классов). Потом 60% силы / 40% цены."""
    L = [x for x in V if x['pow'] is not None]
    cls = sorted(set(x['cls'] for x in L)); ci = {c: i for i, c in enumerate(cls)}
    sp = {c: statistics.mean(x['speed'] for x in L if x['cls'] == c) for c in cls}
    nf = len(FEAT)
    A = np.zeros((len(L), 2 * len(cls) + nf)); Y = np.zeros(len(L))
    for r, x in enumerate(L):
        k = ci[x['cls']]
        A[r, 2 * k] = 1; A[r, 2 * k + 1] = x['pow']
        A[r, 2 * len(cls):] = _feats(x, sp[x['cls']])
        Y[r] = math.log(x['price'])
    coef, *_ = np.linalg.lstsq(A, Y, rcond=None)
    if not quiet:
        for c in cls: print(f'{c:15s} n={sum(1 for x in L if x["cls"] == c):3d}  наклон {coef[2 * ci[c] + 1]:.2f}')
        print('надбавки:', ', '.join(f'{n} {v:+.2f}' for n, v in zip(FEAT, coef[2 * len(cls):])))
    nc = 2 * len(cls)
    fm = {c: np.mean([A[r, nc:] for r, x in enumerate(L) if x['cls'] == c], axis=0) for c in cls}
    for r, x in enumerate(L):
        k = ci[x['cls']]
        # разбор: цена по боям для машины класса со средними надбавками × надбавки этой машины
        x['pp'] = math.exp(coef[2 * k] + coef[2 * k + 1] * x['pow'] + float(fm[x['cls']] @ coef[nc:]))
        x['mult'] = {n: math.exp(coef[nc + i] * (A[r, nc + i] - fm[x['cls']][i])) for i, n in enumerate(FEAT)}
        pred = math.exp(float(A[r] @ coef))
        need = math.exp(w_pow * math.log(pred) + (1 - w_pow) * math.log(x['price']))
        if x.get('deck') and isinstance(x['deck'], int) and x['deck'] <= 3 and need > x['price']:
            need = max(x['price'], need / 1.07)      # редкая в колоде: прощаем 5–10%
        x['pred'] = pred; x['need_raw'] = need
        n5 = r5(need)
        x['need'] = n5 if abs(n5 - x['price']) >= 5 else x['price']
        x['v'] = verdict(x['price'], need)
        if x['v'] == 'Норма': x['need'] = x['price']
    return dict(zip(FEAT, [float(v) for v in coef[2 * len(cls):]]))

if __name__ == '__main__':
    R = pickle.load(open(os.path.join(HERE, sys.argv[1] if len(sys.argv) > 1 else 'power.pkl'), 'rb'))
    V = R['V']
    price_all(V)
    from paths import DIFF
    bad = set(l.split()[0] + '~' + l.split()[1] for l in open(DIFF) if l.startswith('v'))
    ok = [x for x in V if x['key'] not in bad and x['old_v'] not in (None, 'Не считал') and x['id'] != 'v628']
    sgn = lambda v: {'Имба': 2, 'Выгодный': 1, 'Норма': 0, 'Дороговат': -1, 'Переплата': -2}[v]
    same = sum(1 for x in ok if x['v'] == x['old_v'])
    near = sum(1 for x in ok if abs(sgn(x['v']) - sgn(x['old_v'])) <= 1)
    flip = [x for x in ok if sgn(x['v']) * sgn(x['old_v']) < 0]
    print(f'сверка: {len(ok)} машин; вердикт тот же {same} ({same/len(ok):.0%}), рядом (±1 ступень) {near} ({near/len(ok):.0%}), наоборот {len(flip)}')
    lr = [math.log(x['need_raw'] / x['old_need']) for x in ok if x['old_need']]
    print(f'«Надо» новое/старое: медиана {math.exp(statistics.median(lr)):.2f}, разброс ×{math.exp(statistics.pstdev(lr)):.2f}')
    cm = collections.Counter((x['old_v'], x['v']) for x in ok)
    order = ['Имба', 'Выгодный', 'Норма', 'Дороговат', 'Переплата']
    print('было \\ стало', *[o[:6] for o in order])
    for o in order: print(f'{o:10s}', *[f'{cm[(o, n)]:6d}' for n in order])
    for x in sorted(flip, key=lambda x: x['need_raw'] / x['price']):
        print('  наоборот:', x['name'], x['price'], 'было', x['old_v'], x['old_need'], '→ стало', x['v'], round(x['need_raw']), {k: round(math.exp(v)) for k, v in x['parts'].items()})
    pickle.dump(V, open(os.path.join(HERE, (sys.argv[1] if len(sys.argv) > 1 else 'power.pkl').replace('power', 'verdict')), 'wb'))
