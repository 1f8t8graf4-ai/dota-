"""Бутылка виски (30.12): круглая, тяжёлая, 30 см. Толстое дно, янтарь до уровня, пустое стекло выше, бумажная этикетка с гербом и мелким текстом,
золотая кромка, вторая этикетка на горле, сургуч с печатью, деревянная пробка с латунью. Подпись «Старый друг»."""
import math
from math import sin, cos, pi, exp
import numpy as np, skia
from forma import *
import zhizn12 as ZH

m2 = mat2
RB = 0.0392
SER = lambda w=700: kit.face("PlayfairDisplay[wght].ttf", w)


def kolos(c, s):
    """Ячменный колос герба."""
    c.save(), c.scale(s, 1)
    c.drawPath(kit.curve([(0, 7.0), (3.4, 3.6), (4.6, -1.5), (4.0, -6.0)]), pt("7c5a24", 1, 0.35))
    for i in range(6):
        y = 3.4 - 1.75 * i
        x = 3.6 + 0.9 * sin(0.5 * i + 0.3)
        for e in (-1, 1):
            c.save(), c.translate(x + e * 0.75, y), c.rotate(e * 26), c.drawPath(ell(0, 0, 0.52, 1.15), pt("a87c30")), c.drawPath(ell(-0.12, -0.2, 0.18, 0.7), pt("e8c470")), c.restore()
    c.restore()


def etik(c):
    """Главная этикетка 84 × 96 мм."""
    w, h = 84, 96
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["f3e4c4", "ead6ae", "dcc494"])))
    q = np.random.default_rng(5)
    for _ in range(420):  # волокна бумаги
        x, y, a = q.uniform(0, w), q.uniform(0, h), q.uniform(0, pi)
        c.drawLine(x, y, x + 1.6 * cos(a), y + 1.6 * sin(a), pt("8c6c3c" if q.random() < 0.6 else "fff8e4", 0.16, 0.12))
    for d, k, col in ((2.0, 0.9, "a87828"), (3.4, 0.28, "5c2018"), (4.2, 0.18, "a87828")):
        c.drawPath(rr(d, d, w - 2 * d, h - 2 * d, 3.0), pt(col, 1, k))
    c.save(), c.translate(w / 2, 17.5)  # герб: щит, колосья, бочонок
    kolos(c, 1.0), kolos(c, -1.0)
    c.scale(1.0, 1.0)
    P = skia.Path()
    P.moveTo(-3.1, -5.8), P.lineTo(3.1, -5.8), P.lineTo(3.1, 0.6), P.quadTo(3.0, 4.2, 0, 6.0), P.quadTo(-3.0, 4.2, -3.1, 0.6), P.close()
    c.drawPath(P, pt("7c1c24")), c.drawPath(P, pt("c8983c", 1, 0.45))
    c.drawPath(rr(-1.9, -3.4, 3.8, 5.0, 1.3), pt("d8a848"))
    for y in (-2.3, 0.4):
        c.drawLine(-2.0, y, 2.0, y, pt("5c2018", 1, 0.35))
    c.restore()
    lab(c, "С 1871 ГОДА", w / 2, 28.4, 2.0, SER(800), pt("5c4020"), gap=0.5)
    for s, y in (("СТАРЫЙ", 38.0), ("ДРУГ", 50.5)):  # имя
        k = 10.2 * min(1, 64 / lwid(s, 10.2, SER(900)))
        lab(c, s, w / 2 + 0.35, y + 0.4, k, SER(900), pt("c8983c")), lab(c, s, w / 2, y, k, SER(900), pt("2a1210"))
    c.drawRect(skia.Rect.MakeXYWH(9, 57.4, w - 18, 0.35), pt("a87828"))
    lab(c, "ШОТЛАНДСКИЙ ВИСКИ", w / 2, 61.6, 2.7, BLACK(), pt("5c2018"), gap=0.12)
    c.drawPath(rr(11, 65.6, w - 22, 14.6, 1.2), pt("7c1c24")), c.drawPath(rr(12, 66.6, w - 24, 12.6, 0.8), pt("d8a848", 1, 0.3))
    lab(c, "12", 24.5, 72.9, 9.0, SER(900), pt("f4dca0")), lab(c, "ЛЕТ", 38.5, 70.7, 3.4, BLACK(), pt("f4dca0")), lab(c, "ВЫДЕРЖКИ", 38.5 + 2.6, 75.9, 1.9, BLACK(), pt("f4dca0"))
    lab(c, "№ 0417", 61.5, 70.6, 2.8, BLACK(), pt("f4dca0")), lab(c, "ДУБ, ХЕРЕС", 61.5, 75.9, 1.7, BLACK(), pt("f4dca0"))
    P = kit.curve([(13, 87.6), (16, 83.6), (17.5, 88.4), (20.5, 84.2), (22, 87.6), (26, 85.6), (30, 87.2)])
    c.drawPath(P, pt("22306c", 0.9, 0.45))  # подпись мастера
    lab(c, "мастер купажа", 21.5, 90.0, 1.2, BOLD(), pt("5c4020"))
    lab(c, "0,7 л", w - 17, 85.6, 2.6, BLACK(), pt("2a1210")), lab(c, "40 % об.", w - 17, 89.4, 1.8, BLACK(), pt("2a1210"))
    for i in range(3):
        c.drawRect(skia.Rect.MakeXYWH(34, 84.6 + 1.7 * i, 19 - 3 * (i == 2), 0.5), pt("7c6440", 0.8))


def gorlo(c):
    """Полоска на горле."""
    w, h = 90, 22
    c.drawRect(skia.Rect.MakeWH(w, h), pt("7c1c24"))
    for y in (1.2, h - 1.2):
        c.drawLine(0, y, w, y, pt("e0b050", 1, 0.7))
    for x in (15, 45, 75):
        lab(c, "12", x, h / 2, 9.5, SER(900), pt("f4dca0"))
    for x in (0, 30, 60, 90):
        c.drawPath(poly([(x, h / 2 - 3), (x + 2, h / 2), (x, h / 2 + 3), (x - 2, h / 2)]), pt("e0b050"))


def steklo(c):
    """Стекло и виски развёрткой: 360 × 200, низ внизу; середина (180) смотрит на зрителя."""
    w, h = 360, 200
    URO = 62  # уровень виски от верха развёртки
    c.drawRect(skia.Rect.MakeWH(w, h), pt("1c0c08"))
    X = np.linspace(0, w, 91)
    for x0, x1 in zip(X, X[1:]):
        a = abs((x0 + x1) / 2 - 180) / 90
        k = max(0.0, 1 - a**2.2)
        mix_ = lambda A, B, q: "%02x%02x%02x" % tuple(int(int(A[i : i + 2], 16) * (1 - q) + int(B[i : i + 2], 16) * q) for i in (0, 2, 4))
        c.drawRect(skia.Rect.MakeLTRB(x0, URO, x1 + 0.3, h), pt(sh=lin(0, URO, 0, h, [mix_("2c0f06", "e08a2c", 0.94 * k), mix_("240c05", "b85c18", 0.90 * k), mix_("180804", "7c300c", 0.85 * k)])))
        c.drawRect(skia.Rect.MakeLTRB(x0, 0, x1 + 0.3, URO), pt(sh=lin(0, 0, 0, URO, [mix_("120a0c", "4c3830", 0.8 * k), mix_("160c0c", "6c4c38", 0.8 * k)])))
    c.drawRect(skia.Rect.MakeXYWH(0, URO - 1.2, w, 2.6), pt("ffd48c", 0.85)), c.drawRect(skia.Rect.MakeXYWH(0, URO + 1.6, w, 1.6), pt("5c2408", 0.7))
    for x, ww, a, col in ((122, 10, 0.62, "fff0dc"), (139, 3, 0.45, "ffe0b8"), (238, 5, 0.50, "ff9cc0"), (250, 2.2, 0.35, "ffc8dc")):  # длинные отсветы ламп
        c.drawPath(rr(x, 8, ww, h - 34, ww / 2), pt(col, a, blur=1.3))
    c.drawRect(skia.Rect.MakeXYWH(0, h - 14, w, 14), pt(sh=lin(0, h - 14, 0, h, ["e8b068", "6c4020", "c89058"])))  # толстое дно ловит свет


def sdelat():
    tx = Tex(2048, 2048)
    tx.add("эт", 84, 96, etik, 11.5), tx.add("гор", 90, 22, gorlo, 8), tx.add("ст", 360, 200, steklo, 2.6)
    ST = m2("ffffff", "c8b8b0", "78686c", "2c2024", "fff0dc", "a08478", hard=0, tex=1, hiw=0.9, line=0.30, ref=0.14)
    BM = m2("ffffff", "d8ccc0", "887c80", "38302c", "fffaf0", "b0a090", hard=0, tex=1, hiw=0.08, line=0.35)
    ZL = m2("e8bc5c", "a87830", "402810", "180e06", "fff8d8", "b88c3c", hard=0, hiw=1.0, line=0.30, ref=0.24)
    SU = m2("a02430", "681420", "28080e", "100406", "ffb4a8", "7c1c28", hard=0, hiw=0.9, line=0.35)
    DR = m2("a8703c", "744820", "2c1a10", "120a06", "ffdcac", "8c5c30", hard=0, hiw=0.35, line=0.35)
    g = Geo()
    # тело: дно, стенка, плечи, горло
    P = [(0.0, 0.004), (0.026, 0.003), (0.034, 0.0), (0.0378, 0.0022), (RB, 0.0075), (RB, 0.030), (RB, 0.080), (RB, 0.150), (0.0386, 0.164), (0.0362, 0.176), (0.0315, 0.187), (0.0250, 0.1955), (0.0192, 0.203), (0.0160, 0.212), (0.0148, 0.224), (0.0145, 0.246)]
    from scipy.interpolate import PchipInterpolator
    P = np.array(P)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    fr, fz = PchipInterpolator(s, P[:, 0]), PchipInterpolator(s, P[:, 1])
    x, y, w, h = rect(tx, "ст")

    def telo(u, v):  # u = 0,5 — к зрителю (−y)
        a = 2 * pi * u + pi / 2
        q = v * s[-1]
        return fr(q) * np.cos(a), fr(q) * np.sin(a), fz(q)

    U_, V_ = np.meshgrid(np.linspace(0, 1, 73), np.linspace(0, 1, 61), indexing="ij")
    Q = np.stack(np.broadcast_arrays(*telo(U_, V_)), -1)
    du, dv = np.gradient(Q, axis=0), np.gradient(Q, axis=1)
    N = np.cross(du, dv)
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    N[:, 0] = (0, 0, -1)
    from wheels import grid as setka
    setka(g, Q, N, ST, np.stack([x + w * U_, y + h * (1 - Q[..., 2] / 0.246)], -1))
    # этикетки: бумага на 0,4 мм над стеклом, края чуть отходят
    def obert(nm, r, z0, z1, a, m):
        X_, Y_, W_, H_ = rect(tx, nm)
        U_, V_ = np.meshgrid(np.linspace(0, 1, 41), np.linspace(0, 1, 9), indexing="ij")
        an = -pi / 2 + a * (U_ - 0.5)
        rr_ = r + 0.0005 + 0.0007 * np.abs(2 * U_ - 1) ** 14
        P_ = np.stack([rr_ * np.cos(an), rr_ * np.sin(an), z0 + (z1 - z0) * V_], -1)
        setka(g, P_, np.stack([np.cos(an), np.sin(an), 0 * an], -1), m, np.stack([X_ + W_ * U_, Y_ + H_ * (1 - V_)], -1))

    obert("эт", RB, 0.034, 0.130, 84e-3 / RB, BM)
    obert("гор", 0.0147, 0.2265, 0.2435, 2 * pi * 0.999, BM)
    # латунное кольцо, сургуч с натёками, печать, пробка
    g.lathe([(0.0150, 0.2435), (0.0166, 0.2445), (0.0166, 0.2475), (0.0150, 0.2485)], ZL, None, 48, 60)
    k = 64
    a = np.linspace(0, 2 * pi, k, endpoint=False)
    nat = 0.0025 + 0.0045 * np.clip(np.sin(3 * a + 0.6) * np.sin(5 * a + 1.9), 0, 1)
    KL = [np.stack([r * np.cos(a), r * np.sin(a), z - q * nat], -1) for r, z, q in ((0.0151, 0.2520, 1.0), (0.0163, 0.2530, 0.9), (0.0165, 0.2600, 0), (0.0172, 0.2660, 0), (0.0168, 0.2700, 0), (0.0130, 0.2712, 0))]
    K_ = np.array(KL)
    K_ = np.concatenate([K_, K_[:, :1]], 1)
    n_ = np.stack([K_[..., 0], K_[..., 1], np.zeros(K_.shape[:2])], -1)
    n_ /= np.linalg.norm(n_, axis=-1, keepdims=True)
    n_[-1] = (0, 0, 1)
    setka(g, K_, n_, SU)
    g.lathe([(0.0070, 0), (0.0070, 0.0016), (0.0056, 0.0022), (0.0050, 0.0016), (0, 0.0016)], SU, T_(0, -0.0166, 0.2612) @ R_("x", 90), 28, 50)
    g.lathe([(0.0150, 0.2710), (0.0168, 0.2720), (0.0172, 0.2760), (0.0172, 0.2930), (0.0160, 0.2950), (0, 0.2952)], DR, None, 48, 55)
    g.lathe([(0.0176, 0.2795), (0.0179, 0.2805), (0.0179, 0.2835), (0.0176, 0.2845)], ZL, None, 48, 60), g.lathe([(0.0120, 0.2952), (0.0120, 0.2960), (0, 0.2962)], ZL, None, 40, 50)
    J = ZH.init()
    J["бутылка"] = g.done()
    J["пл"] = ZH.copy_pl(tx)
