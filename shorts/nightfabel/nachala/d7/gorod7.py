"""Ночная Москва за окном и деревянный стол с бумагами: место вокруг предмета вместо пустого синего фона."""
import sys, os

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", d) for d in ("d3", "d4", "d5")]
import numpy as np, skia, math
from lib import *

SKP = (150.0, 60.0, 30.0)  # край азимута, верх, точек на градус: видно и то, что ниже взгляда
_C = {}
WARM = ("ffd890", "ffbe6a", "fff0c8", "ff9e58")
COLD = ("a8c8ff", "7fb0ff", "dcebff")


def _win(c, q, x, y, w, h, nx, ny, on=0.45, cold=0.25, a=0.95, gap=0.30):
    """Окна фасада сеткой."""
    dx, dy = w / nx, h / ny
    for i in range(nx):
        for j in range(ny):
            if q.random() < on:
                col = (COLD if q.random() < cold else WARM)[int(q.integers(0, 3))]
                c.drawRect(skia.Rect.MakeXYWH(x + dx * (i + gap / 2), y + dy * (j + gap / 2), dx * (1 - gap), dy * (1 - gap)), pt(col, a * q.uniform(0.35, 1.0)))


def _slab(c, q, x, w, y0, y1, c0, c1, nx, ny, on=0.45, cold=0.25, side=0.0, top=None):
    """Башня: лицо и тёмный бок, окна, светлая кромка."""
    c.drawRect(skia.Rect.MakeLTRB(x, y1, x + w, y0), pt(sh=lin(0, y1, 0, y0, [c0, c1])))
    _win(c, q, x + w * 0.04, y1 + w * 0.10, w * 0.92, (y0 - y1) - w * 0.1, nx, ny, on, cold)
    if side:
        s = abs(side)
        a, b = (x + w, x + w + s) if side > 0 else (x, x - s)
        P = [(a, y1), (b, y1 + s * 0.35), (b, y0), (a, y0)]
        c.drawPath(poly(P), pt("0c1230"))
        c.save()
        c.clipPath(poly(P), doAntiAlias=True)
        _win(c, q, min(a, b), y1 + s * 0.5, s, (y0 - y1), max(2, int(nx * s / w)), ny, on * 0.6, cold, 0.55)
        c.restore()
    c.drawRect(skia.Rect.MakeXYWH(x, y1, w, 3.5), pt("dfe9ff", 0.55))
    if top:
        c.drawRect(skia.Rect.MakeXYWH(x + w * 0.46, y1 - top, 4, top), pt("5c6ca8"))
        c.drawCircle(x + w * 0.46 + 2, y1 - top, 5, pt("ff4a40"))
        c.drawCircle(x + w * 0.46 + 2, y1 - top, 16, pt("ff4a40", 0.35, blur=6))


def _city(c, q, x, y0, s):
    """Москва-Сити: узнаваемые башни кучей. s — масштаб, y0 — низ."""
    D = lambda *a: tuple(v * s for v in a)
    _slab(c, q, x - 250 * s, 96 * s, y0, y0 - 560 * s, "263a74", "141e48", 6, 38, 0.5, 0.5, -34 * s)
    _slab(c, q, x + 236 * s, 110 * s, y0, y0 - 470 * s, "30407c", "161f4c", 7, 32, 0.45, 0.3, 30 * s)
    # две башни «Федерация» с парусом
    for dx, h, w in ((-150, 760, 128), (4, 1010, 146)):
        P = kit.curve([(x + dx * s, y0), (x + dx * s, y0 - h * 0.62 * s), (x + (dx + w * 0.30) * s, y0 - h * 0.93 * s), (x + (dx + w * 0.62) * s, y0 - h * s)])
        P.lineTo(x + (dx + w) * s, y0 - h * 0.90 * s), P.lineTo(x + (dx + w) * s, y0), P.close()
        c.drawPath(P, pt(sh=lin(x + dx * s, 0, x + (dx + w) * s, 0, ["4a66b8", "26366e", "182250"])))
        c.save()
        c.clipPath(P, doAntiAlias=True)
        _win(c, q, x + dx * s, y0 - h * s, w * s, h * s, 9, int(h / 13), 0.42, 0.55, 0.8, 0.24)
        for i in range(1, 6):
            c.drawRect(skia.Rect.MakeXYWH(x + dx * s, y0 - h * i / 6 * s, w * s, 5 * s), pt("bcd2ff", 0.32))
        c.restore()
        c.drawPath(P, pt("a8c4ff", 0.55, 3))
    c.drawRect(skia.Rect.MakeXYWH(x + 92 * s, y0 - 1140 * s, 5 * s, 140 * s), pt("7a8cd0"))
    c.drawCircle(x + 94 * s, y0 - 1140 * s, 7 * s, pt("ff4a40")), c.drawCircle(x + 94 * s, y0 - 1140 * s, 24 * s, pt("ff4a40", 0.4, blur=8))
    # «Эволюция»: закрученная
    n, w, h = 46, 108, 720
    X0 = x + 168 * s
    for i in range(n):
        u0, u1 = i / n, (i + 1) / n
        f = lambda u: 26 * sin(u * 4.4 + 0.4)
        a0, a1 = f(u0), f(u1)
        P = poly([(X0 + a0 * s, y0 - h * u0 * s), (X0 + (a0 + w) * s, y0 - h * u0 * s), (X0 + (a1 + w) * s, y0 - h * u1 * s), (X0 + a1 * s, y0 - h * u1 * s)])
        c.drawPath(P, pt("36508f" if i % 2 else "2a3f7a"))
        for j in range(8):
            if q.random() < 0.5:
                c.drawRect(skia.Rect.MakeXYWH(X0 + (a0 + 4 + j * 13) * s, y0 - h * u1 * s + 3 * s, 9 * s, h / n * s * 0.55), pt((WARM if q.random() < 0.6 else COLD)[int(q.integers(0, 3))], q.uniform(0.35, 0.9)))
    # «Меркурий»: золотая ступенями
    for dx, w, h in ((-60, 104, 640), (-52, 88, 760), (-42, 68, 850)):
        _slab(c, q, x + (dx - 300) * s, w * s, y0, y0 - h * s, "d88a4a", "6a3a3c", 6, int(h / 15), 0.5, 0.05, 0)


def _stalin(c, q, x, y0, s):
    """Высотка: уступы, шпиль, звезда; снизу тёплая подсветка."""
    col = lambda y1, y2: pt(sh=lin(0, y1, 0, y2, ["ffd58a", "c88a52", "7a4c44"]))
    B = [(-330, 660, 170), (-230, 460, 300), (-150, 300, 440), (-86, 172, 560), (-52, 104, 640)]
    for x0, w, h in B:
        c.drawRect(skia.Rect.MakeXYWH(x + x0 * s, y0 - h * s, w * s, h * s), col(y0 - h * s, y0))
        nx, ny = max(3, int(w / 24)), max(3, int(h / 26))
        for i in range(nx):  # рёбра и окна
            c.drawRect(skia.Rect.MakeXYWH(x + (x0 + w * (i + 0.5) / nx - 4.5) * s, y0 - h * s + 8 * s, 9 * s, h * s), pt("4a2c3c", 0.38))
            for j in range(ny):
                if q.random() < 0.55:
                    c.drawRect(skia.Rect.MakeXYWH(x + (x0 + w * (i + 0.5) / nx - 4) * s, y0 - h * s + (14 + 26 * j) * s, 8 * s, 13 * s), pt("fff0c0", q.uniform(0.4, 0.95)))
        c.drawRect(skia.Rect.MakeXYWH(x + (x0 - 5) * s, y0 - h * s - 6 * s, (w + 10) * s, 9 * s), pt("ffe8b0", 0.9))
        for e in (x0 + 6, x0 + w - 12):  # башенки по углам
            c.drawPath(poly([(x + (e - 5) * s, y0 - h * s), (x + (e + 11) * s, y0 - h * s), (x + (e + 3) * s, y0 - (h + 46) * s)]), pt("e8a864"))
    c.drawPath(poly([(x - 34 * s, y0 - 640 * s), (x + 34 * s, y0 - 640 * s), (x + 5 * s, y0 - 830 * s), (x - 5 * s, y0 - 830 * s)]), pt(sh=lin(0, y0 - 830 * s, 0, y0 - 640 * s, ["fff0c0", "c88a52"])))
    c.drawCircle(x, y0 - 838 * s, 34 * s, pt("ff4a3c", 0.45, blur=9))
    c.drawPath(poly([(x + (15 if i % 2 == 0 else 6.2) * s * sin(i * pi / 5), y0 - 838 * s - (15 if i % 2 == 0 else 6.2) * s * cos(i * pi / 5)) for i in range(10)]), pt("ff3a34"))


def _kreml(c, q, x, y0, s):
    """Кремлёвская стена, Спасская башня с часами, храм с куполами."""
    R1, R2 = "d8604c", "7c2c38"
    red = lambda y1, y2: pt(sh=lin(0, y1, 0, y2, [R2, "b0463e", R1]))
    X = lambda v: x + v * s
    c.drawRect(skia.Rect.MakeLTRB(X(-900), y0 - 78 * s, X(900), y0), red(y0 - 78 * s, y0))
    for i in range(75):  # зубцы
        c.drawPath(poly([(X(-900 + 24 * i), y0 - 76 * s), (X(-900 + 24 * i), y0 - 98 * s), (X(-893 + 24 * i), y0 - 91 * s), (X(-886 + 24 * i), y0 - 98 * s), (X(-886 + 24 * i), y0 - 76 * s)]), pt("c85a48"))

    def tower(v, k, clock=False):
        k = k * s
        a = x + v * s
        c.drawRect(skia.Rect.MakeXYWH(a - 46 * k, y0 - 230 * k, 92 * k, 230 * k), red(y0 - 230 * k, y0))
        c.drawRect(skia.Rect.MakeXYWH(a - 52 * k, y0 - 240 * k, 104 * k, 14 * k), pt("ffe8d0", 0.9))
        c.drawRect(skia.Rect.MakeXYWH(a - 34 * k, y0 - 318 * k, 68 * k, 80 * k), red(y0 - 318 * k, y0 - 238 * k))
        if clock:
            c.drawCircle(a, y0 - 278 * k, 27 * k, pt("ffe08a")), c.drawCircle(a, y0 - 278 * k, 22 * k, pt("141a3c"))
            c.drawLine(a, y0 - 278 * k, a, y0 - 296 * k, pt("ffe08a", 1, 3 * k)), c.drawLine(a, y0 - 278 * k, a + 12 * k, y0 - 272 * k, pt("ffe08a", 1, 3 * k))
        c.drawPath(poly([(a - 34 * k, y0 - 318 * k), (a + 34 * k, y0 - 318 * k), (a + 9 * k, y0 - 452 * k), (a - 9 * k, y0 - 452 * k)]), pt(sh=lin(a - 34 * k, 0, a + 34 * k, 0, ["3f9a78", "1c4c50"])))
        c.drawRect(skia.Rect.MakeXYWH(a - 2.5 * k, y0 - 474 * k, 5 * k, 24 * k), pt("ffe08a"))
        c.drawCircle(a, y0 - 488 * k, 40 * k, pt("ff4a3c", 0.5, blur=10))
        c.drawPath(poly([(a + (21 if i % 2 == 0 else 8.5) * k * sin(i * pi / 5), y0 - 488 * k - (21 if i % 2 == 0 else 8.5) * k * cos(i * pi / 5)) for i in range(10)]), pt("ff3a34"))
        for j in range(3):
            c.drawPath(rr(a - 8 * k, y0 - (190 - 56 * j) * k, 16 * k, 26 * k, 8 * k), pt("ffd890", 0.9))

    tower(-560, 0.72), tower(0, 1.0, True), tower(470, 0.70), tower(800, 0.62)
    # храм Василия Блаженного
    for v, h, w, a, b in ((150, 250, 44, "ff6a54", "ffd070"), (222, 330, 54, "4ac08c", "fff0c0"), (300, 268, 48, "5a8cf0", "ffffff"), (188, 180, 38, "ffc050", "d84a48"), (262, 190, 40, "e85a7c", "ffe08a")):
        c.drawRect(skia.Rect.MakeXYWH(X(v - w * 0.36), y0 - h * 0.72 * s, w * 0.72 * s, h * 0.72 * s), pt(sh=lin(0, y0 - h * s, 0, y0, ["ffe0b8", "b0483e"])))
        D = kit.curve([(X(v), y0 - (h + 34) * s), (X(v + w * 0.16), y0 - (h + 8) * s), (X(v + w * 0.52), y0 - (h - 26) * s), (X(v + w * 0.42), y0 - h * 0.72 * s), (X(v - w * 0.42), y0 - h * 0.72 * s), (X(v - w * 0.52), y0 - (h - 26) * s), (X(v - w * 0.16), y0 - (h + 8) * s)], True)
        c.drawPath(D, pt(a))
        c.save()
        c.clipPath(D, doAntiAlias=True)
        for i in range(-3, 4):
            c.drawPath(kit.curve([(X(v + i * 13 - 18), y0 - (h + 34) * s), (X(v + i * 13), y0 - (h - 12) * s), (X(v + i * 13 + 16), y0 - h * 0.70 * s)]), pt(b, 0.85, 5 * s))
        c.restore()
        c.drawRect(skia.Rect.MakeXYWH(X(v) - 1.5 * s, y0 - (h + 62) * s, 3 * s, 30 * s), pt("ffe08a"))


def moskva(blur=3.0, frames=True, seed=1):
    """Картина кругом: закатное небо, Сити, высотка, Кремль, река и огни внизу, стойки окна."""
    key = ("m", blur, frames, seed)
    if key in _C:
        return _C[key]
    w, h = 5700, 2280
    a = np.zeros((h, w, 4), "u1")
    sf = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = sf.getCanvas()
    k = SKP[2]
    X, Y = (lambda az: (SKP[0] - az) * k), (lambda el: (SKP[1] - el) * k)
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, Y(46), 0, Y(-3), ["080c28", "141b4c", "35286a", "7c3c74", "e07a5c"], [0, 0.34, 0.62, 0.84, 1])))
    q = rnd(seed)
    for _ in range(240):
        c.drawCircle(q.uniform(0, w), q.uniform(0, Y(16)), q.uniform(1.2, 3.0), pt("dbe9ff", q.uniform(0.2, 0.7)))
    for _ in range(26):  # облака полосами
        x, y, L = q.uniform(0, w), Y(q.uniform(4, 20)), q.uniform(160, 620)
        c.drawPath(rr(x, y, L, q.uniform(10, 26), 12), pt("ff9e7a" if y > Y(11) else "5a4a94", q.uniform(0.12, 0.30)))
    g0 = Y(-1)
    for i in range(150):  # дальние дома
        x = q.uniform(0, w)
        ww, hh = q.uniform(34, 100), q.uniform(40, 190)
        c.drawRect(skia.Rect.MakeXYWH(x, g0 - hh, ww, hh + 60), pt("4a3468" if i % 2 else "3a2c60"))
        _win(c, q, x + 4, g0 - hh + 6, ww - 8, hh + 40, int(ww / 14), int(hh / 14) + 2, 0.36, 0.2, 0.6)
    _stalin(c, q, X(73), Y(-0.5), 0.54), _stalin(c, q, X(136), Y(0), 0.42), _stalin(c, q, X(12), Y(0), 0.5)
    _city(c, q, X(104), Y(-1), 0.56), _city(c, q, X(38), Y(-1), 0.46)
    for i in range(90):  # ближние кварталы ниже взгляда
        x = q.uniform(0, w)
        ww, hh = q.uniform(70, 160), q.uniform(30, 120)
        y = Y(-0.5 - 2 * q.random())
        c.drawRect(skia.Rect.MakeXYWH(x, y - hh, ww, hh + 260), pt(sh=lin(0, y - hh, 0, y + 100, ["34407c", "141a40"])))
        c.drawRect(skia.Rect.MakeXYWH(x, y - hh, ww, 4), pt("a8b8f0", 0.5))
        _win(c, q, x + 6, y - hh + 10, ww - 12, hh + 200, int(ww / 17), int(hh / 17) + 8, 0.40, 0.2, 0.85)
    _kreml(c, q, X(89), Y(-1.2), 0.50)
    c.drawRect(skia.Rect.MakeLTRB(0, Y(-1.2), w, h), pt(sh=lin(0, Y(-1.2), 0, h, ["3a3468", "1a2050", "0c1130"])))  # река
    for i in range(420):  # отражения огней
        x, y = q.uniform(0, w), Y(-1.5 - 11 * q.random() ** 1.5)
        L = q.uniform(20, 120)
        c.drawPath(rr(x, y, q.uniform(16, 90), 4 + L * 0.05, 3), pt(("ffbe6a", "ff8a58", "ffd890", "7fb0ff", "ff6a54")[int(q.integers(0, 5))], q.uniform(0.15, 0.55)))
    c.drawRect(skia.Rect.MakeLTRB(0, Y(-1.2) - 5, w, Y(-1.2) + 8), pt("ffcf80", 0.85))  # набережная
    for i in range(190):
        c.drawCircle(i * 30.0, Y(-1.2) - 12, 6, pt("fff0c0")), c.drawCircle(i * 30.0, Y(-1.2) - 12, 17, pt("ffc060", 0.35, blur=5))
    sf.flushAndSubmit()
    im = a[..., :3].copy()
    if blur:
        import cv2

        im = cv2.GaussianBlur(im, (0, 0), blur)
    if frames:  # стойки окна — ближе города, чётче
        a2 = np.dstack([im, np.full((h, w), 255, "u1")]).copy()
        s2 = skia.Surface(a2, colorType=skia.kRGBA_8888_ColorType)
        c = s2.getCanvas()
        for az in range(-40, 160, 38):
            x = X(az + 5)
            c.drawRect(skia.Rect.MakeXYWH(x - 26, 0, 52, h), pt(sh=lin(x - 26, 0, x + 26, 0, ["0a0e26", "2c3460", "12183a", "070a1c"])))
            c.drawRect(skia.Rect.MakeXYWH(x - 28, 0, 4, h), pt("ffb888", 0.6)), c.drawRect(skia.Rect.MakeXYWH(x + 24, 0, 3, h), pt("8fb0ff", 0.5))
        c.drawRect(skia.Rect.MakeXYWH(0, Y(33), w, 40), pt("141a3a")), c.drawRect(skia.Rect.MakeXYWH(0, Y(33) + 38, w, 4), pt("ffb888", 0.5))
        s2.flushAndSubmit()
        im = a2[..., :3].copy()
    _C[key] = im, SKP
    return _C[key]


def nebo(pl, day=0.0, dusk=0.0, dim=1.0, up=0.0):
    """Та же ночная Москва вместо ровного неба за окном: копия места pl с картиной города; day и dusk — проносится день, закат; up — поднять город на столько градусов."""
    im, skp = moskva(4.0, False)
    if day > 0.01 or dusk > 0.01 or dim < 0.99:
        y = np.linspace(0, 1, im.shape[0], dtype="f4")[:, None, None]
        a, b = np.array([70, 130, 214], "f4"), np.array([214, 232, 246], "f4")
        c, d = np.array([110, 74, 160], "f4"), np.array([255, 150, 96], "f4")
        k = np.clip(y / 0.62, 0, 1)
        f = im.astype("f4")
        f = f * (1 - day) + (f * 0.42 + (a + (b - a) * k) * 0.62) * day
        f = f * (1 - 0.8 * dusk) + (f * 0.45 + (c + (d - c) * k) * 0.55) * 0.8 * dusk
        im = np.clip(f * dim, 0, 255).astype("u1")
    q = Place.__new__(Place)
    q.__dict__.update(pl.__dict__)
    q.SK, q.sk = im, np.array(skp, "f8") + [0, up, 0]
    return q


def _haus(c, q, x, y0, w, h):
    """Парижский дом: светлый камень, балконы, мансарда с окошками, трубы."""
    c.drawRect(skia.Rect.MakeXYWH(x, y0 - h, w, h + 400), pt(sh=lin(0, y0 - h, 0, y0 + 60, ["8a7a9c", "4a4274"])))
    nx = max(2, int(w / 34))
    for j in range(int(h / 44) + 5):
        y = y0 - h + 10 + j * 44
        for i in range(nx):
            X = x + w * (i + 0.5) / nx
            on = q.random() < 0.5
            c.drawPath(rr(X - 8, y, 16, 28, 2), pt("ffd68a" if on else "2c2a58", 0.95))
            if on:
                c.drawRect(skia.Rect.MakeXYWH(X - 1, y, 2, 28), pt("a0703c"))
        c.drawRect(skia.Rect.MakeXYWH(x, y + 30, w, 3), pt("d8c8d8" if j % 2 else "2c2850", 0.6))
    m = 34
    c.drawPath(poly([(x - 3, y0 - h), (x + 8, y0 - h - m), (x + w - 8, y0 - h - m), (x + w + 3, y0 - h)]), pt(sh=lin(0, y0 - h - m, 0, y0 - h, ["5a6a9c", "333a70"])))
    for i in range(nx):
        X = x + w * (i + 0.5) / nx
        c.drawPath(rr(X - 7, y0 - h - m + 8, 14, 22, 5), pt("ffcf80" if q.random() < 0.6 else "20204a"))
    for _ in range(2):
        X = x + q.uniform(12, w - 24)
        c.drawRect(skia.Rect.MakeXYWH(X, y0 - h - m - 20, 18, 22), pt("6a4a6a"))
        for i in range(3):
            c.drawRect(skia.Rect.MakeXYWH(X + 1 + 6 * i, y0 - h - m - 28, 4, 9), pt("c07a5c"))


def _eiffel(c, x, y0, s):
    """Эйфелева башня в огнях: четыре ноги аркой, площадки, решётка, луч."""
    H = 1080 * s
    W = lambda u: (212 * (1 - u) ** 2.35 + 11 * (1 - u) + 3) * s  # полуширина на доле высоты u
    for a, al in ((-24, 0.20), (150, 0.13)):  # луч прожектора
        c.save(), c.translate(x, y0 - H * 0.985), c.rotate(a)
        c.drawPath(poly([(0, -4), (1500, -120), (1500, 120), (0, 4)]), pt("fff0c0", al, blur=14))
        c.restore()
    c.drawCircle(x, y0 - H * 0.35, 330 * s, pt("ffb050", 0.16, blur=70))
    P = skia.Path()
    U = np.linspace(0, 1, 60)
    L = [(x - W(u), y0 - H * u) for u in U] + [(x + W(u), y0 - H * u) for u in U[::-1]]
    P = poly(L)
    A = kit.curve([(x - 128 * s, y0 + 2), (x - 112 * s, y0 - 90 * s), (x, y0 - 168 * s), (x + 112 * s, y0 - 90 * s), (x + 128 * s, y0 + 2)])  # арка
    A.close()
    c.save()
    c.clipPath(A, skia.ClipOp.kDifference, True)
    c.clipPath(P, doAntiAlias=True)
    c.drawPaint(pt(sh=lin(0, y0 - H, 0, y0, ["fff0b8", "ffc860", "e8923c", "a85a34"])))
    n = 40
    for i in range(n):  # раскосы
        u0, u1 = (i / n) ** 1.0, ((i + 1) / n) ** 1.0
        for a, b in ((-1, 1), (1, -1)):
            c.drawLine(x + a * W(u0), y0 - H * u0, x + b * W(u1) * 0.1, y0 - H * u1, pt("5a2c38", 0.62, 5 * s)), c.drawLine(x + a * W(u0) * 0.1, y0 - H * u0, x + a * W(u1), y0 - H * u1, pt("5a2c38", 0.62, 5 * s))
        c.drawLine(x - W(u0), y0 - H * u0, x + W(u0), y0 - H * u0, pt("6a3438", 0.6, 4 * s))
    for u0, u1, k in ((0.24, 0.37, 0.52), (0.40, 0.62, 0.42)):  # просветы между ногами
        c.drawPath(poly([(x - W(u0) * k, y0 - H * u0), (x + W(u0) * k, y0 - H * u0), (x + W(u1) * 0.14, y0 - H * u1), (x - W(u1) * 0.14, y0 - H * u1)]), pt("2c2a62", 0.88))
    c.restore()
    for u, w, h in ((0.205, 1.16, 24), (0.385, 1.25, 18), (0.90, 1.9, 14)):  # площадки
        c.drawRect(skia.Rect.MakeXYWH(x - W(u) * w, y0 - H * u - h * s / 2, 2 * W(u) * w, h * s), pt("ffe6a0")), c.drawRect(skia.Rect.MakeXYWH(x - W(u) * w, y0 - H * u + h * s * 0.2, 2 * W(u) * w, h * s * 0.3), pt("8a4a34"))
    c.drawRect(skia.Rect.MakeXYWH(x - 2 * s, y0 - H - 44 * s, 4 * s, 60 * s), pt("ffe6a0"))
    q = rnd(4)
    for _ in range(150):  # мерцающие огни
        u = q.random()
        X = x + W(u) * q.uniform(-1, 1)
        if u < 0.16 and abs(X - x) < 120 * s:
            continue
        c.drawCircle(X, y0 - H * u, q.uniform(2.0, 4.2) * s, pt("ffffff", q.uniform(0.6, 1)))


def parizh(blur=2.0):
    """Синие сумерки над крышами Парижа, посередине башня в огнях."""
    key = ("p", blur)
    if key in _C:
        return _C[key]
    w, h = 5700, 2280
    a = np.zeros((h, w, 4), "u1")
    sf = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = sf.getCanvas()
    k = SKP[2]
    X, Y = (lambda az: (SKP[0] - az) * k), (lambda el: (SKP[1] - el) * k)
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, Y(46), 0, Y(-2), ["141a52", "2c3484", "5a4a9c", "b86a94", "ffb088"], [0, 0.34, 0.60, 0.84, 1])))
    q = rnd(5)
    for _ in range(40):
        x, y, L = q.uniform(0, w), Y(q.uniform(3, 26)), q.uniform(200, 760)
        c.drawPath(rr(x, y, L, q.uniform(12, 30), 14), pt("ffb0a0" if y > Y(13) else "7a68b8", q.uniform(0.14, 0.32)))
    for i in range(130):
        x, ww, hh = q.uniform(0, w), q.uniform(60, 150), q.uniform(20, 110)
        c.drawRect(skia.Rect.MakeXYWH(x, Y(-1) - hh, ww, hh + 60), pt("7a5a94" if i % 2 else "68508c"))
        _win(c, q, x + 4, Y(-1) - hh + 6, ww - 8, hh, int(ww / 16), int(hh / 16) + 1, 0.35, 0.1, 0.6)
    _eiffel(c, X(82.5), Y(-1.5), 0.86)
    for r_, h0 in ((0, 90), (1, 40)):
        x = -40.0
        while x < w:
            ww = q.uniform(120, 230)
            _haus(c, q, x, Y(-2.5 - 3 * r_), ww, h0 + q.uniform(0, 60))
            x += ww + 2
    sf.flushAndSubmit()
    im = a[..., :3].copy()
    if blur:
        import cv2

        im = cv2.GaussianBlur(im, (0, 0), blur)
    _C[key] = im, SKP
    return _C[key]


def okno(v, sky, up=5.0, soft=2.5, dim=1.0, over=None, turn=0.0, zoom=1.0):
    """Дальний слой: город за стеклом. v — камера комнаты; up — на сколько градусов опустить горизонт, чтобы город стоял за подоконником; turn — повернуть город; zoom — придвинуть."""
    from go import Far

    if ("pl", id(sky[0])) not in _C:
        g = Geo()
        g.box((0, 0, 0), (0.1, 0.1, 0.1), mat2("ffffff", "ffffff", "ffffff", "ffffff", "ffffff", "ffffff"))
        tx = Tex(64, 64)
        tx.add("a", 8, 8, lambda c: None, 2)
        riv = np.zeros((64, 64, 3), "u1") + np.array([22, 26, 66], "u1")
        pl = Place(tx.done(), riv, (-400.0, 400.0, 64 / 800.0), sky[0], sky[1], L=(-0.6, -0.4, 0.6), fog=(40, 40, 96, 60.0, 300.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.55, hgt=60.0, dark=1.0)
        _C["pl", id(sky[0])] = pl, g.done()
    pl, d = _C["pl", id(sky[0])]
    E, A, f, r = v
    n = np.asarray(A, "f8") - np.asarray(E, "f8")
    az, el = math.atan2(n[1], n[0]) + math.radians(turn), math.atan2(n[2], math.hypot(n[0], n[1])) + math.radians(up)
    E2 = np.array([E[0], E[1], 6.0])
    A2 = E2 + 10 * np.array([cos(el) * cos(az), cos(el) * sin(az), sin(el)])
    X = Heap()
    X.add(d, T_(*(E2 - (A2 - E2))))
    return Far((pl, X, (E2, A2, f * zoom, r), ((0, 50, 20), 100.0)), soft=soft, dim=dim, over=over)


def wood(seed=3, papers=True, n=2048, half=16.0):
    """Стол красного дерева: доски с рисунком, по краям бумаги банка."""
    key = ("w", seed, papers, half)
    if key in _C:
        return _C[key]
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    k = n / (2 * half)
    q = rnd(seed)
    c.clear(C("5a2c2a"))
    y, i = 0.0, 0
    while y < n:
        hh = 2.6 * k
        col = ("6a3430", "5c2c2a", "70382f", "602f2e")[i % 4]
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(0, y, n, hh))
        c.drawPaint(pt(col))
        for _ in range(64):  # волокна
            y0 = y + q.uniform(-10, hh + 10)
            x0 = q.uniform(-300, n)
            L = q.uniform(200, 1500)
            am = q.uniform(-12, 12)
            P = [(x0 + L * u, y0 + am * sin(u * 5 + i) + q.uniform(-1.2, 1.2)) for u in np.linspace(0, 1, 9)]
            c.drawPath(kit.curve(P), pt(("3c1a20", "8c4a3a", "4a2224")[int(q.integers(0, 3))], q.uniform(0.18, 0.5), q.uniform(1.0, 3.4)))
        for _ in range(1):  # сучок
            x, yy = q.uniform(0, n), y + hh / 2
            for r in range(5):
                c.drawPath(ell(x, yy, 14 + 11 * r, 6 + 6 * r), pt("38181e", 0.40 - 0.05 * r, 2.4))
        c.restore()
        c.drawRect(skia.Rect.MakeXYWH(0, y + hh - 3, n, 3.5), pt("260e16", 0.85)), c.drawRect(skia.Rect.MakeXYWH(0, y, n, 2), pt("a8604a", 0.35))
        y += hh
        i += 1
    if papers:  # листы по краям: договоры, сметы, чертежи; середина свободна
        m = n / 2
        for j in range(40):
            an, r = q.uniform(0, 2 * pi), q.uniform(6.6, 14.5)
            if abs(math.degrees(an) % 360 - 270) < 42 and r < 10:
                continue
            x, yy = m + r * cos(an) * k, m - r * sin(an) * k
            c.save()
            c.translate(x, yy), c.rotate(q.uniform(-50, 50))
            w_, h_ = 4.6 * k, 6.5 * k
            c.drawPath(rr(-w_ / 2 + 7, -h_ / 2 + 9, w_, h_, 3), pt("16060e", 0.45, blur=7))
            t = j % 5
            if t == 3:  # чертёж
                c.drawRect(skia.Rect.MakeXYWH(-w_ / 2, -h_ / 2, w_, h_), pt("2c4a94"))
                for u in range(1, 9):
                    c.drawLine(-w_ / 2 + w_ * u / 9, -h_ / 2, -w_ / 2 + w_ * u / 9, h_ / 2, pt("9cc0ff", 0.3, 1.5)), c.drawLine(-w_ / 2, -h_ / 2 + h_ * u / 9, w_ / 2, -h_ / 2 + h_ * u / 9, pt("9cc0ff", 0.3, 1.5))
                c.drawRect(skia.Rect.MakeXYWH(-w_ * 0.3, -h_ * 0.25, w_ * 0.5, h_ * 0.4), pt("e0ecff", 0.9, 4)), c.drawCircle(w_ * 0.15, h_ * 0.25, w_ * 0.16, pt("e0ecff", 0.8, 3))
            else:
                c.drawRect(skia.Rect.MakeXYWH(-w_ / 2, -h_ / 2, w_, h_), pt(("d8ccc0", "c8bcc0", "e0d4c4", "", "d0c0b4")[t]))
                c.drawRect(skia.Rect.MakeXYWH(-w_ * 0.36, -h_ * 0.42, w_ * 0.5, 9), pt("2c2c58", 0.85))
                for u in range(17):
                    c.drawRect(skia.Rect.MakeXYWH(-w_ * 0.38, -h_ * 0.34 + u * h_ * 0.041, w_ * (0.76 if u % 5 else 0.45), 3.4), pt("3c3c68", 0.62))
                if t == 1:
                    c.drawCircle(w_ * 0.2, h_ * 0.38, w_ * 0.13, pt("3a58b8", 0.7, 4))
                if t == 2:
                    c.save(), c.rotate(-14)
                    c.drawRect(skia.Rect.MakeXYWH(-w_ * 0.32, -h_ * 0.02, w_ * 0.62, h_ * 0.10), pt("c0303c", 0.75, 6))
                    c.restore()
            c.restore()
    s.flushAndSubmit()
    _C[key] = a[..., :3].copy(), (-half, half, k)
    return _C[key]


def dvor(n=2048, half=32.0, way=6.4):
    """Мокрый двор у дверей: асфальт, дорожка из плит к порогу, лужи. Порог в нуле, дорога идёт из −y."""
    key = ("d", n, half, way)
    if key in _C:
        return _C[key]
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    k, m, q = n / (2 * half), n / 2, rnd(11)
    c.clear(C("2c3566"))
    for i in range(9000):  # зерно асфальта
        c.drawCircle(q.uniform(0, n), q.uniform(0, n), q.uniform(0.8, 2.6), pt(("1c2450", "46518c", "5a66a4")[i % 3], q.uniform(0.25, 0.6)))
    for x0, x1, y0, y1 in ((-half, half, -3.6, 1.0), (-way, way, -half, -3.6)):  # плиты
        y = y0
        while y < y1:
            x = x0
            while x < x1 - 0.1:
                c.drawPath(rr(m + (x + 0.06) * k, m - (y + 1.54) * k, 1.48 * k, 1.48 * k, 4), pt(("5a6aa8", "5262a0", "6474b2", "4e5c98")[int(q.integers(0, 4))]))
                x += 1.6
            y += 1.6
    for s_ in (-1, 1):  # бордюр
        c.drawRect(skia.Rect.MakeXYWH(m + (s_ * (way + 0.35) - 0.3) * k, m + 3.6 * k, 0.6 * k, n), pt("a8b6e6"))
        c.drawRect(skia.Rect.MakeXYWH(m + (s_ * (way + 0.35) + 0.3) * k, m + 3.6 * k, 0.2 * k, n), pt("141a3c", 0.7))
    for x, y, w, h in ((-11, -9, 6, 2.4), (12, -14, 7, 3.0), (-13, -19, 5, 2.0), (4, -20, 3.4, 1.2), (-3.5, -11, 2.6, 0.9)):  # лужи
        P = [(m + (x + w * cos(b) * (1 + 0.16 * sin(3 * b + x))) * k, m - (y + h * sin(b) * (1 + 0.14 * cos(2 * b + y))) * k) for b in np.linspace(0, 2 * pi, 26)[:-1]]
        c.drawPath(kit.curve(P, True), pt("1a2250", 0.92)), c.drawPath(kit.curve(P, True), pt("8fa4e8", 0.55, 3))
        c.drawPath(ell(m + x * k, m - (y + 0.2 * h) * k, 0.62 * w * k, 0.30 * h * k), pt("e08a70", 0.30, blur=16))
    c.drawPath(ell(m, m + 4 * k, 9 * k, 7 * k), pt("ffc070", 0.34, blur=60))  # свет из дверей
    s.flushAndSubmit()
    _C[key] = a[..., :3].copy(), (-half, half, k)
    return _C[key]


if __name__ == "__main__":
    im, _ = moskva()
    from PIL import Image

    Image.fromarray(im).save(sys.argv[1] + "/nebo.png")
    Image.fromarray(wood()[0]).save(sys.argv[1] + "/stol.png")
    Image.fromarray(parizh()[0]).save(sys.argv[1] + "/parizh.png")
