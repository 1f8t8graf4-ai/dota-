"""Кабинет шефа, слой d11: глубокое кожаное кресло, дорогой стол, лампа банкира, вечерняя Москва за стеклом.
Единица — метр. Шеф сидит в нуле лицом в −y, ты стоишь со стороны −y, окно за шефом при y = 1,4."""
from forma import *
import figura as F
import stol11 as S11, gorod7, bumagi11 as B11
from stol11 import KOZHK, KOZH, LAT, CHER, STAL

DZ, DY0, DY1, DW = 0.76, -0.42, -1.72, 2.30  # стол: высота, край у шефа, край у тебя, ширина
KOZHT = mat2("a86044", "6c3428", "2c1216", "14080b", "ffd8b4", "8a4a40", hard=0, hiw=0.8, line=0.35)
KOZHS = mat2("7a4230", "4a2019", "1e0c10", "0e0608", "f0b890", "643430", hard=0, hiw=0.6, line=0.35)
BRONZ = mat2("6a5650", "392c30", "17121e", "0c0a14", "ffd8b0", "5c4c64", hard=0, hiw=0.7, line=0.45)
WOODP = mat2("9a5638", "663222", "2a1212", "160a0a", "ffd09a", "844a38", hard=0, hiw=0.7, line=0.4, tex=1)
STOLV = mat2("d8a47c", "9c6246", "46262a", "241218", "ffe4b8", "b8785c", hard=0, hiw=0.9, line=0.4, tex=1, ref=0.10)
PAGEM = mat2("f6eee0", "e2d6c4", "77739a", "38365e", "ffffff", "a89cb0", tex=1, hiw=0, line=0.3, hard=0)
LISTV = mat2("f2e8d8", "d8cbb8", "6c688e", "34325a", "fff6e8", "9c90a4", hiw=0, line=0.25, hard=0)
BORD = mat2("8c2c40", "5c1a2c", "280c18", "14060e", "ffb0a8", "743040", hard=0, hiw=0.5, line=0.4)
CHP = mat2("3a3e52", "1f2234", "0c0d18", "06060e", "a8b0d0", "3a3e5c", hard=0, hiw=0.5, line=0.4)
KNIGI = [mat2(a, b, d, "0c0a14", e, b, hard=0, hiw=0.4, line=0.3) for a, b, d, e in (("9a3c40", "6c2430", "2e1020", "f0b0a0"), ("3c5a8a", "263c64", "101c38", "a8c4f0"), ("4a7a5c", "2c5440", "10282a", "b0e0c0"), ("c09048", "8a602c", "3c2418", "ffe0a0"), ("d8ccb8", "a89a8c", "4c4250", "ffffff"))]
SVETP = lum("ffd89a", 0.55)
_K = {}


def kreslo():
    """Кресло: высокая гладкая спинка с толстыми валиками, ряд гвоздиков, мягкие подлокотники. Лицом в −y, ось — в нуле."""
    if "kr" in _K:
        return _K["kr"]
    g = Geo()
    B = T_(0, 0.02, 0.47) @ R_("x", -7)
    W2, H = 0.198, 0.90  # по росту человека: чуть выше головы, немногим шире плеч
    q = rnd(4)
    cr = [(q.uniform(-0.9, 0.9), q.uniform(0.05, 0.95), q.uniform(-0.7, 0.7), q.uniform(0.10, 0.30)) for _ in range(26)]

    def front(u, v):
        a = 2 * u - 1
        d = 0.055 * (1 - np.abs(a) ** 3.0)
        S = (0.0, 0.30, 0.63, 1.0)
        for i in range(3):
            k = np.clip((v - S[i]) / (S[i + 1] - S[i]), 0, 1)
            d = d + 0.020 * np.sin(pi * k) ** 0.7
        for s in (0.30, 0.63):
            d = d - 0.020 * np.exp(-(((v - s) / 0.008) ** 2))
        for x, z, t, l in cr:  # заломы кожи
            p, r = a - x, (v - z) * 2.2
            e, f = p * cos(t) + r * sin(t), -p * sin(t) + r * cos(t)
            d = d - 0.0035 * np.exp(-((f / 0.014) ** 2)) * np.exp(-((e / l) ** 2))
        return a * W2, -0.035 - d, H * v

    grid(g, front, 30, 90, KOZHT, None, B)
    g.box((0, 0.045, H / 2 - 0.02), (0.51, 0.035, H), KOZHS, B, ch=0.012)
    for s in (-1, 1):
        g.lathe([(0, -0.05), (0.038, -0.045), (0.049, -0.02), (0.052, 0.40), (0.052, H - 0.05), (0.047, H + 0.005), (0.034, H + 0.028), (0.017, H + 0.037), (0, H + 0.039)], KOZHT, B @ T_(s * 0.238, -0.030, 0), 30)
        for i in range(30):
            g.lathe([(0.0075, 0), (0.0055, 0.004), (0, 0.0062)], LAT, B @ T_(s * 0.194, -0.052 - 0.012 * (i > 0), 0.03 + (H - 0.05) / 29 * i) @ R_("x", 90), 8)
    g.tube([(x, -0.022, H + 0.002 + 0.016 * (1 - (x / 0.225) ** 2)) for x in np.linspace(-0.225, 0.225, 15)], 0.040, KOZHT, 20, B)
    puf = lambda V, N: V + np.stack([0 * V[..., 0], 0 * V[..., 0], 0.022 * np.clip(N[..., 2], 0, 1) * np.cos(np.clip(V[..., 0] / 0.30, -1, 1) * pi / 2)], -1)
    rbox(g, (0, -0.25, 0.43), (0.50, 0.54, 0.15), 0.055, KOZHT, n=4, warp=puf)
    for s in (-1, 1):
        rbox(g, (s * 0.302, -0.265, 0.672), (0.080, 0.48, 0.066), 0.032, KOZHT, n=4)
        g.box((s * 0.302, -0.25, 0.53), (0.050, 0.41, 0.24), KOZHS, ch=0.014)
        for i in range(9):
            g.lathe([(0.0075, 0), (0.0055, 0.004), (0, 0.0062)], LAT, T_(s * 0.302 + 0.031 * cos(pi * i / 8), -0.506, 0.668 + 0.024 * sin(pi * i / 8)) @ R_("x", 90), 8)
    g.lathe([(0.06, 0.12), (0.05, 0.30), (0.10, 0.36), (0.10, 0.38)], CHER, T_(0, -0.2, 0), 24)
    for i in range(5):  # пять лап на колёсиках
        M = T_(0, -0.2, 0) @ R_("z", 72 * i + 20)
        g.tube([(0.03, 0, 0.128), (0.10, 0, 0.124), (0.20, 0, 0.100), (0.285, 0, 0.082), (0.305, 0, 0.078)], [0.024, 0.023, 0.019, 0.015, 0.012], LAT, 16, M) if False else F.limb(g, [M[:3, :3] @ np.array(p) + M[:3, 3] for p in ((0.03, 0, 0.128), (0.10, 0, 0.124), (0.20, 0, 0.102), (0.285, 0, 0.084), (0.308, 0, 0.080))], [(0.026, 0.020), (0.025, 0.019), (0.021, 0.015), (0.017, 0.012), (0.012, 0.009)], LAT, 18, 12, (0, 0, 1))
        g.lathe([(0.008, 0.030), (0.009, 0.074), (0, 0.078)], STAL, M @ T_(0.296, 0, 0), 14)
        for s in (-1, 1):
            g.lathe([(0, -0.008), (0.020, -0.008), (0.027, -0.005), (0.027, 0.005), (0.020, 0.008), (0, 0.008)], CHER, M @ T_(0.296, s * 0.013, 0.027) @ R_("x", 90), 24)
    _K["kr"] = g.done()
    return _K["kr"]


def dog24(c):
    """Договор, который шеф двигает к тебе: сумма крупно и план посёлка."""
    PW, PH = B11.PW, B11.PH
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt("f8f2e6"))
    B11.head(c, "Кредитный отдел", "Последний перед пенсией")
    lab(c, "КРЕДИТНЫЙ ДОГОВОР", PW / 2, 4.35, 0.82 * min(1, 15.6 / lwid("КРЕДИТНЫЙ ДОГОВОР", 0.82, SERIFB())), SERIFB(), pt("1c2040"))
    lab(c, "посёлок для миллионеров", PW / 2, 5.55, 0.46, kit.SERIF(), pt("1c2040", 0.9))
    lab(c, "24 000 000 €", PW / 2, 7.75, 1.72 * min(1, 16.4 / lwid("24 000 000 €", 1.72, BLACK())), BLACK(), pt("b8283c"))
    B11.lines(c, 1.9, 9.45, 17.2, 2, 0.20, 0.52, seed=3)
    c.save(), c.translate(PX, PY)
    plan24(c)
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(PX, PY, PWD, PHT), pt("1c2040", 1, 0.07))
    for x, s in ((1.9, "Заёмщик"), (11.6, "За банк")):
        lab(c, s, x, 27.35, 0.28, kit.SERIF(), pt("1c2040", 0.9), 0), c.drawLine(x + 2.2, 27.6, x + 7.2, 27.6, pt("1c2040", 0.9, 0.04))


SERIFB = lambda: kit.SERIF(True)
PX, PY, PWD, PHT = 1.9, 10.9, 17.2, 15.2  # план на листе, см
DOMA = [(3.55, 12.1, 0), (13.65, 12.1, 1), (3.55, 7.2, 2), (13.65, 7.2, 5), (3.75, 2.6, 4), (13.45, 2.6, 3)]  # дома на плане: x, y (вниз), вид


def doroga(k=1.0):
    y = np.linspace(PHT + 0.3, 2.4, 40)
    return [(PWD / 2 + 0.55 * sin((PHT - a) * 0.42), a) for a in y]


def plan24(c, w=PWD, h=PHT):
    """План посёлка сверху: газоны, дорога с кругом, пруд, деревья, номера участков."""
    c.save()
    c.clipRect(skia.Rect.MakeWH(w, h))
    c.drawRect(skia.Rect.MakeWH(w, h), pt("6fae5c"))
    q = rnd(8)
    for i in range(24):
        c.drawRect(skia.Rect.MakeXYWH(i * 0.8 - 0.5, 0, 0.4, h), pt("7cbc66", 0.75))
    for _ in range(1500):
        x, y = q.uniform(0, w), q.uniform(0, h)
        c.drawLine(x, y, x + q.uniform(-0.03, 0.03), y - q.uniform(0.05, 0.13), pt(("4f9048", "96d078", "3f7c44")[int(q.integers(3))], 0.55, 0.022))
    R = kit.curve(doroga())
    for col, wd in (("4a8444", 2.35), ("e8dcc8", 2.05), ("5a6078", 1.62), ("626a84", 1.40)):
        c.drawPath(R, pt(col, 1, wd))
    c.drawCircle(w / 2 + 0.55 * sin((h - 2.4) * 0.42), 2.2, 1.75, pt("e8dcc8")), c.drawCircle(w / 2 + 0.55 * sin((h - 2.4) * 0.42), 2.2, 1.55, pt("626a84"))
    c.drawCircle(w / 2 + 0.55 * sin((h - 2.4) * 0.42), 2.2, 0.78, pt("e8dcc8")), c.drawCircle(w / 2 + 0.55 * sin((h - 2.4) * 0.42), 2.2, 0.66, pt("58a8d8"))
    d = pt("fff6e0", 0.95, 0.075)
    d.setPathEffect(skia.DashPathEffect.Make([0.42, 0.34], 0))
    c.drawPath(R, d)
    for x, y, v in DOMA:
        c.drawPath(rr(x - 2.75, y - 2.15, 5.5, 4.3, 0.25), pt("e8dcc8", 0.9, 0.10)), c.drawPath(rr(x - 2.65, y - 2.05, 5.3, 4.1, 0.2), pt("8cc870", 0.8))
        s = 1 if x < w / 2 else -1
        c.drawRect(skia.Rect.MakeLTRB(min(x + s * 2.6, w / 2 + s * -0.9), y - 0.35, max(x + s * 2.6, w / 2 + s * -0.9), y + 0.35), pt("e8dcc8"))
    c.restore()


def papka24(tx):
    """Бордовая папка с договором: пачка листов, цветные закладки, латунные уголки. Низ в нуле, верхний лист на 0,022."""
    g = Geo()
    w, h = 0.21, 0.297
    rbox(g, (0, 0, 0.0025), (w + 0.030, h + 0.030, 0.005), 0.002, BORD, n=2)
    z = stack(g, w, h, 0.005, 40, LISTV, None, seed=3, t=0.0004, jit=0.0007, group=5)
    g.face([(-w / 2, -h / 2, z + 0.0006), (w / 2, -h / 2, z + 0.0006), (w / 2, h / 2, z + 0.0006), (-w / 2, h / 2, z + 0.0006)], PAGEM, tx.full("дог24"))
    for i, m in enumerate((KNIGI[3], KNIGI[1], KNIGI[2], KNIGI[0])):
        g.box((w / 2 + 0.007, 0.105 - 0.045 * i, 0.010 + 0.001 * i), (0.018, 0.030, 0.0012), m)
    for sx in (-1, 1):
        for sy in (-1, 1):
            a, b = sx * (w / 2 + 0.0155), sy * (h / 2 + 0.0155)
            f = [(a, b, 0.0056), (a - sx * 0.026, b, 0.0056), (a, b - sy * 0.026, 0.0056)]
            g.face(f if sx * sy > 0 else f[::-1], LAT)
    return g.done(), z + 0.0006


def stol(tx):
    """Стол: крышка из шпона, тумбы с филёнками."""
    g = Geo()
    y, d = (DY0 + DY1) / 2, DY0 - DY1
    rbox(g, (0, y, DZ - 0.022), (DW, d, 0.044), 0.012, STOLV, n=3, uv=rect(tx, "шпон"))
    x, y_ = tx.uv("шпон", (2, 2))[0]
    for a in g.U:
        a[a[:, 0] < 0] = (x, y_)
    g.box((0, y, DZ - 0.055), (DW - 0.06, d - 0.06, 0.022), LAT, ch=0.004)
    g.box((0, y, DZ - 0.105), (DW - 0.10, d - 0.10, 0.080), WOODP, ch=0.008)
    for s in (-1, 1):
        g.box((s * 0.80, y, 0.34), (0.52, d - 0.14, 0.68), WOODP, ch=0.01)
        for i in range(3):
            rbox(g, (s * 0.80, DY1 + 0.068, 0.16 + 0.20 * i), (0.44, 0.012, 0.17), 0.005, WOODP, n=2)
            g.lathe([(0.012, 0), (0.014, 0.012), (0, 0.018)], LAT, T_(s * 0.80, DY1 + 0.062, 0.16 + 0.20 * i) @ R_("x", 90), 14)
    g.box((0, DY1 + 0.10, 0.36), (1.10, 0.02, 0.62), WOODP)
    for a in g.U:
        a[a[:, 0] < 0] = tx.uv("панель", (3, 3))[0]
    return g.done()


def panel_(c, w, h, n):
    """Стеновая панель под красное дерево."""
    a, _ = S11.verh(7, 24.0, 2048, 1)
    im = skia.Image.fromarray(np.dstack([a, np.full(a.shape[:2], 255, "u1")]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType)
    c.save(), c.scale(w / 2048 * 1.4, h / 2048 * 1.4), c.drawImage(im, -300, -200, skia.SamplingOptions(skia.FilterMode.kLinear)), c.restore()
    c.drawRect(skia.Rect.MakeWH(w, h), pt("1c0c10", 0.18))


def komnata(tx):
    """Окно во всю стену, подоконник, тёмные стены с подсвеченными полками."""
    g = Geo()
    P = lambda c, d, M=None: g.box(c, d, WOODP, M, ch=0.008)
    P((0, 1.46, 0.29), (7.0, 0.26, 0.58))
    rbox(g, (0, 1.42, 0.60), (7.0, 0.40, 0.045), 0.012, WOODP, n=2)
    for i in range(-5, 6):
        rbox(g, (i * 0.62 + 0.1, 1.325, 0.30), (0.52, 0.016, 0.42), 0.006, WOODP, n=2)
    for x in (-1.16, 0.74, 2.5):
        g.box((x, 1.42, 2.0), (0.075, 0.15, 2.9), BRONZ, ch=0.010)
        g.box((x, 1.335, 2.0), (0.014, 0.012, 2.8), LAT)
    for z, h in ((0.66, 0.07), (2.62, 0.05), (3.40, 0.10)):
        g.box((0, 1.42, z), (7.0, 0.13, h), BRONZ, ch=0.010)
    P((0, 0.0, 3.60), (6.0, 4.0, 0.16))
    # левая стена: панели и бра; правая — полки с книгами и светом
    P((-1.98, 0.0, 1.8), (0.10, 3.2, 3.6))
    for i in range(4):
        rbox(g, (-1.925, -1.1 + 0.75 * i, 1.8), (0.02, 0.62, 2.9), 0.008, WOODP, n=2)
    P((2.10, 0.35, 1.8), (0.06, 2.6, 3.6))
    q = rnd(6)
    for j in range(7):
        z = 0.30 + 0.44 * j
        P((1.88, 0.35, z), (0.40, 2.5, 0.035))
        g.box((1.70, 0.35, z - 0.022), (0.02, 2.4, 0.008), SVETP)
        y = -0.85
        while y < 1.5:
            if q.random() < 0.12:
                y += q.uniform(0.10, 0.22)
                continue
            n = int(q.integers(4, 11))
            m = KNIGI[int(q.integers(5))]
            for _ in range(n):
                t, h = q.uniform(0.022, 0.045), q.uniform(0.22, 0.32)
                if y > 1.5:
                    break
                g.box((1.86, y + t / 2, z + 0.018 + h / 2), (0.20, t * 0.94, h), m if q.random() < 0.8 else KNIGI[int(q.integers(5))], ch=0.003)
                y += t
            y += q.uniform(0.02, 0.12)
    for y in (-0.92, 0.35, 1.62):
        P((1.88, y, 1.8), (0.42, 0.04, 3.6))
    for a in g.U:
        a[a[:, 0] < 0] = tx.uv("панель", (3, 3))[0]
    for i in range(4):
        for j in range(4):
            g.face([(-2 + i, -2.6 + j, 0.002), (-1 + i, -2.6 + j, 0.002), (-1 + i, -1.6 + j, 0.002), (-2 + i, -1.6 + j, 0.002)], WOODP, tx.uv("панель", (0, 14 * (j % 2)), (14, 14 * (j % 2)), (14, 14 * (j % 2) + 14), (0, 14 * (j % 2) + 14)))
    g.face([(-1.5, -1.15, 0.010), (1.6, -1.15, 0.010), (1.6, 1.2, 0.010), (-1.5, 1.2, 0.010)], mat2("f0e0d8", "c8b0b4", "604868", "2a2040", "ffffff", "9c88a8", tex=1, hard=0, hiw=0, line=0), tx.full("ковёр"))
    return g.done()


def kover(c):
    """Ковёр 32 × 24: тёмно-красное поле, кайма, медальон."""
    c.drawRect(skia.Rect.MakeWH(32, 24), pt("5a1c2a"))
    q = rnd(5)
    for e, col, w in ((0.5, "d8b070", 0.25), (1.0, "1e2c50", 1.9), (2.1, "d8b070", 0.20), (2.6, "7c2c38", 1.0), (3.2, "d8b070", 0.12)):
        c.drawRect(skia.Rect.MakeLTRB(e + w / 2, e + w / 2, 32 - e - w / 2, 24 - e - w / 2), pt(col, 1, w))
    for i in range(26):
        for y in (1.55, 22.45):
            c.drawPath(poly([(1.6 + i * 1.16, y - 0.42), (2.0 + i * 1.16, y), (1.6 + i * 1.16, y + 0.42), (1.2 + i * 1.16, y)]), pt("e0bc80" if i % 2 else "a84848"))
    for i in range(18):
        for x in (1.55, 30.45):
            c.drawPath(poly([(x - 0.42, 2.6 + i * 1.12), (x, 3.0 + i * 1.12), (x + 0.42, 2.6 + i * 1.12), (x, 2.2 + i * 1.12)]), pt("e0bc80" if i % 2 else "a84848"))
    for r, col in ((5.6, "d8b070"), (5.3, "1e2c50"), (3.9, "d8b070"), (3.65, "8c3440"), (1.9, "e0bc80"), (1.6, "1e2c50")):
        c.drawPath(poly([(16 + r * 1.25 * (1 + 0.10 * cos(8 * a)) * cos(a), 12 + r * (1 + 0.10 * cos(8 * a)) * sin(a)) for a in np.linspace(0, 2 * pi, 97)[:-1]]), pt(col))
    for _ in range(9000):  # ворс
        x, y = q.uniform(0, 32), q.uniform(0, 24)
        c.drawLine(x, y, x + q.uniform(-0.05, 0.05), y + q.uniform(0.05, 0.16), pt("000000" if q.random() < 0.6 else "ffffff", 0.10, 0.04))


def papki():
    """Стопка чёрных папок."""
    g = Geo()
    q = rnd(3)
    z = 0
    for i in range(4):
        M = T_(q.normal(0, 0.006), q.normal(0, 0.006), z) @ R_("z", q.normal(0, 2.5))
        t = q.uniform(0.030, 0.045)
        g.box((0, 0, 0.002), (0.235, 0.32, 0.004), CHP, M), g.box((0, 0, t - 0.002), (0.235, 0.32, 0.004), CHP, M)
        g.box((-0.1165, 0, t / 2), (0.004, 0.32, t), CHP, M, ch=0.0015), g.box((0.004, 0, t / 2), (0.215, 0.30, t - 0.010), LISTV, M)
        z += t + 0.001
    return g.done()


def ruchka():
    """Чёрная ручка с золотом, лежит вдоль x."""
    g = Geo()
    M = T_(0, 0, 0.0065) @ R_("y", 90)
    g.lathe([(0, -0.070), (0.0035, -0.068), (0.0062, -0.050), (0.0065, 0.0), (0.0065, 0.004)], CHER, M, 18)
    g.lathe([(0.0067, 0.004), (0.0070, 0.006), (0.0067, 0.010)], LAT, M, 18)
    g.lathe([(0.0066, 0.010), (0.0063, 0.055), (0.0045, 0.068), (0, 0.071)], CHER, M, 18)
    g.box((0.0075, 0, 0.036), (0.0022, 0.003, 0.046), LAT, M)
    return g.done()


def tablichka(tx):
    """Латунная табличка «ШЕФ» на деревянной подставке."""
    g = Geo()
    rbox(g, (0, 0, 0.016), (0.26, 0.062, 0.032), 0.008, WOODP, n=3)
    M = T_(0, -0.004, 0.066) @ R_("x", -14)
    g.box((0, 0, 0), (0.24, 0.010, 0.078), LAT, M, ch=0.003)
    quad(g, (-0.112, -0.0062, -0.032), (1, 0, 0), (0, 0, 1), 0.224, 0.064, mat2("ffe9b4", "e0b060", "7a4c26", "3a2010", "ffffff", "f0c878", hard=0, hiw=0.5, line=0, tex=1), tx.full("шеф"), M)
    for a in g.U:
        a[a[:, 0] < 0] = tx.uv("панель", (3, 3))[0]
    return g.done()


def init():
    if "pl" in _K:
        return _K
    D = _K
    tx = Tex(6144, 6144)
    a, _ = S11.verh(3, 24.0, 4096, 0)
    a = np.clip(a.astype("f4") * [0.92, 1.06, 1.02] * 0.72 + np.array([74, 44, 34]) * 0.42, 0, 255).astype("u1")  # спокойнее: меньше красного и ряби
    im = skia.Image.fromarray(np.dstack([a, np.full(a.shape[:2], 255, "u1")]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType)
    tx.add("дог24", B11.PW, B11.PH, dog24, 118)
    tx.add("шпон", 46, 26, lambda c: (c.scale(46 / 3400, 46 / 3400), c.drawImage(im, -200, -300, skia.SamplingOptions(skia.FilterMode.kLinear))), 72)
    tx.add("бювар", 60, 40, S11.byuvarart, 26)
    tx.add("панель", 30, 30, lambda c: panel_(c, 30, 30, 0), 16)
    tx.add("часы", 10, 10, S11.ciferblat, 60)
    tx.add("ковёр", 32, 24, kover, 32)
    tx.add("шеф", 22.4, 6.4, lambda c: (c.drawRect(skia.Rect.MakeWH(22.4, 6.4), pt(sh=lin(0, 0, 22.4, 6.4, ["ffe8b0", "f2c878", "ffe0a0"]))), c.drawRect(skia.Rect.MakeXYWH(0.5, 0.5, 21.4, 5.4), pt("6a3c1c", 0.8, 0.14)), lab(c, "ШЕФ", 11.2, 3.2, 3.0, BLACK(), pt("3a1c12"), gap=0.5)), 30)
    import veshi5 as V5

    for i in range(3):
        tx.add(f"win{i}", 60, 28, V5.winart(i, i % 2), 9)
    keep = {k: V5._K.pop(k) for k in [k for k in V5._K if k == "gate" or isinstance(k, tuple) and k[0] == "villa"]}
    D["vil"] = [V5.villa(tx, v) for _, _, v in DOMA]
    D["vorota"] = V5.gate(tx)
    for k in [k for k in V5._K if k == "gate" or isinstance(k, tuple) and k[0] == "villa"]:
        V5._K.pop(k)
    V5._K.update(keep)
    import korobka11

    korobka11.risunki(tx)
    D["папка"], D["zl"] = papka24(tx)
    D["стол"], D["комната"], D["табличка"] = stol(tx), komnata(tx), tablichka(tx)
    D["бювар"] = S11.byuvar(tx, 24.0, 15.0)
    D["лампа"], D["свет"] = S11.lampa()
    D["чашка"], D["стакан"], D["часы"], D["фикус"], D["папки"], D["ручка"] = S11.chashka(), S11.stakan(), S11.chasy(tx), S11.fikus(2, 11.0, 96, 1.55, 0.75), papki(), ruchka()
    g = Geo()
    g.lathe([(0, 0), (0.13, 0), (0.17, 0.30), (0.18, 0.34), (0.165, 0.34), (0.155, 0.31), (0, 0.30)], CHER, None, 40)
    D["горшок"] = g.done()
    D["tx"] = tx
    gt, _ = S11.verh(11, 24.0, 4096, 1)
    im, skp = gorod7.moskva(5.0, False)
    p = Place(tx.done(), gt, (-3.0, 3.0, 4096 / 6.0), im, np.array(skp, "f8"), L=(-0.62, -0.46, 0.64), fog=(34, 26, 70, 30.0, 90.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-10.0, 10.0, 256 / 20.0, 1.0), wet=0.25, hgt=2.6, dark=0.34)
    p.tn = np.array([0.93, 0.86, 0.90, 1.0, 0.5])
    p.EV = S11.okruzhenie()
    D["pl"] = p
    return D


LAMP = np.array([-0.50, -0.66])


def set_(X, kr=0.0, papka=True, krs=True, tabl=None, bez=()):
    """Вся комната. kr — поворот кресла, bez — чего на столе нет."""
    D = init()
    X.add(D["комната"]).add(D["стол"])
    if krs:
        X.add(kreslo(), R_("z", kr))
    s = S_(0.05)
    M = T_(LAMP[0], LAMP[1], DZ) @ R_("z", -12) @ s @ S_(1.22)
    X.add(D["лампа"], M).add(D["свет"], M)
    for k, m in (("бювар", T_(0.0, -1.10, DZ) @ s), ("чашка", T_(-0.43, -1.02, DZ) @ R_("z", 200) @ s), ("часы", T_(0.55, -0.60, DZ) @ R_("z", -14) @ s), ("стакан", T_(0.40, -0.76, DZ) @ s @ S_(0.92)), ("папки", T_(0.66, -1.06, DZ) @ R_("z", -5))):
        if k not in bez:
            X.add(D[k], m)
    X.add(D["горшок"], T_(-0.98, 0.90, 0.625) @ S_(0.8)).add(D["фикус"], T_(-0.98, 0.90, 0.86) @ S_(0.085))
    X.light((LAMP[0] + 0.02, LAMP[1] - 0.05, DZ + 0.26), "ffc47a", 1.05, 1.7)
    X.light((LAMP[0] - 0.05, LAMP[1] + 0.02, DZ + 0.48), "ffb060", 1.9, 0.5)
    X.light((1.3, 1.2, 2.2), "8a86ff", 2.6, 0.45)
    X.light((-1.0, 0.6, 1.4), "ff9a70", 1.6, 0.25)
    return D
