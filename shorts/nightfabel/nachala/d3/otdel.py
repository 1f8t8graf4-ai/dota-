"""Кредитный отдел: длинный зал, ряды столов, люди со спины, на экранах одно и то же. Метры, взгляд вдоль +y."""
from lib import *
from towers import sign3

DY, ROWS, COLS = 2.7, 11, (-4.35, -1.74, 1.74, 4.35)
YE = 30.6  # дальняя стена
FLOORC = ("243058", "2a3866")
DESK = mat2("d8925a", "a8643c", "4c2838", "26121e", "ffd8a4", "c8784a", hiw=0.7)
DESKB = mat2("5a6aa4", "3c4a80", "1a2248", "0a1030", "aabef0", "5a70b0", hiw=0.4)
MON = mat2("38426c", "222a4c", "0e142c", "060816", "8fa0d8", "3a4678", hiw=0.7)
SCR0 = lum("ffffff", 0.35, tex=1)
SCR1 = lum("ffffff", 0.75, tex=1)
PEOP = mat2("ffffff", "dfe4f8", "8a86b8", "3a2f5c", "ffffff", "ffffff", tex=1, cut=1, line=0, hiw=0)
CHAIR = mat2("3c4470", "272e54", "11152e", "060816", "8a9ad4", "48548c", hiw=0.6)
PAPR = mat2("fff6e6", "e8dccb", "8a80a8", "4d3a5c", "ffffff", "ffc8a0")
FLD = [mat2(a, b, c, "2a1024", "ffffff", d) for a, b, c, d in (("f0523f", "c93340", "6a1838", "f0604c"), ("ffc83c", "e09a28", "8a4a24", "ffb040"), ("4aa0f0", "2c70c8", "1c3a78", "50a0f0"))]
SHADE = lum("5ff0a0", 0.45)
LAMPB = mat2("ffdc88", "d8a040", "6e4630", "2c1a20", "fffbe0", "e0a050", hiw=0.8)
PANEL = lum("f2f6ff", 0.9)
SHELF = mat2("ffffff", "d6d8ee", "6a6aa0", "1a1a3c", "ffffff", "ffffff", tex=1, line=0, hiw=0)
COLUMN = mat2("7284c0", "4d5d98", "222c5c", "0c1234", "c8d6ff", "6078bc", hiw=0.5)
WALLE = mat2("3a4a88", "2a3870", "141c44", "0a1030", "8aa0e0", "3a4c90", hiw=0.4)
GOLD = lum("ffd45c", 0.55)
MULL = mat2("8fa2dc", "5f74b4", "26326a", "0c1234", "e0eaff", "6f88cc", hiw=0.7)
MW, MH = 1.12, 0.74


def screen(kind):
    def f(c):
        w, h = MW * 100, MH * 100
        if kind == 0:  # проверка: бланк и полоса, которая не двигается
            c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["2f62c8", "1d3f94"])))
            c.drawRect(skia.Rect.MakeWH(w, 13), pt("16306e"))
            lab(c, "ПРОВЕРКА", w / 2, 30, 13.5, BLACK(), pt("ffffff"))
            c.drawPath(rr(12, 46, w - 24, 12, 6), pt("16306e"))
            c.drawPath(rr(12, 46, 16, 12, 6), pt("8fd0ff"))
        else:
            c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["2fd07a", "129a55"])))
            c.drawRect(skia.Rect.MakeWH(w, 13), pt("0c6c3c"))
            s = "ОДОБРЕНО"
            lab(c, s, w / 2, 31, min(17, 17 * (w - 12) / lwid(s, 17, BLACK())), BLACK(), pt("ffffff"))
            p = skia.Path()
            p.moveTo(w / 2 - 13, 57)
            p.lineTo(w / 2 - 3, 66)
            p.lineTo(w / 2 + 15, 47)
            c.drawPath(p, pt("ffffff", 1, 6))

    return f


SK = ("f2b088", "e8a07c", "f6c09a", "d8926c", "f0ac86", "f8c8a4")
HA = ("2e2338", "8a8598", None, "7a3e24", "e8b458", "3a2a50")
SU = ("34508e", "4a4660", "2c6a6c", "a8405c", "5a4a90", "ece4f4")


def back(v):
    """Человек за столом со спины, 100 на 100: голова, плечи."""

    def f(c):
        sk, ha, su = SK[v], HA[v], SU[v]
        d = cmix(su, "140f38", 0.42)
        P = skia.Path()  # спина и плечи
        P.moveTo(6, 101)
        P.cubicTo(6, 74, 12, 62, 32, 57)
        P.cubicTo(42, 54.5, 43, 53, 43, 48)
        P.lineTo(57, 48)
        P.cubicTo(57, 53, 58, 54.5, 68, 57)
        P.cubicTo(88, 62, 94, 74, 94, 101)
        P.close()
        c.drawPath(P, pt(sh=lin(20, 40, 80, 100, [cmix(su, "ffffff", 0.14), su])))
        c.save()
        c.clipPath(P, skia.ClipOp.kIntersect, True)
        c.drawPath(kit.curve([(62, 50), (72, 66), (75, 84), (74, 104), (110, 104), (110, 46)]), pt(d))
        c.drawPath(kit.curve([(50, 57), (50.6, 80), (50, 104)]), pt(d, 0.8, 1.1))
        c.restore()
        c.drawPath(poly([(40, 53), (60, 53), (57, 58.5), (43, 58.5)]), pt("f4f2ff" if v != 5 else "c8bce0"))
        c.drawPath(rr(43.4, 42, 13.2, 13, 4), pt(sh=lin(43, 0, 57, 0, [sk, cmix(sk, "7a2c4c", 0.45)])))
        for s in (-1, 1):
            c.drawPath(ell(50 + s * 16.4, 32, 3.4, 5.4), pt(sk if s < 0 else cmix(sk, "7a2c4c", 0.4)))
        c.drawPath(ell(50, 29, 16.2, 20), pt(sh=lin(34, 0, 67, 0, [sk, sk, cmix(sk, "7a2c4c", 0.42)])))
        if ha:
            hd = cmix(ha, "0c0830", 0.45)
            q = skia.Path()
            if v == 4:  # длинные волосы
                q = kit.curve([(33, 30), (34, 13), (50, 6.5), (66, 13), (67.5, 30), (70, 56), (64, 74), (50, 77), (36, 74), (30, 56)])
            elif v == 3:  # пучок
                c.drawPath(ell(50, 8.5, 8.4, 7.4), pt(hd))
                c.drawPath(ell(49, 7.8, 7.0, 6.0), pt(ha))
                q = kit.curve([(33.4, 32), (34, 14), (50, 7.5), (66, 14), (66.6, 32), (62, 45), (50, 48.5), (38, 45)])
            else:
                q = kit.curve([(33.2, 31), (33.6, 14), (50, 7), (66.4, 14), (66.8, 31), (63, 40), (57, 43), (50, 44), (43, 43), (37, 40)])
            q.close()
            c.drawPath(q, pt(ha))
            c.save()
            c.clipPath(q, skia.ClipOp.kIntersect, True)
            c.drawPath(kit.curve([(58, 4), (61, 26), (58, 50), (56, 80), (80, 80), (80, 4)]), pt(hd))
            for i in range(3):
                c.drawPath(kit.curve([(40 + i * 4, 9 + i), (37 + i * 5, 26), (40 + i * 5, 46)]), pt(cmix(ha, "ffffff", 0.35), 0.8, 0.9))
            c.restore()
        else:  # лысый
            c.drawPath(kit.curve([(34, 36), (36, 45), (50, 48.5), (64, 45), (66, 36), (62, 41), (50, 43.5), (38, 41)]), pt("6a4a50"))
            c.drawPath(ell(43, 17, 5, 3.4), pt("ffffff", 0.75))
        if v == 5:  # наушники
            c.drawPath(kit.curve([(33, 31), (35, 11), (50, 4.5), (65, 11), (67, 31)]), pt("e2313c", 1, 3.4))
            for s in (-1, 1):
                c.drawPath(rr(50 + s * 17.6 - 3.4, 25, 6.8, 14, 3.2), pt("e2313c" if s < 0 else "9a1c38"))

    return f


def shelves(c):
    """Стеллаж с папками 2.7 на 3 м (в сотых)."""
    c.drawRect(skia.Rect.MakeWH(270, 300), pt("1c2450"))
    q = rnd(6)
    for j in range(5):
        y = 14 + j * 57
        x = 8
        while x < 258:
            w = q.uniform(7, 15)
            h = q.uniform(36, 47)
            b = ("e2505a", "f0b040", "4a90e0", "f4ead8", "44b088", "8a6ad0", "f4ead8")[q.integers(0, 7)]
            if q.random() < 0.90:
                c.drawRect(skia.Rect.MakeXYWH(x, y + 48 - h, w - 1.2, h), pt(b))
                c.drawRect(skia.Rect.MakeXYWH(x + w * 0.62, y + 48 - h, w * 0.38 - 1.2, h), pt("140f38", 0.30))
                c.drawRect(skia.Rect.MakeXYWH(x + 1.6, y + 48 - h + 7, w - 4.6, 9), pt("fff8e8", 0.92))
            x += w
        c.drawRect(skia.Rect.MakeXYWH(0, y + 48, 270, 5), pt("6a7cb8"))
        c.drawRect(skia.Rect.MakeXYWH(0, y + 53, 270, 3), pt("0e1434"))


def floor_(n=1024, k=20.0):
    a = np.zeros((2048, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, k)
    w, h = n / k, 2048 / k
    for i in range(int(w / 1.35) + 1):
        for j in range(int(h / 1.35) + 1):
            c.drawRect(skia.Rect.MakeXYWH(i * 1.35, j * 1.35, 1.35, 1.35), pt(FLOORC[(i + j) % 2]))
    c.drawRect(skia.Rect.MakeXYWH(w / 2 - 0.62, 0, 1.24, h), pt("7a2a4c"))  # дорожка
    for s_ in (-1, 1):
        c.drawRect(skia.Rect.MakeXYWH(w / 2 + s_ * 0.54 - 0.03, 0, 0.06, h), pt("e0a050"))
    s.flushAndSubmit()
    return a[..., :3].copy(), (-w / 2, 60.0, k)


_D = {}


def init():
    if _D:
        return _D
    D = _D
    tx = Tex(4096, 2600)
    tx.add("scr0", MW * 100, MH * 100, screen(0), 5.0)
    tx.add("scr1", MW * 100, MH * 100, screen(1), 5.0)
    for v in range(6):
        tx.add(f"p{v}", 100, 100, back(v), 4.6)
    tx.add("shelf", 270, 300, shelves, 3.0)
    tx.add("goldg", 4, 40, lambda c: c.drawRect(skia.Rect.MakeLTRB(-1, -1, 5, 41), pt(sh=lin(0, 0, 0, 40, ["fffbe6", "ffe79a", "ffc850", "ff9e38"], [0, 0.35, 0.7, 1]))), 12)
    g = Geo()  # стол с монитором
    g.box((0, 0, 0.73), (1.75, 0.86, 0.06), DESK, ch=0.01)
    g.box((0, 0.36, 0.38), (1.62, 0.05, 0.66), DESKB)
    for s in (-1, 1):
        g.box((s * 0.80, 0, 0.36), (0.05, 0.78, 0.70), DESKB)
    g.box((0, 0.20, 0.79), (0.34, 0.22, 0.03), MON)
    g.box((0, 0.24, 0.92), (0.07, 0.05, 0.28), MON)
    g.box((0, 0.21, 1.34), (MW + 0.07, 0.06, MH + 0.07), MON, ch=0.015)
    D["desk"] = g.done()
    for i, m in ((0, SCR0), (1, SCR1)):
        g = Geo()
        quad(g, (-MW / 2, 0.175, 1.34 - MH / 2), (1, 0, 0), (0, 0, 1), MW, MH, m, tx.full(f"scr{i}"))
        D[f"scr{i}"] = g.done()
    q = rnd(3)
    for v in range(3):  # что лежит на столе
        g = Geo()
        for i in range(5 + v * 4):
            g.box((0.64 + q.uniform(-0.015, 0.015), -0.05 + q.uniform(-0.02, 0.02), 0.775 + i * 0.027), (0.30, 0.40, 0.022), FLD[i % 3] if i % 2 == 0 else PAPR, R_("z", 0))
        g.lathe([(0.085, 0.76), (0.085, 0.785), (0.02, 0.80), (0.018, 1.06)], LAMPB, T_(-0.70, 0.10, 0), 14)
        g.box((-0.70, 0.02, 1.10), (0.30, 0.15, 0.075), SHADE, ch=0.02)
        D[f"stuff{v}"] = g.done()
    g = Geo()  # спинка кресла
    g.box((0, -0.92, 0.74), (0.60, 0.09, 0.62), CHAIR, ch=0.03)
    g.box((0, -0.70, 0.46), (0.56, 0.50, 0.09), CHAIR, ch=0.03)
    g.tube([(0, -0.70, 0.08), (0, -0.70, 0.44)], 0.035, MON)
    for i in range(5):
        a = i * 2 * pi / 5
        g.tube([(0, -0.70, 0.09), (0.30 * cos(a), -0.70 + 0.30 * sin(a), 0.05)], 0.022, MON)
    D["chair"] = g.done()
    for v in range(6):
        g = Geo()
        quad(g, (-0.46, 0, 0), (1, 0, 0), (0, 0, 1), 0.92, 0.92, PEOP, tx.full(f"p{v}"))
        D[f"p{v}"] = g.done()
    g = Geo()  # стены со стеллажами, колонны, свет
    Y = np.arange(-1, ROWS + 1) * DY
    for y in Y:
        for s in (-1, 1):
            x = s * 6.2
            P = [(x, y - 1.18, 0.05), (x, y + 1.18, 0.05), (x, y + 1.18, 3.05), (x, y - 1.18, 3.05)]
            P = P if s < 0 else [P[1], P[0], P[3], P[2]]
            g.face(P[::-1] if False else P, SHELF, tx.full("shelf"))
            g.box((x + s * 0.1, y + DY / 2, 2.2), (0.55, 0.32, 4.4), COLUMN)
            g.box((x + s * 0.25, y, 3.75), (0.2, DY, 1.35), WALLE)
        for x in (-3.4, 3.4):
            g.box((x, y + 0.2, 4.25), (3.5, 0.42, 0.05), PANEL)
        g.box((0, y + DY / 2, 4.42), (14, 0.16, 0.18), COLUMN)
    g.box((0, YE + 0.2, 2.3), (14.6, 0.4, 4.6), WALLE)
    g.box((0, YE - 0.05, 0.9), (13.4, 0.1, 0.08), GOLD)
    D["hall"] = g.done()
    s1, s2_ = sign3(tx, "КРЕДИТНЫЙ", 0.86, 0.16, None, 0.01), sign3(tx, "ОТДЕЛ", 0.86, 0.16, None, 0.01)
    D["sign"] = (s1, s2_)
    g = Geo()  # окно за спиной камеры
    for x in (-3.4, -1.7, 1.7, 3.4):
        g.box((x, 0, 2.4), (0.12, 0.16, 5.2), MULL)
    for z in (0.10, 4.6):
        g.box((0, 0, z), (9.0, 0.18, 0.16), MULL)
    D["win"] = g.done()
    GT, gt = floor_()
    sk = np.repeat(np.array([[int(h[i : i + 2], 16) for i in (0, 2, 4)] for h in ("0c1236", "121a48", "18225a", "1c2866")], "f4")[:, None], 8, 1)
    sky = cv2.resize(sk, (360, 90), interpolation=cv2.INTER_LINEAR).astype("u1")
    pl = Place(tx.done(), GT, gt, sky, (180.0, 90.0, 1.0), L=(-0.22, -0.42, 0.88), fog=(38, 54, 120, 14.0, 70.0, 1, 1), GW=np.full((64, 64), 255, "u1"), gw=(-60.0, 90.0, 64 / 150.0, 1.0), wet=0.34, hgt=4.0, dark=0.45)
    pl.smear = 0.008
    D["pl"] = pl
    return D


def hall(X, t, green, near=-99.0, folk=None):
    """green(row) — 0 проверка, 1 одобрено; near — ряды ближе этого места не ставим."""
    d = init()
    X.add(d["hall"])
    a, b = d["sign"]
    X.add(a, T_(0, YE - 0.35, 2.95)).add(b, T_(0, YE - 0.35, 1.72))
    for r in range(ROWS):
        y = 0.6 + r * DY
        if y < near:
            continue
        on = green(r)
        for i, x in enumerate(COLS):
            M = T_(x, y, 0)
            q = (r * 7 + i * 5 + r * i) % 6
            X.add(d["desk"], M).add(d[f"stuff{(r + i) % 3}"], M).add(d["chair"], M).add(d["scr1" if on else "scr0"], M)
            u = (r * 3.1 + i * 1.7) % 6.28
            if folk:
                folk(X, M, q, u, r)
            else:
                X.add(d[f"p{q}"], M @ T_(0.02 * sin(u), -0.80, 0.60) @ R_("y", 2.6 * sin(t * 2.4 + u)))
    return d
