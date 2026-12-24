"""Вторая половина Москвы: Кремль за рекой, мост, кораблик. Река вдоль x, 1 = 1 м."""
from lib import *
import night, city, wheels, towers

BRICK3 = mat2("e0705a", "b0423c", "4a1a3c", "1e0a20", "ffc0a0", "7a4a8a", hiw=0.5, line=0.5)
BRICKD = mat2("b8504a", "8a3038", "3a1434", "1a081c", "ffb090", "6a3a7a", hiw=0.4, line=0.5)
WHT = mat2("fff4dc", "e0cfc0", "5c5c94", "1c2048", "ffffff", "8a9ad8", hiw=0.7, line=0.5)
OCH = mat2("ffd88a", "e0a85c", "6c4a68", "2a1a3c", "fff0c8", "9a7a9a", hiw=0.6, line=0.45)
GRN = mat2("7fd0a8", "3f8f80", "173e5c", "081a34", "d0ffe8", "4a90a0", hiw=0.7, line=0.5)
GOLDD = mat2("ffe68a", "f0aa3c", "8a4a3c", "34162a", "ffffff", "ffc060", hard=0, hiw=1.0, line=0.6, ref=0.30)
STARR = lum("ff4038", 1.0)
STARO = mat2("8a3a48", "6a2438", "34102a", "180818", "c06a70", "5a2a48", line=0.5)
WARMW = lum("ffd884", 0.85)
OFFW = mat2("26366e", "1c2856", "101a40", "080c22", "5a70b0", "26366e", line=0, hiw=0)
DECK = mat2("a8b6dc", "7484b4", "26346a", "0c1436", "e0e8ff", "5a70b4", line=0.5)
BOATM = mat2("ffffff", "dfe6fa", "6a7ab4", "1c2756", "ffffff", "8fa6e8", line=0.5)
HILL = mat2("6fae8a", "3a7a6a", "173a58", "081a30", "c8ffd8", "4a8a8a", line=0.3)
RY0, RY1 = 40.0, 112.0  # берега
_K = {}


def tent(g, x, y, z, w, h, m, n=4, tw=0.0):
    q = R_("z", 45 if n == 4 else 0)
    r = w / 2 * (math.sqrt(2) if n == 4 else 1)
    g.lathe([(r, 0), (r * 0.72, h * 0.22), (0.02, h)], m, T_(x, y, z) @ q, n, 20)


def ktower(g, x, y, w, h1, h2, h3, clock=False, rnd_=False, star=True, S=None):
    """Башня: четверик, белый пояс, верхний ярус, шатёр, звезда."""
    if rnd_:
        g.lathe([(w * 0.56, 0), (w * 0.50, h1)], BRICK3, T_(x, y, 0), 14)
        g.lathe([(w * 0.58, h1), (w * 0.60, h1 + 1.2), (w * 0.60, h1 + 3.4)], BRICKD, T_(x, y, 0), 14)
    else:
        g.loft([(x - w / 2 - 0.5, y - w / 2 - 0.5, 0), (x + w / 2 + 0.5, y - w / 2 - 0.5, 0), (x + w / 2 + 0.5, y + w / 2 + 0.5, 0), (x - w / 2 - 0.5, y + w / 2 + 0.5, 0)], [(x - w / 2, y - w / 2, h1), (x + w / 2, y - w / 2, h1), (x + w / 2, y + w / 2, h1), (x - w / 2, y + w / 2, h1)], BRICK3)
        g.box((x, y, h1 + 0.4), (w + 1.6, w + 1.6, 1.2), WHT)
        for i in range(6):
            for s in (-1, 1):
                a = -w / 2 + 0.4 + i * (w - 0.8) / 5
                g.box((x + a, y + s * w / 2, h1 + 2.0), (w / 9, 0.8, 2.2), BRICKD)
                g.box((x + s * w / 2, y + a, h1 + 2.0), (0.8, w / 9, 2.2), BRICKD)
        for j in range(int(h1 / 7)):
            for s in (-0.22, 0.22):
                g.box((x + s * w, y - w / 2 - 0.35 * (1 - j * 7 / h1), 4.5 + j * 7), (w * 0.10, 0.5, 2.6), WHT)
                g.box((x + s * w, y - w / 2 - 0.35 * (1 - j * 7 / h1) - 0.2, 4.3 + j * 7), (w * 0.055, 0.5, 1.9), S["win"])
    v = w * 0.68
    if h2:
        g.box((x, y, h1 + h2 / 2), (v, v, h2), BRICK3)
        g.box((x, y, h1 + h2 + 0.3), (v + 1.2, v + 1.2, 1.0), WHT)
        for s in (-0.25, 0.25):
            g.box((x + s * v, y - v / 2 - 0.05, h1 + h2 * 0.55), (v * 0.22, 0.4, h2 * 0.46), S["win"])
        if clock:
            for M in (fr((x, y - v / 2 - 0.4, h1 + h2 * 0.60), (1, 0, 0), (0, 0, 1), (0, -1, 0)), fr((x - v / 2 - 0.4, y, h1 + h2 * 0.60), (0, -1, 0), (0, 0, 1), (-1, 0, 0))):
                g.lathe([(0, 0.35), (v * 0.36, 0.35), (v * 0.40, 0)], S["clock"], M, 24)
                g.lathe([(v * 0.36, 0.45), (v * 0.42, 0.45), (v * 0.44, 0)], GOLDD, M, 24)
                g.box((0, v * 0.12, 0.5), (v * 0.05, v * 0.24, 0.12), BRICKD, M)
                g.box((v * 0.08, 0, 0.5), (v * 0.16, v * 0.05, 0.12), BRICKD, M)
    z = h1 + h2
    tent(g, x, y, z + 0.8, v if h2 else w * 0.94, h3, GRN, 12 if rnd_ else 4)
    z += h3
    g.lathe([(0.35, -2), (0.2, 3)], GOLDD, T_(x, y, z), 6)
    if star:
        for a in (0, 180):
            g.star(3.4, S["star"], T_(x, y, z + 5.6) @ R_("z", a) @ T_(0, -0.05, 0) @ fr((0, 0, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0)))


def dome(g, x, y, z, r, S, cross=True):
    g.lathe([(r * 0.66, 0), (r * 0.62, r * 0.9)], WHT, T_(x, y, z - r * 0.9), 12)
    g.lathe([(r * 0.70, 0), (r * 1.0, r * 0.45), (r * 0.98, r * 0.85), (r * 0.66, r * 1.45), (r * 0.22, r * 1.95), (r * 0.06, r * 2.5)], GOLDD, T_(x, y, z), 16, 50)
    if cross:
        g.box((x, y, z + r * 2.9), (0.22, 0.22, r * 1.0), GOLDD)
        g.box((x, y, z + r * 3.0), (r * 0.5, 0.22, 0.22), GOLDD)


def cathedral(g, x, y, w, d, h, r, S):
    g.box((x, y, h / 2), (w, d, h), WHT)
    g.box((x, y, h + 0.4), (w + 1.4, d + 1.4, 0.9), GOLDD)
    for i in range(4):
        g.box((x - w / 2 + w * (i + 0.5) / 4, y - d / 2 - 0.1, h * 0.55), (w * 0.09, 0.5, h * 0.42), S["win"])
        g.lathe([(0, 0.4), (w * 0.115, 0.4), (w * 0.125, 0)], WHT, fr((x - w / 2 + w * (i + 0.5) / 4, y - d / 2, h), (1, 0, 0), (0, 0, 1), (0, -1, 0)), 16)
    for a, b in ((-0.30, -0.28), (0.30, -0.28), (-0.30, 0.28), (0.30, 0.28)):
        dome(g, x + a * w, y + b * d, h + r * 1.7, r * 0.72, S)
    dome(g, x, y, h + r * 2.6, r * 1.1, S)


def kreml(on):
    """Кремль: on — подсветка включена."""
    if on in _K:
        return _K[on]
    S = dict(win=WARMW if on else OFFW, star=STARR if on else STARO, clock=lum("fff6d8", 0.6) if on else OFFW)
    g = Geo()
    y0 = RY1 + 16
    for i in range(94):  # стена с зубцами
        x = -141 + i * 3.0
        g.box((x, y0, 9.6), (1.7, 1.4, 2.6), BRICKD)
    g.box((0, y0, 4.2), (284, 2.6, 8.4), BRICK3)
    g.box((0, y0 - 1.5, 8.2), (284, 0.5, 0.6), WHT)
    for x, w, a, b, c, ck, r in ((-142, 11, 21, 0, 20, False, True), (-92, 9, 17, 7, 11, False, False), (-44, 9, 16, 8, 12, False, False), (10, 9, 17, 6, 12, False, False), (62, 9, 16, 8, 11, False, False), (142, 12, 20, 0, 19, False, True)):
        ktower(g, x, y0, w, a, b, c, ck, r, r, S)
    ktower(g, 96, y0 + 74, 15, 34, 18, 20, True, False, True, S)  # Спасская
    ktower(g, -128, y0 + 66, 14, 26, 14, 18, False, False, True, S)
    # холм и сад
    g.loft([(-140, y0 + 2, 0), (140, y0 + 2, 0), (140, y0 + 90, 0), (-140, y0 + 90, 0)], [(-136, y0 + 26, 14), (136, y0 + 26, 14), (136, y0 + 90, 14), (-136, y0 + 90, 14)], HILL)
    M = T_(0, 0, 14)
    # дворец
    P = Geo()
    P.box((-48, y0 + 44, 11), (92, 22, 22), OCH)
    P.box((-48, y0 + 32.6, 22.4), (94, 1.6, 1.4), WHT)
    P.box((-48, y0 + 32.6, 8.0), (94, 1.4, 0.8), WHT)
    P.loft([(-95, y0 + 32, 23), (-1, y0 + 32, 23), (-1, y0 + 56, 23), (-95, y0 + 56, 23)], [(-88, y0 + 40, 29), (-8, y0 + 40, 29), (-8, y0 + 48, 29), (-88, y0 + 48, 29)], GRN)
    P.box((-48, y0 + 34, 27), (20, 6, 9), OCH)
    P.loft([(-58, y0 + 31, 31.5), (-38, y0 + 31, 31.5), (-38, y0 + 38, 31.5), (-58, y0 + 38, 31.5)], [(-51, y0 + 34, 39), (-45, y0 + 34, 39), (-45, y0 + 36, 39), (-51, y0 + 36, 39)], GRN)
    for i in range(21):
        for z, h in ((4.6, 4.4), (14.6, 7.4)):
            P.box((-92 + i * 4.4, y0 + 32.8, z), (1.9, 0.6, h), S["win"])
        P.box((-94.2 + i * 4.4, y0 + 32.6, 11), (0.8, 1.0, 22), WHT)
    # колокольня и соборы
    x, y = 26, y0 + 46
    P.lathe([(6.4, 0), (6.0, 21)], WHT, T_(x, y, 0), 8, 20)
    P.lathe([(6.8, 21), (6.8, 22.4)], WHT, T_(x, y, 0), 8, 20)
    P.lathe([(4.8, 22.4), (4.4, 38)], WHT, T_(x, y, 0), 8, 20)
    P.lathe([(5.0, 38), (5.0, 39)], WHT, T_(x, y, 0), 8, 20)
    P.lathe([(3.5, 39), (3.2, 50)], WHT, T_(x, y, 0), 12)
    for z, r in ((13, 6.2), (30, 4.6), (44, 3.4)):
        for a in range(8):
            P.box((r * 0.94, 0, 0), (0.4, r * 0.34, r * 0.95), S["win"], T_(x, y, z) @ R_("z", 22.5 + 45 * a))
    dome(P, x, y, 51, 4.6, S)
    P.box((x + 14, y + 2, 12), (16, 12, 24), WHT)
    dome(P, x + 14, y + 2, 28, 3.4, S)
    cathedral(P, 62, y0 + 48, 30, 22, 22, 4.0, S)
    cathedral(P, 4, y0 + 66, 22, 18, 18, 3.2, S)
    q = P.done()
    h = r4.Heap()
    h.add(g.done()).add(q, M)
    V, N, T, G, U = h.done()
    _K[on] = dict(V=V, N=N, U=U, T=T, G=G, O=np.ones(len(T)))
    return _K[on]


def bridge(on):
    """Каменный мост: пологая арка, фонари, огни машин."""
    k = ("br", on)
    if k in _K:
        return _K[k]
    g = Geo()
    x = 176.0
    Y = np.linspace(RY0 - 26, RY1 + 26, 25)
    z = lambda y: 9.0 + 5.0 * (1 - ((y - 76) / 62) ** 2)
    for a, b in zip(Y, Y[1:]):
        for s in (-1, 1):
            g.face([(x + s * 9, a, z(a) - 1.5), (x + s * 9, b, z(b) - 1.5), (x + s * 9, b, z(b) + 1), (x + s * 9, a, z(a) + 1)][:: s], DECK)
        g.face([(x - 9, a, z(a)), (x + 9, a, z(a)), (x + 9, b, z(b)), (x - 9, b, z(b))], DECK)
        g.face([(x - 9, b, z(b) - 1.5), (x + 9, b, z(b) - 1.5), (x + 9, a, z(a) - 1.5), (x - 9, a, z(a) - 1.5)], DECK)
    for s in (-1, 1):
        A = [(x + s * 8.4, y, 2.0 + 9.0 * math.sqrt(max(0, 1 - ((y - 76) / 37) ** 2))) for y in np.linspace(RY0, RY1, 21)]
        g.tube(A, 0.9, DECK, 6)
        for y in Y[2:-2:2]:
            g.tube([(x + s * 8, y, z(y)), (x + s * 8, y, z(y) + 6.0)], 0.16, night.NPOLE, 5)
            g.lathe([(0, -0.8), (0.8, -0.3), (0.8, 0.3), (0, 0.8)], night.NBULB if on else OFFW, T_(x + s * 8, y, z(y) + 6.4), 8)
    _K[k] = g.done()
    return _K[k]


def boat():
    if "boat" in _K:
        return _K["boat"]
    g = Geo()
    P = lambda k, z: [(-15 * k, -2.6 * k, z), (9 * k, -2.8 * k, z), (15.5 * k, 0, z), (9 * k, 2.8 * k, z), (-15 * k, 2.6 * k, z)]
    g.loft(P(0.92, 0.0), P(1.0, 1.8), BOATM)
    g.box((-3, 0, 3.0), (20, 4.4, 2.4), BOATM)
    g.box((-3, 0, 4.4), (21, 4.9, 0.35), BRICK3)
    g.box((-2, 0, 5.6), (12, 3.6, 2.0), BOATM)
    g.box((-2, 0, 6.8), (13, 4.2, 0.3), BRICK3)
    for i in range(9):
        for s in (-1, 1):
            g.box((-12 + i * 2.2, s * 2.22, 3.1), (1.5, 0.12, 1.2), WARMW)
            if 1 < i < 7:
                g.box((-12 + i * 2.2, s * 1.82, 5.7), (1.4, 0.12, 1.0), WARMW)
    _K["boat"] = g.done()
    return _K["boat"]


def rground(n=4096, w=1024.0):
    k = n / w
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, k)
    c.translate(w / 2, w / 2 + 100)
    c.scale(1, -1)
    q = rnd(12)
    c.drawRect(skia.Rect.MakeLTRB(-w, -w, w, w), pt("243468"))
    for _ in range(900):
        x, y, r = q.uniform(-w / 2, w / 2), q.uniform(-w / 2, w / 2 + 100), q.uniform(6, 26)
        c.drawRect(skia.Rect.MakeXYWH(x, y, r, r * q.uniform(0.5, 1.6)), pt(("2a3a72", "2e3c76", "1f3a66", "323872")[q.integers(0, 4)]))
    c.drawRect(skia.Rect.MakeLTRB(-w, RY0 - 26, w, RY1 + 14), pt("3a4a88"))
    c.drawRect(skia.Rect.MakeLTRB(-w, RY0 - 22, w, RY0 - 6), pt("1c2656"))
    c.drawRect(skia.Rect.MakeLTRB(-w, RY1 + 4, w, RY1 + 13), pt("1c2656"))
    c.drawRect(skia.Rect.MakeLTRB(-w, RY0, w, RY1), pt("122a68"))
    for _ in range(700):
        x, y, l = q.uniform(-w / 2, w / 2), q.uniform(RY0 + 1, RY1 - 1), q.uniform(3, 16)
        c.drawPath(rr(x, y, l, 0.5, 0.25), pt(("2f56a8", "3f6cc4", "1a3880")[q.integers(0, 3)], 0.8))
    for i in range(-40, 41):  # свет фонарей на набережных
        for y in (RY0 - 4, RY1 + 3):
            g = skia.GradientShader.MakeRadial(skia.Point(0, 0), 1.0, [skia.ColorSetARGB(150, 255, 206, 130), skia.ColorSetARGB(0, 120, 90, 110)])
            c.save()
            c.translate(i * 14.0, y)
            c.scale(7, 5)
            c.drawCircle(0, 0, 1, skia.Paint(Shader=g, AntiAlias=True))
            c.restore()
    s.flushAndSubmit()
    m = 1024
    W_ = np.full((m, m), 40, "u1")
    y = lambda v: int(w / 2 + 100 - v)
    W_[y(RY1) : y(RY0)] = 235
    return a[..., :3].copy(), (-w / 2, w / 2 + 100, k), W_, (-w / 2, w / 2 + 100, 1.0, 0.2)


def place():
    """Место «за рекой» со всем, что стоит."""
    if "pl" in _K:
        return _K
    tx = night.street()["tx"]
    old = city.STONE[:], city.STON[:]
    city.STONE[:] = night.NST + [night.GST]
    city.STON[:] = night.NSO + [night.GSO]
    G = Geo()
    q = rnd(77)
    for _ in range(150):
        x, y = q.uniform(-420, 420), q.choice([q.uniform(-230, -2), q.uniform(250, 560)])
        w, d, h = q.uniform(24, 54), q.uniform(16, 26), q.uniform(14, 34) if y < 0 else q.uniform(20, 56)
        if y > 0 and abs(x) < 165 and y < 262 or y < 0 and abs(x) < 70 and y > -110:
            continue
        if y < 0 and abs(x) < 170:
            h = min(h, 20.0)
        city.block(G, tx, x - w / 2, y - d / 2, x + w / 2, y + d / 2, h, f"st{q.integers(0, 3)}", q.integers(0, 3), night.NROOF, cor=False)
    for _ in range(260):
        x, y = q.uniform(-700, 700), q.uniform(560, 1250)
        city.block(G, tx, x - 20, y - 10, x + 20, y + 10, q.uniform(18, 54), f"st{q.integers(0, 3)}", q.integers(0, 3), night.NROOF, cor=False)
    for sx in (-1, 1):
        for i in range(9):
            x = sx * (190 + i * 36)
            city.block(G, tx, x - 15, RY1 + 20, x + 15, RY1 + 42, q.uniform(20, 36), f"st{i % 3}", i % 3, night.NROOF, cor=False)
    city.highrise(G, tx, -210, 470, 0.9, 3)
    city.highrise(G, tx, 260, 520, 0.8, 3)
    city.STONE[:], city.STON[:] = old
    for i in range(-24, 25):
        for y in (RY0 - 3, RY1 + 3):
            x = i * 14.0
            G.tube([(x, y, 0), (x, y, 5.6)], 0.10, night.NPOLE, 5)
            G.lathe([(0, -0.55), (0.55, -0.2), (0.55, 0.2), (0, 0.55)], night.NBULB, T_(x, y, 5.9), 6)
    for y, z in ((RY0, 1), (RY1, 1)):
        G.box((0, y, 1.0), (1000, 1.2, 2.0), DECK)
    for i in range(60):
        x, y = q.uniform(-135, 135), RY1 + 16 + q.uniform(6, 24)
        night.ntree(G, x, y, q.uniform(5, 8), i)
    _K["low"] = G.done()
    g, gp, wm, wp = rground()
    b = night.street()["pl"]
    _K["pl"] = night.dress(Place(b.TX, g, gp, b.SK, b.sk, L=(-0.55, -0.62, 0.56), fog=(58, 88, 168, 220.0, 620.0, 0.42, 70.0), GW=wm, gw=wp, hgt=60.0, dark=0.62, bias=0.10, far=2600.0), lamps=False, wet=0.95, smear=0.03)
    towers.dress(_K["pl"], tx)
    for on in (False, True):
        kreml(on), bridge(on)
    return _K
