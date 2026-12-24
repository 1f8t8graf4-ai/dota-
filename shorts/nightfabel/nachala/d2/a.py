"""«Подпись»: договор — три участка — секундомер — банк."""
from base import *
import s1
import tower as T
from lands import land, tractor, beam, tank, cow, badge, house

Q = frames("a")
E = {n: tuple(x * FPS for x in v) if isinstance(v, tuple) else v * FPS for n, v in tl.beats("a").items()}
A1, A2, A3, A4 = Q["вот"], Q["я"], Q["а"], Q["конец"]  # участки, секундомер, банк, конец
HIT = E["hit"]  # печать касается бумаги
SW = 270 / 1080  # снимок трёх участков на договоре: доля от экрана


# ------------------------------------------------------------ печать без руки
def stampy(c, x, y, s, r=0.0):
    """Деревянная печать: подошва в (x, y)."""
    with at(c, x, y, s, r):
        obj(c, rr(-352, -46, 704, 60, 10), lin(0, -46, 0, 14, ["a62a3c", "5a1226"]), rim=[[(-340, -40), (340, -40)]], rc="ff9a9a", rw=4)
        obj(c, rr(-366, -128, 732, 88, 16), lin(-366, 0, 366, 0, ["d98a4a", "b0623a", "7a3a30"]), [rr(-366, -72, 732, 40, 0), rr(170, -128, 220, 90, 0)], "4a1230", 0.35, "4a1a22", 3, rim=[[(-348, -119), (348, -119)]], rc="ffe0b0", rw=6)
        P = curve([(-60, -122), (-54, -160), (-34, -190), (-30, -250), (-46, -320), (-74, -372), (-78, -430), (-44, -482), (0, -494), (44, -482), (78, -430), (74, -372), (46, -320), (30, -250), (34, -190), (54, -160), (60, -122)], k=0.15)
        P.close()
        obj(c, P, lin(-78, 0, 78, 0, ["f0a860", "c9743c", "8a4430"]), curve([(18, -500), (30, -420), (18, -330), (4, -250), (10, -170), (18, -110), (120, -110), (120, -500)], True), "4a1230", 0.38, "4a1a22", 3)
        c.drawPath(curve([(-46, -440), (-52, -410), (-46, -378)]), pt("fff0d0", 0.95, 12))
        c.drawPath(curve([(-20, -300), (-12, -240), (-18, -196)]), pt("fff0d0", 0.7, 7))
        for y0 in (-140, -322):
            c.drawPath(curve([(-56 if y0 > -200 else -44, y0), (0, y0 + 9), (56 if y0 > -200 else 44, y0)]), pt("4a1a22", 0.65, 5))


# ------------------------------------------------------------ три участка
ORDER = (1, 3, 2)  # поле, ферма, воинская часть
TILT = 24


def small(n, f):
    if n == 1:
        return dict(near=lambda c: tractor(c, 420 - (f - 60) * 1.5, 96, 0.86, f * 0.7))
    if n == 2:
        a = 2.72 + 0.34 * sin(f * 0.045)
        return dict(mid=lambda c: beam(c, 392, -420, a, 1500), near=lambda c: tank(c, 60, 108, 0.82, f, 0, roll=0))
    return dict(near=lambda c: (cow(c, -400, 52, 0.58, f * 0.8, 2, 1.0), cow(c, -130, 104, 0.92, f * 0.8, 0, 0.5 + 0.5 * sin(f * 0.05))))


def cuts(f):
    """Где границы полос: названный участок раздвигается."""
    K = [(A1, 640, 1280), (Q["поле"] - 3, 640, 1280), (Q["поле"] + 7, 940, 1440), (Q["ферма"] - 4, 940, 1440), (Q["ферма"] + 6, 440, 1330), (Q["старая"] - 4, 440, 1330), (Q["старая"] + 8, 380, 800), (Q["на"] - 6, 380, 800), (Q["на"] + 8, 640, 1280)]
    return path(K, f)


def lamp(f):
    """Яркость полос: 1 — горит, 0 — притушена."""
    w = [Q["поле"], Q["ферма"], Q["старая"], Q["на"]]
    r = []
    for i in range(3):
        off = io_(f, w[0] - 4, w[0] + 5)  # с первым названием остальные гаснут
        on = io_(f, w[i] - 4, w[i] + 5) * (1 - io_(f, w[i + 1] - 4, w[i + 1] + 5)) if i < 2 else io_(f, w[i] - 4, w[i] + 5)
        all_ = io_(f, w[3] - 6, w[3] + 6)
        r.append(max(1 - off, on, all_))
    return r


def strips(c, f, y1, y2, li=(1, 1, 1), pop=(1, 1, 1), extra=None):
    G = 90
    L = [(-80, -80), (y1 + TILT, y1 - TILT), (y2 - TILT, y2 + TILT), (H + 80, H + 80)]
    for i, n in enumerate(ORDER):
        (a, b), (d, e) = L[i], L[i + 1]
        P = poly([(-G, a), (W + G, b), (W + G, e), (-G, d)])
        top, bot = (0, y1, y2)[i], (y1, y2, H)[i]
        h = bot - top
        gy = top + h * 0.70 + (8, 0, 10)[i]
        if i == 2 and h > 800:
            gy = top + h * 0.42
        s = 0.90 + 0.10 * cl((h - 640) / 400)
        with clip(c, P):
            with at(c, W / 2, gy, s):
                land(c, n, f, 0, small(n, f))
            if li[i] < 1:
                c.drawPath(P, pt("150c33", 0.52 * (1 - li[i])))
        if i:
            c.drawLine(-40, a, W + 40, b, pt("fff6e4", 1, 20, cap=False))
        badge(c, i + 1, 120, (top if i else 0) + (146 if i else 176), 0.88 * pop[i], -4 + 3 * i, ("ffd23c", "ff9ac0", "7fd0ff")[i])


def hang(f):
    """Домик на крюке крана: спускается мимо участков и повисает."""
    y = path([(Q["на"] - 2, -420), (Q["ты"], 470), (Q["строить"], 1010), (Q["дом"] + 6, 1070), (A2 + 20, 1078)], f)[0]
    v = path([(Q["на"] - 2, -420), (Q["ты"], 470), (Q["строить"], 1010), (Q["дом"] + 6, 1070), (A2 + 20, 1078)], f - 4)[0]
    return y, 5.5 * sin((f - Q["на"]) * 0.10) * exp(-max(0, f - Q["строить"]) * 0.012) + (y - v) * 0.02


def crane(c, f):
    y, sw = hang(f)
    X = 770
    with at(c, X, -300, 1, sw * 0.35):
        L = y + 300 - 470
        c.drawLine(-9, -300, -9, L, pt("1a1036", 1, 9))
        c.drawLine(9, -300, 9, L, pt("4a4f7e", 1, 5))
        with at(c, 0, L, 1, sw):
            obj(c, rr(-34, -10, 68, 78, 14), lin(-34, 0, 34, 0, ["ffd23c", "e8902c"]), rr(6, -10, 40, 80, 0), "8a2a2a", 0.35, "1a1036", 5)
            c.drawPath(curve([(0, 68), (0, 96), (22, 116), (6, 142), (-22, 128)]), pt("1a1036", 1, 20))
            c.drawPath(curve([(0, 68), (0, 96), (22, 116), (6, 142), (-22, 128)]), pt("c9d2ee", 1, 10))
            for g in (-1, 1):
                c.drawLine(2, 128, g * 168, 316, pt("1a1036", 1, 9))
                c.drawLine(2, 128, g * 168, 316, pt("ffd23c", 1, 4))
            with at(c, 0, 470, 0.98):
                house(c)
    if f > Q["дом"] - 2:
        k = back(f, Q["дом"] - 2, Q["дом"] + 5, 2.4)
        with at(c, 288, 860, k, -8):
            outlined(c, "?", 0, 200, 620, pt(sh=lin(0, -230, 0, 200, ["ffe88a", "ffc21f"])), w=40, depth=20)


def plots(c, f):
    y1, y2 = cuts(f)
    li = lamp(f)
    pop = [1 + 0.16 * max(0, spring(f, Q[w] - 2, 0.7, 0.16)) for w in ("поле", "ферма", "старая")]
    z = 1 + 0.03 * io_(f, Q["на"], A2)
    with at(c, 540, 960, z):
        c.translate(-540, -960)
        strips(c, f, y1, y2, li, pop)
        if f > Q["на"] - 4:
            crane(c, f)


# ------------------------------------------------------------ договор
PX, PY, PR = 972.0, 1585.0, 5.0  # где на листе лежит снимок и как повёрнут


def photo(c, f, live):
    """Снимок участков, приколот к договору скрепкой. live — рисовать сцену целиком."""
    with at(c, PX, PY, SW, PR):
        c.translate(-540, -960)
        c.drawPath(rr(10, 40, 1160, 2000, 12), pt("3a1420", 0.45, blur=36))
        c.drawPath(rr(-52, -52, 1184, 2024, 10), pt("fffdf6"))
        with clip(c, VIEW):
            if live:
                plots(c, f)
            else:
                im = blurred("photo", lambda q: plots(q, A1), 0.01, 0.5)
                cover(c, im)
        c.save()
        c.translate(300, -40)
        c.scale(3.6, 3.6)
        k = curve([(-14, 46), (-14, -26), (0, -40), (14, -26), (14, 62), (0, 76), (-14 + 5, 66), (-9, 0), (0, -8), (8, 2), (8, 44)], k=0.14)
        c.drawPath(k, pt("3a1420", 0.4, 7, 3))
        c.drawPath(k, pt("7d8ab8", 1, 6))
        c.drawPath(k, pt("e8efff", 1, 2.4))
        c.restore()


def contract(c, f):
    g = cl(f / (HIT - 5))
    k = g * 0.93
    x, y = s1.nib(k)
    e = g * g * (2.2 - 1.2 * g)
    q = spring(f, HIT, 1.7, 0.26)
    # наезд на снимок: в конце он ровно во весь экран
    zz = in_(f, Q["смотри"] + 2, A1, 2.3)
    s0 = 0.99 + 0.05 * e + 0.02 * io_(f, HIT, A1)
    S = math.exp(mix(math.log(s0), math.log(1 / SW), zz))
    w = (S - s0) / (1 / SW - s0)
    w = w * (1 / SW) / S  # точка зрения едет так, что снимок не вылетает из кадра
    x0, y0 = 548 + 14 * e, 1130 - 10 * e
    cam = (mix(x0, PX, w) + 10 * q, mix(y0, PY, w) + 14 * q, S * (1 + 0.012 * q), mix(-5 + 2 * e, -PR, io_(zz)) + 0.9 * q)
    c.save()
    c.translate(W / 2, mix(860, 960, w))
    c.rotate(cam[3])
    c.scale(cam[2], cam[2])
    c.translate(-cam[0], -cam[1])
    c.drawRect(skia.Rect.MakeLTRB(-900, 1500, 2600, 3200), pt("22101c"))
    s1.base(c)
    s1.tab(c)
    s1.ink(c, k if f < HIT - 5 else 0.93)
    if f >= HIT:
        s1.fired(c)
    photo(c, max(f, A1) if zz > 0.25 else A1, zz > 0.25)
    # рука с пером уходит, как только роспись закончена
    o = in_(f, HIT - 7, HIT + 3, 1.8)
    if o < 1:
        X, Y = (x, y) if f < HIT - 5 else s1.nib(0.93)
        hand(c, "pen", X + 1250 * o, Y + 330 * o, 0.60, -3 + 3 * sin(f * 1.1) * (1 - o) + 16 * o, shadow=(36 + 50 * o, 46 + 60 * o, 20, 0.38))
    # печать падает сама и уходит вверх
    dn, up = in_(f, HIT - 9, HIT, 2.4), io_(f, HIT + 5, HIT + 17)
    if dn > 0 and up < 1:
        h = (1 - dn) + up
        c.drawPath(ell(480 + 120 * h, 1214 + 160 * h, 380 + 90 * h, 84 + 40 * h), pt("2a0a1c", 0.42 * (1 - 0.7 * h), blur=10 + 40 * h))
        stampy(c, 480 + 60 * h, 1216 - 1500 * h, 1.0 + 0.34 * h, -8 + 9 * h)
    c.restore()


# ------------------------------------------------------------ секундомер
def watch(c, f, x, y, s=1.0, r=0.0):
    """Секундомер на три секунды; стрелка и дуга уходят от трёх к нулю."""
    t0, t1 = E["watch"][1:]
    k = k01(f, t0, t1)
    n = 3 - min(2, int(k * 3 - 1e-6)) if k < 1 else 0
    with at(c, x, y, s, r):
        c.drawPath(ell(24, 40, 442), pt("0c0628", 0.5, blur=26))
        for a in (0, 42):
            with at(c, 0, 0, 1, a):
                p = 14 * k01(f, t0 - 6, t0 - 2) * (1 - k01(f, t0 - 1, t0 + 4)) if a == 0 else 0
                obj(c, rr(-34, -500 + p, 68, 90, 8), lin(-34, 0, 34, 0, ["f4f0ff", "8f97c4"]), line="1a1036", lw=6)
                obj(c, rr(-62, -560 + p, 124, 74, 18), lin(-62, 0, 62, 0, ["ffffff", "b9c0e4", "6a72a8"]), rr(16, -560 + p, 60, 80, 0), "2a1a5a", 0.3, "1a1036", 6)
        R = ell(0, 0, 430)
        obj(c, R, lin(-430, -430, 430, 430, ["ffffff", "c3c9ea", "6f78b4", "4a5190"]), line="1a1036", lw=8)
        c.drawPath(ell(0, 0, 372), pt("1a1036", 1, 12))
        D = ell(0, 0, 370)
        c.drawPath(D, pt(sh=rad(-90, -120, 620, ["fffdf4", "f6e8d6", "dcc4c4"], [0, 0.6, 1])))
        with clip(c, D):
            c.drawPath(poly([(60, -400), (420, -400), (420, 420), (-180, 420)]), pt("6a3a7a", 0.10))
        for i in range(60):
            a = 2 * pi * i / 60
            big = i % 20 == 0
            r0 = 316 if big else 338 if i % 5 == 0 else 348
            c.drawLine(r0 * sin(a), -r0 * cos(a), 362 * sin(a), -362 * cos(a), pt("24305c", 1, 14 if big else 5, cap=False))
        # сколько осталось
        col = "2fa58c" if k < 1 / 3 else "f59a2c" if k < 2 / 3 else "e5333c"
        p = skia.Path()
        B = skia.Rect.MakeLTRB(-276, -276, 276, 276)
        c.drawPath(ell(0, 0, 276), pt("e2cfc8", 1, 46))
        if k < 1:
            p.addArc(B, -90 + 360 * k, 360 * (1 - k))
            c.drawPath(p, pt(col, 1, 46, cap=False))
        j = max(0, spring(f, t0 + (3 - n) * (t1 - t0) / 3, 0.9, 0.22)) if f >= t0 else 0
        with at(c, 0, 0, 1 + 0.12 * j):
            text(c, str(n), 0, 128, 360, RUBIK(900), pt("24305c"))
        a = 2 * pi * k
        c.drawLine(-60 * sin(a), 60 * cos(a), 330 * sin(a), -330 * cos(a), pt("1a1036", 0.25, 24, 6))
        c.drawPath(poly([(330 * sin(a), -330 * cos(a)), (-60 * sin(a) - 13 * cos(a), 60 * cos(a) - 13 * sin(a)), (-60 * sin(a) + 13 * cos(a), 60 * cos(a) + 13 * sin(a))]), pt("e5333c"))
        c.drawPath(ell(330 * sin(a), -330 * cos(a), 9), pt("e5333c"))
        c.drawPath(ell(0, 0, 27), pt("1a1036"))
        c.drawPath(ell(-5, -6, 11), pt("8f97c4"))
        c.drawPath(curve([(-340, -90), (-300, -190), (-210, -290), (-96, -342)]), pt("ffffff", 0.85, 20))


def clock(c, f):
    im = blurred("strips", lambda q: plots(q, A2 + 4), 16)
    cover(c, im)
    c.drawRect(VIEW, pt("150c33", 0.46))
    k = back(f, A2 - 4, A2 + 9, 1.3)
    s = 1 + 0.04 * io_(f, A2 + 9, A3)
    watch(c, f, 540, mix(-700, 760, k), 0.98 * s, -7 * (1 - k01(f, A2, A2 + 12)))


def count(c, f):
    if f < A2 - 4:
        return plots(c, f)
    a = k01(f, A2 - 4, A2 + 4)
    if a < 1:
        plots(c, f)
        c.saveLayerAlpha(None, int(255 * a))
        cover(c, blurred("strips", lambda q: plots(q, A2 + 4), 16))
        c.drawRect(VIEW, pt("150c33", 0.46))
        c.restore()
        k = back(f, A2 - 4, A2 + 9, 1.3)
        watch(c, f, 540, mix(-700, 760, k), 0.98, -7 * (1 - k01(f, A2, A2 + 12)))
    else:
        clock(c, f)


# ------------------------------------------------------------ банк
CAM = [
    (A3 - 6, T.LVL["cal"] - 70, 1.17), (Q["и2"] - 2, T.LVL["cal"] - 40, 1.24), (Q["отдел"], -330, 2.32), (Q["тебе2"] - 3, -326, 2.40),
    (Q["девять"], -1312, 1.29), (Q["и3"] + 4, -1326, 1.29), (Q["полмиллиона"] + 4, -1545, 1.17), (Q["евро"] + 8, -1556, 1.15), (A4, -1700, 0.86),
]


def bank(c, f):
    T.bank(
        c, f, path(CAM, f),
        weeks=23 * k01(f, *E["weeks"]),
        up=1.4 * k01(f, *E["up"]),
        cards=1.2 * k01(f, *E["cards"]),
        flip=io_(f, *E["flip"]),
        k29=io_(f, *E["n29"]),
        k500=io_(f, *E["n500"]),
    )


S_ = [(0, A1, contract), (A1, A2 - 4, plots), (A2 - 4, A3 - 6, count), (A3 - 6, A3 + 4, lambda c, f: whip(c, f, A3 - 6, A3 + 4, count, bank)), (A3 + 4, 9999, bank)]


def scene(c, f):
    next(fn for a, b, fn in S_ if a <= f < b)(c, f)


# (от, до, сколько кадра открыт затвор, подкадров)
BLUR = [(HIT - 9, HIT + 1, 0.45, 14), (HIT + 5, HIT + 17, 0.4, 10), (A1 - 16, A1 + 1, 0.42, 12), (A2 - 4, A2 + 6, 0.42, 12), (A3 - 6, A3 + 5, 0.45, 24)]
