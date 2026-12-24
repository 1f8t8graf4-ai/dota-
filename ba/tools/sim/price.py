# -*- coding: utf-8 -*-
"""Цена техники по боям на равные очки (движок engine.py, данные из базы мода).

Бой X против B (закон квадратов Ланчестера): X стоит столько же, сколько B, если
    цена_X = цена_B × √(время, за которое B убивает X / время, за которое X убивает B).
Это «честная цена X против B». Среднее (геометрическое) по всем врагам, дальностям и ракурсам — сила X в очках.
Потом, как в старом расчёте: силу переводим в цену по ценам своего класса (регрессия),
смешиваем 60% силы и 40% нынешней цены, +2% за каждые 10 км/ч выше средней по классу, +10% за дым.
"""
import sys, os, math, json, pickle, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from data import inf_profile
import engine
from engine import kill_time, P
import numpy as np

CAP = 180.0                       # дольше — «не убьёт»
DV = (400, 800, 1200, 1600)       # техника против техники
DI = (200, 400, 600, 800)         # против пехоты
DA = (800, 1000, 1200, 1500)      # против расчётов ПТУР
W_FR = {True: 0.65, False: 0.35}  # в лоб / в борт
W_PART = dict(veh=0.5, inf=0.3, atgm=0.2)
INF_G = ('Обычная пехота', 'Штурмовая пехота', 'Спецназ и элита', 'Пехота с ПТУР', 'Разведка')

def smoke_of(uid, combo_names):
    from data import combos
    from mdb import resolve, ammo_of
    cb = combo_of(uid, combo_names)
    r = resolve(db, uid, cb)
    return any(a['GenerateSmoke'] for w in r['weapons'] for q, a in ammo_of(db, uid, w['Id']))

def load():
    V, I, A = [], [], []
    for u in D['units']:
        if u['k'] == 'v':
            for ci, c in enumerate(u['comps']):
                key = f"{u['id']}~{ci}"
                if key not in F: continue
                try: pr = comp_profile(u, ci)
                except Exception as e: print('нет профиля', key, e); continue
                V.append(dict(key=key, id=u['id'], ci=ci, name=u['name'] + (' · ' + c['cn'] if c['cn'] else ''), side=c['side'],
                              cls=c['type'], price=c['now'], deck=c.get('deck'), main=c.get('main'), old_need=c.get('need'),
                              old_v=c.get('verdict'), prof=pr, smoke=pr['smoke'], speed=pr['speed'], aps=pr['aps'][0], optics=pr['optics'], stealth=pr['stealth'], seats=pr['seats']))
        elif u['k'] == 'i' and u['g'] in INF_G + ('Расчёты ПТУР',):
            c = u['comps'][0]
            try: pr = inf_profile(db, int(u['id'][1:]))
            except Exception as e: continue
            if not pr['weapons']: continue
            row = dict(key=u['id'], name=u['name'], side=c['side'], price=c['now'], prof=pr, g=u['g'])
            (A if u['g'] == 'Расчёты ПТУР' else I).append(row)
    return V, I, A

def kt(S, T, d, fr):
    t = kill_time(S, T, d, fr)
    return min(max(t, 0.5), CAP)

def fair_vs(X, B, ds, fronts=(True, False)):
    """Список (лог честной цены, вес)."""
    out = []
    for d in ds:
        for fr in fronts:
            tx = kt(X['prof'], B['prof'], d, fr)
            tb = kt(B['prof'], X['prof'], d, fr)
            if tx >= CAP and tb >= CAP: continue
            out.append((math.log(B['price']) + 0.5 * math.log(tb / tx), W_FR[fr] if len(fronts) > 1 else 1.0, tx >= CAP, tb >= CAP))
    return out

def power(X, V, I, A):
    other = lambda L: [b for b in L if b['side'] != X['side']]
    parts = {}
    ev = [b for b in other(V) if b['main']]
    vs = {}    # по каждой машине врага: (средний лог честной цены, доля выигранных боёв за те же очки)
    for nm, L, ds, fr in (('veh', ev, DV, (True, False)), ('inf', other(I), DI, (True,)), ('atgm', other(A), DA, (True,))):
        acc = []
        for b in L:
            f = fair_vs(X, b, ds, fr)
            acc += f
            if nm == 'veh' and f:
                # за те же очки: не пробиваешь — проиграл; тебя не пробивают — выиграл; иначе Ланчестер
                lp = math.log(X['price'])
                def sc(x): return -1.0 if x[2] else 1.0 if x[3] else max(-1.0, min(1.0, x[0] - lp))
                w = sum(x[1] for x in f)
                vs[b['key']] = (sum(sc(x) * x[1] for x in f) / w, sum(x[1] for x in f if sc(x) > 1e-9) / w)
        if acc:
            w = sum(x[1] for x in acc)
            parts[nm] = sum(x[0] * x[1] for x in acc) / w
    tw = sum(W_PART[k] for k in parts)
    return sum(parts[k] * W_PART[k] for k in parts) / tw if tw else None, parts, vs

def _job(args):
    i, = args
    X = VV[i]
    return i, power(X, VV, II, AA)

if __name__ == '__main__':
    import multiprocessing as mp
    P['runs'] = 200
    tag = ''
    for kv in sys.argv[1:]:
        k, v = kv.split('=')
        P[k] = type(P[k])(v) if not isinstance(P[k], str) else v
        tag += '_' + kv
    VV, II, AA = load()
    print('техника', len(VV), 'пехота', len(II), 'ПТУР', len(AA))
    with mp.Pool(4) as pool:
        res = dict(pool.map(_job, [(i,) for i in range(len(VV))], chunksize=4))
    for i, (pw, parts, vs) in res.items():
        VV[i]['pow'] = pw; VV[i]['parts'] = parts; VV[i]['vs'] = vs
    for x in VV: x.pop('prof')
    for x in II + AA: x.pop('prof')
    pickle.dump(dict(V=VV, I=II, A=AA, P=dict(P)), open(os.path.join(HERE, f'power{tag}.pkl'), 'wb'))
    print('готово')
