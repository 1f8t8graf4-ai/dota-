"""Три участка, каждый во весь экран: трактор закидывает домик грязью, корова его лижет, танк стреляет и давит."""
from osnova import *
import korova, traktor

F0 = at("поле,") - 0.16  # поле
G0 = at("ферма") - 0.14  # ферма
A0 = at("старая") - 0.24  # воинская часть
OUT = at("Я дал") + 0.02  # под танком темно
QU = at("На каком")
T3, T2, T1 = at("Три, два, один"), at("два, один"), SL[find("два, один")[1]][1]
SOIL = mat2("8a6a72", "644c5c", "332a44", "1c1630", "c8a4a0", "5c5484", hard=0, hiw=0, line=0)
SOILD = mat2("6c5462", "4a3a4e", "261f38", "140f24", "a88890", "4a4470", hard=0, hiw=0, line=0)
WHEAT = mat2("d8b46a", "a88450", "5a4a5c", "3a2c44", "fff0b0", "8a7a90", line=0, hiw=0)
GRS = mat2("5f8a8a", "466e7c", "28426a", "16284a", "c8e8b0", "4a7490", line=0, hiw=0)
GRSD = mat2("4e7684", "3c5e78", "223a62", "10203c", "a8d0a0", "3c6484", line=0, hiw=0)
PLANK = mat2("a8627c", "7c4468", "3a2450", "1c1234", "f0b8b0", "6a5090", tex=1, hiw=0.5)
PLANKD = mat2("7c4468", "58305a", "2c1c44", "160e2c", "d898a8", "544080", hiw=0.5)
TRIMW = mat2("e8d8e0", "bfaecb", "645a94", "2c2450", "ffffff", "8c84c0", hiw=0.4)
ROOFV = mat2("6a70a4", "484c80", "20244e", "10122e", "c0c8f0", "505aa0", tex=1, hiw=0.5)
SILO = mat2("c0c4e0", "8a8fb8", "3c4274", "1c2048", "ffffff", "6a74b4", hard=0, hiw=0.7)
WRM = lum("ffd88a", 0.6)
BALE = mat2("e0b878", "b48858", "5e4660", "34243c", "fff0c0", "9080a0", hard=0, hiw=0.2)
_D = {}


# ------------------------------------------------------------ поле
def soil():
    """Пашня: гребни вдоль хода трактора, комья."""
    h = 0.10
    x, y = np.arange(-13, 13.01, h), np.arange(-9.5, 13.01, h)
    Y, X = np.meshgrid(y, x, indexing="ij")
    a = rad_(-20)
    v = -X * sin(a) + Y * cos(a)
    u = X * cos(a) + Y * sin(a)
    q = np.random.default_rng(3)
    n = lambda s: cv2.resize(q.random((int(len(y) * h / s) + 3, int(len(x) * h / s) + 3)).astype("f4"), (X.shape[1], X.shape[0]), interpolation=cv2.INTER_CUBIC)
    r = 0.5 + 0.5 * np.cos((v + 0.10 * (n(1.3) - 0.5)) * 2 * pi / 0.92)
    z = 0.03 + 0.17 * r ** 1.4 * (0.75 + 0.5 * n(0.9)) + 0.085 * n(0.24) + 0.05 * n(0.12)
    vt = -(-1.95) * sin(a) + 1.2 * cos(a)
    for s in (-1, 1):  # колеи от колёс
        d = np.abs(v - vt - s * 1.38)
        k = np.clip(1 - (d - 0.40) / 0.16, 0, 1) * (u > -1.6)
        z = z * (1 - k) + k * (0.03 + 0.07 * (np.sin(u * 13 + np.abs(v - vt - s * 1.38) * 9) > 0.1))
    z *= np.clip((13 - np.abs(X)) / 2, 0, 1) * np.clip((Y + 9.5) / 1.0, 0.0, 1) * np.clip((13 - Y) / 3, 0, 1)
    V = np.stack([X.ravel(), Y.ravel(), z.ravel()], 1)
    gy, gx = np.gradient(z, h)
    N = np.stack([-gx.ravel(), -gy.ravel(), np.ones(z.size)], 1)
    N /= np.linalg.norm(N, axis=1, keepdims=True)
    m = X.shape[1]
    i = (np.arange(X.shape[0] - 1)[:, None] * m + np.arange(m - 1)).ravel()
    T = np.concatenate([np.stack([i, i + 1, i + m + 1], 1), np.stack([i, i + m + 1, i + m], 1)]).astype("i4")
    return dict(V=V, N=N, U=np.full((len(V), 2), -1.0), T=T, G=np.full(len(T), SOIL), O=np.ones(len(T)))


def clods(X, n, seed=8):
    """Комья на пашне: круглые, с рваным краем."""
    q = rnd(seed)
    for i in range(n):
        x, y, k = q.uniform(-7, 7), q.uniform(-8, 4), q.uniform(0.04, 0.13)
        X.ball(SOIL if i % 2 else SOILD, (x, y, 0.13 + 0.4 * k), k)


def farsky(c, X, Y, k):
    """Дымка вдали: хлеб, посадка, опоры линии."""
    q = rnd(14)
    for hh, n, col, dy in (((34, 74), 210, "7fa6d0", 0), ((44, 96), 170, "5c86ba", 8)):
        for i in range(n):
            x, t = i * 5700 / n + q.uniform(-14, 14), q.uniform(*hh)
            c.drawPath(ell(x, Y(0) + dy - t * 0.5, t * 0.62, t * 0.58), pt(col))
        c.drawRect(skia.Rect.MakeLTRB(0, Y(0) + dy - 14, 5700, Y(0) + 40), pt(col))
    P = [(X(az), h) for az, h in ((128, 120), (112, 150), (98, 190), (80, 250), (55, 330))]
    for x, h in P:
        y = Y(0) + 6
        for s in (-1, 1):
            c.drawLine(x + s * h * 0.13, y, x + s * h * 0.022, y - h, pt("4a74aa", 1, 5))
        for j in range(5):
            a, b = 0.13 - 0.108 * j / 5, 0.13 - 0.108 * (j + 1) / 5
            c.drawLine(x - h * a, y - h * j / 5, x + h * b, y - h * (j + 1) / 5, pt("4a74aa", 1, 3))
            c.drawLine(x + h * a, y - h * j / 5, x - h * b, y - h * (j + 1) / 5, pt("4a74aa", 1, 3))
        for z, w in ((0.98, 0.20), (0.84, 0.27), (0.70, 0.20)):
            c.drawLine(x - h * w, y - h * z, x + h * w, y - h * z, pt("4a74aa", 1, 5))
    for (x0, h0), (x1, h1) in zip(P, P[1:]):
        for z, w in ((0.98, 0.2), (0.84, 0.27), (0.70, 0.2), (0.98, -0.2), (0.84, -0.27), (0.70, -0.2)):
            a, b = (x0 + w * h0, Y(0) + 6 - h0 * z), (x1 + w * h1, Y(0) + 6 - h1 * z)
            c.drawPath(kit.curve([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 26), b]), pt("4a74aa", 0.8, 2.2))


def groundtex(base, spots, seed, extra=None):
    x0, y1, k, n = -45.0, 90.0, 30.0, 3000
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, -k)
    c.translate(-x0, -y1)
    c.clear(C(base))
    q = rnd(seed)
    for col, al, m, r in spots:
        for _ in range(m):
            z = q.uniform(*r)
            c.drawPath(ell(q.uniform(-45, 55), q.uniform(-10, 90), z, z * 0.4), pt(col, al))
    if extra:
        extra(c, q)
    s.flushAndSubmit()
    return a[..., :3].copy(), (x0, y1, k)


def fieldlines(c, q):
    a = rad_(-20)
    for i in range(-60, 110):
        v = i * 0.92
        p = np.array([-sin(a), cos(a)]) * v
        d = np.array([cos(a), sin(a)]) * 120
        c.drawLine(*(p - d), *(p + d), pt("7a5c66", 0.55, 0.30))
    c.drawRect(skia.Rect.MakeLTRB(-50, 26, 60, 95), pt("c09a5c"))
    for i in range(500):
        x, y = q.uniform(-45, 55), q.uniform(26, 90)
        c.drawPath(ell(x, y, q.uniform(1, 5), q.uniform(0.1, 0.4)), pt("d8b878" if i % 2 else "a07c50", 0.5))


def field():
    if "f" in _D:
        return _D["f"]
    tx, a = atlas_plus(traktor.fill)
    sk, sp = skydome([(0, "102a66"), (0.45, "2552a2"), (0.74, "5a90d2"), (0.92, "a6cae8"), (1, "e6e2da")], ("ffffff", 0.42, ((118, 9, 620), (100, 13, 420), (84, 7.5, 560), (70, 14, 480), (108, 19, 360), (92, 24, 520), (60, 21, 420))), farsky, horizon="6f94c4")
    gt, gp = groundtex("5c4656", (("6c5462", 0.5, 500, (0.4, 2.0)), ("46364a", 0.5, 400, (0.3, 1.5))), 4, fieldlines)
    pl = Place(a, gt, gp, sk, sp, L=(-0.60, -0.58, 0.55), fog=(128, 168, 220, 15.0, 62.0, 1.0, 1.0), dark=0.52)
    q = rnd(8)
    g = Geo()
    for i in range(1500):  # стерня и трава по краю пашни
        x, y = q.uniform(-16, 18), q.uniform(13.0, 24)
        g.face([(x - 0.03, y, 0), (x + 0.03, y, 0), (x + q.uniform(-0.08, 0.08), y, q.uniform(0.3, 0.8))], WHEAT)
    _D["f"] = dict(pl=pl, soil=soil(), far=g.done(), body=traktor.body(tx), wheel=traktor.wheel())
    return _D["f"]


FM = T_(-1.95, 1.2, 0.06) @ R_("z", -20) @ S_(1.30)
FH = np.array([2.35, -1.55, 0.18])  # куда ставят домик
HIT = F0 + 0.36  # домик коснулся земли
GO = F0 + 0.28  # газ
YANK = G0 - 0.24


def spray(X, M, t, t0, t1, H):
    """Грязь из-под задних колёс: комья летят веером в домик и мимо камеры."""
    q = rnd(21)
    for i in range(720):
        b = t0 + (t1 - t0) * i / 720 + q.uniform(-0.01, 0.01)
        s = 1 if i % 3 == 0 else -1
        u = t - b
        big = q.random() < 0.09
        cam_ = q.random() < 0.05  # часть летит мимо камеры
        e, sp = rad_(q.uniform(18, 82)), q.uniform(5.0, 10.5) * (0.85 if big else 1.0)
        v = np.array([sp * cos(e), sp * cos(e) * q.uniform(-0.62, 0.10), sp * sin(e)])
        r = q.uniform(0.10, 0.19) if big else 0.022 + 0.075 * q.random() ** 2.2
        if cam_:
            v, r = np.array([q.uniform(1.0, 4.0), q.uniform(-11, -8), q.uniform(4.5, 7.0)]), q.uniform(0.025, 0.06)
        k = q.uniform(0, 1)
        c = (M @ np.array([0.55 + 0.3 * k, s * 1.06 + q.uniform(-0.3, 0.3), 0.25 + 0.35 * k, 1]))[:3]
        if not 0 < u < 1.3:
            continue
        p = c + v * u + np.array([0, 0, -6.5 * u * u])
        if p[2] < 0.12:
            continue
        w = np.linalg.inv(H) @ np.array([*p, 1])  # долетело до стены — прилипло, дальше его рисует краска
        if -1.62 < w[0] < 1.6 and -1.4 < w[1] < 1.3 and 0 < w[2] < 3.0 and w[2] < 3.5 - abs(w[0]) * 0.85:
            continue
        m = MUD if i % 3 else MUDD
        X.ball(m, p, r * min(1, u / 0.04))
        if r > 0.05:  # хвост капли
            e = unit(v + np.array([0, 0, -13.0 * u]))
            X.ball(m, p - e * r * 1.05, r * 0.66)
            X.ball(m, p - e * r * 1.95, r * 0.36)


def puffs(X, p0, d, t, t0, n, m, r=(0.18, 0.42), rise=1.4, every=0.055, life=1.1, seed=3, wind=(0.8, 0.2), go_=lambda b: 1.0):
    """Дым струёй из трубы: рваные клубы растут и тают."""
    q = rnd(seed)
    for i in range(n):
        a, b_, k = q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(*r)
        b = t0 + i * every
        u = (t - b) / life
        if not 0 < u < 1:
            continue
        g = go_(b)
        e = 1 - (1 - u) ** 2.2
        p = np.asarray(p0) + np.asarray(d) * (0.35 + 1.0 * e) * g + np.array([wind[0] * u * u + 0.22 * a * e, wind[1] * u + 0.22 * b_ * e, rise * u * (0.5 + 0.5 * g)])
        X.ball(m, p, k * (0.35 + 1.1 * e) * (1 - u) ** 0.45 * (0.55 + 0.45 * g), tuple(np.asarray(p0) + [0.4 * u, 0, 0.7 * rise * u]))


def dustring(X, p, t, t0, m, s=1.0, n=22, seed=1, life=0.85):
    u = (t - t0) / life
    if not 0 < u < 1:
        return
    q = rnd(seed)
    for i in range(n):
        a, k, f, h = 2 * pi * i / n + q.uniform(-0.2, 0.2), q.uniform(0.7, 1.25), q.uniform(0.5, 1.2), q.uniform(0.1, 1)
        e = 1 - (1 - u) ** 2.6
        r = s * (1.15 + 1.25 * e * k)
        X.ball(m, (p[0] + r * cos(a), p[1] + 0.85 * r * sin(a), p[2] + s * (0.05 + 0.26 * u * h)), s * 0.25 * f * (0.4 + e) * (1 - u) ** 0.6, (p[0] + 0.5 * r * cos(a), p[1] + 0.4 * r * sin(a), p[2] - 0.5))


def w1(t):
    d = field()
    X = Heap()
    X.add(d["soil"]).add(d["far"])
    clods(X, 120)
    go_ = io_(t, GO, GO + 0.16)
    spin = 60 * (t - F0) + 980 * max(0.0, t - GO - 0.05) * go_
    M = FM @ T_(-0.16 * in_(t, GO, G0, 1.5), 0, 0)
    traktor.put(X, d, M, spin, 0.5 + 0.9 * go_, t, go_)
    puffs(X, (M @ np.array([-2.10, -0.36, 4.06, 1]))[:3], (0.55, -0.05, 0.5), t, F0 - 0.8, 46, SMK, (0.15, 0.30), 1.9, 0.045, 1.05, 5, (1.3, 0.2), lambda b: 0.25 + 0.75 * io_(b, GO - 0.05, GO + 0.1))
    # рука ставит домик и дёргает его прочь
    z = 15.0 * (1 - out(t, F0 + 0.01, HIT, 1.35)) if t < HIT else 0.0
    y = in_(t, YANK, G0 + 0.05, 2.0)
    sq = 0.8 * spring(t, HIT, 34, 9)
    hits = io_(t, HIT + 0.22, HIT + 0.42) * (1 - y)
    sw = 2.2 * sin(t * 41) * hits + 5.0 * spring(t, HIT + 0.30, 20, 5) - 10 * y
    p = FH + np.array([1.2 * y + 0.10 * hits, -0.6 * y, z + 5.2 * y])
    H = hold(X, p, 27, sw, 1.0, sq)
    spray(X, M, t, GO + 0.06, G0 + 0.05, H)
    dustring(X, FH, t, HIT, DST, 1.25, 46, 3, 0.7)
    q = rnd(5)  # комья разлетаются от удара
    for i in range(22):
        a, v, w, r = q.uniform(0, 2 * pi), q.uniform(1.5, 4.5), q.uniform(1.5, 4.5), q.uniform(0.03, 0.09)
        u = t - HIT
        if 0 < u < 0.8:
            X.ball(MUDD, FH + np.array([1.7 * cos(a) + v * u * cos(a), 1.2 * sin(a) + v * u * sin(a), 0.1 + w * u - 6 * u * u]), r)
    mud = 0.62 * io_(t, HIT + 0.14, G0 - 0.20)
    sh = shake(t, [(HIT, 0.07, 3.0)]) + 0.018 * go_ * np.array([sin(t * 83), 0, sin(t * 97)])
    K = [(F0 - 0.3, (0.9, -11.6, 2.0), (-0.1, 0, 3.2), 52, -1.5), (F0 + 0.25, (0.75, -10.9, 1.6), (0.10, 0, 2.95), 50, -1.0), (G0, (0.50, -9.6, 1.15), (0.25, 0, 2.75), 50, 1.0)]
    E, a, f, ro = cam(t, K)
    return dirty(d["pl"], smear(H, mud, (-0.80, -0.60, 0.10))), X, (E + sh * 0.4, a + sh, f, ro), ((0.3, 0.0, 0.6), 9.5), None, None


# ------------------------------------------------------------ ферма
def planks(c):
    q = rnd(6)
    c.drawRect(skia.Rect.MakeWH(9, 7), pt("7c4468"))
    for i in range(30):
        x = i * 0.3
        c.drawRect(skia.Rect.MakeXYWH(x, 0, 0.3, 7), pt(("84496e", "744062", "8c5074", "6c3a5c")[(i * 7) % 4]))
        c.drawLine(x, 0, x, 7, pt("2c1840", 0.9, 0.026))
        for _ in range(3):
            y = q.uniform(0, 6.5)
            c.drawLine(x + q.uniform(0.05, 0.25), y, x + q.uniform(0.05, 0.25), y + q.uniform(0.3, 1.1), pt("4a2848", 0.5, 0.018))
        c.drawCircle(x + 0.15, q.uniform(0.3, 6.8), 0.022, pt("2c1840", 0.8))


def tilesv(c):
    c.drawRect(skia.Rect.MakeWH(8, 4), pt("484c80"))
    for j in range(12):
        c.drawLine(0, j * 0.34, 8, j * 0.34, pt("20244e", 0.8, 0.03))
        for i in range(20):
            c.drawLine(i * 0.42 + (0.2 if j % 2 else 0), j * 0.34, i * 0.42 + (0.2 if j % 2 else 0), j * 0.34 + 0.34, pt("20244e", 0.55, 0.02))


def barn(tx):
    """Старый амбар: лицо в −y, низ в нуле, ширина 8."""
    g = Geo()
    P = [(-4, 0), (-4, 4.2), (-2.6, 6.3), (0, 7.4), (2.6, 6.3), (4, 4.2), (4, 0)]
    x, y, k, w, h = tx.r["planks"]
    f = lambda a, b: (x + (a + 4.4) * k, y + (7.6 - b) * k * 0.9)
    g.face([(a, 0, b) for a, b in P], PLANK, [f(a, b) for a, b in P])
    for s in (-1, 1):
        g.face([(s * 4, 0, 0), (s * 4, 9, 0), (s * 4, 9, 4.2), (s * 4, 0, 4.2)][:: s], PLANKD)
    RF = [(-4.45, 3.75), (-2.75, 6.5), (0, 7.75), (2.75, 6.5), (4.45, 3.75)]
    for (a, b), (c_, d) in zip(RF, RF[1:]):
        g.face([(a, -0.5, b), (c_, -0.5, d), (c_, 9.4, d), (a, 9.4, b)], ROOFV, tx.full("tilesv"))
        n = unit(np.array([-(d - b), 0, c_ - a]))
        g.face([(a, -0.5, b), (c_, -0.5, d), (c_ - n[0] * 0.28, -0.5, d - n[2] * 0.28), (a - n[0] * 0.28, -0.5, b - n[2] * 0.28)], TRIMW)
    for s in (-1, 1):  # ворота
        g.box((s * 1.06, -0.08, 1.55), (1.98, 0.10, 3.0), PLANKD, ch=0.02)
        for a, b, c_, d in ((s * 1.06, 0.14, 1.98, 0.17), (s * 1.06, 2.98, 1.98, 0.17)):
            g.box((a, -0.16, b), (c_, 0.07, d), TRIMW)
        for a in (s * 0.13, s * 1.99):
            g.box((a, -0.16, 1.55), (0.17, 0.07, 3.0), TRIMW)
        for r in (-1, 1):
            g.box((0, 0, 0), (0.15, 0.06, 3.3), TRIMW, T_(s * 1.06, -0.15, 1.55) @ R_("y", r * 32))
    g.box((0, -0.10, 5.0), (1.5, 0.12, 1.4), TRIMW, ch=0.02)
    g.box((0, -0.17, 5.0), (1.2, 0.04, 1.1), WRM)
    g.box((0, -0.20, 5.0), (0.07, 0.05, 1.1), TRIMW)
    g.box((0, -0.20, 5.0), (1.2, 0.05, 0.07), TRIMW)
    g.tube([(0, -0.1, 3.95), (0, -0.55, 4.05), (0, -0.62, 3.86)], 0.035, IRONS, 8)
    g.lathe([(0.05, 0.20), (0.10, 0.12), (0.30, 0.0), (0.27, 0.0)], IRONS, T_(0, -0.62, 3.62), 20)
    g.lathe([(0, -0.07), (0.09, -0.02), (0.09, 0.05), (0, 0.06)], WRM, T_(0, -0.62, 3.62), 14)
    for z in (1.3, 3.0, 4.7, 6.4, 8.1):  # силосная башня
        g.lathe([(1.45, z - 1.3), (1.45, z + 0.32), (1.51, z + 0.34), (1.51, z + 0.42), (1.45, z + 0.44)], SILO, T_(6.6, 2.2, 0), 36)
    g.lathe([(1.55, 8.5), (1.25, 9.3), (0.7, 9.9), (0, 10.1)], SILO, T_(6.6, 2.2, 0), 36)
    return g.done()


def farmsky(c, X, Y, k):
    q = rnd(15)
    c.drawCircle(X(76), Y(5.2), 330, pt("ffc0a0", 0.16))
    c.drawCircle(X(76), Y(5.2), 215, pt("ffd0a8", 0.28))
    c.drawCircle(X(76), Y(5.2), 132, pt("ffe6c0"))
    for hh, n, col, dy in (((40, 84), 190, "a06ab0", 0), ((50, 110), 150, "6e4a98", 10)):
        for i in range(n):
            x, t = i * 5700 / n + q.uniform(-14, 14), q.uniform(*hh)
            c.drawPath(ell(x, Y(0) + dy - t * 0.5, t * 0.62, t * 0.58), pt(col))
        c.drawRect(skia.Rect.MakeLTRB(0, Y(0) + dy - 14, 5700, Y(0) + 40), pt(col))


def farm():
    if "g" in _D:
        return _D["g"]

    def fill(tx):
        korova.fill(tx)
        tx.add("planks", 9, 7, planks, 110)
        tx.add("tilesv", 8, 4, tilesv, 90)

    tx, a = atlas_plus(fill)
    sk, sp = skydome([(0, "1c1a58"), (0.40, "41368f"), (0.70, "8a58ac"), (0.90, "e08a9a"), (1, "ffc090")], ("ffc4c0", 0.34, ((118, 11, 620), (98, 15, 460), (82, 11, 560), (66, 15, 480), (106, 21, 360), (90, 26, 520), (58, 22, 420))), farmsky, horizon="6e4a98")
    gt, gp = groundtex("3c4c70", (("46597c", 0.6, 700, (0.3, 1.8)), ("31406a", 0.6, 600, (0.3, 1.6))), 5)
    pl = Place(a, gt, gp, sk, sp, L=(-0.58, -0.60, 0.55), fog=(150, 96, 168, 13.0, 44.0, 1.0, 1.0), dark=0.74)
    q = rnd(9)
    g = Geo()
    for i in range(3000):  # трава без линий
        x, y = q.uniform(-8, 9), q.uniform(-7.4, 9)
        h = q.uniform(0.12, 0.34) * (0.55 + 0.45 * cl((y + 7.4) / 3.5))
        m = GRS if q.random() < 0.55 else GRSD
        for a_ in (-0.10, 0.0, 0.09):
            g.face([(x + a_ - 0.028, y, 0), (x + a_ + 0.028, y, 0), (x + a_ * 2.6, y + 0.04, h * q.uniform(0.7, 1.1))], m)
    f = Geo()  # изгородь
    for i in range(14):
        x = -14 + i * 2.3
        f.box((x, 6.0, 0.95), (0.24, 0.22, 1.95), TRIMW, ch=0.04)
    for z in (0.62, 1.12, 1.62):
        f.box((0, 5.85, z), (34, 0.08, 0.20), TRIMW, ch=0.02)
    for x, y, r in ((7.2, 9.5, 1.05), (9.6, 10.4, 1.05), (8.4, 9.9, 1.05)):  # тюки
        f.lathe([(0, -0.75), (r, -0.75), (r * 1.02, 0), (r, 0.75), (0, 0.75)], BALE, T_(x, y, r if x != 8.4 else 2.75) @ R_("x", 90), 30)
    _D["g"] = dict(pl=pl, grass=g.done(), fence=f.done(), barn=barn(tx), cow=korova.build(tx))
    return _D["g"]


GH = np.array([1.70, -1.55, 0.50])  # домик висит в руке над самой травой
GY = 21  # поворот домика: левая стена к нам и к корове
CS = 3.7  # во сколько раз корова больше
LK = [(G0 + 0.22, G0 + 0.66), (G0 + 0.76, G0 + 1.24)]  # два движения языком
LICK = ((-1.53, -0.62, 0.30), (-1.53, -0.62, 1.50))  # по какой полосе стены
MOUTH = np.array([0.455, 0.0, -0.235])
BARE = [False]  # участок без домика — для карточки на плане


def w2(t):
    d = farm()
    X = Heap()
    X.add(d["grass"]).add(d["fence"]).add(d["barn"], T_(3.6, 14.0, 0) @ R_("z", -9))
    a = k = 0.0  # насколько язык высунут; где он на стене: 0 — внизу, 1 — наверху
    for a0, a1 in LK:
        if a0 - 0.16 < t < a1 + 0.14:
            a = io_(t, a0 - 0.16, a0 - 0.02) * (1 - io_(t, a1 - 0.02, a1 + 0.14))
            k = io_(t, a0, a1)
    if BARE[0]:
        a = k = 0.0
    big = io_(t, LK[1][0], LK[1][1])
    push = max(0.0, sin(pi * min(1, k * 1.1))) * a
    down = 1 - out(t, G0 - 0.12, G0 + 0.22, 2.2)
    y = in_(t, A0 - 0.22, A0 + 0.04, 2.0)
    sw = 3.5 * push * (1 + 1.4 * big) + 3 * spring(t, G0 + 0.22, 20, 6) + 12 * y
    p = GH + np.array([0.10 * push * (1 + 2 * big) + 1.8 * y, 0, 2.2 * down + 0.14 * push * (1 + 1.5 * big) + 4.5 * y])
    H = hold(Heap() if BARE[0] else X, p, GY, sw, 0.98)
    # корова: тянется к стене и ведёт языком снизу вверх; пасть всё время у стены
    lo, hi = np.array(LICK[0]), np.array(LICK[1])
    at_ = lambda u: (H @ np.array([*(lo + (hi - lo) * u), 1]))[:3]
    n = unit(H[:3, :3] @ np.array([-1.0, 0, 0]))
    side = unit(H[:3, :3] @ np.array([0, 1.0, 0]))
    up = unit(H[:3, :3] @ np.array([0, 0, 1.0]))
    nod = 34 - 22 * k * a - 4 * (1 - a) + 1.2 * sin(t * 2.2)
    far = 0.86 + 0.30 * (1 - a) + 2.4 * down
    tgt = at_(0.10 + 0.72 * k * a) + n * far + np.array([0, 0.10, 0.02])
    O = R_("z", -5 - 9 * y) @ S_(CS)
    Hr = O @ R_("y", nod)
    pol = tgt - Hr[:3, :3] @ MOUTH
    Hd, B = T_(*pol) @ Hr, T_(*pol) @ O @ R_("y", 13 + 0.25 * nod)
    korova.put(X, d["cow"], Hd, t, B, 4 + 11 * a + 2.0 * (1 - a) * sin(t * 9))
    if a > 0.03:
        b0 = (Hd @ np.array([0.24, 0, -0.205, 1]))[:3]
        b1 = (Hd @ np.array([0.47, 0, -0.232, 1]))[:3]
        c0 = at_(0.02 + 0.80 * k) + n * 0.05
        c1 = c0 + up * 0.62 + n * 0.00
        m = (b1 + c0) / 2 - up * 0.10
        K_ = np.array([b0, b1, mix(tuple(b1), tuple(m), a), mix(tuple(b1), tuple(c0), a), mix(tuple(b1), tuple((c0 + c1) / 2 + n * 0.015), a), mix(tuple(b1), tuple(c1 + n * 0.03), a)])
        from scipy.interpolate import PchipInterpolator as Pi

        u = np.array([0, 0.24, 0.42, 0.60, 0.80, 1.0])
        s = np.linspace(0, 1, 34)
        P = Pi(u, K_)(s)
        lat = Hd[:3, :3] @ np.array([0, 1.0, 0]) / CS
        W_ = lat[None] * (1 - np.clip((s - 0.2) / 0.35, 0, 1))[:, None] + side[None] * np.clip((s - 0.2) / 0.35, 0, 1)[:, None]
        X.add(korova.tongue(P, W_, 0.27 * (0.6 + 0.4 * a), 0.075))
        q = rnd(4)  # слюна
        for i in range(12):
            v = (t * 2.1 + i / 12) % 1.0
            X.ball(korova.GLN, c0 + n * 0.12 + np.array([q.uniform(-0.25, 0.1), q.uniform(-0.3, 0.1), 0.1 - 1.3 * v * v]), 0.028 * (1 - v) * a)
    done = cl((t - LK[0][0]) / (LK[0][1] - LK[0][0]))
    X.light((3.4, 11.8, 4.6), "ffc878", 9.0, 0.9)
    sh = shake(t, [(LK[1][0] + 0.2, 0.03, 4.0)])
    K = [(G0 - 0.3, (0.2, -11.2, 2.3), (-0.10, 0, 3.4), 46, 1.5), (G0 + 0.30, (0.0, -10.4, 1.95), (-0.20, 0, 3.0), 45, 0.6), (A0, (-0.35, -9.4, 1.55), (-0.20, 0, 2.9), 45, -0.8)]
    E, c_, f, ro = cam(t, K)
    lick = (*LICK, 0.46, max(0.02, done)) if done > 0 else None
    return dirty(d["pl"], smear(H, 0.62, (-0.80, -0.60, 0.10), lick)), X, (E + sh * 0.4, c_ + sh, f, ro), ((-0.4, 0.0, 1.8), 9.5), None, None


# ------------------------------------------------------------ воинская часть: та самая сцена с танком
BANG = at("не стал") + 0.10
DROP = at("дом?") + 0.02
FR = Map((A0, 87.0), (A0 + 0.52, 102.0), (at("часть") + 0.02, 133.6), (QU + 0.10, 135.4), (BANG, 142.0), (BANG + 0.12, 145.6), (BANG + 0.42, 154.0), (DROP, 164.8), (T3 + 0.10, 167.5), (T1 - 0.05, 176.2), (T1 + 0.12, 181.5), (OUT - 0.08, 205.0), (OUT, 206.0))


def w3(t):
    f = FR(t)
    r = tankr.scene(f)
    H, _, so = tankr.R.house_m(f)
    late = f >= tankr.R.CUTF
    s = smear(H, 0.55, (-0.80, -0.60, 0.10), (*LICK, 0.48, 1.0), 1.0 if late else 0.0)
    return (dirty(r[0], s), *r[1:])


# ------------------------------------------------------------ подписи поверх
def tagline(c, n, name, x, y, k, s=1.0):
    """Скромная подпись участка: номер и слово, как на плане."""
    if k <= 0:
        return
    c.save()
    c.translate(x - 60 * (1 - k), y)
    c.scale(s, s)
    w = lwid(name, 44, kit.RUSSO())
    p = pt("070d26", 0.62 * k, blur=14)
    c.drawPath(rr(-14, -46, w + 128, 92, 46), p)
    c.drawCircle(32, 0, 33, pt("ffd23c", k))
    c.drawCircle(32, 0, 33, pt("070d26", k, 4))
    lab(c, str(n), 32, 1, 40, kit.RUSSO(), pt("0d1530", k))
    lab(c, name, 84, 1, 44, kit.RUSSO(), pt("ffffff", k), 0)
    c.restore()


NAMES = ("ПОЛЕ", "ФЕРМА", "ВОИНСКАЯ ЧАСТЬ")


def dig(c, s, h, p):
    """Цифра ровно по середине: по краям самой фигуры."""
    f = kit.font(kit.RUSSO(), 400)
    P = f.getPath(f.textToGlyphs(s)[0])
    b = P.computeTightBounds()
    k = h / b.height()
    c.save()
    c.scale(k, k)
    c.translate(-b.centerX(), -b.centerY())
    c.drawPath(P, p)
    c.restore()


def top(c, t):
    for i, (a, b) in enumerate(((F0 + 0.10, G0 - 0.02), (G0 + 0.08, A0 - 0.02))):
        if a < t < b:
            tagline(c, i + 1, NAMES[i], 70, 236, out(t, a, a + 0.16, 2.5) * (1 - io_(t, b - 0.08, b)))
    e = BANG + 0.02
    for i, a in ((0, at("часть") - 0.10), (1, at("часть")), (2, at("часть") + 0.10)):  # выбор: все три рядом
        if a < t < e:
            tagline(c, i + 1, NAMES[i], 70, 236 + 104 * i, out(t, a, a + 0.18, 2.5) * (1 - io_(t, e - 0.05, e)))
    for a, b, s in ((T3, T2, "3"), (T2, T1, "2"), (T1, OUT - 0.10, "1")):
        if a - 0.02 <= t < b - 0.02:
            u = t - a + 0.02
            z = 1 + 0.35 * exp(-u * 16)
            al = 1 - io_(t, b - 0.12, b - 0.03)
            c.save()
            c.translate(W / 2, 400)
            c.scale(z, z)
            c.drawCircle(0, 0, 150, pt("070d26", 0.35 * al, blur=30))
            c.drawArc(skia.Rect.MakeLTRB(-132, -132, 132, 132), -90, 360 * (1 - cl(u / (b - a))), False, pt("ffd23c", al, 12))
            dig(c, s, 130, pt("ffffff", al))
            c.restore()


def cards():
    """Три участка без домика — рисунки для карточек на плане. Первый — точный первый кадр поля."""
    L = []
    for i, (f, t, z) in enumerate(((w1, F0, 1.0), (w2, G0 + 0.70, 0.5), (w3, QU + 0.42, 0.5))):
        src = [os.path.join(os.path.dirname(os.path.abspath(__file__)), n) for n in ("t02.py", "osnova.py", "r7.py", "traktor.py", "korova.py")]
        p = os.path.join(os.environ.get("KESH", "/tmp"), f"karta-{i}-{int(max(map(os.path.getmtime, src)))}.npy")
        if not os.path.exists(p):
            f.build()
            BARE[0] = True
            im = go4.paint(t, f, z, 7).astype("u1")[..., ::-1]
            BARE[0] = False
            np.save(p + f".{os.getpid()}.npy", np.ascontiguousarray(im))
            os.replace(p + f".{os.getpid()}.npy", p)
        L.append(np.load(p))
    return L


w1.build = lambda: (field(), tankr.init())
w2.build = farm
w3.build = tankr.init
SHOTS = [(w1, 0.0, None), (w2, G0, ("рывок", 24, 10, 0.11)), (w3, A0, ("рывок", 26, 12, 0.11))]
DUR = OUT
