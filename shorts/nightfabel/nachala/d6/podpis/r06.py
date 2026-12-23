"""К13–К18: клуб → Миша Вуду → его тошнит → новый клуб в Москве → твоя доля → Вадим берёт кредит → над ним печать."""
from listy import *
from listy import _K
import figura as F_old
import night, river
import r05

T13 = r05.T13
POP = at("отмечаешь") + 0.05
T14 = at("А это твой старый") - 0.06
TN = at("Миша Вуду") - 0.30  # оборачивается
T14b = at("Его уже") - 0.05
SK = at("тошнит") + 0.02
T15 = at("Поэтому он") - 0.05
T15b = at("Здесь, в") - 0.10
T16 = at("Твоя доля") - 0.06
T17 = at("Половина у") - 0.05
T17b = at("а вторую") - 0.12
T18 = at("Не вернёт") - 0.04
HANG_ = at("уволят и его") + 0.04
T19 = at("Шефу от тебя") - 0.05
NE = p7.NEON


# ------------------------------------------------------------ танцпол
def room13():
    if "room13" in _K:
        return _K["room13"]
    g = Geo()
    W1 = mat2("5a3c94", "3a2470", "180e3c", "080518", "c8a0ff", "5c40a8", hard=0, line=0.5, hiw=0.4)
    g.box((0, 9.6, 3.2), (15, 0.3, 7.2), W1)
    for s in (-1, 1):
        g.box((s * 6.9, 2.5, 3.2), (0.3, 15, 7.2), W1)
        for i in range(7):
            g.box((s * 6.70, -2.2 + i * 1.7, 2.6), (0.08, 0.12, 5.0), p7.TUBE[(i * 2 + (s > 0)) % 6])
        for z in (0.55, 1.65, 2.75):  # колонки
            g.box((s * 4.6, 8.3, z), (1.35, 1.0, 1.05), p7.BOARD, ch=0.05)
            for x in (-0.32, 0.32):
                g.lathe([(0.27, 0), (0.27, 0.05), (0.21, 0.03), (0.08, -0.03), (0, 0.02)], p7.TRIM, T_(s * 4.6 + x, 7.79, z) @ R_("x", 90), 22)
    g.box((0, 8.0, 0.55), (4.2, 0.9, 1.1), p7.DOORB, ch=0.05)  # пульт
    for i in range(9):
        g.box((-1.9 + i * 0.475, 7.53, 0.55), (0.30, 0.03, 0.80), p7.TUBE[(i * 5) % 6])
    for y in (1.0, 5.0):
        for z in (6.0, 6.4):
            g.tube([(-6.8, y, z), (6.8, y, z)], 0.045, p6.TRUS, 6)
        for j in range(14):
            g.tube([(-6.8 + j, y, 6.0), (-6.3 + j, y, 6.4), (-5.8 + j, y, 6.0)], 0.025, p6.TRUS, 5)
        for j in range(6):
            M = T_(-5.0 + j * 2.0, y, 5.8) @ R_("x", 24)
            g.lathe([(0, 0.2), (0.15, 0.2), (0.19, -0.2), (0.16, -0.22)], p6.SCRB, M, 14)
            g.lathe([(0.16, -0.20), (0, -0.18)], p7.TUBE[j % 6], M, 14)
    g.tube([(-0.85, 2.6, 6.2), (-0.85, 2.6, 4.8)], 0.02, p6.TRUS, 6)
    _K["room13"] = g.done()
    return _K["room13"]


TL = [lum(cmix(a, "12082c", k), 0.55 if k < 0.5 else 0.15) for a in NE for k in (0.18, 0.72)]


def dfloor(v):
    k = f"dfl{v}"
    if k not in _K:
        g, q = Geo(), rnd(60 + v)
        g.box((0, 2.5, -0.09), (15, 15, 0.08), p7.BOARD)
        for i in range(15):
            for j in range(16):
                g.box((-6.3 + 0.9 * i, -4.6 + 0.9 * j, -0.025), (0.85, 0.85, 0.05), TL[int(q.integers(0, 6)) * 2 + (q.random() < 0.62)], ch=0.012)
        _K[k] = g.done()
    return _K[k]


def ffloor(v):
    """Тот же пол, только перед стойкой: дальше его закрыла бы стена с бутылками."""
    k = f"ffl{v}"
    if k not in _K:
        g, q = Geo(), rnd(80 + v)
        g.box((0, -2.75, -0.09), (12, 5.0, 0.08), p7.BOARD)
        for i in range(12):
            for j in range(6):
                g.box((-4.95 + 0.9 * i, -4.7 + 0.9 * j, -0.025), (0.85, 0.85, 0.05), TL[int(q.integers(0, 6)) * 2 + (q.random() < 0.62)], ch=0.012)
        _K[k] = g.done()
    return _K[k]


def eqcol(h):
    k = f"eq{h}"
    if k not in _K:
        g = Geo()
        for i in range(11):
            m = lum(("8cff7a", "ffd23c", "ff7a4a", "ff4fa8")[min(3, i // 3)], 0.9) if i < h else p7.TUBED
            g.box((0, 0, 0.18 + i * 0.36), (0.46, 0.08, 0.27), m)
        _K[k] = g.done()
    return _K[k]


def mirror():
    """Зеркальный шар из плиток."""
    if "mirr" not in _K:
        g, q = Geo(), rnd(33)
        MM = [mat2(a, b, c_, "101430", "ffffff", b, hard=0, line=0.25, hiw=0.6) for a, b, c_ in (("f4f8ff", "c8d8ff", "6a7cc0"), ("c8a8ff", "9070e0", "443080"), ("8cd8ff", "58a8f0", "28509c"), ("ffb0dc", "e070b0", "702860"))] + [lum("ffffff", 1.0), lum("ffe6ff", 1.0)]
        R0 = 0.46
        for i in range(18):
            a0, a1 = pi * i / 18, pi * (i + 1) / 18
            n = max(6, int(36 * sin((a0 + a1) / 2)))
            for j in range(n):
                b0, b1 = 2 * pi * (j + 0.05) / n, 2 * pi * (j + 0.95) / n
                f = lambda a, b: (R0 * sin(a) * cos(b), R0 * sin(a) * sin(b), R0 * cos(a))
                g.face([f(a1 - 0.008, b0), f(a1 - 0.008, b1), f(a0 + 0.008, b1), f(a0 + 0.008, b0)], MM[int(q.integers(0, 6))])
        g.lathe([(0, R0 + 0.16), (0.03, R0 + 0.14), (0.03, R0 - 0.02)], p6.TRUS, None, 10)
        _K["mirr"] = g.done()
    return _K["mirr"]


GLB = mat2("5aa06a", "2c6a48", "103428", "061410", "e0ffd8", "4c9c6c", hard=0, line=0.7, hiw=1.0)
FOILG = mat2("fff0a8", "f0b83c", "9c5c2c", "3a1c18", "fffce0", "ffc860", hard=0, line=0.6, hiw=1.0)
FOAM = mat2("ffffff", "f4eefc", "b8a8dc", "4a3a70", "ffffff", "d8c8f4", hard=0, line=0.35, hiw=0.5)


def bottle():
    """Шампанское: ноль — где держит рука, горлышко вверх."""
    if "btl" not in _K:
        g = Geo()
        g.lathe([(0, -0.10), (0.040, -0.10), (0.043, -0.09), (0.043, 0.06), (0.036, 0.10), (0.018, 0.145), (0.0145, 0.17), (0.0145, 0.205), (0.017, 0.207), (0.017, 0.218), (0, 0.218)], GLB, None, 28)
        g.lathe([(0.0192, 0.142), (0.0158, 0.172), (0.0158, 0.206), (0.0178, 0.208)], FOILG, None, 24)
        g.lathe([(0.0436, -0.055), (0.0436, 0.035)], FOAM, None, 28)
        g.lathe([(0.0440, -0.030), (0.0440, 0.012)], FOILG, None, 28)
        _K["btl"] = g.done()
        g = Geo()
        g.lathe([(0, -0.02), (0.010, -0.02), (0.012, 0.004), (0.017, 0.010), (0.017, 0.020), (0, 0.026)], mat2("f0c48c", "c88c54", "6c3c34", "2c1418", "fff0d0", "d8a068", hard=0, line=0.6, hiw=0.6), None, 14)
        _K["crk"] = g.done()
        g = Geo()
        g.lathe([(0, -1), (0.5, -0.86), (0.87, -0.5), (1, 0), (0.87, 0.5), (0.5, 0.86), (0, 1)], FOAM, None, 10, 80)
        _K["drp"] = g.done()
    return _K["btl"], _K["crk"], _K["drp"]


HALL13 = [("n7", -0.95, 1.55, 172, 0), ("n5", 0.10, 2.35, 184, 1), ("n2", 1.10, 1.70, 196, 3), ("n8", -1.95, 2.7, 160, 4), ("n4", 2.15, 2.9, 205, 0), ("n1", -0.95, 3.6, 178, 2), ("n9", 1.05, 3.8, 186, 0), ("n3", -2.9, 4.2, 168, 1), ("n6", 3.1, 4.6, 200, 4), ("n7", 0.05, 5.0, 180, 1), ("n8", -1.8, 5.4, 175, 0), ("n2", 2.0, 5.7, 190, 4), ("n9", -1.52, 0.10, 120, 4), ("n1", 1.62, 0.35, 236, 1)]


def pl13():
    if "pl13" not in _K:
        atlas()
        _K["pl13"] = kab.place((-0.42, -0.50, 0.76), fog=(74, 34, 96, 7.0, 40.0, 0.45, 20.0))
    return _K["pl13"]


BEAT = 0.46


def s13(t):
    """Шар, огни, танцпол; ты в середине спиной к нам открываешь шампанское."""
    tx = atlas()
    B, X = Heap(), Heap()
    n = t - POP
    bt = (t - T13) / BEAT
    B.add(room13()).add(dfloor(int(bt) % 4))
    for i in range(16):
        h = 2 + int(8.5 * abs(sin(1.7 * i + 2.3 * int(bt * 2)) * cos(0.6 * i + bt)) * (0.55 + 0.45 * (1 - (bt % 1)) ** 2))
        B.add(eqcol(h), T_(-4.05 + 0.54 * i, 9.38, 1.7))
    B.add(mirror(), T_(-0.85, 2.6, 4.15) @ R_("z", 70 * (t - T13)))
    dj = kto("n5", 0)
    j = int(bt * ND) % ND
    B.add(dj.mesh(tx, dance(dj, 1, j), dict(smile=0.6), key=("dj", j)), T_(0, 8.75, 0.25) @ R_("z", 180))
    for k, (nm, x, y, r, ty) in enumerate(HALL13):
        g = r05.person(nm, ("танец", ty, int((bt * (1 if ty in (1, 4) else 0.5) + 0.13 * k) * ND) % ND), lambda m, ty=ty, k=k: dance(m, ty, int((bt * (1 if ty in (1, 4) else 0.5) + 0.13 * k) * ND) % ND), dict(smile=0.7, open=0.25), lod=0.011 if y > 2 else 0.0)
        (X if y < 3.0 else B).add(g, T_(x, y, 0) @ R_("z", r))
    # ты с бутылкой
    m = kto("max")
    k = io_(t, POP - 0.42, POP - 0.10)
    kick = exp(-max(0, n) * 5) * (n > 0)
    s = sin(2 * pi * bt)
    w = vlerp((0.24, 0.30, 1.42), (0.27 + 0.03 * s, 0.12, 2.06 - 0.05 * kick), k)
    p = stand(m, R=dict(w=w, el=(1, -0.3, -0.2), hand="hold", dir_=(-0.75, 0.30, 0.35), palm=(-0.1, 0.8, -0.35)), L=dict(w=vlerp((-0.05, 0.36, 1.44), (-0.46, 0.14, 1.62 + 0.05 * s), k), el=(-1, -0.4, -0.2), hand="hold" if k < 0.3 else "wide", dir_=vlerp((0.6, 0.6, 0.4), (-0.35, 0.1, 1), k), palm=vlerp((0.2, 0.2, -1), (0.2, 1, 0), k)), root=(0.02 * s, 0, -0.03 * abs(s)), spine=(-3 * k, 3 * s, 4 * s), head=(-6 * k, -13 * k, 3 * s), gap=0.05)
    X.add(m.mesh(tx, p, None))
    a, b, d = bottle()
    h_ = (tip(m, "R", 2) + tip(m, "R", 1) + joint(m, "R", 2, 1)) / 3
    O = T_(*h_) @ R_("x", mix(-24, -8, k)) @ R_("y", mix(-34, -6 + 3 * s, k)) @ T_(0, 0, -0.02)
    X.add(a, O)
    N0 = (O @ np.array([0, 0, 0.215, 1]))[:3]
    dr = O[:3, 2]
    E = np.array([mix(0.38, 0.16, io_(t, T13, T14)), mix(-2.55, -2.15, io_(t, T13, T14)), mix(1.10, 1.02, io_(t, T13, T14))])
    if n < 0:
        X.add(b, O @ T_(0, 0, 0.215))
    else:
        c = cl(n / 0.42)  # пробка летит в зрителя
        if c < 1:
            q = N0 * (1 - c) + (E + [0.05, 0.34, 0.12]) * c + [0, 0, 0.55 * sin(pi * c)]
            X.add(b, T_(*q) @ R_("x", 900 * c) @ R_("y", 500 * c) @ S_(1.6))
        q = rnd(12)
        for i in range(260):  # пена
            t0 = 0.0 if i < 70 else (i - 70) / 190 * 1.45
            v0 = dr * q.uniform(2.6, 4.3) + np.array([q.normal(0, 0.62), q.normal(-0.20, 0.55), q.normal(0, 0.3)])
            r = q.uniform(0.016, 0.050) * (1.25 if i < 70 else 1.0)
            u = n - t0
            if 0 < u < 1.3:
                z = N0 + v0 * u + np.array([0, 0, -4.6 * u * u])
                if z[2] > 0.02:
                    X.add(d, T_(*z) @ S_(r * (1 - 0.35 * u)))
        for i in range(12):
            X.add(d, T_(*(N0 + dr * 0.035 * (i / 12) + 0.014 * np.array([cos(i * 2.4 + t * 9), sin(i * 2.4 + t * 9), 0]))) @ S_(0.016))
    c1, c2 = NE[int(bt) % 6], NE[(int(bt) + 2) % 6]
    for L_ in (B, X):
        L_.light((-3.2, 3.0, 4.2), c1, 7.0, 0.75), L_.light((3.2, 4.0, 4.2), c2, 7.0, 0.75)
        L_.light((0, 6.5, 3.0), "c88cff", 6.0, 0.6)
    X.light((0, 1.0, 0.25), c2, 2.4, 0.5)
    z = io_(t, T13 - 0.05, T13 + 0.62)
    at_ = vlerp((-0.85, 2.6, 4.0), (0.06, 0.4, 1.94), z)
    v = (vlerp(E + [0, 0, 0.5], E, z), at_, mix(40, 58, z), 3.0 * sin(t * 1.1))

    def beams(c):
        for i in range(8):
            x = 540 + 640 * sin(t * 1.1 + i * 1.35)
            x0 = 80 + i * 132
            c.drawPath(poly([(x0, -40), (x - 95, 1960), (x + 95, 1960)]), pt(NE[(i + int(bt)) % 6], 0.13, mode="Plus", blur=12))
        for i in range(26):  # зайчики
            q = rnd(300 + i)
            x = (q.uniform(0, 1400) + t * 260 * (1 if i % 2 else -1)) % 1400 - 160
            c.drawPath(ell(x, q.uniform(260, 1500), 24, 15), pt("ffffff" if i % 3 else NE[i % 6], 0.30, mode="Plus", blur=3))

    return [Far((pl13(), B, v, ((0, 4, 2), 9.0)), soft=1.0, over=beams), Near((pl13(), X, v, ((0, 0.9, 1.2), 2.7)), line=0.012, key=70)]


# ------------------------------------------------------------ Миша у бара
def sgn(on):
    k = f"vud{on}"
    if k not in _K:
        g = Geo()
        g.box((0, 0.05, 0), (2.66, 0.10, 0.70), p7.BOARD, ch=0.03)
        quad(g, (-1.27, -0.003, -0.305), (1, 0, 0), (0, 0, 1), 2.54, 0.61, p7.NEONT, atlas().full("vudu" if on else "vudud"))
        _K[k] = g.done()
    return _K[k]


def barm(X, t, x=1.05):
    """Бармен трясёт шейкер."""
    m = kto("n8", 0)
    s = sin(t * 15)
    p = stand(m, L=dict(w=(-0.10, 0.30, 1.33 + 0.05 * s), el=(-1, -0.4, -0.5), hand="hold", dir_=(0.7, 0.5, 0.3), palm=(0.2, 0.1, 1)), R=dict(w=(0.10, 0.30, 1.47 + 0.05 * s), el=(1, -0.4, -0.3), hand="hold", dir_=(-0.7, 0.5, 0.1), palm=(-0.2, 0.1, -1)), head=(8, -3, 5))
    M = T_(x, 1.15, 0) @ R_("z", 176)
    X.add(thin(m.mesh(atlas(), p, dict(smile=0.4)), 0.010), M)
    if "shk" not in _K:
        g = Geo()
        g.lathe([(0, -0.10), (0.036, -0.10), (0.046, 0.05), (0.040, 0.055), (0.030, 0.10), (0.018, 0.125), (0.018, 0.145), (0, 0.15)], p6.TRUS, None, 20)
        _K["shk"] = g.done()
    X.add(_K["shk"], M @ T_(0.0, 0.42, 1.40 + 0.05 * s) @ R_("x", -20) @ S_(1.15))


def barpl(k, L=(-0.60, -0.46, 0.65)):
    if k not in _K:
        atlas()
        _K[k] = kab.place(L, fog=(60, 34, 84, 30.0, 160.0, 0.30, 30.0))
    return _K[k]


def s14(t):
    """Лысый у бара стоит спиной — и на своём имени оборачивается, руки в стороны."""
    tx = atlas()
    m = kto("misha")
    X, B = Heap(), Heap()
    a, b = p7.bar()
    X.add(a).add(ffloor(int(t / BEAT) % 4)), B.add(b)
    on = t > at("Вуду") - 0.05 and not 0.06 < t - at("Вуду") + 0.05 < 0.11
    B.add(sgn(1 if on else 0), T_(0.02, 1.86, 3.02) @ R_("x", 8))
    barm(B, t)
    k = io_(t, TN, TN + 0.40)
    o = io_(t, TN + 0.16, TN + 0.56)
    s = sin(t * 4.2)
    M = T_(mix(0.04, -0.02, k), mix(-0.66, -0.74, k), 0) @ R_("z", mix(-6, 178, k))
    A = lambda sg: dict(w=vlerp((sg * 0.24, 0.40, 1.095), (sg * (0.44 + 0.02 * s), 0.27, 1.14 + 0.03 * s), o), el=vlerp((sg, -0.6, 0.0), (sg, -0.5, -0.6), o), hand="flat", dir_=vlerp((-sg * 0.2, 1, 0), (sg * 0.55, 0.8, 0.25), o), palm=vlerp((0, 0, -1), (0, 0.1, 1), o))
    st = sin(pi * k)
    p = stand(m, L=A(-1), R=A(1), head=(mix(0, 0, k) + 26 * sin(pi * cl((t - TN + 0.08) / 0.42)), mix(-3, -4, k), 7 * o), spine=(mix(9, -2, k), 0, 14 * st), root=(0, 0, -0.03 * st), gap=0.03)
    e = dict(smile=0.9 * o, browL=0.8 * o, squint=0.25 * o)
    X.add(m.mesh(tx, p, e, (0, 0)), M)
    for i, (x, c) in enumerate(((-0.95, "ff7a4a"), (0.86, "8cff7a"))):  # коктейли на стойке
        if "ckt" not in _K:
            g = Geo()
            g.lathe([(0, 0), (0.040, 0), (0.040, 0.004), (0.006, 0.010), (0.005, 0.10), (0.060, 0.165), (0.058, 0.168), (0.004, 0.106)], p7.TRIM, None, 24)
            _K["ckt"] = g.done()
            for c_ in ("ff7a4a", "8cff7a"):
                g = Geo()
                g.lathe([(0.004, 0.112), (0.048, 0.155), (0, 0.155)], lum(c_, 0.8), None, 24)
                _K["ckt", c_] = g.done()
        X.add(_K["ckt"], T_(x, 0.02, p7.BAR)), X.add(_K["ckt", c], T_(x, 0.02, p7.BAR))
        X.light((x, 0.0, p7.BAR + 0.14), c, 0.5, 0.6)
    X.light((-1.3, -0.4, 2.0), "ff60c0", 2.0, 0.55), X.light((1.3, -0.2, 1.8), "50c8ff", 2.0, 0.60)
    B.light((-1.4, 1.2, 2.4), "ff60c0", 3.0, 0.9), B.light((1.5, 1.2, 1.8), "50c8ff", 3.0, 0.8), B.light((0, 1.3, 1.2), "ffb060", 2.4, 0.7)
    if on:
        B.light((0, 1.2, 3.0), "ffd060", 2.6, 0.9)
    z = io_(t, TN + 0.05, T14b)
    E = vlerp((-0.30, -3.10, 1.56), (0.06, -2.28, 1.50), z)
    v = (E, vlerp((0.0, -0.2, 1.56), (-0.01, -0.6, 1.47), z), 45, 2.0 * (1 - z))
    return [Far((barpl("p14b", (-0.45, -0.66, 0.60)), B, v, ((0, 2.1, 1.8), 3.0)), soft=2.5, over=lambda c: spots(c, t)), Near((barpl("p14"), X, v, ((0, -0.4, 1.1), 1.7)), line=0.012, key=71)]


def spots(c, t, n=16):
    for i in range(n):  # зайчики от шара
        q = rnd(90 + i)
        x = (q.uniform(0, 1300) + t * 170 * (1 if i % 2 else -1)) % 1300 - 110
        c.drawPath(ell(x, q.uniform(60, 1200), 34, 24), pt(NE[i % 6], 0.26, mode="Plus", blur=6))


def mini2(n):
    """Вывеска клуба с двух сторон."""
    k = f"mini2{n}"
    if k not in _K:
        g = Geo()
        g.box((0, 0, 0), (0.200, 0.016, 0.085), p7.BOARD, ch=0.004)
        for s in (-1, 1):
            quad(g, (s * 0.098, s * 0.0092, -0.0408), (-s, 0, 0), (0, 0, 1), 0.196, 0.0816, p7.NEONT, atlas().full(f"mini{n}"))
        _K[k] = g.done()
    return _K[k]


def green(m, g, k):
    """Лицо зеленеет: k из 0…1."""
    k = round(k * 5) / 5
    if k == 0:
        return g
    q = ("зел", m.name, k)
    if q not in _K:
        from geroi6 import tone

        lt, md, sd = m.look["tone"]
        C = [cmix(a, b, 0.80 * k) for a, b in ((lt, "d4f59a"), (md, "9cc864"), (sd, "3f6e46"))]
        _K[q] = tone(*C), tone(*C, tex=1)
    a, b = _K[q]
    G = g["G"].copy()
    G[g["G"] == m.mskin], G[g["G"] == m.mface] = a, b
    return dict(g, G=G)


def s14b(t):
    """Крупно: вокруг головы кружатся вывески его клубов, на «тошнит» всё зеленеет, он зажимает рот."""
    tx = atlas()
    m = kto("misha")
    X, B = Heap(), Heap()
    n = t - SK
    g_ = Q_(io_(n, 0.0, 0.22), 10)
    hv = sin(pi * cl((n - 0.02) / 0.42)) if n > 0 else 0.0
    hv += sin(pi * cl((n - 0.58) / 0.44)) if n > 0.58 else 0.0
    hd = Q_(io_(n, 0.05, 0.27), 16)  # рука ко рту
    s = sin(t * 5)
    p = stand(m, L=None, R=dict(w=vlerp((0.26, 0.10, 0.90), (0.115, 0.185, lico(m)[2] - 0.135), hd), el=(1, -0.2, -0.5), hand="flat" if hd > 0.3 else "relax", dir_=vlerp((0, 0.4, -1), (-0.80, 0.02, 0.55), hd), palm=vlerp((-1, 0, 0), (-0.1, -1, 0.05), hd)), spine=(3 + 11 * hv, 0, 0), head=(4 * s, 3 + 7 * hv, 5 * s * g_), gap=0.0)
    e = {"smile": 0.7 * (1 - g_), "browL": 0.6 * (1 - g_), "browin": 1.0 * g_, "squint": 0.6 * g_, "lid": 0.15 + 0.45 * Q_(hv, 8), "purse": 0.8 * g_, "пара:cheek/cheek-volume-incr": 1.6 * g_}
    M = R_("z", 180)
    X.add(green(m, m.mesh(tx, p, e, (0, -6 * g_)), g_), M)
    c0 = (M @ headM(m) @ np.array([0, 0.02, 0.10, 1.0]))[:3]
    u = t - T14b
    for i in range(8):
        b = 2 * pi * i / 8 + 2.4 * u + 1.5 * max(0, n) ** 1.3
        q = c0 + np.array([0.235 * sin(b), -0.235 * cos(b) * 0.95, 0.055 * cos(b) + 0.045 + 0.010 * sin(3 * b + t * 5)])
        k = max(0.02, pop(t, T14b - 0.18 + 0.05 * i, 0.3))
        X.add(mini2(1 + (i * 4) % 9), T_(*q) @ R_("z", math.degrees(b)) @ R_("x", 10 * cos(b)) @ S_(0.80 * k))
        if cos(b) > 0.3:
            X.light(tuple(q + [0, -0.05, 0]), cmix(NE[(1 + (i * 4) % 9) % 6], "6aff70", 0.7 * g_), 0.24, 0.35)
    f = (M @ headM(m) @ np.array([0, 0.30, 0.02, 1.0]))[:3]
    X.light(f, "58ff60", 0.62, 0.35 * g_)
    X.light((-0.8, -0.4, 1.9), cmix("ff50b0", "50ff70", g_), 1.2, 0.45)
    B.add(p7.clubwall()).add(dfloor(int(t / BEAT) % 4))
    B.light((-1.2, 2.2, 2.6), cmix("ff60c0", "50ff70", g_), 3.6, 0.8), B.light((1.6, 2.2, 1.6), cmix("50c8ff", "50ff70", g_), 3.6, 0.7)
    w = cl(u / (T15 - T14b))
    z = lico(m)[2]
    E = np.array([mix(-0.10, 0.05, w), mix(-1.12, -0.96, io_(w, 0, 1)), z + 0.02])
    v = (E, (0, 0, z - 0.035), 42, 2.5 * sin(u * 2.2) * g_)
    return [Far((barpl("p14b", (-0.45, -0.66, 0.60)), B, v, ((0, 3, 2), 5.0)), soft=6.0, over=lambda c: spots(c, t, 9)), Near((barpl("p14c", (-0.66, -0.42, 0.62)), X, v, ((0, 0, z - 0.1), 0.62)), line=0.010, key=72)]


# ------------------------------------------------------------ новый клуб
p7.TW, p7.RC, p7.NUM, p7.TI = T15, at("открывает") + 0.05, at("новый") - 0.06, T15b + 0.80
RUNS = dict(grey="n3", teal="n5", wine="n4", navy="n1", white="n2")


class _Run:
    """Прежние бегущие люди заменены новыми."""

    def __getattr__(s, k):
        return getattr(F_old, k)

    @staticmethod
    def run(X, M, ph, suit, hair, reach=0.0):
        nm, j = RUNS[suit], int(ph * 0.62 * 16) % 16
        X.add(r05.person(nm, ("бег", j), lambda m: shag(m, j / 16, run=True), dict(smile=0.6), lod=0.02), M)


p7.F = _Run()


def s15(t):
    L_ = p7.s7b(t)
    return L_[:-1]  # без тёплой вспышки в дверях


def quay():
    """Набережная перед новым клубом: тротуар, дорога, фонари, деревья, парапет."""
    if "quay" not in _K:
        g = Geo()
        ROAD = mat2("3c4c8c", "26346c", "101a44", "060a20", "8ca4f0", "3c50a0", hard=0, line=0.3, hiw=0.3, ref=0.35)
        PAVE = mat2("6a7cc0", "46589c", "1c2658", "0a1030", "b8ccff", "5468b8", hard=0, line=0.4, hiw=0.4)
        g.box((0, -34, -0.20), (90, 26, 0.24), PAVE)
        g.box((0, -52, -0.24), (90, 13, 0.24), ROAD)
        for i in range(24):
            g.box((-44 + i * 3.8, -52, -0.115), (1.7, 0.16, 0.02), lum("f4f6ff", 0.0))
        g.box((0, -45.4, -0.05), (90, 0.35, 0.22), p7.TRIM)
        g.box((0, -21.6, 0.55), (90, 0.5, 1.1), PAVE, ch=0.05)
        for i in range(16):
            g.box((-45 + i * 6, -21.6, 0.75), (0.8, 0.8, 1.5), p7.TRIM, ch=0.06)
        for s in (-1, 1):
            for x in (11.5, 21.5):
                g.tube([(s * x, -44.6, 0), (s * x, -44.6, 5.4)], 0.09, p7.DOORB, 8)
                g.lathe([(0, 0.35), (0.30, 0.22), (0.36, 0), (0.22, -0.25), (0, -0.3)], p7.BULB, T_(s * x, -44.6, 5.6), 16)
            for j, x in enumerate((9.9, 14.6, 24.0, 28.5)):
                night.ntree(g, s * x, -30.0 - (j % 2) * 3, 4.4 + 0.8 * (j % 3), 3 + j + 10 * s)
        _K["quay"] = g.done()
    return _K["quay"]


def s15b(t):
    """«Здесь, в Москве»: камера взлетает над новым клубом, за рекой — Кремль."""
    u = cl((t - T15b) / (T16 - T15b))
    K = river.place()
    B, N_ = Heap(), Heap()
    B.add(K["low"]).add(river.kreml(True)).add(river.bridge(True)).add(river.boat(), T_(-30 + 6 * (t - T15b), 74, 0))
    N_.add(quay()).add(p7.club(13, True), T_(0, -36, 0.0))
    N_.light((0, -40, 6.6), "ff50b0", 13.0, 1.2), N_.light((0, -40, 2.2), "ffb870", 9.0, 0.9)
    for s in (-1, 1):
        for x in (11.5, 21.5):
            N_.light((s * x, -45.2, 5.0), "ffd89a", 8.0, 0.9)
    q = rnd(17)
    for i in range(7):  # гости идут к красной дорожке
        nm = CROWD[i]
        x0, y0 = (-1) ** i * q.uniform(4.0, 9.5), q.uniform(-45.0, -42.6)
        d = np.array([0.0, -41.5]) - [x0, y0]
        d /= np.linalg.norm(d)
        w = 1.5 * (t - T15b)
        j = int((w / 1.4 + q.random()) * 14) % 14
        N_.add(r05.person(nm, ("шаг", j), lambda m: shag(m, j / 14), None, lod=0.03), T_(x0 + d[0] * w, y0 + d[1] * w, 0) @ R_("z", math.degrees(math.atan2(-d[0], d[1]))))
    E = vlerp((3.0, -57, 2.6), (-5.0, -66, 16.0), io_(u, -0.10, 1.0))
    a = vlerp((0, -36, 5.6), (0.0, -36, 8.6), io_(u, -0.05, 0.95))
    v = (E, a, 56, 0.0)

    def sky(c):
        k_ = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * k_)), int(round(H * k_)), v[3])
        for i in range(4):
            x, y, d = V5.p2(view, k_, np.array([-5.4 + 3.6 * i, -33.5, 9.6]))
            b = -pi / 2 + 0.5 * sin(t * 2.2 + i * 1.9)
            c.drawPath(poly([(float(x) - 6, float(y)), (float(x) + 1500 * cos(b - 0.05), float(y) + 1500 * sin(b - 0.05)), (float(x) + 1500 * cos(b + 0.05), float(y) + 1500 * sin(b + 0.05)), (float(x) + 6, float(y))]), pt(("ff80c8", "80e8ff", "ffe080", "c8a0ff")[i], 0.28, mode="Plus", blur=5))

    return [Far((K["pl"], B, v, ((0, 40, 20), 210.0)), soft=0.0, over=sky), Near((_K["p7s"], N_, v, ((0, -40, 3), 22.0)), line=0.03, key=73)]


# ------------------------------------------------------------ твоя доля
_S = {(22, 4): at("долларов"), (23, 3): at("есть, а")}
p7.s_ = p8.s_ = lambda i, j=0: _S[i, j]


def s16(t):
    p7.TI, p7.D6, p7.TP8 = T16, at("шестьсот") - 0.03, T17
    r = p7.s7c(t)
    p7.TI = T15b + 0.80
    return _floor(r[:2])


def sign(X, t, q, M=None):
    a, b = p7.TI, p7.D6
    p7.TI, p7.D6 = T16, at("шестьсот") - 0.03
    X.add(p7.sign7(t, q), np.eye(4) if M is None else M)
    p7.TI, p7.D6 = a, b


HX, BAR = p7.HX, p7.BAR


def _floor(L_):
    """Пол клуба под стойкой в прежних сценах."""
    L_[-1].r[1].add(ffloor(2))
    return L_


def s17(t):
    """Твои пачки сыплются в левый контур."""
    p7.TI, p7.D6 = T16, at("шестьсот") - 0.03
    p8.TP8, p8.TV8, p8.FALL0 = T17, T17b, T17 - 0.08
    r = p8.s8a(t)
    p7.TI = T15b + 0.80
    return _floor(r)


PUSH = (at("берёт в") - 0.16, at("кредит на работе") + 0.16)
CARD = at("на работе") + 0.06
FACEZ = at("твой лучший друг") - 0.04
VX, VY = 0.235, 0.80


def vad(X, t, W_, e, lean=8, look=None, gz=(0, 0), dirs=None):
    m = kto("vadim")
    M = T_(VX, VY, 0) @ R_("z", 180)
    p = Poza(m)
    p.spine(lean, 0, 0)
    if look is not None:
        p.look(own(M, look), 0.92, roll=3 * sin(t * 1.7))
    for q, w in zip("LR", W_):  # его левая — справа на картинке
        sg = SIDE[q]
        p.arm(q, own(M, w), el=(sg, -0.55, -0.35), hand="flat", dir_=(-sg * 0.16, 1, -0.05), palm=(0, 0, -1))
    X.add(m.mesh(atlas(), p, {k: Q_(v, 12) for k, v in e.items()}, gz), M)
    return m, M


def loan_():
    if "loan" not in _K:
        g = Geo()
        g.box((0, 0.002, 0.11), (0.320, 0.003, 0.220), V5.FOLDK[2])
        quad(g, (-0.16, -0.0002, 0), (1, 0, 0), (0, 0, 1), 0.32, 0.22, p8.SHEETM, atlas().full("loan"))
        _K["loan"] = g.done()
    return _K["loan"]


def bars(t, v, X, k, L, mid=((0, 0.2, 1.2), 1.15)):
    B = Heap()
    a, b = p7.bar()
    B.add(b), X.add(a).add(ffloor(2))
    B.light((-1.4, 1.2, 2.4), "ff60c0", 3.0, 0.9), B.light((1.5, 1.2, 1.8), "50c8ff", 3.0, 0.8), B.light((0, 1.3, 1.2), "ffb060", 2.4, 0.7)
    return [Far((barpl("p14b", (-0.45, -0.66, 0.60)), B, v, ((0, 2.1, 1.8), 3.0)), soft=7.0, over=lambda c: spots(c, t)), Near((barpl(k, L), X, v, mid), line=0.010, key=74)]


def s17b(t):
    """Вадим двигает свои пачки в правый контур, сверху ложится «Кредит сотруднику»; потом — он сам."""
    X = Heap()
    k = io_(t, *PUSH)
    py = 0.30 * (1 - k)
    f = t - CARD
    full = t > PUSH[1]
    sign(X, t, 0.5 + 0.5 * io_(t, PUSH[1] - 0.10, PUSH[1] + 0.22), T_(-0.72, 0.16, 0) @ R_("z", 24))
    X.add(p7.frame7(-1, 1, p7.TUBE[3])), X.add(p7.frame7(1, 1, p7.TUBE[3] if full else p7.TUBE[1]))
    p8.stackof(X, -HX, 0), p8.stackof(X, HX, py)
    if f > -0.18:
        q = cl((f + 0.18) / 0.18)
        z = 0.42 * (1 - q**1.8) + (0.006 * abs(sin(f * 24)) * exp(-f * 10) if f > 0 else 0)
        X.add(loan_(), T_(HX, -p7.FD_ / 2 - 0.052 - 0.10 * (1 - q), BAR + 0.004 + z) @ R_("z", 3) @ R_("x", -13 + 30 * (1 - q)))
    o = io_(t, CARD - 0.02, CARD + 0.36)
    H1 = [(HX + 0.085, py + 0.235, BAR + 0.110), (HX - 0.085, py + 0.235, BAR + 0.110)]
    H2 = [(VX + 0.20, 0.43, BAR + 0.030), (VX - 0.20, 0.43, BAR + 0.030)]
    z = io_(t, FACEZ, FACEZ + 0.62)
    e = dict(smile=mix(0.1, 0.85, io_(t, FACEZ + 0.1, FACEZ + 0.4)), browin=0.5 * (1 - z), lid=1.0 if 54.90 < t < 54.98 else 0.12, open=0.10 * z, browup=0.35 * z)
    u = cl((t - T17b) / (FACEZ - T17b))
    fz = lico(kto("vadim"))[2]
    E = vlerp((mix(-0.16, -0.04, u), mix(-1.16, -1.02, u), mix(1.74, 1.68, u)), (0.12, -0.30, fz + 0.02), z)
    a = vlerp((0.10, 0.28, mix(1.24, 1.26, u)), (VX - 0.005, VY - 0.10, fz - 0.045), z)
    vad(X, t, [vlerp(a_, b_, o) for a_, b_ in zip(H1, H2)], e, lean=mix(mix(10, 19, sin(k * pi) ** 0.8), 5, o), look=vlerp((HX, -0.1, 1.1), (0.10, -0.6, fz), io_(t, CARD - 0.1, FACEZ + 0.15)))
    X.light((HX, 0, BAR + 0.10), "8cff7a" if full else "3fe0ff", 0.46, 0.7), X.light((-HX, 0, BAR + 0.10), "8cff7a", 0.44, 0.6)
    X.light((-0.9, 0.1, 1.9), "ff70c0", 1.3, 0.35), X.light((1.1, 0.4, 1.8), "60d0ff", 1.2, 0.55)
    s = shake(t, [(PUSH[1], 0.004, 4.0), (CARD, 0.007, 5.0)])
    v = (E + s, a + s * 0.6, mix(54, 36, z), 0.0)
    return bars(t, v, X, "p17b", (-0.60, -0.48, 0.64))


def s18(t):
    """«Уволят и его»: тень накрывает Вадима, печать падает и замирает над головой."""
    X = Heap()
    n = t - HANG_
    X.add(p7.frame7(-1, 1, p7.TUBE[3])), X.add(p7.frame7(1, 1, p7.TUBE[5]))
    p8.stackof(X, -HX, 0), p8.stackof(X, HX, 0)
    X.add(loan_(), T_(HX, -p7.FD_ / 2 - 0.052, BAR + 0.004) @ R_("z", 3) @ R_("x", -13))
    fz = lico(kto("vadim"))[2]
    k = cl((t - (HANG_ - 0.55)) / 0.55)
    zs = mix(fz + 1.35, fz + 0.355, k**2.6) + (0.020 * sin(n * 21) * exp(-n * 5) + 0.004 * sin(t * 40) if n > 0 else 0)
    red = io_(t, HANG_ - 0.10, HANG_ + 0.06)
    X.add(p8.stamp8(), T_(VX - 0.01, VY - 0.26, zs) @ R_("z", 1.5 * sin(t * 9) * red) @ R_("x", -56))
    d = Q_(io_(t, HANG_ - 0.14, HANG_ + 0.06), 12)
    e = dict(smile=0.7 * (1 - d), browup=0.9 * d, browin=0.5 * d, wide=0.35 * d, open=(0.18 + 0.05 * sin(t * 9)) * d, lid=0.10 * (1 - d), sad=0.4 * d)
    vad(X, t, [(VX + 0.20, 0.43, BAR + 0.030), (VX - 0.20, 0.43, BAR + 0.030)], e, lean=mix(6, 2, d), look=vlerp((0.10, -0.6, fz), (0.15, -0.35, fz + 0.36), d), gz=(0, 9 * d))
    X.light((VX, 0.25, fz + 0.45), "ff3040", 1.0, 0.75 * red)
    X.light((-0.9, 0.1, 1.9), cmix("ff70c0", "ff2838", red), 1.4, 0.45), X.light((1.1, 0.4, 1.8), cmix("60d0ff", "ff2838", red), 1.2, 0.5)
    w = cl((t - T18) / (T19 - T18))
    s = shake(t, [(HANG_, 0.014, 5.0)])
    E = np.array([mix(0.05, 0.10, w), mix(-0.62, -0.50, w), mix(fz - 0.12, fz - 0.17, w)])
    v = (E + s, np.array([0.215, 0.62, fz - 0.03 + 0.03 * io_(t, HANG_ - 0.30, HANG_ + 0.1)]) + s * 0.6, 50, 0.0)
    L_ = bars(t, v, X, "p18", (-0.55, -0.50, 0.67), ((VX, 0.4, fz), 1.15))
    if red > 0.01:
        L_.append(lambda c: c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 760, 1250, [p6.C_("ff2030", 0.0), p6.C_("ff2030", 0.0), p6.C_("c00020", 0.42 * red)], [0, 0.45, 1]))))
    return L_


def build():
    r05.build(), room13(), mirror(), bottle(), p7.bar(), p7.clubwall(), p8.stamp8()
    for i in range(4):
        dfloor(i)


def build15():
    build(), night.street(), river.place()
    for n in (10, 11, 12):
        p7.club(n)
    p7.club(13, True), p7.club(13, False), p7.leaf(), p7.ribhalf(), quay()
    if "p7s" not in _K:
        sk, skp = night.nightsky()
        _K["p7s"] = Place(_K["a"], np.full((8, 8, 3), (60, 44, 34), "u1"), (-5, 5, 1.0), sk, skp, L=tuple(un(np.array((-0.62, -0.50, 0.60)))), fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0), far=1600.0)


for f_ in (s13, s14, s14b, s16, s17, s17b, s18):
    f_.build = build
s15.build = s15b.build = build15
SHOTS = [(s13, T13, ("рывок", 30, 0, 0.12)), (s14, T14, ("смаз", 60, 0, 0.12)), (s14b, T14b, None), (s15, T15, ("рывок", 34, 0, 0.12)), (s15b, T15b, None), (s16, T16, None), (s17, T17, None), (s17b, T17b, ("рывок", 26, 0, 0.12)), (s18, T18, None)]
DUR = T19
