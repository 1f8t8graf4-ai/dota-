"""Бирка «ВАДИМУ» зачёркнута, шлёпается «ЛЁШЕ» → монитор над пустой подушкой, линия выпрямляется → в телефоне остаётся одна Юля → табличка со стрелкой у бака → крышка → мусоровоз."""
from osnova import *
import figura as F
import night, wheels, rooms, kab
import mixkit as MX
import z1, z2, p6
import sumka as SU
import dengi as DE
import r07, r08, r10, r11, r12
import t07, t10, t11
from t10 import tag7
from r08 import STEEL
from r10 import CARX, bagpl, vin
from t07 import CHRM, PHN

T0 = at("Завтра отдавать") - 0.05
OUT1 = (at("уже некому") + 0.10, at("уже некому") + 0.50)  # красная черта по «ВАДИМУ»
LE = at("деньги Лёше") + 0.40  # шлёпнулась новая бирка
T2 = at("Но он в реанимации") - 0.06
FLAT = at("не проснётся") + 0.10
T3 = at("Остаётся одна") - 0.08
OFFS = [T3 + 0.12, T3 + 0.34, T3 + 0.56]  # гаснут остальные
YUL = at("Юля, но") - 0.05
T4 = at("но она говорит") - 0.04
SIGN = at("говорит: твоё") + 0.10  # табличка воткнулась
OPEN = at("помойке. Там") + 0.02  # крышка приглашает
T5 = at("Там ты и") - 0.05
T6 = at("а просыпаешься") - 0.03
DUR = at("Ты кричишь") - 0.06
_D = {}


# ------------------------------------------------------------ 1. бирка меняется
def tagout(k):
    """Бирка «ВАДИМУ», красная черта проведена на k."""
    def f(c):
        tag7(c)
        if k > 0:
            c.save(), c.clipRect(skia.Rect.MakeWH(30, 14))
            for y0, y1, a, b in ((6.6, 4.0, 0.0, 0.55), (3.6, 6.4, 0.45, 1.0)):
                q = cl((k - a) / (b - a))
                if q > 0:
                    x0, x1 = (2.0, 28.0) if a == 0 else (28.2, 2.2)
                    c.drawLine(x0, y0, mix(x0, x1, q), mix(y0, y1, q), pt("e01828", 1, 1.15, cap=1))
            c.restore()
    return f


def taglesha(c):
    w, h = 30, 14
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fffaf0"))
    c.drawRect(skia.Rect.MakeXYWH(0.7, 0.7, w - 1.4, h - 1.4), pt("2468d8", 1, 0.6))
    lab(c, "ЛЁШЕ", w / 2, 5.3, 6.6 * min(1, 23 / lwid("ЛЁШЕ", 6.6, BLACK())), BLACK(), pt("1b1838"))
    lab(c, "300 000 $", w / 2, 10.6, 3.3, BLACK(), pt("2c8a4c"))


def s1(t):
    """Сумка едет по ночному коридору; по «ВАДИМУ» проходит красная черта, сверху шлёпается «ЛЁШЕ»."""
    n, q = t - T0, cl((t - T0) / (T2 - T0))
    y = 5.2 + 2.1 * n + 0.45 * n * n
    X = Heap()
    d = r08.hall8(X, t, 0.95, [1, 1, 1, 1, 1])
    E = np.array([0.03 + 0.03 * sin(n * 5.2), y + 0.10, 1.62 + 0.012 * abs(sin(n * 5.2))])
    a = np.array([0.0, y + 1.42, 0.885])
    v = (E, a, 39, 1.2 * sin(n * 5.2))
    C = T_(0.014 * sin(n * 4), y + 1.22, 0.0) @ R_("z", 1.4 * sin(n * 5.0))
    X.add(r12.cart(), C)
    pl, btx = bagpl("bg12", (-0.45, -0.60, 0.70))
    B_ = Heap()
    jolt = 0.004 * abs(sin(n * 23))
    BM = C @ T_(0, 0.02, 0.822 + jolt) @ R_("z", 3)
    B_.add(SU.bag(btx, 0.44), BM)
    DE.pile(B_, btx, BM @ T_(0, 0, -0.012 + jolt), lambda x: 1.0, None)
    hit = t - LE
    kick = 6 * exp(-hit * 8) * sin(hit * 34) if hit > 0 else 0.0
    TM = BM @ T_(-0.012, -0.040, 0.236 + jolt) @ R_("z", -4 + 0.4 * kick) @ R_("x", 34 + kick) @ R_("y", 2) @ S_(1.32)
    B_.add(r10.tagm(), TM)
    f = in_(t, LE - 0.30, LE, 1.7)
    T2_ = TM @ T_(0.010 + 0.10 * (1 - f), 0.004 + 0.05 * (1 - f), 0.004 + 0.62 * (1 - f)) @ R_("z", 5 + 60 * (1 - f)) @ R_("x", -50 * (1 - f))
    if t > LE - 0.30:
        B_.add(r10.tagm(), T2_)
    c0 = C[:3, 3]
    B_.light((0.5, c0[1] - 0.7, 1.7), "e2f4ff", 1.8, 0.55), B_.light((-0.6, c0[1] + 0.8, 1.6), "ff6a58", 1.6, 0.25 + 0.35 * q)
    d["now"].tn = d["now"].tn * 0.45 + np.array([0.50, 0.55, 0.70]) * 0.55
    sh = shake(t, [(LE, 0.008, 5.0)])
    v = (v[0] + sh, v[1] + sh, v[2], v[3])

    def card(c):
        k = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        Q = lambda M: [(M @ np.array([x_, y_, 0.0012, 1.0]))[:3] for x_, y_ in ((-0.1175, -0.055), (0.1175, -0.055), (0.1175, 0.055), (-0.1175, 0.055))]
        MX.pic(c, view, k, Q(TM), 30, 14, tagout(cl((t - OUT1[0]) / (OUT1[1] - OUT1[0]))))
        if t > LE - 0.30:
            MX.pic(c, view, k, Q(T2_), 30, 14, taglesha)

    return [Layer((d["now"], X, v, ((0, y + 2.6, 1.1), 5.0)), line=0.012, key=432), Near((pl, B_, v, (tuple(c0 + [0, 0, 1.0]), 0.7)), S=1536, line=0.006, key=433), card, lambda c: vin(c, 0.45, 540, 860, 0.42, 1280, "050818")]


# ------------------------------------------------------------ 2. монитор
BEATS = [T2 - 1.35, T2 - 0.65, T2 + 0.08, T2 + 0.84, T2 + 1.66]
SPAN, MW, MH = 1.75, 66.0, 42.0


def pulse(u):
    """Кривая сердца в момент u."""
    y = 0.0
    for b in BEATS:
        d = u - b
        if -0.2 < d < 0.55 and u < FLAT:
            y += 0.16 * exp(-(((d + 0.12) / 0.035) ** 2)) - 0.20 * exp(-(((d + 0.025) / 0.012) ** 2)) + 1.0 * exp(-((d / 0.014) ** 2)) - 0.30 * exp(-(((d - 0.03) / 0.014) ** 2)) + 0.26 * exp(-(((d - 0.21) / 0.05) ** 2))
    return y


def screen(t):
    dead = t > FLAT + 0.05

    def f(c):
        col = "ff4a4a" if dead else "5cff9c"
        c.drawRect(skia.Rect.MakeWH(MW, MH), pt(sh=lin(0, 0, 0, MH, ["0a1a2c", "050c18"])))
        for i in range(1, 14):
            c.drawLine(i * 4.8, 0, i * 4.8, MH, pt("2c5a78", 0.30, 0.16))
        for i in range(1, 9):
            c.drawLine(0, i * 4.8, MW, i * 4.8, pt("2c5a78", 0.30, 0.16))
        c.drawRect(skia.Rect.MakeXYWH(0, 0, MW, 6.6), pt("12304c"))
        lab(c, "ЛЁША", 10.0, 3.4, 4.0, BLACK(), pt("e8f4ff"))
        P = [(3 + 44 * i / 240, 27.0 - 14.5 * pulse(t - SPAN * (1 - i / 240))) for i in range(241)]
        g = poly(P, False)
        c.drawPath(g, pt(col, 0.35, 2.6, blur=1.2)), c.drawPath(g, pt(col, 1, 0.85, cap=1))
        c.drawCircle(*P[-1], 1.15, pt("ffffff"))
        on = any(0 <= t - b < 0.16 for b in BEATS) and not dead
        s = "0" if dead else ("41" if t < T2 + 0.9 else "28")
        if not dead or int((t - FLAT) * 5) % 2 == 0:
            lab(c, s, 56.0, 21.0, 9.4, BLACK(), pt(col))
        c.save(), c.translate(57.0, 33.5), c.scale(*(2 * [1.25 if on else 1.0]))
        c.drawPath(kit.curve([(0, 4.2), (-4.4, 0.0), (-4.0, -3.0), (-1.8, -3.8), (0, -2.0), (1.8, -3.8), (4.0, -3.0), (4.4, 0.0)], True), pt(col, 0.35 if dead else 1))
        c.restore()
        if dead:
            c.drawRect(skia.Rect.MakeWH(MW, MH), pt("ff2030", 0.10))
    return f


def monm():
    if "mon" not in _D:
        g = Geo()
        w, h = 0.66, 0.42
        g.box((0, 0, 0), (w + 0.075, 0.11, h + 0.085), STEEL, ch=0.022)
        g.box((0, -0.050, 0), (w + 0.020, 0.030, h + 0.020), PHN, ch=0.008)
        g.box((0, 0.11, -0.05), (0.20, 0.14, 0.12), PHN, ch=0.02)
        for i in range(5):
            g.lathe([(0.013, 0), (0.013, 0.012), (0, 0.014)], CHRM if i else mat2("ff6a5c", "d8283c", "8c1428", "3c0810", "ffd0c8", "ff8a7c"), T_(-0.12 + 0.06 * i, -0.055, -h / 2 - 0.026) @ R_("x", 90), 16)
        for s in (-1, 1):  # провода к подушке
            g.tube([(s * 0.10, 0.0, -0.25), (s * 0.13, -0.02, -0.36), (s * 0.20, 0.02, -0.46), (s * 0.30, 0.03, -0.62)], 0.0055, mat2("d8dcec", "9aa0c0", "3c4068", "141830", "ffffff", "b8c0e0"), 8)
        _D["mon"] = g.done()
    return _D["mon"]


MON = np.array([0.0, 0.88, 1.50])


def s2(t):
    """Монитор над пустой подушкой: удары всё реже, линия выпрямляется, ночник гаснет; на подушке красный нос."""
    u = io_(t, T2, T3)
    w = 1 - 0.92 * io_(t, FLAT, FLAT + 0.10)
    E = vlerp((0.30, -1.05, 1.44), (0.06, -0.72, 1.34), u)
    a = vlerp((0.0, 0.62, 1.12), (0.0, 0.62, 1.13), u)
    v = (E, a, 45, mix(3.0, 0.0, u))
    on = max([exp(-(t - b) * 6) for b in BEATS if t >= b] or [0]) if t < FLAT else 0.0
    B = Heap()
    B.add(r08.ward8())
    B.light((0.98, 0.70, 1.25), "ffcf80", 3.0, 1.15 * w), B.light((-1.2, 0.5, 1.8), "7fb0ff", 2.6, 0.75)
    p = kab.place((-0.4, -0.6, 0.7), fog=(58, 88, 168, 30.0, 200.0, 0.25, 40.0))
    p.tn = np.array([0.62, 0.70, 0.92]) * (0.62 + 0.38 * w)
    X = Heap()
    X.add(r08.bed8(True)).add(r08.drip8(), T_(-0.74, 0.62, 0)).add(monm(), T_(*MON) @ R_("x", 6))
    if "nose" not in _D:
        g = Geo()
        g.lathe([(max(0, cos(b)), 0.94 * sin(b)) for b in np.linspace(-pi / 2, pi / 2, 25)], t07.NOSER, None, 48)
        _D["nose"] = g.done()
    X.add(_D["nose"], T_(*r12.NOSE40) @ S_(0.043))
    X.light((0.85, 0.35, 1.35), "ffd08a", 1.7, 0.85 * w), X.light((-1.1, 0.2, 1.9), "86b4ff", 2.2, 0.70)
    X.light((0.0, 0.55, 1.32), "ff4040" if t > FLAT else "5cff9c", 1.0, 0.75 if t > FLAT else 0.25 + 0.55 * on)
    q = kab.place((-0.55, -0.42, 0.72), fog=(58, 88, 168, 40.0, 300.0, 0.25, 40.0))
    q.tn = np.array([0.66, 0.74, 0.96]) * (0.55 + 0.45 * w)

    def scr(c):
        k = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        M = T_(*MON) @ R_("x", 6)
        P = [(M @ np.array([x, -0.0665, z, 1]))[:3] for x, z in ((-0.33, -0.21), (0.33, -0.21), (0.33, 0.21), (-0.33, 0.21))]
        MX.pic(c, view, k, P, MW, MH, screen(t))

    return [Far((p, B, v, ((0, 0.4, 1.2), 3.4)), soft=2.2), Near((q, X, v, ((0, 0.3, 1.0), 1.5)), line=0.007, key=434), scr, lambda c: vin(c, 0.42 + 0.30 * (1 - w), 540, 820, 0.40, 1250, "030612")]


# ------------------------------------------------------------ 3. контакты
NAMES = (("ШЕФ", "ff5c5c"), ("ВАДИМ", "ffb02c"), ("ЛЁША", "ff4a4a"))


def phone3(t):
    """Экран 37.5 на 78: контакты гаснут один за другим, остаётся Юля."""
    y_ = back(t, YUL - 0.12, YUL + 0.14, 1.6)

    def f(c):
        w, h = 37.5, 78.0
        c.drawPath(rr(0, 0, w, h, 4.0), pt(sh=lin(0, 0, 0, h, ["1c2c5c", "0c1430"])))
        lab(c, "КОНТАКТЫ", w / 2, 6.6, 3.6, BLACK(), pt("9cb4e8"))
        for i, (s, col) in enumerate(NAMES):
            k = io_(t, OFFS[i], OFFS[i] + 0.14)
            y = 13.0 + 13.2 * i
            a = 1 - 0.62 * k
            c.drawPath(rr(2.2, y, w - 4.4, 11.4, 2.4), pt("ffffff", 0.13 * a))
            c.drawCircle(8.2, y + 5.7, 3.6, pt(col if k < 0.5 else "6a7290", a))
            lab(c, s[0], 8.2, y + 5.9, 4.4, BLACK(), pt("ffffff", a))
            q = min(5.2, 5.2 * 19 / lwid(s, 5.2, BLACK()))
            x0 = 14.0
            lab(c, s, x0 + lwid(s, q, BLACK()) / 2, y + 5.9, q, BLACK(), pt("ffffff", a))
            if k > 0:
                c.drawLine(13.0, y + 5.9, 13.0 + (lwid(s, q, BLACK()) + 2) * k, y + 5.9, pt("ff3a4a", 1, 1.1, cap=1))
        g = 1 + 0.10 * y_
        c.save(), c.translate(w / 2, 62.4), c.scale(g, g), c.translate(-w / 2, -62.4)
        c.drawPath(rr(1.4, 54.0, w - 2.8, 16.8, 3.0), pt(cmix("26407c", "2c6cf0", cl(y_))))
        if y_ > 0.05:
            c.drawPath(rr(1.4, 54.0, w - 2.8, 16.8, 3.0), pt("8cc0ff", cl(y_), 0.7))
        c.save(), c.translate(3.6, 57.0), c.scale(1.08, 1.08), t07.pinart(1)(c), c.restore()
        lab(c, "ЮЛЯ", 24.8, 62.6, 7.4 * min(1, 17.5 / lwid("ЮЛЯ", 7.4, BLACK())), BLACK(), pt("ffffff"))
        c.restore()
    return f


def s3(t):
    """Телефон лежит на деньгах в сумке: шеф, Вадим, Лёша гаснут, остаётся одна Юля."""
    who = z1.people()
    z2.places(who)
    d = night.street()
    bk, _ = r11.back36()
    B0 = z2.BASE
    pt3 = lambda *q: (B0 @ np.array([*q, 1.0]))[:3]
    X = Heap()
    MX.town(X)
    MX.lamplight(X, -14, 1)
    night.flow(X, t, seed=9, n=20, hole=(-9.0, -4, 14), eye=(-9.0, 0))
    u = cl((t - T3) / (T4 - T3))
    BM = B0 @ T_(-0.02, 0.02, 0.0) @ R_("z", 4)
    N_ = Heap()
    tx = r10.bagpl()[1]
    N_.add(bk, B0).add(SU.bag(tx, 0.44), BM)
    DE.pile(N_, tx, BM @ T_(0, 0, -0.012), lambda x: 1.0, None)
    if "ph3" not in _D:
        g = Geo()
        rooms.pillow(g, (0.112, 0.222, 0.014), PHN, None, 7.0, 48, 12)
        g.box((0, 0, 0.004), (0.104, 0.214, 0.010), PHN, ch=0.004)
        _D["ph3"] = g.done()
    b = exp(-max(0, t - YUL) * 7) * sin(max(0, t - YUL) * 60) if t > YUL else 0.0  # гудит
    PM = BM @ T_(0.0 + 0.001 * b, -0.075, 0.268) @ R_("z", -7 + 0.8 * b) @ R_("x", 40)
    N_.add(_D["ph3"], PM)
    N_.light(pt3(0.0, -0.10, 0.80), "ffd9a0", 1.15, 0.60), N_.light(pt3(0.10, 0.55, 0.62), "ff3a34", 0.75, 0.40), N_.light(pt3(-0.7, 0.0, 0.55), "6a9aff", 0.9, 0.40)
    N_.light((PM @ np.array([0, -0.02, 0.12, 1]))[:3], "6ca8ff", 0.45, 0.8)
    c0 = (PM @ np.array([0, 0, 0, 1.0]))[:3]
    n = (PM @ np.array([0, 0, 1.0, 0.0]))[:3]
    w = io_(t, T3, T4)
    E = c0 + n * mix(0.52, 0.44, w) + (B0 @ np.array([mix(0.05, 0.0, w), 0, 0.03, 0]))[:3]
    a = c0 + (B0 @ np.array([0.0, 0.0, mix(-0.030, -0.040, w), 0]))[:3]
    v = (E, a, 40, mix(-5, 0, w))

    def scr(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        P = [(PM @ np.array([x, y, 0.0092, 1]))[:3] for x, y in ((-0.0495, -0.103), (0.0495, -0.103), (0.0495, 0.103), (-0.0495, 0.103))]
        MX.pic(c, view, kk, P, 37.5, 78, phone3(t), rr(0, 0, 37.5, 78, 4.0))
        vin(c, 0.50, 540, 860, 0.44, 1300, "050818")

    return [Far((d["pl"], X, v, ((-9, -8, 2), 26.0)), soft=6.0, dim=0.8), Near((z2._Z["pl"], N_, v, (tuple(c0), 0.5)), S=2048, line=0.0035, key=435), scr]


# ------------------------------------------------------------ 4. твоё место
BQ = T_(CARX - 0.9, 5.4, 0.0) @ R_("z", -90)  # бак петлями от зрителя
SGW, SGH = 0.92, 0.70


def signart(c):
    """Самодельная табличка: «ТЕБЕ СЮДА», стрелка вниз; подпись Юли."""
    w, h = 92, 70
    c.drawRect(skia.Rect.MakeWH(w, h), pt("ffc72c"))
    c.drawRect(skia.Rect.MakeXYWH(2.2, 2.2, w - 4.4, h - 4.4), pt("1b1838", 1, 1.8))
    lab(c, "ТЕБЕ СЮДА", w / 2, 15.5, 14.5 * min(1, 80 / lwid("ТЕБЕ СЮДА", 14.5, BLACK())), BLACK(), pt("1b1838"))
    c.drawPath(poly([(37, 27), (55, 27), (55, 43), (67, 43), (46, 62), (25, 43), (37, 43)]), pt("e02434"))
    c.save(), c.translate(76, 56), c.rotate(-8)
    lab(c, "Юля", 0, 0, 7.0 * min(1, 17 / lwid("Юля", 7.0, BLACK())), BLACK(), pt("2450c0"))
    c.restore()


def outer():
    """Бак снаружи: рёбра, отбортовка, петли для подъёмника, колёса."""
    if "outer" not in _D:
        g = Geo()
        BX, BY_, BH = r12.BX, r12.BY_, r12.BH
        for y in np.linspace(-0.80, 0.80, 7):
            g.box((BX + 0.035, y, BH / 2 - 0.02), (0.045, 0.075, BH - 0.22), r12.BINR, ch=0.014)
        for z in (0.10, BH - 0.06):
            g.box((BX + 0.03, 0, z), (0.06, 2 * BY_ + 0.02, 0.07), r12.BINR, ch=0.016)
        g.box((BX + 0.066, 0.0, 0.66), (0.012, 0.62, 0.34), mat2("e8eefc", "a8b4dc", "4c5890", "161c3c", "ffffff", "ccd6f4"), ch=0.004)
        for i in range(4):  # полоски и надписи наклейки
            g.box((BX + 0.074, 0.0, 0.775 - 0.075 * i), (0.008, 0.52 - 0.10 * (i % 3), 0.026), mat2("e83848", "a81c34", "4c0c20", "1c040c", "ffb0b0", "ff6a6a") if i == 0 else mat2("4c5c98", "343f74", "161c3c", "080c1c", "98a8e0", "6474b0"))
        for s in (-1, 1):
            g.box((BX - 0.12, s * (BY_ + 0.05), BH - 0.22), (0.14, 0.12, 0.07), r12.BINR, ch=0.015)
            g.lathe([(0.0, -0.035), (0.085, -0.035), (0.085, 0.035), (0.0, 0.035)], PHN, T_(BX - 0.12, s * (BY_ - 0.16), 0.02) @ R_("x", 90), 20)
        _D["outer"] = g.done()
    return _D["outer"]


def s4(t):
    """Ночная улица, бак у обочины; жёлтая табличка со стрелкой втыкается перед ним, крышка откидывается."""
    d = night.street()
    X = Heap()
    MX.town(X)
    MX.lamplight(X, 8, 1)
    night.flow(X, t, seed=9, n=22, hole=(CARX, 8, 30), eye=(CARX, 0), v0=9.0)
    r12.bak()
    X.add(r12.bak(), BQ).add(outer(), BQ)
    k = back(t, OPEN - 0.10, OPEN + 0.26, 1.2)
    X.add(r12._K["baklid"], BQ @ T_(-r12.BX, 0, r12.BH + 0.035) @ R_("y", -112 * k - 0.6 * abs(sin(9 * (t - SIGN))) * exp(-5 * max(0, t - SIGN)) * (t > SIGN)))
    import musor as Mu

    Mu.init()
    for i, (x, y, r, m) in enumerate(((-1.35, 0.35, 0.36, 0), (-1.02, -0.42, 0.28, 2), (1.42, 0.30, 0.38, 1), (1.12, -0.46, 0.25, 3))):
        X.add(Mu.bag(i, m), BQ @ R_("z", 90) @ T_(x, y - 0.1, r * 0.86) @ R_("z", 70 * i) @ S_(r))
    if "sign" not in _D:
        g = Geo()
        g.box((0, 0, 0), (SGW, 0.03, SGH), mat2("ffd45c", "e8a020", "8c5414", "3c2008", "fff0b0", "ffd060"), ch=0.008)
        g.box((0, 0.035, -0.55), (0.055, 0.045, 1.75), r12.STK, ch=0.008)
        _D["sign"] = g.done()
    f = in_(t, T4 + 0.02, SIGN, 1.8)
    n = t - SIGN
    wob = 7 * sin(n * 21) * exp(-n * 4.5) if n > 0 else 0.0
    SM = BQ @ R_("z", 90) @ T_(0.42, -1.18, 0.0) @ R_("z", 6) @ R_("y", 5 + wob) @ T_(0, 0, 1.32 + 3.2 * (1 - f)) @ R_("x", 3)
    X.add(_D["sign"], SM)
    P0 = (BQ @ np.array([0.9, 0, 0, 1]))[:3]
    X.light(tuple(P0 + [-1.4, -1.8, 2.9]), "ffd9a0", 6.0, 1.0), X.light(tuple(P0 + [1.8, -1.0, 1.4]), "6a9aff", 4.5, 0.5)
    X.light(tuple((BQ @ np.array([0, 0, 1.3, 1]))[:3]), "8cffb8", 2.2, 0.55 * cl(k))
    u = io_(t, T4, T5)
    c0 = (BQ @ np.array([0, 0, 0, 1]))[:3]
    sh = shake(t, [(SIGN, 0.03, 4.5), (OPEN + 0.18, 0.015, 5.0)])
    E = c0 + vlerp((-0.75, -4.55, 0.95), (-0.25, -4.05, 1.25), u) + sh
    a = c0 + vlerp((0.05, 0.0, 1.18), (0.05, 0.0, 1.06), u) + sh
    v = (E, a, 44, mix(-4.0, 0.0, u))

    def art(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        Q = [(SM @ np.array([x, -0.0162, z, 1]))[:3] for x, z in ((-SGW / 2, -SGH / 2), (SGW / 2, -SGH / 2), (SGW / 2, SGH / 2), (-SGW / 2, SGH / 2))]
        MX.pic(c, view, kk, Q, 92, 70, signart)
        if 0 < n < 0.45:  # искры и крошка от удара
            q0 = (BQ @ R_("z", 90) @ np.array([0.42, -1.18, 0.02, 1]))[:3]
            MX.spray(c, view, kk, n, tuple(q0), (0, -0.4, 1), n=60, seed=71, sp=2.6, life=0.45, a=0.8, spread=1.3)
        MX.rain(c, view, kk, t, n=300, seed=5, near=0.8, a=0.40)
        vin(c, 0.45, 540, 820, 0.42, 1300, "050818")

    return [Layer((d["pl"], X, v, (tuple(c0 + [0, -0.4, 0.8]), 4.0)), S=2048, line=0.010, key=436), art]


SHOTS = [(s1, T0, ("рывок", 0, 30, 0.12)), (s2, T2, None), (s3, T3, None), (s4, T4, ("рывок", 30, 0, 0.12)), (r12.s42a, T5, None), (r12.s42b, T6, None)]
TITLES = []


def top(c, t):
    pass
