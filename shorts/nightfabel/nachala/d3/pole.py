"""Дорога к воинской части ночью: поле, ферма, ворота. Продолжает к югу тот же мир, где стоит танк из ../../podpis3d."""
from lib import *
import base as Bs
import land

RX0, RX1, RC = -9.6, -2.4, -6.0  # края и середина дороги
Y1, Y2, Y3 = -53.0, -36.0, -19.2  # начало поля, межа, ворота

WHT = mat2("d9ab52", "b98440", "5e4660", "2a2348", "fff2b8", "8f6a72", hiw=0, line=0)
WHTT = mat2("ffe694", "f2c056", "8a6468", "33284c", "fff8cc", "c0907c", line=0, hiw=0)
WHTU = mat2("ffd66e", "e0a644", "74566a", "33284c", "fff8cc", "a87c78", line=0, hiw=0)
WHTB = mat2("8f6c4c", "6a5048", "33284e", "161234", "e0b880", "5a4a70", line=0, hiw=0)
ROAD = mat2("2a3e74", "293c70", "152046", "0d1636", "6f89c4", "263868", line=0, hiw=0)
DASH = mat2("f0f5ff", "e4ecfd", "5f73ac", "0d1636", "ffffff", "d6e2fa", line=0, hiw=0)
PUD = mat2("3a5796", "38548f", "1d2c5a", "0d1636", "6f89c4", "35508c", line=0, hiw=0)
EDGE = mat2("7a94d0", "7690cc", "33457c", "0d1636", "ffffff", "6f89c4", line=0, hiw=0)
LAWNN = mat2("5fa888", "3c7c78", "1a3560", "0c1a3e", "c0ffd0", "3a7a90", line=0, hiw=0)
TUFT = mat2("8fd49a", "57a184", "214668", "0f2048", "e0ffd0", "4f98a0", line=0, hiw=0)
BOARD = mat2("ffffff", "ffffff", "9fa6d4", "101a44", "ffffff", "ffffff", tex=1, hiw=0.2, line=0.8)
POST = mat2("8a6a5c", "64484a", "2a2042", "120e2a", "d8b090", "5a4a70")
TRR = mat2("ff6a4a", "dc3c34", "7c1c3a", "36091e", "ffd0b0", "ff7a50", hiw=0.7)
TRD = mat2("4a5684", "2c3560", "121834", "060a1c", "a8b8e8", "3c4c84")
HEAD = lum("fff3c8", 1.0)
WARM = lum("ffc75a", 0.85)
SKYB = mat2("8fb0e8", "5878b8", "223468", "0c1638", "e0ecff", "4a70b8")


def board(c, n, s, w, h=1.5):
    """Щит у дороги: номер в красном круге и название."""
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["2b56b8", "1c3a8c"])))
    c.drawRect(skia.Rect.MakeXYWH(0.07, 0.07, w - 0.14, h - 0.14), pt("ffffff", 1, 0.055))
    c.drawCircle(h / 2 + 0.06, h / 2, 0.50, pt("ffffff"))
    c.drawCircle(h / 2 + 0.06, h / 2, 0.42, pt("e2313c"))
    lab(c, str(n), h / 2 + 0.06, h / 2, 0.50, BLACK(), pt("ffffff"))
    a = h + 0.02
    q = 0.52
    f = kit.RUSSO()
    q *= min(1, (w - a - 0.28) / lwid(s, q, f))
    lab(c, s, (a + w - 0.22) / 2, h / 2, q, f, pt("ffffff"))


def signpost(tx, key, w, z=2.1, h=1.5):
    g = Geo()
    for s in (-1, 1):
        g.box((s * w * 0.32, 0.09, (z + h) / 2), (0.14, 0.12, z + h), POST)
    g.box((0, 0.02, z + h / 2), (w + 0.10, 0.06, h + 0.10), TRD)
    quad(g, (-w / 2, -0.03, z), (1, 0, 0), (0, 0, 1), w, h, BOARD, tx.full(key))
    return g.done()


def rows(x0, x1, y0, y1, near):
    """Пшеница грядами; near — откуда считать «близко к дороге»."""
    g = Geo()
    q = rnd(int(abs(x0) * 10) + 3)
    st = 0.62
    n = int(abs(x1 - x0) / st)
    sx = 1 if x1 > x0 else -1
    for i in range(n):
        x = x0 + sx * (i + 0.5) * st
        h = 0.80 + 0.07 * sin(i * 1.7)
        a, b = [(-0.27, 0), (-0.21, h * 0.72), (0, h), (0.21, h * 0.72), (0.27, 0)], None
        m = 1 if i < 14 else 1
        ys = np.linspace(y0, y1, 13 if i < 14 else 4)
        for ya, yb in zip(ys, ys[1:]):
            d0, d1 = 0.05 * sin(ya * 1.3 + i), 0.05 * sin(yb * 1.3 + i)
            for (u, z), (v, w) in zip(a, a[1:]):
                g.face([(x + v + d1, yb, w), (x + u + d1, yb, z), (x + u + d0, ya, z), (x + v + d0, ya, w)], WHT if z + w > h else WHTB)
        g.face([(x + u + 0.05 * sin(y0 * 1.3 + i), y0, z) for u, z in a], WHTB)
    return g.done()


def ears(x0, sx, y0, y1, n, dens=1.0):
    """Колосья над ближними грядами: тонкие, с остью; W — насколько точку качает ветер."""
    q = rnd(int(abs(x0) * 7) + 1)
    B = []
    for i in range(n):
        m = int((y1 - y0) / (0.036 + 0.012 * i) * dens)
        B.append(np.stack([x0 + sx * (i + 0.5) * 0.62 + q.uniform(-0.32, 0.32, m), q.uniform(y0, y1, m), q.uniform(0.84, 1.14, m), q.uniform(-0.10, 0.10, m), q.uniform(-0.10, 0.10, m), q.uniform(0, 3.14, m)], 1))
    B = np.concatenate(B)
    m = len(B)
    x, y, h, lx, ly, a = B.T
    e = 0.030
    P = lambda dx, dy, z: np.stack([dx, dy, z], 1)
    c, s_ = np.cos(a), np.sin(a)
    top = h - 0.10
    V = np.stack([
        P(x - c * 0.014, y - s_ * 0.014, 0 * h + 0.35), P(x + c * 0.014, y + s_ * 0.014, 0 * h + 0.35), P(x + lx * 0.6, y + ly * 0.6, h * 0.72),  # стебель
        P(x + lx * 0.55, y + ly * 0.55, h * 0.66), P(x + lx * 0.8 + c * e, y + ly * 0.8 + s_ * e, h * 0.80), P(x + lx * 0.8 - s_ * e, y + ly * 0.8 + c * e, h * 0.80),
        P(x + lx * 0.8 - c * e, y + ly * 0.8 - s_ * e, h * 0.80), P(x + lx * 0.8 + s_ * e, y + ly * 0.8 - c * e, h * 0.80), P(x + lx, y + ly, h + 0.02),
        P(x + lx * 0.9 - c * 0.006, y + ly * 0.9 - s_ * 0.006, h * 0.9), P(x + lx * 0.9 + c * 0.006, y + ly * 0.9 + s_ * 0.006, h * 0.9), P(x + lx * 1.5, y + ly * 1.5, h + 0.22),  # ость
    ], 1)
    T0 = [(0, 1, 2), (3, 4, 5), (3, 5, 6), (3, 6, 7), (3, 7, 4), (8, 5, 4), (8, 6, 5), (8, 7, 6), (8, 4, 7), (9, 10, 11)]
    k = np.arange(m)[:, None, None] * 12
    T = (np.array(T0)[None] + k).reshape(-1, 3).astype("i4")
    V = V.reshape(-1, 3)
    G = np.where((np.arange(m) % 3 == 0)[:, None], WHTU, WHTT) * np.ones((1, 10), "i4")
    G[:, 0] = WHT
    f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
    N = np.zeros_like(V)
    for i in range(3):
        np.add.at(N, T[:, i], f)
    N[:, 2] += 1e-3
    W_ = np.tile([0.2, 0.2, 0.8, 0.75, 0.9, 0.9, 0.9, 0.9, 1.1, 1.0, 1.0, 1.4], m)
    return dict(V=V, N=N, U=np.full((len(V), 2), -1.0), T=T, G=G.ravel(), O=np.ones(len(T)), W=W_)


def tractor():
    """Трактор носом в −y, колёса на земле."""
    g = Geo()
    g.box((0, -1.05, 1.30), (0.92, 2.0, 0.78), TRR, ch=0.10)
    g.box((0, -2.08, 1.22), (0.70, 0.08, 0.60), TRD)
    for i in range(4):
        g.box((0, -2.13, 1.02 + i * 0.13), (0.62, 0.04, 0.05), SKYB)
    g.box((0, 0.65, 1.05), (1.25, 1.5, 0.34), TRD)
    g.box((0, 0.62, 2.12), (1.36, 1.36, 1.44), WARM)
    for a in (-1, 1):
        for b in (-1, 1):
            g.box((a * 0.68, 0.62 + b * 0.68, 2.12), (0.12, 0.12, 1.50), TRR)
        g.box((a * 0.69, 0.62, 1.52), (0.08, 1.36, 0.34), TRR)
    g.box((0, -0.07, 1.52), (1.36, 0.08, 0.34), TRR)
    g.box((0, 0.62, 2.92), (1.62, 1.66, 0.16), TRR, ch=0.05)
    # водитель тенью на стекле
    for P in ([(-0.34, 1.70), (0.34, 1.70), (0.30, 2.02), (0.12, 2.14), (-0.12, 2.14), (-0.30, 2.02)], [(0.15 * cos(t), 2.32 + 0.19 * sin(t)) for t in np.arange(14) / 14 * 2 * pi], [(-0.24, 2.40), (0.24, 2.40), (0.15, 2.46), (0.13, 2.56), (-0.13, 2.56), (-0.15, 2.46)]):
        g.face([(a, -0.075, b) for a, b in P], TRD)
    g.lathe([(0.06, 1.6), (0.06, 2.6), (0.08, 2.6), (0.08, 2.72), (0.04, 2.72)], SKYB, T_(0.32, -1.3, 0), 10)
    for s in (-1, 1):
        for y, r, w in ((0.85, 0.95, 0.46), (-1.55, 0.55, 0.32)):
            M = T_(s * (0.86 if r > 0.8 else 0.66), y, r) @ R_("y", 90 * s)
            g.lathe([(r * 0.55, -w / 2), (r * 0.94, -w / 2), (r, -w / 2 + 0.06), (r, w / 2 - 0.06), (r * 0.94, w / 2), (r * 0.55, w / 2), (r * 0.50, w / 2 - 0.08), (0, w / 2 - 0.08)], TRD, M, 22)
            g.lathe([(r * 0.52, w / 2 - 0.10), (r * 0.40, w / 2 - 0.02), (0.10, w / 2 - 0.02), (0.08, w / 2 + 0.04), (0, w / 2 + 0.04)], YEL, M, 18)
            for i in range(14):
                t = i * 2 * pi / 14
                g.box(((r + 0.02) * cos(t), (r + 0.02) * sin(t), 0), (0.12, 0.12, w * 0.92), TRD, M)
        g.box((s * 0.80, 0.85, 2.0), (0.52, 1.5, 0.08), TRR, ch=0.03)
        g.lathe([(0, 0), (0.15, 0.0), (0.15, 0.06), (0, 0.06)], HEAD, T_(s * 0.24, -2.14, 1.44) @ R_("x", 90), 14)
        g.box((s * 0.5, 0.0, 2.98), (0.22, 0.14, 0.14), HEAD)
    return g.done()


_P = {}


def init():
    if _P:
        return _P
    tx = Tex(4096, 4096)
    old = Bs.atlas()
    tx.a[: old.shape[0], : old.shape[1]] = old  # рисунки мира с танком — на своих местах
    tx.y = 1944
    tx.add("planks", 4.6, 3.6, land.planks, 110)
    for n, w in (("soilw1", land.PWD[1]), ("soild1", land.PD)):
        tx.add(n, w, land.TH, lambda c: None, 12, "5a4a58")
    for n, (s, w) in enumerate((("ПОЛЕ", 3.7), ("ФЕРМА", 4.1), ("ВОИНСКАЯ ЧАСТЬ", 6.4)), 1):
        tx.add(f"b{n}", w, 1.5, lambda c, n=n, s=s, w=w: board(c, n, s, w), 150)
    # поле
    g = Geo()
    for x0, x1 in ((-80, RX0 - 0.55), (RX1 + 0.55, 70)):
        g.face([(x0, -90, 0.012), (x1, -90, 0.012), (x1, Y2, 0.012), (x0, Y2, 0.012)], WHTB)
        g.face([(x0, Y2, 0.012), (x1, Y2, 0.012), (x1, Y3 + 0.5, 0.012), (x0, Y3 + 0.5, 0.012)], LAWNN)
    g.face([(RX0 - 0.20, -90, 0.014), (RX1 + 0.20, -90, 0.014), (RX1 + 0.20, -16.2, 0.014), (RX0 - 0.20, -16.2, 0.014)], EDGE)
    g.face([(RX0, -90, 0.018), (RX1, -90, 0.018), (RX1, -16.2, 0.018), (RX0, -16.2, 0.018)], ROAD)
    for i in range(38):
        y = i * 1.9 + 0.3 - 88.0 + 0.3
        if y < -17.6:
            g.face([(RC - 0.09, y, 0.030), (RC + 0.09, y, 0.030), (RC + 0.09, y + 1.05, 0.030), (RC - 0.09, y + 1.05, 0.030)], DASH)
    q = rnd(14)
    for _ in range(46):  # лужи и пятна, как у танка
        x, y, r = q.uniform(RX0 + 0.8, RX1 - 0.8), q.uniform(-62, -17.5), q.uniform(0.25, 0.9)
        a = np.arange(16) / 16 * 2 * pi
        g.face([(x + min(r, 0.7) * cos(t), y + r * 0.34 * sin(t), 0.024) for t in a], PUD if q.random() < 0.6 else EDGE if q.random() < 0.0 else ROAD)
    q = rnd(4)
    for _ in range(620):  # трава вдоль дороги
        s = q.integers(0, 2)
        x = RX0 - 0.35 - q.exponential(1.5) if s else RX1 + 0.35 + q.exponential(1.5)
        y = q.uniform(-60, Y3 + 1)
        if y < Y2 and (x < RX0 - 0.9 or x > RX1 + 0.9):
            continue
        for a in (-0.09, -0.03, 0.04, 0.10):
            g.face([(x + a - 0.025, y, 0), (x + a + 0.025, y, 0), (x + a * 2.4, y + 0.03, q.uniform(0.18, 0.46))], TUFT)
    land.bale(g, 4.6, Y2 - 2.6, 0, 1.05, 1.6, -24)
    for i, (x, y, h) in enumerate(((-24, -36.6, 7), (-29, -34, 8.4), (-20, -35.2, 6), (18, -36, 7.6), (23, -34.5, 9), (-33, -24, 9), (-28, -21.5, 7.6), (20, -23, 8), (26, -26, 9.5))):
        land.tree(g, x, y, 0, h, i)
    for s, x in ((-1, RX0 - 1.3), (1, RX1 + 1.3)):  # забор фермы вдоль дороги
        for i in range(8):
            y = Y2 + 1.0 + i * 2.0
            g.box((x, y, 0.62), (0.16, 0.16, 1.24), land.BARNW, ch=0.02)
        for h in (0.48, 0.96):
            g.box((x, Y2 + 8.0, h), (0.07, 14.2, 0.14), land.BARNW)
    # ворота части
    for x in (RX0 - 0.5, RX1 + 0.5):
        g.box((x, Y3, 2.6), (0.95, 1.0, 5.2), Bs.CON, ch=0.10)
        g.box((x, Y3, 5.3), (1.25, 1.3, 0.24), Bs.CON, ch=0.06)
        g.lathe([(0, 0), (0.24, 0), (0.24, 0.10), (0.20, 0.32), (0, 0.38)], HEAD, T_(x, Y3 - 0.2, 5.42), 12)
    g.box((RC, Y3, 5.95), (8.4, 0.22, 0.16), Bs.STEEL)
    g.box((RC, Y3, 7.75), (8.4, 0.22, 0.16), Bs.STEEL)
    for i in range(9):
        a = RC - 4.1 + i * 1.02
        if i < 8:
            g.tube([(a, Y3 + 0.10, 5.95), (a + 0.51, Y3 + 0.10, 7.75), (a + 1.02, Y3 + 0.10, 5.95)], 0.045, Bs.STEEL, 5)
    g.box((RC, Y3 - 0.10, 6.85), (6.5, 0.08, 1.60), TRD)
    quad(g, (RC - 3.2, Y3 - 0.15, 6.10), (1, 0, 0), (0, 0, 1), 6.4, 1.5, BOARD, tx.full("b3"))
    g.star(1.05, land.STARR, fr((RC, Y3 - 0.1, 8.75), (1, 0, 0), (0, 0, 1), (0, -1, 0)))
    Bs.fence(g, (-40.0, Y3), (RX0 - 1.0, Y3))
    Bs.fence(g, (RX1 + 1.0, Y3), (15.0, Y3))
    # будка
    M = T_(RX0 - 2.2, Y3 - 2.6, 0)
    for i in range(8):
        g.box((0, 0, 0.17 + i * 0.32), (1.15, 1.1, 0.32), land.BARNW if i % 2 else land.STARR, M)
    g.box((0.02, -0.56, 1.25), (0.62, 0.05, 2.0), land.COWB, M)
    g.loft([(a * 0.78, b * 0.76, 2.56) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(a * 0.08, b * 0.08, 3.3) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], Bs.ROOFB, True, True, M)
    _P["fix"] = g.done()
    _P["rows"] = inst([(rows(RX0 - 0.95, -46, -84, Y2 - 0.6, 0),), (rows(RX1 + 0.95, 34, -84, Y2 - 0.6, 0),)])
    _P["ears"] = [ears(RX0 - 0.95, -1, -58, Y2 - 0.6, 12), ears(RX1 + 0.95, 1, -58, Y2 - 0.6, 5, 0.6)]
    _P["s1"], _P["s2"] = signpost(tx, "b1", 3.7), signpost(tx, "b2", 4.1)
    # ферма: прежний сарай, только крупнее и с тёплым светом
    fm = land.farm(tx)
    _P["farm"] = fm
    g = Geo()
    g.box((0, 0, 0), (0.62, 0.05, 0.62), WARM)
    _P["win"] = g.done()
    g = Geo()
    g.lathe([(0, 0), (0.16, 0.0), (0.24, -0.14), (0, -0.16)], HEAD, None, 14)
    _P["bulb"] = g.done()
    _P["tractor"] = tractor()
    _P["cow"], _P["cowh"] = land.cow(), land.cowhead()
    _P["world"] = Bs.world()
    g = Geo()
    for i in range(12):
        g.box((0.30 + i * 0.62, 0, 0), (0.62, 0.16, 0.20), land.STARR if i % 2 else land.BARNW)
    g.box((-0.4, 0, 0), (0.7, 0.42, 0.42), Bs.YEL)
    _P["arm"] = g.done()
    g = Geo()
    g.box((0, 0, 0.55), (0.46, 0.46, 1.10), Bs.YEL, ch=0.05)
    _P["armp"] = g.done()
    pl = Place(tx.done(), Bs.ground(), Bs.GT_, Bs.sky(), Bs.SK_)
    _P["pl"] = pl
    return _P


FM = T_(5.1, -28.2, -land.TH * 1.55 + 0.02) @ S_(1.55)  # ферма справа от дороги


def wave(w, t):
    """Ветер по пшенице."""
    s = np.sin(w["V"][:, 0] * 0.8 + w["V"][:, 1] * 0.45 - t * 3.4) * 0.13 + np.sin(w["V"][:, 1] * 1.5 - t * 2.2) * 0.05 + 0.05
    V = w["V"].copy()
    V[:, 0] += s * w["W"]
    V[:, 2] -= abs(s) * w["W"] * 0.12
    return V


def world(X, t, gate=1.0, trac=-38.8):
    """Всё, что видно с дороги. gate — насколько поднят шлагбаум."""
    d = init()
    X.add(d["fix"]).add(d["world"]).add(d["rows"])
    for e in d["ears"]:
        X.add(e, None, V=wave(e, t))
    X.add(d["s1"], T_(RX0 + 0.35, Y2 - 8.6, 0) @ R_("z", -15))
    X.add(d["s2"], T_(RX0 - 2.6, Y2 + 4.2, 0) @ R_("z", -14))
    X.add(d["farm"], FM)
    for x, y, z in ((-0.95, 1.0 - 0.03, 2.95 + land.TH),):
        X.add(d["win"], FM @ T_(x, y, z))
    b = (FM @ [-0.95, 0.72, land.TH + 2.35, 1])[:3]
    X.add(d["bulb"], T_(*b) @ S_(1.6))
    X.light(tuple(b + [0, -0.5, -0.2]), "ffcf8a", 11.0, 1.25)
    M = T_(-16.0, trac, 0) @ R_("z", 8) @ S_(1.15)
    X.add(d["tractor"], M)
    p = (M @ [0, -2.6, 1.4, 1])[:3]
    X.light(tuple(p), "ffedb0", 12.0, 0.55, (0.15, -1, -0.16), 0.80)
    for j, (x, y, a, z) in enumerate(((-12.6, -27.6, 172, 1.25), (-15.8, -24.6, 24, 1.25), (-17.4, -30.2, 200, 1.2), (-0.2, -25.6, 14, 1.25))):
        C_ = T_(x, y, 0) @ R_("z", a) @ S_(z)
        X.add(d["cow"], C_)
        X.add(d["cowh"], C_ @ T_(-0.70, 0, 1.18) @ R_("y", -24 * (0.5 + 0.5 * sin(t * 1.5 + j * 2.1)) + 6) @ R_("z", 10 * sin(t * 1.1 + j)))
    X.add(d["armp"], T_(RX1 + 0.1, Y3 - 1.3, 0))
    X.add(d["arm"], T_(RX1 + 0.1, Y3 - 1.45, 1.18) @ R_("z", 180) @ R_("y", -86 * gate))
    for x in (RX0 - 0.5, RX1 + 0.5):
        X.light((x, Y3 - 1.2, 5.2), "ffe2a8", 9.0, 0.8)
    X.light((RC, Y3 - 4.0, 5.4), "e8f0ff", 8.0, 0.55)
    return d
