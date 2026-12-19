# -*- coding: utf-8 -*-
"""Движок боя по базе мода: урон, точность, время убийства, бои на равные очки.

Параметры (P) подобраны по замерам из игры (часть 4 старого файла):
- разброс и осколки — «снарядов на отряд Штурмовиков» (Букер 50, Брэдли 25, Эпоха 57, БМП-2, Т-90М, БМП-3);
- урон по броне — подсказки урона (12 замеров);
то, что замерами не закрыто, — в TEST (что проверить в игре).
"""
import math, functools
import numpy as np
from data import rate

P = dict(
    rho=13.5,      # разброс бойцов отряда, м
    sA=1.23,       # радиус осколков = sA × HealthAOERadius, м
    kD=0.73,       # разброс снаряда на 745 м: kD × Dispersion + R0, м
    R0=1.45,
    q=3.9,         # осколки слабеют к краю: (1 − x/A)^q
    rman=0.4,      # «прямое попадание» в бойца, м
    soldier_hp=5.0,
    miss_guided=0.1,   # управляемая ракета мимо
    tank_front=0.83,   # танковый бронебойный в лоб: урон × 0.83 × (пробитие/броня) × (пробитие/среднее пробитие пушки)
    tank_mode='fit',   # 'fit' — по замерам; 'flat' — как у автопушек (проверить в игре)
    kv=1.0,        # поправка точности по технике (проверить в игре)
    # пули и бой пехоты — подогнано по 9 боям в редакторе (23 дистанции, победитель совпал во всех):
    rb=0.4,        # шанс пули попасть в бойца = rb / R (R — разброс на этой дальности)
    R0b=1.0,       # пули: добавка к разбросу, м на 745 м
    kb=1.0,
    sup=2.0,       # огонь отряда ~ (доля живых)^2: потери ещё и прижимают
    runs=400,      # прогонов Монте-Карло по технике
)

def pen_at(a, d):
    if a['R'] <= 0: return a['pg']
    return a['pmin'] - (a['pmin'] - a['pg']) * min(1.0, d / a['R'])

def hit_dmg(a, d, T, main=False, front=True):
    """Урон одного попадания по машине T: в лоб/борт, ракеты с атакой сверху — в крышу."""
    if a['top']: return dmg_vs(a, d, T['kt'], T['ht'], False, False)
    return dmg_vs(a, d, T['kf'] if front else T['ks'], T['hf'] if front else T['hs'], main, front)

def dmg_vs(a, d, kin_arm, heat_arm, main=False, front=True):
    """Урон одного попадания по технике."""
    p = pen_at(a, d)
    if not a['kin']:
        arm = heat_arm
        return a['dmg'] * (p * p / (p * p + arm * arm) if arm else 1.0)
    arm = kin_arm
    if main and P['tank_mode'] == 'fit' and a['dmg'] >= 5:
        avg = (a['pmin'] + a['pg']) / 2 or p
        r = p / arm if arm else 9
        if front:
            if r <= 0.5: return 0.0
            return a['dmg'] * P['tank_front'] * r * p / avg
        f = 1.0 if p >= arm else (0.0 if p <= arm / 2 else 2 - arm / p)
        return a['dmg'] * f * p / avg
    if p >= arm: return a['dmg']
    if p <= arm / 2: return 0.0
    return a['dmg'] * (2 - arm / p)

def is_bullet(a): return a['name'].startswith(('InfBullet', 'Bullet'))

def radius(a, d):
    """Радиус разброса (м) на дальности d."""
    if is_bullet(a): return (P['kD'] * a['disp'] + P['R0b']) * d / 745.0
    return (P['kD'] * a['disp'] + P['R0']) * d / 745.0

def _disk_rect(a, b):
    """Доля единичного круга внутри прямоугольника |u|<a, |v|<b."""
    a = min(a, 1.0)
    if a <= 0 or b <= 0: return 0.0
    u = np.linspace(-a, a, 401)
    h = np.minimum(b, np.sqrt(np.clip(1 - u * u, 0, 1)))
    return float(np.trapezoid(2 * h, u) / math.pi)

def p_hit_veh(a, d, width, height=2.4):
    if a['guided']: return 1 - P['miss_guided']
    # разброс в плоскости земли, как у осколочных по пехоте: промах — только вбок от машины
    # (недолёт/перелёт по настильной траектории всё равно приходится в силуэт); kv — проверить в игре
    Rh = max(1e-3, radius(a, d) / P['kv'])
    return min(1.0, _disk_rect(width / 2 / Rh, 9.0))

# ---------- отряд пехоты как цель ----------
@functools.lru_cache(maxsize=None)
def _squad_shots(aoe_m, R, d0, men=8):
    """Сколько выстрелов в среднем уходит на отряд (Монте-Карло, как при подборе)."""
    if d0 <= 0.01: return float('inf')
    g = np.random.default_rng(7)
    nrun = 120; rho = P['rho'] * math.sqrt(men / 8)
    ang = g.uniform(0, 2 * np.pi, (nrun, men)); rad = rho * np.sqrt(g.uniform(0, 1, (nrun, men)))
    Pp = np.stack([rad * np.cos(ang), rad * np.sin(ang)], -1)
    hp = np.full((nrun, men), P['soldier_hp']); done = np.zeros(nrun, bool); n = np.zeros(nrun)
    A = max(aoe_m, P['rman'])
    for k in range(3000):
        alive = hp > 0; done |= ~alive.any(1)
        if done.all(): break
        w = np.cumsum(alive, 1) / np.maximum(alive.sum(1, keepdims=True), 1)
        idx = (g.uniform(size=(nrun, 1)) > w).sum(1).clip(0, men - 1)
        c = Pp[np.arange(nrun), idx]
        a2 = g.uniform(0, 2 * np.pi, nrun); r2 = R * np.sqrt(g.uniform(size=nrun))
        imp = c + np.stack([r2 * np.cos(a2), r2 * np.sin(a2)], -1)
        x = np.linalg.norm(Pp - imp[:, None], axis=2)
        f = np.clip(1 - x / A, 0, 1) ** P['q'] if aoe_m > P['rman'] else (x < A).astype(float)
        hp = np.where(done[:, None], hp, hp - d0 * f); n += ~done
    if not done.all(): return float('inf')
    return float(n.mean())

def squad_shots(a, d, shield, men=8):
    p = pen_at(a, d)
    d0 = a['dmg'] * (p * p / (p * p + shield * shield) if shield else 1.0)
    aoe = P['sA'] * a['aoe']
    R = max(0.05, radius(a, d))
    if aoe <= P['rman']:
        # пули и прямые попадания: аналитика, соседей не задевает
        rr = P['rb'] if is_bullet(a) else P['rman']   # пуля / прямое попадание трубой
        ph = min(1.0, (rr / R) ** (P['kb'] if is_bullet(a) else 2))
        hits = math.ceil(P['soldier_hp'] / d0 - 1e-9) if d0 > 0.01 else 10 ** 9
        return men * hits / ph
    # округление сетки, чтобы кэш работал
    return _squad_shots(round(aoe * 4) / 4, round(R * 4) / 4, round(d0 * 8) / 8, men)

# ---------- время убийства ----------
def _usable(a, d, tgt):
    if d > a['R'] + 1e-6 or d < a['rmin']: return False
    return a['inf'] if tgt == 'i' else a['veh']

def weapon_vs(w, tgt, d, T, front=True):
    """Лучший боеприпас оружия по цели: (урон в секунду или скорость убийства, сколько выстрелов в запасе, боеприпас)."""
    best = None
    r = rate(w) * w['n']
    for a in w['ammo']:
        if not _usable(a, d, T['k']): continue
        if T['k'] == 'i':
            s = squad_shots(a, d, T['shield'], T['men'])
            if not s or s == float('inf'): continue
            v = r / s                    # отрядов в секунду
        else:
            dm = hit_dmg(a, d, T, w['main'], front)
            if dm <= 0: continue
            ph = p_hit_veh(a, d, T['Wd'] if front else T['L'])
            v = r * ph * dm              # урон в секунду
            if a['missile'] and a['guided']:
                v = min(v, ph * dm / max(d / a['speed'], 1e-3) * w['n'])   # одна ракета в полёте на пусковую
        if best is None or v > best[0]: best = (v, a['q'], a)
    return best

def kill_time(S, T, d, front=True, maxt=600.0):
    """Время, за которое S убивает T на дальности d (ожидание; бесконечность — не убьёт)."""
    if T['k'] == 'i':
        rate_sum = 0.0; aim = 9.0; ammo_t = 0.0
        for w in S['weapons']:
            b = weapon_vs(w, T, d, T, front)
            if not b: continue
            rate_sum += b[0]; aim = min(aim, w['aim'])
        if rate_sum <= 0: return float('inf')
        t = aim + 1.0 / rate_sum
        return t if t < maxt else float('inf')
    return veh_kill(S, T, d, front, maxt)

def _ammo_order(w, T, d, front):
    """Боеприпасы оружия по цели в порядке выбора: (урон за попадание, шанс попасть, запас, боеприпас)."""
    L = []
    for a in w['ammo']:
        if not _usable(a, d, 'v'): continue
        dm = hit_dmg(a, d, T, w['main'], front)
        if dm <= 0: continue
        ph = p_hit_veh(a, d, T['Wd'] if front else T['L'], T.get('H', 2.4))
        L.append((dm, ph, a['q'], a))
    L.sort(key=lambda x: -x[0] * x[1])
    return L

def shot_events(w, T, d, front, maxt):
    """Выстрелы одного ствола: (время попадания, урон, шанс). Сначала лучший боеприпас, кончился — следующий."""
    order = _ammo_order(w, T, d, front)
    ev = []
    if not order: return ev
    m, b = w['mag'], max(1, int(round(min(w['burst'], w['mag']))))
    t = None; k = 0; inmag = 0; last_hit = 0.0
    for dm, ph, q, a in order:
        aim = a.get('aim') or w['aim']
        if t is None: t = aim
        fly = d / max(a['speed'], 1) if a['missile'] else 0.0
        for _ in range(int(q)):
            if a['missile'] and a['guided']: t = max(t, last_hit)   # одна ракета в полёте
            if t > maxt: return ev
            ev.append((t + fly, dm, ph, a['icpt'])); last_hit = t + fly
            k += 1; inmag += 1
            if inmag >= m: t += w['reload']; inmag = 0; k = 0
            elif k % b == 0: t += w['tbb']
            else: t += w['tbs']
    return ev

def veh_kill(S, T, d, front=True, maxt=600.0, stat='median'):
    ev = []
    for w in S['weapons']:
        e = shot_events(w, T, d, front, maxt)
        for _ in range(max(1, w['n'])): ev += e
    if not ev: return float('inf')
    ev.sort(key=lambda e: e[0])
    tm = np.array([e[0] for e in ev]); dm = np.array([e[1] for e in ev]); ph = np.array([e[2] for e in ev])
    n_aps, cd = T.get('aps', (0, 0))
    if n_aps:   # КАЗ сбивает ракеты: N зарядов, между перехватами — перезарядка
        last = -1e9
        for i, e in enumerate(ev):
            if e[3] and n_aps > 0 and e[0] - last >= cd:
                dm[i] = 0.0; n_aps -= 1; last = e[0]
    if (dm * ph).sum() < T['hp'] * 0.5: return float('inf')
    g = np.random.default_rng(11)
    hit = g.random((P['runs'], len(ev))) < ph
    cum = np.cumsum(hit * dm, 1)
    ok = cum >= T['hp'] - 1e-9
    first = np.where(ok.any(1), ok.argmax(1), -1)
    t = np.where(first >= 0, tm[np.maximum(first, 0)], np.inf)
    v = float(np.median(t)) if stat == 'median' else float(np.mean(t[np.isfinite(t)])) if np.isfinite(t).mean() > 0.5 else float('inf')
    return v if v <= maxt else float('inf')
