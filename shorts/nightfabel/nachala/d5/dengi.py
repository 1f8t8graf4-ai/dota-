"""Доллары: купюра, пачка в банковской ленте, россыпь пачек. Рисунок свой, метры; пачка вдоль x, низ в нуле."""
import json, os
import lica as L
from lib import *
from wheels import grid

HERE5 = os.path.dirname(os.path.abspath(__file__))
OLDB = lambda: kit.face("PlayfairDisplay[wght].ttf", 800)
SER = lambda: kit.SERIF(True)
INK, INK2, PAP = "26352f", "5c776a", "e6ead2"

BILLM = mat2("ffffff", "f0f0ea", "7f86a6", "24384a", "ffffff", "8fa4c8", hard=0, tex=1, line=0.75, hiw=0.25)
STACKM = mat2("ffffff", "ece6d6", "7a7892", "2c3a48", "ffffff", "8a96b8", hard=0, tex=1, line=0.6, hiw=0.1)
STRAPM = mat2("ffffff", "f4ecdc", "8a80a0", "4a3a40", "ffffff", "a09ac0", hard=0, tex=1, line=0.6, hiw=0.25)


# ------------------------------------------------------------ рисунок купюры, 1560 × 664: сотня, какой она была в 2012-м
GRN = "1f7650"


def big(c, s, x, y, h, sx=1.0, fill="f2f2de", edge=INK, w=9, f=None, gap=0.0):
    """Крупные буквы с тёмной обводкой и тенью вправо вниз."""
    f = f or SER()
    c.save()
    c.translate(x, y)
    c.scale(sx, 1)
    p = pt(edge, 1, w)
    lab(c, s, 4 / sx, 5, h, f, p, gap=gap)
    lab(c, s, 0, 0, h, f, p, gap=gap)
    lab(c, s, 0, 0, h, f, pt(fill), gap=gap)
    c.restore()


def lace(c, x0, x1, y, r, n, col, a=0.5):
    """Кружево рамки: ряд перекрещенных колец."""
    d = (x1 - x0) / n
    for i in range(n + 1):
        for k in (1.0, 0.62):
            c.drawPath(ell(x0 + i * d, y, d * 0.95 * k, r * k), pt(col, a, 2.6))


def franklin(c):
    """Портрет, 810 × 915. Рисунок свой, по гравюре со старой сотни."""
    V = kit.curve
    hl = V([(330, 66), (226, 112), (150, 206), (118, 300), (62, 372), (26, 452), (8, 540), (22, 640), (70, 716), (140, 752), (214, 736), (236, 640), (250, 470), (262, 250), (300, 120)], True)
    hr = V([(540, 96), (616, 160), (648, 270), (654, 402), (694, 486), (722, 570), (714, 662), (690, 738), (636, 786), (560, 762), (556, 640), (600, 400), (590, 200)], True)
    coat = V([(-60, 960), (10, 800), (120, 720), (240, 700), (420, 800), (560, 742), (690, 800), (800, 900), (860, 960)], True, 0.1)
    c.drawPath(coat, pt(sh=lin(0, 700, 760, 930, ["6b7f74", "3b4c47", "222d2b"])))
    for q in ([(150, 770), (210, 850), (240, 930)], [(620, 800), (600, 860), (610, 940)], [(700, 850), (690, 890), (700, 940)]):
        L.stroke(c, q, [2, 9, 3], "1a2422", 0.8)
    c.drawPath(V([(206, 566), (226, 650), (300, 742), (420, 806), (540, 826), (524, 884), (420, 890), (300, 846), (214, 756), (180, 640)], True), pt(sh=lin(200, 600, 520, 880, ["f6f6e6", "dfe3cd", "a9b7a0"])))
    for q in ([(214, 640), (290, 752), (410, 830), (520, 850)], [(206, 700), (290, 800), (400, 860)]):
        L.stroke(c, q, [1, 6, 1], "7e9282", 0.8)
    for h, g in ((hl, ["8b9a8c", "52645c", "2a3835"]), (hr, ["6c7f74", "3c4c47", "222e2c"])):
        c.drawPath(h, pt(sh=lin(20, 200, 720, 700, g)))
    for q, w, a in (([(250, 140), (176, 260), (120, 400), (70, 560)], 13, 0.75), ([(262, 210), (190, 380), (120, 520), (90, 680)], 9, 0.6), ([(236, 420), (180, 540), (140, 700)], 10, 0.55), ([(150, 330), (90, 440), (50, 600)], 7, 0.5)):
        L.stroke(c, q, [1, w, 1], "c9d3bf", a)
    for q in ([(220, 150), (140, 310), (90, 500), (60, 660)], [(230, 330), (160, 480), (120, 730)], [(634, 330), (664, 480), (690, 700)], [(622, 480), (640, 600), (640, 760)]):
        L.stroke(c, q, [1, 9, 1], "1c2725", 0.75)
    for q in ([(642, 420), (676, 540), (676, 700)], [(600, 610), (606, 700), (600, 760)]):
        L.stroke(c, q, [1, 7, 1], "8fa092", 0.6)
    ear = V([(214, 470), (190, 486), (196, 540), (222, 566), (246, 540), (244, 480)], True)
    c.drawPath(ear, pt("a9b89f"))
    L.stroke(c, [(204, 494), (212, 530), (228, 546)], [1, 6, 1], "566a60", 0.9)
    F_ = V([(400, 62), (500, 72), (576, 124), (616, 208), (634, 306), (634, 400), (618, 500), (590, 590), (566, 676), (520, 736), (452, 762), (376, 742), (304, 690), (256, 612), (238, 500), (240, 360), (246, 230), (290, 112)], True)
    c.drawPath(F_, pt(sh=lin(250, 200, 640, 380, ["eef0de", "d5dcc6", "9fb09c"])))
    c.save()
    c.clipPath(F_, doAntiAlias=True)
    c.drawPath(V([(520, 60), (548, 180), (528, 300), (556, 420), (548, 500), (520, 540), (560, 600), (520, 680), (460, 780), (700, 780), (700, 60)], True, 0.12), pt("5c7066", 0.62))  # теневая половина
    c.drawPath(V([(596, 200), (606, 330), (600, 460), (574, 600), (548, 700), (700, 700), (700, 180)], True), pt("33433f", 0.55))
    c.drawPath(V([(238, 560), (300, 650), (392, 700), (476, 700), (560, 650), (540, 790), (240, 790)], True), pt("5c7066", 0.50))  # второй подбородок
    c.drawPath(V([(246, 240), (276, 330), (262, 460), (276, 580), (220, 600), (220, 200)], True), pt("7f9384", 0.50))
    c.drawPath(V([(330, 110), (420, 96), (470, 170), (440, 250), (350, 246), (306, 180)], True), pt("fbfbee", 0.75, blur=10))
    c.drawPath(V([(300, 420), (370, 440), (410, 480), (380, 530), (310, 510)], True), pt("fbfbee", 0.55, blur=10))
    c.restore()
    for q, w in (([(338, 322), (374, 294), (424, 288), (462, 306)], 17), ([(528, 306), (566, 292), (612, 308)], 14)):  # брови
        L.stroke(c, q, [3, w, 3], "3c4d47")
    for E, P in (([(350, 366), (388, 338), (428, 348), (446, 378), (398, 388)], (400, 361)), ([(538, 368), (566, 344), (598, 356), (606, 380), (566, 390)], (569, 367))):
        e = V(E, True)
        c.drawPath(e, pt("f4f5e6"))
        c.save()
        c.clipPath(e, doAntiAlias=True)
        c.drawPath(ell(P[0], P[1], 18, 19), pt("51675e"))
        c.drawPath(ell(P[0], P[1], 9, 10), pt("16201e"))
        c.drawPath(ell(P[0] - 5, P[1] - 6, 4, 4), pt("ffffff"))
        c.restore()
        L.stroke(c, E[:4], [2, 10, 9, 3], "26332f")
        L.stroke(c, [(E[0][0] + 4, E[0][1] + 14), (P[0], P[1] + 36), (E[3][0] - 2, E[3][1] + 12)], [1, 6, 1], "6d8175", 0.9)
    L.stroke(c, [(500, 306), (512, 400), (536, 462), (528, 496)], [2, 9, 13, 6], "4c5f57", 0.95)
    L.stroke(c, [(444, 474), (446, 500), (486, 504), (530, 498)], [3, 11, 8, 3], "2f3e39", 0.95)
    c.drawPath(V([(478, 330), (492, 420), (510, 470), (486, 480), (470, 410)], True), pt("fbfbee", 0.8, blur=5))
    L.stroke(c, [(430, 470), (396, 510), (378, 560)], [1, 8, 1], "7f9384", 0.9)
    L.stroke(c, [(394, 566), (440, 552), (488, 566), (546, 562)], [3, 10, 11, 3], "33433e")
    L.stroke(c, [(424, 592), (480, 602), (530, 592)], [1, 9, 1], "6d8175", 0.9)
    L.stroke(c, [(410, 640), (460, 654), (510, 640)], [1, 8, 1], "7f9384", 0.9)
    for y in (150, 196, 240):
        L.stroke(c, [(330, y), (420, y - 12), (520, y + 4)], [1, 5, 1], "8a9c8b", 0.55)


def seal(c, x, y, r, col, pap):
    """Печать с зубчатым краем и щитом."""
    c.save()
    c.translate(x, y)
    for i in range(32):
        c.rotate(360 / 32)
        c.drawPath(poly([(-r * 0.10, -r * 0.90), (0, -r * 1.04), (r * 0.10, -r * 0.90)]), pt(col))
    c.drawPath(ell(0, 0, r * 0.93, r * 0.93), pt(col))
    c.drawPath(ell(0, 0, r * 0.84, r * 0.84), pt(pap, 0.9, r * 0.03))
    c.drawPath(ell(0, 0, r * 0.62, r * 0.62), pt(pap, 0.9, r * 0.03))
    for i in range(26):
        c.rotate(360 / 26)
        c.drawRect(skia.Rect.MakeXYWH(-r * 0.03, -r * 0.79, r * 0.06, r * 0.12), pt(pap, 0.85))
    c.restore()


def note(c):
    c.drawRect(skia.Rect.MakeWH(1560, 664), pt(sh=lin(0, 0, 1560, 664, ["f1f1dd", "e3e7cd", "d3dcc0", "dfe5cb"], [0, 0.4, 0.75, 1])))
    for i in range(22):  # сетка фона
        c.drawPath(kit.curve([(60, 100 + i * 22), (420, 84 + i * 22), (800, 112 + i * 22), (1180, 88 + i * 22), (1500, 106 + i * 22)]), pt("9fb79f", 0.26, 4))
    # рамка: тёмные полосы сверху и снизу, узкие по бокам
    c.drawPath(rr(24, 22, 1512, 620, 6), pt(INK, 1, 6))
    for y0, y1, a, b in ((28, 86, 30, 1530), (566, 636, 30, 1530)):
        c.drawRect(skia.Rect.MakeLTRB(a, y0, b, y1), pt(INK))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(a, y0, b, y1), doAntiAlias=True)
        lace(c, a, b, (y0 + y1) / 2, (y1 - y0) * 0.62, 34, "9db3a4", 0.55)
        c.restore()
        c.drawLine(a, y1 + 5 if y0 < 300 else y0 - 5, b, y1 + 5 if y0 < 300 else y0 - 5, pt(INK2, 0.9, 4))
    for x0, x1 in ((30, 54), (1506, 1530)):
        c.drawRect(skia.Rect.MakeLTRB(x0, 86, x1, 566), pt(INK))
        for i in range(24):
            c.drawPath(ell((x0 + x1) / 2, 98 + i * 20, 7, 7), pt("9db3a4", 0.7, 2.4))
    # портрет выходит за рамку
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(24, 24, 1536, 640), doAntiAlias=True)
    x, y = 683, 300
    c.drawPath(ell(x, y, 282, 306), pt("eef0db"))
    c.drawPath(ell(x, y, 280, 304), pt(INK, 1, 5))
    c.drawPath(ell(x, y, 266, 290), pt(INK, 1, 12))
    c.drawPath(ell(x, y, 256, 280), pt(sh=lin(x - 200, 40, x + 220, 560, ["a9b9a4", "889c8a", "647a6d"])))
    c.clipPath(ell(x, y, 256, 280), doAntiAlias=True)
    for i in range(34):
        c.drawLine(x - 270, 20 + i * 18, x + 270, 20 + i * 18, pt(INK, 0.13, 4))
    c.translate(437.7, 34)
    c.scale(0.621, 0.621)
    franklin(c)
    c.restore()
    c.drawPath(kit.curve([(560, 600), (683, 622), (806, 600), (800, 634), (683, 654), (566, 634)], True, 0.12), pt("eef0db"))
    lab(c, "FRANKLIN", 683, 628, 13, kit.SANS(True), pt(INK), gap=0.10)
    # левая сторона
    big(c, "100", 236, 57, 44, 1.75, w=8)
    lab(c, "FEDERAL RESERVE NOTE", 250, 112, 14, SER(), pt(INK), gap=0.06)
    lab(c, "KB 20120300 M", 236, 172, 30, kit.SANS(True), pt(GRN), gap=0.06)
    seal(c, 226, 318, 92, INK, "eef0db")
    c.drawPath(kit.star(226, 318, 50, 9, 3, 0.55), pt("eef0db"))
    lab(c, "THIS NOTE IS LEGAL TENDER", 226, 438, 10, kit.SANS(True), pt(INK, 0.9), gap=0.05)
    lab(c, "FOR ALL DEBTS, PUBLIC AND PRIVATE", 226, 456, 10, kit.SANS(True), pt(INK, 0.9), gap=0.05)
    for x_, y_ in ((130, 506), (1010, 512)):
        c.drawPath(kit.curve([(x_, y_), (x_ + 24, y_ - 26), (x_ + 34, y_ + 8), (x_ + 62, y_ - 14), (x_ + 84, y_ + 6), (x_ + 110, y_ - 20), (x_ + 128, y_ + 4), (x_ + 176, y_ - 8)]), pt(INK, 1, 3.6))
    big(c, "100", 214, 582, 74, 1.45, w=10)
    lab(c, "SERIES", 408, 516, 11, kit.SANS(True), pt(INK))
    lab(c, "2006", 408, 534, 11, kit.SANS(True), pt(INK))
    # правая сторона
    big(c, "100", 1312, 57, 44, 1.75, w=8)
    big(c, "THE", 1180, 104, 15, 1.5, w=5)
    big(c, "UNITED STATES", 1190, 144, 34, 1.12, w=7, f=OLDB())
    big(c, "OF AMERICA", 1190, 194, 30, 1.12, w=7, f=OLDB())
    lab(c, "100", 1190, 314, 150, SER(), pt("93a394", 0.75))
    seal(c, 1190, 318, 80, GRN, "dfeccf")
    c.drawPath(poly([(1160, 292), (1220, 292), (1220, 326), (1190, 356), (1160, 326)]), pt("dfeccf"))
    lab(c, "KB 20120300 M", 1206, 446, 30, kit.SANS(True), pt(GRN), gap=0.06)
    c.save()
    c.translate(1372, 520)
    c.scale(1.35, 1)
    lab(c, "100", 0, 0, 66, SER(), pt(sh=lin(-90, -30, 90, 30, ["2f9a68", "1f7650", "1c3b34"])))
    c.restore()
    big(c, "ONE HUNDRED DOLLARS", 1168, 601, 30, 1.0, w=7, f=OLDB(), gap=0.02)
    c.drawRect(skia.Rect.MakeWH(1560, 664), pt(sh=lin(0, 0, 0, 664, [C("fffbe0", 0.14), C("fffbe0", 0.0), C("3a5a70", 0.14)])))


def back_(c):
    """Оборот: зал с башней среди деревьев, как на старой сотне."""
    G_, G2 = "2b5a48", "5d8a72"
    c.drawRect(skia.Rect.MakeWH(1560, 664), pt(sh=lin(0, 0, 1560, 664, ["eef0d8", "dde5c8", "ccd8b8"])))
    c.drawPath(rr(36, 34, 1488, 596, 6), pt(G_, 1, 10))
    c.drawPath(rr(56, 54, 1448, 556, 60), pt(G2, 1, 14))
    c.drawPath(ell(780, 350, 590, 236), pt("a9c2a2"))
    c.save()
    c.clipPath(ell(780, 350, 590, 236), doAntiAlias=True)
    for i in range(30):
        c.drawLine(180, 110 + i * 17, 1380, 110 + i * 17, pt(G_, 0.14, 5))
    c.drawRect(skia.Rect.MakeLTRB(180, 480, 1380, 600), pt("8fae8c"))
    for x, y, r in ((370, 400, 74), (450, 420, 58), (600, 370, 86), (560, 430, 60), (960, 370, 80), (1080, 380, 90), (1160, 420, 66), (1240, 430, 60)):
        c.drawPath(ell(x, y, r, r * 0.95), pt("3f6d58"))
        c.drawPath(ell(x - r * 0.2, y - r * 0.25, r * 0.55, r * 0.5), pt("6c957e", 0.8))
    for a, b, y in ((330, 520, 424), (1010, 1230, 424), (560, 980, 370)):
        c.drawRect(skia.Rect.MakeLTRB(a, y, b, 484), pt("d9e4c8"))
        for i in range(int((b - a) / 34)):
            c.drawRect(skia.Rect.MakeXYWH(a + 10 + i * 34, y + 16, 15, 30), pt(G_))
            if y < 400:
                c.drawRect(skia.Rect.MakeXYWH(a + 10 + i * 34, y + 62, 15, 34), pt(G_))
    c.drawRect(skia.Rect.MakeLTRB(726, 210, 834, 484), pt("eef2dc"))
    c.drawRect(skia.Rect.MakeLTRB(796, 210, 834, 484), pt("9db79c"))
    c.drawPath(ell(774, 250, 22, 22), pt(G_))
    c.drawRect(skia.Rect.MakeLTRB(742, 160, 818, 212), pt("d9e4c8"))
    c.drawPath(poly([(746, 162), (780, 122), (814, 162)]), pt(G_))
    c.drawRect(skia.Rect.MakeLTRB(764, 400, 796, 484), pt(G_))
    c.restore()
    c.drawPath(ell(780, 350, 590, 236), pt(G_, 1, 6))
    big(c, "THE UNITED STATES OF AMERICA", 780, 100, 38, 1.0, "f2f4e0", G_, 9, OLDB(), 0.03)
    big(c, "ONE HUNDRED DOLLARS", 780, 568, 38, 1.0, "f2f4e0", G_, 9, OLDB(), 0.03)
    for x, y in ((150, 118), (1410, 118), (170, 552), (1390, 552)):
        big(c, "100", x, y, 62, 1.3, "f2f4e0", G_, 11)


def stack(c):
    """Торец пачки: слои бумаги, 1560 × 130."""
    c.drawRect(skia.Rect.MakeWH(1560, 130), pt(sh=lin(0, 0, 0, 130, ["f1f0da", "dfe0c6", "b9c2ac"])))
    q = rnd(4)
    for i in range(17):
        y = 6 + i * 7.4 + q.uniform(-1, 1)
        a, b = q.uniform(-30, 160), q.uniform(-30, 160)
        c.drawPath(kit.curve([(a, y), (520, y + q.uniform(-2, 2)), (1040, y + q.uniform(-2, 2)), (1560 - b, y)]), pt("6f8f80", q.uniform(0.45, 0.85), q.uniform(1.8, 3.0)))


def strap(c):
    """Лента банка, 380 × 664."""
    c.drawRect(skia.Rect.MakeWH(380, 664), pt(sh=lin(0, 0, 380, 0, ["fff8ea", "f7ecd6", "e6d6be"])))
    for x in (26, 326):
        c.drawRect(skia.Rect.MakeXYWH(x, 0, 28, 664), pt("e0a02c"))
    for x in (64, 312):
        c.drawRect(skia.Rect.MakeXYWH(x, 0, 5, 664), pt("e0a02c"))
    c.save()
    c.translate(190, 332)
    c.rotate(-90)
    lab(c, "$10,000", 0, -14, 80, SER(), pt("6a3a1e"))
    lab(c, "100 × $100", 0, 84, 30, kit.SANS(True), pt("9a6a44"), gap=0.05)
    c.restore()


def drawings(tx, k=0.72):
    tx.add("bill", 1560, 664, note, k)
    tx.add("billb", 1560, 664, back_, k)
    tx.add("stack", 1560, 130, stack, k)
    tx.add("strap", 380, 664, strap, k)


# ------------------------------------------------------------ пачка
_B = {}
BA, BB, BH = 0.078, 0.0332, 0.0125


def bundle(tx, v=0):
    """Пачка: бумага распушена к краям, лента её перетянула. v — вид: рисунок сверху и изгиб."""
    if ("b", v) in _B:
        return _B[("b", v)]
    g = Geo()
    q = rnd(31 + v)
    x0, w = (0.004, -0.010, 0.012)[v % 3], 0.0185
    nx, ny = 22, 6
    x, y = np.linspace(-BA, BA, nx + 1), np.linspace(-BB, BB, ny + 1)
    X_, Y_ = np.meshgrid(x, y, indexing="ij")
    f = lambda x_: 0.80 + 0.32 * np.clip((np.abs(x_ - x0) - w) / 0.062, 0, 1) ** 0.72
    bend = (0.0, 0.0022, -0.0016)[v % 3]
    low = lambda x_: bend * (x_ / BA) ** 2 - min(bend, 0)
    top = lambda x_, y_: BH * f(x_) + low(x_) - 0.0009 * (np.abs(y_) / BB) ** 6
    Z = top(X_, Y_)
    P = np.stack([X_, Y_, Z], -1)
    n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    x_a, y_a, k_, w_, h_ = tx.r["billb" if v % 3 == 1 else "bill"]
    uv = np.stack([x_a + (X_ + BA) / (2 * BA) * w_ * k_, y_a + (BB - Y_) / (2 * BB) * h_ * k_], -1)
    grid(g, P, n, BILLM, uv)
    x_a, y_a, k_, w_, h_ = tx.r["stack"]
    for s in (-1, 1):  # длинные торцы
        u, t = np.meshgrid(x, np.linspace(0, 1, 4), indexing="ij")
        z0 = low(u)
        P = np.stack([u, np.full(u.shape, s * BB) + s * 0.0006 * np.sin(u * 190 + v) * t, z0 + (top(u, BB) - z0) * t], -1)
        grid(g, P, np.broadcast_to(np.array([0, s, 0.05]), P.shape), STACKM, np.stack([x_a + (u + BA) / (2 * BA) * w_ * k_, y_a + (1 - t) * h_ * k_], -1))
    for s in (-1, 1):  # короткие
        u, t = np.meshgrid(np.linspace(-BB, BB, 5), np.linspace(0, 1, 4), indexing="ij")
        e = np.full(u.shape, s * BA)
        z0 = low(e)
        P = np.stack([e + s * 0.0010 * t, u, z0 + (top(e, u) - z0) * t], -1)
        grid(g, P, np.broadcast_to(np.array([s, 0, 0.05]), P.shape), STACKM, np.stack([x_a + (u + BB) / (2 * BB) * w_ * 0.42 * k_, y_a + (1 - t) * h_ * k_], -1))
    # лента
    e = 0.0007
    h = float(top(np.array(x0), np.array(0.0))) + e
    x_a, y_a, k_, w_, h_ = tx.r["strap"]
    U = lambda a, b: (x_a + a * w_ * k_, y_a + b * h_ * k_)
    g.face([(x0 - w, -BB - e, h), (x0 + w, -BB - e, h), (x0 + w, BB + e, h), (x0 - w, BB + e, h)], STRAPM, [U(0, 1), U(1, 1), U(1, 0), U(0, 0)])
    for s in (-1, 1):
        q_ = [(x0 - w, s * (BB + e), float(low(x0))), (x0 + w, s * (BB + e), float(low(x0))), (x0 + w, s * (BB + e), h), (x0 - w, s * (BB + e), h)]
        g.face(q_ if s < 0 else q_[::-1], STRAPM, [U(0, 0.02), U(1, 0.02), U(1, 0.16), U(0, 0.16)] if s < 0 else [U(0, 0.16), U(1, 0.16), U(1, 0.02), U(0, 0.02)])
    _B[("b", v)] = g.done()
    return _B[("b", v)]


def loose(tx, v=0):
    """Одна купюра, выгнутая. Две стороны."""
    if ("l", v) in _B:
        return _B[("l", v)]
    g = Geo()
    nx, ny = 24, 4
    X_, Y_ = np.meshgrid(np.linspace(-BA, BA, nx + 1), np.linspace(-BB, BB, ny + 1), indexing="ij")
    a = (0.018, 0.026, 0.012)[v % 3]
    Z = a * (X_ / BA) ** 2 + 0.006 * np.sin(X_ / BA * 3.1 + v) + 0.004 * (Y_ / BB) * (X_ / BA)
    P = np.stack([X_ * 0.97, Y_, Z], -1)
    n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    for s, nm in ((1, "bill"), (-1, "billb")):
        x_a, y_a, k_, w_, h_ = tx.r[nm]
        u = (X_ + BA) / (2 * BA)
        uv = np.stack([x_a + (u if s > 0 else 1 - u) * w_ * k_, y_a + (BB - Y_) / (2 * BB) * h_ * k_], -1)
        grid(g, P + n * 0.0002 * s, n * s, BILLM, uv)
    _B[("l", v)] = g.done()
    return _B[("l", v)]


_P = {}


def places(name="kucha"):
    """Места пачек: их уронили как настоящие в эту же сумку (mesh/kucha.json)."""
    if name not in _P:
        _P[name] = np.array(json.load(open(os.path.join(HERE5, "mesh", name + ".json")) if not name.endswith(".json") else open(name)))
    return _P[name]


def pile(X, tx, M, open_=None, fit=None, name=os.environ.get("KUCHA", "kucha")):
    """Гора пачек. open_(x) 0..1 — насколько разошлась молния; fit(m, полуразмеры) — подвинуть пачку, чтобы она не проткнула кожу."""
    for i, m in enumerate(places(name)):
        m = m.copy()
        if m[2, 2] < 0:  # упала вниз лицом: та же коробка, но лицом вверх — у пачки нет дна, и снизу текст был бы зеркальным
            m = m @ T_(0, 0, BH) @ R_("x", 180)
        if open_ is not None:
            k = float(open_(m[0, 3]))
            q = 1 - k  # прижатая лежит ровнее
            if q > 0:
                m[1, 3] *= 1 - 0.75 * q
                m[:3, 2] = un(m[:3, 2] * (1 - q * 0.9) + np.array([0, 0, 1.0]) * np.sign(m[2, 2] or 1) * q * 0.9)
                m[:3, 0] = un(m[:3, 0] - m[:3, 2] * (m[:3, 0] @ m[:3, 2]))
                m[:3, 1] = np.cross(m[:3, 2], m[:3, 0])
            if fit is not None and float(open_(m[0, 3] + BA)) < 0.999:
                m = fit(m, BA, BB, BH)
                if m is None:
                    continue
        X.add(bundle(tx, i % 3), M @ m)
