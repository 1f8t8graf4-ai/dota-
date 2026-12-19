# -*- coding: utf-8 -*-
"""Бой отряд на отряд: обе стороны стреляют одновременно, погибшие бойцы перестают стрелять.

Урон оружия по отряду (HP/с) = темп × живые стрелки × HP за выстрел;
HP за выстрел = HP отряда / «выстрелов на отряд» из движка (пули — аналитика, взрывы — Монте-Карло).
Патроны кончаются (запас на стрелка из базы), стреляют только стволы, которые достают.
"""
import sys, os, math, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import squad_shots, P, _usable
from data import rate

def _best(w, T, d):
    """Лучший боеприпас ствола по отряду T: (HP за выстрел, боеприпас)."""
    best = None
    for a in w['ammo']:
        if not _usable(a, d, 'i'): continue
        s = squad_shots(a, d, T['shield'], T['men'])
        if not s or s == float('inf'): continue
        v = T['hp'] / s
        if best is None or v > best[0]: best = (v, a)
    return best

def fire_plan(S, T, d):
    """[(начало огня, HP/с на стрелка, патронов на стрелка, стрелков)] по стволам S против T."""
    out = []
    for w in S['weapons']:
        b = _best(w, T, d)
        if not b: continue
        v, a = b
        r = rate(w)
        aim = a.get('aim') or w['aim']
        out.append([aim, r * v, float(a['q']), w['n'], r])
    return out

def duel(A, B, d, dt=0.05, maxt=600.0, nA=1, nB=1):
    """Бой nA отрядов A против nB отрядов B на d м. Возвращает (кто, сколько HP осталось у победителя в долях, время)."""
    hpA0, hpB0 = A['hp'] * nA, B['hp'] * nB
    hpA, hpB = hpA0, hpB0
    pa = fire_plan(A, B, d); pb = fire_plan(B, A, d)
    ammoA = [p[2] for p in pa]; ammoB = [p[2] for p in pb]
    t = 0.0
    while t < maxt and hpA > 1e-6 and hpB > 1e-6:
        fa = min(1.0, math.ceil(hpA / P['soldier_hp'] - 1e-9) / (A['men'] * nA))   # доля живых бойцов
        fb = min(1.0, math.ceil(hpB / P['soldier_hp'] - 1e-9) / (B['men'] * nB))
        fa, fb = fa ** P['sup'], fb ** P['sup']   # потери ещё и прижимают: стреляют реже
        da = db = 0.0
        for i, (aim, v, q, n, r) in enumerate(pa):
            if t >= aim and ammoA[i] > 0: da += v * n * nA * fa; ammoA[i] -= r * dt * fa / 1.0
        for i, (aim, v, q, n, r) in enumerate(pb):
            if t >= aim and ammoB[i] > 0: db += v * n * nB * fb; ammoB[i] -= r * dt * fb / 1.0
        if da == 0 and db == 0 and t > 3: break
        hpB -= da * dt; hpA -= db * dt; t += dt
    if hpA > 1e-6 and hpB <= 1e-6: return 'A', hpA / hpA0, t
    if hpB > 1e-6 and hpA <= 1e-6: return 'B', hpB / hpB0, t
    # никто не добил: побеждает тот, у кого больше осталось
    fa, fb = hpA / hpA0, hpB / hpB0
    return ('A', fa, t) if fa > fb else ('B', fb, t) if fb > fa else ('=', fa, t)
