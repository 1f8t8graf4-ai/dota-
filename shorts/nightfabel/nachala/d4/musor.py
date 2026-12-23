"""Мусоровоз изнутри и снаружи: кузов, плита пресса, мешки, мусор, ноги героя, ворона. Метры, машина едет в +y, задний проём в y = 0, пол кузова на F0."""
from lib import *
import figura as F, night, wheels

F0, HW, ZC, DEEP = 1.05, 1.13, 3.28, 5.0  # пол, половина ширины, потолок, глубина

# ------------------------------------------------------------ краски
WALL = mat2("9fb2dc", "7084b8", "2c376c", "0c1232", "e6eeff", "5a72b8", hiw=0.7, tex=1)
WALLD = mat2("7f93c4", "56699c", "222c5c", "0a1030", "c8d6ff", "4a62a8", hiw=0.6)
RIB = mat2("b4c4ea", "8294c6", "343f78", "0c1232", "f0f5ff", "647cc0", hiw=0.8)
FLOORM = mat2("6d7aa8", "4a5684", "1c244e", "080d28", "b4c4f0", "4a5fa0", hiw=0.4)
YELB = mat2("ffd84a", "f0ae1c", "8a4a20", "3a1a18", "fff4c0", "e8a040", hiw=0.8, tex=1)
PLATEM = mat2("ffd04a", "eca61e", "8c4a24", "32161a", "fff2c4", "d88a3c", hiw=0.9, tex=1)
PLATEE = mat2("ffc83c", "d8901a", "74381e", "2a1216", "ffeeb0", "c87830", hiw=0.9)
STL = mat2("c8d4f0", "8c9ac4", "3a4476", "0e1430", "ffffff", "7088cc", hard=0, hiw=0.9, ref=0.14)
STLH = mat2("c8d4f0", "8c9ac4", "3a4476", "0e1430", "ffffff", "7088cc", hiw=0.9)
RIVET = mat2("fff0b0", "d89a28", "6a3420", "2a1216", "ffffff", "c87830", hard=0, hiw=0.9, line=0.6)
BEACON = lum("ff3a34", 1.0)
BEACOFF = mat2("ff7a6a", "c8303a", "5a1430", "240814", "ffd0c0", "c0405a", hard=0, hiw=1.0, ref=0.3)
WORKL = lum("fff0c8", 1.0)
BAGS = [mat2(*c, hard=0, hiw=0.95, line=0.8, ref=0.13) for c in (
    ("4a5282", "2c3258", "10142e", "05071a", "c4d0ff", "5a6cc0"),
    ("5a7ae8", "3450b4", "16205c", "080c28", "d8e4ff", "6a90ff"),
    ("5cba94", "2f8068", "10384a", "051820", "d8ffe8", "4aa4a0"),
    ("565074", "35304c", "14102a", "070516", "d4ccf8", "6a5ea0"),
)]
TIE = [mat2(*c, hard=0, hiw=0.7) for c in (("ffd84a", "e8a41c", "80481e", "38180e", "fff4c0", "d89040"), ("ff7a6a", "d83a44", "641834", "280812", "ffd8d0", "c84a5a"))]
CARD = mat2("e8b47c", "c08850", "5a3440", "2a141e", "ffe0b4", "b0704c", hiw=0.6, tex=1)
CARDP = mat2("d8a068", "ac7440", "4c2c3a", "2a141e", "ffe0b4", "a06444", hiw=0.5)
CUTP = mat2("ffffff", "ffffff", "9aa0cc", "1a1c40", "ffffff", "ffffff", tex=1, cut=1, line=0, hiw=0)
GLASSG = mat2("7ae0a0", "2f9a64", "0e4038", "04181a", "eafff0", "4ac090", hard=0, hiw=1.0, ref=0.45)
GLASSB = mat2("c88a4a", "8a5024", "401c18", "1c0a0c", "ffe8c0", "a06a3c", hard=0, hiw=1.0, ref=0.4)
CAN = [mat2(*c, hard=0, hiw=1.0, ref=0.2) for c in (("ff6a5a", "d02c38", "5c1230", "240814", "ffd8d0", "c04a5a"), ("6ab4ff", "2c70d8", "14285c", "081028", "e0f0ff", "4a8aff"))]
TIN = mat2("eef4ff", "b4c0e0", "4c5a90", "141a3c", "ffffff", "90a4e0", hard=0, hiw=1.0, ref=0.25)
BANANA = mat2("ffe45a", "eeb82c", "8a5424", "3c1e14", "fffac8", "d89c40", hard=0, hiw=0.8)
BANI = mat2("fff6cc", "f0d890", "947044", "4a2c1c", "ffffff", "d8b070", hard=0, hiw=0.4)
APPLE = mat2("ff7a5a", "d2343a", "601634", "280814", "ffd8c8", "c84a5c", hard=0, hiw=1.0)
SOCK = mat2("c84a78", "922c58", "3e1238", "18061a", "ffb8d4", "b04a84", hard=0, hiw=0.5)
TROU = mat2("4c62b4", "304284", "151d4c", "070a20", "4c62b4", "5670cc", hard=0, hiw=0.0)
SHOEB = mat2("e09a5c", "ac623a", "54283a", "22101c", "ffe4c0", "c8784c", hard=0, hiw=0.9, ref=0.10)
SOLEB = mat2("4a3040", "2c1c2c", "140c18", "060408", "a890a8", "503850")
LACE = mat2("fff6e4", "e8d8c4", "8a7894", "2a1e30", "ffffff", "d8b8a8", hard=0, hiw=0.4)
SOCKY = mat2("ffd45a", "e8a630", "80482a", "38180e", "fff4c0", "d89040", hard=0, hiw=0.5)
CROWG = mat2("b4bdd8", "8890b0", "3e4470", "12142c", "f0f4ff", "7484bc", hard=0, hiw=0.5)
CROWB = mat2("4c5278", "2a2e4c", "10122a", "05060f", "a8b8f0", "5060a0", hard=0, hiw=0.9)
CROWF = mat2("4c5278", "2a2e4c", "10122a", "05060f", "a8b8f0", "5060a0", hiw=0.7)
EYEW = lum("ffffff", 0.0)
EYEB = lum("080a18", 0.0)
SUNL = lum("fff0c0", 1.0)


# ------------------------------------------------------------ рисунки
def chev(c, w, h, n=6, a="ffc928", b="23202e", back=False):
    """Косые жёлто-чёрные полосы."""
    c.drawRect(skia.Rect.MakeWH(w, h), pt(a))
    s = w / n
    for i in range(-3, n + 3):
        x = i * s
        P = [(x, h), (x + s / 2, h), (x + s / 2 + h, 0), (x + h, 0)]
        if back:
            P = [(w - p, q) for p, q in P]
        c.drawPath(poly(P), pt(b))


def dirt(c, w, h, seed, n=26, k=1.0, col=("8a3c1e", "5a2a24")):
    """Потёки, ржавчина, царапины — плоскими пятнами."""
    q = rnd(seed)
    for i in range(n):
        x, y, r = q.uniform(0, w), q.uniform(0, h) ** 1.0, q.uniform(1.5, 7.0) * k
        P = [(x + r * q.uniform(0.6, 1.2) * cos(a), y + 0.6 * r * q.uniform(0.6, 1.2) * sin(a)) for a in np.linspace(0, 2 * pi, 9)[:-1]]
        c.drawPath(kit.curve(P, True), pt(col[i % len(col)], q.uniform(0.35, 0.75)))
        if q.random() < 0.6:
            L = q.uniform(6, 26) * k
            c.drawPath(kit.curve([(x - r * 0.25, y), (x - r * 0.12, y + L * 0.6), (x, y + L), (x + r * 0.12, y + L * 0.6), (x + r * 0.25, y)], True), pt(col[i % len(col)], 0.45))
    for i in range(int(n * 1.4)):
        x, y, L, a = q.uniform(0, w), q.uniform(0, h), q.uniform(6, 34) * k, q.uniform(-0.5, 0.5)
        c.drawLine(x, y, x + L * cos(a), y + L * sin(a), pt("ffffff" if i % 3 else "1a1c3c", q.uniform(0.25, 0.6), q.uniform(0.25, 0.7) * k))


def wallart(c):
    """Стена кузова 500×223 см: доски стыков, ржавчина, номер, стрелки."""
    c.drawRect(skia.Rect.MakeWH(500, 223), pt(sh=lin(0, 0, 0, 223, ["8c9ed0", "7488bc", "5a6ca0"], [0, 0.55, 1])))
    for x in range(0, 501, 125):
        c.drawRect(skia.Rect.MakeXYWH(x - 0.6, 0, 1.2, 223), pt("2c376c", 0.8))
        for y in range(8, 223, 14):
            c.drawCircle(x + 4, y, 1.1, pt("c8d6ff"))
            c.drawCircle(x + 4.3, y + 0.5, 0.9, pt("3a4680", 0.7))
    c.drawRect(skia.Rect.MakeXYWH(0, 176, 500, 47), pt("4c5a90", 0.55))
    dirt(c, 500, 223, 5, 44, 1.25)


def signart(c):
    """Плита 220×212 см: рёбра, полосы, знак «зажмёт»."""
    W_, H_ = 220, 212
    c.drawRect(skia.Rect.MakeWH(W_, H_), pt(sh=lin(0, 0, 0, H_, ["ffc42e", "f0a81e", "dc8c1a"], [0, 0.6, 1])))
    c.save()
    c.translate(0, 0)
    chev(c, W_, 24, 7)
    c.restore()
    c.save()
    c.translate(0, H_ - 46)
    chev(c, W_, 46, 5, back=True)
    c.restore()
    for y in (25, H_ - 48):
        c.drawRect(skia.Rect.MakeXYWH(0, y, W_, 2.0), pt("8a4a1c"))
    lab(c, "ОПАСНО! ПРЕСС", W_ / 2, 41, 14.5, BLACK(), pt("23202e"))
    # знак
    c.save()
    c.translate(W_ / 2, 111)
    c.scale(0.98, 0.98)
    T = [(0, -56), (62, 48), (-62, 48)]
    p = pt("23202e", 1, 14)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(poly(T), p)
    c.drawPath(poly(T), pt("23202e"))
    c.drawPath(poly([(0, -45), (50, 40), (-50, 40)]), pt("ffd83c"))
    ink = pt("23202e")
    for q in (-1, 1):  # две плиты и стрелки к человечку
        c.drawRect(skia.Rect.MakeXYWH(q * 32 - 4, 3, 8, 34), ink)
        c.drawPath(poly([(q * 26, 14), (q * 18.5, 20), (q * 26, 26)]), ink)
    c.drawCircle(0, -15, 6.6, ink)  # человечек: голова, туловище, руки вверх, ноги врозь
    c.drawPath(rr(-6.5, -7, 13, 21, 3.2), ink)
    for q in (-1, 1):
        c.drawLine(q * 5, -4, q * 13.5, -13, pt("23202e", 1, 5.2, cap=1))
        c.drawLine(q * 3.4, 12, q * 6.4, 35, pt("23202e", 1, 6.0, cap=1))
    c.restore()
    dirt(c, W_, H_, 11, 24, 1.0, ("a0521c", "7a3420"))


def fishart(c):
    """Рыбий скелет 44×18."""
    ink, wh = pt("f6f2ff"), "f6f2ff"
    c.drawPath(kit.curve([(1, 9), (6, 3.4), (12, 4.4), (13, 9), (12, 13.6), (6, 14.6)], True), ink)
    c.drawCircle(6.4, 7.6, 1.5, pt("2a2c50"))
    c.drawPath(kit.curve([(2, 10.5), (5, 11.4), (7.6, 10.8)]), pt("2a2c50", 1, 0.7))
    c.drawLine(12, 9, 37, 9, pt(wh, 1, 1.6, cap=1))
    for i in range(7):
        x, h = 15.5 + i * 3.0, 6.2 - 0.55 * i
        for s in (-1, 1):
            c.drawPath(kit.curve([(x, 9), (x + 1.2, 9 + s * h * 0.55), (x + 2.6, 9 + s * h)]), pt(wh, 1, 1.3, cap=1))
    c.drawPath(kit.curve([(36, 9), (39, 5.5), (43.4, 2.6), (41.6, 9), (43.4, 15.4), (39, 12.5)], True), ink)


def pizzaart(c):
    """Коробка из-под пиццы 36×36."""
    c.drawRect(skia.Rect.MakeWH(36, 36), pt("f4ead6"))
    c.drawRect(skia.Rect.MakeXYWH(1.4, 1.4, 33.2, 33.2), pt("d8323c", 1, 1.0))
    c.drawPath(ell(18, 15.5, 10.4, 10.4), pt("d8323c"))
    c.drawPath(ell(18, 15.5, 9.0, 9.0), pt("ffcf4a"))
    for x, y in ((14, 12), (21, 11), (18, 17), (23.4, 18), (13, 19.4)):
        c.drawPath(ell(x, y, 1.8, 1.8), pt("c8323a"))
    lab(c, "ПИЦЦА", 18, 30.5, 3.6, BLACK(), pt("d8323c"))
    dirt(c, 36, 36, 3, 6, 0.6, ("c89a5a", "a8683c"))


def boxart(c):
    """Бок коробки 60×44."""
    c.drawRect(skia.Rect.MakeWH(60, 44), pt("cc9058"))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 60, 6), pt("e4bc88"))
    c.drawRect(skia.Rect.MakeXYWH(26, 0, 8, 16), pt("f0dcb0"))
    lab(c, "ХРУПКОЕ", 30, 24, 6.4, BLACK(), pt("5a2430"))
    for x in (10, 50):
        c.drawPath(poly([(x - 3, 33), (x + 3, 33), (x + 1, 37), (x + 1, 40), (x + 3, 41), (x - 3, 41), (x - 1, 40), (x - 1, 37)]), pt("5a2430"))
    for x in (24, 36):
        c.drawPath(poly([(x, 32), (x + 3.4, 36), (x + 1.4, 36), (x + 1.4, 41), (x - 1.4, 41), (x - 1.4, 36), (x - 3.4, 36)]), pt("5a2430"))


def plateart(c):
    """Номер 52×11."""
    c.drawPath(rr(0.3, 0.3, 51.4, 10.4, 1.2), pt("f4f6ff"))
    c.drawPath(rr(0.8, 0.8, 50.4, 9.4, 1.0), pt("1a1c30", 1, 0.5))
    lab(c, "М 200 УС", 20.5, 5.6, 6.0, TALL(), pt("1a1c30"))
    c.drawLine(40, 0.8, 40, 10.2, pt("1a1c30", 1, 0.5))
    lab(c, "77", 46, 4.4, 4.2, TALL(), pt("1a1c30"))


def cityart(c):
    """Борт снаружи 480×200: «ЧИСТЫЙ ГОРОД»."""
    c.drawRect(skia.Rect.MakeWH(480, 200), pt(sh=lin(0, 0, 0, 200, ["ff9a3c", "f07c24", "d8641c"], [0, 0.6, 1])))
    c.drawRect(skia.Rect.MakeXYWH(0, 132, 480, 26), pt("fff2dc"))
    lab(c, "ЧИСТЫЙ ГОРОД", 240, 78, 34, BLACK(), pt("fff8ec"))
    dirt(c, 480, 200, 8, 26, 1.4, ("a8481c", "8a3a20"))


def rearart(c):
    """Над проёмом 230×34."""
    c.drawRect(skia.Rect.MakeWH(230, 34), pt("ef7a24"))
    lab(c, "ЧИСТЫЙ ГОРОД", 115, 17, 15, BLACK(), pt("fff8ec"))


OUT_ = mat2("ffa04a", "ee7a24", "84341e", "32121a", "ffe4c0", "c8683c", hiw=0.8, tex=1, ref=0.10)
OUTD = mat2("ffa04a", "ee7a24", "84341e", "32121a", "ffe4c0", "c8683c", hiw=0.8, ref=0.10)
CABW = mat2("f6f8ff", "ccd6f0", "6a7ab8", "1c2450", "ffffff", "9cb0ec", hiw=0.8, ref=0.12)
CABG = mat2("7a9ce8", "3a559c", "162256", "080c24", "ffffff", "5a7cd8", hard=0, hiw=1.0, ref=0.6)
REDL = lum("ff4038", 1.0)
ORL = lum("ffa83c", 1.0)
BLKM = mat2("4a4e70", "2c304c", "10122a", "05060f", "a8b4e0", "4a5488", hiw=0.6)

_M = {}


def drawings(tx):
    tx.add("mwall", 500, 223, wallart, 3.4)
    tx.add("msign", 220, 212, signart, 6.4)
    tx.add("mfish", 44, 18, fishart, 9)
    tx.add("mpizza", 36, 36, pizzaart, 9)
    tx.add("mbox", 60, 44, boxart, 6)
    tx.add("mchev", 30, 220, lambda c: (c.save(), c.scale(1, 1), chev(c, 30, 220, 1), c.drawRect(skia.Rect.MakeWH(30, 220), pt("ffc928")), [c.drawPath(poly([(0, y), (30, y - 30), (30, y - 8), (0, y + 22)]), pt("23202e")) for y in range(-10, 270, 44)], c.restore()), 4)
    tx.add("mchevh", 240, 24, lambda c: chev(c, 240, 24, 7), 4)
    tx.add("mplate", 52, 11, plateart, 6)
    tx.add("mcity", 480, 200, cityart, 2.6)
    tx.add("mrear", 230, 34, rearart, 4)


def init():
    """Подклеить рисунки мусоровоза под лист улицы."""
    if _M:
        return _M
    d = night.street()
    tx = Tex(4096, 2900)
    drawings(tx)
    off = d["pl"].TX.shape[0]
    d["pl"].TX = np.concatenate([d["pl"].TX, tx.done()])
    _M["off"], _M["tx"] = off, tx
    return _M


def fx(name):
    m = init()
    return [(u, v + m["off"]) for u, v in m["tx"].full(name)]


# ------------------------------------------------------------ кузов изнутри
def hold():
    """Пол, стены с рёбрами, потолок, рама проёма с полосами."""
    if "hold" in _M:
        return _M["hold"]
    u = fx("mwall")
    g = Geo()
    tiles(g, (-HW, 0, F0), (1, 0, 0), (0, 1, 0), 2 * HW, DEEP, FLOORM, 4, 10)
    for i in range(24):  # рифлёный пол
        g.box((0, 0.12 + i * 0.2, F0 + 0.006), (2 * HW, 0.025, 0.012), WALLD)
    for s in (-1, 1):
        o, x = ((-HW, DEEP, F0), (0, -1, 0)) if s < 0 else ((HW, 0, F0), (0, 1, 0))
        if s < 0:
            quad(g, (-HW, 0, F0), (0, 1, 0), (0, 0, 1), DEEP, ZC - F0, WALL, u)
        else:
            quad(g, (HW, DEEP, F0), (0, -1, 0), (0, 0, 1), DEEP, ZC - F0, WALL, u)
        for i in range(9):  # рёбра
            y = 0.42 + i * 0.52
            g.box((s * (HW - 0.045), y, (F0 + ZC) / 2), (0.09, 0.13, ZC - F0), RIB, ch=0.02)
            for z in (F0 + 0.35, F0 + 1.05, F0 + 1.75):
                g.lathe([(0.020, 0), (0.017, 0.011), (0, 0.015)], STL, T_(s * (HW - 0.09), y, z) @ R_("y", -s * 90), 8)
        g.box((s * (HW - 0.03), DEEP / 2, F0 + 0.10), (0.06, DEEP, 0.20), WALLD, ch=0.015)
        g.box((s * (HW - 0.05), DEEP / 2, ZC - 0.10), (0.10, DEEP, 0.12), WALLD, ch=0.02)
    quad(g, (-HW, 0, ZC), (1, 0, 0), (0, 1, 0), 2 * HW, DEEP, WALLD)
    g.face([(-HW, DEEP, ZC), (HW, DEEP, ZC), (HW, 0, ZC), (-HW, 0, ZC)], WALLD)
    for i in range(6):
        g.box((0, 0.55 + i * 0.75, ZC - 0.05), (2 * HW, 0.12, 0.10), RIB, ch=0.02)
    # рама проёма: стойки и балка с косыми полосами, лицом внутрь
    v = fx("mchev")
    for s in (-1, 1):
        g.box((s * (HW + 0.02), -0.10, (F0 + ZC) / 2), (0.30, 0.20, ZC - F0 + 0.1), PLATEE)
        quad(g, (s * (HW + 0.02) + 0.15, 0.002, F0), (-1, 0, 0), (0, 0, 1), 0.30, ZC - F0, YELB, v if s < 0 else [v[1], v[0], v[3], v[2]])
    v = fx("mchevh")
    g.box((0, -0.10, ZC - 0.02), (2.7, 0.20, 0.28), PLATEE)
    quad(g, (HW, 0.004, ZC - 0.16), (-1, 0, 0), (0, 0, 1), 2 * HW, 0.24, YELB, v)
    _M["hold"] = g.done()
    # фонарь в решётке
    g = Geo()
    g.box((0, 0, 0), (0.44, 0.24, 0.06), WALLD, ch=0.015)
    g.box((0, 0, -0.07), (0.34, 0.15, 0.09), WORKL, ch=0.03)
    for x in np.linspace(-0.16, 0.16, 5):
        g.tube([(x, -0.10, -0.03), (x, -0.10, -0.13), (x, 0.10, -0.13), (x, 0.10, -0.03)], 0.007, STL, 6)
    for y in (-0.10, 0.10):
        g.tube([(-0.19, y, -0.03), (-0.19, y, -0.10), (0.19, y, -0.10), (0.19, y, -0.03)], 0.007, STL, 6)
    _M["lamp"] = g.done()
    for k, m in (("beon", BEACON), ("beoff", BEACOFF)):
        g = Geo()
        g.lathe([(0.10, 0), (0.10, 0.03), (0.085, 0.04)], STL, None, 24)
        g.lathe([(0.078, 0.04), (0.078, 0.12), (0.060, 0.155), (0.025, 0.172), (0, 0.175)], m, None, 24)
        _M[k] = g.done()
    return _M["hold"]


def plate():
    """Плита пресса: лицо смотрит в +y (внутрь), низ с зубьями; ноль — низ лица посередине."""
    if "plate" in _M:
        return _M["plate"]
    g = Geo()
    w, h, d = 2.20, 2.12, 0.34
    g.box((0, -d / 2 - 0.02, h / 2 + 0.03), (w, d, h), PLATEE, ch=0.02)
    n, u = 5, fx("msign")
    # лицо: вдавленная середина и рама
    quad(g, (w / 2 - 0.02, 0.0, 0.04), (-1, 0, 0), (0, 0, 1), w - 0.04, h - 0.02, PLATEM, u)
    for x in (-1.045, 1.045):
        g.box((x, 0.03, h / 2 + 0.03), (0.11, 0.07, h), PLATEE, ch=0.018)
    for z in (0.50, h - 0.24):
        g.box((0, 0.028, z), (w, 0.065, 0.075), PLATEE, ch=0.018)
    for x in np.linspace(-0.95, 0.95, 11):
        for z in (0.50, h - 0.24):
            g.lathe([(0.021, 0), (0.018, 0.012), (0, 0.017)], RIVET, T_(x, 0.060, z) @ R_("x", -90), 10)
    for z in np.linspace(0.14, h - 0.06, 12):
        for x in (-1.045, 1.045):
            g.lathe([(0.021, 0), (0.018, 0.012), (0, 0.017)], RIVET, T_(x, 0.064, z) @ R_("x", -90), 10)
    for i in range(9):  # зубья
        x = -0.98 + i * 0.245
        A = [(x - 0.105, -0.20, 0.06), (x + 0.105, -0.20, 0.06), (x + 0.105, 0.05, 0.06), (x - 0.105, 0.05, 0.06)]
        B = [(x - 0.02, -0.02, -0.075), (x + 0.02, -0.02, -0.075), (x + 0.02, 0.055, -0.075), (x - 0.02, 0.055, -0.075)]
        g.loft(B, A, STLH, True, True)
    g.box((0, 0.012, 0.075), (w, 0.10, 0.055), STLH, ch=0.012)
    for x in (-0.55, 0.55):  # штоки
        g.tube([(x, -0.34, 1.5), (x, -1.6, 2.3)], 0.055, STL, 14)
    _M["plate"] = g.done()
    return _M["plate"]


# ------------------------------------------------------------ мешки и мусор
def tuft(g, m, q, z):
    """Собранный верх мешка над завязкой: плёнка расходится сборками, край рваный."""
    n, k = 120, 22
    A = np.linspace(0, 2 * pi, n, endpoint=False)
    a = q.uniform(0, 2 * pi, 6)
    L = q.uniform(0.27, 0.36) * (1 + 0.20 * np.sin(2 * A + a[0]) + 0.13 * np.sin(3 * A + a[1]) + 0.05 * np.sin(8 * A + a[2]) + 0.03 * np.sin(13 * A + a[5]))
    w = 0.52 * np.sin(5 * A + a[3] + 0.7 * np.sin(A + a[4])) + 0.20 * np.sin(9 * A + a[4])
    b, d = q.uniform(-0.10, 0.10, 2)
    O, I = [], []
    for v in np.linspace(0, 1, k):
        e = v ** 0.85
        r = (0.068 + 0.185 * v**1.35) * (1 + e * w)
        h = 0.10 + L * v * (1 - 0.16 * v * (w > 0) * w)
        for o, dr in ((O, 0.0), (I, 0.005)):
            r_ = np.maximum(r - dr, 0.004)
            o.append(np.stack([1.22 * r_ * np.cos(A) + b * v * v, 0.70 * r_ * np.sin(A) + d * v * v, z - 0.02 + h], 1))
    F.shell(O, m, g)
    F.shell(I[::-1], m, g)


def bag(seed=0, m=0, nu=112, nv=64):
    """Туго набитый мешок: складки сходятся к узлу, сбоку выпирают углы. Радиус 1, дно на −0.62."""
    k = ("bag", seed, m)
    if k in _M:
        return _M[k]
    q = rnd(seed + 70)
    th = np.linspace(0.0, pi, nv) ** 1.0
    ph = np.linspace(0, 2 * pi, nu, endpoint=False)
    T, P = np.meshgrid(th, ph, indexing="ij")
    r = np.ones_like(T)
    # складки от узла: острые гребни, сходят на нет к середине
    n = int(q.integers(8, 12))
    a0 = np.sort(q.uniform(0, 2 * pi, n)) * 0.35 + np.arange(n) * 2 * pi / n
    for a in a0:
        dphi = np.angle(np.exp(1j * (P - a - 0.25 * np.sin(T * 2 + a))))
        L = q.uniform(0.55, 1.15)
        r += 0.085 * np.exp(-((dphi / 0.15) ** 2)) * np.exp(-((T / L) ** 2)) * (T > 0.05)
        r -= 0.060 * np.exp(-(((dphi - 0.30) / 0.17) ** 2)) * np.exp(-((T / (L * 0.9)) ** 2))
    for _ in range(9):  # углы изнутри
        t0, p0 = q.uniform(0.9, 2.3), q.uniform(0, 2 * pi)
        dphi = np.angle(np.exp(1j * (P - p0))) * np.sin(t0)
        d = np.hypot(dphi, T - t0)
        r += q.uniform(0.05, 0.13) * np.exp(-np.abs(d / q.uniform(0.24, 0.40)) ** 1.6)
    for _ in range(10):  # поперечные заломы
        t0, p0, w_ = q.uniform(0.7, 2.2), q.uniform(0, 2 * pi), q.uniform(0.3, 0.7)
        dphi = np.angle(np.exp(1j * (P - p0)))
        r -= 0.040 * np.exp(-(((T - t0 - 0.35 * dphi) / 0.055) ** 2)) * np.exp(-((dphi / w_) ** 2))
    X, Y, Z = r * np.sin(T) * np.cos(P), r * np.sin(T) * np.sin(P), r * np.cos(T)
    top = np.exp(-((T / 0.30) ** 2))  # к узлу вытянут
    X, Y, Z = X * (1 - 0.45 * top), Y * (1 - 0.45 * top), Z * 0.84 + 0.16 * top
    Z = np.where(Z < -0.52, -0.52 - 0.18 * (1 - np.exp((Z + 0.52) / 0.18)), Z)
    R = [np.stack([X[i], Y[i], Z[i]], 1) for i in range(nv)][::-1]
    g = Geo()
    F.shell(R[1:-1], BAGS[m % len(BAGS)], g, True, True)
    # узел и «уши»
    z = float(Z[1].max())
    g.lathe([(0.17, -0.05), (0.128, -0.018), (0.098, 0.012), (0.080, 0.042), (0.072, 0.070), (0.069, 0.110)], BAGS[m % len(BAGS)], T_(0, 0, z - 0.02), 44, 60)
    g.lathe([(0.075 + 0.030 * cos(a), 0.075 + 0.030 * sin(a)) for a in np.linspace(-pi, pi, 17)], TIE[seed % 2], T_(0, 0, z - 0.02), 44, 180)
    tuft(g, BAGS[m % len(BAGS)], q, z)
    _M[k] = g.done()
    return _M[k]


def lay_():
    """Где лежат мешки: (x, y, z, радиус, краска, поворот, наклон)."""
    L = []
    q = rnd(4)
    for i, (x, y, z, r, m) in enumerate((
        (-0.74, 0.62, 0.30, 0.42, 0), (0.70, 0.50, 0.28, 0.40, 1), (0.02, 0.95, 0.24, 0.36, 3),
        (-0.82, 1.42, 0.34, 0.44, 2), (0.80, 1.30, 0.34, 0.45, 0), (-0.72, 1.05, 0.92, 0.34, 1),
        (0.84, 2.10, 0.36, 0.44, 3), (-0.84, 2.20, 0.36, 0.43, 0), (0.80, 1.72, 1.02, 0.36, 2),
        (-0.86, 1.80, 1.06, 0.37, 3), (0.10, 1.62, 0.16, 0.42, 1), (0.0, 2.42, 0.06, 0.44, 0),
        (0.88, 2.88, 0.50, 0.42, 1), (-0.88, 2.95, 0.48, 0.42, 2), (0.90, 2.52, 1.14, 0.33, 0), (-0.92, 2.62, 1.16, 0.33, 1),
    )):
        L.append((x, y, F0 + z, r, m, q.uniform(0, 360), q.uniform(-16, 16) * (i != 11), q.uniform(-16, 16) * (i != 11), i))
    return L


LAY = lay_()


def press(yp):
    """Как плита в y = yp сдвигает и мнёт мешки: [(y, сжатие вдоль y)]."""
    out_ = [None] * len(LAY)
    for col in (-1, 0, 1):
        for lv in (0, 1):
            I = [i for i, b in enumerate(LAY) if (np.sign(b[0]) if abs(b[0]) > 0.4 else 0) == col and (b[2] - F0 > 0.8) == bool(lv)]
            I.sort(key=lambda i: LAY[i][1])
            e = yp  # до сих пор всё занято
            for n, i in enumerate(I):
                y, r = LAY[i][1], LAY[i][3]
                s = 1.0
                if y - 0.88 * r < e:
                    room = max(0.0, e - (y - 0.88 * r))
                    s = max(0.52, 1 - 0.62 * room / r)
                    y = max(y, e + 0.88 * r * s)
                out_[i] = (y, s)
                e = max(e, y + 0.80 * r * s) if s < 1 else -9
                if s >= 1:
                    e = -9
    return out_


def junk():
    """Мелочь: коробка, пицца, бутылки, банки, кожура, рыбка, огрызок."""
    if "junk" in _M:
        return _M["junk"]
    J = {}
    g = Geo()
    u = fx("mbox")
    w, d, h = 0.52, 0.40, 0.38
    g.box((0, 0, h / 2), (w, d, h), CARDP)
    quad(g, (w / 2, d / 2 + 0.002, 0), (-1, 0, 0), (0, 0, 1), w, h, CARD, u)
    for s in (-1, 1):  # створки
        g.face([(s * w / 2, -d / 2, h), (s * w / 2, d / 2, h), (s * (w / 2 + 0.13), d / 2, h + 0.10), (s * (w / 2 + 0.13), -d / 2, h + 0.10)][:: 1 if s > 0 else -1], CARDP)
        g.face([(s * w / 2, -d / 2, h), (s * w / 2, d / 2, h), (s * (w / 2 + 0.13), d / 2, h + 0.10), (s * (w / 2 + 0.13), -d / 2, h + 0.10)][:: -1 if s > 0 else 1], CARDP)
    J["box"] = g.done()
    g = Geo()
    g.box((0, 0, 0.022), (0.36, 0.36, 0.044), CARDP)
    quad(g, (-0.18, -0.18, 0.0455), (1, 0, 0), (0, 1, 0), 0.36, 0.36, CARD, fx("mpizza"))
    J["pizza"] = g.done()
    for k, m in (("bottle", GLASSG), ("bottleb", GLASSB)):
        g = Geo()
        g.lathe([(0, 0), (0.036, 0.0), (0.040, 0.008), (0.040, 0.17), (0.034, 0.20), (0.017, 0.245), (0.014, 0.30), (0.0165, 0.302), (0.0165, 0.318), (0.010, 0.32)], m, None, 48)
        g.lathe([(0.0408, 0.05), (0.0408, 0.135)], SHIRTL, None, 48)
        J[k] = g.done()
    for i in (0, 1):
        g = Geo()
        g.lathe([(0, 0.004), (0.026, 0.0), (0.033, 0.012), (0.033, 0.108), (0.027, 0.121), (0.0265, 0.118), (0, 0.114)], CAN[i], None, 48)
        g.lathe([(0, 0.1145), (0.026, 0.1185)], TIN, None, 48)
        g.lathe([(0.0332, 0.045), (0.0332, 0.075)], TIN, None, 48)
        J[f"can{i}"] = g.done()
    g = Geo()  # кожура банана
    for a in range(4):
        M = R_("z", a * 90 + 20)
        P = np.array([(0.0, 0, 0.055), (0.035, 0, 0.062), (0.075, 0, 0.045), (0.110, 0, 0.012), (0.142, 0, 0.004)])
        W_ = [0.010, 0.019, 0.021, 0.016, 0.004]
        P, W_ = F.kit_curve(np.c_[P, W_], 15)[:, :3], F.kit_curve(np.c_[P, W_], 15)[:, 3]
        for o, m, dz, rev in ((1, BANANA, 0.004, 1), (2, BANI, 0.0, -1)):
            for i in range(14):
                A = [(P[i][0], -W_[i], P[i][2] + dz), (P[i + 1][0], -W_[i + 1], P[i + 1][2] + dz), (P[i + 1][0], W_[i + 1], P[i + 1][2] + dz), (P[i][0], W_[i], P[i][2] + dz)]
                g.face(A[::rev], m, M=M)
    g.lathe([(0.012, 0.045), (0.011, 0.075), (0.006, 0.098), (0, 0.10)], BANANA, None, 10)
    J["banana"] = g.done()
    g = Geo()
    g.face([(-0.22, -0.09, 0), (0.22, -0.09, 0), (0.22, 0.09, 0), (-0.22, 0.09, 0)], CUTP, fx("mfish"))
    g.face([(0.22, -0.09, -0.002), (-0.22, -0.09, -0.002), (-0.22, 0.09, -0.002), (0.22, 0.09, -0.002)], CUTP, [fx("mfish")[i] for i in (1, 0, 3, 2)])
    J["fish"] = g.done()
    g = Geo()  # огрызок
    g.lathe([(0, 0.002), (0.010, 0.0), (0.019, 0.002), (0.0255, 0.007), (0.0280, 0.0135), (0.0265, 0.0195), (0.0215, 0.0235)], APPLE, None, 44, 60)
    g.lathe([(0.0215, 0.0235), (0.0160, 0.028), (0.0125, 0.034), (0.0112, 0.041), (0.0125, 0.048), (0.0165, 0.054), (0.0225, 0.0585)], BANI, None, 44, 60)
    g.lathe([(0.0225, 0.0585), (0.0275, 0.0625), (0.0290, 0.0685), (0.0265, 0.0745), (0.0200, 0.0785), (0.0110, 0.0785), (0.0040, 0.0750), (0, 0.0735)], APPLE, None, 44, 60)
    for a in (-0.5, 0.45):  # косточки
        g.lathe([(0, 0), (0.0022, 0.0022), (0.0026, 0.0050), (0.0014, 0.0085), (0, 0.0100)], SOLEB, R_("z", math.degrees(a) - 90) @ T_(0.0108, 0, 0.036), 14, 60)
    g.tube([(0, 0, 0.068), (0.004, 0, 0.085), (0.012, 0, 0.098)], 0.002, CARDP, 6)
    J["apple"] = g.done()
    _M["junk"] = J
    return J


SHIRTL = mat2("fff4dc", "e8d4a8", "8a7090", "3a2a4c", "ffffff", "e0b880", hard=0, hiw=0.4)


# ------------------------------------------------------------ ноги
def frame3(x, y, z, p):
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, p
    return M


def shoe(g, M, o):
    """Туфля со шнурками: щиколотка в нуле, носок в +y."""
    g.o = o
    R = []
    for y, w, h in ((-0.104, 0.018, 0.050), (-0.096, 0.036, 0.078), (-0.050, 0.046, 0.094), (0.010, 0.048, 0.092), (0.060, 0.049, 0.076), (0.115, 0.053, 0.060), (0.165, 0.049, 0.052), (0.200, 0.036, 0.044), (0.218, 0.014, 0.030)):
        A = np.linspace(0, 2 * pi, 28, endpoint=False)
        q = np.stack([w * np.cos(A), np.full(28, y), 0.020 + (h - 0.020) * np.clip(np.sin(A), -0.05, 1) - 0.085], 1)
        R.append((q @ M[:3, :3].T + M[:3, 3])[::-1])
    F.shell(R, SHOEB, g, True, True)
    P = [(w * c_, y_, -0.087) for w, c_, y_ in ((0.030, -1, -0.106), (0.050, -1, -0.03), (0.046, -1, 0.04), (0.057, -1, 0.12), (0.040, -1, 0.205), (0.012, -1, 0.228), (0.012, 1, 0.228), (0.040, 1, 0.205), (0.057, 1, 0.12), (0.046, 1, 0.04), (0.050, 1, -0.03), (0.030, 1, -0.106))]
    g.loft(P[::-1], [(a, b, -0.062) for a, b, _ in P[::-1]], SOLEB, True, True, M)
    z = lambda y: float(np.interp(y, (0.010, 0.060, 0.115, 0.165), (0.092, 0.076, 0.060, 0.052))) - 0.085 + 0.003
    for i, y in enumerate((0.022, 0.044, 0.066, 0.088)):  # шнурки крест-накрест
        for k in (-1, 1):
            g.tube([(M @ [k * x, y + 0.008 * x / 0.026, z(y) - 0.10 * x * x / 0.026, 1])[:3] for x in np.linspace(-0.026, 0.026, 6)], 0.0032, LACE, 6)
    for k in (-1, 1):  # бантик
        g.tube([(M @ [*p, 1])[:3] for p in ((0, 0.012, z(0.012)), (k * 0.022, 0.004, z(0.01) + 0.016), (k * 0.040, 0.010, z(0.01) + 0.004), (k * 0.020, 0.018, z(0.01) + 0.004), (0, 0.012, z(0.012)))], 0.0032, LACE, 6)


def trouser(g, P, R, m, sk, n=96, k=170):
    """Штанина: стрелка спереди, складки у колена и залом над туфлей. P, R — как у limb, sk — номер точки колена."""
    from scipy.interpolate import PchipInterpolator

    P, R = np.asarray(P, "f8"), np.asarray(R, "f8")
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    u = np.linspace(0, s[-1], k)
    Q, q = PchipInterpolator(s, P)(u), PchipInterpolator(s, R)(u)
    d = np.gradient(Q, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    A = np.linspace(0, 2 * pi, n, endpoint=False)
    c, f = np.cos(A), np.sin(A)  # вбок и вперёд
    cr = np.exp(-(((A - pi / 2) / 0.11) ** 2))
    out_ = []
    for i in range(k):
        x = un(np.array([1.0, 0, 0]) - d[i] * d[i][0])
        y = np.cross(d[i], x)
        a, e = u[i] - s[sk], u[i] - s[-1]
        kn, an = math.exp(-((a / 0.080) ** 2)), math.exp(-(((e + 0.085) / 0.050) ** 2))
        w = 1 + 0.030 * kn * np.sin(a * 2 * pi / 0.080 + 1.5 * c + 0.6) * (0.35 + 0.65 * abs(c)) + 0.040 * an * np.sin(e * 2 * pi / 0.062 + 1.1 * f + 0.5 * c)
        w = w + 0.030 * cr * (1 - 0.8 * kn) * min(1, i / 6, (k - 1 - i) / 3)
        out_.append(Q[i] + c[:, None] * x * (q[i, 0] * w)[:, None] + f[:, None] * y * (q[i, 1] * w)[:, None])
    return F.shell(out_, m, g, True, True)


def legs(hip, ank, toe=(0.0, 0.0), out_=(24, 24), bend=(0, 0.25, 1.0), k=1.18):
    """Ноги лежащего: hip — таз (x, y, z), ank — щиколотки левой и правой, toe — наклон носков от себя, out_ — носки врозь, градусы."""
    g = Geo()
    for j, s in enumerate((-1, 1)):
        H_ = np.asarray(hip, "f8") + [s * 0.115, 0, 0]
        K, A = F.ik(H_, ank[j], 0.50, 0.47, np.asarray(bend, "f8") + [s * 0.35, 0, 0])
        d1, d2 = un(K - H_), un(A - K)
        g.o = 5 + (s > 0)
        e = A - d2 * 0.120
        trouser(g, [H_ - d1 * 0.20, H_ + d1 * 0.12, K - d1 * 0.10, K - d1 * 0.01, K + d2 * 0.09, e - d2 * 0.14, e - d2 * 0.02, e], [(0.128, 0.128), (0.112, 0.114), (0.088, 0.094), (0.086, 0.094), (0.080, 0.086), (0.070, 0.076), (0.078, 0.084), (0.076, 0.082)], TROU, 3)
        g.o = 11 + (s > 0)
        F.limb(g, [e - d2 * 0.03, A - d2 * 0.02, A + d2 * 0.03], [(0.047, 0.052), (0.042, 0.048), (0.044, 0.052)], SOCK, 24, 10)
        for q in (0.055, 0.085):
            F.limb(g, [A - d2 * (q + 0.008), A - d2 * (q - 0.008)], [(0.0455, 0.0512), (0.0455, 0.0512)], SOCKY, 24, 3, cap0=False, cap1=False)
        up = un(-d2)
        f = un(np.array([0, 0, 1.0]) - up * up[2])
        M = frame3(np.cross(f, up), f, up, A + d2 * 0.02) @ R_("z", s * out_[j]) @ R_("x", -toe[j])
        shoe(g, M @ T_(0, 0, 0.02) @ S_(k), 7 + (s > 0))
    return g.done()


# ------------------------------------------------------------ ворона
def crow(open_=0.0, folded=True):
    """Серая ворона, клюв в +y, лапы в нуле. open_ — клюв раскрыт 0…1."""
    k = ("crow", round(open_, 1), folded)
    if k in _M:
        return _M[k]
    g = Geo()
    n = 26
    A = np.linspace(0, 2 * pi, n, endpoint=False)

    def rg(y, w, h, z):
        return np.stack([w * np.cos(A), np.full(n, y), z + h * np.sin(A)], 1)

    g.o = 1
    F.shell([rg(y, w, h, z) for y, w, h, z in ((-0.185, 0.020, 0.014, 0.115), (-0.150, 0.042, 0.032, 0.118), (-0.090, 0.066, 0.055, 0.125), (-0.020, 0.080, 0.075, 0.140), (0.045, 0.078, 0.078, 0.160), (0.090, 0.060, 0.064, 0.185), (0.118, 0.046, 0.050, 0.210), (0.130, 0.030, 0.034, 0.222))][::-1], CROWG, g, True, True)
    g.o = 2
    H_ = T_(0, 0.128, 0.246)
    g.lathe([(0, -0.058), (0.030, -0.050), (0.046, -0.026), (0.050, 0.004), (0.043, 0.030), (0.025, 0.046), (0, 0.051)], CROWB, H_, 26)
    F.shell([rg(0.075, 0.050, 0.046, 0.196), rg(0.100, 0.052, 0.052, 0.212), rg(0.128, 0.040, 0.042, 0.232)][::-1], CROWB, g, True, True)  # чёрный «слюнявчик»
    for s, a in ((1, 10 + 4), (-1, -14 * open_ - 1)):  # клюв
        M = H_ @ T_(0, 0.036, 0.0) @ R_("x", a * (1 if s > 0 else 1) * (0.4 + 0.6 * open_) - 6)
        Q = [(-0.014, 0, 0), (0.014, 0, 0), (0.010, 0, 0.018 * s), (-0.010, 0, 0.018 * s)]
        tip = [(-0.0015, 0.078, -0.006), (0.0015, 0.078, -0.006), (0.001, 0.078, -0.003), (-0.001, 0.078, -0.003)]
        g.loft(Q if s < 0 else Q[::-1], tip if s < 0 else tip[::-1], CROWF, True, True, M)
    for s in (-1, 1):
        g.lathe([(0, 0.0075), (0.0085, 0.0045), (0.0105, 0)], EYEW, H_ @ T_(s * 0.043, 0.020, 0.012) @ R_("y", s * 82), 12)
        g.lathe([(0, 0.0095), (0.0045, 0.0085), (0.0062, 0.004)], EYEB, H_ @ T_(s * 0.043, 0.021, 0.012) @ R_("y", s * 82), 10)
    g.o = 3
    P = [(-0.030, -0.15, 0.125), (0.030, -0.15, 0.125), (0.055, -0.335, 0.095), (0.0, -0.350, 0.093), (-0.055, -0.335, 0.095)]
    g.face(P, CROWF)
    g.face(P[::-1], CROWF)
    for s in (-1, 1):  # лапы
        g.tube([(s * 0.030, -0.005, 0.085), (s * 0.032, 0.010, 0.040), (s * 0.032, 0.0, 0.006)], 0.0055, CROWB, 8)
        for a in (-28, 0, 28, 180):
            g.tube([(s * 0.032, 0.0, 0.006), (s * 0.032 + 0.040 * sin(rad_(a)), 0.040 * cos(rad_(a)), 0.004)], 0.0042, CROWB, 6)
    if folded:
        for s in (-1, 1):
            g.o = 4 + (s > 0)
            R = []
            for y, h, z, x in ((0.075, 0.022, 0.165, 0.074), (0.040, 0.050, 0.158, 0.082), (-0.030, 0.058, 0.146, 0.084), (-0.110, 0.044, 0.130, 0.068), (-0.190, 0.024, 0.116, 0.046), (-0.265, 0.007, 0.106, 0.030)):
                B = np.linspace(0, 2 * pi, 16, endpoint=False)
                R.append(np.stack([s * (x + 0.010 * np.cos(B)), np.full(16, y), z + h * np.sin(B)], 1)[:: s])
            F.shell(R, CROWB, g, True, True)
    _M[k] = g.done()
    return _M[k]


def wing(s):
    """Раскрытое крыло: перья веером, плечо в нуле, размах в сторону s."""
    k = ("wing", s)
    if k in _M:
        return _M[k]
    g = Geo()
    g.o = 6
    lead = [(0.0, 0.05), (0.12, 0.085), (0.25, 0.070), (0.36, 0.020)]
    tips = [(0.475, -0.055), (0.470, -0.110), (0.440, -0.165), (0.395, -0.205), (0.335, -0.225), (0.26, -0.215), (0.18, -0.205), (0.10, -0.190), (0.0, -0.13)]
    notch = [(0.405, -0.070), (0.395, -0.115), (0.370, -0.150), (0.325, -0.170), (0.280, -0.180), (0.21, -0.178), (0.13, -0.170), (0.04, -0.140)]
    P = list(lead)
    for i, t_ in enumerate(tips):
        P.append(t_)
        if i < len(notch):
            P.append(notch[i])
    c0 = (0.10, -0.03)
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        for rev in (1, -1):
            T = [(s * c0[0], c0[1], 0.004 * rev), (s * a[0], a[1], 0.002 * rev), (s * b[0], b[1], 0.002 * rev)]
            g.face(T[:: rev * s * -1], CROWF)
    _M[k] = g.done()
    return _M[k]


def putcrow(X, M, flap=None, open_=0.0):
    """flap=None — сидит; иначе угол взмаха, градусы."""
    X.add(crow(open_, flap is None), M)
    if flap is not None:
        for s in (-1, 1):
            X.add(wing(s), M @ T_(s * 0.06, 0.0, 0.185) @ R_("y", -s * flap))


# ------------------------------------------------------------ снаружи
def outside():
    """Мусоровоз снаружи: кузов, рама, фонари, кабина, колёса."""
    if "out" in _M:
        return _M["out"]
    g = Geo()
    x = HW + 0.17
    z0, z1 = F0 - 0.10, ZC + 0.12
    u = fx("mcity")
    quad(g, (-x, DEEP, z0), (0, -1, 0), (0, 0, 1), DEEP, z1 - z0, OUT_, u)
    quad(g, (x, 0, z0), (0, 1, 0), (0, 0, 1), DEEP, z1 - z0, OUT_, u)
    g.box((0, DEEP / 2, z1 + 0.04), (2 * x + 0.1, DEEP + 0.1, 0.10), OUTD, ch=0.03)
    g.face([(x, DEEP, z0), (-x, DEEP, z0), (-x, DEEP, z1), (x, DEEP, z1)], OUTD)
    for s in (-1, 1):
        for i in range(6):
            g.box((s * (x + 0.03), 0.35 + i * 0.86, (z0 + z1) / 2), (0.07, 0.10, z1 - z0), OUTD, ch=0.015)
        # бункер сзади: бок трапецией
        P = [(-0.05, z0 - 0.25), (0.05, z1), (-0.42, z1 - 0.15), (-1.02, z0 + 0.95), (-0.98, z0 - 0.22)]
        A = [(s * (x - 0.02), y, z) for y, z in P]
        B = [(s * (x - 0.12), y, z) for y, z in P]
        g.loft(A, B, OUTD, True, True)
        g.loft(B, A, OUTD, True, True)
        v = fx("mchev")
        quad(g, (s * (x - 0.07) - 0.09, -1.03, z0 - 0.20), (1, 0, 0), (0, 0, 1), 0.18, 1.12, YELB, v)
        g.box((s * (x - 0.07), -1.0, z0 + 0.36), (0.16, 0.05, 1.16), PLATEE)
        for z, m in ((z0 + 1.12, REDL), (z0 + 1.30, ORL)):
            g.lathe([(0.075, 0), (0.075, 0.03), (0.05, 0.045), (0, 0.05)], m, T_(s * (x - 0.07), -0.99, z) @ R_("x", 90), 20)
        g.box((s * 0.85, -0.55, 0.55), (0.5, 0.04, 0.5), BLKM)
    g.box((0, -0.98, z0 - 0.10), (2 * x - 0.1, 0.12, 0.28), OUTD, ch=0.02)  # борт бункера
    v = fx("mchevh")
    quad(g, (-1.18, -1.045, z0 - 0.23), (1, 0, 0), (0, 0, 1), 2.36, 0.24, YELB, v)
    quad(g, (-0.26, -1.05, z0 - 0.42), (1, 0, 0), (0, 0, 1), 0.52, 0.11, CUTP, fx("mplate"))
    g.box((0, -1.06, 0.52), (2.2, 0.36, 0.06), BLKM, ch=0.01)  # подножка
    g.box((0, -0.22, z1 - 0.06), (2 * x - 0.02, 0.44, 0.40), OUTD, ch=0.04)
    quad(g, (-1.15, -0.445, z1 - 0.22), (1, 0, 0), (0, 0, 1), 2.30, 0.34, OUT_, fx("mrear"))
    g.box((0, DEEP / 2 + 0.6, 0.78), (0.9, DEEP + 2.6, 0.22), BLKM)  # рама
    # кабина
    c = DEEP + 0.25
    g.box((0, c + 0.95, 1.15), (2.42, 1.9, 1.05), CABW, ch=0.07)
    g.loft([(-1.21, c, 1.66), (1.21, c, 1.66), (1.21, c + 1.88, 1.66), (-1.21, c + 1.88, 1.66)], [(-1.12, c + 0.05, 2.62), (1.12, c + 0.05, 2.62), (1.12, c + 1.55, 2.62), (-1.12, c + 1.55, 2.62)], CABW, False, True)
    for s in (-1, 1):
        P = [(s * 1.212, c + 0.45, 1.72), (s * 1.212, c + 1.72, 1.72), (s * 1.135, c + 1.46, 2.46), (s * 1.135, c + 0.45, 2.46)]
        g.face(P if s > 0 else P[::-1], CABG)
        g.box((s * 1.42, c + 1.62, 2.05), (0.10, 0.10, 0.52), BLKM, ch=0.02)
        g.tube([(s * 1.15, c + 1.62, 2.2), (s * 1.42, c + 1.62, 2.24)], 0.02, BLKM, 6)
    w = wheels.wheel("van")
    k = 0.50 / wheels.CARS["van"]["rw"]
    _M["ow"] = [(T_(s * 1.02, y, 0.50) @ (np.eye(4) if s > 0 else R_("z", 180)) @ S_(k * 1.35, k, k)) for y in (0.55, 1.75, c + 1.0) for s in (-1, 1)]
    _M["owg"] = w
    _M["out"] = g.done()
    return _M["out"]
