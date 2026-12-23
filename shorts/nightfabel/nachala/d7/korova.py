"""Корова: гладкая форма из слитых объёмов, пятна и шерсть рисунком сбоку. Морда в +x, начало — затылок, единица — метр."""
from osnova import *
import figura as F
from skimage.measure import marching_cubes

HIDE = mat2("fffaf4", "e9e2ea", "8d86b4", "2c2444", "ffffff", "b0a8d0", hard=0, tex=1, hiw=0.25, line=0.95)
LIPS = mat2("f4b8a8", "d98d88", "8a4a62", "3a1a30", "ffe6da", "b87890", hard=0, hiw=0.85, line=0.9)
TONG = mat2("f58c90", "d85c70", "8c2c4c", "3c1024", "ffd4d4", "b85070", hard=0, hiw=1.0, line=0.9)
TOND = mat2("d85c70", "b43f58", "701c3c", "3c1024", "ffb0b8", "a04060", hard=0, hiw=0.6, line=0.3)
HRN = mat2("efe2c4", "c8b08c", "6c5a68", "2c2030", "ffffff", "a898b0", hard=0, hiw=0.8)
BLKH = mat2("4a4668", "2a2642", "121024", "06050e", "a8a4d0", "444070", hard=0, hiw=0.5)
EYB = mat2("3c2a30", "1e141c", "0c0810", "040308", "ffffff", "54406a", hard=0, hiw=1.0, line=0)
EYL = mat2("55506e", "332f4a", "15132a", "05040c", "a8a4d0", "4c4878", hard=0, hiw=0.4)
TAG = mat2("ffe05a", "f0b428", "8a5a2c", "3a2418", "fffbd0", "c89858", tex=1, hiw=0.6)
GLN = lum("ffffff", 0.25)


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def ell3(p, c, r):
    q = (p - np.asarray(c)) / np.asarray(r)
    n = np.linalg.norm(q, axis=-1)
    m = np.linalg.norm(q / np.asarray(r), axis=-1)
    return n * (n - 1) / np.maximum(m, 1e-6)


def cone(p, a, b, ra, rb, sq=(1, 1, 1)):
    """Круглый конус; sq — сплющить по осям."""
    s = np.asarray(sq, "f8")
    p, a, b = p / s, np.asarray(a) / s, np.asarray(b) / s
    d = b - a
    h = np.clip(((p - a) @ d) / (d @ d), 0, 1)
    return (np.linalg.norm(p - a - h[..., None] * d, axis=-1) - (ra + (rb - ra) * h)) * s.min()


def fhead(p):
    y = np.abs(p[..., 1])
    q = np.stack([p[..., 0], y, p[..., 2]], -1)
    d = ell3(q, (0.03, 0, 0.0), (0.175, 0.132, 0.150))
    d = smin(d, cone(q, (0.08, 0, -0.010), (0.40, 0, -0.140), 0.132, 0.098, (1, 0.96, 1)), 0.05)
    d = smin(d, ell3(q, (0.440, 0, -0.165), (0.100, 0.126, 0.100)), 0.05)
    d = smin(d, ell3(q, (0.095, 0.070, -0.085), (0.135, 0.062, 0.105)), 0.045)
    d = smin(d, ell3(q, (0.145, 0.095, 0.070), (0.070, 0.040, 0.030)), 0.03)
    d = smin(d, ell3(q, (-0.02, 0, 0.125), (0.075, 0.085, 0.050)), 0.04)
    d = smin(d, cone(q, (0.16, 0.0, 0.085), (0.40, 0, -0.050), 0.045, 0.040), 0.04)
    d = np.maximum(d, -ell3(q, (0.158, 0.134, 0.030), (0.044, 0.024, 0.030)))
    d = -smin(-d, ell3(q, (0.528, 0.066, -0.128), (0.032, 0.028, 0.022)), 0.012)
    d = -smin(-d, cone(q, (0.26, 0.135, -0.225), (0.54, 0.05, -0.238), 0.010, 0.010), 0.012)
    return smin(d, cone(q, (0.0, 0, -0.03), (-0.22, 0, -0.10), 0.13, 0.17, (1, 0.8, 1)), 0.08)


def fjaw(p):
    q = np.stack([p[..., 0], np.abs(p[..., 1]), p[..., 2]], -1)
    d = cone(q, (0.10, 0, -0.130), (0.38, 0, -0.245), 0.078, 0.056, (1, 1.12, 1))
    return smin(d, ell3(q, (0.415, 0, -0.262), (0.082, 0.096, 0.046)), 0.04)


def fbody(p):
    q = np.stack([p[..., 0], np.abs(p[..., 1]), p[..., 2]], -1)
    d = cone(q, (-0.14, 0, -0.07), (-0.66, 0, -0.24), 0.150, 0.300, (1, 0.72, 1))
    d = smin(d, ell3(q, (-0.36, 0, -0.42), (0.26, 0.050, 0.20)), 0.10)
    d = smin(d, ell3(q, (-1.28, 0, -0.33), (0.86, 0.35, 0.40)), 0.12)
    d = smin(d, ell3(q, (-1.35, 0, -0.50), (0.58, 0.36, 0.30)), 0.10)
    d = smin(d, ell3(q, (-0.78, 0.16, -0.36), (0.20, 0.15, 0.30)), 0.08)
    d = smin(d, ell3(q, (-1.98, 0.12, -0.22), (0.22, 0.17, 0.24)), 0.10)
    d = smin(d, cone(q, (-0.60, 0, 0.02), (-2.0, 0, 0.03), 0.05, 0.05), 0.10)
    d = smin(d, cone(q, (-0.78, 0.19, -0.58), (-0.76, 0.19, -0.98), 0.120, 0.062), 0.08)
    d = smin(d, ell3(q, (-0.755, 0.19, -1.00), (0.068, 0.062, 0.075)), 0.03)
    d = smin(d, cone(q, (-0.76, 0.19, -1.02), (-0.77, 0.19, -1.36), 0.048, 0.050), 0.03)
    d = smin(d, cone(q, (-1.98, 0.19, -0.42), (-1.86, 0.20, -0.78), 0.185, 0.085, (1, 0.75, 1)), 0.08)
    d = smin(d, cone(q, (-1.86, 0.20, -0.78), (-2.05, 0.20, -1.03), 0.080, 0.058), 0.05)
    d = smin(d, cone(q, (-2.05, 0.20, -1.03), (-2.00, 0.20, -1.36), 0.054, 0.052), 0.03)
    return d


def mesh(f, lo, hi, h, m, uv=None):
    n = [int(math.ceil((b - a) / h)) + 1 for a, b in zip(lo, hi)]
    ax = [a + h * np.arange(k) for a, k in zip(lo, n)]
    G = np.stack(np.meshgrid(*ax, indexing="ij"), -1)
    v, t, _, _ = marching_cubes(f(G).astype("f4"), 0.0, spacing=(h, h, h))
    v = v + np.asarray(lo)
    e = 0.006
    N = np.stack([f(v + e * d) - f(v - e * d) for d in np.eye(3)], 1)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
    c = v[t]
    s = np.einsum("ij,ij->i", np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]), N[t].mean(1))
    t = np.where((s < 0)[:, None], t[:, ::-1], t)
    U = np.full((len(v), 2), -1.0) if uv is None else uv(v)
    return dict(V=v.astype("f8"), N=N.astype("f8"), U=U, T=t.astype("i4"), G=np.full(len(t), m), O=np.ones(len(t)))


# ------------------------------------------------------------ рисунок шкуры
def blot(q, x, y, rx, ry, n=46, w=0.16):
    """Пятно с рваным краем из шерсти."""
    P, a0 = [], q.uniform(0, 6)
    for i in range(n * 2):
        a = pi * i / n
        r = 1 + w * sin(3 * a + a0) + 0.6 * w * sin(5 * a + 2 * a0) + (0.035 if i % 2 else -0.02) * q.uniform(0.3, 1.6)
        P.append((x + rx * r * cos(a), y + ry * r * sin(a)))
    return poly(P)


INKC = "332e48"


def fur(c, q, n, box, col, al, L=(0.015, 0.04), lean=0.5, w=0.0035):
    for _ in range(n):
        x, y, l = q.uniform(box[0], box[2]), q.uniform(box[1], box[3]), q.uniform(*L)
        c.drawLine(x, y, x - l, y + l * lean * q.uniform(0.4, 1.4), pt(col, q.uniform(*al), w))


HB = (-0.30, 0.62, 0.32, -0.36)  # голова: x0, x1, верх z, низ z


def headside(c):
    """Бок головы: чёрная щека, белая проточина, розовая морда."""
    q = rnd(4)
    c.translate(-HB[0], HB[2])
    c.scale(1, -1)
    c.drawPath(blot(q, -0.02, -0.01, 0.255, 0.22, 60, 0.10), pt(INKC))
    c.drawPath(blot(q, 0.22, -0.055, 0.155, 0.072, 40, 0.10), pt(INKC))
    c.drawPath(kit.curve([(-0.04, 0.17), (0.12, 0.115), (0.26, 0.055), (0.42, -0.03)]), pt("f6f0f2", 1, 0.075))
    c.drawPath(blot(q, 0.485, -0.195, 0.098, 0.125, 34, 0.04), pt("cf8a8a"))
    c.drawPath(blot(q, 0.50, -0.150, 0.060, 0.050, 24, 0.05), pt("e6a49c", 0.7))
    c.drawPath(blot(q, 0.522, -0.128, 0.026, 0.019, 16, 0.04), pt("2a1424"))
    c.drawPath(kit.curve([(0.492, -0.112), (0.520, -0.100), (0.548, -0.112)]), pt("8a4a5c", 0.8, 0.007))
    fur(c, q, 420, (-0.28, -0.28, 0.32, 0.15), "8d88b8", (0.08, 0.26), (0.012, 0.030), -0.5)
    for _ in range(60):
        c.drawCircle(q.uniform(0.40, 0.56), q.uniform(-0.30, -0.15), q.uniform(0.002, 0.005), pt("a85a68", 0.5))
    for x, y in ((0.42, -0.20), (0.44, -0.23), (0.46, -0.17), (0.40, -0.17), (0.48, -0.24)):  # усы
        c.drawLine(x, y, x - 0.05, y - 0.035, pt("4a3c58", 0.7, 0.003))
    c.drawPath(kit.curve([(0.10, 0.075), (0.16, 0.075), (0.21, 0.040)]), pt("8d88b8", 0.7, 0.006))


BB = (-2.45, 0.0, 0.32, -1.46)


def bodyside(c):
    q = rnd(11)
    c.translate(-BB[0], BB[2])
    c.scale(1, -1)
    for x, y, rx, ry in ((-0.02, -0.10, 0.21, 0.34), (-0.70, 0.02, 0.24, 0.20), (-0.92, -0.42, 0.13, 0.16), (-1.42, -0.22, 0.34, 0.26), (-2.06, -0.16, 0.24, 0.36), (-1.86, -0.62, 0.12, 0.14), (-0.80, -0.66, 0.08, 0.13), (-1.18, -0.62, 0.10, 0.07)):
        c.drawPath(blot(q, x, y, rx, ry), pt(INKC))
    fur(c, q, 1500, (-2.4, -0.8, 0, 0.1), "8d88b8", (0.08, 0.26), (0.02, 0.06), -0.8, 0.005)
    for x in (-1.05, -1.18, -1.31, -1.44):  # рёбра чуть видны
        c.drawPath(kit.curve([(x, -0.12), (x - 0.05, -0.32), (x - 0.02, -0.52)]), pt("8d86b4", 0.22, 0.020))
    noise = rnd(3)
    for _ in range(300):  # засохшая грязь на ногах
        x = noise.choice([-0.77, -2.0, -1.92]) + noise.normal(0, 0.06)
        r = noise.uniform(0.004, 0.018)
        c.drawPath(ell(x, -1.36 + abs(noise.normal(0, 0.22)), r, r * 1.3), pt("6a4a34", noise.uniform(0.4, 0.9)))


def tagpic(c):
    c.drawRect(skia.Rect.MakeWH(1, 1.2), pt("f0b428"))
    lab(c, "214", 0.5, 0.66, 0.38, kit.RUSSO(), pt("2a1a18"))


def fill(tx):
    tx.add("chead", HB[1] - HB[0], HB[2] - HB[3], headside, 1500)
    tx.add("cbody", BB[1] - BB[0], BB[2] - BB[3], bodyside, 620)
    tx.add("ctag", 1, 1.2, tagpic, 160)


def build(tx):
    def uv(name, B):
        x, y, k, _, _ = tx.r[name]
        return lambda v: np.stack([x + (np.clip(v[:, 0], B[0], B[1]) - B[0]) * k, y + (B[2] - np.clip(v[:, 2], B[3], B[2])) * k], 1)

    D = {}
    D["head"] = mesh(fhead, (-0.34, -0.26, -0.36), (0.60, 0.26, 0.24), 0.0105, HIDE, uv("chead", HB))
    D["jaw"] = mesh(fjaw, (0.0, -0.16, -0.34), (0.56, 0.16, -0.05), 0.0105, HIDE, uv("chead", HB))
    D["body"] = mesh(fbody, (-2.40, -0.46, -1.46), (0.06, 0.46, 0.20), 0.026, HIDE, uv("cbody", BB))
    g = Geo()  # уши, рога, глаза, бирка
    for s in (-1, 1):
        e = [(0.0, s * 0.10, 0.075), (-0.03, s * 0.21, 0.085), (-0.05, s * 0.32, 0.045), (-0.045, s * 0.385, -0.005)]
        F.limb(g, e, [(0.028, 0.020), (0.064, 0.020), (0.054, 0.015), (0.010, 0.006)], BLKH, 26, 16, (1, 0, -0.5))
        e = [(0.022, s * 0.16, 0.078), (0.006, s * 0.23, 0.076), (-0.020, s * 0.32, 0.040)]
        F.limb(g, e, [(0.020, 0.010), (0.036, 0.010), (0.010, 0.006)], LIPS, 18, 10, (1, 0, -0.5))
        h = [(-0.035, s * 0.070, 0.130), (-0.045, s * 0.135, 0.165), (-0.030, s * 0.185, 0.205), (0.0, s * 0.190, 0.250)]
        F.limb(g, h, [0.034, 0.029, 0.019, 0.005], HRN, 20, 14, (1, 0, 0))
        M = T_(0.160, s * 0.112, 0.033)
        a = np.linspace(-pi / 2, pi / 2, 12)
        g.lathe([(max(0, 0.030 * cos(t)), 0.030 * sin(t)) for t in a], EYB, M, 26, 80)
        g.lathe([(0, 0), (0.0075, 0.001), (0, 0.004)], GLN, T_(0.172, s * 0.1385, 0.043) @ R_("x", -s * 78), 12)
        for k, (z, r) in enumerate(((0.052, 0.013), (0.016, 0.008))):  # веки: верхнее тяжёлое
            t = np.linspace(-1, 1, 9)
            P = np.stack([0.160 + 0.040 * t, s * (0.137 - 0.020 * t * t), z - 0.012 * t * t * (1 if k == 0 else -1) - 0.004 * t], 1)
            F.limb(g, P, [(r * (1 - 0.6 * abs(u)), r * (1 - 0.6 * abs(u))) for u in t], EYL, 12, 14, (0, 0, 1))
        for i in range(6):
            u = -0.7 + 1.4 * i / 5
            g.tube([(0.160 + 0.036 * u, s * 0.142, 0.047 - 0.010 * u * u), (0.166 + 0.050 * u, s * 0.168, 0.040 - 0.010 * u * u)], 0.0016, EYB, 4)
    x, y, k, w, h = tx.r["ctag"]
    P = [(0.018, -0.265, 0.050), (0.018, -0.325, 0.036), (0.030, -0.335, -0.040), (0.030, -0.275, -0.026)]
    g.face(P, TAG, [(x + w * k, y), (x, y), (x, y + h * k), (x + w * k, y + h * k)])
    g.lathe([(0.009, 0), (0.009, 0.008), (0, 0.010)], BLKH, T_(0.021, -0.296, 0.030) @ R_("y", 90), 10)
    D["face"] = g.done()
    g = Geo()  # копыта, вымя, хвост
    for x, y in ((-0.765, 0.19), (-1.995, 0.20)):
        for s in (-1, 1):
            g.lathe([(0.055, 0.085), (0.062, 0.05), (0.078, 0.0), (0, 0)], BLKH, T_(x + 0.015, s * y, -1.445), 18, 50)
    g.lathe([(0, -0.15), (0.12, -0.12), (0.17, -0.02), (0.14, 0.10), (0, 0.16)], LIPS, T_(-1.72, 0, -0.76), 24, 80)
    for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        F.limb(g, [(-1.72 + a * 0.07, b * 0.07, -0.85), (-1.72 + a * 0.08, b * 0.08, -0.945)], [0.024, 0.017], LIPS, 12, 6)
    D["low"] = g.done()
    return D


def tail(t):
    u = np.linspace(0, 1, 10)
    a = 0.10 * np.sin(t * 5.0) * u
    g = Geo()
    P = np.stack([-2.17 - 0.09 * np.sin(u * 2.4), a, -0.10 - 0.72 * u], 1)
    F.limb(g, P, np.linspace(0.034, 0.018, 10), HIDE, 12, 16, (0, 1, 0))
    F.limb(g, [P[-1], P[-1] + [0.01, 0.02 * np.sin(t * 5), -0.13], P[-1] + [0.02, 0.05 * np.sin(t * 5), -0.30]], [0.020, 0.052, 0.006], BLKH, 14, 10, (0, 1, 0))
    return g.done()


def tongue(P, W_, w, th):
    """Язык лентой по точкам P (мир): W_ — куда смотрит ширина в каждой точке, w — полуширина, th — полутолщина. Сверху ложбинка."""
    P, W_ = np.asarray(P, "f8"), np.asarray(W_, "f8")
    n, m = len(P), 28
    d = np.gradient(P, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    W_ = W_ - d * (W_ * d).sum(1, keepdims=True)
    W_ /= np.linalg.norm(W_, axis=1, keepdims=True)
    U = np.cross(W_, d)
    a = np.arange(m) / m * 2 * pi
    R = []
    for i in range(n):
        s = i / (n - 1)
        k = (0.80 + 0.28 * sin(pi * min(1.0, s * 1.05))) * (1.0 if s < 0.80 else max(0.05, math.sqrt(max(0.0, 1 - ((s - 0.80) / 0.205) ** 2))))
        k *= 0.50 + 0.50 * min(1.0, max(0.0, (s - 0.20) / 0.28))  # в пасти язык уже
        h = 1 - 0.45 * np.exp(-(np.cos(a) / 0.16) ** 2) * (np.sin(a) > 0) * (s < 0.93)  # ложбинка
        R.append(P[i] + W_[i] * (np.cos(a) * w * k)[:, None] + U[i] * (np.sin(a) * th * (0.55 + 0.45 * k) * h)[:, None])
    g = Geo()
    return F.shell(R, TONG, g, True, True).done()


def put(X, D, H, t, B=None, jaw=0.0):
    """Голова в матрице H, тело в B. jaw — открыта ли пасть (градусы)."""
    if B is not None:
        X.add(D["body"], B).add(D["low"], B).add(tail(t), B)
    X.add(D["head"], H).add(D["face"], H)
    X.add(D["jaw"], H @ T_(0.02, 0, -0.10) @ R_("y", jaw) @ T_(-0.02, 0, 0.10))
