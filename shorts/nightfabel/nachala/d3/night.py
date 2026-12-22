"""Ночная Москва: небо, отражения, мокрый асфальт, дома с витринами, высотка, фонари, поток машин. 1 = 1 м, проспект идёт вдоль +y."""
from lib import *
import city, wheels, towers

RW, SW = 13.0, 21.0  # край проезжей части, край тротуара
LY, LX, LZ = 32.0, 13.6, 9.7  # шаг фонарей, где стоят, высота


# ------------------------------------------------------------ небо и отражения
def nightsky(seed=8, glow=("5f86d8", "3a5cae")):
    w, h, k = 5760, 1360, 16.0
    a = np.zeros((h, w, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    X, Y = (lambda az: ((180.0 - az) % 360) * k), (lambda el: (80 - el) * k)
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, Y(80), 0, Y(0), ["040822", "0a143e", "14245e", "24408a", "3f64b4"], [0, 0.42, 0.70, 0.90, 1])))
    q = rnd(seed)
    for _ in range(760):
        el = 6 + 72 * q.random() ** 0.9
        c.drawCircle(q.uniform(0, w), Y(el), q.uniform(0.8, 2.3), pt("dbe9ff", q.uniform(0.25, 0.95)))
    for i in range(44):  # плоские облака, снизу подсвечены городом
        x, el, L = q.uniform(0, w), q.uniform(5, 30), q.uniform(200, 620)
        y, t = Y(el), q.uniform(10, 22)
        for dx, dy, l in ((0, 0, 1), (q.uniform(-0.3, 0.3), -0.9, 0.55), (q.uniform(-0.3, 0.3), 0.9, 0.62)):
            for o in (-w, 0, w):
                c.drawPath(rr(o + x + dx * L - L * l / 2, y + dy * t - t / 2, L * l, t, t / 2), pt("5b86d8", 0.20 if el > 14 else 0.32))
    mx, my = X(118), Y(33)
    for r, al in ((150, 0.07), (104, 0.12)):
        c.drawCircle(mx, my, r, pt("cfe2ff", al))
    c.drawCircle(mx, my, 62, pt("f4f8ff"))
    with clip(c, ell(mx, my, 62)):
        c.drawCircle(mx + 26, my + 14, 62, pt("b9cdf0"))
        for x, y, r in ((-24, -16, 10), (-9, 18, 7), (-37, 9, 5)):
            c.drawCircle(mx + x, my + y, r, pt("d4e0f6"))
    c.drawRect(skia.Rect.MakeLTRB(0, Y(0), w, h), pt(sh=lin(0, Y(0), 0, Y(-3), ["3f64b4", "2c4688"])))
    s.flushAndSubmit()
    return a[..., :3].copy(), (180.0, 80.0, k)


def envmap():
    """Улица вокруг, как её видно в блестящем боку машины."""
    w, h = 1440, 720
    a = np.zeros((h, w, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    Y = lambda el: (90 - el) * 4
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["101c54", "1a2f78", "3f66bc", "8db4f4", "dfeaff", "22305e", "0d1534", "060a1e"], [0, 0.25, 0.40, 0.468, 0.492, 0.505, 0.60, 1])))
    q = rnd(3)
    for i in range(70):  # дома силуэтами
        x, b = q.uniform(0, w), q.uniform(24, 60)
        t = q.uniform(8, 26)
        c.drawRect(skia.Rect.MakeLTRB(x, Y(t), x + b, Y(-1)), pt(("16255c", "1c2f70", "223a82")[i % 3], 0.92))
        for j in range(int(b / 9)):
            for l in range(int(t / 3)):
                if q.random() < 0.22:
                    c.drawRect(skia.Rect.MakeXYWH(x + 3 + j * 9, Y(t - 2 - l * 3), 5, 7), pt(("ffd27a", "ffe6a8", "9fd0ff")[q.integers(0, 3)]))
    for i in range(46):  # витрины у земли
        x = q.uniform(0, w)
        c.drawRect(skia.Rect.MakeXYWH(x, Y(3.2), q.uniform(12, 34), 12), pt(("ffd890", "ffb85a", "ff8a5a", "8fe0ff")[q.integers(0, 4)], 0.95))
    s.flushAndSubmit()
    return cv2.GaussianBlur(a[..., :3], (0, 0), 1.6)


def asphalt(n=1024, seed=5):
    """Мелкий рисунок дороги: зерно, трещины, заплатки. Середина 128."""
    a = np.full((n, n, 4), 0, "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.clear(skia.ColorSetRGB(128, 128, 128))
    q = rnd(seed)
    for _ in range(26):
        x, y, r = q.uniform(0, n), q.uniform(0, n), q.uniform(40, 170)
        P = [(r * q.uniform(0.7, 1.1) * cos(t), r * q.uniform(0.35, 0.6) * sin(t)) for t in np.linspace(0, 2 * pi, 10)[:-1]]
        for dx in (-n, 0, n):
            for dy in (-n, 0, n):
                c.drawPath(kit.curve([(x + dx + a_, y + dy + b_) for a_, b_ in P], True), pt("6e6e6e" if _ % 2 else "949494", 0.45))
    for _ in range(3600):
        x, y = q.uniform(0, n), q.uniform(0, n)
        c.drawCircle(x, y, q.uniform(0.8, 2.6), pt("c8c8c8" if q.random() < 0.5 else "505050", q.uniform(0.3, 0.8)))
    for _ in range(14):  # короткие трещины
        P = [(q.uniform(0, n), q.uniform(0, n))]
        for i in range(3):
            P.append((P[-1][0] + q.uniform(-16, 16), P[-1][1] + q.uniform(8, 26)))
        c.drawPath(kit.curve(P), pt("6a6a6a", 0.55, 1.4))
    s.flushAndSubmit()
    return a[..., 0].copy()


EVM = None


def dress(pl, lamps=True, wet=0.9, smear=0.020, lampx=0.0):
    """Общий вид ночи: отражения, асфальт, фонари в лаке."""
    global EVM
    if EVM is None:
        EVM = envmap()
    pl.EV = EVM
    pl.lg = np.array([LZ, LX - 2.4, LY, 0.0, 1.5, 3.2, 0.95 if lamps else 0.0, lampx], "f8")
    pl.GD, pl.gd = asphalt(), np.array([128.0, 0.34, 46.0])
    pl.wet, pl.smear = wet, smear
    return pl


# ------------------------------------------------------------ краски ночи
NST = [mat2(*c, tex=1, hiw=0.25, line=0.55) for c in (("8ea6e0", "5f78bc", "1c2a62", "0a1134", "dbe6ff", "3f5cae"), ("7f95d4", "53699f", "1a265a", "0a1134", "cddaff", "3a55a4"), ("9a9fdc", "6a6fae", "241f5c", "0f0c30", "e4e0ff", "4a55a8"))]
NSO = [mat2(*c, hiw=0.4, line=0.55) for c in (("9fb6ee", "6d86ca", "202f6a", "0a1134", "dbe6ff", "3f5cae"), ("8ea4e0", "5f77b4", "1e2b62", "0a1134", "cddaff", "3a55a4"), ("a9aee8", "777cbc", "282366", "0f0c30", "e4e0ff", "4a55a8"))]
GST = mat2("ffb43c", "ff9c22", "a0501e", "4a1f24", "fff0c8", "e08a3c", tex=1, hiw=0.4, line=0.45, glow=0.0)
GSO = mat2("ffd050", "ffae2e", "b8621e", "4a1f24", "fff6d8", "e8953f", hiw=0.7, line=0.45)
STRIP = lum("ffe2a0", 0.9)
NROOF = mat2("6a80c0", "46599a", "18235a", "0a1030", "b9caf8", "3a55a4", hiw=0.4)
SHOPS = lum("ffffff", 0.55, tex=1)
NTREE = [mat2(*c, line=0.35, hiw=0.25) for c in (("6fa88c", "3f7470", "17335a", "0a1734", "d8ffd0", "3f8a90"), ("8aa070", "5a7060", "22305a", "0f1734", "f0ffc0", "5a8a80"))]
NTRUNK = mat2("4a5688", "2f3a68", "141b40", "080c22", "9fb0e0", "3a4a80", line=0.3)
NPOLE = mat2("5b6cae", "3a4884", "161f4c", "080d28", "b9caff", "40559c", hard=0, line=0.4)
NBULB = lum("ffedc0", 1.0)
NLANE = mat2("ffffff", "dfe8ff", "8ea0d4", "4a5a90", "ffffff", "dfe8ff", line=0, hiw=0)
NCURB = mat2("9fb0e0", "7486bc", "26346c", "0c1436", "e0e8ff", "5a70b4", line=0.4)
WIREM = mat2("1a2450", "121a3c", "0a1026", "060a1c", "3a4a80", "1a2450", line=0, hiw=0)
CITYL = lum("9fe4ff", 0.8, tex=1)
RUBY = lum("ff4a3c", 1.0)


def nfacade(k):
    """Стена при луне: выступы, наличники, тёмные стёкла с отсветом."""
    w, h, sx, sz, ww, wh, seed, lit = city.FAC[k]
    gold = k == "st3"

    def f(c):
        c.translate(0, h)
        c.scale(1, -1)
        i = int(k[2])
        base, dark, li, gl, g2 = (("5f78bc", "42579a", "8ea6e0", "131c46", "24346e"), ("53699f", "3a4c84", "8298cc", "111a40", "22316a"), ("6a6fae", "4a4c8a", "9a9fd8", "161642", "2c2c6e"), ("ff9c22", "b4541c", "ffd25c", "3a1a40", "6a3050"))[i]
        c.drawRect(skia.Rect.MakeWH(w, h), pt(base))
        q = rnd(seed + 9)
        for j in range(int(h / sz) + 1):
            c.drawRect(skia.Rect.MakeXYWH(0, j * sz - 0.14, w, 0.28), pt(dark))
            if j % 3 == 0:
                c.drawRect(skia.Rect.MakeXYWH(0, j * sz + 0.14, w, 0.30), pt(li))
        for x, z, a, b, on in city.grid(*city.FAC[k]):
            if gold:
                c.drawRect(skia.Rect.MakeXYWH(x - 0.72, z - 1.2, 0.62, b + 2.6), pt(li))
                c.drawRect(skia.Rect.MakeXYWH(x - 0.10, z - 1.2, 0.16, b + 2.6), pt(dark))
            c.drawRect(skia.Rect.MakeXYWH(x - 0.20, z - 0.24, a + 0.40, b + 0.50), pt(li, 0.85))
            c.drawRect(skia.Rect.MakeXYWH(x, z, a, b), pt(gl))
            c.drawPath(poly([(x, z + b), (x + a * 0.55, z + b), (x + a * 0.05, z + b * 0.2), (x, z + b * 0.2)]), pt(g2))
            c.drawRect(skia.Rect.MakeXYWH(x + a / 2 - 0.05, z, 0.10, b), pt(li, 0.8))
            c.drawRect(skia.Rect.MakeXYWH(x, z + b * 0.66, a, 0.09), pt(li, 0.8))
            if not gold and q.random() < 0.10:  # кондиционер
                c.drawRect(skia.Rect.MakeXYWH(x + a * 0.2, z - 0.85, 0.9, 0.55), pt(li))
                c.drawCircle(x + a * 0.2 + 0.45, z - 0.57, 0.2, pt(dark))

    return f


SIGNS = (("АПТЕКА", "e8fff0", "1c8a5a", "bfffe0"), ("КНИГИ", "ffe8b0", "7a2430", "ffd890"), ("ЦВЕТЫ", "fff0f4", "c0306a", "ffc0d8"), ("БАР", "ffd23c", "1a1030", "ff9a5a"), ("КАФЕ", "fff4d8", "8a4a20", "ffd890"), ("ОБУВЬ", "e8f0ff", "2a4ab0", "cfe0ff"), ("24 ЧАСА", "ffffff", "d02834", "ffe6c0"), ("СУШИ", "fff0e0", "b02020", "ffb890"))


def shop(i):
    """Витрина 9 на 4.6: вывеска, маркиза, полки, люди тенями."""
    s, ink, bg, gl = SIGNS[i]

    def f(c):
        q = rnd(40 + i)
        c.drawRect(skia.Rect.MakeWH(9, 4.6), pt("141c44"))
        c.drawRect(skia.Rect.MakeXYWH(0.2, 0.15, 8.6, 1.05), pt(bg))
        lab(c, s, 4.5, 0.68, 0.62, BLACK(), pt(ink))
        for x, b in ((0.3, 3.3), (5.4, 3.3)):
            c.drawRect(skia.Rect.MakeXYWH(x, 1.5, b, 2.6), pt(sh=lin(0, 1.5, 0, 4.1, [cmix(gl, "ffffff", 0.35), gl, cmix(gl, "c06a30", 0.35)])))
            for j in range(3):
                c.drawRect(skia.Rect.MakeXYWH(x, 2.15 + j * 0.66, b, 0.07), pt("8a4a30", 0.7))
                for l in range(int(b / 0.32)):
                    hh = q.uniform(0.2, 0.5)
                    c.drawRect(skia.Rect.MakeXYWH(x + 0.08 + l * 0.32, 2.15 + j * 0.66 - hh, 0.22, hh), pt(("b0503c", "3a5a9c", "d8a040", "4a8a70", "8a4a7a")[q.integers(0, 5)], 0.75))
            c.drawRect(skia.Rect.MakeXYWH(x + b / 2 - 0.04, 1.5, 0.08, 2.6), pt("141c44"))
        c.drawRect(skia.Rect.MakeXYWH(3.9, 1.5, 1.2, 3.1), pt("1c2654"))
        c.drawRect(skia.Rect.MakeXYWH(4.02, 1.62, 0.96, 2.9), pt(gl))
        c.drawRect(skia.Rect.MakeXYWH(4.46, 1.62, 0.07, 2.9), pt("1c2654"))

    return f


def citylight(c):
    c.drawRect(skia.Rect.MakeWH(1.3, 1.9), pt(sh=lin(0, 0, 1.3, 1.9, ["d8f6ff", "7fd0f0"])))
    c.drawCircle(0.65, 0.75, 0.36, pt("2a5ad0"))
    c.drawRect(skia.Rect.MakeXYWH(0.2, 1.3, 0.9, 0.12), pt("1a2a6a"))
    c.drawRect(skia.Rect.MakeXYWH(0.35, 1.52, 0.6, 0.09), pt("1a2a6a"))


def nground(pools=True, n=4096, w=1024.0):
    """Земля города ночью и карта мокрого."""
    k = n / w
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, k)
    c.translate(w / 2, w / 2 + 200)
    c.scale(1, -1)
    c.drawRect(skia.Rect.MakeLTRB(-w, -w, w, w * 2), pt("223064"))
    q = rnd(8)
    for _ in range(900):
        x, y, r = q.uniform(-w / 2, w / 2), q.uniform(-w / 2, w), q.uniform(6, 26)
        c.drawRect(skia.Rect.MakeXYWH(x, y, r, r * q.uniform(0.5, 1.6)), pt(("26366e", "2c3a72", "1f3a66", "2f3570")[q.integers(0, 4)]))
    for y in (-420, -210, 60, 330, 560):
        c.drawRect(skia.Rect.MakeLTRB(-w, y - 8, w, y + 8), pt("1c2550"))
    for x in (-190, 190, 360, -380):
        c.drawRect(skia.Rect.MakeLTRB(x - 8, -w, x + 8, w), pt("1c2550"))
    c.drawRect(skia.Rect.MakeLTRB(-SW, -w, SW, w), pt("4a5c9c"))
    c.drawRect(skia.Rect.MakeLTRB(-RW, -w, RW, w), pt("1b2550"))
    if pools:
        for i in range(-20, 30):
            for sx in (-1, 1):
                x, y = sx * (LX - 2.4), i * LY
                g = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0, [skia.ColorSetARGB(84, 255, 196, 120), skia.ColorSetARGB(36, 190, 140, 130), skia.ColorSetARGB(0, 120, 90, 110)], [0, 0.45, 1.0])
                c.save()
                c.translate(x - sx * 0.6, y)
                c.scale(7.5, 11.0)
                c.drawCircle(0, 0, 1, skia.Paint(Shader=g, AntiAlias=True))
                c.restore()
        for sx in (-1, 1):  # свет витрин на тротуаре
            c.drawRect(skia.Rect.MakeLTRB(min(sx * 16.5, sx * SW), -w, max(sx * 16.5, sx * SW), w), pt("ffc070", 0.16))
    s.flushAndSubmit()
    g = a[..., :3].copy()
    m = 1600
    W_ = np.zeros((m, m, 4), "u1")
    s = skia.Surface(W_, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(m / 320.0, m / 320.0)  # x −160..160, y −60..260
    c.clear(skia.ColorSetARGB(255, 60, 60, 60))
    X, Yy = (lambda x: x + 160), (lambda y: 260 - y)
    c.drawRect(skia.Rect.MakeLTRB(X(-SW), 0, X(SW), 320), pt("8a8a8a"))
    c.drawRect(skia.Rect.MakeLTRB(X(-RW), 0, X(RW), 320), pt("c0c0c0"))
    for _ in range(420):
        x, y = q.uniform(-SW, SW), q.uniform(-60, 260)
        c.drawPath(ell(X(x), Yy(y), q.uniform(0.5, 2.6), q.uniform(1.2, 7.0)), pt("ffffff" if _ % 3 else "808080", 0.6))
    s.flushAndSubmit()
    return g, (-w / 2, w / 2 + 200, k), W_[..., 0].copy(), (-160.0, 260.0, m / 320.0, 0.72)


def fronts(G, tx, sx, y0, y1, seed):
    """Первый этаж: витрины одна за другой."""
    q = rnd(seed)
    y = y0 + 1.0
    while y + 9.4 < y1:
        i = q.integers(0, len(SIGNS))
        x = sx * (SW + 1.98)
        o = (x, y, 0.15) if sx < 0 else (x, y + 9, 0.15)
        quad(G, o, (0, 1, 0) if sx < 0 else (0, -1, 0), (0, 0, 1), 9, 4.6, SHOPS, tx.full(f"shop{i}"))
        c = sx * (SW + 1.2)
        if q.random() < 0.55:  # маркиза
            G.loft([(sx * (SW + 1.98), y + 0.3, 3.55), (sx * (SW + 1.98), y + 8.7, 3.55), (sx * (SW + 0.4), y + 8.7, 2.95), (sx * (SW + 0.4), y + 0.3, 2.95)], [(sx * (SW + 1.98), y + 0.3, 3.75), (sx * (SW + 1.98), y + 8.7, 3.75), (sx * (SW + 0.4), y + 8.7, 3.02), (sx * (SW + 0.4), y + 0.3, 3.02)], AWN[q.integers(0, 3)], True, True)
        y += q.uniform(9.6, 12.5)


AWN = [mat2("ff8a6a", "d8483c", "6a1c38", "2a0c20", "ffd8b8", "e0604a"), mat2("ffe0a0", "e8a848", "7a4a38", "30182a", "fff4d0", "e0a050"), mat2("7fd8c0", "3a9a8c", "174a5a", "0a1f34", "d8fff0", "3aa0a0")]


def ntree(g, x, y, h, s):
    q = rnd(s)
    g.lathe([(0.17, 0), (0.12, h * 0.5)], NTRUNK, T_(x, y, 0), 5)
    for dx, dy, dz, r in ((0, 0, 0.68, 0.30), (0.17, 0.05, 0.54, 0.22), (-0.17, -0.06, 0.57, 0.22), (0.03, 0.15, 0.80, 0.18)):
        P = [(0, -r * h)] + [(r * h * cos(t), r * h * sin(t)) for t in (-0.7, 0.2, 0.9)] + [(0, r * h)]
        g.lathe(P, NTREE[q.integers(0, 2)], T_(x + dx * h, y + dy * h, dz * h) @ R_("z", q.uniform(0, 60)), 6, 10)


def nlamps(g, y0, y1):
    for i in range(int(math.floor(y0 / LY)), int(math.ceil(y1 / LY))):
        y = i * LY
        for sx in (-1, 1):
            x = sx * LX
            g.tube([(x, y, 0), (x, y, 8.4), (x - sx * 0.3, y, 9.3), (x - sx * 1.6, y, 9.86)], 0.10, NPOLE, 7)
            g.lathe([(0.26, 0), (0.24, 0.9), (0.12, 1.2)], NPOLE, T_(x, y, 0), 10)
            g.box((x - sx * 2.4, y, LZ + 0.16), (1.9, 0.62, 0.20), NPOLE, ch=0.05)
            g.box((x - sx * 2.4, y, LZ + 0.03), (1.6, 0.50, 0.10), NBULB)


def nlanes(g, y0, y1):
    for x in (-RW + 0.5, RW - 0.5):
        g.box((x, (y0 + y1) / 2, 0.006), (0.18, y1 - y0, 0.012), NLANE)
    for x in (-9.0, -5.4, -1.8, 1.8, 5.4, 9.0):
        for y in np.arange(y0, y1, 8.0):
            g.box((x, y, 0.006), (0.15, 3.2, 0.012), NLANE)
    for sx in (-1, 1):
        g.box((sx * (RW + 0.15), (y0 + y1) / 2, 0.09), (0.3, y1 - y0, 0.18), NCURB)


def wires(g, y0, y1):
    """Провода поперёк и вдоль: дают глубину."""
    for y in np.arange(y0, y1, LY):
        P = [(x, y + 16, 12.6 + 0.0042 * x * x) for x in np.linspace(-22, 22, 13)]
        g.tube(P, 0.022, WIREM, 4)
    for x in (-3.0, -2.4, 2.4, 3.0):
        g.tube([(x, y, 12.45 - 0.25 * sin((y / LY) * pi) ** 2) for y in np.arange(y0, y1, 8.0)], 0.02, WIREM, 4)


_N, EXTRA = {}, []  # EXTRA — рисунки сцен: fn(лист)
HY, HS = 440.0, 1.22  # где стоит высотка


def street():
    """Проспект со всем, что стоит на месте."""
    if _N:
        return _N
    tx = Tex(4096, 6200)
    for k in city.FAC:
        w, h = city.FAC[k][:2]
        tx.add(k, w, h, nfacade(k), 20, bg="5f78bc" if k != "st3" else "ff9c22")
        tx.add(k + "L", w, h, city.lights(k), 20)
    for i in range(len(SIGNS)):
        tx.add(f"shop{i}", 9, 4.6, shop(i), 60)
    tx.add("clight", 1.3, 1.9, citylight, 90)
    wheels.drawings(tx)
    towers.drawings(tx)
    for f in EXTRA:
        f(tx)
    _N["tx"] = tx
    old = city.STONE[:], city.STON[:], city.GOLDR
    city.STONE[:] = NST + [GST]
    city.STON[:] = NSO + [GSO]
    q = rnd(31)
    G, F = Geo(), Geo()
    y, i = -260.0, 0
    while y < 420:
        L = q.uniform(46, 70)
        for sx in (-1, 1):
            h, d = q.uniform(24, 40), 20
            x0, x1 = (SW + 2, SW + 2 + d) if sx > 0 else (-SW - 2 - d, -SW - 2)
            if sx > 0 and y + L > 96 and y < 236:
                continue
            city.block(G, tx, x0, y, x1, y + L - 7, h, f"st{(i + (sx > 0)) % 3}", (i + 2 * (sx > 0)) % 3, NROOF, sides="ФЗ" + ("Л" if sx > 0 else "П"))
            if -120 < y < 330:
                fronts(F, tx, sx, y, y + L - 7, 100 + i * 2 + (sx > 0))
        y += L
        i += 1
    for _ in range(150):  # кварталы за ними
        x, y = q.uniform(-330, 330), q.uniform(-330, 620)
        w, d, h = q.uniform(24, 58), q.uniform(16, 26), q.uniform(18, 52)
        if abs(x) - w / 2 < 50 or abs(x) < 110 and y > 340 or -40 < x < 170 and 60 < y < 206 or 60 < x < 118 and 214 < y < 272:
            continue
        city.block(G, tx, x - w / 2, y - d / 2, x + w / 2, y + d / 2, h, f"st{q.integers(0, 3)}", q.integers(0, 3), NROOF, cor=False)
    for _ in range(300):  # дальняя Москва до горизонта
        x, y = q.uniform(-700, 760), q.uniform(470, 1250)
        city.block(G, tx, x - 20, y - 10, x + 20, y + 10, q.uniform(18, 54), f"st{q.integers(0, 3)}", q.integers(0, 3), NROOF, cor=False)
    _N["low"], _N["front"] = G.done(), F.done()
    G = Geo()
    city.highrise(G, tx, 0, HY, HS, 3)
    for z, w, d in ((38, 119, 23), (78, 63, 33), (113, 45, 29), (140, 31, 25), (157, 21, 19)):  # подсветка карнизов
        for sy in (-1,):
            G.box((0, HY + (8 if z == 38 else 2) * HS + sy * (d / 2 + 1.2) * HS, (z + 0.4) * HS), (w * HS, 0.5, 0.7), STRIP)
    _N["high"] = G.done()
    city.STONE[:], city.STON[:] = old[0], old[1]
    G = Geo()
    nlamps(G, -130, 400)
    nlanes(G, -130, 400)
    wires(G, -96, 260)
    for y in np.arange(-120, 380, 13.0):
        for sx in (-1, 1):
            if q.random() < 0.8:
                ntree(G, sx * (SW - 3.4), y + 6, q.uniform(5.4, 8.4), int(y) + 900 * sx)
    for y in np.arange(-100, 300, 52.0):
        for sx in (-1, 1):
            quad(G, (sx * 16.2 - 0.65, y, 0.7), (1, 0, 0), (0, 0, 1), 1.3, 1.9, CITYL, tx.full("clight"))
            G.box((sx * 16.2, y + 0.09, 1.65), (1.5, 0.14, 2.1), NPOLE)
            G.box((sx * 16.2, y + 0.09, 0.3), (0.3, 0.12, 0.6), NPOLE)
    _N["street"] = G.done()
    a = tx.done()
    g, gp, wm, wp = nground()
    sk, skp = nightsky()
    _N["pl"] = dress(Place(a, g, gp, sk, skp, L=(-0.62, -0.50, 0.60), fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0), GW=wm, gw=wp, hgt=60.0, dark=0.62, bias=0.10, far=2600.0))
    towers.dress(_N["pl"], tx)
    _N["pcar"] = [wheels.paints(c) for c in ("eef2ff", "ffc62e", "c9d4f4", "3f8f8a", "b8323f", "2c3560")]
    return _N


def flow(X, t, y0=-60.0, keep=None, v0=11.0, seed=5, n=30, ahead=230.0, hole=None, eye=None, lod=34.0):
    """Поток машин той же стороны. hole — (x, y, радиус) место, которое всегда свободно."""
    d = street()
    q = rnd(seed)
    L = ahead - y0
    lanes = (-10.8, -7.2, -3.6, 3.6, 7.2, 10.8)
    for i in range(n):
        x = lanes[i % 6]
        v = v0 + 2.0 * q.random()
        y = y0 + (q.uniform(0, 1) * L * 0.25 + (i // 6) * L / (n // 6) + v * t) % L
        k = ("sedan", "wagon", "sedan", "van", "sedan")[q.integers(0, 5)]
        p = (0, 1, 2, 3, 0, 4, 1, 5, 2)[q.integers(0, 9)]
        tax = p == 1
        if hole and abs(x - hole[0]) < 2.4 and abs(y - hole[1]) < hole[2]:
            continue
        if tax and k == "van":
            k = "wagon"
        fa = eye is not None and math.hypot(x - eye[0], y - eye[1]) > lod
        wheels.car(d["tx"], X, k, T_(x, y, 0), roll=v * t / 0.32 * 57.3, paint=d["pcar"][p], sign="taxi" if tax else None, far=fa)
