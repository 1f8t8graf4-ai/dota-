"""Башня «Мегаполис» и соседи: за каждым окном комната, цифры и буквы стоят на фасаде настоящими знаками. 1 = 1 м."""
from lib import *

BX, BY, BW, BD, BH = 64.0, 150.0, 40.0, 30.0, 165.6
FL_ = 3.6
Z29, Z500, ZYOU = 72.0, 110.0, 129.6  # середина «29», середина «500 000 €», пол твоего кабинета

ROOMG = mat2("20325e", "16244a", "0a1230", "050a1e", "bcd4ff", "28427c", hard=1, line=0, hiw=0, glow=0.42, ref=2.42)
STEEL = mat2("6f8bd4", "3f5aa4", "14224e", "070d24", "d4e2ff", "4a6cc0", hiw=0.7, line=0.6)
SPAN = mat2("40589a", "263b74", "0d1738", "060b1e", "a8c0f4", "35539c", hiw=0.4, line=0.5)
GOLDL = lum("ffc766", 0.85)
CYANL = lum("8fe6ff", 0.75)
NUMF = lum("ffd870", 0.80, tex=1)
NUMS = mat2("ffc860", "d8923a", "6e3c2c", "2c1420", "fff0c0", "e09a4a", hard=0, hiw=0.8, line=0.7)
TBULB = lum("ff5a4a", 1.0)
LOBBY = lum("ffdf9c", 0.6)


def items(c):
    """Что стоит в комнатах: десять картинок 5 на 3.6 м подряд."""
    d, e, r = "121d46", "24387a", "ffdca0"

    def man(x, s=1.0, sit=False, look=1):
        with at(c, x, 3.6 - (0.62 if sit else 0), s):
            c.drawPath(rr(-0.13, -1.72, 0.26, 0.32, 0.12), pt("e8a884"))
            c.drawPath(kit.curve([(-0.15, -1.56), (-0.14, -1.76), (0.02, -1.80), (0.16, -1.70), (0.12, -1.60)], True), pt("2a1c30"))
            c.drawPath(poly([(-0.10, -1.42), (0.10, -1.42), (0.30, -1.30), (0.34, -0.62), (0.20, -0.60), (0.18, 0), (-0.18, 0), (-0.20, -0.60), (-0.34, -0.62), (-0.30, -1.30)]), pt(d))
            c.drawPath(poly([(-0.05, -1.42), (0.05, -1.42), (0, -1.05)]), pt("eef4ff"))

    def desk(x, w=1.9):
        c.drawPath(rr(x - w / 2, 2.78, w, 0.10, 0.03), pt("5a3a44"))
        for s in (-1, 1):
            c.drawRect(skia.Rect.MakeXYWH(x + s * (w / 2 - 0.12) - 0.04, 2.86, 0.08, 0.74), pt("3a2436"))

    def mon(x, y=2.78, w=0.72):
        c.drawPath(rr(x - w / 2, y - 0.56, w, 0.44, 0.04), pt(d))
        c.drawPath(rr(x - w / 2 + 0.04, y - 0.52, w - 0.08, 0.36, 0.02), pt("7fd0ff"))
        c.drawRect(skia.Rect.MakeXYWH(x - 0.04, y - 0.14, 0.08, 0.14), pt(d))

    def plant(x):
        for i in range(7):
            t = -1.2 + i * 0.4
            c.drawPath(kit.curve([(x, 3.1), (x + 0.30 * sin(t), 2.6 - 0.3 * cos(t)), (x + 0.62 * sin(t), 2.42 - 0.66 * cos(t))]), pt("2f8a6a" if i % 2 else "1f6a5a", 1, 0.13))
        c.drawPath(poly([(x - 0.22, 3.05), (x + 0.22, 3.05), (x + 0.16, 3.6), (x - 0.16, 3.6)]), pt("c86a4a"))

    def shelf(x, w=1.5, n=4):
        c.drawRect(skia.Rect.MakeXYWH(x - w / 2, 3.6 - 0.62 * n - 0.1, w, 0.62 * n + 0.1), pt("3a2c50"))
        q = rnd(int(x * 10) + n)
        for j in range(n):
            y = 3.6 - 0.62 * (j + 1)
            c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 0.06, y, w - 0.12, 0.52), pt("5a4470"))
            for i in range(int((w - 0.2) / 0.15)):
                hh = q.uniform(0.30, 0.46)
                c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 0.10 + i * 0.15, y + 0.52 - hh, 0.12, hh), pt(("e8705a", "f0c060", "6ab0e8", "e8eef8", "5ab08a")[q.integers(0, 5)]))

    P = [
        lambda: (man(2.9, sit=True), desk(2.5, 2.2), mon(2.0), shelf(4.3, 1.0, 3)),
        lambda: (plant(0.9), shelf(3.4, 2.2, 4)),
        lambda: (man(1.8), man(2.8), plant(4.3)),
        lambda: (shelf(1.2, 1.8, 5), man(3.4), plant(4.5)),
        lambda: (desk(2.5, 3.8), man(1.3, sit=True), man(2.6, sit=True), man(3.8, sit=True)),
        lambda: (desk(2.3, 1.8), mon(2.2), plant(4.2)),
        lambda: (man(3.6), desk(1.6, 2.0), mon(1.4)),
        lambda: (c.drawPath(rr(0.8, 0.8, 3.2, 1.7, 0.06), pt(d)), c.drawPath(rr(0.9, 0.9, 3.0, 1.5, 0.03), pt("2a5ac0")), c.drawPath(kit.curve([(1.1, 2.1), (1.7, 1.7), (2.3, 1.9), (3.0, 1.3), (3.7, 1.1)]), pt("ffd870", 1, 0.09)), man(4.3)),
        lambda: (plant(1.0), plant(4.2)),
        lambda: (desk(3.2, 1.8), mon(3.2), man(1.0)),
    ]
    for i, f in enumerate(P):
        c.save()
        c.translate(i * 5, 0)
        c.clipRect(skia.Rect.MakeWH(5, 3.6))
        f()
        c.restore()


def drawings(tx):
    tx.add("rooms", 50, 3.6, items, 40)
    tx.add("goldg", 4, 40, lambda c: c.drawRect(skia.Rect.MakeLTRB(-1, -1, 5, 41), pt(sh=lin(0, 0, 0, 40, ["fffbe6", "ffe79a", "ffc850", "ff9e38"], [0, 0.35, 0.7, 1]))), 12)


def dress(pl, tx, on=0.62):
    """Разметка комнат под башню."""
    x, y, k, _, _ = tx.r["rooms"]
    pl.rm = np.array([BX - BW / 2, 0.0, 5.0, FL_, 5.4, 3.0, on, x, y, 10, 5 * k, 3.6 * k], "f8")
    return pl


def sign3(tx, s, size, depth, face=None, track=0.0):
    """Объёмный светящийся знак: лицо с переходом цвета, бока золотые."""
    g = text3(s, face or BLACK(), size, depth, NUMF, NUMS, track)
    d = g.done()
    w = g.w
    f = d["N"][:, 1] < -0.9
    z = d["V"][:, 2]
    a, b = tx.uv("goldg", (2, 1))[0], tx.uv("goldg", (2, 39))[0]
    U = d["U"].copy()
    U[f, 0] = a[0]
    U[f, 1] = b[1] + (a[1] - b[1]) * np.clip(z[f] / size, 0, 1)
    d["U"] = U
    d["w"] = w
    return d


def body(x0, y0, w, d, h, z0=7.2, bay=10.0, step=2.5, gold=True, G=None, led=4):
    """Стеклянная башня: стекло целиком, перед ним стойки и пояса."""
    g = G or Geo()
    x1, y1 = x0 + w, y0 + d
    for P in ([(x0, y0, z0), (x1, y0, z0), (x1, y0, h), (x0, y0, h)], [(x1, y0, z0), (x1, y1, z0), (x1, y1, h), (x1, y0, h)], [(x1, y1, z0), (x0, y1, z0), (x0, y1, h), (x1, y1, h)], [(x0, y1, z0), (x0, y0, z0), (x0, y0, h), (x0, y1, h)]):
        g.face(P, ROOMG)
    H_ = h - z0
    for i in range(int(w / step) + 1):
        x = x0 + i * step
        big = abs(i * step % bay) < 0.01
        for y, s in ((y0, -1), (y1, 1)):
            g.box((x, y + s * (0.55 if big else 0.14), z0 + H_ / 2), (0.62 if big else 0.13, 1.1 if big else 0.28, H_), STEEL)
            if big and gold:
                g.box((x, y + s * 1.13, z0 + H_ / 2), (0.16, 0.07, H_), GOLDL)
    for i in range(int(d / step) + 1):
        y = y0 + i * step
        big = abs(i * step % bay) < 0.01
        for x, s in ((x0, -1), (x1, 1)):
            g.box((x + s * (0.55 if big else 0.14), y, z0 + H_ / 2), (1.1 if big else 0.28, 0.62 if big else 0.13, H_), STEEL)
            if big and gold:
                g.box((x + s * 1.13, y, z0 + H_ / 2), (0.07, 0.16, H_), GOLDL)
    for j in range(int(math.ceil(z0 / FL_)), int(h / FL_) + 1):
        z = j * FL_
        for y, s in ((y0, -1), (y1, 1)):
            g.box((x0 + w / 2, y + s * 0.10, z), (w, 0.20, 0.62), SPAN)
            if j % led == 0:
                g.box((x0 + w / 2, y + s * 0.24, z - 0.22), (w, 0.08, 0.07), CYANL)
        for x, s in ((x0, -1), (x1, 1)):
            g.box((x + s * 0.10, y0 + d / 2, z), (0.20, d, 0.62), SPAN)
            if j % led == 0:
                g.box((x + s * 0.24, y0 + d / 2, z - 0.22), (0.08, d, 0.07), CYANL)
    g.box((x0 + w / 2, y0 + d / 2, h + 0.7), (w + 2.6, d + 2.6, 1.4), STEEL)
    g.box((x0 + w / 2, y0 + d / 2, z0 - 0.3), (w + 2.4, d + 2.4, 0.9), STEEL)
    return g


_T = {}


def init(tx):
    if _T:
        return _T
    g = Geo()
    x0, y0 = BX - BW / 2, BY
    body(x0, y0, BW, BD, BH, G=g)
    # вестибюль
    g.box((BX, BY + BD / 2, 3.6), (BW - 6, BD - 6, 7.2), LOBBY)
    for i in range(9):
        g.box((x0 + 0.6 + i * (BW - 1.2) / 8, BY + 0.5, 3.6), (1.0, 1.0, 7.2), STEEL)
    g.box((BX, BY - 3.2, 5.6), (18, 7.4, 0.5), STEEL)
    g.box((BX, BY - 6.9, 5.6), (18, 0.1, 0.16), GOLDL)
    # крыша
    g.box((BX, BY + BD / 2 + 2, BH + 4.2), (BW - 10, BD - 8, 5.6), SPAN)
    g.lathe([(0.9, 0), (0.6, 14), (0.25, 34), (0, 34)], STEEL, T_(BX + 9, BY + BD / 2 + 2, BH + 7), 8)
    g.box((BX + 9, BY + BD / 2 + 2, BH + 41.6), (1.0, 1.0, 1.0), TBULB)
    for i in range(7):
        g.box((x0 + 4 + i * (BW - 8) / 6, BY + 1.4, BH + 3.6), (0.22, 0.22, 5.0), STEEL)
    _T["tower"] = g.done()
    s = sign3(tx, "МЕГАПОЛИС", 4.6, 1.0, None, 0.03)
    k = min(1.0, (BW - 2) / s["w"])
    _T["name"] = (s, T_(BX, BY - 0.2, BH + 2.0) @ S_(k))
    _T["2"], _T["9"] = sign3(tx, "2", 17.5, 2.4), sign3(tx, "9", 17.5, 2.4)
    _T["500"] = sign3(tx, "500 000 €", 5.1, 1.5, None, -0.01)
    _T["god"] = sign3(tx, "В ГОД", 3.0, 1.0, None, 0.06)
    g = Geo()  # соседи
    body(BX - 66, BY + 8, 30, 30, 219.6, G=g, bay=15.0, gold=False, led=6)
    body(BX + 46, BY - 22, 30, 30, 198.0, G=g, bay=7.5, gold=True, led=5)
    body(BX + 10, BY + 78, 30, 30, 244.8, G=g, bay=10.0, gold=False, led=3)
    for x, y, h in ((BX - 51, BY + 23, 219.6), (BX + 61, BY - 7, 198.0), (BX + 25, BY + 93, 244.8)):
        g.box((x, y, h + 1.9), (1, 1, 1), TBULB)
    _T["near"] = g.done()
    return _T


def tower(X, tx, k2=1.0, k9=1.0, k500=1.0, kg=1.0, name=1.0):
    """k… 0…1 — знак зажёгся; выключенный знак виден тёмным."""
    d = init(tx)
    X.add(d["tower"]).add(d["near"])
    off = {NUMF: SPAN}
    w2, w9 = d["2"]["w"], d["9"]["w"]
    g = 1.0
    x = BX - (w2 + g + w9) / 2
    for s, w, k in (("2", w2, k2), ("9", w9, k9)):
        if k > 0:
            X.add(d[s], T_(x + w / 2, BY - 3.4 - 6 * (1 - k), Z29 - 8.75), None if k > 0.5 else off)
        x += w + g
    if k500 > 0:
        X.add(d["500"], T_(BX, BY - 2.8 - 5 * (1 - k500), Z500), None if k500 > 0.5 else off)
    if kg > 0:
        X.add(d["god"], T_(BX, BY - 2.4 - 4 * (1 - kg), Z500 - 4.6), None if kg > 0.5 else off)
    s, M = d["name"]
    X.add(s, M, None if name > 0.5 else off)
