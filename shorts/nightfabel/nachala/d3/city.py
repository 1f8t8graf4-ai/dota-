"""Вечерняя Москва: проспект, сталинки, высотка со звездой, Сити вдали и башня банка, в окнах которой загораются цифры. 1 единица = 1 м."""
from lib import *

# ------------------------------------------------------------ краски сумерек
STONE = [mat2(*c, tex=1, hiw=0.25, line=0.6) for c in (("ffd9ae", "e8b088", "5b4a86", "2a2256", "fff0d0", "ff9a7a"), ("ffcfa8", "dd9c84", "544582", "2a2256", "fff0d0", "ff9a7a"), ("f7d8c0", "cfa79c", "4c4482", "262052", "fff0d0", "ff9a7a"), ("ffe2b8", "efbf8e", "63508a", "2e2458", "fff4d8", "ffa47a"))]
STON = [mat2(*c, hiw=0.35, line=0.6) for c in (("ffdcb4", "e8b48c", "5b4a86", "2a2256", "fff0d0", "ff9a7a"), ("ffd4ae", "dda288", "544582", "2a2256", "fff0d0", "ff9a7a"), ("f7dcc6", "cfaba0", "4c4482", "262052", "fff0d0", "ff9a7a"), ("ffe6be", "efc394", "63508a", "2e2458", "fff4d8", "ffa47a"))]
LITW = lum("ffd873", 0.55, tex=1, cut=1)
ROOF = mat2("8a80b8", "5f5a98", "2c2c66", "15153c", "d8c8f0", "6a64ac", hiw=0.4)
ROOFG = mat2("6fb0a8", "468a90", "1f3f66", "0e1f3e", "c8f4e8", "4f98a0", hiw=0.4)
GOLDR = mat2("ffe9a0", "ffc24e", "a8623c", "5a2c2a", "ffffff", "ffb050", hard=0, hiw=0.8)
STARL = lum("ff4a3c", 0.9)
GLASS = [mat2(*c, line=0, hiw=0) for c in (("4a70c4", "2c4a98", "182c66", "0a1638", "a8c8ff", "3a62b8"), ("5a86d8", "3860b0", "1c3474", "0a1638", "a8c8ff", "3a62b8"), ("3a5cae", "243f88", "142458", "0a1638", "a8c8ff", "3a62b8"), ("7aa6ea", "4a78c4", "223e84", "0a1638", "c8e0ff", "4a74cc"))]
GLIT = [lum(c, g) for c, g in (("ffd06a", 0.45), ("ffe39a", 0.55), ("ffb85a", 0.4), ("bfe0ff", 0.35))]
DIGIT = lum("18306e", 1.0, tex=1)
FRAME = mat2("a8c0ec", "6f8cc8", "2c4284", "101c48", "f0f6ff", "5f86d8", hiw=0.7, line=0.7)
FRAMED = mat2("5f7cc0", "3f5a9c", "1c2e66", "0c1638", "c8dcff", "4a6cb8", hiw=0.5, line=0.5)
SIGNL = lum("fff0c0", 0.9, line=0)
SIGNS = mat2("ffb45a", "d8803c", "6a3850", "35183a", "ffe0a8", "ff9a5a", line=0)
CITYT = [mat2(*c, line=0.4, hiw=0.3) for c in (("7a9ae0", "4a6ab8", "263c80", "121e4c", "d0e4ff", "4a74cc"), ("e0a878", "b87a5c", "4c3a78", "221a48", "ffe0b8", "e08a6a"), ("9ab8e8", "6484c4", "304a90", "162454", "e0f0ff", "5a84d4"))]
LANE = mat2("f4ecff", "d8d0f0", "8a86c0", "4a4a88", "ffffff", "d8d0f0", line=0, hiw=0)
LANEY = mat2("ffd98a", "e8b45c", "8a6a78", "4a3a58", "ffffff", "e8b45c", line=0, hiw=0)
CURB = mat2("a8a4d0", "7f7cb4", "3e3c7c", "1c1c4c", "e8e0ff", "7a78bc", line=0.4)
POLEM = mat2("6a78b4", "46548e", "20285c", "0e1434", "c0d0ff", "4f64a8", hard=0, line=0.5)
BULB = lum("ffe6a6", 1.0)
TREEM = [mat2(*c, line=0.35, hiw=0.25) for c in (("7a9a6c", "4c7468", "263f62", "13204a", "e0f0b0", "4f8a90"), ("c89a5c", "9a6c58", "46386c", "221c4a", "ffe0a0", "c07a60"))]
TRNK = mat2("6a5a88", "4a3e6c", "241e48", "110e2c", "c0b0e0", "5a4e88", line=0.3)
CARP = [mat2(*c, hard=0, line=0.5, hiw=0.5) for c in (("e8ecff", "b8c0e4", "50589c", "1c2250", "ffffff", "8a9ae0"), ("5a6498", "363e70", "171c44", "0a0c26", "a8b8f0", "4a58a0"), ("e06a5c", "b03c48", "501c48", "260c28", "ffc8a8", "e0605a"), ("ffce6a", "e0a040", "6a4450", "30203a", "fff0c0", "ffb050"))]
CARG = mat2("4a5a98", "28346c", "121a40", "080c24", "b0c8ff", "3a509c", line=0)
TAIL = lum("ff3a34", 0.9)
HEAD = lum("fff4d0", 1.0)
SILH = lum("0b1030", tex=1, cut=1)
ROOMB = lum("ffcf7a", 0.5, tex=1)

BX, BY, BW, BD, BH = 62.0, 180.0, 40.0, 30.0, 148.0  # башня банка: середина, фасад, ширина, глубина, высота
FL_, NC = 3.6, 16  # этаж и число окон по фасаду
NF = int(BH / FL_)
D29 = (17, 26)  # этажи, которые занимает «29»
D500 = (29, 34)
JM = 36  # этаж с комнатой, где стоит герой


# ------------------------------------------------------------ фасады
def grid(w, h, sx, sz, ww, wh, seed, lit, x0=None, z0=None):
    """Окна фасада: (x, z, ширина, высота, горит)."""
    q = rnd(seed)
    n = int(w / sx)
    x0 = (w - n * sx) / 2 + (sx - ww) / 2 if x0 is None else x0
    z0 = (sz - wh) / 2 if z0 is None else z0
    return [(x0 + i * sx, z0 + j * sz, ww, wh, q.random() < lit) for j in range(int(h / sz)) for i in range(n)]


FAC = {  # имя: ширина, высота, шаг, этаж, окно, доля света
    "st0": (60, 40, 3.3, 4.0, 1.5, 2.3, 11, 0.34),
    "st1": (60, 40, 3.0, 3.6, 1.4, 2.0, 12, 0.30),
    "st2": (60, 40, 3.75, 4.0, 1.9, 2.4, 13, 0.28),
    "st3": (60, 40, 2.6, 5.0, 1.15, 3.2, 14, 0.38),
}


def facade(k):
    w, h, sx, sz, ww, wh, seed, lit = FAC[k]

    def f(c):
        c.translate(0, h)
        c.scale(1, -1)
        base, dark, li = (("e8b088", "c98f78", "ffd6ac"), ("dd9c84", "bd7e76", "f8c6a4"), ("cfa79c", "ae8890", "eccab8"), ("efbf8e", "cf9c7c", "ffdfb0"))[int(k[2])]
        c.drawRect(skia.Rect.MakeWH(w, h), pt(base))
        for j in range(int(h / sz) + 1):  # пояса
            c.drawRect(skia.Rect.MakeXYWH(0, j * sz - 0.12, w, 0.24), pt(dark, 0.9 if j % 3 else 1))
            if j % 3 == 0:
                c.drawRect(skia.Rect.MakeXYWH(0, j * sz + 0.12, w, 0.35), pt(li))
        for x, z, a, b, on in grid(*FAC[k]):
            if k == "st3":  # лопатки высотки
                c.drawRect(skia.Rect.MakeXYWH(x - 0.62, z - 1.0, 0.5, b + 2.0), pt(li))
            c.drawRect(skia.Rect.MakeXYWH(x - 0.22, z - 0.22, a + 0.44, b + 0.44), pt(li))
            c.drawRect(skia.Rect.MakeXYWH(x, z, a, b), pt("3a4488"))
            c.drawRect(skia.Rect.MakeXYWH(x, z + b * 0.55, a, b * 0.45), pt("5a68b0"))
            c.drawRect(skia.Rect.MakeXYWH(x + a / 2 - 0.06, z, 0.12, b), pt(li))

    return f


def lights(k):
    w, h, *_ = FAC[k]

    def f(c):
        c.translate(0, h)
        c.scale(1, -1)
        q = rnd(FAC[k][6] + 50)
        for x, z, a, b, on in grid(*FAC[k]):
            if on:
                col = ("ffd873", "ffe6a0", "ffc25e", "ffe9b8")[q.integers(0, 4)]
                c.drawRect(skia.Rect.MakeXYWH(x, z, a / 2 - 0.05, b), pt(col))
                c.drawRect(skia.Rect.MakeXYWH(x + a / 2 + 0.05, z, a / 2 - 0.05, b), pt(col))
                if q.random() < 0.25:
                    c.drawRect(skia.Rect.MakeXYWH(x, z + b * 0.4, a / 2 - 0.05, b * 0.6), pt("ff9e56"))

    return f


def digits(s, w, h, face, cap):
    """Цифры на окнах: светлые, тёплый переход сверху вниз."""

    def f(c):
        k = min(1.0, (w - 1.2) / lwid(s, cap, face))
        g = lin(0, h / 2 - cap * k / 2, 0, h / 2 + cap * k / 2, ["fff8dc", "ffe08a", "ffb84a"])
        c.save()
        c.translate(w / 2, h / 2)
        c.scale(k * 0.98, 1)
        fn = kit.font(face, 100)
        q = cap / abs(fn.getMetrics().fCapHeight)
        c.translate(0, cap / 2)
        c.scale(q, q)
        c.translate(-fn.measureText(s) / 2, 0)
        p = fn.getPath
        path = skia.Path()
        x = 0
        G = fn.textToGlyphs(s)
        for gl, wd in zip(G, fn.getWidths(G)):
            r = fn.getPath(gl)
            if r:
                path.addPath(r, x, 0)
            x += wd
        c.drawPath(path, pt("fff0c0"))
        c.restore()
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=g, mode="SrcIn"))

    return f


def manlook(c):
    """Комната за окном 10 на 7.2: свет, полки, герой спиной к лампе."""
    c.drawRect(skia.Rect.MakeWH(10, 7.2), pt(sh=lin(0, 0, 0, 7.2, ["ffe9a8", "ffcf72", "f09a4c"])))
    for x in (0.6, 8.0):
        c.drawRect(skia.Rect.MakeXYWH(x, 1.6, 1.4, 5.6), pt("d88a48"))
        for i in range(4):
            c.drawRect(skia.Rect.MakeXYWH(x + 0.1, 1.9 + i * 1.3, 1.2, 0.9), pt("f8bc68"))
            for j in range(4):
                c.drawRect(skia.Rect.MakeXYWH(x + 0.16 + j * 0.28, 2.15 + i * 1.3, 0.2, 0.65), pt(("b0503c", "3a5a9c", "c8783c", "4a4a88")[(i + j) % 4]))
    c.drawPath(ell(5, 0.2, 1.4, 0.5), pt("fff8dc"))


def suitman(c):
    """Силуэт в пиджаке, руки в карманах, 3 на 6.4."""
    p = pt("0b1030")
    c.drawPath(kit.curve([(1.17, 0.40), (1.16, 0.70), (1.27, 0.96), (1.50, 1.08), (1.73, 0.96), (1.84, 0.70), (1.83, 0.40)]), pt("0b1030", 1, 0.02))
    c.drawPath(ell(1.5, 0.60, 0.34, 0.48), p)
    c.drawPath(ell(1.5, 0.38, 0.38, 0.33), p)
    c.drawPath(ell(1.62, 0.22, 0.27, 0.19), p)
    for x in (1.13, 1.87):
        c.drawPath(ell(x, 0.63, 0.06, 0.11), p)
    c.drawPath(poly([(1.34, 0.92), (1.66, 0.92), (1.72, 1.27), (2.26, 1.42), (2.48, 1.70), (2.66, 2.62), (2.44, 3.36), (2.20, 3.28), (2.24, 3.66), (2.14, 6.28), (2.36, 6.40), (1.68, 6.40), (1.58, 4.05), (1.42, 4.05), (1.32, 6.40), (0.64, 6.40), (0.86, 6.28), (0.76, 3.66), (0.80, 3.28), (0.56, 3.36), (0.34, 2.62), (0.52, 1.70), (0.74, 1.42), (1.28, 1.27)]), p)
    q = pt("000000", 1, mode="Clear")
    for s in (-1, 1):  # просвет между рукой и телом
        c.drawPath(poly([(1.5 + s * 0.80, 2.05), (1.5 + s * 0.93, 2.60), (1.5 + s * 0.76, 3.02)]), q)


# ------------------------------------------------------------ небо и земля
def dusk():
    w, h, k = 5760, 1360, 16.0
    a = np.zeros((h, w, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    Y = lambda el: (78 - el) * k
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, Y(78), 0, Y(0), ["0c1444", "1c2a78", "4a4aa4", "a662a6", "f08a86", "ffbf86"], [0, 0.40, 0.66, 0.84, 0.945, 1])))
    q = rnd(21)
    for _ in range(260):
        x, y = q.uniform(0, w), Y(q.uniform(30, 78))
        c.drawCircle(x, y, q.uniform(0.8, 2.2), pt("ffffff", q.uniform(0.3, 0.9)))
    for i in range(46):  # плоские облака, снизу подсвечены
        x, el, L = q.uniform(0, w), q.uniform(5, 27), q.uniform(160, 520)
        y, t = Y(el), q.uniform(9, 22)
        col, lo = ("7a56a8", "ff9e8e") if el < 15 else ("4c4aa0", "c878b0")
        for dx, dy, l in ((0, 0, 1), (q.uniform(-0.3, 0.3), -0.9, 0.55), (q.uniform(-0.3, 0.3), 0.9, 0.6)):
            c.drawPath(rr(x + dx * L - L * l / 2, y + dy * t - t / 2, L * l, t, t / 2), pt(col, 0.75))
            c.drawPath(rr(x + dx * L - L * l / 2 + 10, y + dy * t + t * 0.18, L * l - 20, t * 0.32, t * 0.16), pt(lo, 0.85))
    c.drawRect(skia.Rect.MakeLTRB(0, Y(0), w, h), pt(sh=lin(0, Y(0), 0, Y(-2.6), ["ffbf86", "c98098", "9664a8"], [0, 0.45, 1])))
    s.flushAndSubmit()
    return a[..., :3].copy(), (180.0, 78.0, k)


RW, SW = 15.0, 23.0  # половина проезжей части, край тротуара


def land_(n=4200, w=1400.0):
    """Земля города: асфальт, тротуары, дворы, площадь перед банком. И карта мокрого."""
    k = n / w
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, k)
    c.translate(w / 2, w / 2)
    c.scale(1, -1)
    c.drawRect(skia.Rect.MakeLTRB(-w, -w, w, w), pt("4a4a8c"))
    q = rnd(8)
    for _ in range(900):
        x, y, r = q.uniform(-w / 2, w / 2), q.uniform(-w / 2, w / 2), q.uniform(6, 26)
        c.drawRect(skia.Rect.MakeXYWH(x, y, r, r * q.uniform(0.5, 1.6)), pt(("43508c", "54508f", "3f5a86", "5a5494")[q.integers(0, 4)]))
    for y in (-420, -210, 40, 300, 520):  # поперечные улицы
        c.drawRect(skia.Rect.MakeLTRB(-w, y - 9, w, y + 9), pt("34386f"))
    for x in (-190, 190, 360, -380):
        c.drawRect(skia.Rect.MakeLTRB(x - 8, -w, x + 8, w), pt("34386f"))
    c.drawRect(skia.Rect.MakeLTRB(-SW, -w, SW, w), pt("7a70a8"))
    c.drawRect(skia.Rect.MakeLTRB(-RW, -w, RW, w), pt("2c3068"))
    c.drawRect(skia.Rect.MakeLTRB(SW, 62, 118, BY), pt("7a70a8"))  # площадь
    for i in range(12):
        c.drawLine(SW + i * 8, 62, SW + i * 8, BY, pt("5f588f", 1, 0.3))
        c.drawLine(SW, 62 + i * 10, 118, 62 + i * 10, pt("5f588f", 1, 0.3))
    s.flushAndSubmit()
    g = a[..., :3].copy()
    # мокрое: проезжая часть блестит вся, лужи сильнее
    m = 1500
    W_ = np.zeros((m, m, 4), "u1")
    s = skia.Surface(W_, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(m / 300.0, m / 300.0)  # x −150..150, y −50..250
    c.clear(skia.ColorSetARGB(255, 30, 30, 30))
    X = lambda x: x + 150
    Yy = lambda y: 250 - y
    c.drawRect(skia.Rect.MakeLTRB(X(-SW), 0, X(SW), 300), pt("6a6a6a"))
    c.drawRect(skia.Rect.MakeLTRB(X(-RW), 0, X(RW), 300), pt("a8a8a8"))
    for _ in range(150):
        x, y = q.uniform(-SW, SW), q.uniform(-50, 250)
        c.drawPath(ell(X(x), Yy(y), q.uniform(0.8, 3.2), q.uniform(2.0, 9.0)), pt("f0f0f0", 0.8))
    s.flushAndSubmit()
    return g, (-w / 2, w / 2, k), W_[..., 0].copy(), (-150.0, 250.0, m / 300.0, 0.10)


# ------------------------------------------------------------ дома
def wallq(g, tx, k, o, x, w, h, m):
    """Стена с рисунком фасада: o — левый низ, x — вправо."""
    fw, fh = FAC[k][0], FAC[k][1]
    nx, nz = max(1, math.ceil(w / fw - 0.02)), max(1, math.ceil(h / fh - 0.02))
    o, x = np.asarray(o, "f8"), np.asarray(x, "f8")
    up = np.array([0, 0, 1.0])
    n = np.cross(x, up)
    a, b = w / nx, h / nz
    st, sz = FAC[k][2], FAC[k][3]
    ua, ub = min(fw, max(st, round(a / st) * st)), min(fh, max(sz, round(b / sz) * sz))
    for i in range(nx):
        for j in range(nz):
            p = o + x * (i * a) + up * (j * b)
            P = [p, p + x * a, p + x * a + up * b, p + up * b]
            q = [(0, fh), (ua, fh), (ua, fh - ub), (0, fh - ub)]
            g.face(P, m, tx.uv(k, *q))
            g.face([r + n * 0.12 for r in P], LITW, tx.uv(k + "L", *q))


def block(g, tx, x0, y0, x1, y1, h, k="st0", v=0, roof=ROOF, cor=True, z=0.0, sides="ФЛПЗ"):
    """Дом: четыре стены, карниз, крыша. Ф — фасад к −y, Л — к −x, П — к +x, З — к +y."""
    m = STONE[v]
    w, d = x1 - x0, y1 - y0
    if "Ф" in sides:
        wallq(g, tx, k, (x0, y0, z), (1, 0, 0), w, h, m)
    if "П" in sides:
        wallq(g, tx, k, (x1, y0, z), (0, 1, 0), d, h, m)
    if "З" in sides:
        wallq(g, tx, k, (x1, y1, z), (-1, 0, 0), w, h, m)
    if "Л" in sides:
        wallq(g, tx, k, (x0, y1, z), (0, -1, 0), d, h, m)
    e = 0.9 if cor else 0.2
    g.box(((x0 + x1) / 2, (y0 + y1) / 2, z + h + 0.55), (w + 2 * e, d + 2 * e, 1.1), STON[v])
    if roof is not None:
        r = min(w, d) * 0.22
        g.loft([(x0 + 0.5, y0 + 0.5, z + h + 1.1), (x1 - 0.5, y0 + 0.5, z + h + 1.1), (x1 - 0.5, y1 - 0.5, z + h + 1.1), (x0 + 0.5, y1 - 0.5, z + h + 1.1)], [(x0 + r, y0 + r, z + h + 1.1 + r * 0.55), (x1 - r, y0 + r, z + h + 1.1 + r * 0.55), (x1 - r, y1 - r, z + h + 1.1 + r * 0.55), (x0 + r, y1 - r, z + h + 1.1 + r * 0.55)], roof, False, True)


def highrise(g, tx, x, y, s=1.0, v=3):
    """Сталинская высотка: крылья, ярусы, башенки, шпиль, звезда."""
    k = "st3"
    b = lambda dx, dy, w, d, h, z=0.0, r=None: block(g, tx, x + (dx - w / 2) * s, y + (dy - d / 2) * s, x + (dx + w / 2) * s, y + (dy + d / 2) * s, h * s, k, v, r, True, z * s)
    b(0, 8, 118, 22, 38)
    b(-50, 0, 20, 34, 52)
    b(50, 0, 20, 34, 52)
    b(0, 2, 62, 32, 78)
    b(0, 2, 44, 28, 34, 79)
    b(0, 2, 30, 24, 26, 114)
    b(0, 2, 20, 18, 16, 141)

    def turret(dx, dy, z, r, h):
        M = T_(x + dx * s, y + dy * s, z * s) @ S_(s)
        for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            g.box((a * r * 0.7, c * r * 0.7, h * 0.35), (r * 0.34, r * 0.34, h * 0.7), STON[v], M)
        g.box((0, 0, h * 0.72), (r * 2, r * 2, h * 0.08), STON[v], M)
        g.loft([(-r * 0.8, -r * 0.8, h * 0.76), (r * 0.8, -r * 0.8, h * 0.76), (r * 0.8, r * 0.8, h * 0.76), (-r * 0.8, r * 0.8, h * 0.76)], [(-0.1, -0.1, h * 1.5), (0.1, -0.1, h * 1.5), (0.1, 0.1, h * 1.5), (-0.1, 0.1, h * 1.5)], STON[v], M=M)

    for sx in (-1, 1):
        for dy in (-11, 11):
            turret(sx * 50, dy, 53, 5.0, 13)
            turret(sx * 26, dy + 2, 79, 4.4, 12)
            turret(sx * 18, dy * 0.95 + 2, 114, 3.6, 10)
            turret(sx * 11.5, dy * 0.8 + 2, 141, 2.8, 8)
    M = T_(x, y + 2 * s, 158 * s) @ S_(s)
    g.lathe([(8.2, 0), (8.2, 3), (6.0, 4.5), (5.2, 14), (3.8, 16), (3.4, 24), (0.55, 56), (0.35, 60)], STON[v], M, 8, 20)
    g.lathe([(0.62, 26), (0.62, 58)], GOLDR, M, 8)
    g.lathe([(3.5, 24.0), (0.66, 56)], GOLDR, M, 8, 20)
    for a in (0, 180):
        g.star(4.6, STARL, M @ T_(0, -0.05 if a == 0 else 0.05, 63.5) @ (np.eye(4) if a == 0 else R_("z", 180)) @ fr((0, 0, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0)))


def skyscraper(g, x, y, w, d, h, kind, seed, tw=0.0, nf=None):
    """Стеклянная башня вдали: окна панелями, часть горит."""
    q = rnd(seed)
    nz = nf or max(6, int(h / 9))
    nx, ny = max(3, int(w / 7)), max(3, int(d / 7))
    R = []
    for j in range(nz + 1):
        a = rad_(tw * j / nz)
        s = 1.0
        P = [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]
        R.append([(x + (px * cos(a) - py * sin(a)) * s, y + (px * sin(a) + py * cos(a)) * s, h * j / nz) for px, py in P])
    for j in range(nz):
        for f, n in ((0, nx), (1, ny), (2, nx), (3, ny)):
            A, B, C, D = (np.array(R[j][f]), np.array(R[j][(f + 1) % 4]), np.array(R[j + 1][(f + 1) % 4]), np.array(R[j + 1][f]))
            for i in range(n):
                u, v = i / n, (i + 1) / n
                e = 0.10 / n
                m = GLIT[q.integers(0, 3)] if q.random() < 0.20 else GLASS[q.integers(0, 4)] if kind == 0 else CITYT[kind]
                g.face([A + (B - A) * (u + e), A + (B - A) * (v - e), D + (C - D) * (v - e), D + (C - D) * (u + e)], m)
        g.loft([tuple(np.array(p) * [1, 1, 1]) for p in R[j]], [(p[0], p[1], p[2] + 0.9) for p in R[j]], FRAMED)
    g.face(R[-1], ROOF)


def tree(g, x, y, h, s):
    q = rnd(s)
    g.lathe([(0.16, 0), (0.12, h * 0.5)], TRNK, T_(x, y, 0), 5)
    m = TREEM[q.integers(0, 2)]
    for dx, dy, dz, r in ((0, 0, 0.66, 0.30), (0.16, 0.05, 0.52, 0.22), (-0.16, -0.06, 0.55, 0.22)):
        P = [(0, -r * h)] + [(r * h * cos(t), r * h * sin(t)) for t in (-0.7, 0.2, 0.9)] + [(0, r * h)]
        g.lathe(P, m, T_(x + dx * h, y + dy * h, dz * h) @ R_("z", q.uniform(0, 60)), 6, 10)


def lamps(g, y0, y1, st=34.0):
    """Фонари с двух сторон."""
    for y in np.arange(y0, y1, st):
        for sx in (-1, 1):
            x = sx * (RW + 1.4)
            g.tube([(x, y, 0), (x, y, 8.6), (x - sx * 0.5, y, 9.6), (x - sx * 2.6, y, 10.0)], 0.12, POLEM, 6)
            g.box((x, y, 0.5), (0.5, 0.5, 1.0), POLEM)
            g.box((x - sx * 3.0, y, 10.0), (1.5, 0.5, 0.22), POLEM)
            g.box((x - sx * 3.0, y, 9.84), (1.3, 0.42, 0.14), BULB)


def lanes(g, y0, y1):
    for x in (-RW + 0.4, RW - 0.4):
        g.box((x, (y0 + y1) / 2, 0.006), (0.16, y1 - y0, 0.012), LANE)
    for x in (-0.32, 0.32):
        g.box((x, (y0 + y1) / 2, 0.006), (0.16, y1 - y0, 0.012), LANE)
    for x in (-11.2, -7.6, -4.0, 4.0, 7.6, 11.2):
        for y in np.arange(y0, y1, 9.0):
            g.box((x, y, 0.006), (0.15, 3.4, 0.012), LANE)
    for sx in (-1, 1):
        g.box((sx * (RW + 0.15), (y0 + y1) / 2, 0.09), (0.3, y1 - y0, 0.18), CURB)


def smallcar(m):
    """Машина потока: кузов, стёкла, огни. Едет в +y."""
    g = Geo()
    P = lambda L: [(y, z) for y, z in L]
    M = fr((0, 0, 0), (0, 1, 0), (1, 0, 0), (0, 0, 1))
    g.prism([(-2.2, 0.35), (2.2, 0.35), (2.25, 0.75), (1.3, 0.92), (-2.15, 0.98), (-2.28, 0.7)], -0.88, 0.88, m, M)
    g.loft([(-0.78, -1.75, 0.95), (0.78, -1.75, 0.95), (0.78, 1.0, 0.92), (-0.78, 1.0, 0.92)], [(-0.62, -1.05, 1.44), (0.62, -1.05, 1.44), (0.62, 0.15, 1.44), (-0.62, 0.15, 1.44)], CARG)
    g.face([(-0.62, -1.05, 1.445), (0.62, -1.05, 1.445), (0.62, 0.15, 1.445), (-0.62, 0.15, 1.445)], m)
    for sx in (-1, 1):
        g.box((sx * 0.62, -2.26, 0.74), (0.44, 0.06, 0.18), TAIL)
        g.box((sx * 0.62, 2.22, 0.66), (0.42, 0.08, 0.16), HEAD)
        for y in (-1.35, 1.4):
            g.lathe([(0, -0.1), (0.33, -0.1), (0.33, 0.1), (0, 0.1)], CARG, T_(sx * 0.84, y, 0.33) @ R_("y", 90), 12)
    return g.done()


# ------------------------------------------------------------ башня банка
def panes(tx):
    """Окна фасада и боков; номер краски каждой панели можно менять по времени."""
    g = Geo()
    q = rnd(77)
    base, info = [], []
    w = BW / NC
    x0 = BX - BW / 2
    z29, h29 = D29[0] * FL_, (D29[1] - D29[0]) * FL_
    z50, h50 = D500[0] * FL_, (D500[1] - D500[0]) * FL_
    for j in range(2, NF):
        for i in range(NC):
            a, b = x0 + i * w + 0.14, x0 + (i + 1) * w - 0.14
            z, y = j * FL_ + 0.52, (j + 1) * FL_
            uv, k = None, 0
            for n, (f0, f1), zz, hh, nm in ((1, D29, z29, h29, "d29"), (2, D500, z50, h50, "d500")):
                if f0 <= j < f1:
                    k = n
                    uv = tx.uv(nm, (a - x0, hh - (z - zz)), (b - x0, hh - (z - zz)), (b - x0, hh - (y - zz)), (a - x0, hh - (y - zz)))
            g.face([(a, BY, z), (b, BY, z), (b, BY, y), (a, BY, y)], 0, uv)
            lit = q.random() < (0.10 if k else 0.17)
            base += [GLIT[q.integers(0, 4)] if lit else GLASS[q.integers(0, 4)]] * 2
            info += [(k, i / NC, j, q.random())] * 2
    n = 12
    w = BD / n
    for sx, xx in ((-1, x0), (1, x0 + BW)):
        for j in range(2, NF):
            for i in range(n):
                a, b = BY + i * w + 0.14, BY + (i + 1) * w - 0.14
                z, y = j * FL_ + 0.52, (j + 1) * FL_
                P = [(xx, b, z), (xx, a, z), (xx, a, y), (xx, b, y)] if sx < 0 else [(xx, a, z), (xx, b, z), (xx, b, y), (xx, a, y)]
                g.face(P, 0)
                base += [GLIT[q.integers(0, 4)] if q.random() < 0.17 else GLASS[q.integers(0, 4)]] * 2
                info += [(0, 0, j, 0)] * 2
    r = g.done()
    return r, np.array(base), np.array(info)


def frame3(tx):
    """Каркас башни: стойки, перекрытия, низ, крыша, вывеска, мачта."""
    g = Geo()
    x0, H_ = BX - BW / 2, NF * FL_
    for i in range(NC + 1):
        big = i % 4 == 0
        for z0, z1 in ((7.2, H_ + 0.0),) if not 6 < i < 10 else ((7.2, JM * FL_ + 0.4), ((JM + 2) * FL_, H_)):  # перед комнатой героя стекло целое
            g.box((x0 + i * BW / NC, BY - (0.45 if big else 0.22), (z0 + z1) / 2), (0.5 if big else 0.22, 0.9 if big else 0.44, z1 - z0), FRAME)
    for i in range(13):
        big = i % 4 == 0
        for xx, s in ((x0, -1), (x0 + BW, 1)):
            g.box((xx + s * (0.45 if big else 0.22), BY + i * BD / 12, H_ / 2 + 3.6), (0.9 if big else 0.44, 0.5 if big else 0.22, H_ - 7.2), FRAME)
    for j in range(2, NF + 1):
        z = j * FL_ + 0.24
        for a, b in ((x0, x0 + BW),) if j != JM + 1 else ((x0, BX - 5), (BX + 5, x0 + BW)):
            g.box(((a + b) / 2, BY - 0.12, z), (b - a, 0.24, 0.52), FRAMED)
        for xx, s in ((x0, -1), (x0 + BW, 1)):
            g.box((xx + s * 0.12, BY + BD / 2, z), (0.24, BD, 0.52), FRAMED)
    # низ: колонны и светлый вестибюль
    g.box((BX, BY + BD / 2, 3.6), (BW - 5, BD - 5, 7.2), GLIT[1])
    for i in range(9):
        g.box((x0 + 0.8 + i * (BW - 1.6) / 8, BY + 0.6, 3.6), (1.1, 1.1, 7.2), FRAME)
    g.box((BX, BY - 2.2, 6.4), (16, 6.4, 0.6), FRAMED)
    g.box((BX, BY + BD / 2, 7.1), (BW + 1, BD + 1, 0.8), FRAMED)
    # крыша
    g.box((BX, BY + BD / 2, H_ + 0.9), (BW + 1.6, BD + 1.6, 1.4), FRAME)
    g.box((BX, BY + BD / 2 + 2, H_ + 4.4), (BW - 10, BD - 8, 5.6), FRAMED)
    g.lathe([(0.9, 0), (0.6, 14), (0.25, 30), (0, 30)], FRAME, T_(BX + 9, BY + BD / 2 + 2, H_ + 7), 8)
    g.box((BX + 9, BY + BD / 2 + 2, H_ + 37.4), (0.9, 0.9, 0.9), TAIL)
    t = text3("МЕГАПОЛИС", BLACK(), 4.4, 0.8, SIGNL, SIGNS, 0.04)
    k = min(1.0, (BW - 4) / t.w)
    d = t.done()
    M = T_(BX, BY - 0.4, H_ + 2.2) @ S_(k)
    g.add(d["V"], d["T"], d["G"], d["N"], d["U"], M)
    for i in range(7):
        g.box((x0 + 4 + i * (BW - 8) / 6, BY + 0.8, H_ + 3.4), (0.2, 0.2, 5.0), FRAMED)
    return g.done()


_C = {}


def init():
    if _C:
        return _C
    tx = Tex(4096, 5200)
    for k in FAC:
        w, h = FAC[k][:2]
        tx.add(k, w, h, facade(k), 20, bg="e0a888")
        tx.add(k + "L", w, h, lights(k), 20)
    w29, w50 = BW, BW
    tx.add("d29", BW, (D29[1] - D29[0]) * FL_, digits("29", BW, (D29[1] - D29[0]) * FL_, BLACK(), 27.0), 40)
    tx.add("d500", BW, (D500[1] - D500[0]) * FL_, digits("500 000 €", BW, (D500[1] - D500[0]) * FL_, kit.face("new/SofiaSansExtraCondensed[wght].ttf", 900), 13.4), 60)
    tx.add("room", 10, 7.2, manlook, 90)
    tx.add("man", 3, 6.4, suitman, 130)
    _C["tx"] = tx
    a = tx.done()
    g, gp, wm, wp = land_()
    sk, skp = dusk()
    _C["pl"] = Place(a, g, gp, sk, skp, L=(-0.62, -0.62, 0.48), fog=(150, 100, 168, 120.0, 620.0, 0.62, 150.0), GW=wm, gw=wp, wet=0.0, hgt=170.0, dark=0.62, bias=0.12, far=2500.0)
    _C["wet"] = Place(a, g, gp, sk, skp, L=(-0.62, -0.62, 0.48), fog=(150, 100, 168, 120.0, 620.0, 0.62, 150.0), GW=wm, gw=wp, wet=0.92, hgt=60.0, dark=0.62, bias=0.12, far=2500.0)
    _C["panes"], _C["pb"], _C["pi"] = panes(tx)
    _C["frame"] = frame3(tx)
    G = Geo()
    q = rnd(31)
    # проспект: сталинки по сторонам; справа перед банком площадь
    y = -330.0
    i = 0
    while y < 560:
        L = q.uniform(52, 78)
        for sx in (-1, 1):
            if sx > 0 and y + L > 50 and y < BY + BD + 12:
                continue
            h, d = q.uniform(26, 38), 20
            x0, x1 = (SW + 2, SW + 2 + d) if sx > 0 else (-SW - 2 - d, -SW - 2)
            block(G, tx, x0, y, x1, y + L - 9, h, f"st{(i + (sx > 0)) % 3}", (i + 2 * (sx > 0)) % 4, ROOFG if (i + sx) % 3 == 0 else ROOF, sides="ФЗ" + ("Л" if sx > 0 else "П"))
        y += L
        i += 1
    # кварталы за ними
    for _ in range(260):
        x, y = q.uniform(-560, 560), q.uniform(-600, 680)
        w, d, h = q.uniform(24, 58), q.uniform(16, 26), q.uniform(16, 46)
        if abs(x) < 78 or (20 < x < 140 and 30 < y < 240) or abs(x) - w / 2 < 52:
            continue
        block(G, tx, x - w / 2, y - d / 2, x + w / 2, y + d / 2, h, f"st{q.integers(0, 3)}", q.integers(0, 4), ROOF if q.random() < 0.7 else ROOFG, cor=False)
    for _ in range(620):  # дальние кварталы
        r, a_ = q.uniform(560, 1500), q.uniform(0, 2 * pi)
        x, y = r * cos(a_), r * sin(a_)
        w, d, h = q.uniform(30, 90), q.uniform(18, 34), q.uniform(16, 58)
        if abs(x) < 60:
            continue
        block(G, tx, x - w / 2, y - d / 2, x + w / 2, y + d / 2, h, f"st{q.integers(0, 3)}", q.integers(0, 4), None, cor=False, sides="Ф" + ("Л" if x > 0 else "П") + ("З" if y < 0 else ""))
    _C["low"] = G.done()
    G = Geo()
    highrise(G, tx, 0, 640, 1.0)
    highrise(G, tx, 210, -470, 0.86, 0)
    highrise(G, tx, -330, 420, 0.7, 1)
    for a in ((-250, -430, 34, 30, 215, 0, 1, 0), (-205, -470, 30, 30, 262, 0, 2, 0), (-160, -430, 32, 28, 188, 2, 3, 0), (-300, -480, 30, 30, 240, 1, 4, 38), (-120, -500, 28, 28, 232, 0, 5, 0), (-215, -390, 26, 26, 150, 2, 6, 0), (-90, -440, 26, 22, 160, 1, 7, 0)):
        skyscraper(G, *a)
    for a in ((-300, 640, 34, 30, 215, 0, 11, 0), (-255, 690, 30, 30, 262, 0, 12, 0), (-350, 670, 30, 30, 240, 1, 14, 38), (-215, 650, 28, 28, 190, 2, 15, 0)):
        skyscraper(G, *a)
    _C["high"] = G.done()
    G = Geo()
    lamps(G, -160, 420)
    lanes(G, -200, 460)
    for y in np.arange(-160, 420, 17.0):
        for sx in (-1, 1):
            if sx > 0 and 60 < y < BY:
                continue
            tree(G, sx * (SW - 2.6), y + 8, q.uniform(5, 7.4), int(y) + 400 * sx)
    _C["street"] = G.done()
    _C["cars"] = [smallcar(m) for m in CARP]
    g = Geo()
    w = 10.0
    _C["zm"] = JM * FL_ + 0.5
    quad(g, (BX - 5, BY + 2.6, _C["zm"]), (1, 0, 0), (0, 0, 1), 10, 7.2, ROOMB, tx.full("room"))
    quad(g, (BX - 1.3, BY + 1.0, _C["zm"] - 0.1), (1, 0, 0), (0, 0, 1), 2.8, 5.9, SILH, tx.full("man"))
    _C["man"] = g.done()
    return _C


def tower(X, t=0.0, t29=None, t500=None, man=False):
    """Башня; t29 и t500 — когда загораются цифры."""
    d = init()
    G = d["pb"].copy()
    I = d["pi"]
    for k, s in ((1, t29), (2, t500)):
        if s is None:
            continue
        m = I[:, 0] == k
        on = t > s + I[:, 1] * 0.34 + I[:, 3] * 0.16
        G[m & on] = DIGIT
    if man:  # два этажа по центру — без панелей, там комната
        j, i = I[:, 2], np.round(I[:, 1] * NC)
        G[(j >= JM) & (j < JM + 2) & (i >= 6) & (i < 10) & (np.arange(len(G)) < 2 * NC * (NF - 2))] = -1
    q = d["panes"]
    ok = G >= 0
    X.add(dict(q, T=q["T"][ok], G=G[ok]))
    X.add(d["frame"])
    if man:
        X.add(d["man"])


def town(X, street=True, cars=None):
    """Весь город; cars — время, чтобы поток ехал."""
    d = init()
    X.add(d["low"]).add(d["high"])
    if street:
        X.add(d["street"])
    if cars is not None:
        q = rnd(5)
        for i in range(34):
            s = 1 if i % 2 else -1
            x = s * (5.8, 9.4, 13.0)[q.integers(0, 3)]
            v = 13 + 5 * q.random()
            y = (q.uniform(-240, 460) + s * v * cars + 240) % 700 - 240
            X.add(d["cars"][q.integers(0, 4)], T_(x, y, 0) @ R_("z", 0 if s > 0 else 180))
