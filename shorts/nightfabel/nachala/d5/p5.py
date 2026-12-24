"""«Подпись», пункт 5: торт «С пенсией, шеф!» и папка с последним кредитом, посёлок вырастает на трёх участках, кресло шефа."""
import veshi5 as V5
from veshi5 import *
from kab import _K, boss as bossroom
import river, figura as F
from podpis import s_, e_

O7 = np.array([0.0, -95.0, 58.0])
L7 = lambda *q: O7 + np.array(q)
T0 = s_(12) - 0.10
SLAMF = s_(13, 2) + 0.02  # папка упала на слове «последний»
TV = s_(14) - 0.05
TC = s_(15) - 0.10
FLIP = s_(15, 2) + 0.02  # табличка перевернулась на слове «кресло»
CK = (0.03, -3.52, 0.791)


def inplace(k, L):
    V5.atlas()
    if k not in _K:
        _K[k] = kab.place(L)
    return _K[k]


def far(v, soft=3.0, lit=True, c=(430, 1050)):
    """Ночная Москва за стеклом кабинета шефа."""
    K = river.place()
    X = Heap()
    X.add(K["low"]).add(river.kreml(True)).add(river.bridge(True)).add(river.boat(), T_(-46, 74, 0))
    return Far((K["pl"], X, v, ((0, 110, 20), 210.0)), soft=soft, grade=wave(2701 if lit else 0, c))


def s5a(t):
    """Торт со свечами на столе шефа; на него с размаху падает папка, свечи гаснут."""
    pl = inplace("p5", (-0.46, 0.60, 0.56))
    u = t - T0
    w = cl(u / (TV - T0))
    n = t - SLAMF
    N_ = Heap()
    N_.add(bossroom(True), T_(*O7)).add(curtains(1.0, t), T_(*O7))
    N_.add(kab.chair(), T_(*L7(0.42, -2.06, 0.0)) @ R_("z", 16))
    hop = 0.030 * abs(sin(n * 15)) * exp(-n * 7) if n > 0 else 0.0
    tip = 7 * sin(n * 24) * exp(-n * 6) if n > 0 else 0.0
    M = T_(*L7(CK[0], CK[1] + 0.05 * io_(t, SLAMF, SLAMF + 0.12), CK[2] + hop)) @ R_("z", -8) @ R_("x", tip)
    N_.add(V5.cake(V5.atlas()), M)
    k = 1 - io_(t, SLAMF + 0.01, SLAMF + 0.09)
    V5.flames(N_, M, t, k, 40 * (1 - k))
    c = L7(CK[0], CK[1] - 0.05, CK[2] + 0.30)
    N_.light(c, "ffc070", 0.95, 1.15 * k * (1 + 0.08 * sin(t * 17)))
    N_.light(L7(-0.51, -3.24, 1.03), "ffe6b0", 1.15, 1.2)
    N_.light(L7(-0.45, -3.55, 1.30), "ffd9a0", 1.7, 0.50)
    N_.light(L7(0.3, -4.3, 1.9), "ffcf98", 2.2, 0.46)
    N_.light(L7(-1.6, -2.6, 3.1), "ffc487", 4.2, 0.50)
    # папка летит сверху, переворачивается и бьёт о стол перед тортом
    q = cl((t - SLAMF + 0.42) / 0.42)
    if q > 0:
        f = 1 - q**1.8
        z = 0.012 * abs(sin(n * 19)) * exp(-n * 10) if n > 0 else 0.0
        P = L7(-0.02 + 0.50 * f, -3.83 - 0.36 * f, 0.793 + 0.86 * f + z)
        N_.add(V5.folderm(V5.atlas()), T_(*P) @ R_("z", 3 + 60 * f) @ R_("x", 9 - 80 * f) @ R_("y", 46 * f))
    E = L7(mix(-0.40, -0.02, io_(u, 0, 1.7)), mix(-4.02, -4.10, w), mix(0.99, 1.10, w))
    a = L7(mix(0.02, 0.02, w), -3.52, mix(0.90, 0.88, w))
    d = io_(t, SLAMF + 0.02, SLAMF + 0.50)  # взгляд опускается на папку
    E = E * (1 - d) + L7(0.0, -4.13, 1.27) * d
    a = a * (1 - d) + L7(0.0, -3.76, 0.79) * d
    z = cl((t - TV + 0.20) / 0.20) ** 2.4  # ныряем в обложку
    E = E * (1 - z) + L7(-0.02, -3.90, 0.90) * z
    a = a * (1 - z) + L7(-0.02, -3.83, 0.80) * z
    s = shake(t, [(SLAMF, 0.016, 4.6)])
    v = (E + s, a + s * 0.7, 46, 0.0)

    def wisps(c_):  # дымок погасших свечей
        if n < 0.05:
            return
        k_ = c_.getTotalMatrix().getScaleX()
        view = View(*v[:3], int(round(W * k_)), int(round(H * k_)), v[3])
        for i, p in enumerate(V5.WICK):
            o = (M @ np.array([*p, 1.0]))[:3]
            m = 16
            h = np.linspace(0, 1, m)
            P = np.stack([o[0] + 0.006 * np.sin(h * 8 - t * 5 + i) * h + 0.012 * h, o[1] + 0 * h, o[2] + (0.05 + 0.14 * cl(n / 0.7)) * h], 1)
            x, y, dd = p2(view, k_, P)
            if dd.min() < 0.2:
                continue
            sc = 1080 / (2 * math.tan(rad_(23)) * dd[0])
            al = 0.42 * cl(n / 0.15) * (1 - cl((n - 0.5) / 0.7))
            c_.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(2.2, 2.2)))
            for j in range(m - 1):
                c_.drawLine(float(x[j]), float(y[j]), float(x[j + 1]), float(y[j + 1]), pt("e4ecff", al * (1 - h[j]), 0.005 * sc * (0.6 + 1.4 * h[j]), cap=1))
            c_.restore()

    return [far(v, 5.0), Near((pl, N_, v, (L7(0, -3.4, 0.9), 1.9)), line=0.012, key=52), wisps]


# ------------------------------------------------------------ посёлок
PL = [(-12.0, 1.5, 0), (12.0, 1.5, 1), (-12.0, 27.0, 2), (12.0, 27.0, 5), (-12.0, 52.0, 4), (12.0, 52.0, 3)]
UP = [s_(14, 1) + 0.02, s_(14, 1) + 0.16, s_(14, 2) - 0.02, s_(14, 2) + 0.14, s_(14, 3) + 0.02, s_(14, 3) + 0.16]
GT = s_(14, 5) + 0.06  # ворота упали на слове «для»


def landpl():
    if "p5v" not in _K:
        V5.atlas()
        sk, skp = night.nightsky()
        _K["p5v"] = Place(_K["a"], np.full((8, 8, 3), (30, 62, 58), "u1"), (-5, 5, 1.0), sk, skp, L=tuple(un(np.array((-0.55, -0.50, 0.62)))), fog=(58, 88, 168, 90.0, 420.0, 0.40, 60.0), far=1600.0)
    return _K["p5v"]


def s5b(t):
    """Камера опускается от вида сверху к воротам; на словах из земли по паре вылетают виллы."""
    pl = landpl()
    tx = V5.atlas()
    X = Heap()
    X.add(V5.land(tx))
    for i, ((x, y, v), a) in enumerate(zip(PL, UP)):
        k = pop(t, a, 0.34, 1.5)
        if k > 0.01:
            X.add(V5.villa(tx, v), T_(x, y, 0.03) @ S_(0.55 + 0.45 * min(k, 1.0), 0.55 + 0.45 * min(k, 1.0), k))
            if i < 4:
                X.light((x, y - 6.0, 2.4), "ffb85c", 12.0, 0.75 * min(k, 1))
        b = (t - a) / 0.62
        if 0 < b < 1:
            q = rnd(40 + i)
            for j in range(16):
                f = 2 * pi * j / 16 + q.uniform(-0.2, 0.2)
                r = 6.5 + 4.2 * (1 - (1 - b) ** 2.4) * q.uniform(0.7, 1.2)
                X.ball(PUFF[j % 2], (x + r * cos(f), y + 0.8 * r * sin(f), 0.6 + 1.6 * b * q.uniform(0.6, 1.3)), 1.5 * q.uniform(0.6, 1.2) * (1 - b) ** 0.8)
    n = t - GT
    if n > -0.24:
        z = 26 * (1 - cl((n + 0.24) / 0.24) ** 1.9) if n < 0 else 0.5 * abs(sin(n * 16)) * exp(-n * 9)
        X.add(V5.gate(tx), T_(0, -13.5, z))
        if n > -0.1:
            X.light((0, -17.5, 8.0), "ffcf70", 17.0, 0.9)
        if 0 < n < 0.6:
            q = rnd(77)
            for s in (-1, 1):
                for j in range(12):
                    f = 2 * pi * j / 12
                    r = 1.4 + 3.2 * (1 - (1 - n / 0.6) ** 2.4)
                    X.ball(PUFF[j % 2], (s * 8 + r * cos(f), -13.5 + r * sin(f), 0.5 + 1.2 * n), 0.95 * q.uniform(0.6, 1.2) * (1 - n / 0.6) ** 0.8)
    w = (t - TV) / (TC - TV)
    p = key(t, [(TV - 0.02, (3.0, -14.0, 60.0)), (UP[0] + 0.05, (2.4, -22.0, 42.0)), (UP[4], (-2.4, -38.0, 23.0)), (GT + 0.12, (-3.0, -37.5, 5.4)), (TC, (-1.4, -33.5, 3.4))])
    a = key(t, [(TV - 0.02, (0.0, 20.0, 0.0)), (UP[0] + 0.05, (0.0, 13.0, 0.0)), (UP[4], (0.0, -2.0, 1.0)), (GT + 0.12, (0.0, -13.0, 5.4)), (TC, (0.0, -13.0, 6.0))])
    s = shake(t, [(b, 0.16, 4.0) for b in UP] + [(GT, 0.55, 5.0)])
    return pl, X, (p + s, a + s * 0.6, 58, 0.0), ((0, 8, 2), 52.0), None


# ------------------------------------------------------------ кресло
def s5c(t):
    """Кресло поворачивается к нам пустым; на слове «кресло» табличка «ШЕФ» переворачивается: «ТЫ?»."""
    pl = inplace("p5c", (-0.30, -0.55, 0.78))
    tx = V5.atlas()
    u = t - TC
    N_ = Heap()
    N_.add(bossroom(True), T_(*O7)).add(curtains(1.0, t), T_(*O7))
    r = 180 * out(t, TC + 0.02, TC + 1.02, 2.6)
    r += 5 * sin((t - TC - 0.85) * 7) * exp(-(t - TC - 0.85) * 3.2) if t > TC + 0.85 else 0
    for d in V5.throne():
        N_.add(d, T_(*L7(0.05, -2.14, 0.0)) @ R_("z", 4 + r))
    # табличка на краю стола
    f = 180 * back(t, FLIP - 0.10, FLIP + 0.16, 1.6)
    if "plq" not in _K:
        g = Geo()
        g.box((0, 0, 0), (0.42, 0.034, 0.150), MAHS, ch=0.010)
        for s, n in ((-1, "chief"), (1, "you")):
            quad(g, (-0.200, -0.0185, -0.070), (1, 0, 0), (0, 0, 1), 0.40, 0.140, PLATE, tx.full(n), np.eye(4) if s < 0 else R_("x", 180))
        h = Geo()
        for s in (-1, 1):
            h.lathe([(0, 0), (0.034, 0), (0.034, 0.008), (0.008, 0.016), (0.008, 0.112), (0, 0.114)], BRS, T_(s * 0.236, 0, 0), 20)
            h.lathe([(0.013, -0.012), (0.013, 0.012)], BRS, T_(s * 0.225, 0, 0.10) @ R_("y", 90), 14)
        _K["plq"], _K["plh"] = g.done(), h.done()
    P = T_(*L7(0.04, -3.28, 0.792)) @ R_("z", -3)
    N_.add(_K["plh"], P).add(_K["plq"], P @ T_(0, 0, 0.10) @ R_("x", f))
    k = io_(t, TC + 0.25, TC + 0.75)
    N_.light(L7(0.05, -2.75, 2.7), "ffe2a8", 2.6, 0.5 + 1.3 * k, (0.0, 0.22, -0.97), 0.72)
    N_.light(L7(-0.51, -3.24, 1.03), "ffe6b0", 1.15, 1.1)
    N_.light(L7(0.2, -4.3, 1.7), "ffcf98", 1.9, 0.55)
    N_.light(L7(-1.9, -2.4, 2.6), "8fb0ff", 3.6, 0.42)
    E = L7(mix(-0.30, -0.02, io_(u, 0, 1.9)), mix(-4.34, -4.12, cl(u / 1.9)), mix(1.13, 1.17, cl(u / 1.9)))
    a = L7(0.05, -2.6, mix(0.93, 0.95, cl(u / 1.9)))
    v = (E, a, 46, 0.0)
    return [far(v, 4.0), Near((pl, N_, v, (L7(0, -2.9, 1.0), 2.2)), line=0.014, key=53)]


def build():
    V5.atlas(), river.place(), bossroom(True), V5.cake(V5.atlas()), V5.throne(), V5.land(V5.atlas()), V5.gate(V5.atlas()), kab.chair()
    for *_, v in PL:
        V5.villa(V5.atlas(), v)


s5a.build = s5b.build = s5c.build = build
SHOTS5 = [(s5a, T0, ("рывок", 0, 30, 0.12)), (s5b, TV, None), (s5c, TC, None)]
