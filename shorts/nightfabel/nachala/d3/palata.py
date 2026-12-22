"""Ночной коридор детской больницы: лампы гаснут от ближней к дальней, в конце дверь «РЕАНИМАЦИЯ». Метры, взгляд вдоль +y."""
from lib import *

XW, HC, YD = 1.75, 3.0, 24.0  # полуширина, потолок, дверь
LY_ = [2.4, 7.0, 11.6, 16.2, 20.8]
WUP = mat2("bfe0ea", "93bcd2", "3c5a8c", "101a44", "ffffff", "9cc4dc", line=0, hiw=0)
WLO = mat2("3fa39c", "2b7f86", "174468", "0a1a3c", "a8f0e0", "3a9090", line=0, hiw=0)
BAND = mat2("ff9a6a", "e07258", "6a3a5c", "2a1430", "ffe0c0", "f08860", line=0, hiw=0)
CEIL = mat2("a8c4de", "7c9cc4", "2c4478", "0e1840", "ffffff", "88a8cc", line=0.2, hiw=0)
LON = lum("f4fcff", 1.0)
LOFF = mat2("4a608c", "3a4e78", "1c2a54", "0c1434", "8aa0cc", "465c8c", line=0.3, hiw=0)
DOOR = mat2("f0b070", "c88450", "5c3a50", "241428", "ffe8c0", "e09860", hiw=0.6)
DFR = mat2("e8eefc", "b4c0e0", "4c5a90", "161c44", "ffffff", "b8c8ec", hiw=0.6)
MET = mat2("f0f4ff", "a8b4d8", "48548c", "161c44", "ffffff", "b0c0ec", hiw=0.8)
BIGD = mat2("dce8f8", "a8bcdc", "42548c", "141c48", "ffffff", "a8bce4", hiw=0.7)
WINL = lum("ffd98a", 0.65)
SIGNT = lum("ffffff", 0.85, tex=1)
PIC = mat2("ffffff", "e4e4f0", "7a7aa8", "2a2a54", "ffffff", "ffe0c0", tex=1, line=0.4, hiw=0)
SHEETW = mat2("ffffff", "dfe6f8", "8088b8", "2a2a54", "ffffff", "ffe0c0", hiw=0.5)
BENCH = mat2("ffc83c", "e09a28", "7a4a34", "2c1a24", "fff0b0", "f0b040", hiw=0.7)
RUBB = mat2("2a3050", "1c2040", "0c1024", "060816", "7a88c0", "343c64", hiw=0.5)
BALL = mat2("ff5a50", "d82c3c", "7a1434", "300a1e", "ffc8b8", "ff6a58", hard=0, hiw=0.9)
STR = lum("e8ecff")
LEAFG = mat2("4ac878", "2a9460", "144a50", "0a2430", "b8ffc8", "40a868", hiw=0.5)
POT = mat2("f08050", "c85a40", "5c2840", "24101e", "ffd0a8", "e07850", hiw=0.6)


def floor_():
    k = 60.0
    w, h = 4.4, 30.0
    a = np.zeros((int(h * k), int(w * k), 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, k)
    c.drawRect(skia.Rect.MakeWH(w, h), pt("7fa4c4"))
    for i in range(int(w / 0.55) + 1):
        for j in range(int(h / 0.55) + 1):
            c.drawRect(skia.Rect.MakeXYWH(i * 0.55 + 0.008, j * 0.55 + 0.008, 0.534, 0.534), pt("a6c6dc" if (i + j) % 2 else "8fb2cf"))
    for s_ in (-1, 1):
        c.drawRect(skia.Rect.MakeXYWH(w / 2 + s_ * 1.32 - 0.05, 0, 0.10, h), pt("e07258"))
    s.flushAndSubmit()
    return a[..., :3].copy(), (-w / 2, 26.0, k)


def sign_(c):
    c.drawPath(rr(0, 0, 240, 46, 7), pt("d3202e"))
    c.drawPath(rr(4, 4, 232, 38, 5), pt("ffd8d0", 1, 2.2))
    s = "РЕАНИМАЦИЯ"
    lab(c, s, 120, 23.5, 21 * min(1, 214 / lwid(s, 21, BLACK())), BLACK(), pt("ffffff"))


def kid(n):
    """Детские рисунки 60 на 44."""

    def f(c):
        c.drawRect(skia.Rect.MakeWH(60, 44), pt("fffaf0"))
        L = lambda P, col, w: c.drawPath(kit.curve(P), pt(col, 1, w))
        if n == 0:  # солнце и дом
            c.drawCircle(12, 11, 6, pt("ffc22c"))
            for i in range(8):
                a = i * pi / 4 + 0.2
                c.drawLine(12 + 8 * cos(a), 11 + 8 * sin(a), 12 + 11.5 * cos(a), 11 + 11.5 * sin(a), pt("ffc22c", 1, 1.6))
            L([(2, 37), (20, 34), (40, 36), (58, 34)], "4ab85c", 3.0)
            c.drawPath(poly([(28, 34), (28, 20), (48, 20), (48, 34)]), pt("6aa8f0"))
            c.drawPath(poly([(25, 21), (38, 9), (51, 21)]), pt("e2503c"))
            c.drawRect(skia.Rect.MakeXYWH(35, 26, 6, 8), pt("8a4a2c"))
        elif n == 1:  # клоун
            c.drawCircle(30, 23, 13, pt("ffd8b0"))
            for s in (-1, 1):
                c.drawCircle(30 + s * 14, 16, 6.5, pt("ff8a2c"))
                c.drawCircle(30 + s * 5, 20, 2, pt("2a2348"))
            c.drawCircle(30, 25, 3.6, pt("e2313c"))
            L([(22, 29), (30, 34), (38, 29)], "e2313c", 1.8)
        else:  # мама и я
            for x, h, b in ((21, 20, "e2509a"), (37, 13, "4a90e0")):
                c.drawCircle(x, 36 - h, 4.6, pt("ffd8b0"))
                c.drawPath(poly([(x - 6, 38), (x, 40 - h), (x + 6, 38)]), pt(b))
            c.drawLine(24, 28, 34, 30, pt("ffd8b0", 1, 1.8))
            c.drawPath(kit.curve([(29, 14), (24, 7), (29, 9), (34, 7)], True), pt("e2313c"))

    return f


_D = {}


def init(extra=None):
    if _D:
        return _D
    D = _D
    tx = Tex(4096, 1500)
    tx.add("sign", 240, 46, sign_, 6)
    for i in range(3):
        tx.add(f"kid{i}", 60, 44, kid(i), 6)
    for i in range(6):
        tx.add(f"n{i}", 20, 14, lambda c, i=i: (c.drawPath(rr(0, 0, 20, 14, 2), pt("2b6fb8")), lab(c, str(301 + i), 10, 7, 7, BOLD(), pt("ffffff"))), 5)
    if extra:
        extra(tx)
    D["tx"] = tx
    g = Geo()
    Y0 = -3.0
    n = 18
    st = (YD - Y0) / n
    for i in range(n):  # стены, потолок
        y0, y1 = Y0 + i * st, Y0 + (i + 1) * st
        for s in (-1, 1):
            q = lambda a, b, m, dx=0.0: g.face([(s * (XW - dx), y0, a), (s * (XW - dx), y1, a), (s * (XW - dx), y1, b), (s * (XW - dx), y0, b)][:: -s], m)
            q(1.12, HC, WUP)
            q(0.0, 0.98, WLO)
            q(0.98, 1.12, BAND, 0.004)
            g.box((s * (XW - 0.02), (y0 + y1) / 2, 0.06), (0.05, st, 0.12), DFR)
        g.face([(-XW, y1, HC), (XW, y1, HC), (XW, y0, HC), (-XW, y0, HC)][::-1] if False else [(-XW, y0, HC), (-XW, y1, HC), (XW, y1, HC), (XW, y0, HC)], CEIL)
    for i in range(6):  # двери палат
        y = 1.0 + i * 3.7
        s = -1 if i % 2 else 1
        for s in (-1, 1):
            yy = y + (0.0 if s > 0 else 1.7)
            if yy > YD - 1.6:
                continue
            g.box((s * (XW - 0.02), yy, 1.05), (0.10, 1.14, 2.10), DFR)
            g.box((s * (XW - 0.06), yy, 1.02), (0.08, 0.98, 1.98), DOOR)
            g.box((s * (XW - 0.095), yy, 1.55), (0.02, 0.36, 0.52), WINL if (i + (s > 0)) % 3 == 0 else BIGD)
            g.box((s * (XW - 0.12), yy - 0.38 * s, 1.02), (0.05, 0.14, 0.04), MET)
            x = s * (XW - 0.012)
            P = [(x, yy + 0.12 * s, 2.20), (x, yy - 0.12 * s, 2.20), (x, yy - 0.12 * s, 2.36), (x, yy + 0.12 * s, 2.36)]
            g.face(P, SIGNT, tx.full(f"n{(i * 2 + (s > 0)) % 6}"))
    for i, (s, y) in enumerate(((-1, 5.0), (1, 6.6), (-1, 12.2), (1, 14.0), (-1, 19.6), (1, 17.6))):  # рисунки детей
        for j in range(2):
            yy, z = y + 0.44 * (j - 0.5) * 1.6, 1.62 + 0.06 * ((i + j) % 2)
            x = s * (XW - 0.012)
            P = [(x, yy + 0.29 * s, z - 0.21), (x, yy - 0.29 * s, z - 0.21), (x, yy - 0.29 * s, z + 0.21), (x, yy + 0.29 * s, z + 0.21)]
            g.face(P, PIC, tx.full(f"kid{(i + j) % 3}"))
    # дверь в конце
    g.box((0, YD + 0.1, HC / 2), (2 * XW, 0.2, HC), WUP)
    g.box((0, YD - 0.02, 1.16), (2.30, 0.14, 2.36), DFR, ch=0.02)
    for s in (-1, 1):
        g.box((s * 0.545, YD - 0.09, 1.12), (1.06, 0.08, 2.18), BIGD, ch=0.015)
        g.box((s * 0.545, YD - 0.14, 1.58), (0.46, 0.02, 0.60), WINL, ch=0.0)
        g.box((s * 0.545, YD - 0.145, 0.24), (0.98, 0.02, 0.34), MET)
        g.tube([(s * 0.10, YD - 0.16, 0.92), (s * 0.10, YD - 0.20, 1.0), (s * 0.10, YD - 0.20, 1.25), (s * 0.10, YD - 0.16, 1.33)], 0.018, MET)
    quad(g, (-1.10, YD - 0.12, 2.44), (1, 0, 0), (0, 0, 1), 2.20, 0.42, SIGNT, tx.full("sign"))
    # скамейки, каталка, капельница, цветок, шарик на ручке
    for s, y in ((1, 9.4), (-1, 15.4)):
        for j in range(3):
            M = T_(s * (XW - 0.30), y + 0.56 * j, 0)
            g.box((0, 0, 0.45), (0.46, 0.48, 0.06), BENCH, M, ch=0.02)
            g.box((s * 0.20, 0, 0.72), (0.05, 0.48, 0.44), BENCH, M, ch=0.015)
        g.box((s * (XW - 0.30), y + 0.56, 0.38), (0.08, 1.70, 0.06), MET)
        for j in (0, 2):
            g.box((s * (XW - 0.30), y + 0.56 * j, 0.19), (0.40, 0.06, 0.38), MET)
    M = T_(-1.12, 8.2, 0)
    g.box((0, 0, 0.72), (0.66, 1.95, 0.10), SHEETW, M, ch=0.03)
    g.box((0, 0, 0.62), (0.70, 2.0, 0.05), MET, M)
    g.box((0, 0.72, 0.82), (0.48, 0.36, 0.12), SHEETW, M, ch=0.04)
    for x in (-0.28, 0.28):
        for y in (-0.8, 0.8):
            g.tube([(x, y, 0.10), (x, y, 0.62)], 0.022, MET, 6, M)
            g.lathe([(0.075, -0.02), (0.075, 0.02)], RUBB, M @ T_(x, y, 0.075) @ R_("y", 90), 14)
    M = T_(-0.62, 9.6, 0)
    g.tube([(0, 0, 0.06), (0, 0, 1.96)], 0.016, MET, 6, M)
    g.tube([(-0.16, 0, 1.94), (0, 0, 1.99), (0.16, 0, 1.94)], 0.013, MET, 6, M)
    for i in range(4):
        a = i * pi / 2 + 0.4
        g.tube([(0, 0, 0.10), (0.26 * cos(a), 0.26 * sin(a), 0.05)], 0.016, MET, 6, M)
    g.box((0.16, 0, 1.76), (0.13, 0.05, 0.24), lum("cfeaff", 0.25), M, ch=0.02)
    M = T_(1.42, YD - 0.55, 0)
    g.lathe([(0.12, 0), (0.17, 0.32), (0.19, 0.34), (0.15, 0.34)], POT, M, 16)
    for i in range(9):
        a = i * 0.7
        g.face([(0.02 * cos(a), 0.02 * sin(a), 0.32), (0.16 * cos(a + 0.25), 0.16 * sin(a + 0.25), 0.62), (0.30 * cos(a), 0.30 * sin(a), 0.92 - 0.03 * (i % 3)), (0.16 * cos(a - 0.25), 0.16 * sin(a - 0.25), 0.62)], LEAFG, None, M)
    D["hall"] = g.done()
    g = Geo()
    g.box((0, 0, HC - 0.03), (1.30, 0.42, 0.06), LOFF)
    g.box((0, 0, HC - 0.064), (1.18, 0.34, 0.012), LON)
    D["lamp"] = g.done()
    g = Geo()
    g.lathe([(0, -0.27), (0.03, -0.26), (0.13, -0.17), (0.20, -0.03), (0.21, 0.06), (0.17, 0.17), (0.09, 0.23), (0, 0.245)], BALL, None, 24)
    g.box((0.095, -0.17, 0.10), (0.05, 0.02, 0.08), lum("ffe8e0"), R_("z", 30), ch=0.01)
    D["balloon"] = g.done()
    GT, gt = floor_()
    sky = np.zeros((90, 360, 3), "u1") + np.array([14, 22, 60], "u1")
    pl = Place(tx.done(), GT, gt, sky, (180.0, 90.0, 1.0), L=(-0.10, -0.30, 0.95), fog=(20, 36, 92, 16.0, 60.0, 1, 1), GW=np.full((16, 16), 255, "u1"), gw=(-20.0, 40.0, 16 / 60.0, 1.0), wet=0.42, hgt=3.2, dark=0.55)
    pl.smear = 0.010
    D["pl"] = pl
    return D


def hall(X, t, L):
    """L — пять ламп от ближней к дальней, 1 горит."""
    d = init()
    X.add(d["hall"])
    for y, k in zip(LY_, L):
        X.add(d["lamp"], T_(0, y, 0), None if k > 0.5 else {LON: LOFF})
        if k > 0.02:
            X.light((0, y, HC - 0.25), "e2f4ff", 5.4, 1.05 * k)
    X.light((0, YD - 0.7, 2.62), "ff4a40", 4.2, 0.95)
    b = T_(-0.36 + 0.03 * sin(t * 1.7), YD - 0.42, 1.98 + 0.015 * sin(t * 2.3))
    X.add(d["balloon"], b @ R_("y", 3 * sin(t * 1.7)))
    g = Geo()
    e = b[:3, 3]
    g.tube([(-0.10, YD - 0.20, 1.10), (-0.22, YD - 0.33, 1.42), (e[0], e[1], e[2] - 0.27)], 0.006, STR, 4)
    X.add(g.done())
    q = Place.__new__(Place)
    q.__dict__.update(d["pl"].__dict__)
    m = sum(L) / len(L)
    q.tn = np.array([0.20, 0.27, 0.56]) * (1 - m) + np.array([0.58, 0.66, 0.86]) * m
    d["now"] = q
    return d
