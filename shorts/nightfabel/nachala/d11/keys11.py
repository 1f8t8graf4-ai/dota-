"""Кейс с деньгами: шлифованный алюминий с рёбрами, чёрные углы, бархат, табло в крышке; пачки по 10 000 $.
Единица — метр. Ноль — середина дна, петля сзади (+y). Половина — три пачки в ряд, два ряда, пять слоёв: 300 000 $."""
from forma import *
import dengi as DG

HW, HD, HB = 0.231, 0.176, 0.090  # половина ширины и глубины снаружи, высота ложа
LX, DNO = 0.1125, 0.010  # середина половины, верх бархата
AL = mat2("eef2ff", "a4b0d4", "44508a", "141a38", "ffffff", "8c9cd8", hard=0, hiw=1.0, line=0.35, ref=0.22)
AL2 = mat2("c8d0ec", "7c88b4", "2c366a", "0e1430", "ffffff", "6c7cc0", hard=0, hiw=0.9, line=0.35, ref=0.16)
UG = mat2("3c3c58", "1e1e34", "080812", "030308", "a8b0e0", "34345c", hard=0, hiw=0.8, line=0.35)
HRM = mat2("fff4d8", "d0b078", "6c4c38", "28180f", "ffffff", "c8a070", hard=0, hiw=1.0, line=0.35, ref=0.3)
BARH = mat2("ffffff", "bcb0e0", "4c4080", "18123c", "ffffff", "8c80c8", hard=0, tex=1, hiw=0.1, line=0.25)
TABL = lum("ffffff", 0.62, tex=1)
PLAT = lum("ffffff", 0.50, tex=1)
_K = {}


def sost(n):
    """Надпись на табло: шаг счёта 0…6."""
    return ("0", "120 000", "260 000", "380 000", "510 000", "600 000", "600 000")[n] + " $"


def tablo(n):
    """Нутро крышки 44 × 33: бархат ромбом, утопленное табло."""
    def f(c):
        c.drawRect(skia.Rect.MakeWH(44, 33), pt("342a68"))
        for i in range(-12, 24):
            for s in (-1, 1):
                x = i * 3.0
                c.drawLine(x, 0, x + s * 33, 33, pt("1c1444", 0.9, 0.22)), c.drawLine(x + 0.3, 0, x + 0.3 + s * 33, 33, pt("6858a8", 0.35, 0.12))
        c.drawPath(rr(2.6, 6.6, 38.8, 20.4, 1.4), pt("0a0820"))
        c.drawPath(rr(2.6, 6.6, 38.8, 20.4, 1.4), pt("e8b85c", 1, 0.45))
        c.drawPath(rr(3.3, 7.3, 37.4, 19.0, 1.0), pt("5c4424", 1, 0.16))
        lab(c, "ТВОЯ ДОЛЯ В КЛУБЕ", 22, 10.6, 2.1, BLACK(), pt("fff0c8" if n else "7c6c8c"))
        s = sost(n)
        h = 7.6 * min(1, 33.5 / lwid("600 000 $", 7.6, BLACK()))
        if n:
            lab(c, s, 22, 19.2, h, BLACK(), skia.Paint(AntiAlias=True, Color=C("ff9c2c", 0.55), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.8)))
        lab(c, s, 22, 19.2, h, BLACK(), pt("ffd860" if n else "4a3c40"))
        for y in np.arange(7.4, 26.3, 0.42):  # строки светодиодов
            c.drawLine(3.4, y, 40.6, y, pt("0a0820", 0.28, 0.10))

    return f


def dnoart(c):
    """Дно половины 21,4 × 32,8: гнёзда под пачки пунктиром."""
    c.drawRect(skia.Rect.MakeWH(21.4, 32.8), pt("362c6c"))
    for i in range(3):
        for j in range(2):
            p = rr(0.55 + 6.9 * i, 0.6 + 16.0 * j, 6.4, 15.6, 0.5)
            c.drawPath(p, pt("1c1444"))
            q = pt("ffd060", 0.95, 0.22)
            q.setPathEffect(skia.DashPathEffect.Make([0.9, 0.55], 0))
            c.drawPath(p, q)
            lab(c, "$", 3.75 + 6.9 * i, 8.4 + 16.0 * j, 3.0, BLACK(), pt("ffd060", 0.55))


def plash(a, b, col, on):
    """Табличка перед половиной 19,6 × 5,4."""
    def f(c):
        c.drawPath(rr(0, 0, 19.6, 5.4, 0.7), pt("0e0b24"))
        c.drawPath(rr(0.22, 0.22, 19.16, 4.96, 0.55), pt(col if on else "4c4470", 1, 0.20))
        lab(c, a, 9.8, 1.45, 1.10, BLACK(), pt("ffffff" if on else "7c74a0"))
        lab(c, b, 9.8, 3.62, 1.95 * min(1, 16.8 / lwid("300 000 $", 1.95, BLACK())), BLACK(), pt(col if on else "5c5484"))

    return f


def risunki(tx):
    """Всё, что нужно кейсу, на лист рисунков."""
    DG.drawings(tx, 0.42)
    for n in range(6):
        tx.add(f"т{n}", 44, 33, tablo(n), 22)
    tx.add("дно", 21.4, 32.8, dnoart, 18)
    for i in range(7):
        tx.add(f"есть{i}", 19.6, 5.4, plash("У ТЕБЯ ЕСТЬ", f"{50 * i} 000 $" if i else "0 $", "5cffa0", i > 0), 32)
    tx.add("нет0", 19.6, 5.4, plash("НЕ ХВАТАЕТ", "300 000 $", "ff5868", False), 32), tx.add("нет1", 19.6, 5.4, plash("НЕ ХВАТАЕТ", "300 000 $", "ff5868", True), 32)
    keep = dict(DG._B)
    DG._B.clear()
    P = [DG.bundle(tx, v) for v in range(6)]
    DG._B.clear(), DG._B.update(keep)
    D = _K.setdefault(id(tx), {})
    D["пачки"] = P
    D["кейс"] = korpus(tx)
    D["крышка"] = [kryshka(tx, n) for n in range(6)]
    for nm in [f"есть{i}" for i in range(7)] + ["нет0", "нет1"]:
        g = Geo()
        M = R_("x", -20)
        rbox(g, (0, 0.004, 0.027), (0.200, 0.007, 0.058), 0.002, UG, M, n=2)
        g.box((0, 0.028, 0.003), (0.10, 0.036, 0.006), UG)
        quad(g, (-0.098, 0.0002, 0.0), (1, 0, 0), (0, 0, 1), 0.196, 0.054, PLAT, tx.full(nm), M)
        D[nm] = g.done()
    return D


def _rebra(g, w, d, z0, z1, n, M=None):
    """Рёбра по бокам."""
    for i in range(n):
        z = z0 + (z1 - z0) * (i + 0.5) / n
        h = (z1 - z0) / n * 0.46
        for s in (-1, 1):
            rbox(g, (0, s * d, z), (2 * w - 0.052, 0.0052, h), 0.002, AL, M, n=1)
            rbox(g, (s * w, 0, z), (0.0052, 2 * d - 0.052, h), 0.002, AL, M, n=1)


def korpus(tx):
    g = Geo()
    w, d, h, t = HW, HD, HB, 0.0085
    g.box((0, 0, 0.004), (2 * w - 0.01, 2 * d - 0.01, 0.008), AL2, ch=0.002)
    for s in (-1, 1):
        g.box((s * (w - t / 2), 0, h / 2), (t, 2 * d, h), AL2), g.box((0, s * (d - t / 2), h / 2), (2 * w - 2 * t, t, h), AL2)
        rbox(g, (s * (w - t / 2), 0, h), (t + 0.003, 2 * d + 0.002, 0.006), 0.002, AL, n=1), rbox(g, (0, s * (d - t / 2), h), (2 * w + 0.002, t + 0.003, 0.006), 0.002, AL, n=1)
        g.box((s * (w - t - 0.001), 0, h / 2 + 0.004), (0.002, 2 * d - 2 * t, h - 0.010), BARHG), g.box((0, s * (d - t - 0.001), h / 2 + 0.004), (2 * w - 2 * t, 0.002, h - 0.010), BARHG)
    _rebra(g, w, d, 0.012, h - 0.006, 3)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rbox(g, (sx * (w - 0.010), sy * (d - 0.010), h / 2), (0.034, 0.034, h + 0.004), 0.010, UG, n=3)
        x = sx * 0.128  # замки
        rbox(g, (x, -d - 0.006, h - 0.022), (0.036, 0.012, 0.030), 0.003, HRM, n=2), g.box((x, -d - 0.0125, h - 0.020), (0.022, 0.002, 0.010), UG)
        g.lathe([(0.0032, 0), (0.0032, 0.001), (0, 0.0012)], UG, T_(x, -d - 0.012, h - 0.031) @ R_("x", 90), 14)
        rbox(g, (sx * 0.052, -d - 0.006, h - 0.024), (0.016, 0.012, 0.018), 0.003, HRM, n=2)
    g.tube([(-0.052, -d - 0.008, h - 0.026), (-0.050, -d - 0.022, h - 0.040), (-0.038, -d - 0.026, h - 0.050), (0.038, -d - 0.026, h - 0.050), (0.050, -d - 0.022, h - 0.040), (0.052, -d - 0.008, h - 0.026)], 0.0072, UG, 14)
    rbox(g, (0, 0, h / 2 - 0.004), (0.010, 2 * d - 2 * t, h - 0.012), 0.003, BARHG, n=1)
    x, y, w_, h_ = rect(tx, "дно")
    for s in (-1, 1):
        a, b = LX - 0.5 * 0.214, 0.164
        x0 = s * LX
        g.face([(x0 - 0.107, -b, DNO), (x0 + 0.107, -b, DNO), (x0 + 0.107, b, DNO), (x0 - 0.107, b, DNO)], BARH, [(x, y + h_), (x + w_, y + h_), (x + w_, y), (x, y)])
    return g.done()


BARHG = mat2("5c4ca0", "382c70", "150f38", "08061c", "b8a8f0", "4c3c90", hard=0, hiw=0.15, line=0.25)


def kryshka(tx, n):
    """Крышка стоит: петля в нуле, нутром к нам (−y)."""
    g = Geo()
    w, d, h, t = HW, HD, 0.046, 0.0085
    g.box((0, h - 0.004, d), (2 * w - 0.01, 0.008, 2 * d - 0.01), AL2, ch=0.002)
    for s in (-1, 1):
        g.box((s * (w - t / 2), h / 2, d), (t, h, 2 * d), AL2), g.box((0, h / 2, d + s * (d - t / 2)), (2 * w - 2 * t, h, t), AL2)
        rbox(g, (s * (w - t / 2), 0, d), (t + 0.003, 0.006, 2 * d + 0.002), 0.002, AL, n=1), rbox(g, (0, 0, d + s * (d - t / 2)), (2 * w + 0.002, 0.006, t + 0.003), 0.002, AL, n=1)
    for i in range(3):
        z = 0.05 + 0.126 * i
        rbox(g, (0, h, z), (2 * w - 0.06, 0.005, 0.030), 0.002, AL, n=1)
    for sx in (-1, 1):
        for sz in (-1, 1):
            rbox(g, (sx * (w - 0.010), h / 2, d + sz * (d - 0.010)), (0.034, h + 0.004, 0.034), 0.010, UG, n=3)
        rbox(g, (sx * 0.128, 0.010, 2 * d + 0.005), (0.032, 0.020, 0.010), 0.003, HRM, n=2)
    m = TABL if n else BARH
    quad(g, (-w + t, 0.010, t), (1, 0, 0), (0, 0, 1), 2 * (w - t), 2 * (d - t), m if n else BARH, tx.full(f"т{n}"))
    return g.done()


def polozh(X, D, M, a=-16.0, n=0):
    """Кейс на месте M: a — наклон крышки (90 закрыта), n — шаг счёта на табло."""
    X.add(D["кейс"], M).add(D["крышка"][n], M @ T_(0, HD, HB + 0.003) @ R_("x", a))


SLOY = 0.0118


def mesto(i, s):
    """Где лежит пачка i (0…29) в половине s = −1 (левая) или 1."""
    c, l = i % 6, i // 6
    return s * LX + (c % 3 - 1) * 0.0690, (0.5 - c // 3) * 0.160, DNO + SLOY * l


def pachki(X, D, M, s, t=None, T=None, h0=0.42, seed=0):
    """Тридцать пачек: лежат (t = None) или падают ряд за рядом за время T."""
    q = rnd(50 + seed)
    for i in range(30):
        x, y, z = mesto(i, s)
        dx, dy, r, e1, e2 = q.uniform(-0.0016, 0.0016), q.uniform(-0.0014, 0.0014), q.uniform(-1.8, 1.8), q.uniform(-1, 1), q.uniform(-1, 1)
        f, dz = 1.0, 0.0
        if t is not None:
            a = T[0] + (T[1] - T[0] - 0.20) * i / 29
            f = in_(t, a, a + 0.20, 1.8)
            if f <= 0:
                continue
            n = t - a - 0.20
            dz = h0 * (1 - f) if n < 0 else 0.004 * abs(sin(n * 19)) * exp(-n * 13)
        X.add(D["пачки"][(i * 7 + seed) % 6], M @ T_(x + dx, y + dy, z + dz) @ R_("z", 90 + r + 40 * (1 - f) * e1) @ R_("x", 46 * (1 - f) * e2))


def kirpich(X, D, M):
    """Те же тридцать пачек одним брикетом; ноль — середина низа."""
    q = rnd(77)
    for i in range(30):
        x, y, z = mesto(i, 1)
        X.add(D["пачки"][(i * 5) % 6], M @ T_(x - LX + q.uniform(-0.0012, 0.0012), y + q.uniform(-0.0012, 0.0012), z - DNO) @ R_("z", 90 + q.uniform(-1, 1)))
