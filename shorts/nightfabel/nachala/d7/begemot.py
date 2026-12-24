"""Бегемоты: гладкая форма из слитых объёмов, кожа рисунком. Морда в +x, начало — затылок на уровне воды, единица — метр.
Река на закате, как в передаче о природе: Place, вода с кругами, звери по плечи в воде."""
from osnova import *
import figura as F
from korova import ell3, cone, smin, mesh, blot, EYB, GLN
from skia import Paint

HIP = mat2("c79a9c", "946c84", "42305e", "1a1230", "ffe6cc", "8a648c", hard=0, tex=1, hiw=0.8, line=0.95)
HIPB = mat2("a98290", "765674", "35284f", "1a1230", "ffd8c0", "6e5078", hard=0, hiw=0.8, line=0.9)
LID = mat2("b58a90", "805c76", "382850", "1a1230", "ffdcc8", "7a587e", hard=0, hiw=0.6, line=0.6)
NOS = mat2("3a2440", "24142c", "120a1c", "0a0612", "a07890", "4a3058", hard=0, hiw=0.5, line=0)
WTR = mat2("e8a26a", "4a7894", "1c3a66", "102448", "fff0c8", "5a86a8", hard=0, hiw=0.9, line=0, ref=0.55)
WTL = mat2("fff2d8", "e8c8b0", "8a90b8", "3a4a78", "ffffff", "c0b0c0", hard=0, hiw=0.4, line=0)
SPL = mat2("ffffff", "d8e4f4", "7a98c8", "2c4478", "ffffff", "b0c8e8", hard=0, hiw=0.6, line=0.3)
RED7 = mat2("6a8a4c", "3e5c40", "1a2c34", "0c1620", "f0d088", "4a6a54", hard=0, hiw=0.3, line=0.5)
CTL = mat2("a4704c", "6e4638", "30202c", "160e18", "f0c090", "6a4a48", hard=0, hiw=0.3, line=0.5)
HB = (-0.62, 1.06, 0.46, -0.52)
_B = {}


def fhead(p):
    q = np.stack([p[..., 0], np.abs(p[..., 1]), p[..., 2]], -1)
    d = ell3(q, (0.10, 0, 0.02), (0.30, 0.235, 0.215))
    d = smin(d, cone(q, (0.10, 0, 0.0), (0.62, 0, -0.045), 0.205, 0.185, (1, 0.98, 0.86)), 0.08)
    d = smin(d, ell3(q, (0.76, 0, -0.080), (0.225, 0.290, 0.165)), 0.10)
    d = smin(d, ell3(q, (0.815, 0.175, -0.150), (0.165, 0.140, 0.165)), 0.06)  # щёки у губ
    d = smin(d, ell3(q, (0.870, 0.118, 0.060), (0.075, 0.056, 0.046)), 0.045)  # ноздри буграми
    d = smin(d, ell3(q, (0.205, 0.165, 0.185), (0.098, 0.060, 0.078)), 0.045)  # глаза буграми
    d = np.maximum(d, -ell3(q, (0.235, 0.232, 0.190), (0.046, 0.030, 0.034)))
    d = -smin(-d, ell3(q, (0.922, 0.120, 0.092), (0.030, 0.020, 0.026)), 0.012)
    d = -smin(-d, cone(q, (0.40, 0.21, -0.215), (0.985, 0.13, -0.225), 0.008, 0.008), 0.014)  # линия рта
    n = cone(q, (-0.05, 0, -0.03), (-0.62, 0, -0.10), 0.225, 0.40, (1, 0.94, 1))
    d = smin(d, n, 0.09)
    for x, r in ((-0.24, 0.014), (-0.36, 0.016), (-0.49, 0.016)):  # складки на шее
        d = -smin(-d, np.maximum(np.abs(q[..., 0] - x - 0.10 * q[..., 2]) - 0.004, np.abs(n) - r), 0.020)
    return d


def fjaw(p):
    q = np.stack([p[..., 0], np.abs(p[..., 1]), p[..., 2]], -1)
    d = cone(q, (0.18, 0, -0.22), (0.72, 0, -0.32), 0.15, 0.13, (1, 1.45, 0.80))
    return smin(d, ell3(q, (0.80, 0, -0.310), (0.170, 0.235, 0.100)), 0.07)


def fback(p):
    q = np.stack([p[..., 0], np.abs(p[..., 1]), p[..., 2]], -1)
    d = ell3(q, (-1.55, 0, -0.42), (1.25, 0.66, 0.72))
    return smin(d, cone(q, (-0.45, 0, -0.10), (-0.95, 0, -0.18), 0.34, 0.46), 0.18)


def skin(c):
    """Кожа сбоку: розовая морда, пятна у глаз, морщины, крап."""
    q = rnd(6)
    c.translate(-HB[0], HB[2])
    c.scale(1, -1)
    c.drawPath(blot(q, 0.80, -0.20, 0.22, 0.17, 40, 0.10), pt("ffb0a0", 0.40))
    c.drawPath(blot(q, 0.22, 0.13, 0.13, 0.085, 34, 0.10), pt("ffb8a4", 0.34))
    c.drawPath(blot(q, 0.55, -0.36, 0.42, 0.10, 34, 0.08), pt("ffb0a0", 0.34))
    c.drawPath(blot(q, 0.42, 0.10, 0.30, 0.075, 34, 0.14), pt("5c3e60", 0.34))
    for x in (-0.24, -0.36, -0.49):
        c.drawPath(kit.curve([(x + 0.05, 0.30), (x, 0.02), (x - 0.05, -0.36)]), pt("4a3050", 0.55, 0.014))
    for i in range(5):  # морщины у глаза и на переносице
        c.drawPath(kit.curve([(0.30 + 0.05 * i, 0.12 - 0.012 * i), (0.32 + 0.05 * i, 0.05), (0.30 + 0.05 * i, -0.01)]), pt("5a3c5c", 0.5, 0.007))
    c.drawPath(kit.curve([(0.38, -0.20), (0.46, -0.215), (0.70, -0.225), (0.985, -0.215)]), pt("3a2040", 0.85, 0.016))
    c.drawPath(kit.curve([(0.38, -0.20), (0.345, -0.17), (0.35, -0.13)]), pt("3a2040", 0.7, 0.013))
    for _ in range(420):
        x, y, r = q.uniform(HB[0], HB[1]), q.uniform(HB[3], HB[2]), q.uniform(0.002, 0.008)
        c.drawCircle(x, y, r, pt("4a3050" if q.random() < 0.7 else "ffd0bc", q.uniform(0.15, 0.4)))
    for _ in range(46):  # щетина на губах
        x, y = q.uniform(0.74, 0.98), q.uniform(-0.18, -0.02)
        c.drawCircle(x, y, 0.0055, pt("3a2040", 0.7))


def fill(tx):
    tx.add("hip", HB[1] - HB[0], HB[2] - HB[3], skin, 900)


def build(tx):
    x, y, k, _, _ = tx.r["hip"]
    uv = lambda v: np.stack([x + (np.clip(v[:, 0], HB[0], HB[1]) - HB[0]) * k, y + (HB[2] - np.clip(v[:, 2], HB[3], HB[2])) * k], 1)
    D = {}
    D["head"] = mesh(fhead, (-0.66, -0.46, -0.54), (1.02, 0.46, 0.34), 0.019, HIP, uv)
    D["jaw"] = mesh(fjaw, (0.0, -0.32, -0.48), (1.02, 0.32, -0.08), 0.019, HIP, uv)
    D["back"] = mesh(fback, (-2.85, -0.74, -0.50), (-0.10, 0.74, 0.40), 0.045, HIPB)
    for s_, nm in ((1, "face"),):
        g = Geo()
        for s in (-1, 1):
            e = [(-0.035, s * 0.150, 0.195), (-0.055, s * 0.200, 0.255), (-0.060, s * 0.232, 0.300)]
            F.limb(g, e, [(0.030, 0.024), (0.052, 0.022), (0.020, 0.010)], HIPB, 20, 14, (1, 0, 0))
            e = [(-0.020, s * 0.172, 0.225), (-0.034, s * 0.206, 0.262), (-0.044, s * 0.230, 0.290)]
            F.limb(g, e, [(0.012, 0.008), (0.026, 0.008), (0.010, 0.005)], NOS, 14, 10, (1, 0, 0))
            a = np.linspace(-pi / 2, pi / 2, 12)
            g.lathe([(max(0, 0.043 * cos(t)), 0.043 * sin(t)) for t in a], EYB, T_(0.235, s * 0.196, 0.190), 24, 80)
            g.lathe([(0, 0), (0.0095, 0.001), (0, 0.004)], GLN, T_(0.252, s * 0.2365, 0.206) @ R_("x", -s * 80), 12)
            for z, r, d in ((0.214, 0.022, 1), (0.158, 0.013, -1)):  # тяжёлые веки
                t = np.linspace(-1, 1, 9)
                P = np.stack([0.235 + 0.062 * t, s * (0.232 - 0.026 * t * t), z - 0.026 * t * t * d], 1)
                F.limb(g, P, [(r * (1 - 0.6 * abs(u)), r * (1 - 0.6 * abs(u))) for u in t], LID, 12, 14, (0, 0, 1))
        D[nm] = g.done()
    return D


def show(X, D, M, jaw=0.0, ear=0.0):
    """Зверь: M — где затылок, jaw — на сколько градусов открыта пасть."""
    X.add(D["back"], M).add(D["head"], M).add(D["face"], M)
    J = T_(0.20, 0, -0.18)
    X.add(D["jaw"], M @ J @ R_("y", jaw) @ T_(-0.20, 0, 0.18))


# ------------------------------------------------------------ река
def sunset(c, X, Y, k):
    q = rnd(21)
    x0, y0 = X(104), Y(4.5)
    for r, a in ((520, 0.10), (330, 0.16), (210, 0.25)):
        c.drawCircle(x0, y0, r, pt("fff0b0", a))
    c.drawCircle(x0, y0, 128, pt("fff6d0"))
    for i in range(9):  # тонкие облака
        az, el, w = q.uniform(40, 150), q.uniform(9, 34), q.uniform(160, 460)
        c.drawPath(ell(X(az), Y(el), w, q.uniform(8, 20)), pt("ffd8a8" if el < 20 else "f0a890", q.uniform(0.35, 0.7)))
    for amp, base, col, sd in ((2.2, 2.6, "b06a78", 3), (1.4, 1.3, "6a4468", 8)):  # холмы
        r = rnd(sd)
        ph = r.uniform(0, 6, 4)
        P = [(X(20), Y(-3))] + [(X(a), Y(base + amp * 0.5 * (sin(a * 0.11 + ph[0]) + 0.5 * sin(a * 0.29 + ph[1]) + 0.25 * sin(a * 0.7 + ph[2])))) for a in range(20, 161)] + [(X(160), Y(-3))]
        c.drawPath(poly(P), pt(col))
    for az, s in ((66, 1.0), (79, 0.62), (121, 1.15), (137, 0.7), (96, 0.45)):  # акации
        x, y = X(az), Y(0.6)
        h = 230 * s
        c.drawPath(kit.curve([(x, y + 14), (x + 8 * s, y - 0.5 * h), (x - 6 * s, y - h)]), pt("3a2446", 1, 15 * s, cap=1))
        for dx, dy in ((-90, -0.98), (80, -1.02), (20, -1.16)):
            c.drawPath(kit.curve([(x + 4 * s, y - 0.5 * h), (x + 0.5 * dx * s, y - 0.8 * h), (x + dx * s, y + dy * h)]), pt("3a2446", 1, 8 * s, cap=1))
        for dx, dy, w in ((-95, -1.02, 120), (85, -1.05, 125), (10, -1.20, 135), (-20, -1.08, 160)):
            c.drawPath(ell(x + dx * s, y + dy * h, w * s, 26 * s), pt("3a2446"))
    c.drawRect(skia.Rect.MakeLTRB(X(20), Y(0.5), X(160), Y(-3)), pt("3a2446"))


def place(tx):
    if "pl" not in _B:
        sk, skp = skydome([(0, "284c94"), (0.35, "6a6cac"), (0.62, "e08c80"), (0.85, "ffbc74"), (1, "ffe09c")], None, sunset, horizon="ffd088")
        gt = np.full((64, 64, 3), 0, "u1")
        gt[:] = (74, 104, 140)
        pl = Place(tx.done(), gt, (-16.0, 16.0, 2.0), sk, skp, L=(0.55, 0.42, 0.42), fog=(224, 150, 120, 14.0, 60.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.5, hgt=3.0, dark=0.7)
        pl.tn = np.array([1.0, 0.92, 0.90])
        _B["pl"] = pl
    return _B["pl"]


def water(t, rip, boil=0.0):
    """Гладь с волной: rip — [(x, y, когда, сила)], boil — вода кипит в середине."""
    x, y = _B.setdefault("xy", np.meshgrid(np.r_[np.linspace(-9, -3.2, 14)[:-1], np.linspace(-3.2, 3.2, 150), np.linspace(3.2, 9, 14)[1:]], np.r_[np.linspace(-3.4, 2.6, 120), 2.6 + np.linspace(0, 1, 50)[1:] ** 2 * 22], indexing="ij"))

    def h(x, y):
        f = np.clip(1.4 - 0.06 * y, 0.2, 1.4)
        z = 0.011 * np.sin(2.1 * x + 3.3 * y + 2.0 * t) + 0.008 * np.sin(-3.9 * x + 5.7 * y - 2.7 * t) + 0.005 * np.sin(9.1 * x + 7.3 * y + 4.1 * t) + 0.004 * np.sin(-13 * x + 16 * y + 5 * t)
        z = z * f
        for a, b, t0, k in rip:
            s = t - t0
            if s > 0:
                r = np.hypot(x - a, (y - b) * 1.0)
                e = np.exp(-((r - 0.5 - 1.5 * s) / 0.42) ** 2) * k * np.exp(-1.1 * s)
                z = z + e * np.cos(13 * (r - 1.5 * s))
        if boil > 0:
            r = np.hypot(x, y)
            z = z + boil * np.exp(-(r / 0.62) ** 2) * (0.10 + 0.07 * np.sin(17 * x + 23 * t) * np.sin(15 * y - 19 * t) + 0.05 * np.sin(31 * x - 29 * y + 37 * t))
        return z

    e = 0.01
    z = h(x, y)
    N = np.stack([-(h(x + e, y) - z) / e, -(h(x, y + e) - z) / e, np.ones_like(z)], -1)
    N /= np.linalg.norm(N, axis=-1, keepdims=True)
    g = Geo()
    import wheels

    wheels.grid(g, np.stack([x, y, z], -1), N, WTR)
    return g.done()


def foam(g, x, y, rx, ry, t, w=0.035, sd=0):
    """Светлая кромка там, где зверь выходит из воды."""
    a = np.linspace(0, 2 * pi, 61)
    r = 1 + 0.035 * np.sin(5 * a + 3 * t + sd) + 0.025 * np.sin(9 * a - 4 * t + 2 * sd)
    k = w * (0.7 + 0.5 * np.sin(7 * a + 2 * t + sd))
    P = np.stack([x + rx * r * np.cos(a), y + ry * r * np.sin(a)], 1)
    Q = np.stack([x + (rx * r + k) * np.cos(a), y + (ry * r + k) * np.sin(a)], 1)
    for i in range(60):
        g.face([(*P[i], 0.022), (*Q[i], 0.018), (*Q[i + 1], 0.018), (*P[i + 1], 0.022)], WTL)


def reeds():
    if "reed" not in _B:
        g = Geo()
        q = rnd(5)
        for i in range(120):
            s = -1 if i % 2 else 1
            x, y = s * q.uniform(1.5, 5.4), q.uniform(3.6, 5.4)
            h, b = q.uniform(0.5, 1.35), q.uniform(-0.25, 0.25)
            P = [(x + b * u * u, y, h * u) for u in np.linspace(0, 1, 6)]
            F.limb(g, P, [(0.022 * (1 - 0.8 * u), 0.008) for u in np.linspace(0, 1, 6)], RED7, 8, 6, (0, 1, 0))
            if i % 5 == 0:
                g.lathe([(0, 0), (0.028, 0.02), (0.030, 0.16), (0, 0.19)], CTL, T_(x, y, h * 0.92), 10)
        _B["reed"] = g.done()
    return _B["reed"]


def splash(X, x, y, n, k=1.0, sd=0, num=60):
    """Брызги короной."""
    if not 0 < n < 0.8:
        return
    q = rnd(90 + sd)
    for i in range(num):
        a, v, u, r = q.uniform(0, 2 * pi), q.uniform(0.5, 1.8) * k, q.uniform(1.1, 3.0) * k, q.uniform(0.008, 0.032) * k
        z = u * n - 5.0 * n * n
        if z > -0.02:
            X.ball(SPL, (x + (0.25 * k + v * n) * cos(a), y + (0.22 * k + v * n) * sin(a), z), r * (1 - 0.5 * n))
