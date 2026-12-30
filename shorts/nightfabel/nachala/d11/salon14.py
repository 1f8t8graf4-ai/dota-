"""Салон, второй заход (30.12): руль с кнопками и лепестками, приборы как в настоящей машине, консоль с крутилками и рычагом, стакан кофе, ёлочка на зеркале.
Всё, что может качаться, качается: tryaska(t) — одна тряска на всю машину. Подключать до первого Sa.init(), после mashina14."""
import math
from math import sin, cos, pi, exp
import numpy as np, skia
import mashina14 as M14, salon11 as Sa
from mashina14 import *
from hvat14 import Hvat, kolco, stolb, korob, palka, vmeste

m2 = mat2
SATIN = m2("c8cede", "8890a8", "363c54", "10131f", "ffffff", "7c86a8", hard=0, hiw=0.9, line=0.35, ref=0.20)
GLOS = m2("16171f", "0c0d14", "050609", "020203", "e8f0ff", "20263c", hard=0, hiw=1.2, line=0.35, ref=0.26)
KRUG = m2("4a4d60", "2c2f40", "101220", "06070c", "d0d8f4", "383e58", hard=0, hiw=0.8, line=0.35, ref=0.10)
BUM = m2("f2e6d4", "cbbba8", "6c6074", "2a2434", "ffffff", "a89aa0", hard=0, hiw=0.15, line=0.35)
KRSH = m2("2c2622", "1a1614", "0a0809", "050405", "b8a898", "241e1c", hard=0, hiw=0.7, line=0.35)
PICH = m2("ffffff", "c8c0cc", "605870", "1c1828", "ffffff", "9088a0", hard=0, tex=1, hiw=0.25, line=0.30)
ZEL = m2("2e9c5c", "1c6c40", "0c2c22", "061410", "b8ffd0", "246c4c", hard=0, hiw=0.15, line=0.35)
KNOP = lum("ffffff", 0.55, tex=1)
KRASN = lum("ff4838", 0.55)
FONOV = lum("ff9c54", 0.55)
PW, PH = 760, 330


# ------------------------------------------------------------ рисунки
def pribor(c):
    """Щиток: два прибора в кольцах, посередине экран; мелкие деления, лампочки, топливо и температура."""
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt(sh=lin(0, 0, 0, PH, ["070913", "04050b"])))
    for cx, mx, st, red, name in ((190, 8, 1, 6.4, "об/мин ×1000"), (570, 260, 20, 270, "км/ч")):
        cy, R_ = 170, 142
        c.drawCircle(cx, cy, R_ + 9, pt("4c7cff", 0.30, blur=12))
        c.drawCircle(cx, cy, R_ + 6, pt(sh=lin(cx - R_, cy - R_, cx + R_, cy + R_, ["f0f4ff", "4c5884", "b8c4ec"]), w=6.0)), c.drawCircle(cx, cy, R_ + 1.5, pt("05060c", 1, 3.0))
        c.drawCircle(cx, cy, R_, pt(sh=skia.GradientShader.MakeRadial((cx, cy), R_, [C("1c2a64", 1), C("0c1234", 1), C("070a1a", 1)], [0, 0.62, 1])))
        c.drawCircle(cx, cy, R_ * 0.56, pt(sh=skia.GradientShader.MakeRadial((cx, cy - 20), R_ * 0.6, [C("101840", 1), C("080b20", 1)], [0, 1]))), c.drawCircle(cx, cy, R_ * 0.56, pt("6c84d8", 0.55, 1.6))
        an = lambda q: rad_(140 + 260 * q / mx)
        k = 10 if mx < 100 else 2
        for i in range(int(mx / st) * k + 1):
            q = i * st / k
            a, big, mid = an(q), i % k == 0, i % (k // 2) == 0
            l = 24 if big else 16 if mid else 9
            c.drawLine(cx + (R_ - 6) * cos(a), cy + (R_ - 6) * sin(a), cx + (R_ - 6 - l) * cos(a), cy + (R_ - 6 - l) * sin(a), pt("ff5c4c" if q >= red else "f0f5ff", 1, 5.0 if big else 2.4 if mid else 1.4, cap=False))
            if big and (mx < 100 or i % 4 == 0):
                lab(c, str(int(round(q))), cx + (R_ - 46) * cos(a), cy + (R_ - 46) * sin(a), 21 if mx > 100 else 25, BLACK(), pt("ff5c4c" if q >= red else "f0f5ff"))
        if red < mx:
            c.drawArc(skia.Rect.MakeLTRB(cx - R_ + 5, cy - R_ + 5, cx + R_ - 5, cy + R_ - 5), 140 + 260 * red / mx, 260 * (1 - red / mx), False, pt("ff3c34", 0.95, 8, cap=False))
        lab(c, name, cx, cy + 46, 12, BLACK(), pt("9cb4ff"))
        # малая шкала внизу: топливо и температура
        for i in range(9):
            a = rad_(118 - 7 * i)
            on = i < (6 if cx > 380 else 4)
            c.drawLine(cx + (R_ - 10) * cos(a), cy + (R_ - 10) * sin(a), cx + (R_ - 24) * cos(a), cy + (R_ - 24) * sin(a), pt(("ffc060" if cx > 380 else "7cc4ff") if on else "384068", 1, 6.5, cap=False))
    # экран посередине
    c.drawPath(rr(334, 62, 92, 214, 10), pt("4c64b8", 0.8, 1.6)), c.drawPath(rr(335, 63, 90, 212, 9), pt("0a1028"))
    c.drawPath(rr(350, 76, 60, 56, 12), pt("ffc83c")), lab(c, "D", 380, 104, 44, BLACK(), pt("1a1430"))
    lab(c, "23:41", 380, 160, 28, BLACK(), pt("dcecff")), lab(c, "+9 °C", 380, 190, 17, BLACK(), pt("8cb0e8"))
    c.drawLine(346, 210, 414, 210, pt("3c4c88", 1, 1.5)), lab(c, "48 213", 380, 228, 17, BLACK(), pt("dcecff")), lab(c, "КМ", 380, 246, 11, BLACK(), pt("8cb0e8"))
    c.drawPath(rr(348, 256, 64, 9, 4), pt("22305c")), c.drawPath(rr(348, 256, 40, 9, 4), pt("5ce0a0"))
    # лампочки
    c.save(), c.translate(380, 34)
    c.drawPath(poly([(-60, -9), (-60, 9), (-76, 0)]), pt("2c5c3c")), c.drawPath(poly([(60, -9), (60, 9), (76, 0)]), pt("2c5c3c"))
    for x, col in ((-38, "ff4838"), (-13, "ffb43c"), (13, "4c9cff"), (38, "5ce0a0")):
        if x == -38:  # не пристёгнут
            c.drawCircle(x, -7, 4, pt(col)), c.drawPath(rr(x - 6, -1, 12, 12, 4), pt(col)), c.drawLine(x - 6, -2, x + 7, 10, pt("04050b", 1, 2.2))
        elif x == -13:
            c.drawPath(rr(x - 9, -5, 18, 12, 3), pt(col, 1, 2.4)), c.drawLine(x, -9, x, -5, pt(col, 1, 2.4)), c.drawLine(x + 9, -1, x + 12, -1, pt(col, 1, 2.4))
        elif x == 13:
            c.drawPath(ell(x + 3, 0, 5, 8), pt(col))
            for j in (-6, -2, 2, 6):
                c.drawLine(x - 11, j, x - 5, j, pt(col, 1, 1.8))
        else:
            c.drawPath(ell(x, 0, 9, 9), pt(col, 1, 2.2)), lab(c, "A", x, 1, 11, BLACK(), pt(col))
    c.restore()


def knopki(c, L):
    """Глянцевая накладка с кнопками на спице: L — рисунки шести кнопок."""
    w, h = 90, 60
    c.drawRect(skia.Rect.MakeWH(w, h), pt("08090e"))
    for i, s in enumerate(L):
        x, y = 15 + 30 * (i % 3), 15 + 30 * (i // 3)
        c.drawPath(rr(x - 13, y - 13, 26, 26, 5), pt(sh=lin(0, y - 13, 0, y + 13, ["2c3044", "14161f"]))), c.drawPath(rr(x - 13, y - 13, 26, 26, 5), pt("000000", 0.8, 1.2))
        p = pt("f0f4ff")
        if s in ("+", "−", "OK", "M", "SET"):
            lab(c, s, x, y + 0.5, 19 if len(s) == 1 else 10, BLACK(), p)
        elif s == "тел":
            c.save(), c.translate(x, y), c.rotate(-45), c.drawPath(rr(-9, -3, 18, 5, 2), pt("5ce08c")), c.drawPath(rr(-9, -3, 5, 9, 2), pt("5ce08c")), c.drawPath(rr(4, -3, 5, 9, 2), pt("5ce08c")), c.restore()
        elif s == "муз":
            c.drawPath(ell(x - 3, y + 5, 3.6, 2.8), p), c.drawLine(x + 0.2, y + 5, x + 0.2, y - 8, pt("f0f4ff", 1, 2)), c.drawLine(x + 0.2, y - 8, x + 6, y - 5, pt("f0f4ff", 1, 2.6))
        elif s in ("<", ">"):
            k = 1 if s == ">" else -1
            for o in (-4, 3):
                c.drawPath(poly([(x + k * o - k * 3, y - 6), (x + k * o + k * 4, y), (x + k * o - k * 3, y + 6)]), p)


def klim2(c):
    """Полоса климата: две температуры, обдув, подогрев."""
    w, h = 300, 60
    c.drawRect(skia.Rect.MakeWH(w, h), pt("07080d"))
    for x, s in ((34, "21"), (266, "21")):
        lab(c, s, x, 26, 30, BLACK(), pt("ffb870")), lab(c, "°C", x, 48, 11, BLACK(), pt("a87c54"))
    for i, x in enumerate((84, 128, 172, 216)):
        c.drawPath(rr(x - 19, 9, 38, 42, 5), pt(sh=lin(0, 9, 0, 51, ["2a2e42", "12141d"])))
        on = i in (1, 2)
        p = pt("ffb870" if on else "c8d4f4", 1, 2.2)
        if i == 0:  # заднее стекло
            c.drawPath(rr(x - 10, 18, 20, 13, 3), p)
            for d in (-5, 0, 5):
                c.drawPath(kit.curve([(x + d, 40), (x + d + 2, 35), (x + d - 2, 30), (x + d, 24)]), pt("c8d4f4", 1, 1.6))
        elif i in (1, 2):  # подогрев сидений
            c.drawPath(kit.curve([(x - 7, 16), (x - 8, 30), (x + 8, 32)]), p)
            for d in (0, 5):
                c.drawPath(kit.curve([(x + d, 26), (x + d + 2, 22), (x + d - 1, 18), (x + d + 1, 14)]), pt("ffb870", 1, 1.6))
        else:
            for d in (0, 120, 240):
                a = rad_(d)
                c.drawPath(ell(x + 6 * cos(a), 26 + 6 * sin(a), 5, 3.4), pt("c8d4f4"))
        c.drawPath(rr(x - 7, 44, 14, 3, 1.5), pt("ff9c4c" if on else "3a4060"))


def peredachi(c):
    w, h = 40, 120
    c.drawRect(skia.Rect.MakeWH(w, h), pt("07080d"))
    for i, s in enumerate("PRND"):
        lab(c, s, 20, 20 + 27 * i, 19, BLACK(), pt("ffc83c" if s == "D" else "8c98c0"))


def znak(c):
    """Аварийка: красный треугольник в треугольнике."""
    c.drawRect(skia.Rect.MakeWH(60, 40), pt("0a0b11")), c.drawPath(rr(2, 2, 56, 36, 5), pt(sh=lin(0, 0, 0, 40, ["2c3044", "12141d"])))
    for r_, w_ in ((14, 3.0), (7.5, 2.4)):
        c.drawPath(poly([(30 + r_ * sin(a), 23 - r_ * cos(a)) for a in (0, 2 * pi / 3, 4 * pi / 3)]), pt("ff4838", 1, w_))


def start(c):
    c.drawRect(skia.Rect.MakeWH(60, 60), pt("0a0b11")), c.drawCircle(30, 30, 28, pt(sh=lin(0, 0, 60, 60, ["f0f4ff", "4c5470", "c0c8e0"]))), c.drawCircle(30, 30, 24, pt(sh=lin(0, 6, 0, 54, ["30344a", "10121a"])))
    lab(c, "START", 30, 21, 9.5, BLACK(), pt("ffffff")), lab(c, "STOP", 30, 33, 9.5, BLACK(), pt("ffffff")), c.drawPath(rr(21, 42, 18, 3.5, 1.7), pt("ff5a3c"))


def stakan_(c):
    """Наклейка на бумажном стакане."""
    c.drawRect(skia.Rect.MakeWH(120, 60), pt("f4ead8")), c.drawRect(skia.Rect.MakeXYWH(0, 14, 120, 32), pt("8c2c34"))
    for x in (30, 90):
        lab(c, "КОФЕ", x, 30, 17, BLACK(), pt("fff0d8"))


def elka(c):
    c.drawRect(skia.Rect.MakeWH(60, 90), pt("1c7c48"))


def perfor(c):
    """Кожа в дырочку на ободе."""
    c.drawRect(skia.Rect.MakeWH(40, 20), pt(Sa.KC["ч"]))
    for i in range(40):
        for j in range(20):
            c.drawCircle(i + 0.25 + 0.5 * (j % 2), j + 0.5, 0.20, pt("0a0a14"))


_draw0 = Sa.draw


def draw(tx):
    _draw0(tx)
    tx.add("тём", 1.6, 0.6, Sa.kart(Sa.zerno(1760, 660, 4, 6, 0.80, 0.06), 1.6, 0.6, Sa.KC["ч"]), 1100)  # зерно кожи мельче: крупное читалось бетоном
    tx.add("приб2", PW, PH, pribor, 1.9), tx.add("кнЛ", 90, 60, lambda c: knopki(c, ("+", "тел", "OK", "−", "муз", "M")), 5), tx.add("кнП", 90, 60, lambda c: knopki(c, ("<", ">", "SET", "+", "−", "M")), 5)
    tx.add("клим2", 300, 60, klim2, 2.6), tx.add("перед", 40, 120, peredachi, 4), tx.add("авар", 60, 40, znak, 4), tx.add("старт", 60, 60, start, 4), tx.add("кофе", 120, 60, stakan_, 4), tx.add("перф", 40, 20, perfor, 12)


Sa.draw = draw


# ------------------------------------------------------------ руль
RO, RT = 0.186, 0.0158


def rul():
    D = Sa._K
    if "руль" in D:
        return D["руль"]
    tx = D["tx"]
    g = Geo()

    def ob(a0, a1, q0=RT):
        def f(u, v):
            a, b = a0 + (a1 - a0) * u, 2 * pi * v
            r = RO + q0 * np.cos(b)
            return r * np.cos(a), r * np.sin(a), q0 * np.sin(b)

        return f

    Z = [rad_(z) for z in (-28, 40, 72, 108, 140, 208, 332)]  # швы обода: кожа гладкая и в дырочку
    for i, (a0, a1) in enumerate(zip(Z, Z[1:])):
        dy = i in (1, 3)
        nu = max(10, int((a1 - a0) / 0.06))
        x, y, w, h = Sa.rect(tx, "перф" if dy else "тём")
        # рисунок поперёк обода не тянется: свой кусок по размеру
        k = ((a1 - a0) * RO / 1.6, 2 * pi * RT / 0.6) if not dy else (min(1, (a1 - a0) * RO / 0.16), 1.0)
        grid(g, ob(a0, a1, RT * (1.05 if dy else 1.0)), nu, 20, TEMN, (x, y, w * k[0], h * k[1]), cv=True)
    for a in Z[:-1]:
        P = [((RO + (RT + 0.0006) * cos(q)) * cos(a), (RO + (RT + 0.0006) * cos(q)) * sin(a), (RT + 0.0006) * sin(q)) for q in np.linspace(0, 2 * pi, 25)]
        g.tube(P, 0.0011, SATIN, 6)
    strochka(g, [((RO - RT - 0.0002) * cos(a), (RO - RT - 0.0002) * sin(a), 0.0020) for a in np.linspace(0, 2 * pi, 181)], 0.0021, 0.0095, 0.006)
    # спицы: чёрный глянец в матовом металле
    for s, nm in ((-1, "кнЛ"), (1, "кнП")):
        M = np.diag([s, 1.0, 1.0, 1.0])

        def sp(u, v, d=0.0, zz=0.0):
            x = 0.046 + 0.128 * u
            hw = 0.030 - 0.010 * np.sin(pi * np.clip(u, 0, 1)) + d
            return s * x, (v - 0.5) * 2 * hw + 0.004, 0.018 - 0.016 * u + zz - 0.012 * np.abs(2 * v - 1) ** 6

        grid(g, lambda u, v: sp(u, v), 20, 12, PLAS, None, flip=s < 0), grid(g, lambda u, v: sp(u, v, 0, -0.018), 14, 6, PLAS, None, flip=s > 0)
        for e in (0.0, 1.0):
            g.tube([sp(u, e, 0.001, 0.0) for u in np.linspace(0, 1, 16)], 0.0034, SATIN, 10)
        c_ = np.array(sp(0.46, 0.5)) + [0, 0, 0.002]
        Mk = T_(*c_) @ R_("y", s * 7.1)
        rbox(g, (0, 0, 0), (0.062, 0.042, 0.007), 0.0035, GLOS, Mk)
        g.face([(-0.028, -0.0187, 0.0037), (0.028, -0.0187, 0.0037), (0.028, 0.0187, 0.0037), (-0.028, 0.0187, 0.0037)], KNOP, tx.full(nm), None, Mk) if False else quad(g, (-0.028, -0.0187, 0.0037), (1, 0, 0), (0, 1, 0), 0.056, 0.0374, KNOP, tx.full(nm), Mk)
        rbox(g, (s * 0.088, 0.036, -0.036), (0.060, 0.090, 0.005), 0.0022, SATIN, T_(0, 0, 0) @ R_("z", -s * 8))  # лепесток
    for x0, x1 in ((-0.018, -0.030), (0.018, 0.030)):  # нижняя двойная спица
        P = [(x0, -0.040, 0.014), (x0 * 1.1, -0.085, 0.012), (x1 * 0.95, -0.135, 0.006), (x1, -0.176, 0.000)]
        for d in (-0.0045, 0, 0.0045):
            g.tube([(a + d, b, c - abs(d) * 0.4) for a, b, c in P], 0.0058, SATIN, 12)
    # подушка: скруглённый щит, мягкая кожа, строчка, эмблема
    n = 72

    def kon(q, z):
        a = np.linspace(0, 2 * pi, n, endpoint=False)
        se = lambda v, p: np.sign(v) * np.abs(v) ** p
        x, y = 0.066 * q * se(np.cos(a), 0.78), 0.056 * q * se(np.sin(a), 0.80) - 0.004
        x = x * (1 + 0.10 * (y / 0.056))
        return np.stack([x, y, np.full(n, z)], -1)

    from wheels import grid as setka
    K_ = np.array([kon(q, z) for q, z in ((0.80, -0.045), (0.97, -0.030), (1.0, -0.004), (0.995, 0.010), (0.965, 0.0195), (0.90, 0.0255), (0.78, 0.0295), (0.60, 0.0320), (0.40, 0.0332), (0.20, 0.0337), (0.02, 0.0338))])
    K_ = np.concatenate([K_, K_[:, :1]], 1)
    d1, d2 = np.gradient(K_, axis=0), np.gradient(K_, axis=1)
    N_ = np.cross(d2, d1)
    N_ /= np.maximum(np.linalg.norm(N_, axis=-1, keepdims=True), 1e-9)
    N_[-1] = (0, 0, 1)
    x, y, w, h = Sa.rect(tx, "тём")
    U = np.stack([x + w * (0.5 + K_[..., 0] / 1.6), y + h * (0.5 - K_[..., 1] / 0.6)], -1)
    setka(g, K_, N_, TEMN, U)
    st_ = kon(0.86, 0.0275)
    strochka(g, [*st_, st_[0]], 0.0019, 0.0075, 0.0048)
    a = np.linspace(0, 2 * pi, 49)
    g.tube([(0.0215 * cos(q), -0.002 + 0.0215 * sin(q), 0.0345) for q in a], 0.0024, HROM, 10)
    g.lathe([(0.0208, 0.0338), (0.0208, 0.0344), (0, 0.0349)], GLOS, T_(0, -0.002, 0), 48)
    for x_, h_ in ((-0.0090, 0.0100), (0.0, 0.0155), (0.0090, 0.0210)):  # эмблема своя: три столбика по росту
        rbox(g, (x_, -0.002 - 0.0105 + h_ / 2, 0.0352), (0.0056, h_, 0.0022), 0.0010, HROM)
    D["руль"] = gotovo(g, tx)
    return D["руль"]


Sa.rul = rul


def _tuda(g, tx):
    """Всё, что добавлено к панели; оси машины."""
    MR = Sa.RULM
    # кожух колонки и подрулевые рычаги
    rbox(g, (0, -0.012, -0.095), (0.105, 0.088, 0.120), 0.026, PLAS, MR, n=5)
    for s in (-1, 1):
        P = [(s * 0.040, 0.012, -0.072), (s * 0.090, 0.020, -0.068), (s * 0.150, 0.030, -0.062), (s * 0.196, 0.036, -0.058)]
        g.tube([tuple((MR @ np.array([*p, 1.0]))[:3]) for p in P], 0.0068, PLAS, 14)
        A, B = [(MR @ np.array([*p, 1.0]))[:3] for p in (P[2], P[3])]
        g.tube([tuple(A + (B - A) * k) for k in (0.0, 1.0)], 0.0092, PLAS, 16), g.tube([tuple(A + (B - A) * k) for k in (0.55, 0.68)], 0.0098, SATIN, 16)
        g.tube([tuple(A + (B - A) * k) for k in (1.0, 1.06)], 0.0074, SATIN, 14)
    # кнопка запуска справа от руля и ряд кнопок слева
    M = T_(-0.105, 0.432, 0.735) @ R_("x", -4)
    g.lathe([(0.021, 0), (0.021, 0.006), (0.0195, 0.0085), (0, 0.0085)], SATIN, M @ R_("x", 90), 40)
    quad(g, (-0.0175, -0.0090, -0.0175), (1, 0, 0), (0, 0, 1), 0.035, 0.035, KNOP, tx.uv_("старт") if hasattr(tx, "uv_") else tx.full("старт"), M)
    # климат под средним воздуховодом
    M = T_(0.225, 0.4225, 0.733) @ R_("z", 3) @ R_("x", -3)
    rbox(g, (0, 0.004, 0), (0.236, 0.016, 0.060), 0.006, GLOS, M), quad(g, (-0.092, -0.0045, -0.0184), (1, 0, 0), (0, 0, 1), 0.184, 0.0368, KNOP, tx.full("клим2"), M)
    for s in (-1, 1):  # крутилки с насечкой
        K_ = M @ T_(s * 0.1085, -0.004, 0) @ R_("x", 90)
        g.lathe([(0.0205, 0), (0.0205, 0.004), (0.0180, 0.005)], SATIN, K_, 40)
        g.lathe([(0.0172, 0.004), (0.0172, 0.0185), (0.0158, 0.0205), (0, 0.0205)], KRUG, K_, 36)
        for i in range(30):
            a = 2 * pi * i / 30
            g.box((0.0174 * cos(a), 0.0174 * sin(a), 0.012), (0.0013, 0.0013, 0.012), SATIN, K_)
        g.box((0, 0.011, 0.0208), (0.0016, 0.008, 0.0008), FONOV, K_)
    M = T_(0.225, 0.4300, 0.779) @ R_("x", -30)
    rbox(g, (0, 0.003, 0), (0.040, 0.010, 0.024), 0.004, GLOS, M), quad(g, (-0.0165, -0.0024, -0.0105), (1, 0, 0), (0, 0, 1), 0.033, 0.021, KNOP, tx.full("авар"), M)
    # консоль: глянец, рычаг в чехле, подстаканники
    M = T_(0.03, 0.16, 0.575)
    rbox(g, (0, 0, 0), (0.215, 0.62, 0.020), 0.009, GLOS, M, n=4)
    for s in (-1, 1):
        g.tube([(0.03 + s * 0.108, y, 0.586) for y in (-0.15, 0.47)], 0.0032, SATIN, 8)
        rbox(g, (0.03 + s * 0.122, 0.12, 0.562), (0.030, 0.72, 0.050), 0.013, KOGN, n=4), strochka(g, [(0.03 + s * 0.112, y, 0.5875) for y in np.linspace(-0.20, 0.44, 40)])
    B = T_(0.005, 0.245, 0.585)
    g.lathe([(0.040, 0), (0.038, 0.006), (0.029, 0.012), (0.024, 0.026), (0.018, 0.040), (0.0125, 0.052)], TEMN, B, 40)
    for z, r in ((0.014, 0.0288), (0.027, 0.0240), (0.040, 0.0182)):
        g.tube([(r * cos(a), r * sin(a), z) for a in np.linspace(0, 2 * pi, 30)], 0.0016, TEMN, 6, B)
    g.tube([(0, 0, 0.045), (0, -0.004, 0.085)], 0.0068, SATIN, 14, B)
    rbox(g, (0, -0.010, 0.112), (0.044, 0.062, 0.058), 0.020, TEMN, B, n=5), rbox(g, (0, -0.010, 0.138), (0.030, 0.044, 0.010), 0.005, SATIN, B)
    quad(g, (0.052, 0.020, 0.0104), (1, 0, 0), (0, 1, 0), 0.020, 0.060, KNOP, tx.full("перед"), M)
    for y in (0.055, -0.045):
        g.lathe([(0.0440, 0.0000), (0.0440, 0.0055), (0.0400, 0.0060), (0.0385, 0.0020), (0.0375, -0.045), (0, -0.045)], SATIN, T_(0.03, y, 0.585), 44)
    # пол водителя: педали и коврик
    for x, w_, z in ((-0.30, 0.055, 0.33), (-0.42, 0.075, 0.35)):
        M = T_(x, 0.52, z) @ R_("x", -38)
        rbox(g, (0, 0, 0), (w_, 0.010, 0.105), 0.006, SATIN, M)
        for i in range(5):
            rbox(g, (0, -0.0060, -0.038 + 0.019 * i), (w_ - 0.014, 0.005, 0.0075), 0.0020, REMEN, M)
        g.tube([(x, 0.53, z + 0.03), (x, 0.60, z + 0.16)], 0.007, PLAS, 8)
    # дверь водителя: ручка, пульт стёкол, подсветка, динамик
    rbox(g, (-0.735, 0.02, 0.775), (0.085, 0.42, 0.040), 0.017, KOGN, None, n=5), strochka(g, [(-0.698, y, 0.7965) for y in np.linspace(-0.16, 0.20, 30)])
    rbox(g, (-0.738, 0.130, 0.799), (0.058, 0.115, 0.012), 0.005, GLOS)
    for i in range(4):
        rbox(g, (-0.750 + 0.024 * (i % 2), 0.108 + 0.044 * (i // 2), 0.808), (0.018, 0.030, 0.010), 0.004, KRUG, T_(0, 0, 0)), g.box((-0.750 + 0.024 * (i % 2), 0.120 + 0.044 * (i // 2), 0.8134), (0.010, 0.002, 0.0006), FONOV)
    g.tube([(-0.752, y, 0.905) for y in np.linspace(-0.55, 0.60, 12)], 0.0028, FONOV, 6)
    # козырьки: зеркальце и ярлык
    for s in (-1, 1):
        rbox(g, (s * 0.345, 0.195, 1.2875), (0.150, 0.075, 0.004), 0.0018, SATIN)
    # ручка над дверью
    g.tube([(-0.560, 0.02, 1.315), (-0.565, 0.02, 1.285), (-0.568, -0.05, 1.268), (-0.565, -0.13, 1.285), (-0.560, -0.13, 1.315)], 0.0075, PLAS, 10)


_per0 = Sa.pered


def pered():
    """Панель прежняя, поверх — всё новое; клеится один раз."""
    D = Sa._K
    if "перёд14" not in D:
        a = _per0()
        g = Geo()
        _tuda(g, D["tx"])
        L = Sbor()
        L.add(a), L.add(gotovo(g, D["tx"]))
        D["перёд14"] = D["перёд"] = Sa.skleit(L)
    return D["перёд14"]


Sa.pered = pered
MP2 = T_(-0.360, 0.392, 0.916) @ R_("x", -11.5)
PS2 = 0.352 / PW


def shitok(X, M, sk=118.0, ob=5.2):
    """Щиток, две стрелки с колпачками; стоят в глубине за рулём."""
    D = Sa._K
    if "щиток" not in D:
        g = Geo()
        quad(g, (-PW * PS2 / 2, 0, -PH * PS2 / 2), (1, 0, 0), (0, 0, 1), PW * PS2, PH * PS2, EKRS, D["tx"].full("приб2"), None)
        D["щиток"] = gotovo(g, D["tx"])
        g = Geo()
        g.tube([(0, -0.0050, -0.014), (0, -0.0050, 0.020), (0, -0.0050, 0.0545)], 0.0014, STREL, 8), g.lathe([(0.0090, 0), (0.0090, 0.005), (0.0075, 0.0070), (0, 0.0072)], GLOS, R_("x", 90), 28), g.lathe([(0.0094, 0), (0.0094, 0.002)], SATIN, R_("x", 90), 28)
        D["стрелка"] = gotovo(g, D["tx"])
    X.add(D["щиток"], M @ MP2)
    for cx, mx, v in ((190, 8, ob), (570, 260, sk)):
        X.add(D["стрелка"], M @ MP2 @ T_((cx - PW / 2) * PS2, 0, (PH / 2 - 170) * PS2) @ R_("y", 140 + 260 * v / mx + 90))
    return X


M14.shitok = shitok


# ------------------------------------------------------------ что качается
def _melochi():
    D = Sa._K
    if "кофе14" in D:
        return D
    tx = D["tx"]
    g = Geo()  # бумажный стакан: рант, картонная манжета, крышка с носиком
    g.lathe([(0, 0), (0.0275, 0), (0.0285, 0.003), (0.0385, 0.108), (0.0400, 0.110), (0.0385, 0.112)], BUM, None, 48)
    x, y, w, h = Sa.rect(tx, "кофе")
    grid(g, lambda u, v: ((0.0305 + 0.0055 * v + 0.0008) * np.cos(2 * pi * u), (0.0305 + 0.0055 * v + 0.0008) * np.sin(2 * pi * u), 0.030 + 0.050 * v), 48, 6, PICH, (x, y + h, w, -h), cu=False)
    g.lathe([(0.0405, 0.108), (0.0415, 0.111), (0.0405, 0.116), (0.0370, 0.117), (0.0360, 0.127), (0.0340, 0.129), (0.0315, 0.1265), (0, 0.1255)], KRSH, None, 48), rbox(g, (0, -0.024, 0.1285), (0.013, 0.007, 0.004), 0.0018, KRSH)
    D["кофе14"] = gotovo(g, tx)
    g = Geo()  # ёлочка: шнурок и картон
    P = [(0, 0), (0.009, 0.0), (0.007, -0.006), (0.022, -0.026), (0.013, -0.026), (0.029, -0.048), (0.017, -0.048), (0.033, -0.071), (0.007, -0.071), (0.007, -0.082)]
    P = [(-0.004, 0.0)] * 0 + P + [(-a, b) for a, b in P[::-1][:-1]]
    P = np.array(P)
    for i in range(len(P) // 2 - 0):  # полосами слева направо
        pass
    L_ = [(0.0, 0.009), (-0.006, 0.007), (-0.026, 0.022), (-0.0262, 0.013), (-0.048, 0.029), (-0.0482, 0.017), (-0.071, 0.033), (-0.0712, 0.007), (-0.082, 0.007)]
    for (z0, w0), (z1, w1) in zip(L_, L_[1:]):
        for s in (-1, 1):
            q = [(-w0, s * 0.0011, z0), (w0, s * 0.0011, z0), (w1, s * 0.0011, z1), (-w1, s * 0.0011, z1)]
            g.face(q if s > 0 else q[::-1], ZEL)
        for e in (-1, 1):
            q = [(e * w0, -0.0011, z0), (e * w0, 0.0011, z0), (e * w1, 0.0011, z1), (e * w1, -0.0011, z1)]
            g.face(q if e > 0 else q[::-1], ZEL)
    g.tube([(0, 0, 0), (0.003, 0, 0.030), (0, 0, 0.060)], 0.0008, REMEN, 5), g.tube([(0, 0, 0), (-0.003, 0, 0.030), (0, 0, 0.060)], 0.0008, REMEN, 5)
    D["ёлка14"] = gotovo(g, tx)
    return D


def melochi(X, M, t, tr=0.0, bok=0.0):
    """Кофе в подстаканнике и ёлочка на зеркале: tr — сила толчка 0…1, bok — куда бросает на повороте."""
    D = _melochi()
    X.add(D["кофе14"], M @ T_(0.03, 0.055, 0.546 + 0.004 * tr * abs(sin(t * 47))) @ R_("x", 1.6 * tr * sin(t * 41)) @ R_("y", 2.0 * tr * sin(t * 37 + 1)))
    X.add(D["ёлка14"], M @ T_(0.010, 0.330, 1.186) @ R_("y", 5 * sin(t * 4.3) + 26 * bok + 14 * tr * sin(t * 13)) @ R_("x", 4 * sin(t * 5.1 + 1) + 12 * tr * sin(t * 15)) @ T_(0, 0, -0.060))
    return X


def nogi_vod(X, M):
    """Твои ноги за рулём: брюки, ботинки у педалей."""
    D = Sa._K
    if "ноги14" not in D:
        import nogi11 as N11, vid14, koleno14 as KO
        g = Geo()
        N11.sidit(g, mat2("2c3246", "1f2434", "10131e", "07080f", "6c789c", "2c3448", hard=0, hiw=0.04, line=0.30), z=0.500, kn=(0.150, -0.500, 0.590), st=(0.075, -0.800), y0=0.0, sm=0.02)
        D["ноги14"] = g.done()
    X.add(D["ноги14"], M @ T_(-0.36, -0.36, 0.085) @ R_("z", 180))
    return X


def tryaska(t, udary=(), sil=1.0):
    """Мелкая дрожь дороги и удары: [(миг, сила)] → сдвиг корпуса, м."""
    d = 0.0011 * np.array([sin(t * 19.0) + 0.6 * sin(t * 31.0), 0.0, sin(t * 26.0) + 0.7 * sin(t * 43.0)])
    for a, s in udary:
        n = t - a
        if n > 0:
            d = d + s * exp(-9 * n) * np.array([0.35 * sin(47 * n), 0.2 * sin(39 * n), -sin(56 * n)])
    return d * sil


def hvat_obod(sd, ug, imya="", razv=0.0):
    """Рука на ободе под углом ug: ладонь снаружи, пальцы за обод, большой сверху. Оси руля."""
    a = rad_(ug)
    ra = np.array([cos(a), sin(a), 0.0])
    ta = np.array([-sin(a), cos(a), 0.0]) * (1 if sd < 0 else -1)  # к большому пальцу — вверх по ободу
    f = un(np.array([0, 0, -1.0]) * 0.96 + ra * -0.10 + ta * 0.26)
    b = un(ra * 0.90 + np.array([0, 0, 1.0]) * 0.44)
    P = ra * RO
    return Hvat(f"обод{sd}{int(ug)}{imya}", sd, P - f * 0.088 + ra * 0.05, f, b, kolco(RO, RT))
