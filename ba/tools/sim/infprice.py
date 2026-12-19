# -*- coding: utf-8 -*-
"""Цена пехоты: бои отряд на отряд за равные очки + встречи с техникой (каждая четвёртая).

Против отряда B: ищем k — сколько отрядов B отряд X держит на равных (бой как в infb.duel, сразу для многих k).
«Честная цена X против B» = k × цена B. Против машины V — как у техники (Ланчестер по временам убийства).
Сила = среднее (геометрическое) по врагам и дальностям; дальше регрессия по классу и правила старого расчёта.
"""
import sys, os, math, pickle, collections, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from data import inf_profile
from engine import P, kill_time
import infb
import numpy as np

DI = (100, 200, 300, 400, 500, 600)
DVI = (200, 400, 600)
KS = np.exp(np.linspace(math.log(0.2), math.log(5), 25))
CAP = 180.0
FIGHT_G = ('Обычная пехота', 'Штурмовая пехота', 'Спецназ и элита', 'Пехота с ПТУР', 'Разведка')

def duel_k(A, B, d, ks=KS, dt=0.1, maxt=300.0):
    """Для каждого k: перевес X (1 отряд A) над k отрядами B: доля HP A − доля HP B в конце."""
    pa = infb.fire_plan(A, B, d); pb = infb.fire_plan(B, A, d)
    k = np.asarray(ks, float)
    hpA = np.full(k.shape, float(A['hp'])); hpB = B['hp'] * k
    amA = np.array([[p[2]] * len(k) for p in pa]).reshape(len(pa), len(k)) if pa else np.zeros((0, len(k)))
    amB = np.array([[p[2]] * len(k) for p in pb]).reshape(len(pb), len(k)) if pb else np.zeros((0, len(k)))
    sh = P['soldier_hp']; sup = P['sup']; t = 0.0
    live = np.ones(k.shape, bool)
    while t < maxt and live.any():
        fa = np.minimum(1.0, np.ceil(hpA / sh - 1e-9) / A['men']) ** sup
        fb = np.minimum(1.0, np.ceil(hpB / sh - 1e-9) / (B['men'] * k)) ** sup
        da = np.zeros(k.shape); db = np.zeros(k.shape)
        for i, (aim, v, q, n, r) in enumerate(pa):
            if t >= aim:
                on = amA[i] > 0; da += np.where(on, v * n * fa, 0); amA[i] -= np.where(on, r * dt * fa, 0)
        for i, (aim, v, q, n, r) in enumerate(pb):
            if t >= aim:
                on = amB[i] > 0; db += np.where(on, v * n * k * fb, 0); amB[i] -= np.where(on, r * dt * fb, 0)
        if t > 3 and not (da > 0).any() and not (db > 0).any(): break
        hpB = np.where(live, hpB - da * dt, hpB); hpA = np.where(live, hpA - db * dt, hpA)
        live = (hpA > 1e-6) & (hpB > 1e-6)
        t += dt
    return np.clip(hpA, 0, None) / A['hp'] - np.clip(hpB, 0, None) / (B['hp'] * k)

def even_k(A, B, d):
    m = duel_k(A, B, d)
    if (m > 0).all(): return KS[-1]
    if (m <= 0).all(): return KS[0]
    i = int(np.argmax(m <= 0))          # первый k, где X уже не выигрывает
    k0, k1, m0, m1 = KS[i - 1], KS[i], m[i - 1], m[i]
    f = m0 / (m0 - m1) if m0 != m1 else 0.5
    return math.exp(math.log(k0) + f * (math.log(k1) - math.log(k0)))

def load():
    I = []
    for u in D['units']:
        if u['k'] != 'i': continue
        c = u['comps'][0]
        try: pr = inf_profile(db, int(u['id'][1:]))
        except Exception as e: continue
        I.append(dict(key=u['id'], name=u['name'], side=c['side'], cls=u['g'], price=c['now'], deck=c.get('deck'),
                      old_need=c.get('need'), old_v=c.get('verdict'), prof=pr, speed=pr['speed']))
    V = []
    for u in D['units']:
        if u['k'] != 'v': continue
        for ci, c in enumerate(u['comps']):
            if not c.get('main') or f"{u['id']}~{ci}" not in F: continue
            V.append(dict(key=f"{u['id']}~{ci}", name=u['name'], side=c['side'], price=c['now'], prof=comp_profile(u, ci)))
    return I, V

def power(X, I, V):
    fi, fv = [], []
    if X['prof']['weapons']:
        for B in I:
            if B['side'] == X['side'] or B['cls'] not in FIGHT_G or not B['prof']['weapons']: continue
            for d in DI:
                fi.append(math.log(even_k(X['prof'], B['prof'], d) * B['price']))
    for B in V:
        if B['side'] == X['side']: continue
        for d in DVI:
            tx = min(max(kill_time(X['prof'], B['prof'], d, True), 0.5), CAP)
            tb = min(max(kill_time(B['prof'], X['prof'], d, True), 0.5), CAP)
            if tx >= CAP and tb >= CAP: continue
            fv.append(math.log(B['price']) + 0.5 * math.log(tb / tx))
    pi = statistics.mean(fi) if fi else None
    pv = statistics.mean(fv) if fv else None
    win = {d: None for d in DI}
    return pi, pv

def _job(i):
    return i, power(II[i], II, VV)

if __name__ == '__main__':
    import multiprocessing as mp
    P['runs'] = 200
    II, VV = load()
    print('пехота', len(II), 'техника', len(VV))
    with mp.Pool(4) as pool:
        res = dict(pool.map(_job, range(len(II)), chunksize=2))
    for i, (pi, pv) in res.items(): II[i]['pi'] = pi; II[i]['pv'] = pv
    for x in II: x.pop('prof')
    pickle.dump(II, open(os.path.join(HERE, 'infpower.pkl'), 'wb'))
    print('готово')
