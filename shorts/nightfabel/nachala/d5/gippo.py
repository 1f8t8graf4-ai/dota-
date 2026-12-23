"""Бегемоты на экране презентации: рисунок skia. Единицы экрана: 840 × 950."""
from lib import *
import kit

SW_, SH_ = 840.0, 950.0
DARK = "3a1c4c"
KINDS = dict(he=("8fb4f0", "6286d4", "4560a8", "c4dcff"), she=("ffa4c8", "e8749f", "b04c84", "ffd4e4"), baby=("d2b0f8", "a884e4", "7a5cb8", "f0dcff"))


def heart(x, y, s):
    p = skia.Path()
    p.moveTo(x, y + 0.9 * s)
    p.cubicTo(x - 1.5 * s, y - 0.1 * s, x - 0.95 * s, y - 1.05 * s, x, y - 0.35 * s)
    p.cubicTo(x + 0.95 * s, y - 1.05 * s, x + 1.5 * s, y - 0.1 * s, x, y + 0.9 * s)
    p.close()
    return p


def inked(c, p, fill, w=7.0):
    c.drawPath(p, pt(DARK, 1, w * 2))
    c.drawPath(p, pt(fill) if isinstance(fill, str) else fill)


def hippo(c, kind, x, y, s, f=1, sq=0.0, look=(0.0, 0.0), blink=0.0, kiss=0.0):
    """Бегемот сидит, морда вправо (f = −1 — влево). (x, y) — где сидит, s — размер, sq — сжатие, kiss — губы трубочкой."""
    lt, md, dk, hi = KINDS[kind]
    c.save()
    c.translate(x, y)
    c.scale(f * s * (1 + 0.5 * sq), s * (1 - sq))
    G = lambda y0, y1: pt(sh=lin(0, y0, 0, y1, [lt, md]))
    c.drawPath(kit.curve([(-122, -58), (-150, -84), (-170, -70), (-160, -52)]), pt(DARK, 1, 24, cap=1)), c.drawPath(kit.curve([(-122, -58), (-150, -84), (-170, -70), (-160, -52)]), pt(md, 1, 11, cap=1))
    for dx in (-78, 52):  # задние ноги
        inked(c, rr(dx - 34, -58, 68, 62, 26), pt(dk))
    inked(c, ell(-8, -110, 132, 104), G(-215, -10))  # туловище
    c.drawPath(ell(14, -72, 82, 58), pt(hi, 0.55))
    if kind == "he":  # галстук
        inked(c, poly([(58, -128), (84, -122), (92, -60), (72, -38), (56, -62)]), pt("e2384c"), 5)
    for dx in (-52, 74):  # передние ноги
        inked(c, rr(dx - 33, -52, 66, 60, 26), G(-52, 8))
        for i in range(3):
            c.drawPath(ell(dx - 17 + i * 17, 2, 6.5, 5), pt("fff2e0", 0.9))
    for ex, ey in ((22, -262), (92, -272)):  # уши
        inked(c, ell(ex, ey, 22, 24), pt(md))
        c.drawPath(ell(ex + 2, ey + 3, 11, 13), pt("ffc0c8", 0.9))
    inked(c, ell(62, -202, 84, 72), G(-275, -130))  # голова
    m = kit.curve([(66, -226), (118, -244), (168, -226), (184 + 10 * kiss, -184), (168, -140), (112, -122), (58, -138), (44, -184)], True)
    inked(c, m, G(-245, -120))
    c.drawPath(ell(118, -200, 52, 26), pt(hi, 0.5))
    for nx in (112, 154):  # ноздри
        c.drawPath(ell(nx, -219, 8.5, 11), pt(DARK))
    if kiss > 0.3:
        inked(c, ell(190 + 8 * kiss, -168, 13, 11), pt("ff7a94"), 5)
    else:
        c.drawPath(kit.curve([(66, -160), (104, -143), (146, -148), (174, -172)]), pt(DARK, 1, 8, cap=1))
        for i, tx_ in enumerate((92, 134)):
            inked(c, rr(tx_, -150 + 2 * i, 17, 20, 5), pt("fffaf0"), 4)
    c.drawPath(ell(60, -166, 19, 12), pt("ff6a8c", 0.55))
    for i, ex in enumerate((52, 96)):  # глаза
        ey = -242 - 2 * i
        inked(c, ell(ex, ey, 19, 22), pt("ffffff"), 5)
        if blink < 0.9:
            c.drawPath(ell(ex + 5 + look[0] * 7, ey + 4 + look[1] * 8, 10, 12), pt("2a1238"))
            c.drawPath(ell(ex + 8 + look[0] * 7, ey - 1 + look[1] * 8, 4, 4.5), pt("ffffff"))
        h = 14 + 30 * blink
        c.save()
        c.clipPath(ell(ex, ey, 20, 23), skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeXYWH(ex - 24, ey - 24, 48, h), pt(md))
        c.drawRect(skia.Rect.MakeXYWH(ex - 24, ey - 26 + h, 48, 4.5), pt(DARK))
        c.restore()
        if kind != "he":
            for q in (-12, 0, 12):
                c.drawLine(ex + q, ey - 19 + abs(q) * 0.3, ex + q * 1.5, ey - 33 + abs(q) * 0.5, pt(DARK, 1, 4.5, cap=1))
    if kind == "she":  # бант
        for d in (-1, 1):
            inked(c, kit.curve([(30, -290), (30 + d * 40, -318), (30 + d * 46, -276)], True), pt("ff3f66"), 5)
        inked(c, ell(30, -292, 11, 11), pt("ff7a94"), 5)
    if kind == "baby":  # хохолок и соска
        c.drawPath(kit.curve([(56, -272), (50, -300), (66, -312), (72, -298)]), pt(DARK, 1, 9, cap=1))
        inked(c, ell(180, -178, 20, 20), pt("ffd23c"), 5), inked(c, ell(196, -178, 12, 12), pt("fff6d8"), 5)
    c.restore()


def love(c, t, T2, T3):
    """Двое сходятся; T2 — вышли, T3 — появился третий."""
    c.drawRect(skia.Rect.MakeWH(SW_, SH_), pt(sh=rad(420, 470, 640, ["ff9ac4", "f0588f", "b02c6c"], [0, 0.6, 1])))
    for i in range(12):  # лучи
        a = i * pi / 6 + t * 0.35
        c.drawPath(poly([(420, 520), (420 + 900 * cos(a), 520 + 900 * sin(a)), (420 + 900 * cos(a + 0.26), 520 + 900 * sin(a + 0.26))]), pt("ffffff", 0.12))
    q = rnd(9)
    for i in range(26):  # сердечки летят вверх
        x, v, s, o = q.uniform(30, 810), q.uniform(110, 250), q.uniform(16, 46), q.uniform(0, 1100)
        y = 1010 - (o + v * (t - T2) * 1.0) % 1100
        c.drawPath(heart(x + 16 * sin(t * 2.4 + i), y, s), pt(("ffffff", "ffd0e0", "ff2f62")[i % 3], 0.85))
    c.drawPath(ell(420, 905, 560, 120), pt("7c1c58", 0.55))
    n = t - T2
    k = 1 - (1 - cl(n / 0.42)) ** 2.4
    hug = io_(t, T2 + 0.95, T2 + 1.25)
    bob = 0.05 * sin(n * 11) * (1 - hug)
    z = t - T3
    for f, kind in ((1, "he"), (-1, "she")):
        x = 420 - f * (mix(620, 214, k) - 46 * hug - (0 if z < 0 else 0) + (74 * io_(z, 0, 0.18) if z > 0 else 0))
        hippo(c, kind, x, 862 + 6 * f, 1.32, f, bob * f + 0.10 * hug * sin(n * 26) * (z < 0), look=(0.6, 0.0 if z < 0 else 1.0), blink=0.0 if z > 0 else hug * 0.9, kiss=hug * (z < 0))
    if T2 + 1.15 < t < T3 + 0.10:  # облако сердец
        a = io_(t, T2 + 1.15, T2 + 1.40) * (1 - io_(t, T3 - 0.02, T3 + 0.10))
        for i in range(15):
            b = i * 2 * pi / 15 + t * 2.0
            r = 150 + 34 * sin(t * 17 + i * 2.1)
            p = heart(420 + r * 1.25 * cos(b), 640 + r * sin(b), (70 + 22 * sin(t * 13 + i)) * a)
            c.drawPath(p, pt("b01848", 1, 9)), c.drawPath(p, pt(("ff3f6e", "ff86a8", "ffffff")[i % 3]))
        c.drawPath(ell(420, 640, 190 * a, 150 * a), pt("ffd4e2"))
        for i in range(5):
            b = i * 2 * pi / 5 - t * 3
            c.drawPath(kit.star(420 + 96 * cos(b), 640 + 76 * sin(b), 36 * a, 5, 1, 0.45), pt("ffd23c"))
    if z > 0:  # третий
        k = back(t, T3, T3 + 0.26, 2.2)
        for i in range(14):
            b = i * 2 * pi / 14
            r = 120 + 300 * (1 - (1 - cl(z / 0.45)) ** 2)
            c.drawPath(heart(420 + r * cos(b), 660 + r * 0.8 * sin(b), 30 * (1 - cl(z / 0.55))), pt("ffffff"))
        hippo(c, "baby", 398, 880 - 90 * abs(sin(min(z, 0.52) * 6.0)) * exp(-z * 2.0), 0.90 * k, 1, 0.12 * sin(z * 22) * exp(-z * 5), look=(0.2, -0.2))
        if z > 0.12:
            g = back(t, T3 + 0.12, T3 + 0.34, 2.4)
            c.save()
            c.translate(420, 208)
            c.rotate(-5 + 2 * sin(t * 9)), c.scale(g, g)
            for p in (pt(DARK, 1, 42), pt("ffe14a")):
                if p.getStrokeWidth() > 0:
                    p.setStyle(skia.Paint.kStrokeAndFill_Style), p.setStrokeJoin(skia.Paint.kRound_Join)
                lab(c, "+", -86, 6, 150, BLACK(), p), lab(c, "1", 72, 0, 178, BLACK(), p)
            c.restore()


def glitch(c, fn, t, T1, d=0.24):
    """Картинку рвёт полосами."""
    u = (t - T1) / d
    if not 0 <= u < 1:
        return fn(c)
    n, q = 12, rnd(int(t * 30) + 5)
    a = 1 - abs(2 * u - 1)
    for i in range(n):
        y = SH_ * i / n
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(0, y, SW_, SH_ / n + 1))
        c.translate(q.uniform(-1, 1) * 190 * a, 0)
        fn(c)
        c.restore()
        if q.random() < 0.55 * a:
            c.drawRect(skia.Rect.MakeXYWH(q.uniform(-100, 500), y + q.uniform(0, 50), q.uniform(180, 700), q.uniform(10, 40)), pt(("4af0ff", "ff3f8c", "ffffff")[i % 3], 0.8))
