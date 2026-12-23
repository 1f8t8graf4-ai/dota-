"""Два участка рядом с воинской частью: поле утром и ферма на закате. Камеры смотрят вдоль +y, единица — метр."""
from lib import *
import base as Bs, land, pole
import figura as F
import tankr

_Z = {}
# пшеница утром
W1 = mat2("ffdf86", "f3bd4c", "b06a3a", "7a4426", "fff6c4", "ffb45a", line=0, hiw=0)
W2 = mat2("fff0a6", "ffd566", "c07c3e", "7a4426", "fffbd8", "ffc870", line=0, hiw=0)
W3 = mat2("ffe58e", "f6c556", "b87440", "7a4426", "fff6c4", "ffbe62", line=0, hiw=0)
W4 = mat2("cf9a48", "a87038", "6c3e2c", "45261e", "ffe0a0", "c8803c", line=0, hiw=0)
GRAIN = mat2("ffe48c", "f0b442", "a8602e", "6e3c22", "fff8cc", "ffb450", hard=0, line=0.45, hiw=0.9)
STRAW = mat2("f6cf74", "d49a40", "8e5630", "6e3c22", "fff0b8", "f0a848", hard=0, line=0, hiw=0.4)
WDAY = {pole.WHT: W1, pole.WHTT: W2, pole.WHTU: W3, pole.WHTB: W4}
# корова
CW = mat2("ffffff", "f6eef0", "b094b8", "4a3358", "ffffff", "ffb88a", hard=0, hiw=0.35, line=0.8)
CB = mat2("5c4a5e", "382c40", "1e1628", "0e0a16", "e8a890", "a06a70", hard=0, hiw=0.75, line=0.8)
CP = mat2("ffc4b4", "f69c94", "b05a70", "6a2c44", "fff0e6", "ff9a80", hard=0, hiw=0.7, line=0.8)
HORN = mat2("fff4d8", "e8d0a4", "9c7a70", "4a3338", "ffffff", "ffc890", hard=0, hiw=0.6)
EYE = mat2("2c2030", "1a1220", "0e0a14", "05030a", "ffffff", "5c4a6a", hard=0, hiw=1.0, line=0)
GLNT = lum("ffffff", 0.2)
# зелень и земля
CROWN = mat2("a8d86a", "5fae58", "2a6654", "173a3c", "e8ffb0", "7cc870", hard=0, hiw=0.5, line=0.6)
CROWNS = mat2("e8a45a", "8a7a4c", "4a3a52", "251c34", "ffd890", "d87850", hard=0, hiw=0.6, line=0.6)
BARK = mat2("b07a52", "80523c", "42283a", "20121e", "f0c090", "b07050", hard=0)
TUFTD = mat2("b8dc6c", "86b850", "3e7448", "1c3c34", "f0ffb0", "a0c860", line=0, hiw=0)
TUFTS = mat2("d8c060", "8c9a4c", "4a5a4c", "22303a", "ffe890", "c89850", line=0, hiw=0)
RUSTB = mat2("d8854c", "a8573a", "5c2f34", "2a141c", "ffc890", "d06a40", hard=0, hiw=0.8)
RUSTD = mat2("a8573a", "7c3c30", "44222c", "1e1018", "ffb890", "a85038", hard=0, hiw=0.6)
YSIGN = mat2("ffd84a", "f2b428", "a06a38", "4a2c20", "fff4b0", "ffb850", line=0, hiw=0.3)
BLK = mat2("2a2438", "1c1828", "100c1a", "06040c", "4a4260", "3a3250", line=0, hiw=0)


# ------------------------------------------------------------ небо
def sky(stops, sun, halo, clouds, trees, seed, stars=0):
    """180° вокруг +y, 30 точек на градус; снизу полоса дальнего леса."""
    k, w, h = 30.0, 5400, 1500
    a = np.zeros((h, w, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    X, Y = (lambda az: (180 - az) * k), (lambda el: (48 - el) * k)
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, Y(48), 0, Y(0), *stops)))
    az, el, r, col = sun[:4]
    for q, al in halo:
        c.drawCircle(X(az), Y(el), r * q * k, pt(col, al))
    c.drawCircle(X(az), Y(el), r * k, pt(sun[4] if len(sun) > 4 else col))
    q = rnd(seed)
    for i in range(26):  # плоские облака
        x, y, L = q.uniform(0, w), Y(q.uniform(6, 34)), q.uniform(220, 620)
        for dx, dy, l in ((0, 0, 1), (0.22, -0.9, 0.55), (-0.2, 0.8, 0.62)):
            c.drawPath(rr(x + dx * L - L * l / 2, y + dy * 26 - 13, L * l, 26, 13), pt(clouds[0], clouds[1]))
    for hh, n, col, dy in trees:  # дальний лес шапками
        for i in range(n):
            x, t = i * w / n + q.uniform(-12, 12), q.uniform(*hh)
            c.drawPath(ell(x, Y(0) + dy - t * 0.55, t * 0.62, t * 0.55), pt(col))
            c.drawPath(ell(x - t * 0.3, Y(0) + dy - t * 0.3, t * 0.5, t * 0.42), pt(col))
        c.drawRect(skia.Rect.MakeLTRB(0, Y(0) + dy - 12, w, h), pt(col))
    s.flushAndSubmit()
    return a[..., :3].copy(), (180.0, 48.0, k)


# ------------------------------------------------------------ вещи
def ear():
    """Колос крупно: стебель, два ряда зёрен, усы. Низ в нуле, высота около 1."""
    g = Geo()
    P = [(0, 0, 0), (0.004, 0, 0.35), (0.012, 0, 0.66), (0.022, 0, 0.92)]
    F.limb(g, P, [0.0075, 0.0065, 0.0055, 0.004], STRAW, 8, 8)
    for i in range(15):
        z = 0.66 + i * 0.0185
        x = 0.012 + 0.010 * (z - 0.66) / 0.26
        sd = 1 if i % 2 else -1
        k = 1.0 - 0.45 * max(0, (i - 9) / 6) ** 1.4
        for a in (0, 90):
            M = T_(x, 0, z) @ R_("z", a) @ T_(sd * 0.0155 * k, 0, 0) @ R_("y", sd * 24)
            g.lathe([(0, -0.020 * k), (0.0095 * k, -0.012 * k), (0.0128 * k, 0.0), (0.0090 * k, 0.016 * k), (0, 0.030 * k)], GRAIN, M, 9, 80)
            t = np.linspace(0, 1, 4)
            g.tube(np.stack([0 * t + sd * 0.010 * t, 0 * t, 0.026 * k + 0.105 * t], 1), 0.0011, STRAW, 3, M)
    return g.done()


def tree(g, x, y, z, h, s=0, m=None):
    """Дерево с гладкой кроной."""
    q = rnd(90 + s)
    F.limb(g, [(x, y, z), (x + 0.02 * h, y, z + 0.24 * h), (x, y, z + 0.5 * h)], [0.045 * h, 0.032 * h, 0.02 * h], BARK, 10, 8)
    for dx, dy, dz, r in ((0, 0, 0.66, 0.27), (0.19, 0.04, 0.52, 0.19), (-0.19, -0.05, 0.55, 0.20), (0.03, -0.13, 0.47, 0.18), (0.06, 0.02, 0.86, 0.17), (-0.10, 0.05, 0.80, 0.16)):
        r = r * h * q.uniform(0.92, 1.08)
        a = np.linspace(-pi / 2, pi / 2, 10)
        g.lathe([(max(0, r * cos(t)), r * 0.88 * sin(t)) for t in a], m or CROWN, T_(x + dx * h, y + dy * h, z + dz * h), 20, 80)


def tufts(g, X0, X1, Y0, Y1, n, m, seed, keep=None):
    q = rnd(seed)
    for _ in range(n):
        x, y = q.uniform(X0, X1), q.uniform(Y0, Y1)
        if keep and not keep(x, y):
            continue
        for a in (-0.09, -0.03, 0.04, 0.10):
            g.face([(x + a - 0.022, y, 0), (x + a + 0.022, y, 0), (x + a * 2.4, y + 0.03, q.uniform(0.14, 0.36))], m)


def spots(g0, f, m):
    """Перекрасить грани, где f(середина) > 0."""
    d = g0
    c = d["V"][d["T"]].mean(1)
    G = np.array(d["G"]).copy()
    ok = f(c) & (G == CW)
    G[ok] = m
    d["G"] = G
    return d


def cow():
    """Корова мордой в −x: гладкая, с пятнами."""
    g = Geo()
    side = (0, 1, 0)
    F.limb(g, [(-0.86, 0, 1.12), (-0.74, 0, 1.10), (-0.45, 0, 1.06), (-0.05, 0, 1.01), (0.40, 0, 1.03), (0.74, 0, 1.10), (0.90, 0, 1.12)], [(0.10, 0.15), (0.24, 0.29), (0.32, 0.38), (0.37, 0.41), (0.35, 0.38), (0.27, 0.29), (0.08, 0.10)], CW, 64, 70, side)
    F.limb(g, [(-0.60, 0, 1.16), (-0.86, 0, 1.30), (-1.04, 0, 1.42)], [(0.21, 0.27), (0.155, 0.20), (0.13, 0.15)], CW, 40, 26, side)
    for y in (-0.20, 0.20):  # ноги
        F.limb(g, [(-0.52, y, 0.98), (-0.53, y, 0.66), (-0.52, y, 0.45), (-0.53, y, 0.14), (-0.55, y, 0.07)], [0.135, 0.092, 0.078, 0.052, 0.062], CW, 20, 22, side)
        F.limb(g, [(0.66, y, 1.02), (0.60, y, 0.74), (0.74, y, 0.48), (0.68, y, 0.14), (0.66, y, 0.07)], [(0.13, 0.21), (0.105, 0.15), (0.062, 0.075), 0.052, 0.062], CW, 20, 22, side)
        for x in (-0.55, 0.66):
            g.lathe([(0, 0), (0.082, 0.0), (0.070, 0.085), (0, 0.09)], CB, T_(x, y, 0), 16)
    g.lathe([(0, -0.15), (0.12, -0.12), (0.18, -0.02), (0.16, 0.10), (0, 0.16)], CP, T_(0.40, 0, 0.68), 20, 80)
    for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        g.lathe([(0, -0.075), (0.020, -0.065), (0.026, 0), (0.03, 0.03)], CP, T_(0.40 + a * 0.075, b * 0.075, 0.55), 10, 80)
    t = np.linspace(0, 1, 9)
    F.limb(g, np.stack([0.90 + 0.13 * np.sin(t * 2.2), 0.05 * np.sin(t * 4), 1.18 - 0.72 * t], 1), np.linspace(0.034, 0.018, 9), CW, 10, 18, side)
    F.limb(g, [(1.005, -0.035, 0.50), (1.02, -0.03, 0.38), (1.0, -0.03, 0.24)], [0.02, 0.055, 0.008], CB, 12, 10, side)
    d = g.done()

    def f(c):
        x, y, z = c.T
        s = np.sign(y)
        a = ((x + 0.38 + 0.05 * s) / 0.27) ** 2 + ((z - 1.16) / 0.30) ** 2 + 0.22 * np.sin(x * 11 + s) + 0.18 * np.sin(z * 13)
        b = ((x - 0.52 + 0.06 * s) / 0.30) ** 2 + ((z - 1.12) / 0.26) ** 2 + 0.22 * np.sin(x * 9 + 2 * s) + 0.2 * np.sin(z * 12 + 1)
        e = ((x + 0.93) / 0.17) ** 2 + ((z - 1.40) / 0.22) ** 2
        return (a < 0.85) | (b < 0.80) | (e < 1.0)

    return spots(d, f, CB)


def cowhead():
    """Голова отдельно: жуёт и поворачивается. Начало шеи в нуле, морда в −x."""
    g = Geo()
    side = (0, 1, 0)
    F.limb(g, [(0.12, 0, -0.04), (0.02, 0, 0.02), (-0.14, 0, 0.03), (-0.34, 0, -0.05), (-0.52, 0, -0.15), (-0.62, 0, -0.205)], [(0.06, 0.08), (0.150, 0.165), (0.168, 0.170), (0.135, 0.140), (0.115, 0.108), (0.09, 0.08)], CB, 40, 34, side)
    F.limb(g, [(-0.50, 0, -0.135), (-0.57, 0, -0.175), (-0.68, 0, -0.235), (-0.745, 0, -0.27)], [(0.10, 0.09), (0.138, 0.118), (0.142, 0.112), (0.07, 0.05)], CP, 36, 20, side)
    F.limb(g, [(0.0, 0, 0.158), (-0.14, 0, 0.180), (-0.34, 0, 0.082), (-0.50, 0, -0.030)], [(0.030, 0.02), (0.062, 0.024), (0.052, 0.022), (0.07, 0.012)], CW, 24, 20, side)
    for s in (-1, 1):
        F.limb(g, [(-0.02, s * 0.13, 0.10), (0.01, s * 0.26, 0.12), (0.03, s * 0.40, 0.06)], [(0.045, 0.030), (0.088, 0.032), (0.02, 0.012)], CB, 18, 14, (1, 0, -0.3))
        F.limb(g, [(-0.03, s * 0.09, 0.15), (-0.03, s * 0.17, 0.24), (-0.07, s * 0.19, 0.33)], [0.036, 0.027, 0.006], HORN, 14, 12, side)
        M = T_(-0.235, s * 0.139, 0.055)
        g.lathe([(0, -0.044), (0.031, -0.031), (0.044, 0), (0.031, 0.031), (0, 0.044)], EYE, M, 18, 80)
        g.lathe([(0, 0), (0.012, 0.002), (0, 0.006)], GLNT, T_(-0.262, s * 0.171, 0.078) @ R_("x", -s * 70), 10)
        F.limb(g, [(-0.285, s * 0.150, 0.072), (-0.235, s * 0.172, 0.108), (-0.185, s * 0.150, 0.084)], [0.012, 0.017, 0.010], CB, 10, 10, side)
        g.lathe([(0, -0.02), (0.022, -0.01), (0.025, 0.004), (0, 0.010)], CB, T_(-0.752, s * 0.056, -0.222) @ R_("y", -62), 12, 80)
    return g.done()


def jaw():
    """Нижняя челюсть: ходит вбок, когда корова жуёт."""
    g = Geo()
    F.limb(g, [(-0.36, 0, -0.16), (-0.52, 0, -0.245), (-0.66, 0, -0.325), (-0.72, 0, -0.345)], [(0.08, 0.05), (0.095, 0.055), (0.10, 0.045), (0.04, 0.02)], CP, 28, 16, (0, 1, 0))
    return g.done()


def barrel():
    """Ржавая бочка с черепом: торчит из земли на каждом участке. Ось z, лицо в −y."""
    g = Geo()
    g.lathe([(0, -0.44), (0.28, -0.44), (0.30, -0.42), (0.29, -0.18), (0.315, -0.15), (0.29, -0.12), (0.29, 0.12), (0.315, 0.15), (0.29, 0.18), (0.30, 0.42), (0.28, 0.44), (0.27, 0.41), (0, 0.41)], RUSTB, None, 40, 40)
    for x, y in ((0.13, 0.08), (-0.12, -0.10)):
        g.lathe([(0.045, 0.40), (0.045, 0.43), (0, 0.435)], RUSTD, T_(x, y, 0), 14)

    def wrap(P, m, r):  # плоская наклейка по боку бочки
        g.face([(r * sin(x / 0.29), -r * cos(x / 0.29), z) for x, z in P], m)

    def band(x0, x1, z0, z1, m, r, n=14):
        for i in range(n):
            a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
            wrap([(a, z0), (b, z0), (b, z1), (a, z1)], m, r)

    band(-0.20, 0.20, 0.165, 0.405, YSIGN, 0.3005)
    q, z0 = 0.3035, 0.292

    def d(x, z, r, m, q=q, n=18):  # круг полосками, иначе середина уходит под железо
        for i in range(n):
            a, c = -r + 2 * r * i / n, -r + 2 * r * (i + 1) / n
            h0, h1 = math.sqrt(max(0, r * r - a * a)), math.sqrt(max(0, r * r - c * c))
            wrap([(x + a, z0 + z - h0), (x + c, z0 + z - h1), (x + c, z0 + z + h1), (x + a, z0 + z + h0)], m, q)

    b = lambda x0, x1, za, zb, m, q=q: wrap([(x0, z0 + za), (x1, z0 + za), (x1, z0 + zb), (x0, z0 + zb)], m, q)
    d(0, 0.026, 0.066, BLK)
    for i in range(6):
        b(-0.038 + i * 0.076 / 6, -0.038 + (i + 1) * 0.076 / 6, -0.076, -0.018, BLK)
    for x in (-0.027, 0.027):
        d(x, 0.016, 0.019, YSIGN, 0.3055, 12)
    wrap([(-0.009, z0 - 0.022), (0.009, z0 - 0.022), (0, z0 - 0.004)], YSIGN, 0.3055)
    for x in (-0.013, 0.013):
        b(x - 0.003, x + 0.003, -0.076, -0.048, YSIGN, 0.3055)
    return g.done()


def field():
    """Поле утром."""
    if "field" in _Z:
        return _Z["field"]
    x0, y1, k, n = -20.0, 36.0, 100.0, 4000
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, -k)
    c.translate(-x0, -y1)
    c.clear(C("d9a050"))
    q = rnd(3)
    c.drawRect(skia.Rect.MakeLTRB(-2.1, -10, 2.1, 40), pt("a4bc58"))
    for x, w in ((-0.86, 0.62), (0.86, 0.62)):
        c.drawPath(kit.curve([(x + 0.06 * sin(y * 1.3), y) for y in np.linspace(-9, 40, 30)]), pt("a87648", 1, w))
        c.drawPath(kit.curve([(x - 0.12 + 0.06 * sin(y * 1.3), y) for y in np.linspace(-9, 40, 30)]), pt("c8935a", 1, w * 0.45))
    for _ in range(900):
        x, y = q.uniform(-2.0, 2.0), q.uniform(-4, 36)
        c.drawPath(ell(x, y, q.uniform(0.03, 0.12), q.uniform(0.02, 0.06)), pt("8a5c3c" if abs(abs(x) - 0.86) < 0.36 else "c8dc78", 0.7))
    s.flushAndSubmit()
    sk, sp = sky((["2f7fd6", "6fb6f0", "bfe0f0", "ffe9b4", "ffd88a"], [0, 0.40, 0.66, 0.86, 1]), (113, 8.5, 2.3, "fff3b0", "fffbe0"), ((3.2, 0.22), (2.0, 0.35), (1.45, 0.5)), ("ffffff", 0.62), (((60, 130), 90, "a8c896", 0), ((50, 110), 80, "7fae74", 26)), 5)
    pl = Place(Bs.atlas(), a[..., :3].copy(), (x0, y1, k), sk, sp, L=(-0.62, -0.38, 0.55), fog=(255, 226, 164, 16.0, 70.0, 1.0, 1.0), dark=0.62)
    pl.tn = np.array([1.03, 1.0, 0.95])
    g = Geo()
    tufts(g, -2.3, 2.3, -1.0, 26, 520, TUFTD, 4, lambda x, y: abs(abs(x) - 0.86) > 0.42)
    for i, (x, y, h) in enumerate(((-15.5, 27, 7.5), (-11.0, 31, 6.4), (13.5, 29, 7.8), (18.0, 25, 6.2), (8.5, 33, 5.6))):
        tree(g, x, y, 0, h, i)
    land.bale(g, 9.4, 19.5, 0.35, 0.95, 1.4, -24)
    d = dict(pl=pl, fix=g.done(), rows=inst([(pole.rows(-2.25, -19, -1.5, 34, 0),), (pole.rows(2.25, 19, -1.5, 34, 0),)]), ears=[pole.ears(-2.25, -1, 1.2, 30, 14), pole.ears(2.25, 1, 1.2, 30, 14)], ear=ear(), tractor=pole.tractor(), barrel=barrel())
    _Z["field"] = d
    return d


def fieldin(X, t, y=10.0, near=()):
    """Поле: ветер, трактор на y. near — ближние колосья [(x, y, z, размер, наклон, поворот)]."""
    d = field()
    X.add(d["fix"]).add(d["rows"], None, WDAY)
    for e in d["ears"]:
        X.add(e, None, WDAY, V=pole.wave(e, t))
    M = T_(0.0, y, 0.02 + 0.025 * sin(t * 23)) @ R_("y", 0.7 * sin(t * 17)) @ R_("z", 2.0 * sin(t * 1.4))
    X.add(d["tractor"], M @ S_(1.10))
    X.add(d["barrel"], T_(0.18, 0.95, 0.10) @ R_("z", 24) @ R_("y", -27) @ R_("x", 14) @ S_(0.92))
    for i, (x, y_, z, s, a, r) in enumerate(near):
        w = 5.0 * sin(t * 2.6 - x * 0.9 + y_ * 0.7) + 2.2 * sin(t * 5.1 + i)
        X.add(d["ear"], T_(x, y_, z) @ R_("y", a + w) @ R_("x", 0.4 * w) @ R_("z", r) @ S_(s))
    return d["pl"], M


def farm():
    """Ферма на закате."""
    if "farm" in _Z:
        return _Z["farm"]
    tx = Tex(4096, Bs.AH + 1400)
    tx.y = Bs.AH + 4  # сверху лежат рисунки домика
    tx.add("planks", 4.6, 3.6, land.planks, 220)
    for n, w in (("soilw1", land.PWD[1]), ("soild1", land.PD)):
        tx.add(n, w, land.TH, lambda c: None, 12, "5a4a58")
    x0, y1, k, n = -20.0, 34.0, 90.0, 3600
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, -k)
    c.translate(-x0, -y1)
    c.clear(C("93a84e"))
    q = rnd(3)
    for _ in range(420):
        x, y, r = q.uniform(-20, 20), q.uniform(-6, 34), q.uniform(0.3, 1.5)
        c.drawPath(ell(x, y, r, r * 0.42), pt("a8b858" if q.random() < 0.55 else "7c9448", 0.6))
    c.drawPath(kit.curve([(-1.2, -8), (-0.6, 2), (0.6, 8), (0.4, 14)]), pt("c89458", 1, 1.9))
    c.drawPath(kit.curve([(-1.4, -8), (-0.8, 2), (0.4, 8), (0.2, 14)]), pt("dcae6c", 1, 1.0))
    s.flushAndSubmit()
    sk, sp = sky((["3b2c86", "8a4aa0", "f0647a", "ff9a5c", "ffd070"], [0, 0.34, 0.66, 0.86, 1]), (69, 6.8, 4.6, "ffe08a", "fff0a8"), ((2.4, 0.16), (1.75, 0.25), (1.3, 0.4)), ("ffb48a", 0.55), (((70, 150), 84, "b06a80", 0), ((50, 120), 90, "7a4a72", 24)), 9)
    ta = tx.done()
    ta[: Bs.AH, : Bs.AW] = Bs.atlas()
    pl = Place(ta, a[..., :3].copy(), (x0, y1, k), sk, sp, L=(0.52, -0.62, 0.42), fog=(255, 150, 96, 18.0, 80.0, 1.0, 1.0), dark=0.55)
    pl.tn = np.array([1.05, 0.90, 0.86])
    g = Geo()
    tufts(g, -9, 9, -1.0, 16, 900, TUFTS, 6)
    for i, (x, y, h) in enumerate(((-12.5, 22, 7.4), (-16.0, 19, 6.2), (15.5, 24, 7.6), (-8.0, 25, 5.8))):
        tree(g, x, y, 0, h, i, CROWNS)
    for i in range(15):  # забор вдоль лужайки
        x = -13.5 + i * 1.9
        g.box((x, 4.6, 0.62), (0.15, 0.15, 1.28), land.BARNW, ch=0.03)
        g.lathe([(0.0, 0.0), (0.085, 0.0), (0, 0.07)], land.BARNW, T_(x, 4.6, 1.26), 10)
    for h in (0.46, 0.94):
        g.box((-0.2, 4.55, h), (27.4, 0.06, 0.15), land.BARNW, ch=0.02)
    d = dict(pl=pl, fix=g.done(), farm=land.farm(tx), cow=cow(), head=cowhead(), jaw=jaw(), barrel=barrel())
    _Z["farm"] = d
    return d


FARM = T_(1.9, 10.6, -land.TH * 1.5 + 0.02) @ S_(1.5)


def farmin(X, t, cows=()):
    """Ферма. cows — [(x, y, поворот, размер, поворот головы, кивок)]."""
    d = farm()
    X.add(d["fix"]).add(d["farm"], FARM)
    X.add(d["barrel"], T_(-0.30, 1.75, 0.10) @ R_("z", -16) @ R_("y", 24) @ R_("x", 16) @ S_(0.95))
    for i, (x, y, a, z, turn, nod) in enumerate(cows):
        M = T_(x, y, 0) @ R_("z", a) @ S_(z)
        X.add(d["cow"], M @ T_(0, 0, 0.008 * sin(t * 2.2 + i)))
        H = M @ T_(-1.02, 0, 1.42) @ R_("z", turn) @ R_("y", nod)
        X.add(d["head"], H)
        X.add(d["jaw"], H @ T_(0, 0.018 * sin(t * 9 + i), -0.010 - 0.016 * (0.5 + 0.5 * sin(t * 9 + i + 1.2))))
    return d["pl"]


def pix(E, at, fov, box, X, Y, d):
    """Точка мира под точкой (X, Y) кадра 1080×1920 на глубине d; box — место окна в долях кадра."""
    E, at = np.asarray(E, "f8"), np.asarray(at, "f8")
    f = un(at - E)
    r = un(np.cross(f, [0, 0, 1.0]))
    u = np.cross(r, f)
    w, h = (box[2] - box[0]) * W, (box[3] - box[1]) * H
    F_ = w / 2 / math.tan(rad_(fov / 2))
    return E + f * d + r * (X - box[0] * W - w / 2) / F_ * d - u * (Y - box[1] * H - h / 2) / F_ * d


def grip(p, yaw=6.0, sw=0.0, k=1.0, sq=0.0):
    """Домик низом в точке p и рука, которая держит его за конёк. Возвращает матрицы домика и руки."""
    R_t = tankr.R
    A = T_(*p) @ R_("z", yaw) @ S_(R_t.HS * k) @ T_(0, 0, R_t.PIN) @ R_("y", sw)
    return A @ T_(0, 0, -R_t.PIN) @ S_(1 + 0.12 * sq, 1 + 0.12 * sq, 1 - 0.14 * sq), A @ T_(0, 0, -0.44 * sq) @ S_(R_t.HANDK)


def puthouse(X, p, yaw=6.0, sw=0.0, k=1.0, sq=0.0, fin=0.0):
    P = tankr.init()["P"]
    M, Mh = grip(p, yaw, sw, k, sq)
    X.add(P["house"], M)
    h = P["hand"]
    X.add(h, Mh, V=h["V"] * (1 - fin) + h["V2"] * fin, N=h["N"] * (1 - fin) + h["N2"] * fin)
