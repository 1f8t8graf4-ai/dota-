"""Костюмы тем же приёмом, что лицо: переход света по груди, лацканы гранями со светлой кромкой, воротник, галстук, шея с одной тенью от подбородка.
Мерка тела — как в ../d9 (подбородок 0, вниз плюс, единица 0,92 см): силуэты те же, поэтому стулья, столы и камеры сцен подходят.
"""
import os

from risunok import *
from ruki10 import TKAN
from golovy10 import GOL, shades

MK = dict(  # w — плечи, W — талия, n — полуширина шеи, v — глубина выреза, lt — вылет лацкана
    shef=dict(w=1.19, W=19.6, n=7.3, v=29.0, lt=4.9),
    parizh=dict(w=1.03, W=15.0, n=5.5, v=27.0, lt=4.7),
    misha=dict(w=1.12, W=18.0, n=7.7, v=31.0, lt=5.0),
    vadim=dict(w=1.03, W=14.8, n=5.9, v=28.0, lt=4.9),
)


PLE = 1.1  # костюм чуть выше, чем в d9: шея короче


def siluet(m, P):
    """Силуэт пиджака. С какой стороны рука приходит отдельно (P["_ruk"]), там грудь уже: рукав висит рядом с телом, а не поверх бочки."""
    ty, b, w, W, ruk = P.get("ty", 62), P.get("puzo", 0) or 0, m["w"], m["W"], P.get("_ruk") or ()
    niz = 0.6 if P.get("nogi") else 3.0

    def bok(sd):  # от воротника вниз
        if b and sd in ruk:
            z = [(11.4, 6, 15.6, 6.9, 18.6, 8.7), (20.2, 9.9, 20.4, 12.2, 19.4, 15), (18.2, 18.5, 16.4, 21, 16.2, 25), (16.2, 32, 16.5 + b, 38, 16.6 + b, 46), (16.6 + b, 54, 16.7, 60, 16.0, ty + niz)]
        elif b:
            z = [(11.4, 6, 15.4, 6.8, 18.2, 8.7), (19.6, 9.8, 19.6, 12.4, 18.6, 16), (17.6, 20, 16.8, 23, 16.9, 26), (17.1, 32, 17.2 + b, 38, 17.2 + b, 46), (17.2 + b, 54, 16.6, 60, 15.6, ty + niz)]
        elif sd in ruk:
            t = min(W, 16.4)
            z = [(11.4, 6, 15.6, 6.9, 18.6, 8.7), (20.2, 9.9, 20.4, 12.2, 19.4, 15), (18.2, 18.5, 16.8, 21, 16.3, 25), (15.9, 29, t - 0.4, 32, t - 0.4, 38), (t - 0.4, 46, t + 0.2, ty - 8, t + 0.5, ty + niz)]
        else:
            z = [(11.4, 6, 15.6, 6.9, 18.6, 8.9), (20.6, 10.4, 20.8, 13.4, 20, 17), (18.8, 22, 17.6, 27, W, 34), (W, 40, W, ty - 6, W - 0.2, ty + niz)]
        return [tuple(v * w * sd if i % 2 == 0 else v for i, v in enumerate(q)) for q in z]

    R, L = bok(1), bok(-1)
    q = [(-6.4 * w, 4.6)] + L + [(-W * w * 0.5, ty + 3, 0, ty + 3.4), (W * w * 0.5, ty + 3, *R[-1][-2:])]
    t = [(6.4 * w, 4.6)] + R  # правый бок пройти снизу вверх
    for i in range(len(t) - 1, 0, -1):
        x0, y0 = t[i - 1][-2:]
        q.append((*t[i][2:4], *t[i][0:2], x0, y0))
    return path(q)


def bryuki(p, m, q, P):
    """Брюки темнее пиджака, под полой тень."""
    w, t, y = m["w"], P.get("ty", 62), P["nogi"]
    c = [mixc(q["base"], q["mid"], 0.7), q["shade"], mixc(q["shade"], q["deep"], 0.5)]
    for s in (1, -1):
        z = path([(s * 15.2 * w, t - 8), (s * 15.4 * w, t + 14, s * 13.4 * w, y - 14, s * 12.2 * w, y), (s * 2.4 * w, y), (s * 2.3 * w, y - 16, s * 0.9 * w, t + 20, 0, t + 11), (0, t - 8)])
        p.P(X(-15 * w, 0, *c) if s < 0 else X(0, 15 * w, c[1], c[2], q["deep"]), z)
        p.clip(z)
        p.T(q["edge"], 0.30, (s * 7.4 * w, t + 6), (s * 8 * w, t + 20, s * 7.4 * w, y - 10, s * 7.2 * w, y), a=0.34 if s < 0 else 0.16, t0=0.2)  # стрелка
        p.P(q["deep"], (s * 15 * w, t + 7), (s * 9 * w, t + 11), (s * 2 * w, t + 15), (s * 8 * w, t + 14.4), (s * 15.4 * w, t + 11.5), a=0.35)
        p.P(q["deep"], (-24 * w, t - 9), (24 * w, t - 9), (24 * w, t + 5.4), (0, t + 7.4), (-24 * w, t + 5.4), a=0.60, blur=0.5)
        p.c.restore()


def lackany(p, m, q, B, k=1.0):
    n, v, lt = m["n"] + 1.3, m["v"], m["lt"]
    for s in (1, -1):
        f = lambda *z: [tuple(s * a if i % 2 == 0 else a for i, a in enumerate(t)) for t in z]
        Z = f((n - 0.1, 3.0), (n + 2.4, 5.4, n + 3.9, 9.6), (n + 1.5, 12.0), (n + lt, 13.6), (n + lt - 1.6, 20.5, 4.2, v - 2.6), (0.5, v + 2.2), (2.6, v - 7.5, n - 1.0, 11.6), (n - 0.1, 3.0))
        z = path(Z)
        p.clip(B)
        p.c.save(), p.c.translate(0.45, 0.95)
        p.P(q["deep"], z, a=0.42, blur=0.5)
        p.pop(), p.c.restore()
        if s < 0:
            p.P(G(3, v + 2, q["hi"], mixc(q["hi"], q["base"], 0.6), q["base"], q["mid"], mixc(q["mid"], q["base"], 0.5)), z)
        else:
            p.P(G(3, v + 2, q["base"], q["mid"], mixc(q["mid"], q["shade"], 0.5), q["shade"], q["mid"]), z)
        # перелом воротника и лацкана
        p.L(q["deep"], 0.20, *f((n + 1.5, 12.0), (n - 0.6, 10.9)), a=0.75)
        p.P(q["deep"], *f((n + 1.5, 12.0), (n - 0.6, 10.9), (n - 0.5, 11.7), (n + 1.7, 12.7)), a=0.30)
        e = f((n + 2.0, 5.2), (n + 3.5, 8.0, n + 3.9, 9.6), (n + 1.5, 12.0), (n + lt, 13.6), (n + lt - 1.6, 20.5, 4.2, v - 2.6), (0.9, v + 1.6))
        p.L(q["edge"], 0.19, *e, a=0.85 if s < 0 else 0.42)


def vorotnik(p, m, q, o=0.0, down=0.0):
    """Воротник двумя гранями; o — расстёгнут."""
    n, sh = m["n"], q["sh"]
    for s in (1, -1):
        f = lambda *z: [tuple(s * a if i % 2 == 0 else a for i, a in enumerate(t)) for t in z]
        Z = f((n * 0.93, 1.4), (n + 1.7, 4.4), (n * 0.80 + 0.5 * o, 12.2 + o * 0.9 + down), (0.8 + 1.5 * o, 8.0 + o * 1.5 + down), (n * 0.80, 5.2 + down * 0.5))
        p.P(q["deep"], *[(a + 0.35, b + 0.7) for a, b in Z], a=0.35, blur=0.35)
        p.P(G(1.4, 12.5, sh[1], sh[0], sh[1]) if s < 0 else G(1.4, 12.5, mixc(sh[1], sh[2], 0.55), sh[1], sh[2]), *Z)
        p.P(sh[2], *f((n * 0.93, 1.4), (n * 0.80, 5.2 + down * 0.5), (0.8 + 1.5 * o, 8.0 + o * 1.5 + down), (n * 0.62, 5.0 + down * 0.4)), a=0.55)  # стойка в тени шеи
        p.L("ffffff" if s < 0 else sh[0], 0.15, *f((n + 1.6, 4.7), (n * 0.80 + 0.5 * o, 12.0 + o * 0.9 + down), (1.2 + 1.5 * o, 8.4 + o * 1.5 + down)), a=0.75 if s < 0 else 0.45)


def sheya(p, m, pal, y=7.6):
    n = m["n"]
    z = path([(-n, -7), (-n * 0.99, 0, -n * 1.10, 4.6), (-n * 0.9, 6.6), (0, y + 2.4), (n * 0.9, 6.6), (n * 1.10, 4.6), (n * 0.99, 0, n, -7)])
    p.P(X(-n, n, mixc(pal["shade"], pal["mid"], 0.75), pal["shade"], mixc(pal["shade"], pal["deep"], 0.45)), z)
    p.clip(z)
    p.P(mixc(pal["deep"], pal["shade"], 0.42), (-n - 2, -8), (n + 2, -8), (n + 2, 3.0), (n * 0.12, 6.4), (-n - 2, 1.7), a=0.86)  # тень от подбородка клином
    p.c.restore()


def galstuk(p, v, c, y=0.0, k=1.0, pol=None):
    """Галстук: c — (тёмный, основной, светлый); y — распущен вниз."""
    dk, md, hi = c
    b = path([(-1.5, 11.0 + y), (1.6, 11.1 + y), (3.5 * k, 18 + y, 2.9 * k, v - 3.4), (0.1, v + 0.9), (-2.8 * k, v - 3.4), (-3.2 * k, 18 + y, -1.5, 11.0 + y)])
    p.P(X(-3.4, 3.4, mixc(dk, md, 0.55), md, dk), b)
    p.clip(b)
    if pol:
        for i in range(-3, 14):
            p.L(pol, 0.42, (-5, 9.4 + y + i * 1.75), (5, 13.6 + y + i * 1.75), a=0.55)
    p.P(dk, (0.7, 8), (6, 8), (6, v + 3), (0.5, v + 3), a=0.50)
    p.P(dk, (-2, 11.0 + y), (2, 11.0 + y), (1.0, 13.4 + y), (-0.6, 12.6 + y), a=0.55)
    p.c.restore()
    u = path([(-2.7, 7.9 + y), (0, 6.9 + y), (2.6, 8.0 + y), (1.55, 11.3 + y), (-1.5, 11.2 + y)])
    p.P(G(7 + y, 11.4 + y, hi, md, dk), u)
    p.clip(u)
    if pol:
        for i in range(-1, 5):
            p.L(pol, 0.40, (-4, 8.8 + y + i * 1.5), (4, 5.6 + y + i * 1.5), a=0.45)
    p.P(dk, (0.7, 6), (4, 6), (4, 12 + y), (0.4, 12 + y), a=0.40)
    p.c.restore()
    p.L(mixc(hi, "ffffff", 0.35), 0.16, (-2.3, 7.9 + y), (0, 7.1 + y), (1.5, 7.7 + y), a=0.8)


def platok(p, x, y, c, k=0.9):
    """Платок в кармане: грани."""
    a, b, d = c
    p.tr(x, y, k)
    x = y = 0
    Z = [(-3.0, 0.7), (-2.4, -2.5), (-1.0, -0.7), (0.3, -3.0), (1.4, -0.7), (2.7, -2.0), (3.0, 0.1)]
    p.P(d, *[(x + u + 0.3, y + v + 0.5) for u, v in Z], a=0.5, blur=0.25)
    p.P(D(x - 3, y - 2, x + 3, y, a, b), *[(x + u, y + v) for u, v in Z])
    for (u, v), (s, t) in (((-2.4, -2.5), (-1.0, -0.7)), ((0.3, -3.0), (1.4, -0.7)), ((2.7, -2.0), (3.0, 0.1))):
        p.P(d, (x + u, y + v), (x + s, y + t), (x + s - 0.5, y + 0.4), (x + u + 0.25, y + 0.5), a=0.42)
    p.L(d, 0.16, (x - 3.4, y + 0.95), (x + 3.4, y + 0.25), a=0.9)
    p.pop()


W_ = lambda m: min(m["W"], 16.4)


def tulovo(p, who, P):
    """Пиджак: силуэт, грани, борт, складки. Возвращает силуэт."""
    m, q = MK[who], TKAN[who]
    w, ty, v = m["w"], P.get("ty", 62), m["v"]
    if P.get("nogi") and not P.get("_beg"):  # у бегущего ноги рисует beg10.py
        bryuki(p, m, q, P)
    B = siluet(m, P)
    p.P(X(-21 * w, 21 * w, q["hi"], q["base"], q["mid"], q["shade"], q["deep"]), B)
    p.clip(B)
    # свет по левому плечу и груди, тень правого бока — гранью
    p.P(D(-20 * w, 6, -8, 30, q["hi"], mixc(q["hi"], q["base"], 0.6)), (-30, 4), (-6, 4), (-8.5 * w, 9), (-15.5 * w, 13), (-14.4 * w, 24, -16.4 * w, 40), (-30, 44), a=0.38)
    p.P(X(8 * w, 21 * w, q["shade"], q["deep"]), (14.6 * w, 9), (13.0 * w, 20, 12.2 * w, 34), (13.2 * w, 46, 12.4 * w, ty + 5), (40, ty + 5), (40, 6), a=0.62)
    p.P(q["deep"], (3.0, v + 1), (9 * w, 20), (12.6 * w, 26), (8 * w, v + 9), (4.2, ty + 4), (0.4, ty + 4), (0.2, v + 2), a=0.20)
    if not P.get("nogi"):
        p.P(G(ty - 16, ty + 3, "00" + q["deep"], "a8" + q["deep"]), (-40, ty - 16), (40, ty - 16), (40, ty + 6), (-40, ty + 6))
    if ty > 54:  # клапаны карманов
        for s in (-1, 1):
            z = [(s * 6.4 * w, 46.0), (s * 15.4 * w, 44.6), (s * 15.7 * w, 47.8), (s * 6.7 * w, 49.2)]
            p.P(q["deep"], *[(a + 0.2, b + 0.7) for a, b in z], a=0.45, blur=0.3)
            p.P(q["base"] if s < 0 else mixc(q["mid"], q["shade"], 0.6), *z)
            p.L(q["edge"], 0.15, z[0], z[1], a=0.55 if s < 0 else 0.25)
    # складки от пуговицы и под лацканами: тёмный клин и светлая кромка
    for a, b, c_, d_, e in (((-1.8, v + 6.4), (-7, v + 6.0, -13.2 * w, v + 11.6), (-7.4, v + 8.2), (-1.8, v + 7.8), 0.5), ((-1.6, v + 8.2), (-4.8, v + 9.4, -9.4, v + 16), (-4.6, v + 11.0), (-1.4, v + 9.4), 0.4),
                            ((2.6, v + 6.6), (7, v + 6.6, 12.4 * w, v + 11.4), (7.2, v + 8.6), (2.6, v + 7.9), 0.5), ((-15.6 * w, 30), (-11, 31.4, -5.0, 33.4), (-11, 33.0), (-15.8 * w, 32.4), 0.35)):
        p.P(q["deep"], a, b, c_, d_, a=e)
        p.T(q["edge"], 0.17, a, b, a=0.42, t0=0.3, t1=0.1)
    # борт
    p.P(q["deep"], (-0.7, v + 1.4), (0.9, v + 1.4), (1.0, ty + 4), (-1.3, ty + 4), a=0.55)
    p.L(q["edge"], 0.17, (-0.75, v + 1.6), (-1.05, v + 10, -1.15, ty - 6), (-1.3, ty + 4), a=0.55)
    if P.get("nogi"):  # полы расходятся, видны брюки; низ пиджака — светлая кромка
        z = [(0.55, v + 16.4), (1.6, ty - 6, 5.2, ty + 2.2), (6.4, ty + 5), (-5.6, ty + 5), (-4.6, ty + 2.4), (-2.2, ty - 6, -0.75, v + 16.4)]
        p.P(G(v + 16, ty + 4, q["deep"], mixc(q["shade"], q["deep"], 0.55)), *z)
        p.L(q["edge"], 0.19, (-0.75, v + 16.4), (-2.2, ty - 6, -4.6, ty + 2.4), a=0.60)
        p.L(q["edge"], 0.16, (0.55, v + 16.4), (1.6, ty - 6, 5.2, ty + 2.2), a=0.30)
        p.L(q["edge"], 0.24, (-16.4 * w, ty + 0.4), (-W_(m) * w * 0.5, ty + 2.7, -4.6, ty + 2.9), a=0.42)
        p.L(q["edge"], 0.20, (16.4 * w, ty + 0.4), (W_(m) * w * 0.5, ty + 2.7, 5.2, ty + 2.9), a=0.20)
    p.c.restore()
    for y in (v + 6.6, v + 15.0):
        if y < ty:
            p.E(q["deep"], 1.05, y + 0.15, 0.95, a=0.7)
            p.E(D(0.3, y - 0.8, 1.8, y + 0.8, mixc(q["edge"], q["base"], 0.35), q["deep"]), 0.95, y, 0.78)
    return B


def kraya(p, B, sv, m, ruk=()):
    """Тёплая кромка слева и цветная справа по силуэту; где поверх ляжет рукав, края нет."""
    w = m["w"]
    for col, dx, a in ((sv["warm"], 0.34, 0.55), (sv["rim"], -0.36, 0.62)):
        z = skia.Path(B)
        z.offset(dx, 0.22)
        p.clip(B)
        p.c.clipPath(z, skia.ClipOp.kDifference, True)
        for sd in ruk:
            p.c.clipRect(skia.Rect.MakeLTRB(*sorted((sd * 14.8 * w, sd * 40))[:1], 0, *sorted((sd * 14.8 * w, sd * 40))[1:], 22), skia.ClipOp.kDifference, True)
        p.P(col, (-40, 0), (40, 0), (40, 200), (-40, 200), a=a)
        p.c.restore()


def odezhda(p, who, P, sv):
    m, q, pal = MK[who], TKAN[who], SKIN[who]
    n, v, sh = m["n"], m["v"], q["sh"]
    B = tulovo(p, who, P)
    kraya(p, B, sv, m, P.get("_ruk") or ())
    V = path([(-n - 1.2, 3.0), (-n + 0.4, 12, -2.4, v - 6), (-0.2, v + 1.4), (2.4, v - 6, n - 0.2, 12, n + 1.2, 3.0)])
    p.P(mixc(q["deep"], "05060c", 0.4), V)
    p.P(G(4, v, sh[2], sh[0], sh[1], sh[2]), (-n - 0.3, 3.4), (-n + 1.2, 12, -2.0, v - 7), (-0.2, v), (1.8, v - 7, n - 1.2, 12, n + 0.3, 3.4))
    p.P(sh[2], (0.4, 4), (n + 2, 3), (n - 1.2, 13, 1.8, v - 7), (-0.2, v), a=0.45)
    if who == "misha":  # рубашка нараспашку: грудь, цепь, медальон
        z = path([(-n - 0.2, 1), (-n * 0.72, 10, -0.4, 22.5), (n * 0.66, 10, n + 0.2, 1)])
        p.P(D(-7, 4, 6, 18, pal["base"], pal["mid"], pal["shade"]), z)
        p.clip(z)
        p.P(pal["shade"], (0.9, 0), (12, 0), (12, 24), (-0.3, 24), (0.4, 14), a=0.75)
        p.P(pal["deep"], (-12, -2), (12, -2), (12, 5.6), (0.8, 10.2), (-12, 5.0), a=0.80)
        p.T(pal["line"], 0.22, (-0.2, 12.0), (0.1, 16, -0.3, 20), a=0.55, t0=0.2, t1=0.2)
        for i in range(9):
            x, y = -2.6 + ((i * 37) % 50) / 10, 12.4 + ((i * 53) % 60) / 10
            p.T(pal["line"], 0.16, (x, y), (x + 0.4, y + 0.4, x + 0.2, y + 1.1), a=0.40)
        p.c.restore()
    sheya(p, m, pal)
    if who == "parizh":
        kv = path([(-4.7, 5.0), (-5.6, 10, -3.9, 15.2), (-2.4, 18.8, 0, 20.0), (2.5, 18.6, 3.9, 15.0), (5.6, 10, 4.7, 5.0), (0, 8.0)])
        p.P("0d1428", *[(-4.4, 6), (-5.0, 12, -3.4, 16.6), (0.4, 21.6), (4.6, 16.0), (6.0, 10, 5.0, 6)], a=0.4, blur=0.4)
        p.P(X(-5, 5, "3a5a94", "4a70b0", "2a447a", "16264a"), kv)
        p.clip(kv)
        for i in range(12):
            for j in range(5):
                p.E("e6d09a" if j < 3 else "a8986e", -4.4 + j * 2.2 + (i % 2) * 1.1, 5.4 + i * 1.3, 0.27)
        p.P("101c38", (1.2, 4), (3.4, 12, 0.6, 21), (8, 21), (8, 4), a=0.45)
        p.T("101c38", 0.30, (-1.6, 7.4), (-2.6, 11, -1.8, 14, -0.6, 18), a=0.8, t0=0.4, t1=0.1)
        p.T("9dbbe8", 0.18, (-3.9, 6.6), (-4.6, 11, -3.0, 15.6), a=0.7, t0=0.2, t1=0.2)
        p.c.restore()
        p.E("8a5a1e", 0, 11.0, 0.72), p.E(D(-0.5, 10.4, 0.5, 11.6, "ffe9a8", "d49a38"), 0, 10.95, 0.55)
    elif who == "shef":
        galstuk(p, v, ("36122a", "7c3456", "a85a7e"), pol="b98aa4")
    elif who == "vadim":
        lo = P.get("loose", 0.35)
        lo = 0.35 if lo is None else lo
        galstuk(p, v, ("5a1420", "b02a36", "d6514c"), y=lo * 3.2, k=1 + lo * 0.05)
    elif who == "misha":
        mz = P.get("sw", 0) or 0
        for c_, w_, a in (("5a3410", 1.05, 0.9), ("e2a63e", 0.72, 1), ("fff0b4", 0.20, 0.9)):
            p.L(c_, w_, (-n * 0.98, 5.4), (-n * 0.62 + mz * 0.5, 13, mz - 0.3, 16.2), (n * 0.60 + mz * 0.5, 13, n * 0.95, 5.4), a=a)
        p.tr(mz - 0.2, 18.0)
        p.E("3a1c10", 0.3, 0.5, 2.7, a=0.45, blur=0.4)
        p.E("6a4012", 0, 0, 2.65), p.E(D(-2, -2, 2, 2, "fff0b0", "e8b040", "a8701c"), 0, 0, 2.38)
        p.L("8a5a18", 0.20, [(1.75, 0)] and _krug(1.72))
        if os.environ.get("YAZ"):  # языковые версии: V — Voodoo
            p.L("4a2c0e", 0.62, (-0.95, -1.15), (0.0, 1.2), (0.95, -1.15))
        else:
            p.L("4a2c0e", 0.62, (-0.75, -1.1), (-0.75, 1.15), (0.75, 1.2, 0.95, -0.05, -0.6, 0.0), (0.75, -0.05, 0.7, -1.25, -0.75, -1.1))
        p.pop()
    lackany(p, m, q, B)
    if who == "misha":
        vorotnik(p, m, q, 2.1, 0.6)
    elif who == "parizh":
        vorotnik(p, m, q, 1.5, 0.0)
    else:
        vorotnik(p, m, q, 0.0 if who == "shef" else 0.5 + (P.get("loose") or 0), 0.0 if who == "shef" else (P.get("loose") or 0) * 1.2)
    if who == "shef" or who == "parizh" and not P.get("_ruk"):  # у босса карман закрыт рукавом
        platok(p, -n - 4.6 if who == "shef" else -n - 4.6, 22.2 if who == "shef" else 21.2, ("ffffff", "dfe3ee", "8a90a8") if who == "shef" else ("ffeebc", "dcbf72", "8a6a30"))
    if who == "vadim" and P.get("tag", 1) != 0:  # лента и пропуск
        for c_, w_ in (("12265e", 1.25), ("4a7af0", 0.80)):
            p.L(c_, w_, (-6.2, 5.6), (-6.8, 20, -8.6, 29)), p.L(c_, w_, (6, 5.6), (2, 22, -7.2, 29))
        p.tr(-8, 29, 1, 3.4)
        r = lambda x, y, w_, h_, k: skia.Path().addRoundRect(skia.Rect.MakeXYWH(x, y, w_, h_), k, k)
        p.P("0a1430", r(-3.2, 0.7, 7.2, 9.6, 0.6), a=0.5, blur=0.5)
        p.P(G(0, 9.6, "ffffff", "d8e2f4"), r(-3.6, 0, 7.2, 9.6, 0.6))
        p.P("2f62d8", r(-3.6, 0.6, 7.2, 1.7, 0.01)), p.P("a8bcec", r(-2.6, 3, 2.6, 3.4, 0.2)), p.E("33407c", -1.3, 4.2, 0.7), p.P("33407c", r(-2.3, 5.2, 2, 1.2, 0.4))
        for y in (3.4, 4.6, 5.8):
            p.P("6c7ab0", r(0.6, y, 2.4, 0.5, 0.1))
        p.P("d03a44", r(-2.6, 7.4, 5.4, 0.9, 0.2))
        p.pop()
    return B


def _krug(r):
    z = skia.Path()
    z.addCircle(0, 0, r)
    return z


# ------------------------------------------------------------------ параметры сцен ../d9 → мимика головы
SV = dict(warm="ffbf78", rim="f37259", k=1.0)
MOUTH = dict(line=(0, 0), smile=(0.8, 0), smirk=(0.12, 0.85), sad=(-0.7, 0), sick=(-0.55, 0), flat=(-0.1, 0))


def mimika(P):
    sm, sk = MOUTH.get(P.get("mouth") or "line", (0, 0))
    t = max(0.0, P.get("talk", 0) or 0)
    g = lambda k, d=0.0: float(P.get(k) if P.get(k) is not None else d)
    return dict(yaw=cl(0.11 * g("dx"), -0.30, 0.30), o=g("open", 0.42) / 0.42, gx=8.2 * g("look"), gy=8.2 * g("lookY"), by=cl(8.2 * g("by"), -9, 9), bi=cl(8.2 * g("bi"), -7, 7), bo=cl(8.2 * g("bo"), -6, 6), up=g("browUp"), fur=g("furrow"),
                mo=1.12 * (1 - math.exp(-1.15 * t)), sm=sm, sk=sk, z=1.0 if P.get("teeth") else 0.0, bare=P.get("bare"), shades=P.get("shades", 0), sw=g("sw"))


def chelovek(c, who, s, P):
    """Целый человек в мерке ../d9: c — холст, s — точек кадра в единице."""
    sv = P.get("_sv") or SV
    if who == "mochki":
        p = Pero(c, s / K)
        p.tr(0, 13.2), p.c.scale(1 / K, 1 / K), p.c.translate(0, -98)
        shades(p, Turn(0), 1.0)
        p.pop()
        return
    p = Pero(c, s)
    p.tr(0, -PLE)
    odezhda(p, who, P, sv)
    p.pop()
    c.save()
    c.translate(P.get("hx", 0) or 0, 2 + (P.get("nod", 0) or 0) * 0.9 + (P.get("hy", 0) or 0))
    c.rotate(math.degrees(P.get("tilt", 0) or 0))
    c.translate(0, -2)
    c.scale(1 / K, 1 / K)
    c.translate(0, -98)
    GOL[who](Pero(c, s / K), mimika(P), sv)
    c.restore()
