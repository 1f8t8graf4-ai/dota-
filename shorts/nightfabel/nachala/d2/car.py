"""Салон машины: сумка с пачками на заднем сиденье, водитель со спины, педаль газа и спидометр."""
from base import *
import cast

# ------------------------------------------------------------ деньги
NW, NH = 300, 132


def note(c):
    """Стодолларовая купюра 300 x 132, лицом вверх."""
    R = rr(0, 0, NW, NH, 5)
    c.drawPath(R, pt(sh=lin(0, 0, NW, NH, ["eef6d8", "cfe3b4", "a9cb94"])))
    c.drawPath(rr(9, 9, NW - 18, NH - 18, 4), pt("4f8a5e", 1, 4))
    c.drawPath(rr(16, 16, NW - 32, NH - 32, 3), pt("4f8a5e", 0.55, 1.6))
    c.drawPath(ell(150, 66, 41, 49), pt("8fbd86"))
    c.drawPath(ell(150, 66, 41, 49), pt("3f7a52", 1, 3.5))
    with clip(c, ell(150, 66, 39, 47)):
        c.drawPath(curve([(112, 116), (124, 92), (150, 84), (176, 92), (188, 116)], True), pt("3f7a52"))
        c.drawPath(ell(150, 60, 18, 23), pt("dcecc6"))
        c.drawPath(curve([(130, 64), (128, 42), (150, 30), (172, 42), (170, 64), (164, 50), (136, 50)], True), pt("3f7a52"))
    f = SERIF(True)
    for x, y, a in ((26, 44, 0), (NW - 26, 44, 1), (26, NH - 20, 0), (NW - 26, NH - 20, 1)):
        text(c, "100", x, y, 31, f, pt("2f6a47"), a)
    c.drawCircle(78, 66, 15, pt("4f8a5e", 0.55))
    c.drawCircle(224, 66, 15, pt("d2a83c", 0.75))


def bundle(c, th=44, band="fff3dc", ink="b5302f", face=None):
    """Пачка: верхняя купюра и срез снизу. Верх 300 x 132, срез th."""
    c.drawPath(rr(6, 12, NW, NH + th, 8), pt("160a28", 0.40, blur=10))
    S = rr(0, NH - 8, NW, th + 8, 5)
    c.drawPath(S, pt(sh=lin(0, NH, 0, NH + th, ["b9d3a0", "7fae7c", "5a8d6a"])))
    for i in range(int(th / 5)):
        c.drawLine(4, NH + 3 + i * 5, NW - 4, NH + 3 + i * 5, pt("3f7a52", 0.55, 1.6, cap=False))
    im = cached("note", NW, NH, note, 2.0)
    c.save()
    c.scale(0.5, 0.5)
    c.drawImage(im, 0, 0, SAMP)
    c.restore()
    c.drawPath(poly([(NW * 0.62, 0), (NW, 0), (NW, NH), (NW * 0.50, NH)]), pt("1d4a4a", 0.16))
    c.drawRect(skia.Rect.MakeLTRB(118, -1, 182, NH + th), pt(band))
    c.drawRect(skia.Rect.MakeLTRB(118, NH, 182, NH + th), pt("d9b8a0", 0.55))
    c.drawRect(skia.Rect.MakeLTRB(126, -1, 130, NH + th), pt(ink))
    c.drawRect(skia.Rect.MakeLTRB(170, -1, 174, NH + th), pt(ink))
    c.drawLine(5, 3, NW - 5, 3, pt("fbffe8", 0.9, 3))
    if face:
        face(c)


def sticker(c, a, b, w=214, h=150):
    """Жёлтый листок с подписью от руки."""
    c.drawPath(poly([(8, 10), (w + 6, 14), (w + 2, h + 10), (12, h + 8)]), pt("160a28", 0.35, blur=7))
    P = poly([(0, 0), (w, 3), (w - 2, h - 26), (w - 28, h), (2, h - 2)])
    c.drawPath(P, pt(sh=lin(0, 0, 0, h, ["ffe98a", "ffd23c"])))
    c.drawPath(poly([(w - 2, h - 26), (w - 28, h), (w - 30, h - 30)]), pt("d99a1e"))
    if a:
        text(c, a, w / 2 - 2, 56, 52, HAND(), pt("3a1f4a"))
        text(c, b, w / 2 - 3, 111, 47, HAND(), pt("b3182c"))
    else:
        text(c, b, w / 2 - 3, 88, 54, HAND(), pt("b3182c"))


# ------------------------------------------------------------ сумка
def zipline(c, q, n):
    """Зубцы молнии вдоль линии."""
    q = np.asarray(q)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    c.drawPath(curve([tuple(p) for p in q]), pt("7a3f22", 1, 15))
    for i in range(n):
        s = d[-1] * (i + 0.5) / n
        x, y = float(np.interp(s, d, q[:, 0])), float(np.interp(s, d, q[:, 1]))
        x2, y2 = float(np.interp(s + 2, d, q[:, 0])), float(np.interp(s + 2, d, q[:, 1]))
        a = math.degrees(math.atan2(y2 - y, x2 - x))
        with at(c, x, y, 1, a):
            c.drawRect(skia.Rect.MakeXYWH(-4, -7, 8, 14), pt("ffd98a" if i % 2 else "e0a24a"))


def lips(o):
    """Края горловины: перед и зад. o(x) — на сколько раскрыта."""
    X = np.linspace(-372, 372, 41)
    base = -26 * (1 - (X / 372) ** 2)
    g = o(X) * np.sqrt(np.clip(1 - (X / 380) ** 2, 0, 1))
    return np.stack([X, base + 128 * g], 1), np.stack([X, base - 104 * g], 1)


BUND = [  # x, y, поворот, на каком месте в очереди, срез, размер
    (-352, -96, -12, 1, 40, 0.86), (-96, -140, 5, 0, 44, 0.86), (150, -110, 14, 2, 40, 0.86),
    (-300, -34, 8, 3, 46, 0.92), (60, -48, -9, 4, 46, 0.92),
]


def bag(c, f, z0, z1, m0, tag0, tag=("Вадим", "300 000 $"), gone=0, mid=None):
    """Кожаная сумка; (0, 0) — середина горловины. Молния z0…z1, пачки встают с m0, листок с подписью — tag0.
    gone — сколько пачек уже вылетело, mid — что нарисовать между пачками и передней стенкой."""
    k = io_(f, z0, z1)
    sx = mix(-372, 372, k)
    o = lambda X: np.clip((sx - X) / 260, 0, 1) ** 0.8 * mix(0.35, 1.0, k)
    A, B = lips(o)
    # тень на сиденье
    c.drawPath(ell(6, 566, 470, 60), pt("120824", 0.6, blur=22))
    # дальняя ручка
    c.drawPath(curve([(-186, -20), (-170, -120), (-90, -176), (0, -190), (90, -176), (170, -120), (186, -20)]), pt("3a1622", 1, 34))
    c.drawPath(curve([(-186, -20), (-170, -120), (-90, -176), (0, -190), (90, -176), (170, -120), (186, -20)]), pt("8a4a34", 1, 22))
    # дальняя стенка и нутро
    P = skia.Path()
    P.moveTo(-420, 60)
    for x, y in B:
        P.lineTo(float(x), float(y) - 10)
    P.lineTo(420, 60)
    P.close()
    c.drawPath(P, pt(sh=lin(0, -120, 0, 60, ["a8603c", "5c2a2c"])))
    In = poly([tuple(p) for p in np.vstack([A, B[::-1]])])
    c.drawPath(In, pt(sh=lin(0, -100, 0, 120, ["1c0a20", "3a1626"])))
    # пачки: видно только то, что выше переднего края
    if k > 0:
        V = skia.Path()
        V.moveTo(-372, -900)
        V.lineTo(372, -900)
        for x, y in A[::-1]:
            V.lineTo(float(x), float(y) + 6)
        V.close()
        c.save()
        c.clipPath(V, skia.ClipOp.kIntersect, True)
        for x, y, r, n, th, s in sorted(BUND, key=lambda v: v[1]):
            q = back(f, m0 + 2.2 * n, m0 + 2.2 * n + 11, 1.5)
            if q > 0 and n + 1 > gone:
                with at(c, x, y + 250 * (1 - q), s, r * mix(0.3, 1, min(1, q))):
                    bundle(c, th, ink=("b5302f", "2b4fb8")[n % 2])
        q = back(f, tag0, tag0 + 13, 1.6)
        if q > 0 and gone < 6:
            with at(c, -166, -92 + 300 * (1 - q), 1.10, mix(-14, -4, q)):
                bundle(c, 52, face=lambda c: c.drawPath(rr(0, 0, 1, 1), pt("000000", 0)))
                with at(c, 44, 4, 1, 3 + 5 * (1 - min(1, q))):
                    sticker(c, *tag)
        c.restore()
    if mid:
        mid(c)
    # передняя стенка
    F = skia.Path()
    F.moveTo(-372, 0)
    for x, y in A:
        F.lineTo(float(x), float(y))
    F.cubicTo(430, 40, 462, 170, 456, 320)
    F.cubicTo(452, 470, 420, 566, 340, 572)
    F.lineTo(-340, 572)
    F.cubicTo(-420, 566, -452, 470, -456, 320)
    F.cubicTo(-462, 170, -430, 40, -372, 0)
    F.close()
    sh = poly([(130, -200), (520, -200), (520, 620), (-40, 620)])
    obj(c, F, lin(-450, 60, 450, 520, ["d98a50", "b05e38", "7c3830"], [0, 0.5, 1]), sh, "3a0f30", 0.40, rim=[[(-452, 300), (-446, 180), (-420, 80)]], rc="ffe0a8", rw=9)
    c.save()
    c.clipPath(F, skia.ClipOp.kIntersect, True)
    c.drawPath(curve([(-470, 210), (0, 252), (470, 210)]), pt("5a2430", 0.7, 7))
    for i in range(46):  # строчка
        x = -440 + i * 20
        y = 236 + 20 * (1 - (x / 470) ** 2) * 1.0
        c.drawLine(x, y, x + 11, y, pt("ffd9a0", 0.75, 4))
    c.drawPath(curve([(-300, 140), (-250, 320), (-280, 560)]), pt("6a2c2e", 0.45, 8))
    c.drawPath(curve([(330, 120), (350, 330), (310, 560)]), pt("4a1a2c", 0.45, 8))
    for g in (-1, 1):  # ремни
        R = rr(g * 190 - 33, -60, 66, 700, 0)
        obj(c, R, lin(g * 190 - 33, 0, g * 190 + 33, 0, ["8a4432", "5e2830"]), rim=[[(g * 190 - 27, 40), (g * 190 - 27, 600)]], rc="ffc48a", rw=4, ra=0.6)
        for j in range(30):
            c.drawLine(g * 190 + 24, 30 + j * 20, g * 190 + 24, 41 + j * 20, pt("ffd9a0", 0.6, 3))
    c.restore()
    zipline(c, A, 62)
    if k < 1:
        zipline(c, np.array([p for p in B if p[0] >= sx - 30]) if sx < 330 else B[-3:], max(3, int(62 * (1 - k))))
    # бегунок
    if k < 1:
        y = float(np.interp(sx, A[:, 0], A[:, 1]))
        with at(c, sx, y, 1, 24 * sin(k * 9)):
            obj(c, rr(-15, -17, 30, 36, 8), lin(0, -17, 0, 18, ["ffe9b0", "c8862e"]), line="5a2c1a", lw=3)
            obj(c, rr(-9, 14, 18, 58, 8), lin(0, 14, 0, 72, ["ffe9b0", "c8862e"]), line="5a2c1a", lw=3)
    # ближняя ручка и кольца
    for w_, col in ((40, "2c1020"), (28, "9a5236"), (6, "ffcf96")):
        c.drawPath(curve([(-190 - (6 if w_ == 6 else 0), 150), (-176, 330), (-90, 436), (0, 456), (90, 436), (176, 330), (190, 150)]), pt(col, 0.75 if w_ == 6 else 1, w_ if w_ > 6 else 4))
    for g in (-1, 1):
        c.drawCircle(g * 190, 142, 27, pt("5a2c1a", 1, 17))
        c.drawCircle(g * 190, 142, 27, pt("f0b850", 1, 10))
        c.drawPath(curve([(g * 190 - 24, 132), (g * 190 - 8, 118), (g * 190 + 10, 118)]), pt("fff3c8", 1, 4))


# ------------------------------------------------------------ салон со стороны заднего сиденья
def quilt(c, R, a, b, st, ln, step=64):
    """Стёганая кожа ромбами в пути R."""
    c.drawPath(R, pt(sh=lin(0, R.getBounds().top(), 0, R.getBounds().bottom(), [a, b])))
    c.save()
    c.clipPath(R, skia.ClipOp.kIntersect, True)
    B = R.getBounds()
    n = int((B.width() + B.height()) / step) + 2
    for i in range(-n, n):
        x = B.left() + i * step
        for g in (-1, 1):
            q = [(x, B.top()), (x + g * B.height(), B.bottom())]
            c.drawLine(*q[0], *q[1], pt(ln, 0.65, 7))
            c.drawLine(q[0][0], q[0][1] - 4, q[1][0], q[1][1] - 4, pt(st, 0.40, 2.5))
    c.restore()


def seat(c, x, seed=0):
    """Переднее сиденье сзади: центр x, верх подголовника y = 520."""
    for g in (-1, 1):
        c.drawRect(skia.Rect.MakeLTRB(x + g * 44 - 7, 620, x + g * 44 + 7, 700), pt("aab4d8"))
    H_ = rr(x - 118, 520, 236, 128, 46)
    obj(c, H_, lin(x - 118, 520, x + 118, 648, ["5a4a86", "3a2f68", "241c4a"]), rim=[[(x - 96, 532), (x - 60, 526), (x + 60, 526)]], rc="ffcf8a", rw=6)
    B = curve([(x - 150, 690), (x - 60, 672), (x + 60, 672), (x + 150, 690), (x + 196, 760), (x + 206, 980), (x + 214, 1420), (x - 214, 1420), (x - 206, 980), (x - 196, 760)], True, 0.10)
    obj(c, B, lin(x - 210, 700, x + 210, 1300, ["57488a", "392e68", "1f1844"]), rim=[[(x - 200, 960), (x - 190, 770), (x - 146, 700), (x - 60, 682)]], rc="ffcf8a", rw=7)
    I = curve([(x - 112, 752), (x + 112, 752), (x + 132, 900), (x + 136, 1130), (x - 136, 1130), (x - 132, 900)], True, 0.08)
    quilt(c, I, "4a3d7e", "2c2356", "a294e0", "1a143a", 58)
    c.drawPath(I, pt("ffb48a", 0.35, 3))
    # карман с картой города
    c.drawPath(rr(x + 20, 1100, 92, 80, 4), pt("f6ead0"))
    c.drawPath(rr(x + 20, 1100, 92, 80, 4), pt("5a4a86", 0.4, 3))
    c.drawLine(x + 30, 1118, x + 100, 1130, pt("e0504a", 0.8, 5))
    P = rr(x - 150, 1160, 300, 190, 26)
    obj(c, P, lin(0, 1160, 0, 1350, ["4a3d7e", "2a2152"]), rim=[[(x - 130, 1168), (x + 130, 1168)]], rc="ffcf8a", rw=4, ra=0.5)


HAIR = {  # свет, середина, тень, пряди светлые, пряди тёмные
    "dark": ("70463e", "3f2636", "1c1228", "a86c50", "160d20"),
    "fair": ("f0c06a", "c8863f", "7a4636", "ffe3a2", "7a4636"),
    "grey": ("ffffff", "cfd2e6", "8f8cb8", "ffffff", "7f7ca8"),
}


def nape(c, hair="dark", rim="ffcf8a", rim2=None):
    """Голова со спины: x ±104, макушка y = 300, воротник до y = 676."""
    h0, h1, h2, l0, l1 = HAIR[hair]
    c.drawPath(curve([(-66, 650), (-60, 520), (60, 520), (66, 650)], True, 0.1), pt(sh=lin(-60, 0, 60, 0, ["f0b088", "a85c58"])))
    c.drawPath(curve([(-86, 660), (-70, 618), (0, 606), (70, 618), (86, 660), (0, 676)], True, 0.12), pt(sh=lin(-80, 0, 80, 0, ["fffaf0", "b8b4d8"])))
    for g in (-1, 1):
        c.drawPath(ell(g * 100, 456, 17, 30), pt("f0b088" if g < 0 else "a0505e"))
    Hd = curve([(-92, 490), (-104, 424), (-92, 352), (-44, 306), (22, 300), (80, 332), (104, 400), (98, 474), (76, 540), (30, 566), (-34, 566), (-74, 540)], True)
    c.drawPath(Hd, pt(sh=lin(-104, 310, 108, 520, [h0, h1, h2])))
    with clip(c, Hd):  # пряди расходятся от макушки
        for q, w, col, al in (
            ([(-4, 352), (-52, 352), (-88, 392), (-98, 452)], 13, l0, 0.75), ([(-2, 356), (-40, 378), (-66, 430), (-74, 500)], 11, l0, 0.55),
            ([(0, 358), (-20, 400), (-34, 460), (-38, 540)], 10, l0, 0.40), ([(4, 356), (12, 410), (10, 480), (6, 556)], 10, l1, 0.55),
            ([(8, 354), (44, 384), (58, 440), (58, 510)], 12, l1, 0.6), ([(8, 350), (56, 350), (88, 392), (96, 460)], 12, "7a5a9a", 0.35),
            ([(-6, 348), (-30, 322), (-62, 326)], 10, l0, 0.7), ([(6, 346), (34, 318), (66, 330)], 9, "5a4a86", 0.6)):
            c.drawPath(cast.lock(q, w, 0.3, 0.45), pt(col, al))
        c.drawPath(curve([(-90, 520), (-40, 540), (0, 546), (40, 540), (92, 520), (90, 600), (-90, 600)], True), pt("e8a27c", 0.30, blur=8))
    c.drawPath(cast.lock([(-98, 470), (-103, 416), (-86, 348), (-40, 306)], 8, 0.3, 0.4), pt(rim, 0.95))
    if rim2:
        c.drawPath(cast.lock([(94, 480), (104, 420), (84, 344), (40, 308)], 8, 0.3, 0.4), pt(rim2, 0.95))


def driver(c, f, turn=0.0):
    """Ты со спины: голова над подголовником, плечи в тёмном пиджаке."""
    x = 292
    y = 3 * sin(f * 0.09)
    J = curve([(x - 262, 900), (x - 250, 760), (x - 196, 672), (x - 84, 628), (x + 84, 628), (x + 196, 672), (x + 250, 760), (x + 262, 900)], k=0.13)
    J.close()
    obj(c, J, lin(x - 250, 640, x + 250, 880, ["34407e", "1f2858", "12183e"]), rim=[[(x - 250, 800), (x - 238, 740), (x - 190, 684), (x - 96, 640)]], rc="ffc27a", rw=8)
    with at(c, x + 5 * turn, y):
        nape(c)


def mirror(c, f, look, k=1.0):
    """Зеркало заднего вида: твои глаза смотрят назад."""
    c.save()
    c.translate(66, 0)
    c.drawPath(rr(520, 150, 40, 100, 8), pt("0a0a22"))
    M_ = rr(334, 218, 412, 150, 62)
    c.drawPath(M_, pt("05061a"))
    c.drawPath(M_, pt("6a76c8", 0.8, 5))
    I = rr(350, 232, 380, 122, 50)
    c.drawPath(I, pt(sh=lin(350, 232, 730, 354, ["e8b088", "c07a68", "6a3a5a"])))
    with clip(c, I):
        c.drawPath(curve([(330, 210), (750, 210), (740, 262), (640, 250), (540, 262), (440, 250), (340, 262)], True), pt("3a2030"))
        for g in (-1, 1):
            with at(c, 540 + g * 88, 312, 1.02):
                c.drawPath(ell(0, 0, 44, 24), pt("7a3a4a", 0.35, blur=5))
                E_ = curve([(-37, 4), (-20, -13), (4, -17), (26, -9), (37, 6), (12, 13), (-16, 12)], True)
                c.drawPath(E_, pt("fbeee2"))
                with clip(c, E_):
                    c.drawCircle(13 * look[0], -2 + 9 * look[1], 15, pt("4a6a6a"))
                    c.drawCircle(13 * look[0], -2 + 9 * look[1], 8, pt("150c20"))
                    c.drawCircle(13 * look[0] - 5, -7 + 9 * look[1], 3.6, pt("ffffff"))
                    c.drawRect(skia.Rect.MakeLTRB(-50, -30, 50, -9 + 4 * look[1]), pt("a0604e", 0.55))
                c.drawPath(cast.lock([(-39, 3), (-20, -14), (4, -18), (27, -10), (39, 6)], 9, 0.5, 0.6), pt("2a1626"))
                c.drawPath(cast.lock([(-46, -26 if g > 0 else -34), (-10, -42), (24, -40 if g > 0 else -38), (46, -34 if g > 0 else -26)], 15, 0.6, 0.5), pt("2c1828"))
        c.drawPath(poly([(530, 300), (552, 300), (562, 360), (520, 360)]), pt("8a4a58", 0.35))
        c.drawPath(poly([(380, 220), (450, 220), (400, 370), (330, 370)]), pt("ffffff", 0.16))
        c.drawPath(poly([(470, 220), (492, 220), (442, 370), (420, 370)]), pt("ffffff", 0.12))
    c.restore()


def cabin_back(c):
    """Лобовое стекло, приборная панель, проём между сиденьями."""
    c.drawRect(skia.Rect.MakeLTRB(-100, 800, W + 100, 1500), pt(sh=lin(0, 800, 0, 1500, ["15163e", "0d0e2c"])))
    P = curve([(-60, 838), (200, 800), (540, 786), (880, 800), (1140, 838), (1140, 1010), (-60, 1010)], True, 0.08)
    obj(c, P, lin(0, 790, 0, 1000, ["2c2c66", "14143a"]), rim=[[(-40, 834), (200, 806), (540, 792), (880, 806), (1120, 834)]], rc="8f8ae0", rw=5)
    # центральный блок: экран с картой и огоньки
    obj(c, rr(446, 838, 188, 200, 18), lin(0, 838, 0, 1038, ["1d1e4c", "0c0d2a"]), rim=[[(462, 846), (618, 846)]], rc="7a80d8", rw=4)
    c.drawPath(rr(462, 856, 156, 98, 8), pt(sh=lin(0, 856, 0, 954, ["1f8a8a", "125060"])))
    for q in ([(470, 930), (520, 900), (540, 870), (610, 862)], [(470, 880), (610, 930)]):
        c.drawPath(curve(q), pt("bff5e0", 0.7, 5))
    c.drawPath(curve([(478, 940), (530, 906), (560, 900), (596, 880)]), pt("ffb43c", 1, 7))
    c.drawCircle(596, 880, 8, pt("ff5a4a"))
    for i in range(5):
        c.drawCircle(476 + i * 32, 984, 8, pt(("ff8a4a", "ffd27a", "7ad0c8", "ffd27a", "ff8a4a")[i]))
    obj(c, curve([(470, 1040), (610, 1040), (640, 1420), (440, 1420)], True, 0.05), lin(0, 1040, 0, 1420, ["2a2a62", "12123a"]), rim=[[(478, 1050), (450, 1400)]], rc="7a80d8", rw=4)
    c.drawPath(rr(532, 1080, 16, 110, 8), pt("aab4d8"))
    obj(c, ell(540, 1078, 36, 38), rad(528, 1064, 50, ["6a5ab0", "1c1748"]), rim=[[(512, 1066), (524, 1048)]], rw=5)
    # руль за головой
    c.drawCircle(292, 852, 176, pt("0a0a24", 1, 36))
    c.drawCircle(292, 852, 176, pt("5a5cae", 0.55, 5))


def cabin(c, f, street, look, turn=0.0):
    """Весь салон без сумки. street — готовая размытая улица."""
    with at(c, -30 - 0.08 * f, -120, 1.05):
        cover(c, street)
    q = rnd(8)
    for i in range(46):  # капли на лобовом
        x, y, r = q.uniform(20, 1060), q.uniform(180, 790), q.uniform(3, 8)
        y = 180 + (y - 180 + (0.35 * f if i % 5 == 0 else 0)) % 610
        c.drawCircle(x, y, r, pt("cfe0ff", 0.30))
        c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.35, pt("ffffff", 0.75))
    # стойки и крыша
    O = skia.Path()
    O.addRect(skia.Rect.MakeLTRB(-200, -300, W + 200, 900))
    G = curve([(-40, 800), (60, 236), (150, 176), (540, 158), (930, 176), (1020, 236), (1120, 800), (540, 830)], True, 0.06)
    c.drawPath(skia.Op(O, G, skia.PathOp.kDifference_PathOp), pt(sh=lin(0, -200, 0, 800, ["080922", "15163e"])))
    c.drawPath(curve([(-40, 800), (60, 236), (150, 176), (540, 158), (930, 176), (1020, 236), (1120, 800)], k=0.06), pt("5a5cae", 0.7, 6))
    for x, w in ((86, 380), (614, 380)):
        obj(c, rr(x, 96, w, 96, 30), lin(0, 96, 0, 192, ["26265c", "12123a"]), rim=[[(x + 30, 104), (x + w - 30, 104)]], rc="6a6ec8", rw=4)
    cabin_back(c)
    mirror(c, f, look)
    driver(c, f, turn)
    seat(c, 292)
    seat(c, 800)


def bench(c):
    """Заднее сиденье, на котором стоит сумка."""
    B = curve([(-160, 1400), (200, 1330), (540, 1316), (880, 1330), (1240, 1400), (1240, 2260), (-160, 2260)], True, 0.08)
    quilt(c, B, "6a4a8e", "2c1f52", "c8a8f0", "20163f", 92)
    c.drawPath(curve([(-160, 1400), (200, 1330), (540, 1316), (880, 1330), (1240, 1400)], k=0.08), pt("ffcf9a", 0.75, 8))


# ------------------------------------------------------------ педаль и спидометр
def shoe(c):
    """Туфля сбоку, носок влево. (0, 0) — низ каблука, длина 590."""
    U = curve([(34, -214), (44, -120), (34, -46), (-120, -40), (-330, -34), (-520, -30), (-586, -52), (-578, -98), (-500, -136), (-392, -162), (-300, -206), (-232, -282), (-150, -300), (-60, -262)], True, 0.14)
    obj(c, U, lin(-560, -120, 40, -160, ["6a4a92", "2e2458", "171232"]), poly([(-600, -76), (-420, -84), (-200, -110), (80, -140), (80, 0), (-600, 0)]), "05041a", 0.45, rim=[[(-566, -96), (-498, -130), (-396, -156), (-310, -196)]], rc="ffb070", rw=8)
    c.drawPath(curve([(-452, -146), (-426, -92), (-436, -34)]), pt("0c0924", 0.9, 5))
    c.drawPath(curve([(-446, -146), (-420, -92), (-430, -34)]), pt("9a7ac8", 0.5, 2.5))
    c.drawPath(curve([(-190, -290), (-176, -200), (-110, -120), (-60, -42)]), pt("0c0924", 0.8, 5))
    for i in range(4):  # шнурки
        x, y = -352 + i * 40, -184 - i * 30
        c.drawLine(x, y, x + 60, y + 34, pt("0a0820", 1, 12))
        c.drawLine(x, y - 2, x + 60, y + 32, pt("8a72c0", 1, 6))
    c.drawPath(cast.lock([(-548, -92), (-500, -114), (-440, -126)], 12, 0.4, 0.4), pt("ffe9d0", 0.85))
    S = poly([(-596, -46), (-560, -34), (-200, -42), (-150, -46), (-150, 0), (40, 0), (48, -52), (-150, -58), (-560, -54)])
    c.drawPath(S, pt("0a0820"))
    c.drawPath(curve([(-592, -48), (-400, -46), (-150, -52), (44, -54)]), pt("c8925a", 0.9, 5))


def leg(c):
    P = poly([(-236, -296), (70, -196), (470, -1080), (90, -1180)])
    obj(c, P, lin(-200, -300, 260, -160, ["4a5aa8", "26306e", "141a46"]), poly([(-20, -240), (90, -190), (500, -1080), (330, -1130)]), "080a2c", 0.45, rim=[[(-226, -300), (96, -1170)]], rc="ffb070", rw=9)
    c.drawPath(curve([(-232, -300), (-80, -262), (66, -196)]), pt("0a0c30", 0.9, 9))
    c.drawPath(curve([(-150, -330), (-20, -620), (120, -860)]), pt("0a0c30", 0.35, 8))


def spring_(c, x, y0, y1, w=54, n=7):
    q = [(x + (w if i % 2 else -w), mix(y0, y1, i / n)) for i in range(n + 1)]
    c.drawPath(curve(q, k=0.12), pt("0a0a26", 1, 20))
    c.drawPath(curve(q, k=0.12), pt("9aa6e0", 1, 11))
    c.drawPath(curve([(a - 2, b - 3) for a, b in q], k=0.12), pt("eef2ff", 0.8, 3.5))


def gauge(c, v, r=404):
    """Спидометр: центр (0, 0). v — км/ч."""
    glow(c, 0, 0, r * 1.7, "ff5a3a", 0.30)
    c.drawCircle(0, 0, r + 30, pt(sh=lin(-r, -r, r, r, ["eef0ff", "7a80b8", "2a2c5c", "a8aee0"], [0, 0.35, 0.7, 1])))
    c.drawCircle(0, 0, r + 8, pt("0a0820"))
    c.drawCircle(0, 0, r, pt(sh=rad(0, -60, r * 1.1, ["3a2060", "1c1240", "0c0826"])))
    A = lambda s: math.radians(140 + 260 * s / 240)
    B = skia.Rect.MakeLTRB(-r + 34, -r + 34, r - 34, r - 34)
    p = pt("3a2a6a", 1, 26, cap=False)
    c.drawArc(B, 140, 260, False, p)
    g = pt(sh=skia.GradientShader.MakeSweep(0, 0, [C("ffd23c"), C("ff8a3a"), C("ff3a4a"), C("ffd23c")], [0.0, 0.10, 0.30, 0.39]), w=26, cap=False)
    p = pt("ff8a3a", 1, 26, cap=False)
    n = 40
    for i in range(n):  # дуга скорости: жёлтая → красная
        a, b = 240 * i / n, min(v, 240 * (i + 1) / n)
        if b <= a:
            break
        p.setColor(C(cmix("ffd84a", "ff3048", i / n)))
        c.drawArc(B, 140 + 260 * a / 240 - 0.3, 260 * (b - a) / 240 + 0.6, False, p)
    for s in range(0, 241, 10):
        a = A(s)
        r0 = r - (92 if s % 20 == 0 else 74)
        c.drawLine(r0 * cos(a), r0 * sin(a), (r - 56) * cos(a), (r - 56) * sin(a), pt("fff3e0" if s % 20 == 0 else "a89ad8", 1, 9 if s % 20 == 0 else 5, cap=False))
        if s % 40 == 0:
            text(c, str(s), (r - 142) * cos(a), (r - 142) * sin(a) + 20, 58, RUBIK(760), pt("ffffff" if s <= v + 6 else "b8acd8"))
    text(c, "км/ч", 0, 132, 44, RUBIK(600), pt("b8acd8"))
    a = math.degrees(A(v))
    with at(c, 0, 0, 1, a):
        c.drawPath(poly([(-70, -15), (r - 66, -4), (r - 66, 4), (-70, 15)]), pt("ff2a3a", 0.5, blur=14))
        c.drawPath(poly([(-70, -14), (r - 62, -3.5), (r - 62, 3.5), (-70, 14)]), pt(sh=lin(0, -14, 0, 14, ["ff9a7a", "ff2f3f", "b0122c"])))
    c.drawCircle(0, 0, 52, pt("0a0820"))
    c.drawCircle(0, 0, 44, pt(sh=lin(-44, -44, 44, 44, ["8a7ac8", "2a1f58", "171036"])))
    c.drawPath(curve([(-r * 0.72, -r * 0.50), (-r * 0.30, -r * 0.84), (r * 0.20, -r * 0.86)]), pt("ffffff", 0.10, 60))


def foot_room(c):
    """Ниша под приборами: панель, коврик."""
    c.drawRect(VIEW, pt(sh=lin(0, 0, 0, H, ["1a1144", "2a1a5a", "1a1244", "0d0a2a"], [0, 0.45, 0.72, 1])))
    # край панели над ногами
    P = curve([(-60, -60), (1140, -60), (1140, 960), (900, 1012), (540, 1030), (180, 1012), (-60, 960)], True, 0.08)
    obj(c, P, lin(0, 0, 0, 1060, ["241a56", "33246e", "1a1346"]), rim=[[(-40, 956), (180, 1004), (540, 1022), (900, 1004), (1120, 956)]], rc="ff9a6a", rw=7)
    for i in range(40):
        x = -10 + i * 28
        y = 988 - 46 * ((x - 540) / 600) ** 2 - 26
        c.drawLine(x, y, x + 15, y, pt("ffb48a", 0.6, 4))
    # коврик в полоску, сходится вдаль
    c.drawPath(poly([(-60, 1316), (1140, 1316), (1140, 1980), (-60, 1980)]), pt(sh=lin(0, 1316, 0, 1920, ["3d3284", "14103a"])))
    for i in range(-14, 26):
        c.drawPath(poly([(540 + (i - 6) * 58, 1316), (540 + (i - 6) * 58 + 26, 1316), (540 + (i - 6) * 104 + 46, 1980), (540 + (i - 6) * 104, 1980)]), pt("0c0a2c", 0.55))
    c.drawLine(-60, 1316, 1140, 1316, pt("8a78e0", 0.6, 5))


def gas(c, f, f0, press, hit):
    """Нога переносится на педаль и давит: стрелка взлетает."""
    k = io_(f, press, hit)
    v = 14 + 5 * sin(f * 0.5) * (1 - k) + 158 * back(f, hit - 5, hit + 11, 1.4) + 4 * sin(f * 1.7) * k
    s = max(0, 1 - (f - hit) / 12) if f >= hit else 0
    put(c, "footroom", W, H, foot_room, 0, 0, 1.0)
    for g, x in ((-1, -180), (1, 1260)):  # соседние приборы
        c.drawCircle(x, 560, 300, pt("6a70a8"))
        c.drawCircle(x, 560, 278, pt("130c34"))
        for i in range(20):
            a = math.radians(i * 18)
            c.drawLine(x + 214 * cos(a), 560 + 214 * sin(a), x + 246 * cos(a), 560 + 246 * sin(a), pt("d8cef8", 0.8, 6))
    with at(c, 540 + 7 * s * sin(f * 2.9), 540 + 7 * s * sin(f * 3.7), 1 + 0.03 * s):
        gauge(c, v)
    glow(c, 520, 1160, 620, "ff6a3a", 0.10 + 0.16 * k)
    hx, hy = 820, 1300  # пятка
    lift = 1 - io_(f, f0, press)
    plate = mix(31, 9, k)
    # пружина и плита педали
    a = math.radians(plate)
    spring_(c, hx - 420 * cos(a), hy - 420 * sin(a) + 22, 1322, 40, 5)
    with at(c, hx, hy + 14, 1, plate):
        c.translate(-60, -14)
        obj(c, rr(-548, -8, 440, 34, 10), lin(0, -8, 0, 26, ["c8cef4", "5a62a0"]), line="0a0a26", lw=4)
        for i in range(10):
            c.drawPath(rr(-536 + i * 42, -20, 26, 16, 4), pt("14122e"))
    with at(c, hx, hy + 14, 1, plate):  # петля педали
        c.translate(-60, -14)
        c.drawPath(poly([(-120, 6), (-40, 6), (-10, 26), (-120, 26)]), pt("5a62a0"))
    # нога
    with at(c, hx + 60 * lift, hy + 14 - 46 * lift, 1.0, plate + 12 * lift):
        with at(c, 0, 0, 1, -0.55 * (plate - 9) - 6 * lift):
            leg(c)
        shoe(c)


# ------------------------------------------------------------ человек со спины во весь рост
def stand(c, hair="dark", J=("3c4a94", "232c60", "121738"), rim="ffc27a", rim2="ff8a6a", pose="fold", f=0):
    """Рост 720, ступни в (0, 0). pose: fold — руки сложены на груди, call — машет вслед."""
    c.drawPath(ell(0, 2, 190, 20), pt("180820", 0.45, blur=8))
    for g in (-1, 1):  # туфли и брюки
        c.drawPath(curve([(g * 14, -30), (g * 20, -4), (g * 74, -2), (g * 82, -22), (g * 66, -40)], True), pt("0a0820"))
        P = curve([(g * 2, -330), (g * 92, -330), (g * 90, -180), (g * 74, -22), (g * 18, -22), (g * 12, -180)], True, 0.06)
        obj(c, P, lin(g * 10, 0, g * 90, 0, [J[1], J[2]] if g > 0 else [J[1], J[0]]))
        c.drawPath(curve([(g * 52, -300), (g * 50, -170), (g * 46, -40)]), pt(J[2], 0.6, 5))
    sw = 6 * sin(f * 0.35)
    if pose == "call":  # правая рука вверх, левая вдоль тела
        A = curve([(-104, -566), (-140, -520), (-160, -410), (-158, -330), (-122, -326), (-116, -410), (-92, -500)], True)
        obj(c, A, lin(-160, 0, -96, 0, [J[0], J[1]]), rim=[[(-142, -510), (-158, -410), (-155, -336)]], rc=rim, rw=5)
        c.drawPath(rr(-159, -336, 38, 14, 4), pt("fff4e6"))
        c.drawPath(curve([(-156, -324), (-162, -292), (-148, -262), (-128, -270), (-122, -324)], True), pt("eab088"))
        with at(c, 96, -548, 1, sw):
            A = curve([(-28, 26), (-20, -40), (34, -150), (44, -262), (84, -262), (84, -140), (44, 0), (14, 44)], True)
            obj(c, A, lin(-20, 0, 90, 0, [J[0], J[1], J[2]]), rim=[[(36, -160), (47, -256)]], rc=rim, rw=5)
            c.drawPath(rr(41, -278, 46, 18, 5), pt("fff4e6"))
            c.drawPath(curve([(46, -276), (42, -306), (50, -332), (76, -334), (88, -308), (84, -276)], True), pt("f4bd94"))
            for i, (a, l) in enumerate(((-13, 34), (-2, 42), (8, 40), (19, 30))):
                with at(c, 49 + i * 11.5, -324, 1, a):
                    c.drawPath(rr(-6, -l, 12, l + 14, 6), pt("f4bd94" if i < 3 else "d08a70"))
            with at(c, 48, -296, 1, -50):
                c.drawPath(rr(-6, -30, 12, 38, 6), pt("ffd0a8"))
    else:
        for g in (-1, 1):  # локти наружу, предплечья спереди
            A = curve([(g * 92, -572), (g * 128, -540), (g * 150, -462), (g * 160, -404), (g * 142, -376), (g * 96, -388), (g * 88, -470)], True, 0.15)
            obj(c, A, lin(-160, 0, 160, 0, [J[0], J[1], J[2]]), rim=[[(g * 130, -536), (g * 149, -462), (g * 158, -404)]], rc=rim if g < 0 else rim2, rw=4)
            c.drawPath(curve([(g * 108, -440), (g * 122, -420), (g * 146, -416)]), pt(J[2], 0.7, 4))
    T = curve([(-60, -606), (60, -606), (112, -574), (116, -500), (100, -410), (108, -312), (100, -300), (-100, -300), (-108, -312), (-100, -410), (-116, -500), (-112, -574)], True, 0.13)
    obj(c, T, lin(-116, 0, 116, 0, [J[0], J[1], J[2]]), poly([(30, -620), (140, -620), (140, -280), (54, -280)]), "05061c", 0.30)
    c.drawPath(curve([(0, -590), (2, -470), (0, -380)]), pt(J[2], 0.8, 4))
    c.drawPath(poly([(-3, -380), (4, -380), (8, -300), (-9, -300)]), pt("0a0820"))
    for g in (-1, 1):
        c.drawPath(curve([(g * 96, -420), (g * 60, -404), (g * 30, -410)]), pt(J[2], 0.55, 5))
    c.drawPath(cast.lock([(-44, -604), (-84, -592), (-116, -566)], 6, 0.3, 0.4), pt(rim, 0.95))
    c.drawPath(cast.lock([(44, -604), (84, -592), (116, -566)], 6, 0.3, 0.4), pt(rim2, 0.9))
    with at(c, 0, -596 - 0.42 * 650, 0.42):
        nape(c, hair, rim, rim2)
