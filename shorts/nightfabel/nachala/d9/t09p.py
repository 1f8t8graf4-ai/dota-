"""Шеф плоским рисунком в середине ролика (общая шкала): находит пакет 87,6–89,6; «ШЕФ ВСЁ ЗНАЕТ» и коробка 100,7–103; «Не глядя?» 103–104,9; «Кресла не будет» 107,2–108,1. Сцены — ../d7/t09m.py."""
import t09m as q
from t09m import *
from lyudi9 import *

M9 = T_(*L7(0, -2.52, 0)) @ R_("z", 180)
_f = lambda t: 0.4 * sin(t * 2)


def _shef(v, p, P, arms):
    return Chel(v, "shef", podborodok(p, M9), dict(puzo=1.8, sheya1=1, **P), arms, svet=okna(), L=LL, rim=KANT)


def _bez(f):
    """Сцена прежнего файла без вылепленного шефа: он не рисуется, остальное как было."""
    def g(t):
        b, H = q.boss, q.Heap
        q.boss, q.Heap = (lambda *a, **k: None), Kucha
        try:
            return f(t)
        finally:
            q.boss, q.Heap = b, H
    return g


def _s(f, key, shef):
    """Прежняя сцена f без лепки + плоский шеф: shef(t, камера) → Chel."""
    f0 = _bez(f)

    def g(t):
        r = f0(t)
        n = r[-1]
        v, tq = n.r[2], kadr(t)
        m = odin((key, tq), lambda: shef(tq, f0(tq)[-1].r[2]))
        n.r[1].shade = m.ten()
        return r + [m.sloy(key, v)]

    g.build = things
    return g


def sneg(t, v):
    """Приподнял папку: под ней пакет."""
    k = Q_(back(t, *LIFT, 0.6), 40)
    an = 96 * k
    e = np.array([-0.085, -3.24, 0.796]) + np.array([0.215 * cos(rad_(an)) - 0.02 * sin(rad_(an)), -0.06, 0.012 + 0.215 * sin(rad_(an))])
    w = io_(t, LIFT[1] - 0.25, LIFT[1] + 0.10)
    p = seated(kto("shef"), z=0.52, foot=0.35, lean=13 + 5 * w + _f(t), tw=-5)
    p.look(own(M9, L7(0.05, -3.36, 0.95)), 0.5)
    p.arm("R", own(M9, L7(-0.29, -3.06, 0.850)), el=(1, -0.45, -0.1), hand="flat", dir_=(-0.30, 1, -0.12), palm=(0, 0.05, -1))
    P = dict(nod=1.6 - 0.5 * w, tilt=-0.04 + 0.05 * w, lookY=0.34, look=0.22, open=0.30 + 0.32 * w, by=-0.75 * w, browUp=1 if w > 0.5 else 0, talk=0.22 * w, dx=0.5)
    m = _shef(v, p, P, [ruka(p, M9, "R", -1, [("press", 1.0)], (-0.30, 1, -0.12), (0, 0.05, -1), pole=(-1, 0.25, -0.55))])
    ps = [("pen", 0.6), ("relax", 0.4)]
    r = ruka(p, M9, "L", 1, ps, (0.35, 0.90, -0.30), (0.55, 0.05, -0.80), pole=(1, 0.3, -0.6))
    r["W"] = np.array(L7(*e)) - shchepot(ps, r["fing"], r["back"], True)
    m.ruki([r])
    return m


def znal(t, v):
    """Ставит «ШЕФ ВСЁ ЗНАЕТ», ладонью скидывает коробку «НА ПЕНСИЮ»."""
    k = back(t, DRW[0], DRW[1], 1.0)
    P_ = T_(*vlerp(L7(0.17, -3.30, 0.80), L7(0.185, -3.42, 0.80), k)) @ R_("z", -9) @ R_("x", mix(84, 10, k))
    f = in_(t, PUSH[0], PUSH[1] - 0.14, 1.5)
    h = io_(t, at("не собирался") - 0.05, at("не собирался") + 0.2)
    p = seated(kto("shef"), z=0.52, foot=0.35, lean=9 + 3 * k + _f(t), tw=6 * f)
    p.look(own(M9, L7(0.02, -4.4, 1.30)), 0.92)
    r = io_(t, at("и на пенсию") - 0.05, PUSH[0] - 0.02)
    w = np.array([-0.215 - 0.24 * f + mix(0.175, 0.150, r) if t < PUSH[1] else -0.40, -3.20, mix(0.850, 0.905, r)])
    dR, pR = vlerp((-0.10, 1, -0.12), (0.10, 1, 0.02), r), vlerp((0, 0.05, -1), (1, -0.05, -0.15), r)
    p.arm("R", own(M9, L7(*w)), el=(1, -0.55, -0.1), hand="flat", dir_=dR, palm=pR)
    P = dict(tilt=-0.02 + 0.05 * h, nod=0.3 + 0.5 * gorb(t, PUSH[0], PUSH[0] + 0.3), open=0.42 * morg(t, A9 + 0.75), mouth="smirk" if h > 0.3 else "line", browUp=1 if h > 0.5 else 0, look=-0.30 * gorb(t, PUSH[0] - 0.15, PUSH[1] + 0.05))
    m = _shef(v, p, P, [ruka(p, M9, "R", -1, [("press", 1 - r), ("open1", r)], dR, pR, pole=(-1, 0.2, -0.5))])
    ps = [("pen", 0.5), ("relax", 0.5)]
    l = ruka(p, M9, "L", 1, ps, (0.45, 0.85, 0.15), (0.85, -0.35, -0.10), pole=(1, 0.2, -0.6))
    l["W"] = (P_ @ np.array([0.118, 0.0, 0.17, 1]))[:3] - shchepot(ps, l["fing"], l["back"], True)
    m.ruki([l])
    return m


def glyadya(t, v):
    """Показывает твой договор: «Что ж ты подмахнул не глядя?»"""
    k = back(t, B9_, B9_ + 0.26, 1.2)
    g = io_(t, LOOK - 0.15, LOOK + 0.12)
    P_ = T_(*vlerp(L7(0.24, -3.20, 0.92), L7(0.145, -3.36, 1.090), k)) @ R_("z", -7) @ R_("x", mix(40, 8, k)) @ R_("y", mix(-20, 5, k) + 1.2 * sin(t * 5))
    p = seated(kto("shef"), z=0.52, foot=0.35, lean=12 + 5 * g + _f(t), tw=4)
    p.look(own(M9, L7(0.0, -4.4, 1.36)), 0.92)
    p.arm("R", own(M9, L7(-0.20, -3.16, 0.850)), el=(1, -0.45, -0.1), hand="flat", dir_=(-0.20, 1, -0.14), palm=(0, 0.05, -1))
    op = max([sin(pi * cl((t - a + 0.07) / 0.19)) for a in SAY])
    P = dict(talk=0.75 * op, look=0.45 * (1 - io_(t, B9_ + 0.05, B9_ + 0.35)), tilt=0.04 - 0.07 * g, nod=0.2 + 0.5 * op * (1 - g) + 0.8 * g, open=0.42 * morg(t, B9_ + 0.4), by=-0.6 * g, browUp=1 if g > 0.5 else 0, furrow=0.5 * (1 - g))
    m = _shef(v, p, P, [ruka(p, M9, "R", -1, [("press", 1.0)], (-0.20, 1, -0.14), (0, 0.05, -1), pole=(-1, 0.25, -0.55))])
    ps = [("pen", 0.5), ("relax", 0.5)]
    l = ruka(p, M9, "L", 1, ps, (0.50, 0.80, 0.25), (0.85, -0.40, -0.10), pole=(1, 0.2, -0.6))
    l["W"] = (P_ @ np.array([0.100, 0.0, -0.02, 1]))[:3] - shchepot(ps, l["fing"], l["back"], True)
    m.ruki([l])
    return m


def ostalsya(t, v):
    """Кресла не будет: сидит, где сидел."""
    import t10

    a = t10.GO1 + 0.02
    g = io_(t, a, a + 0.35)
    p = seated(kto("shef"), z=0.52, foot=0.35, lean=3 - 5 * g + _f(t), tw=-3)
    p.look(own(M9, L7(0.0, -4.4, 1.32)), 0.92)
    p.arm("R", own(M9, L7(-0.22, -3.04, 0.850)), el=(1, -0.45, -0.1), hand="flat", dir_=(-0.55, 1, -0.12), palm=(0, 0.05, -1))
    p.arm("L", own(M9, L7(0.22, -3.04, 0.850)), el=(-1, -0.45, -0.1), hand="flat", dir_=(0.55, 1, -0.12), palm=(0, 0.05, -1))
    P = dict(tilt=-0.03 + 0.03 * g, nod=0.4 - 0.6 * g, mouth="smirk" if g > 0.4 else "line", open=0.40, browUp=1 if g > 0.6 else 0)
    return _shef(v, p, P, [ruka(p, M9, n, s, [("press", 1.0)], (d, 1, -0.12), (0, 0.05, -1), pole=(s, 0.25, -0.55)) for n, s, d in (("R", -1, -0.55), ("L", 1, 0.55))])


s5a, s5b, s6a, s1c = _s(q.s5a, 321, sneg), _s(q.s5b, 322, znal), _s(q.s6a, 323, glyadya), _s(q.s1c, 324, ostalsya)
