"""К32–К34: кресло уезжает в темноту → голый бетон и очередь «владельцев» → Миша с чемоданом, деньги в сумку → к Вадиму."""
from listy import *
from listy import _K
import mixkit as MX
import night, rooms, wheels
import z1, z2, z3
import sumka as SU
import dengi as DE
import r02, r03, r04, r05, r06, r08, r09

T32 = r09.T32
GO32 = at("не будет") - 0.06  # кресло поехало
OFF32 = at("остаётся клуб") - 0.10  # свет погас
ON32 = at("остаётся клуб") + 0.16  # лампочка зажглась
T32b = at("Но там") - 0.05
TURN32 = at("таких же") + 0.02  # очередь обернулась
T33 = at("Всю ночь") - 0.06
T33b = at("Мишу, забираешь") - 0.10
MON = at("забираешь деньги") - 0.02
T34 = at("и сразу") - 0.05
PAN34 = (at("отдать его") - 0.10, at("отдать его") + 0.50)
T35 = at("А он уже") - 0.06

BETA = mat2("a4b0cc", "7c89ac", "3c4768", "161e34", "dfe8fb", "8498c4", hiw=0.25, line=0.55)
BETB = mat2("98a4c2", "707da2", "364062", "141b30", "d2dcf4", "7c90be", hiw=0.25, line=0.55)
BETF = mat2("808cac", "5c688c", "2a3352", "0f1526", "bccae8", "6a7eae", hiw=0.25, line=0.4)
HOLE = mat2("3a4466", "2a3250", "161c32", "080c18", "6a7aa8", "3a4a78", hiw=0, line=0.3)
BRKR = mat2("c8705c", "9c4c46", "4c2438", "200e1c", "ffb8a0", "a85c58", hiw=0.2, line=0.5)
BAGC = mat2("e6e0d4", "bcb2a8", "6a6078", "2a2438", "ffffff", "c8b8b0", hard=0, hiw=0.3, line=0.7)
BUCK = mat2("ffd04a", "e09828", "7c4a30", "2c1820", "fff2b0", "f0b040", hard=0, hiw=0.7, line=0.7)
WOODL = mat2("e8b478", "bc8450", "64403c", "281620", "ffe4b8", "d09860", hard=0, hiw=0.3, line=0.7)
BLACKW = mat2("4a5070", "2a2e48", "121528", "05060e", "98a4d0", "3c4468", hard=0, hiw=0.7, line=0.6)
FILMM = mat2("dfeaff", "aebfe8", "5a6aa4", "22305c", "ffffff", "9ab4f0", hard=0, hiw=1.0, line=0.6)
DOORM_ = mat2("7486b4", "4e5e8e", "222c50", "0c1226", "c0d0f8", "5a70ac", hiw=0.5, line=0.8)
BULBON = lum("fff0c0", 1.0)
BULBOF = lum("6a6480", 0.0)
PAPO = mat2("ffffff", "f6f0e6", "a49cc0", "3a3458", "ffffff", "f6e6d8", tex=1, hiw=0, line=0.7)


# ------------------------------------------------------------ рисунки
def owner(c):
    """Одинаковый лист у каждого в очереди."""
    w, h = 36, 26
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fffaf0"))
    c.drawRect(skia.Rect.MakeXYWH(1.0, 1.0, w - 2, h - 2), pt("ff4fa8", 1, 0.8))
    fit = lambda s, y, z, p, m=31: lab(c, s, w / 2, y, z * min(1, m / lwid(s, z, BLACK())), BLACK(), pt(p))
    fit("ВЛАДЕЛЕЦ", 7.6, 7.4, "1b1838"), fit("КЛУБА", 14.8, 6.0, "1b1838", 20), fit("600 000 $", 21.4, 5.0, "e0245c", 24)


def tomorrow(c):
    """Записка на двери."""
    w, h = 30, 21
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fff6c8"))
    fit = lambda s, y, z, p, m=26: lab(c, s, w / 2, y, z * min(1, m / lwid(s, z, BLACK())), BLACK(), pt(p))
    fit("БУДУ", 6.4, 7.0, "1b1838"), fit("ЗАВТРА", 13.6, 7.0, "1b1838"), fit("Миша", 18.8, 3.0, "e0245c")


def tag34(c):
    w, h = 30, 14
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fffaf0"))
    c.drawRect(skia.Rect.MakeXYWH(0.7, 0.7, w - 1.4, h - 1.4), pt("e0303c", 1, 0.6))
    lab(c, "ВАДИМУ", w / 2, 5.2, 6.2 * min(1, 26 / lwid("ВАДИМУ", 6.2, BLACK())), BLACK(), pt("1b1838"))
    lab(c, "300 000 $", w / 2, 10.8, 4.0, BLACK(), pt("2c8a4c"))


def draw10(tx):
    tx.add("owner", 36, 26, owner, 16), tx.add("tomorrow", 30, 21, tomorrow, 14)


V5.EXTRA5.append(draw10)


# ------------------------------------------------------------ голый бетон
RX, RY0, RY1, RH = 4.2, -5.5, 8.6, 3.7
BULB = np.array([0.35, 1.6, 2.55])
DOOR = np.array([-0.9, RY1 - 0.05, 0.0])


def beton():
    """Будущий клуб: плиты, дыры от опалубки, провода, мешки, стремянка, шар в плёнке, вывеска без света."""
    if "beton" in _K:
        return _K["beton"]
    q = rnd(23)
    tx = atlas()
    g = Geo()
    for i in range(7):  # дальняя стена
        for k in range(3):
            x, z = -RX + 0.6 + 1.2 * i, RH * (k + 0.5) / 3
            g.box((x, RY1 + 0.15, z), (1.185, 0.3, RH / 3 - 0.015), BETA if (i + k) % 3 else BETB)
            for a in (-0.35, 0.35):
                g.box((x + a, RY1 - 0.001, z), (0.045, 0.01, 0.045), HOLE)
    for s in (-1, 1):  # боковые
        for i in range(12):
            for k in range(3):
                y, z = RY0 + 0.6 + 1.2 * i, RH * (k + 0.5) / 3
                g.box((s * (RX + 0.15), y, z), (0.3, 1.185, RH / 3 - 0.015), BETA if (i + k + (s > 0)) % 3 else BETB)
                for a in (-0.35, 0.35):
                    g.box((s * RX, y + a, z), (0.012, 0.045, 0.045), HOLE)
    for i in range(6):
        for k in range(12):
            g.box((-RX + 0.7 + 1.4 * i, RY0 + 0.6 + 1.2 * k, -0.085), (1.392, 1.192, 0.2), BETF)
    g.box((0, (RY0 + RY1) / 2, RH + 0.1), (2 * RX, RY1 - RY0, 0.2), BETB)
    for y in (-2.0, 2.4, 6.2):  # балки
        g.box((0, y, RH - 0.16), (2 * RX, 0.34, 0.34), BETA, ch=0.02)
    # кирпичная заплатка слева
    for r in range(11):
        for c_ in range(6):
            g.box((-RX + 0.02, 3.0 + 0.27 * c_ + (0.13 if r % 2 else 0), 0.08 + 0.135 * r), (0.05, 0.255, 0.12), BRKR, ch=0.008)
    for i, (x, y) in enumerate(((-1.8, 2.4), (2.4, 2.4), (-0.6, 6.2), (1.7, 6.2))):  # провода из балок
        P = [(x, y - 0.18, RH - 0.30)]
        for k in range(6):
            P.append((x + 0.10 * sin(k * 1.3 + i), y - 0.20 - 0.02 * k, P[-1][2] - 0.13 - 0.02 * (i % 2)))
        g.tube(P, 0.011, BLACKW, 7)
    P = [(BULB[0] + 0.012 * sin(k), BULB[1], RH - 0.02 - (RH - BULB[2] - 0.16) * k / 8) for k in range(9)]
    g.tube(P, 0.009, BLACKW, 7)
    g.lathe([(0.020, 0.0), (0.024, 0.09), (0.012, 0.11)], BLACKW, T_(BULB[0], BULB[1], BULB[2] + 0.055), 16)
    for i in range(9):  # арматура из пола
        g.tube([(3.2 + 0.09 * (i % 3), -0.6 + 0.10 * (i // 3), 0), (3.2 + 0.09 * (i % 3) + 0.02 * (i % 2), -0.6 + 0.10 * (i // 3), 0.62 + 0.08 * (i % 4))], 0.012, BRKR, 7)
    # мешки цемента
    for i, (x, y, z, a) in enumerate(((-3.2, 0.4, 0, 8), (-2.55, 0.35, 0, -6), (-3.1, 0.95, 0, 4), (-2.9, 0.45, 0.17, 20), (-2.95, 0.6, 0.34, -12))):
        rooms.pillow(g, (0.62, 0.42, 0.17), BAGC, T_(x, y, z + 0.085) @ R_("z", a), 3.0)
        g.box((x, y, z + 0.1705), (0.24, 0.14, 0.004), V5.FOLDK[1], R_("z", 0), ch=0.002)
    # ведро
    g.lathe([(0, 0), (0.115, 0), (0.15, 0.27), (0.157, 0.27), (0.157, 0.285), (0.143, 0.285), (0.11, 0.02), (0, 0.02)], BUCK, T_(-2.0, 0.15, 0), 28)
    # стремянка
    for s in (-1, 1):
        for yy, tl in ((-0.42, 1), (0.42, -1)):
            g.tube([(-3.35 + s * 0.24, 5.4 + yy, 0), (-3.35 + s * 0.17, 5.4, 1.95)], 0.024, WOODL, 8)
    for i in range(6):
        k = (i + 0.7) / 6.6
        g.box((-3.35, 5.4 - 0.42 * (1 - k), 1.95 * k), (0.46, 0.09, 0.028), WOODL, ch=0.006)
    # зеркальный шар в плёнке: клуб так и не открылся
    a = np.linspace(-pi / 2, pi / 2, 9)
    g.lathe([(0.30 * max(0.0, cos(v)), 0.30 + 0.30 * sin(v)) for v in a], FILMM, T_(-1.55, 0.95, 0), 14, 60)
    # дверь с запиской
    g.box((DOOR[0], DOOR[1] - 0.02, 1.06), (1.06, 0.10, 2.12), BLACKW, ch=0.01)
    g.box((DOOR[0], DOOR[1] - 0.06, 1.03), (0.92, 0.07, 2.04), DOORM_, ch=0.02)
    g.box((DOOR[0] + 0.34, DOOR[1] - 0.12, 1.02), (0.13, 0.05, 0.026), V5.BRS, ch=0.006)
    w = 0.50
    quad(g, (DOOR[0] - w / 2, DOOR[1] - 0.102, 1.42), (1, 0, 0), (0, 0, 1), w, w * 0.7, PAPO, tx.full("tomorrow"))
    _K["beton"] = g.done()
    # вывеска висит на одном проводе
    g = Geo()
    g.box((0, 0.05, 0), (2.36, 0.08, 0.60), p7.BOARD, ch=0.02)
    quad(g, (-1.14, 0.008, -0.274), (1, 0, 0), (0, 0, 1), 2.28, 0.547, p7.NEONT, tx.full("vudud"))
    _K["betonv"] = g.done()
    for on, m in ((0, BULBOF), (1, BULBON)):
        g = Geo()
        g.lathe([(0, -0.062), (0.030, -0.052), (0.044, -0.022), (0.040, 0.012), (0.022, 0.044), (0.018, 0.060)], m, None, 20)
        _K["lamp", on] = g.done()
    return _K["beton"]


def betpl(k, L=(-0.35, -0.62, 0.70), fog=(26, 34, 66, 9.0, 24.0, 0.55, 40.0)):
    if k not in _K:
        atlas()
        _K[k] = kab.place(L, fog=fog)
    return _K[k]


def vin(c, a, x=540, y=620, r0=0.18, r=1250, col="04050f"):
    """Темнота по краям: свет держит только лампочка."""
    c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(x, y, r, [p6.C_(col, 0.0), p6.C_(col, 0.0), p6.C_(col, a)], [0, r0, 1])))


def club32(X, t, sw=0.0):
    X.add(beton())
    a = 7 * sin(t * 2.1) * exp(-max(0.0, t - ON32) * 0.35)
    X.add(_K["betonv"], T_(0.55, RY1 - 0.32, 2.72) @ R_("y", 7 + 0.6 * sin(t * 1.3)))
    X.add(_K["lamp", 1], T_(*BULB))
    X.light(BULB, "ffe2a0", 6.5, 1.05), X.light(BULB + [0, 0, -0.4], "ffd890", 2.0, 0.35)
    X.light((DOOR[0], DOOR[1] - 1.2, 2.6), "ffcf8a", 2.6, 0.55)


def s32a(t):
    """Кресло в луче света; кресло откатывается в темноту, луч гаснет; лампочка — и вокруг голый бетон."""
    v = (np.array([mix(0.10, 0.0, io_(t, T32, OFF32)), -3.1, 1.42]), np.array([0.0, 0.6, 1.02]), 50, 0.0)
    if t < ON32:
        k = max(0.0, t - GO32)
        y = 0.5 * 9.0 * k**1.7
        r = -180 - 26 * io_(k, 0, 0.8)
        X = Heap()
        M = T_(0.0, y, 0.0) @ R_("z", r)
        for d in V5.throne():
            X.add(d, M)
        g = Geo()
        if "dark32" not in _K:
            for i in range(9):
                for j in range(16):
                    g.box((-5.6 + 1.4 * i, -4.4 + 1.2 * j, -0.085), (1.392, 1.192, 0.2), BETF)
            _K["dark32"] = g.done()
        X.add(_K["dark32"])
        lit = 1 - io_(t, OFF32 - 0.10, OFF32)
        X.light((0, 0.2, 3.4), "ffe8b8", 4.4, 1.0 * lit, (0, 0, -1), 0.86)
        pl = betpl("d32", (-0.30, -0.55, 0.78), (4, 5, 14, 3.4, 8.2, 1.0, 40.0))

        def over(c):  # луч сверху
            c.drawPath(poly([(500, -20), (580, -20), (960, 1330), (120, 1330)]), pt(sh=lin(0, 0, 0, 1330, [p6.C_("ffe8b8", 0.30 * lit), p6.C_("ffe8b8", 0.05 * lit)]), blur=26, mode="Plus"))
            vin(c, 0.92, 540, 900, 0.30, 1050)
            c.drawPaint(pt("04050f", 1 - lit))

        return [lambda c: c.drawPaint(pt("04050e")), Near((pl, X, v, ((0, min(y, 3.0), 0.8), 2.6)), line=0.012, key=110), over]
    X = Heap()
    club32(X, t)
    n = t - ON32
    fl = 1.0 if n > 0.16 else (0.35 if 0.05 < n < 0.10 else 0.9)
    u = cl((t - ON32) / (T32b - ON32))
    v = (np.array([0.0, mix(-3.1, -3.5, u), mix(1.42, 1.50, u)]), np.array([mix(0.0, -0.2, u), 2.6, 1.42]), 56, 0.0)

    def over(c):
        vin(c, 0.86, 580, 640, 0.20, 1350)
        c.drawPaint(pt("04050f", 1 - fl))
        c.drawPaint(pt("fff0c8", 0.35 * max(0.0, 1 - n / 0.12)))

    return [Layer((betpl("b32"), X, v, ((0, 2.0, 1.2), 5.5)), line=0.012, key=111), over]


QUE = ["n3", "n5", "n7", "n2", "n8", "n4", "n6", "n1", "n9"]


def sheet32():
    if "own32" not in _K:
        g = Geo()
        w, h = 0.40, 0.289
        quad(g, (-w / 2, -0.001, -h / 2), (1, 0, 0), (0, 0, 1), w, h, PAPO, atlas().full("owner"))
        g.face([(-w / 2, 0.001, -h / 2), (-w / 2, 0.001, h / 2), (w / 2, 0.001, h / 2), (w / 2, 0.001, -h / 2)], r09.SHW9)
        _K["own32"] = g.done()
    return _K["own32"]


def holds(m, j=0):
    """Двумя руками держит лист перед грудью."""
    A = lambda sg: dict(w=(sg * 0.205, 0.300, 1.055), el=(sg, -0.6, -0.5), hand="hold", dir_=(-sg * 0.35, 0.80, 0.35), palm=(-sg, 0.0, 0.2))
    return stand(m, L=A(-1), R=A(1), head=(0, -5 - 2 * j, 4 * (j - 1)), spine=(2, 0, 0), gap=0.02)


def s32b(t):
    """Очередь до закрытой двери; все разом оборачиваются, и у каждого одинаковый лист."""
    X = Heap()
    club32(X, t)
    u = cl((t - T32b) / (T33 - T32b))
    for i, nm in enumerate(QUE):
        y = 1.05 + 0.80 * i
        x = (0.66, 0.46, 0.30, 0.16, 0.0, -0.18, -0.38, -0.62, -0.86)[i]
        a = TURN32 + 0.045 * i
        k = back(t, a, a + 0.30, 1.4) if t > a else 0.0
        hop = 0.05 * sin(pi * cl((t - a) / 0.26))
        r = mix(14 + 6 * sin(i * 2.0), 178 + (8 if x > 0.3 else -10), k)
        M = T_(x, y, hop) @ R_("z", r)
        g = r05.person(nm, ("лист", i % 3), lambda m: holds(m, i % 3), dict(browup=0.7, sad=0.5) if i % 2 else dict(browin=0.6, press=0.5), lod=0.02 if i > 3 else 0.0)
        X.add(g, M)
        X.add(sheet32(), M @ T_(0, 0.345, 1.155) @ R_("z", 180) @ R_("x", -8))
    w = io_(u, 0.0, 0.62)
    E = np.array([mix(-0.7, -0.52, w), mix(-3.4, -1.75, w), mix(1.50, 1.74, w)])
    a = np.array([mix(-2.6, 0.12, w), mix(3.0, 2.6, w), mix(1.35, 1.04, w)])
    s = shake(t, [(TURN32 + 0.20, 0.010, 5.0)])
    v = (E + s, a + s, mix(56, 46, w), 0.0)
    return [Layer((betpl("b32"), X, v, ((0, 2.6, 1.0), 4.6)), line=0.012, key=112), lambda c: vin(c, 0.74, 560, 700, 0.30, 1400)]


# ------------------------------------------------------------ всю ночь
def s33a(t):
    """Синее купе несётся по ночному проспекту: ищешь."""
    d = night.street()
    n = t - T33
    y = 26.0 * n
    X = Heap()
    MX.town(X)
    M = MX.drive(X, -9.0, y, roll=-y / 0.35 * 57.3, brake=0.35, squat=-0.8, yaw=5 * sin(n * 5.0))
    MX.lamplight(X, y + 6, 1)
    night.flow(X, t, seed=9, n=24, hole=(-9.0, y, 30), eye=(-9.0, y), v0=8.0)
    k = io_(n, 0.0, T33b - T33)
    s = 0.012 * np.array([sin(t * 47), 0, sin(t * 61 + 1)])
    E = np.array([mix(-11.8, -10.6, k), y - mix(7.6, 6.2, k), mix(0.75, 1.25, k)]) + s
    a = np.array([mix(-8.4, -8.9, k), y + 3.0, mix(1.35, 1.15, k)])
    v = (E, a, 62, mix(-3, 2, k))

    def over(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        MX.rain(c, view, kk, t, v=(0, 26, 0), n=300, seed=4, near=0.6, a=0.45)
        for i in range(2):
            MX.spray(c, view, kk, (t * 1.0 + 0.17 * i) % 0.34, (-9.0 + 0.75 * (-1) ** i, y - 1.6, 0.05), (0.1 * (-1) ** i, -1, 0.35), n=110, seed=3 + i, sp=8.0, a=0.6)

    return [Layer((d["pl"], X, v, ((-9, y + 4, 1), 16.0)), line=0.02, S=2048, key=113), over]


# ------------------------------------------------------------ номер в отеле
HW = 3.05  # стена за кроватью
WALLH = mat2("8a4f6a", "6a3654", "341a38", "140a18", "d898b0", "7a4a78", hiw=0.1, line=0.5)
WALLP = mat2("a4607c", "7e4262", "40204a", "180c1e", "f0b0c4", "8a5688", hiw=0.1, line=0.5)
SPRD = mat2("e8c878", "c89a4c", "704640", "2a1822", "fff0c0", "e0b060", hard=0, hiw=0.25, line=0.7)
CARPA = mat2("8a5a7a", "644062", "321e40", "140a1c", "d0a0c0", "7a5080", hiw=0.1, line=0.3)
CARPB = mat2("7e5070", "5a3858", "2c1a38", "120918", "c090b0", "6e4674", hiw=0.1, line=0.3)
SUITC_ = mat2("a8663c", "7c4430", "3c1e28", "160a12", "ffc890", "9c5c44", hard=0, hiw=0.7, line=0.8)
LINE_ = mat2("f0dcc0", "d4b494", "7a5a60", "32202c", "ffffff", "e8c8a8", hard=0, hiw=0.1, line=0.6)


def hotel():
    if "hotel" in _K:
        return _K["hotel"]
    g = Geo()
    for i in range(16):
        g.box((-3.0 + 0.4 * i, HW + 0.1, 1.45), (0.398, 0.2, 2.9), WALLH if i % 2 else WALLP)
    g.box((0, HW + 0.02, 0.09), (6.4, 0.1, 0.18), WOODL, ch=0.01)
    for i in range(9):
        g.box((0, -2.6 + 0.70 * i, -0.03), (6.4, 0.694, 0.1), CARPA if i % 2 else CARPB)
    g.box((0, 0.6, 2.98), (6.4, 5.4, 0.12), LINE_)
    g.box((0, HW - 0.02, 2.9), (6.4, 0.16, 0.14), WOODL, ch=0.02)
    # изголовье, кровать
    rooms.pillow(g, (2.1, 0.16, 1.15), SUITC_, T_(0.15, HW - 0.10, 0.75), 6)
    rooms.pillow(g, (1.95, 2.2, 0.42), SPRD, T_(0.15, 1.88, 0.34), 7)
    for x in (-0.35, 0.65):
        rooms.pillow(g, (0.70, 0.42, 0.20), r08.SHW, T_(x, HW - 0.42, 0.66) @ R_("x", 24), 3.0)
    # тумба и лампа
    for x in (-1.45, 1.75):
        g.box((x, HW - 0.30, 0.28), (0.50, 0.44, 0.56), SUITC_, ch=0.02)
        g.lathe([(0, 0), (0.09, 0), (0.09, 0.015), (0.020, 0.03), (0.020, 0.30), (0, 0.30)], V5.BRS, T_(x, HW - 0.32, 0.56), 20)
        g.lathe([(0.19, 0.24), (0.12, 0.50), (0.115, 0.50), (0.185, 0.24)], r08.SHADE8, T_(x, HW - 0.32, 0.56), 28)
    # картина с Эйфелевой башней — нет, просто рама и ночное окно
    g.box((1.75, HW - 0.02, 1.95), (0.86, 0.06, 0.62), V5.BRS, ch=0.02)
    g.box((1.75, HW - 0.055, 1.95), (0.72, 0.02, 0.48), lum("2c3c8c", 0.10))
    _K["hotel"] = g.done()
    # подставка под чемодан
    g = Geo()
    for sx in (-1, 1):
        for sy in (-1, 1):
            g.tube([(sx * 0.33, sy * 0.19, 0), (sx * 0.33, -sy * 0.19, 0.56)], 0.018, V5.BRS, 8)
    g.box((0, 0, 0.575), (0.74, 0.46, 0.03), WOODL, ch=0.01)
    _K["stand33"] = g.done()
    # чемодан: дно и крышка
    a = Geo()
    a.box((0, 0, 0.09), (0.78, 0.50, 0.18), SUITC_, ch=0.03)
    a.box((0, 0, 0.176), (0.70, 0.42, 0.014), LINE_)
    for x in (-0.24, 0.24):
        a.box((x, -0.255, 0.13), (0.06, 0.02, 0.06), V5.BRS, ch=0.006)
    b = Geo()
    b.box((0, -0.25, 0.07), (0.78, 0.50, 0.14), SUITC_, ch=0.03)
    b.box((0, -0.25, 0.002), (0.70, 0.42, 0.012), LINE_)
    _K["case"] = a.done(), b.done()
    return _K["hotel"]


def money(tx, i):
    return DE.bundle(tx, i % 3)


NM = 9
_FL = rnd(12).random((NM, 6))
CASE = np.array([0.02, -0.30, 0.59])  # чемодан на кровати


def bagpl(k="bg10", L=(-0.42, -0.62, 0.86)):
    if k not in _K:
        import desk

        who = z1.people()
        sk, skp = desk.plainsky("18264e", "31508c")
        _K[k] = Place(who["a"], np.full((8, 8, 3), 40, "u1"), (-5, 5, 1.0), sk, skp, L=tuple(unit(np.array(L, "f8"))), fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0))
    return _K[k], z1.people()["tx"]


def s33b(t):
    """Номер в отеле: Миша пойман над чемоданом, руки вверх — пачки одна за другой летят в твою сумку."""
    tx = atlas()
    X, Y_ = Heap(), Heap()
    X.add(hotel())
    m = kto("misha")
    M = T_(0.04, 0.30, 0.0) @ R_("z", 180)
    X.add(_K["stand33"], T_(CASE[0], CASE[1], 0))
    up = back(t, T33b - 0.02, T33b + 0.28, 1.3)
    gv = io_(t, MON - 0.12, MON + 0.20)
    s = sin(t * 5.3)
    A = lambda sg: dict(w=vlerp(vlerp((sg * 0.20, 0.42, 0.98), (sg * 0.36, 0.20, 1.50 + 0.012 * s * sg), up), (sg * 0.30, 0.36, 1.12 + 0.03 * s * sg), gv), el=vlerp((sg, -0.5, -0.6), (sg, -0.3, -0.5), gv), hand="wide" if gv < 0.5 else "flat", dir_=vlerp((sg * 0.12, 0.10, 1), (sg * 0.35, 0.95, 0.05), gv), palm=vlerp((0, 1, 0), (0, 0.15, 1), gv))
    p = stand(m, L=A(-1), R=A(1), spine=(4 + 5 * gv, 0, 0), head=(0, -2, 0), gap=0.02, root=(0, 0, 0.0))
    p.look(own(M, (0.05, -2.0, 1.5 - 0.35 * gv)), 0.9, roll=6 * gv)
    e = dict(browup=0.8 * up, sad=0.3, smile=0.65 * gv, teeth=0.4 * gv, wide=0.25 * up * (1 - gv), open=0.22 * up * (1 - gv), browin=0.5)
    X.add(m.mesh(tx, p, {k: Q_(v_, 12) for k, v_ in e.items()}), M)
    a, b = _K["case"]
    CM_ = T_(*CASE) @ R_("z", 3)
    X.add(a, CM_).add(b, CM_ @ T_(0, 0.25, 0.18) @ R_("x", 178 - 70))
    btx = bagpl()[1]
    # деньги: лежат в чемодане, потом летят в сумку
    BG = np.array([0.05, -1.34, 0.86])
    BM = T_(*BG) @ R_("z", 8)
    Y_.add(SU.bag(btx, 0.44), BM)
    got = 0
    for i in range(NM):
        q = _FL[i]
        x0 = CASE + [-0.24 + 0.24 * (i % 3), -0.11 + 0.11 * (i // 3), 0.21]
        t0 = MON + 0.02 + 0.085 * i
        u = cl((t - t0) / 0.42)
        x1 = BG + [-0.13 + 0.13 * (i % 3) + 0.02 * q[0], -0.045 + 0.045 * (i // 3 % 3), 0.115 + 0.022 * (i // 3)]
        P = vlerp(x0, x1, u) + np.array([0.10 * (q[1] - 0.5), 0, 0.26 + 0.16 * q[2]]) * 4 * u * (1 - u)
        r = T_(*P) @ R_("z", 10 * (q[3] - 0.5) + 220 * (q[4] - 0.5) * sin(pi * u)) @ R_("x", 360 * u + 8 * (q[5] - 0.5))
        Y_.add(money(btx, i), r)
        got += u >= 1
    X.light((-1.45, HW - 0.5, 1.0), "ffc27a", 2.2, 0.85), X.light((1.75, HW - 0.5, 1.0), "ffc27a", 2.2, 0.85)
    X.light((0.2, -1.4, 2.4), "ffe0b8", 3.0, 0.45)
    Y_.light((0.2, -2.0, 2.0), "ffe0b8", 2.4, 0.45), Y_.light((-0.9, -0.9, 1.3), "ff9ac0", 1.4, 0.35)
    k = cl((t - T33b) / (T34 - T33b))
    s_ = shake(t, [(T33b + 0.02, 0.02, 5.0), (MON + 0.46, 0.006, 4.0)])
    E = np.array([mix(0.20, 0.06, io_(k, 0, 1)), mix(-2.42, -2.26, k), mix(1.50, 1.54, k)]) + s_
    v = (E, np.array([0.04, 0.3, 1.17]) + s_ * 0.6, 44, 1.5 * (1 - k))
    pl = betpl("h33", (-0.50, -0.58, 0.64), (58, 40, 70, 30.0, 120.0, 0.2, 40.0))
    return [Layer((pl, X, v, ((0, 0.6, 0.9), 2.4)), line=0.010, key=114), Near((bagpl()[0], Y_, v, ((0.03, -0.7, 1.2), 1.1)), line=0.008, key=115), lambda c: vin(c, 0.45, 540, 760, 0.40, 1350, "12061a")]


# ------------------------------------------------------------ к Вадиму
SEATL = mat2("c27a56", "8a4a3a", "3c1c2a", "14080f", "ffd0a0", "7a4c70", hard=0, line=0.7, hiw=0.55)
SEATS_ = mat2("a8644a", "743c32", "321826", "10070d", "f0b088", "684064", hard=0, line=0.7, hiw=0.5)
DSH = mat2("4a4870", "2a2848", "111022", "05050c", "a8a0d0", "444a80", hard=0, line=0.6, hiw=0.5)
DSH2 = mat2("6a4a56", "46303e", "1e1420", "0a060c", "c8a0a8", "6a4c70", hard=0, line=0.5, hiw=0.5)
ROOF10 = mat2("4a4468", "302b4a", "181428", "08060e", "9088b8", "443e68", hard=0, line=0.4, hiw=0.1)
CHR_ = mat2("f6f8ff", "a8b4d8", "343c66", "0c1024", "ffffff", "8fb0ea", hard=0, line=0.5, hiw=0.9)
EYE = np.array([-0.36, -0.40, 1.17])  # глаза водителя; ноль — на полу между креслами
CARX = -9.0


def salon10():
    """Перед салона глазами водителя: панель, экран, пассажирское кресло, дверь, стойка."""
    if "salon10" in _K:
        return _K["salon10"]
    g = Geo()
    rooms.pillow(g, (1.62, 0.62, 0.20), DSH, T_(0, 0.86, 0.90) @ R_("x", -4), 6, 40)
    rooms.pillow(g, (1.60, 0.40, 0.26), DSH2, T_(0, 0.76, 0.76), 7, 40)
    rooms.pillow(g, (1.60, 0.40, 0.26), DSH, T_(0, 0.72, 0.56), 6, 40)
    for x in (0.20, 0.36, 0.62):  # воздух
        g.box((x, 0.545, 0.80), (0.115, 0.02, 0.055), DSH, ch=0.012)
        for i in range(4):
            g.box((x, 0.533, 0.782 + 0.012 * i), (0.098, 0.006, 0.004), CHR_)
    g.box((0.02, 0.20, 0.34), (0.26, 1.2, 0.26), DSH, ch=0.05)  # тоннель
    g.lathe([(0.020, 0), (0.014, 0.10), (0.030, 0.13), (0.030, 0.17), (0, 0.19)], CHR_, T_(0.02, 0.22, 0.47), 20)
    # пассажирское кресло
    rooms.pillow(g, (0.40, 0.56, 0.16), SEATL, T_(0.42, 0.06, 0.40), 4.6, 40, 20)
    for s in (-1, 1):
        rooms.pillow(g, (0.12, 0.58, 0.21), SEATS_, T_(0.42 + s * 0.235, 0.06, 0.42), 3.6, 32, 16)
    B_ = T_(0.42, -0.30, 0.74) @ R_("x", -14)
    rooms.pillow(g, (0.40, 0.15, 0.66), SEATL, B_, 4.6, 40, 20)
    for s in (-1, 1):
        rooms.pillow(g, (0.12, 0.20, 0.62), SEATS_, B_ @ T_(s * 0.235, 0.03, 0), 3.6, 32, 16)
    rooms.pillow(g, (0.28, 0.11, 0.18), SEATL, B_ @ T_(0, 0, 0.44), 3.6)
    # дверь справа
    g.box((0.88, 0.10, 0.62), (0.12, 1.6, 0.62), DSH, ch=0.04)
    rooms.pillow(g, (0.10, 0.62, 0.09), DSH2, T_(0.80, 0.02, 0.72), 4)
    g.box((0.835, 0.30, 0.86), (0.02, 0.14, 0.03), CHR_, ch=0.006)
    # стойка лобового и крыша
    g.tube([(0.80, 0.98, 0.98), (0.66, 0.44, 1.42)], 0.045, DSH, 10)
    g.tube([(-0.80, 0.98, 0.98), (-0.66, 0.44, 1.42)], 0.045, DSH, 10)
    g.box((0, 0.38, 1.47), (1.40, 0.20, 0.07), DSH, ch=0.03)
    rooms.pillow(g, (1.50, 1.70, 0.10), ROOF10, T_(0, -0.42, 1.515), 7, 32)  # потолок
    for x in (-0.36, 0.38):  # козырьки
        rooms.pillow(g, (0.40, 0.19, 0.022), DSH2, T_(x, 0.24, 1.445) @ R_("x", 9), 6)
    WM = T_(-0.36, 0.27, 0.86) @ R_("x", 62)  # руль
    g.tube([(WM @ np.array([0.185 * cos(q), 0.185 * sin(q), 0, 1.0]))[:3] for q in np.linspace(0, 2 * pi, 61)], 0.0165, DSH, 12)
    rooms.pillow(g, (0.17, 0.12, 0.05), DSH, WM @ T_(0, 0, -0.03), 4)
    for q in (0, 180, 270):
        g.tube([(WM @ np.array([0.05 * cos(rad_(q)), 0.05 * sin(rad_(q)), -0.03, 1.0]))[:3], (WM @ np.array([0.18 * cos(rad_(q)), 0.18 * sin(rad_(q)), 0, 1.0]))[:3]], 0.014, CHR_, 8)
    rooms.pillow(g, (0.25, 0.05, 0.075), DSH, T_(0.02, 0.50, 1.37) @ R_("z", -8), 4)  # зеркало
    # держатель телефона
    g.tube([(0.02, 0.62, 0.99), (0.02, 0.575, 1.04)], 0.010, CHR_, 8)
    _K["salon10"] = g.done()
    return _K["salon10"]


NAVP = T_(0.02, 0.535, 1.105) @ R_("z", 22) @ R_("x", -8)  # экран навигатора


def navi(c, t):
    """Навигатор 390 × 700: карта, маршрут, «ВАДИМ, 6 мин»."""
    w, h = 390, 700
    c.save()
    c.clipPath(rr(0, 0, w, h, 44), doAntiAlias=True)
    c.drawPaint(pt("18244e"))
    n = t - T34
    c.save()
    c.translate(195, 470)
    c.rotate(-10 + 5 * sin(n * 0.9))
    c.translate(0, 150 * n)
    for i in range(-8, 5):  # кварталы
        for j in range(-3, 4):
            c.drawPath(rr(j * 150 - 66, i * 170 - 74 - 200, 128, 144, 14), pt("243672" if (i + j) % 3 else "2c4284"))
    P = [(0, 60), (0, -285), (150, -285), (150, -795), (-150, -795), (-150, -1500)]
    a = skia.Path()
    a.moveTo(*P[0])
    for q in P[1:]:
        a.lineTo(*q)
    c.drawPath(a, pt("0a1130", 0.6, 44, cap=1)), c.drawPath(a, pt("3fa0ff", 1, 30, cap=1)), c.drawPath(a, pt("a8d8ff", 1, 8, cap=1))
    c.restore()
    c.drawPath(ell(195, 474, 46, 46), pt("ffffff", 0.22))
    c.drawPath(poly([(195, 428), (229, 508), (195, 490), (161, 508)]), pt("ffffff"))
    c.drawPath(rr(16, 16, w - 32, 178, 34), pt("0c1434", 0.94))
    c.drawPath(ell(76, 105, 44, 44), pt("ffb23c"))
    lab(c, "В", 76, 106, 52, BLACK(), pt("ffffff"))
    lab(c, "ВАДИМ", 246, 78, 62 * min(1, 224 / lwid("ВАДИМ", 62, BLACK())), BLACK(), pt("ffffff"))
    lab(c, "6 минут", 246, 140, 40, BLACK(), pt("7de0a0"))
    c.restore()
    c.drawPath(rr(0, 0, w, h, 44), pt("05070f", 1, 16))


def tagm():
    """Карточка «Вадиму» на деньгах, рисунок листа z1."""
    if "tagm" not in _K:
        g = Geo()
        g.box((0, 0, 0), (0.235, 0.110, 0.0016), r09.SHW9)
        _K["tagm"] = g.done()
    return _K["tagm"]


def bag34(t, BM, jolt=0.0):
    """Сумка с деньгами: вещи и карточка — матрица карточки возвращается, рисунок кладёт сцена."""
    pl, btx = bagpl()
    Y_ = Heap()
    Y_.add(SU.bag(btx, 0.44), BM)
    DE.pile(Y_, btx, BM @ T_(0, 0, -0.012 + jolt), lambda x: 1.0, None)
    TM = BM @ T_(-0.015, -0.035, 0.232 + jolt) @ R_("z", -7) @ R_("x", 24) @ R_("y", 2)
    Y_.add(tagm(), TM)
    return Y_, TM


def cardart(c, view, k, TM):
    P = [(TM @ np.array([x, y, 0.0012, 1.0]))[:3] for x, y in ((-0.1175, -0.055), (0.1175, -0.055), (0.1175, 0.055), (-0.1175, 0.055))]
    MX.pic(c, view, k, P, 30, 14, tag34)


def s34(t):
    """Глазами водителя: дождь, дворник, навигатор «Вадим, 6 минут»; взгляд падает на сумку: сверху карточка «Вадиму»."""
    d = night.street()
    n = t - T34
    y = 15.0 * n
    C0 = T_(CARX, y, 0.0)
    pt3 = lambda q: (C0 @ np.array([*q, 1.0]))[:3]
    X = Heap()
    MX.town(X)
    MX.lamplight(X, y + 18, 1)
    night.flow(X, t, seed=9, n=26, hole=(CARX, y + 6, 14), eye=(CARX, y), v0=13.0)
    k = io_(t, *PAN34)
    j = 0.0022 * np.array([sin(t * 31), 0, sin(t * 43 + 1)])
    E = pt3(vlerp(EYE + [0.10, 0.0, 0.02], EYE + [0.16, 0.10, 0.02], k)) + j
    a = pt3(vlerp((0.04, 0.70, 1.085), (0.40, 0.10, 0.62), k)) + j * 0.5
    v = (E, a, mix(42, 46, k), mix(0, 3, k))
    N_ = Heap()
    N_.add(salon10(), C0)
    N_.light(pt3((0.0, 0.42, 1.12)), "7fb8ff", 0.55, 0.65), N_.light(pt3((0.3, 0.2, 1.40)), "ffd9a0", 1.0, 0.55)
    q = 0.5 + 0.5 * sin(2 * pi * y / 16.0)
    N_.light(pt3((0.4, 0.5, 1.2)), "ffc070", 1.2, 0.6 * q**2)
    BM = C0 @ T_(0.43, 0.075, 0.478) @ R_("z", -100)
    B_, TM = bag34(t, BM, 0.004 * abs(sin(t * 9)))
    for i_ in ("V", "N", "U"):
        getattr(N_, i_).extend(getattr(B_, i_))
    N_.T.extend([q_ + N_.k for q_ in B_.T]), N_.G.extend(B_.G)
    N_.k += B_.k

    def glass(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        MX.rain(c, view, kk, t, v=(0, 15, 0), n=260, seed=6, near=1.2, a=0.40)
        DR = z1._D1
        fr_ = T_(0, 0.80, 1.20) @ R_("x", -56)  # плоскость лобового
        w_ = 62 * sin(n * 5.2)  # дворник
        for i, (a_, b_, r_, vv, e_) in enumerate(DR[:190]):
            x, z = (a_ - 0.5) * 1.35, (b_ - 0.5) * 0.60
            an = math.degrees(math.atan2(x + 0.35, z + 0.42))
            fade = 1.0 if not -64 < an < 64 else cl(((n * 5.2 / pi + e_) % 1.0) * 1.3)
            rr_ = (0.0012 + 0.0040 * r_**2.2) * fade
            P = [pt3((fr_ @ np.array([x, 0, z + dz, 1.0]))[:3]) for dz in (0, rr_)]
            px, py, dd = MX.p2(view, kk, np.array(P))
            q_ = float(py[0] - py[1])
            if dd[0] < 0.05 or q_ < 0.6:
                continue
            c.drawPath(ell(float(px[0]), float(py[0]), q_ * 0.9, q_), pt("cfe0ff", 0.30)), c.drawPath(ell(float(px[0]) - q_ * 0.25, float(py[0]) - q_ * 0.3, q_ * 0.22, q_ * 0.26), pt("ffffff", 0.9))
        P0, P1 = (fr_ @ np.array([-0.35, -0.012, -0.42, 1.0]))[:3], (fr_ @ np.array([-0.35 + 0.60 * sin(rad_(w_)), -0.012, -0.42 + 0.60 * cos(rad_(w_)), 1.0]))[:3]
        px, py, dd = MX.p2(view, kk, np.array([pt3(P0), pt3(P1)]))
        if (dd > 0.05).all():
            c.drawLine(float(px[0]), float(py[0]), float(px[1]), float(py[1]), pt("05070f", 1, 17, cap=1)), c.drawLine(float(px[0]) - 3, float(py[0]), float(px[1]) - 3, float(py[1]), pt("4c5a90", 0.8, 4, cap=1))

    def top(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        S = 0.078 / 390 * 2.5
        P = [(C0 @ NAVP @ np.array([x * S, -0.004, z * S, 1.0]))[:3] for x, z in ((-195, -350), (195, -350), (195, 350), (-195, 350))]
        MX.pic(c, view, kk, P, 390, 700, lambda c: navi(c, t))
        cardart(c, view, kk, TM)
        vin(c, 0.50, 540, 820, 0.42, 1300)

    pl = bagpl("sal10", (0.25, 0.42, 0.80))[0]
    return [Far((d["pl"], X, v, ((CARX, y + 16, 2), 24.0)), soft=4.0, dim=0.92), glass, Near((pl, N_, v, (tuple(pt3((0.1, 0.4, 0.8))), 1.3)), line=0.006, key=116), top]


SHOTS = [(s32a, T32, None), (s32b, T32b, None), (s33a, T33, ("рывок", 40, 0, 0.12)), (s33b, T33b, ("смаз", 60, 0, 0.12)), (s34, T34, ("рывок", 40, 0, 0.12))]
DUR = T35


def build():
    p5.build(), beton(), sheet32(), V5.throne()
    for k in QUE:
        kto(k, 0)


def buildc():
    build(), night.street(), bagpl(), hotel(), salon10(), kto("misha")


s32a.build = s32b.build = build
s33a.build = s33b.build = s34.build = buildc
