"""«Подпись», пункт 7: Мишу тошнит от клубов, но он открывает тринадцатый; внутри на стойке ждёт твоя доля."""
import veshi5 as V5
from veshi5 import *
from kab import _K
import geroi as G, figura as F, night
from lyudi import stoit
from podpis import s_, e_
from p5 import inplace
from go import Far, Near

TM = s_(20) - 0.12
SK = s_(20, 3) - 0.02  # «тошнит»: лицо зеленеет
TW = s_(21) - 0.12
RC = s_(21, 2) + 0.12  # «открывает»: лента лопается, двери настежь
NUM = s_(21, 3) + 0.02  # «ещё один»: загорелся номер 13
TI = s_(22) - 0.12
D6 = s_(22, 2) - 0.02  # «шестьсот»: загораются цифры
TP8 = s_(23) - 0.12

NEON = ["ff4fa8", "3fe0ff", "ffd23c", "8cff7a", "c48cff", "ff7a4a"]
WALLC = [mat2("6a4c9c", "44307a", "1c1444", "0a0820", "d0b0ff", "6a4cb4", hard=0, line=0.6, hiw=0.5), mat2("3c6a9c", "28487a", "121e48", "070c22", "a8dcff", "3c78c0", hard=0, line=0.6, hiw=0.5), mat2("9c4c78", "6c305c", "2c1440", "12081e", "ffb0d8", "a84c90", hard=0, line=0.6, hiw=0.5), mat2("54509c", "363478", "181844", "080820", "c0bcff", "5c5cc4", hard=0, line=0.6, hiw=0.5)]
TRIM = mat2("d8c8f0", "8c7cb8", "383068", "120e2c", "ffffff", "9c8ce0", hard=0, line=0.6, hiw=0.8)
BOARD = mat2("1c1a3c", "121030", "080720", "030310", "6a68b0", "24225c", hard=0, line=0.6, hiw=0.6)
NEONT = lum("ffffff", 0.85, tex=1)
TUBE = [lum(a, 1.0) for a in NEON]
TUBED = mat2("6a6890", "46446c", "1c1b3c", "080818", "b8b4e0", "50508c", line=0.5, hiw=0.7)
BULB = lum("fff2c0", 1.0)
CARPET = mat2("f03c50", "b42040", "4c1038", "1c0618", "ffa0a0", "902c58", hard=0, line=0.5, hiw=0.3)
WETS = mat2("5a6cb0", "384888", "161f4c", "070b20", "b4c8ff", "4c66b8", hard=0, line=0.3, hiw=0.3, ref=0.45)
DOORB = mat2("3a2c5c", "261c44", "100c26", "05040e", "b0a0f0", "443478", hard=0, line=0.7, hiw=0.7)
RIBM = mat2("ff4a5c", "d02444", "601038", "240618", "ffc0b8", "a83058", hard=0, line=0.7, hiw=0.8)
BRASS = GOLDSD
GLOSS = mat2("4a3a78", "2a2050", "100c28", "05040e", "e0c8ff", "5a48a8", hard=0, line=0.5, hiw=0.7, ref=0.5)
BOTT = [mat2(a, b, c_, "0c0a1c", "ffffff", b, hard=0, line=0.5, hiw=1.0) for a, b, c_ in (("5ad0a0", "2c8878", "14405c"), ("ffb84a", "c8702c", "5a2838"), ("8cc4ff", "4c7cd0", "243870"), ("ff6a8c", "c0385c", "501838"), ("e8e0ff", "a098d8", "484488"))]
LIQ = lum("ffb0e0", 0.4)


def tubes(c, s, x, y, h, col, w=None, dim=False, f=None):
    """Неоновая надпись: белая сердцевина в цветной трубке; dim — погашена."""
    f = f or BLACK()
    if w:
        h = h * min(1, w / lwid(s, h, f))

    def st(col_, wd, a=1.0, blur=0):
        p = pt(col_, a, wd, blur)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        lab(c, s, x, y, h, f, p)

    if dim:
        st("0a0a20", h * 0.17), st("54527c", h * 0.10), st("8c8ab8", h * 0.03, 0.8)
        return
    st(col, h * 0.30, 0.60, h * 0.12), st(cmix(col, "10082c", 0.35), h * 0.17), st(col, h * 0.085)
    lab(c, s, x, y, h, f, pt(cmix(col, "ffffff", 0.80)))


def bigsign(n, dim=False):
    col = NEON[(n * 5 + 3) % 6] if n != 13 else "ff4fa8"

    def f(c):
        w, h = 120, 36
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["1a1840", "100e2c"])))
        for i in range(24):
            c.drawLine(i * 5 + 2.5, 0, i * 5 + 2.5, h, pt("2a2858", 1, 0.5))
        q = rr(3, 3, w - 6, h - 6, 5)
        if dim:
            c.drawPath(q, pt("54527c", 1, 1.4))
        else:
            c.drawPath(q, pt(col, 0.5, 4, 1.6)), c.drawPath(q, pt(col, 1, 1.7)), c.drawPath(q, pt(cmix(col, "ffffff", 0.75), 1, 0.7))
        tubes(c, "КЛУБ", 37, 18.5, 17.5, col, 50, dim)
        tubes(c, f"№{n}", 88, 18.5, 21, "ffd23c" if n == 13 else "ffffff", 44, dim)

    return f


def smallsign(n):
    col = NEON[n % 6]

    def f(c):
        w, h = 40, 17
        c.drawPath(rr(0.6, 0.6, w - 1.2, h - 1.2, 3.4), pt("14122e")), c.drawPath(rr(0.6, 0.6, w - 1.2, h - 1.2, 3.4), pt("4a4880", 1, 0.5))
        q = rr(2, 2, w - 4, h - 4, 2.6)
        c.drawPath(q, pt(col, 0.6, 2, 0.7)), c.drawPath(q, pt(cmix(col, "ffffff", 0.35), 1, 0.8))
        z = 7.4
        lab(c, "КЛУБ", 12.6, 8.7, z * min(1, 16.5 / lwid("КЛУБ", z, BLACK())), BLACK(), pt("ffffff"))
        lab(c, f"№{n}", 29.4, 8.7, 8.6 * min(1, 13.5 / lwid(f"№{n}", 8.6, BLACK())), BLACK(), pt(cmix(col, "ffffff", 0.35)))

    return f


def party(c):
    """Танцпол в проёме: лучи и чёрные силуэты с поднятыми руками."""
    w, h = 42, 41
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=rad(w / 2, 12, 36, ["fff6c0", "ffb04a", "f0489c", "7c2cb0"], [0, 0.28, 0.66, 1])))
    for i in range(14):
        a = 0.15 + i * (pi - 0.3) / 13
        c.drawPath(poly([(w / 2, 8), (w / 2 + 60 * cos(a), 8 + 60 * sin(a)), (w / 2 + 60 * cos(a + 0.10), 8 + 60 * sin(a + 0.10))]), pt("ffffff", 0.22))
    q = rnd(4)
    for r, (y, s, col) in enumerate(((30, 0.8, "8c2c88"), (35, 1.0, "4c1660"), (40, 1.25, "22083a"))):
        for i in range(8):
            x = (i + 0.5 * (r % 2)) * 5.9 + q.uniform(-0.7, 0.7)
            c.drawPath(ell(x, y - 6.2 * s, 1.55 * s, 1.9 * s), pt(col))
            c.drawPath(rr(x - 2.5 * s, y - 4.2 * s, 5 * s, 12 * s, 2 * s), pt(col))
            for d in (-1, 1):
                if q.random() < 0.72:
                    c.drawPath(kit.curve([(x + d * 2 * s, y - 3 * s), (x + d * 3.3 * s, y - 7 * s), (x + d * q.uniform(1.6, 3.6) * s, y - 11.5 * s)]), pt(col, 1, 1.25 * s, cap=1))


def share(c, dim=False):
    """Вывеска над стойкой: «Твоя доля»."""
    w, h = 100, 22
    c.drawRect(skia.Rect.MakeWH(w, h), pt("14112c"))
    tubes(c, "ТВОЯ ДОЛЯ", w / 2, 11.4, 14, "3fe0ff", 88, dim)


def digits(dim):
    def f(c):
        w, h = 100, 26
        c.drawRect(skia.Rect.MakeWH(w, h), pt("14112c"))
        tubes(c, "600 000 $", w / 2, 13.4, 19, "ffd23c", 90, dim)

    return f


def draw7(tx):
    G.drawings(tx, "misha")
    for n in (10, 11, 12, 13):
        tx.add(f"club{n}", 120, 36, bigsign(n), 9)
    tx.add("club13d", 120, 36, bigsign(13, True), 9)
    for n in range(1, 10):
        tx.add(f"mini{n}", 40, 17, smallsign(n), 11, )
    tx.add("party", 42, 41, party, 12)
    tx.add("share", 100, 22, share, 9), tx.add("shared", 100, 22, lambda c: share(c, True), 9)
    tx.add("dig", 100, 26, digits(False), 9), tx.add("digd", 100, 26, digits(True), 9)


V5.EXTRA5.append(draw7)


# ------------------------------------------------------------ Миша
def clubwall():
    """Стена клуба за Мишей: полосы света, кирпич, вывески."""
    if "cw" in _K:
        return _K["cw"]
    tx = V5.atlas()
    g = Geo()
    g.box((0, 3.2, 2.0), (9, 0.3, 5.4), WALLC[0])
    q = rnd(6)
    for i in range(9):
        g.box((-3.2 + i * 0.8, 3.02, 2.0), (0.07, 0.05, 4.6), TUBE[i % 6])
    for i, (x, z, n) in enumerate(((-1.35, 2.75, 10), (1.25, 2.30, 11), (-1.15, 1.35, 12))):
        g.box((x, 2.86, z), (2.1, 0.14, 0.66), BOARD, ch=0.03)
        quad(g, (x - 1.0, 2.785, z - 0.30), (1, 0, 0), (0, 0, 1), 2.0, 0.60, NEONT, tx.full(f"club{n}"))
    _K["cw"] = g.done()
    return _K["cw"]


def mini(n):
    k = f"mini{n}"
    if k not in _K:
        g = Geo()
        g.box((0, 0.008, 0), (0.200, 0.016, 0.085), BOARD, ch=0.004)
        quad(g, (-0.098, -0.0012, -0.0408), (1, 0, 0), (0, 0, 1), 0.196, 0.0816, NEONT, V5.atlas().full(k))
        _K[k] = g.done()
    return _K[k]


def s7a(t):
    """Миша крупно: вокруг головы кружатся его клубы, на «тошнит» он зеленеет и надувает щёки."""
    tx = V5.atlas()
    pl = inplace("p7", (-0.55, -0.62, 0.56))
    u, n = t - TM, t - SK
    w = u / (TW - TM)
    gk = 0 if n < 0.10 else 1 if n < 0.24 else 2
    a = str(gk) if gk else ""
    heave = sin(cl(n / 0.42) * pi) if n > 0 else 0.0
    h2 = sin(cl((n - 0.62) / 0.40) * pi) if n > 0.62 else 0.0
    sway = 5.0 * sin(u * 3.0) + 2.0 * io_(t, SK, SK + 0.3) * sin(u * 11)
    blink = 0.42 < u < 0.50 or 0.02 < n < 0.12
    ey = "shut" if blink and not gk else "half" + a if not 0.62 < n < 0.92 else "shut" + a
    puff = round(4 * (0.9 * io_(t, SK + 0.02, SK + 0.22) * (0.72 + 0.28 * sin(n * 13)) if n > 0 else 0)) / 4
    M = T_(0, 0, -0.012 * h2) @ R_("z", 180)
    X = Heap()
    U, H_ = stoit(X, tx, M, "misha", "white", (), tilt=2 + 5 * heave + 6 * h2, eyes=ey, mouth=("shutM" if n < 0.06 else f"sick{a}M"), jaw=0.0, turn=sway * 0.8, roll=sway * 0.55, nod=2 + 5 * heave + 7 * h2, leg=False, shape=dict(puff=puff) if puff else None)
    c = (M @ np.array([0, 0.02, 1.80, 1.0]))[:3] + np.array([0, -0.03 * heave, 0])
    m = 8
    for i in range(m):  # клубы кружатся вокруг головы, как звёздочки
        b = 2 * pi * i / m + 2.6 * u + 1.4 * max(0, n) ** 1.3
        r = 0.215
        p = c + np.array([r * sin(b), -r * cos(b) * 0.92, 0.040 * cos(b) + 0.035 + 0.010 * sin(3 * b + t * 5)])
        k = max(0.02, pop(t, TM - 0.2 + 0.05 * i, 0.3))
        X.add(mini(1 + (i * 4) % 9), T_(*p) @ R_("z", math.degrees(b)) @ R_("x", 10 * cos(b)) @ S_(0.74 * k))
        if cos(b) > 0.3:
            X.light(tuple(p + [0, -0.05, 0]), NEON[(1 + (i * 4) % 9) % 6], 0.24, 0.40)
    X.light((-0.7, -0.8, 1.9), "70e0ff", 1.3, 0.35)
    X.light((0.8, -0.3, 1.8), "ff50b0", 1.1, 0.40)
    B_ = Heap()
    B_.add(clubwall())
    B_.light((-1.2, 2.2, 2.6), "ff60c0", 3.6, 0.8), B_.light((1.6, 2.2, 1.6), "50c8ff", 3.6, 0.7)
    E = np.array([mix(-0.08, 0.04, w), mix(-0.98, -0.80, io_(u, 0, 1.4)) + 0.02 * heave, mix(1.62, 1.70, w)])
    v = (E, (0, 0, mix(1.700, 1.690, w)), 38, 2.5 * sin(u * 2.2) * io_(t, SK, SK + 0.3))

    def beams(c_):  # лучи прожекторов
        for i in range(5):
            x = 540 + 520 * sin(u * 0.9 + i * 1.7)
            c_.drawPath(poly([(x * 0.6 + 200, -40), (x - 170, 1960), (x + 90, 1960)]), pt(NEON[i % 5], 0.10, mode="Plus", blur=14))

    return [Far((pl, B_, v, ((0, 3, 2), 5.0)), soft=7.0, over=beams), Near((pl, X, v, ((0, 0, 1.6), 0.62)), line=0.010, key=71)]


# ------------------------------------------------------------ улица клубов
CX, CY = 20.0, {10: 2.0, 11: 19.0, 12: 36.0, 13: 55.0}  # фасады по правой стороне проспекта


def club(n, on=True):
    """Фасад клуба: ноль — порог двери, лицом в −y."""
    k = f"club{n}{on}"
    if k in _K:
        return _K[k]
    tx = V5.atlas()
    W_ = WALLC[n % 4]
    T1, T2_ = (TUBE[(n * 5 + 3) % 6], TUBE[(n * 5 + 4) % 6]) if on else (TUBED, TUBED)
    if n == 13 and on:
        T1, T2_ = TUBE[0], TUBE[2]
    g = Geo()
    for s in (-1, 1):
        g.box((s * 4.8, 3.2, 4.6), (5.2, 6.4, 9.2), W_)
        for i in range(4):
            g.box((s * (2.95 + i * 1.25), -0.06, 3.4), (0.13, 0.12, 5.2), T1 if i % 2 else T2_)
        g.box((s * 2.42, -0.16, 2.2), (0.46, 0.50, 4.4), TRIM, ch=0.05)
        for j in range(7):
            g.lathe([(0, 0.09), (0.09, 0.05), (0.11, -0.02), (0.07, -0.10)], BULB if on else TUBED, T_(s * 2.42, -0.46, 0.55 + j * 0.58) @ R_("x", 90), 12)
        for y in (-1.2, -3.6, -6.0):  # столбики
            g.lathe([(0, 0), (0.22, 0), (0.22, 0.05), (0.05, 0.10), (0.045, 0.95), (0.09, 1.0), (0, 1.09)], BRASS, T_(s * 1.95, y, 0.12), 18)
        for y in (-1.2, -3.6):
            g.tube([(s * 1.95, y - 2.4 * v_, 1.05 - 0.30 * 4 * v_ * (1 - v_)) for v_ in np.linspace(0, 1, 9)], 0.05, RIBM, 8)
    g.box((0, 3.2, 7.0), (4.6, 6.4, 4.4), W_)
    g.box((0, -0.16, 4.62), (5.3, 0.50, 0.46), TRIM, ch=0.05)
    for j in range(8):
        g.lathe([(0, 0.09), (0.09, 0.05), (0.11, -0.02), (0.07, -0.10)], BULB if on else TUBED, T_(-2.0 + j * 0.572, -0.46, 4.62) @ R_("x", 90), 12)
    g.box((0, 2.9, 9.35), (15.6, 7.2, 0.35), TRIM, ch=0.04)
    quad(g, (-2.2, 0.9, 0.1), (1, 0, 0), (0, 0, 1), 4.4, 4.35, NEONT, tx.full("party"))
    g.box((0, -0.62, 6.95), (12.6, 0.55, 3.95), BOARD, ch=0.10)
    quad(g, (-6.1, -0.905, 5.12), (1, 0, 0), (0, 0, 1), 12.2, 3.66, NEONT, tx.full(f"club{n}" if on else "club13d"))
    g.box((0, -3.9, 0.10), (3.1, 7.8, 0.06), CARPET)
    g.box((0, -3.5, -0.05), (17.0, 9.0, 0.24), WETS)
    _K[k] = g.done()
    return _K[k]


def leaf():
    if "leaf" not in _K:
        g = Geo()
        g.box((1.08, 0.0, 2.18), (2.14, 0.14, 4.30), DOORB, ch=0.03)
        g.lathe([(0.52, 0), (0.60, 0), (0.60, 0.06), (0.52, 0.06)], BRASS, T_(1.08, -0.07, 3.0) @ R_("x", 90), 32)
        g.lathe([(0, 0.02), (0.52, 0.02)], lum("ffb0e8", 0.5), T_(1.08, -0.07, 3.0) @ R_("x", 90), 32)
        g.tube([(1.94, -0.22, 1.2), (1.94, -0.22, 2.2)], 0.045, BRASS, 10)
        _K["leaf"] = g.done()
    return _K["leaf"]


def ribhalf():
    if "ribh" not in _K:
        g = Geo()
        n = 14
        for i in range(n):  # лента от столбика к середине
            a, b = i / n, (i + 1) / n
            z = lambda q: 1.45 - 0.16 * 4 * q * (1 - 0.5 * q) * 0.5
            for d in (-0.01, 0.01):
                P = [(2.3 * a, d, z(a) - 0.17), (2.3 * b, d, z(b) - 0.17), (2.3 * b, d, z(b) + 0.17), (2.3 * a, d, z(a) + 0.17)]
                g.face(P if d < 0 else P[::-1], RIBM)
        _K["ribh"] = g.done()
        g = Geo()  # бант
        for s in (-1, 1):
            F.limb(g, [(0, 0, 0), (s * 0.28, -0.05, 0.16), (s * 0.58, -0.05, 0.10), (s * 0.50, 0.02, -0.10), (s * 0.16, 0.02, -0.06), (0, 0, 0)], [0.05, 0.12, 0.16, 0.14, 0.09, 0.05], RIBM, 16, 22)
            F.limb(g, [(0, 0, 0), (s * 0.16, -0.03, -0.30), (s * 0.24, -0.03, -0.66)], [(0.05, 0.02), (0.11, 0.02), (0.13, 0.015)], RIBM, 14, 12)
        g.lathe([(0, 0.13), (0.11, 0.09), (0.14, 0), (0.11, -0.09), (0, -0.13)], RIBM, R_("x", 90), 18)
        _K["bow"] = g.done()
    return _K["ribh"], _K["bow"]


def cbase(n):
    return T_(CX, CY[n], 0.12) @ R_("z", -90)


def s7b(t):
    """Мимо трёх горящих клубов к тёмному четвёртому: лента лопается, двери настежь, загорается №13."""
    tx = V5.atlas()
    if "p7s" not in _K:
        sk, skp = night.nightsky()
        _K["p7s"] = Place(_K["a"], np.full((8, 8, 3), (60, 44, 34), "u1"), (-5, 5, 1.0), sk, skp, L=tuple(un(np.array((-0.62, -0.50, 0.60)))), fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0), far=1600.0)
    d = night.street()
    X = Heap()
    X.add(d["low"]).add(d["front"]).add(d["high"]).add(d["street"])
    night.flow(X, t, seed=9, n=16, hole=(CX, CY[13], 26), eye=(4, CY[13]))
    N_ = Heap()
    n = t - NUM
    on = n > 0 and not (0.07 < n < 0.12 or 0.19 < n < 0.22)
    for q in (10, 11, 12):
        N_.add(club(q), cbase(q))
        N_.light((CX - 3.4, CY[q], 6.6), NEON[(q * 5 + 3) % 6], 11.0, 0.95), N_.light((CX - 2.6, CY[q], 2.2), "ffb870", 7.0, 0.8)
    B = cbase(13)
    N_.add(club(13, on), B)
    o = t - RC
    k = 0.0 if o < 0.03 else (1 - (1 - cl((o - 0.03) / 0.34)) ** 2.4) * (1 + 0.07 * sin(cl((o - 0.2) / 0.5) * 12) * (1 - cl((o - 0.2) / 0.5)))
    for s in (-1, 1):
        M = B @ T_(s * 2.16, 0.10, 0) @ (np.eye(4) if s < 0 else S_(-1, 1, 1)) @ R_("z", -112 * k)
        N_.add(leaf(), M)
    rh, bow = ribhalf()
    if o < 1.2:
        f = cl(o / 0.42) if o > 0 else 0.0
        for s in (-1, 1):
            N_.add(rh, B @ T_(s * 2.3, -0.95, 0.0) @ (np.eye(4) if s < 0 else S_(-1, 1, 1)) @ T_(0, 0, 1.45) @ R_("y", 84 * f**1.5) @ R_("z", 34 * sin(f * 7) * (f > 0)) @ T_(0, 0, -1.45))
        z = 1.30 + (3.6 * o - 5.0 * o * o if o > 0 else 0.0)
        if z > 0.1:
            N_.add(bow, B @ T_(0.5 * max(0, o), -1.02 - 2.6 * max(0, o), z) @ R_("y", 420 * max(0, o)))
    if o > 0.02:
        N_.light(tuple((B @ np.array([0, -1.6, 2.2, 1]))[:3]), "ffc060", 11.0, 1.5 * io_(o, 0.02, 0.2))
    if on:
        N_.light(tuple((B @ np.array([0, -3.4, 6.6, 1]))[:3]), "ff50b0", 13.0, 1.25)
        for i in range(26):  # серебряный дождь у входа
            pass
    if n > -0.2:
        q = rnd(17)
        for i in range(5):  # люди бегут внутрь
            s = -1 if i % 2 else 1
            a = t - (NUM - 0.25 + 0.13 * i)
            if a < 0:
                continue
            y = -12.5 + 7.4 * a
            if y > 1.2:
                continue
            x = s * mix(4.2 + 0.6 * i, 0.55, cl((y + 12.5) / 9.0))
            hd = math.degrees(math.atan2(-(s * mix(4.2 + 0.6 * i, 0.55, cl((y + 13.0) / 9.0)) - x) * -1, 0.5)) * -1
            F.run(N_, B @ T_(x, y, 0.0) @ R_("z", hd), a * 1.9 + i * 0.3, ("grey", "teal", "wine", "navy", "white")[i], ("dark", "fair", "red", "black", "fair")[i], reach=0.6 if i % 2 else 0.0)
    E = key(t, [(TW - 0.05, (3.6, -17.0, 3.2)), (TW + 0.40, (4.6, 6.0, 3.0)), (RC - 0.18, (2.6, CY[13] - 8.5, 2.0)), (NUM, (1.2, CY[13] - 4.0, 1.9)), (TI - 0.30, (4.4, CY[13] - 1.6, 2.1)), (TI, (17.2, CY[13], 2.3))])
    a = key(t, [(TW - 0.05, (CX - 2.0, 9.0, 5.4)), (TW + 0.40, (CX - 1.0, 32.0, 5.4)), (RC - 0.18, (CX, CY[13], 4.3)), (NUM, (CX, CY[13], 4.9)), (TI - 0.30, (CX, CY[13], 4.6)), (TI, (CX + 4, CY[13], 2.3))])
    s = shake(t, [(RC + 0.20, 0.10, 5.0), (NUM, 0.10, 6.0)])
    v = (E + s, a + s * 0.7, 62, 0.0)

    def sky(c):  # прожекторы над новым клубом
        if n < 0.1:
            return
        k_ = c.getTotalMatrix().getScaleX()
        view = View(*v[:3], int(round(W * k_)), int(round(H * k_)), v[3])
        for i in range(4):
            x, y, dd = p2(view, k_, (B @ np.array([-5.4 + 3.6 * i, 2.5, 9.6, 1]))[:3])
            b = -pi / 2 + 0.55 * sin(t * 2.2 + i * 1.9)
            L_ = 1500
            c.drawPath(poly([(float(x) - 8, float(y)), (float(x) + L_ * cos(b - 0.05), float(y) + L_ * sin(b - 0.05)), (float(x) + L_ * cos(b + 0.05), float(y) + L_ * sin(b + 0.05)), (float(x) + 8, float(y))]), pt(("ff80c8", "80e8ff", "ffe080", "c8a0ff")[i], 0.30 * cl((n - 0.1) / 0.15), mode="Plus", blur=5))

    def glow(c):
        z = io_(t, TI - 0.16, TI)
        if z > 0.01:
            c.drawRect(skia.Rect.MakeWH(W, H), pt("ffd8a0", 0.85 * z))

    return [Far((d["pl"], X, v, ((8, 40, 6), 60.0)), soft=0.0, over=sky), Near((_K["p7s"], N_, v, ((CX - 3, CY[13] - 12, 4), 34.0)), line=0.03, key=72), glow]


# ------------------------------------------------------------ стойка и твоя доля
FW_, FD_ = 0.352, 0.372  # контур под половину: 30 пачек в три слоя
HX = 0.215
BAR = 1.05


def bar():
    """Стойка бара, полки с бутылками, шар."""
    if "bar7" in _K:
        return _K["bar7"], _K["bar7b"]
    g = Geo()
    g.box((0, 0.10, BAR - 0.03), (3.4, 0.78, 0.06), GLOSS, ch=0.012)
    g.box((0, 0.12, 0.5), (3.3, 0.66, 0.96), DOORB)
    g.box((0, -0.292, BAR - 0.03), (3.4, 0.012, 0.022), TUBE[0])
    for i in range(12):
        g.box((-1.5 + i * 0.27, -0.215, 0.52), (0.02, 0.02, 0.78), TUBE[4 if i % 2 else 1])
    _K["bar7"] = g.done()
    g = Geo()
    q = rnd(14)
    g.box((0, 2.3, 2.7), (8.0, 0.2, 5.6), WALLC[0])
    for r in range(5):
        z = 1.05 + r * 0.42
        g.box((0, 2.08, z - 0.02), (4.6, 0.30, 0.03), GLOSS)
        g.box((0, 1.925, z - 0.02), (4.6, 0.012, 0.022), TUBE[(r + 1) % 5])
        x = -2.15
        while x < 2.15:
            h, w = q.uniform(0.22, 0.31), q.uniform(0.032, 0.045)
            g.lathe([(0, 0), (w, 0), (w, h * 0.58), (w * 0.42, h * 0.74), (w * 0.36, h * 0.96), (0, h)], BOTT[q.integers(0, 5)], T_(x, 2.06, z), 14)
            x += q.uniform(0.10, 0.17)
    _K["bar7b"] = g.done()
    return _K["bar7"], _K["bar7b"]


def frame7(side, on=1.0, m=None):
    """Неоновый контур на стойке."""
    k = f"fr7{side}{id(m)}{on > 0}"
    if k not in _K:
        g = Geo()
        x, a, b = side * HX, FW_ / 2 + 0.012, FD_ / 2 + 0.012
        z = BAR + 0.006
        g.tube([(x - a, -b, z), (x + a, -b, z), (x + a, b, z), (x - a, b, z), (x - a, -b, z)], 0.0052, m if on > 0 else TUBED, 8)
        _K[k] = g.done()
    return _K[k]


def sign7(t, prog=0.0, dig=None):
    """Табло «Твоя доля / 600 000 $» с полосой: сколько уже внесено."""
    tx = V5.atlas()
    n = t - D6
    lit = 9 if dig is None else dig
    k = f"sg7{t > TI + 0.10}{lit}{round(prog * 20)}"
    if k in _K:
        return _K[k]
    g = Geo()
    y, z = 0.44, BAR + 0.09
    g.box((0, y + 0.035, z + 0.255), (0.96, 0.06, 0.56), BOARD, ch=0.012)
    for s in (-1, 1):
        g.tube([(s * 0.36, y + 0.03, BAR), (s * 0.36, y + 0.03, z)], 0.012, BRASS, 10)
    quad(g, (-0.46, y, z + 0.315), (1, 0, 0), (0, 0, 1), 0.92, 0.2024, NEONT, tx.full("share" if t > TI + 0.10 else "shared"))
    ch = 9
    for i in range(ch):  # цифры загораются по одной
        a, b = i / ch, (i + 1) / ch
        nm = "dig" if i < lit else "digd"
        quad(g, (-0.46 + 0.92 * a, y, z + 0.070), (1, 0, 0), (0, 0, 1), 0.92 / ch, 0.2392, NEONT, tx.uv(nm, (100 * a, 26), (100 * b, 26), (100 * b, 0), (100 * a, 0)))
    for i in range(20):  # полоса
        g.box((-0.437 + i * 0.046, y - 0.004, z + 0.034), (0.038, 0.008, 0.036), TUBE[3] if i < round(prog * 20) else TUBED)
    _K[k] = g.done()
    return _K[k]


def barscene(t, v, X, green=0.0):
    pl = inplace("p7b", (-0.45, -0.66, 0.60))
    a, b = bar()
    B_ = Heap()
    B_.add(b)
    B_.light((-1.4, 1.2, 2.4), "ff60c0", 3.0, 0.9), B_.light((1.5, 1.2, 1.8), "50c8ff", 3.0, 0.8), B_.light((0, 1.3, 1.2), "ffb060", 2.4, 0.7)
    X.add(a)

    def spots(c):
        for i in range(16):  # зайчики от шара
            q = rnd(90 + i)
            x = (q.uniform(0, 1300) + t * 170 * (1 if i % 2 else -1)) % 1300 - 110
            y = q.uniform(60, 1200)
            c.drawPath(ell(x, y, 34, 24), pt(NEON[i % 6], 0.28, mode="Plus", blur=6))

    return [Far((pl, B_, v, ((0, 2.1, 1.8), 3.0)), soft=8.0, over=spots), Near((pl, X, v, ((0, 0.1, 1.15), 0.9)), line=0.010, key=73)]


def s7c(t):
    """Камера влетает к стойке: табло «Твоя доля», цифры по одной, два пустых контура."""
    u, n = t - TI, t - D6
    X = Heap()
    lit = 0 if n < 0 else min(9, 1 + int(n / 0.055))
    X.add(sign7(t, 0.0, lit))
    e = t - (s_(22, 4) - 0.05)
    bl = e > 0 and (e % 0.30 < 0.17 or e > 0.75)
    for s in (-1, 1):
        X.add(frame7(s, 1 if bl else 0, TUBE[1]))
        if bl:
            X.light((s * HX, 0, BAR + 0.05), "3fe0ff", 0.42, 0.7)
    X.light((0, 0.22, BAR + 0.45), "ffd060", 1.0, 0.25 + 0.6 * lit / 9)
    X.light((-0.8, -0.6, 1.9), "ff70c0", 1.6, 0.45), X.light((0.9, -0.5, 1.8), "60d0ff", 1.6, 0.45)
    w = io_(u, 0, 0.55)
    w2 = cl(u / (TP8 - TI))
    E = np.array([mix(0.0, 0.12, w2) - 0.10, mix(-2.6, -1.06, w) + 0.05 * w2, mix(1.55, 1.83, w)])
    v = (E, (0, mix(0.4, 0.15, w), mix(1.35, 1.150, w)), 50, 0.0)
    L_ = barscene(t, v, X)
    z = 1 - io_(u, 0, 0.18)
    if z > 0.01:
        L_.append(lambda c: c.drawRect(skia.Rect.MakeWH(W, H), pt("ffd8a0", 0.8 * z)))
    return L_


SHOTS7 = [(s7a, TM, ("рывок", 30, 0, 0.12)), (s7b, TW, ("рывок", 34, 0, 0.12)), (s7c, TI, None)]
