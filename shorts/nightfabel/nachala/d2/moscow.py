"""Вечерняя Москва: высотка, проспект в перспективе, машина сзади, Кремль и Москва-Сити вдали."""
from base import *
import s4


def vysotka(c, seed=3, night=0.0):
    """Сталинская высотка: низ (0, 0), ширина 980, верх со звездой −1560."""
    q = rnd(seed)
    LT, MD, DK = ("ffe2a0", "f2b064", "a8604e") if night else ("ffdca8", "f2a87c", "a8587e")
    T_ = [(470, 0, -400), (340, 0, -620), (196, 0, -960), (150, -960, -1085), (106, -1085, -1190), (62, -1190, -1275)]
    for n, (w, y0, y1) in enumerate(T_):
        R = skia.Rect.MakeLTRB(-w, y1, w, y0)
        c.drawRect(R, pt(sh=lin(-w, 0, w, 0, [LT, MD, DK])))
        with clip(c, R, False):
            # окна рядами
            sx, sy = 26, 38
            nx = int((2 * w - 16) // sx)
            x0 = -nx * sx / 2
            y = y1 + 26
            while y < y0 - 20:
                for i in range(nx):
                    r = q.random()
                    if n < 2 and abs(x0 + i * sx + 13) < T_[n + 1][0] - 4:
                        continue
                    c.drawRect(skia.Rect.MakeXYWH(x0 + i * sx + 7, y, 12, 22), pt("fff6c8" if r < (0.30 if night else 0.42) else ("6a3a4e" if night else "7a4a86") if r < 0.9 else "ffbf6a"))
                y += sy
            for i in range(nx + 1):
                c.drawRect(skia.Rect.MakeXYWH(x0 + i * sx - 2, y1, 4, y0 - y1), pt("fff2d8", 0.42))
            c.drawPath(poly([(w * 0.30, y1), (w, y1), (w, y0), (w * 0.30, y0)]), pt("2a1050" if night else "5a1c66", 0.46 if night else 0.34))
            if night:  # прожекторы снизу: каждый ярус светлее у карниза, темнее к верху
                c.drawRect(R, pt(sh=lin(0, y1, 0, y0, [C("2a1458", 0.62), C("2a1458", 0.10), C("fff0b0", 0.20)])))
        c.drawRect(skia.Rect.MakeLTRB(-w - 9, y1 - 6, w + 9, y1 + 14), pt(sh=lin(-w, 0, w, 0, ["fff0d2", "ffc59a", "b8668a"])))
        c.drawRect(skia.Rect.MakeLTRB(-w - 3, y1 + 14, w + 3, y1 + 20), pt("6a2c6a", 0.5))
        for g in (-1, 1):  # башенки по углам
            for x in ((w - 14,) if n > 1 else (w - 14, w - 92)):
                h = (74, 80, 92, 62, 46, 30)[n]
                X = g * x
                c.drawPath(poly([(X - 13, y1 - 6), (X - 10, y1 - h * 0.55), (X, y1 - h), (X + 10, y1 - h * 0.55), (X + 13, y1 - 6)]), pt("ffd9a8" if g < 0 else "b8668a"))
    c.drawPath(poly([(-40, -1275), (-22, -1330), (-7, -1470), (0, -1520), (7, -1470), (22, -1330), (40, -1275)]), pt(sh=lin(-40, 0, 40, 0, ["fff0cc", "f0a87c", "9a5078"])))
    c.drawPath(ell(0, -1310, 26, 26), pt("ffe9b8"))
    c.drawCircle(0, -1310, 18, pt("7a4a86"))
    glow(c, 0, -1540, 130, "ff6a4a", 0.6)
    lands.star5(c, 0, -1540, 46, "ff3a3a")
    lands.star5(c, -5, -1545, 22, "ffb08a")
    # портал
    c.drawPath(rr(-86, -196, 172, 196, 0), pt("ffe6be"))
    for i in range(4):
        c.drawRect(skia.Rect.MakeXYWH(-76 + i * 44, -170, 20, 170), pt("ffcf9a" if i < 2 else "c87a8a"))
    c.drawPath(poly([(-100, -196), (0, -246), (100, -196)]), pt("ffd9a8"))
    c.drawPath(rr(-26, -120, 52, 120, 24), pt("ffe27a"))


SHOPS = ("КАФЕ", "АПТЕКА", "КИНО", "КНИГИ", "ЦВЕТЫ", "БАР")


def facade(c, k, night=False):
    """Дом на проспекте анфас, 1000 x 760; низ y = 760."""
    a, b, tr = ((("4a4596", "6a4a92", "8d86d6"), ("3b3f8c", "5c3f8a", "7f86d8"), ("564a94", "7a4a8a", "a08ad0")) if night else (("ffc98a", "d98a6a", "fff0d2"), ("f29a86", "b85a78", "ffe0c8"), ("f6d6b0", "c08a92", "fffaf0")))[k % 3]
    c.drawRect(skia.Rect.MakeWH(1000, 760), pt(sh=lin(0, 0, 0, 760, [a, b])))
    q = rnd(40 + k)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 1000, 34), pt(tr))
    for i in range(50):
        c.drawRect(skia.Rect.MakeXYWH(i * 20, 34, 10, 12), pt(tr))
    c.drawRect(skia.Rect.MakeXYWH(0, 46, 1000, 10), pt("4a1c4a", 0.35))
    for i in range(10):  # окна
        x = 26 + i * 97
        for j in range(5):
            y = 82 + j * 92
            on = q.random() < (0.42 if night else 0.5)
            c.drawRect(skia.Rect.MakeXYWH(x - 7, y - 9, 74, 76), pt(tr))
            c.drawRect(skia.Rect.MakeXYWH(x, y, 60, 62), pt("ffd56a" if on else "1f2260" if night else "4a3a7e"))
            c.drawRect(skia.Rect.MakeXYWH(x + 27, y, 6, 62), pt(tr))
            c.drawRect(skia.Rect.MakeXYWH(x, y + 22, 60, 5), pt(tr))
            c.drawRect(skia.Rect.MakeXYWH(x - 10, y + 64, 80, 9), pt("5a2450", 0.35))
        if k % 3 == 0 and i % 2 == 0:
            c.drawRect(skia.Rect.MakeXYWH(x + 70, 64, 18, 480), pt(tr))
            c.drawRect(skia.Rect.MakeXYWH(x + 82, 64, 6, 480), pt("7a3458", 0.35))
    c.drawRect(skia.Rect.MakeXYWH(0, 546, 1000, 22), pt(tr))
    c.drawRect(skia.Rect.MakeXYWH(0, 568, 1000, 192), pt(cmix(b, "3a1a4a", 0.35)))
    for i in range(3):  # витрины
        x = 24 + i * 326
        col = ("ff4f5e", "2fb0a0", "ff9a2c", "7a5af0", "ff5aa8", "3a8af0")[(i + 2 * k) % 6]
        c.drawPath(rr(x, 636, 300, 124, 6), pt("ffeab0"))
        for m in range(4):
            c.drawRect(skia.Rect.MakeXYWH(x + 72 * m + 2, 636, 7, 124), pt("6a3050"))
        c.drawPath(rr(x, 584, 300, 56, 8), pt(col))
        text(c, SHOPS[(i + 2 * k) % 6], x + 150, 627, 42, RUBIK(850), pt("ffffff"), 0.5, 0.05)


def homo(c, P):
    """Матрица: единичный квадрат 1000 x 760 -> четыре точки экрана (лв, пв, пн, лн)."""
    A = np.float32([(0, 0), (1000, 0), (1000, 760), (0, 760)])
    M = cv2.getPerspectiveTransform(A, np.float32(P))
    return skia.Matrix.MakeAll(*[float(x) for x in M.flatten()])


class Eye:
    """Простая камера вдоль улицы: x вправо, y вверх, z вперёд, метры."""

    def __init__(self, x=0.0, y=2.0, z=0.0, F=1250.0, hy=930.0, cx=540.0):
        self.x, self.y, self.z, self.F, self.hy, self.cx = x, y, z, F, hy, cx

    def __call__(self, X, Y, Z):
        d = max(0.4, Z - self.z)
        return self.cx + self.F * (X - self.x) / d, self.hy + self.F * (self.y - Y) / d

    def s(self, Z):
        return self.F / max(0.4, Z - self.z)


def coupe(c, x, y, s, glow_=1.0, f=0):
    """Купе сзади: колёса на y, ширина 420."""
    with at(c, x, y, s):
        c.drawPath(ell(0, 2, 236, 20), pt("0a0420", 0.6))
        for g in (-1, 1):
            c.drawPath(rr(g * 158 - 34, -74, 68, 78, 14), pt("0d0a20"))
        B = curve([(-206, -46), (-214, -110), (-196, -168), (-150, -186), (150, -186), (196, -168), (214, -110), (206, -46), (150, -34), (-150, -34)], True, 0.12)
        K = curve([(-156, -180), (-124, -262), (-86, -292), (86, -292), (124, -262), (156, -180)], k=0.12)
        K.close()
        obj(c, K, lin(0, -292, 0, -180, ["5a6ab8", "242a66"]), line="0d0a28", lw=5, rim=[[(-88, -286), (88, -286)]], rc="ffd0a0", rw=7)
        W_ = curve([(-122, -188), (-98, -250), (-74, -270), (74, -270), (98, -250), (122, -188)], k=0.1)
        W_.close()
        c.drawPath(W_, pt(sh=lin(-100, -270, 100, -188, ["ff9a7a", "8a4a8e", "2a2258"])))
        with clip(c, W_):
            c.drawPath(curve([(-70, -186), (-66, -216), (-50, -232), (-30, -232), (-14, -216), (-10, -186)]), pt("14102e"))
            c.drawPath(ell(-40, -238, 15, 19), pt("14102e"))
            c.drawPath(poly([(20, -280), (56, -280), (10, -180), (-26, -180)]), pt("ffe6d0", 0.35))
        obj(c, B, lin(0, -186, 0, -34, ["4a5ab0", "28306e", "141842"]), [poly([(-230, -78), (230, -78), (230, -20), (-230, -20)])], "0a0628", 0.45, "0d0a28", 5, rim=[[(-186, -164), (-148, -180), (148, -180), (186, -164)]], rc="ffd0a0", rw=6)
        for g in (-1, 1):
            c.drawPath(rr(g * 150 - 52, -146, 104, 34, 12), pt("5a0f24"))
            c.drawPath(rr(g * 150 - 46, -141, 92, 24, 9), pt("ff3a3a"))
            c.drawPath(rr(g * 150 - 38, -137, 60, 8, 4), pt("ffd0b0"))
            glow(c, g * 150, -128, 120, "ff3a3a", 0.75 * glow_)
            c.drawPath(ell(g * 120, -40, 17, 9), pt("aab4e0"))
            c.drawPath(ell(g * 120, -40, 10, 5), pt("0a0620"))
        c.drawPath(rr(-62, -108, 124, 34, 5), pt("f4f6ff"))
        text(c, "М290КС 77", 0, -83, 23, RUBIK(700), pt("1a1a3a"))


def avenue_sky(c, night=False):
    SK_ = ["060a2c", "0f1650", "232374", "4c2f86", "8a3f86", "d8627a"] if night else ["2c1a66", "6a2f8e", "c84a86", "ff7a5e", "ffc07a", "ffe6a8"]
    c.drawRect(skia.Rect.MakeLTRB(-200, -1600, 1280, 1100), pt(sh=lin(0, -1500, 0, 930, SK_, [0, 0.32, 0.56, 0.76, 0.92, 1])))
    q = rnd(9)
    for _ in range(150 if night else 60):
        c.drawCircle(q.uniform(-100, 1180), q.uniform(-1500, 260 if night else -700), q.uniform(1.4, 3.4), pt("ffeccc", q.uniform(0.3, 0.9)))
    for i in range(24):
        x, y, w = q.uniform(-200, 1000), q.uniform(-900, 700), q.uniform(160, 460)
        col = cmix("5a4aa8", "b8609a", cl((y + 900) / 1600)) if night else cmix("ff9ab0", "fff0b8", cl((y + 900) / 1600))
        for a, b, k in ((0, 0, 1), (w * 0.2, -15, 0.55), (w * 0.1, 15, 0.7)):
            c.drawPath(rr(x + a, y + b, w * k, 16, 8), pt(col, 0.30 if night else 0.45))
    if night:  # луна слева от шпиля
        for r, a in ((150, 0.10), (104, 0.14)):
            c.drawCircle(214, 60, r, pt("cfe0ff", a))
        c.drawCircle(214, 60, 62, pt(sh=lin(160, 0, 270, 120, ["ffffff", "c8d6ff"])))
        for x, y, r in ((196, 44, 13), (236, 74, 9), (206, 88, 7)):
            c.drawCircle(x, y, r, pt("a9b9ee", 0.75))
    for r, a in ((420, 0.16), (300, 0.22), (200, 0.34)):
        c.drawCircle(540, 800, r, pt("ffb07a" if night else "fff0b0", a * (0.55 if night else 1)))


def avenue(c, f, up, z, car, banner=1.0, night=True, man=None, cx=1.9, lit=1.0):
    """Проспект. up 0…1 — камера поднимается, z — сколько проехали, car — где машина (м), man(c, e) — кто стоит на дороге."""
    nk = "n" if night else "d"
    e = Eye(0.0, mix(2.6, 15.0, up), z, 1180.0, mix(930, 1290, up))
    with at(c, 0, e.hy - 930):
        im = cached("avsky" + nk, 1480, 2700, lambda q: (q.translate(200, 1600), avenue_sky(q, night)), 0.5)
        c.save()
        c.translate(-200, -1600)
        c.scale(2, 2)
        c.drawImage(im, 0, 0, SAMP)
        c.restore()
    # высотка в конце улицы
    x, y = e(0, 0, 210)
    s = e.s(210) * 0.092
    with at(c, x, y, s):
        glow(c, 0, -760, 1100, "ffd08a", 0.35)
        put(c, "vys" + nk, 1040, 1680, lambda q: (q.translate(520, 1640), vysotka(q, 3, night)), -520, -1640, 1.0)
    # земля
    c.drawRect(skia.Rect.MakeLTRB(-10, e.hy, W + 10, H + 10), pt(sh=lin(0, e.hy, 0, H, ["b8587e", "5a3488", "2a2468", "12143e"] if night else ["ffb07a", "b04a80", "4a2a72", "241a52"], [0, 0.16, 0.5, 1])))
    with clip(c, skia.Rect.MakeLTRB(0, e.hy, W, H)):  # отражение высотки и заката
        c.save()
        c.translate(x, y)
        c.scale(s * 1.02, -s * 0.8)
        c.saveLayerAlpha(None, 110)
        put(c, "vys" + nk, 1040, 1680, lambda q: (q.translate(520, 1640), vysotka(q, 3, night)), -520, -1640, 1.0)
        c.restore()
        c.restore()
        c.drawPath(poly([(540 - 34, e.hy), (540 + 34, e.hy), (540 + 270, H), (540 - 270, H)]), pt("ffd890", 0.10 if night else 0.20))
    # дома: дальние раньше
    L = 26.0
    n0 = int(z // L)
    for n in range(n0 + 7, n0 - 2, -1):
        z0, z1 = n * L + 0.8, (n + 1) * L - 0.8
        z0 = max(z0, z + 0.9)
        if z1 <= z0:
            continue
        for g in (-1, 1):
            k = (n * 2 + (g > 0)) % 3
            h = 21.0 + 3.0 * ((n * 7 + (g > 0) * 3) % 4)
            X = g * 14.5
            f0 = (z0 - (n * L + 0.8)) / (L - 1.6)
            P = [e(X, h, z1), e(X, h, z0), e(X, 0, z0), e(X, 0, z1)]
            if g < 0:
                P = [P[1], P[0], P[3], P[2]]
            im = cached(f"fac{k}{nk}", 1000, 760, lambda q: facade(q, k, night), 1.0)
            c.save()
            c.concat(homo(c, P))
            src = skia.Rect.MakeLTRB(0, 0, 1000 * (1 - f0), 760) if g > 0 else skia.Rect.MakeLTRB(1000 * f0, 0, 1000, 760)
            c.drawImageRect(im, src, skia.Rect.MakeWH(1000, 760), SAMP)
            fg = cl((n * L - z) / 170)
            c.drawRect(skia.Rect.MakeWH(1000, 760), pt("a04a86" if night else "ff9a7a", 0.62 * fg))
            c.drawRect(skia.Rect.MakeWH(1000, 760), pt("0c0a34" if night else "2a1050", (0.10 if g < 0 else 0.34) * (1 - fg)))
            c.restore()
            # тротуар и отражение витрин
            A = [e(X, 0, z1), e(X, 0, z0), e(X - g * 3.2, 0, z0), e(X - g * 3.2, 0, z1)]
            c.drawPath(poly(A), pt(cmix("35307a", "a04a86", fg * 0.8) if night else cmix("5a3a7e", "ff9a7a", fg * 0.8)))
            B = [e(X - g * 3.2, 0, z1), e(X - g * 3.2, 0, z0), e(X - g * 3.2, -0.28, z0), e(X - g * 3.2, -0.28, z1)]
            c.drawPath(poly(B), pt("c8a0e8" if night else "ffd0a0", 0.7))
            if night:  # свет витрин на мокром тротуаре
                D = [e(X - g * 0.1, 0, z1), e(X - g * 0.1, 0, z0), e(X - g * 2.6, 0, z0), e(X - g * 2.6, 0, z1)]
                c.drawPath(poly(D), pt("ffcf7a", 0.26 * (1 - fg)))
    # разметка
    for i in range(40):
        zz = 5.0 * i + 5.0 * math.floor(z / 5.0)
        if zz + 2.4 > z + 1.2:
            a, b = max(zz, z + 1.0), zz + 2.4
            for X in (-3.7, 3.7):
                c.drawPath(poly([e(X - 0.1, 0, a), e(X + 0.1, 0, a), e(X + 0.1, 0, b), e(X - 0.1, 0, b)]), pt("ffe9d0", 0.85))
    for g in (-0.18, 0.18):
        c.drawPath(poly([e(g - 0.07, 0, z + 1), e(g + 0.07, 0, z + 1), e(g + 0.07, 0, z + 200), e(g - 0.07, 0, z + 200)]), pt("ffe9d0", 0.9))
    # фонари
    for i in range(12, -1, -1):
        zz = 16.0 * i + 16.0 * math.floor(z / 16.0) + 9
        if zz < z + 3:
            continue
        for g in (-1, 1):
            x0, y0 = e(g * 11.6, 0, zz)
            s_ = e.s(zz)
            x1, y1 = e(g * 11.6, 9.0, zz)
            c.drawLine(x0, y0, x1, y1, pt("2a1a4e", 1, max(1.5, 0.17 * s_)))
            c.drawPath(curve([(x1, y1 + 0.6 * s_), (x1 - g * 0.5 * s_, y1 - 0.1 * s_), (x1 - g * 2.0 * s_, y1 - 0.3 * s_)]), pt("2a1a4e", 1, max(1.2, 0.12 * s_)))
            lx, ly = x1 - g * 2.1 * s_, y1 - 0.18 * s_
            glow(c, lx, ly, 2.6 * s_, "ffd88a", 0.75)
            c.drawPath(ell(lx, ly, 0.42 * s_, 0.17 * s_), pt("fff6d6"))
            rx, ry = e(g * 9.5, 0, zz)
            if ry < H + 300:
                c.drawPath(ell(rx, ry + 1.0 * s_, 0.32 * s_, 2.0 * s_), pt("ffe0a0", 0.30, blur=max(1, 0.18 * s_)))
    # растяжка над улицей
    if banner > 0:
        zb = 30.0
        c.save()
        if zb > z + 2:
            s_ = e.s(zb)
            y0 = 12.2 + 0.0
            pl = [e(-13.5, y0 + 1.6, zb), e(13.5, y0 + 1.6, zb)]
            c.drawPath(curve([pl[0], e(0, y0 + 1.25, zb), pl[1]]), pt("2a1a4e", 1, 0.08 * s_))
            bx, by = e(0, y0, zb)
            with at(c, bx, by, s_ / 40, 0.8 * sin(f * 0.13)):
                R = rr(-372, -56, 744, 112, 6)
                obj(c, R, lin(0, -56, 0, 56, ["ff5a4a", "d02a44"]), rr(-372, 24, 744, 40, 0), "6a0f3a", 0.35, rim=[[(-364, -50), (364, -50)]], rc="ffd0b0", rw=5)
                for g in (-1, 1):
                    c.drawLine(g * 372, -50, g * 540, -64, pt("2a1a4e", 1, 4))
                    c.drawLine(g * 372, 50, g * 540, 64, pt("2a1a4e", 1, 4))
                text(c, "МОСКВА 2012", 0, 33, 92, RUBIK(900), pt("ffffff"), 0.5, 0.04)
        c.restore()
    # машина уезжает
    if car > z + 2:
        x, y = e(cx, 0, car)
        s_ = e.s(car) * 2.0 / 420
        c.save()  # отражение фар на мокром асфальте
        for g in (-1, 1):
            c.drawPath(ell(x + g * 150 * s_, y + 120 * s_, 34 * s_, 150 * s_), pt("ff4a4a", 0.42, blur=max(1.0, 14 * s_)))
        c.restore()
        coupe(c, x, y, s_, 1.0, f)
    if man:
        man(c, e)


def kremlin(c):
    """Стена, Спасская башня и собор: низ y = 0, x от −420 до 260."""
    R, RD = "c8404a", "7a1f4a"
    c.drawRect(skia.Rect.MakeLTRB(-440, -78, 60, 40), pt(sh=lin(0, -78, 0, 40, [R, RD])))
    for i in range(20):
        x = -440 + i * 25
        c.drawPath(poly([(x, -76), (x, -100), (x + 7, -92), (x + 14, -100), (x + 14, -76)]), pt(R))
    X = -210  # Спасская
    obj(c, rr(X - 42, -230, 84, 270, 0), lin(X - 42, 0, X + 42, 0, ["f0625a", "c03a4a", "8a2450"]))
    obj(c, rr(X - 32, -300, 64, 74, 0), lin(X - 32, 0, X + 32, 0, ["f0625a", "a82c4c"]))
    c.drawCircle(X, -264, 24, pt("ffe9b0"))
    c.drawCircle(X, -264, 20, pt("22204a"))
    c.drawLine(X, -264, X, -278, pt("ffd23c", 1, 3))
    c.drawLine(X, -264, X + 9, -260, pt("ffd23c", 1, 3))
    c.drawPath(poly([(X - 30, -300), (X, -424), (X + 30, -300)]), pt(sh=lin(X - 30, 0, X + 30, 0, ["5ad0a0", "2a8a7a", "1a4a5a"])))
    lands.star5(c, X, -440, 17, "ff3a3a")
    for g in (-1, 1):
        c.drawPath(poly([(X + g * 38 - 6, -230), (X + g * 38, -268), (X + g * 38 + 6, -230)]), pt("f0625a"))
    for x, h, w, a, b in ((60, 150, 40, "3fae8a", "f0d060"), (106, 236, 48, "e0503c", "3f8ad0"), (158, 180, 42, "3f7ad8", "fff0d0"), (204, 136, 36, "e8a03c", "3fae8a")):
        obj(c, rr(x - w * 0.42, -h, w * 0.84, h + 40, 0), lin(x - w / 2, 0, x + w / 2, 0, ["ffc8a0", "d0605a", "8a2f54"]))
        D = curve([(x - w * 0.36, -h), (x - w * 0.62, -h - w * 0.42), (x - w * 0.30, -h - w * 0.92), (x, -h - w * 1.5), (x + w * 0.30, -h - w * 0.92), (x + w * 0.62, -h - w * 0.42), (x + w * 0.36, -h)], k=0.15)
        D.close()
        c.drawPath(D, pt(a))
        with clip(c, D):
            for i in range(-3, 4):
                c.drawPath(curve([(x + i * w * 0.26 - 6, -h + 4), (x + i * w * 0.30, -h - w * 0.5), (x + i * 3, -h - w * 1.5)]), pt(b, 1, w * 0.09))
            c.drawPath(poly([(x + w * 0.12, -h - 90), (x + w, -h - 90), (x + w, 0), (x + w * 0.12, 0)]), pt("3a0f4a", 0.3))
        c.drawLine(x, -h - w * 1.5, x, -h - w * 1.5 - 16, pt("ffe27a", 1, 3))


def siti(c):
    """Башни Москва-Сити: низ y = 0, x от −230 до 230."""
    for x, h, w, a, b, sk in ((-170, 420, 82, "8ab0f0", "3f4f9e", 0), (-78, 560, 74, "ffc79a", "8a4a86", -14), (14, 480, 90, "7ad0e8", "2f5a9e", 0), (110, 640, 78, "f7a88a", "6a3a86", 10), (196, 380, 70, "9ab8ff", "42509e", 0)):
        P = poly([(x - w / 2, 40), (x - w / 2, -h + 26), (x - w / 2 + sk + 14, -h), (x + w / 2 + sk, -h + 40), (x + w / 2, 40)])
        c.drawPath(P, pt(sh=lin(x - w / 2, 0, x + w / 2, 0, [cmix(a, "ffffff", 0.25), a, b])))
        with clip(c, P):
            for y in range(-h, 40, 18):
                c.drawLine(x - w, y, x + w, y, pt("2a1f5a", 0.35, 3, cap=False))
            q = rnd(int(h))
            for _ in range(26):
                c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 10 * int(q.integers(0, 8)), -18 * int(q.integers(1, h // 18)) + 4, 8, 11), pt("ffe58a", 0.95))
            c.drawPath(poly([(x + w * 0.16, -h - 20), (x + w, -h - 20), (x + w, 60), (x + w * 0.16, 60)]), pt("2a0f4a", 0.28))
