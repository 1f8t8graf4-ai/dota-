"""«Неправда, ты глядел. На его кресло. Кресла не будет, остаётся клуб»: дверь шефа открывается, в луче стоит кресло;
дверь захлопывается, на ручке повисает ключ с биркой «КЛУБ»."""
from forma import *
import kino, shef11 as Q, kab11 as K
from go import Near
from p05 import gorod
from shef11 import YD, DVW, HX, HZ

T0 = at("Неправда") - 0.05
GL = at("ты глядел")
KR = at("На его кресло")
NB = at("Кресла не")
SL = at("не будет, остаётся") + 0.03  # хлопок
KL = at("клуб. Но")
OST = at("остаётся клуб")
DUR = at("Но там") - 0.05
KY = OST + 0.30  # ключ повис на ручке
CH = np.array([0.0, -0.55, 0.0])


def ugol(t):
    """Угол двери: приоткрылась, распахнулась, захлопнулась."""
    a = 5 * io_(t, T0 + 0.02, T0 + 0.20) + 77 * io_(t, GL - 0.12, GL + 0.52)
    if t > NB - 0.06:
        a = 82 * (1 - in_(t, NB - 0.02, SL, 2.2))
    return a


def dver(X, t):
    D = Q.init()
    a = ugol(t)
    M = T_(-DVW / 2, YD + 0.03, 0) @ R_("z", a)
    n = t - SL
    X.add(D["створка"], M).add(D["ручка_"], M @ (T_(0, 0, 0)))
    k = 0 if n < 0 else 3.2 * exp(-n * 7) * sin(n * 46)
    X.add(D["табл_"], M @ T_(DVW / 2, -0.053, 1.74) @ R_("y", k))
    return M


def svet(X, t):
    """Бра в коридоре и свет кабинета, который гаснет вместе с хлопком двери."""
    o = cl(ugol(t) / 60)
    for s in (-1, 1):
        X.light((s * 0.93, YD - 0.20, 1.98), "ffcf88", 2.2, 1.05)
        X.light((s * 0.80, YD - 0.75, 1.75), "ffbc70", 3.4, 0.50)
    X.light((0.1, YD - 1.9, 2.2), "ffd8a8", 5.0, 0.62)
    if o > 0.005:
        X.light((CH[0] - 0.45, CH[1] - 1.5, 2.9), "ffe6b0", 8.0, 3.0 * o, unit(np.array([0.16, 0.50, -0.85])), 0.62)
        X.light((CH[0] + 1.1, CH[1] + 0.8, 1.7), "ff9c60", 3.4, 1.5 * o)
        X.light((CH[0] - 1.2, CH[1] + 0.6, 1.3), "8c8cff", 3.0, 0.8 * o)
        X.light((CH[0], CH[1] - 1.2, 0.5), "ffd49a", 3.0, 0.9 * o)
        X.light((0.0, YD - 0.35, 1.2), "ffd49a", 3.0, 1.0 * o)


def mir_(t, krs=True):
    D = Q.init()
    X = Heap()
    X.add(D["комната"]).add(D["коридор"])
    if krs:
        X.add(K.kreslo(), T_(*CH) @ R_("z", mix(-46, -9, io_(t, KR - 0.05, KR + 0.75))))
    X.add(D["горшок"], T_(-0.98, 0.55, 0.0) @ S_(1.25)).add(D["фикус"], T_(-0.98, 0.55, 0.36) @ S_(0.115))
    M = dver(X, t)
    svet(X, t)
    return D, X, M


def luch(t):
    """Полоса тёплого света из проёма и пылинки в ней."""

    def f(c, w, k_, *_):
        o = cl(ugol(t) / 60)
        if o <= 0.01:
            return
        F = lambda x, y, z: (lambda d: (float(w.W / 2 + w.F * d[0] / d[2]), float(w.H / 2 - w.F * d[1] / d[2])))(w.R @ (np.array([x, y, z]) - w.E))
        c.save(), c.scale(1 / k_, 1 / k_)
        A, B = F(CH[0] - 0.62, CH[1] - 1.1, 2.75), F(CH[0] - 0.22, CH[1] - 1.1, 2.75)
        P = [A, B, F(CH[0] + 0.72, CH[1] - 0.15, 0.02), F(CH[0] - 0.66, CH[1] - 0.30, 0.02)]
        w_ = float(w.F / max(0.5, CH[1] - w.E[1]))

        def G(x, y, z):  # вплотную к двери верх проёма уходит за камеру: без ближней плоскости обрезка гасила всю дымку
            d = w.R @ (np.array([x, y, z]) - w.E)
            q = w.F / max(0.03, float(d[2]))
            return max(-6000.0, min(6000.0, float(w.W / 2 + d[0] * q))), max(-6000.0, min(6000.0, float(w.H / 2 - d[1] * q)))

        c.save(), c.clipPath(poly([G(-DVW / 2, YD, 0), G(DVW / 2, YD, 0), G(DVW / 2, YD, Q.DVH), G(-DVW / 2, YD, Q.DVH)]) if w.E[1] < YD - 0.1 else rr(0, 0, w.W, w.H, 0), True)
        for g_, al in ((0.10, 0.10), (0.04, 0.10)):
            c.drawPath(poly(P), pt(sh=lin(A[0], A[1], P[2][0], P[2][1], [C("ffe9b8", al * o * 1.8), C("ffdc9c", al * o * 0.35)]), blur=g_ * w_))
        c.restore()
        if w.E[1] < YD - 0.1:  # пылинки — только в самом проёме, не поверх створки
            f_ = rad_(ugol(t))
            fx, fy = -DVW / 2 + DVW * cos(f_), YD + 0.03 + DVW * sin(f_)
            c.clipPath(poly([G(fx, fy, 0), G(DVW / 2, YD, 0), G(DVW / 2, YD, Q.DVH), G(fx, fy, Q.DVH)]), True)
        q = rnd(3)
        for i in range(70):
            x, y, z = q.uniform(-0.45, 0.5), q.uniform(YD, CH[1] - 0.2), q.uniform(0.2, 2.2)
            z = (z + 0.05 * t * q.uniform(0.3, 1.0)) % 2.2
            a, b = F(x + 0.03 * sin(t * 1.4 + i), y, z)
            c.drawCircle(a, b, q.uniform(0.8, 2.6), pt("ffe9b8", 0.55 * o * q.uniform(0.3, 1.0)))
        c.restore()

    return f


def s1(t):
    D, X, _ = mir_(t)
    a, b = io_(t, GL + 0.02, KR + 0.30), io_(t, KR + 0.1, NB + 0.05)
    E = vlerp((0.10, -6.55, 1.45), (0.03, -3.35, 1.36), a)
    A = vlerp((0.02, YD, 1.18), (0.0, CH[1], 0.67), a)
    E = vlerp(E, (0.08, -2.78, 1.24), b)
    E = np.asarray(E, "f8") + [0, 0.95 * (1 - a) * (t - T0), 0]  # к двери идём с первого кадра
    v = (E, np.asarray(A), mix(33, 38, a), 0.8 * (1 - a))
    kino.look(vin=0.40, con=0.18, sat=1.08, bloom=0.20)
    f = luch(t)
    return [gorod(v), Near((D["pl15"], X, v, ((0, -1.6, 1.0), 2.6), None, f), line=0.006, key=151)]


def kluch(X, D, t):
    """Ключ падает сверху и повисает кольцом на рычаге ручки."""
    n = t - KY
    x, y = DVW / 2 + HX - 0.070 - DVW / 2, YD + 0.03 - 0.080
    z = HZ + 0.0135
    if n < 0:
        k = in_(t, KY - 0.24, KY, 1.8)
        M = T_(x, y, z + 0.62 * (1 - k)) @ R_("y", 24 * (1 - k))
        kc, tw = -34 * (1 - k) + 22 * k, 60 * (1 - k)
    else:
        M = T_(x, y, z + 0.010 * abs(sin(n * 17)) * exp(-n * 8))
        kc, tw = 22 * exp(-n * 3.1) * cos(n * 11.5), 34 * exp(-n * 3.6) * cos(n * 9.0)
    if t > KY - 0.24:
        Q.svyazka(X, D, M @ S_(1.45), kc, tw)


def s2(t):
    D, X, M = mir_(t, krs=ugol(t) > 0.5)
    kluch(X, D, t)
    a = io_(t, SL + 0.10, KY + 0.20)
    E = vlerp((0.16, -6.20, 1.45), (0.27, -3.70, 1.03), a)
    A = vlerp((0.03, YD, 1.20), (HX - 0.082, YD - 0.05, HZ - 0.075), a)
    c_ = io_(t, KY + 0.1, DUR)
    E = E + np.array([0.02, 0.10, 0.0]) * c_
    v = (np.asarray(E) + shake(t, [(SL, 0.022, 7.0)]), np.asarray(A), mix(33, 21, a), -0.6 * (1 - a))
    kino.look(vin=0.40, con=0.18, sat=1.08, bloom=0.18)
    g = luch(t)

    def f(c, w, k_, *_):
        g(c, w, k_)
        n = t - SL
        if 0 < n < 0.7:  # пыль из-под наличника от хлопка
            F = lambda x, y, z: (lambda d: (float(w.W / 2 + w.F * d[0] / d[2]), float(w.H / 2 - w.F * d[1] / d[2])))(w.R @ (np.array([x, y, z]) - w.E))
            c.save(), c.scale(1 / k_, 1 / k_)
            q = rnd(11)
            for i in range(130):
                s = q.uniform(-1, 1)
                x, z = (s * DVW / 2, Q.DVH) if i % 2 else (DVW / 2 * (1 if s > 0 else -1), q.uniform(0.1, Q.DVH))
                vx, vz = q.normal(0, 0.35), q.uniform(-0.2, 0.5)
                a_, b_ = F(x + vx * n, YD - 0.06 - 0.5 * n * q.random(), z + vz * n - 1.6 * n * n)
                c.drawCircle(a_, b_, q.uniform(0.7, 2.4), pt("ffe0b0", 0.7 * (1 - n / 0.7)))
            c.restore()

    return [gorod(v), Near((D["pl15"], X, v, ((0, -2.6, 1.0), 2.4), None, f), line=0.006, key=152)]


def init():
    D = Q.init()
    if "pl15" not in D:
        p = Place.__new__(Place)
        p.__dict__.update(D["pl"].__dict__)
        p.tn = np.array([0.66, 0.60, 0.76, *np.asarray(D["pl"].tn)[3:]])
        p.L = unit(np.array([-0.42, -0.72, 0.55]))
        D["pl15"] = p
    return D


s1.build = s2.build = init
SHOTS = [(s1, T0, None), (s2, NB - 0.05, None)]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None
