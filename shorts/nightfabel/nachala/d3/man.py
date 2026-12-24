"""Вадим: голова (сетка CC0 из Blender Human Base Meshes, рот и челюсть двигаются), нарисованное лицо, волосы, костюм. Метры, лицом в −y."""
from lib import *

SKINF = mat2("ffe0b0", "f2bd8c", "c4705f", "5a2733", "fff3da", "ff9a6e", hard=0, tex=1, hiw=0.5)
SKINN = mat2("ffe0b0", "f2bd8c", "c4705f", "5a2733", "fff3da", "ff9a6e", hard=0, hiw=0.5)
HAIR = mat2("f7d692", "d6a45c", "80553f", "3a2028", "fff2c8", "e08a5a", hard=0, hiw=0.9)
MOUTH = mat2("7a1f2e", "5a1424", "34091a", "1d0410", "a03a44", "7a1f2e", hard=0, hiw=0)
TEETH = mat2("ffffff", "f4f0e8", "b9b0c4", "5a4a66", "ffffff", "e8dcd8", hard=0, line=0.4, hiw=0)
LIPIN = mat2("c4584e", "a8443f", "6a2028", "3a1018", "e08a78", "c4584e", hard=0, hiw=0, line=0)
GAP = mat2("c8bccb", "bdb0c2", "8c7f9c", "8c7f9c", "ffffff", "bdb0c2", line=0, hiw=0)
TONG = mat2("ff9c90", "e0645f", "9a3040", "4a1422", "ffc8b8", "ff8a78", hard=0, line=0.4)
SHIRT = mat2("dcecff", "a9c8f4", "5a78bc", "27386e", "ffffff", "8fb4f4", hard=0, hiw=0.5)
TIE = mat2("5a6aa8", "2c3a78", "171d48", "0a0c26", "a8baf0", "4a5cb0")
JACK = mat2("5b6a9c", "323e6c", "191f44", "0a0c24", "a4b8ea", "5470c0", hard=0, hiw=0.5)
JACKH = mat2("6474a8", "3a4778", "1c2350", "0a0c24", "a4b8ea", "5470c0")

_D = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mesh", "head.npz"))
HV, HT = _D["V"].astype("f8"), _D["T"].astype("i4")
EX, EZ = 0.0315, 0.004  # глаза
MZ = -0.0745  # щель рта
TK, TX0, TZ0 = 4200.0, 0.115, 0.135  # точек на метр, левый край, верх


def rad(v, e):
    return ss_(np.asarray(v), *e)


def ss_(x, a, b):
    q = np.clip((x - a) / (b - a), 0, 1)
    return q * q * (3 - 2 * q)


def nrm(V, T):
    N = np.zeros_like(V)
    n = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
    for i in range(3):
        np.add.at(N, T[:, i], n)
    return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)


def drawface(c, e):
    """Лицо спереди: e — brow (сведены), lid (прищур), look (dx, dz)."""
    c.scale(1000, 1000)  # рисую в миллиметрах
    c.scale(0.001, 0.001)
    c.translate(TX0 * 1000, TZ0 * 1000)
    c.scale(1, -1)
    mm = 1.0
    ln = "5a2733"
    # румянец и щетина
    for s in (-1, 1):
        c.drawPath(ell(s * 41, -28, 15, 12), pt("e0604c", 0.34, blur=5))
    c.drawPath(ell(0, -33, 12, 9), pt("e0604c", 0.30, blur=4))
    c.drawPath(poly([(-52, -30), (-44, -72), (-30, -108), (0, -122), (30, -108), (44, -72), (52, -30), (40, -52), (27, -60), (0, -57), (-27, -60), (-40, -52)]), pt("9a6a5c", 0.20, blur=4))
    for s in (-1, 1):
        c.save()
        c.scale(s, 1)
        x, z = EX * 1000, EZ * 1000
        L = e.get("lid", 0.0)
        # глазница
        c.drawPath(ell(x, z + 3, 17, 12), pt("b4584e", 0.36, blur=3))
        eye = kit.curve([(x - 14, z - 3.0), (x - 8, z + 5.0 - 3 * L), (x + 2, z + 8.4 - 4 * L), (x + 11, z + 5.4 - 2.4 * L), (x + 15.5, z - 1.0), (x + 9, z - 5.6), (x - 2, z - 7.0), (x - 10, z - 5.4)], True)
        c.drawPath(eye, pt("fffaf0"))
        c.save()
        c.clipPath(eye, doAntiAlias=True)
        dx, dz = e.get("look", (0, 0))
        ix, iz = x + s * dx, z + 0.6 + dz
        c.drawPath(ell(ix, iz, 6.4, 6.4), pt("2b4a78"))
        c.drawPath(ell(ix, iz - 1, 5.0, 4.8), pt("5f93cc"))
        c.drawPath(ell(ix, iz, 2.9, 2.9), pt("0d1220"))
        c.drawPath(ell(ix - s * 2.0, iz + 2.6, 1.5, 1.5), pt("ffffff"))
        c.drawPath(poly([(x - 20, z + 14), (x + 20, z + 14), (x + 18, z + 3.2 - 2 * L), (x, z + 5.0 - 3 * L), (x - 18, z + 2.0 - 2 * L)]), pt("8a6a8c", 0.45))
        c.restore()
        c.drawPath(kit.curve([(x - 15, z - 3.4), (x - 8, z + 5.2 - 3 * L), (x + 2, z + 8.7 - 4 * L), (x + 11, z + 5.7 - 2.4 * L), (x + 17, z - 1.4)]), pt("3a1622", 1, 2.3))
        c.drawPath(kit.curve([(x + 14.6, z - 1.4), (x + 8, z - 6.0), (x - 2, z - 7.4), (x - 10, z - 5.8)]), pt(ln, 0.75, 0.9))
        c.drawPath(kit.curve([(x - 12, z - 11.5), (x - 3, z - 14.2), (x + 8, z - 12.2)]), pt(ln, 0.55, 1.0))
        c.drawPath(kit.curve([(x - 9, z + 9.4 - 3 * L), (x + 2, z + 12.8 - 4 * L), (x + 13, z + 9.6 - 2 * L)]), pt(ln, 0.6, 1.0))
        # бровь: клин, у переносицы ниже
        b = e.get("brow", 1.0)
        zi, zo, zm = 24 - 11 * b, 25 - 1 * b, 31 - 2 * b
        c.drawPath(poly([(9 - 1.5 * b, zi - 3.6), (8.4 - 1.5 * b, zi + 4.6), (25, zi + 11.6 + 1.5 * (1 - b)), (42, zm + 0.5), (54, zo - 4), (42, zm - 5.2), (25, zi + 4.2)]), pt("9c6a3a"))
        c.drawPath(kit.curve([(10, zi + 2.6), (25, zi + 9.6), (41, zm - 1)]), pt("d6a45c", 0.9, 1.6))
        # складка у переносицы, скула, складка у рта
        c.drawPath(kit.curve([(4.5, zi - 6), (5.6, zi + 1), (4.2, zi + 9)]), pt(ln, 0.8 * b, 1.3))
        c.drawPath(kit.curve([(17.5, -37), (28, -47), (35, -62), (37, -78)]), pt(ln, 0.75, 1.5))
        c.restore()
    for z_, w in ((47, 34), (56, 28)):
        c.drawPath(kit.curve([(-w, z_ + 1.0), (-w / 2, z_ + 2.6), (0, z_ + 0.4), (w / 2, z_ + 2.6), (w, z_ + 1.0)]), pt(ln, 0.42, 1.0))
    # губы
    c.drawPath(kit.curve([(-29, -75), (-14, -66.5), (-4, -64.5), (0, -66), (4, -64.5), (14, -66.5), (29, -75), (12, -74.2), (0, -73.6), (-12, -74.2)], True), pt("cc6458", 0.85))
    c.drawPath(kit.curve([(-29, -75), (-12, -75.6), (0, -76.2), (12, -75.6), (29, -75), (17, -83.4), (0, -87.4), (-17, -83.4)], True), pt("da7768", 0.85))
    c.drawPath(kit.curve([(-10, -92.6), (0, -94.6), (10, -92.6)]), pt(ln, 0.6, 1.3))


_HD = {}


P0 = np.array([0.018, -0.022])  # сустав челюсти (y, z)
XC = 0.0268  # угол рта


def lipline(x, y):
    """Высота линии рта: спереди щель между губами, сзади — к суставу."""
    return np.where(y < -0.080, MZ, MZ + (P0[1] - MZ) * np.clip((y + 0.080) / (P0[0] + 0.080), 0, 1.2)) + 0.0016 * np.minimum(1.2, np.abs(x) / 0.024) ** 2


def slit():
    """Сетка, разрезанная по щели рта: вершины, грани, знак (−1 верхняя губа, +1 нижняя), линия разреза."""
    if "slit" in _HD:
        return _HD["slit"]
    V = [tuple(v) for v in HV]
    s = lipline(HV[:, 0], HV[:, 1]) - HV[:, 2]
    sg = list(np.sign(s))
    T, cut = [], {}

    def at(i, j):
        k = (min(i, j), max(i, j))
        if k not in cut:
            q = s[i] / (s[i] - s[j])
            p = HV[i] + (HV[j] - HV[i]) * q
            V.append(tuple(p))
            sg.append(-1.0)
            V.append(tuple(p))
            sg.append(1.0)
            cut[k] = len(V) - 2
        return cut[k]

    for t in HT:
        q = s[t]
        if q.min() < 0 < q.max() and HV[t, 1].max() < -0.060 and np.abs(HV[t, 0]).min() < XC + 0.004:
            k = [i for i in range(3) if (q[i] > 0) != (q[(i + 1) % 3] > 0) and (q[i] > 0) != (q[(i + 2) % 3] > 0)][0]
            i, j, l = t[k], t[(k + 1) % 3], t[(k + 2) % 3]  # i один по свою сторону
            a, b = at(i, j), at(i, l)
            u = 1 if s[i] > 0 else 0
            T += [(i, a + u, b + u), (a + 1 - u, j, l), (a + 1 - u, l, b + 1 - u)]
        else:
            T.append(tuple(t))
    L = np.array(sorted((V[k][0], k) for k in cut.values()))[:, 1].astype(int)
    _HD["slit"] = np.array(V), np.array(T), np.array(sg), L
    return _HD["slit"]


def head(tx, jaw=1.0, name="face"):
    """Голова: jaw — раскрытый рот 0..1."""
    k = (round(jaw, 2), name)
    if k in _HD:
        return _HD[k]
    H, T, sg, L = slit()
    V = H.copy()
    x, y, z = H.T
    V[:, 0] *= 1.06 + 0.07 * ss_(-z, 0.0, 0.07) * ss_(-y, -0.05, 0.05)  # лицо круглее
    s = np.abs(lipline(x, y) - z)
    op = np.where(y < -0.058, np.clip(1 - (np.abs(x) / XC) ** 2.4, 0, 1) ** 0.75, 0.0)  # насколько щель раскрывается: у уголков сходится
    w = 0.5 + 0.5 * sg * np.maximum(op, ss_(s, 0, 0.030))
    w = w * ss_(-y, -0.028, 0.030)
    a = rad_(17.5 * jaw)
    dy, dz = y - P0[0], z - P0[1]
    R = np.stack([dy * cos(a) - dz * sin(a) - dy, dy * sin(a) + dz * cos(a) - dz], 1)
    V[:, 1] += R[:, 0] * w
    V[:, 2] += R[:, 1] * w
    V[:, 0] *= 1 - 0.05 * jaw * w  # щёки втягиваются
    up = np.exp(-((x / 0.026) ** 2)) * np.exp(-(((z + 0.069) / 0.010) ** 2)) * (y < -0.05) * (sg < 0)
    V[:, 2] += 0.0035 * jaw * up  # верхняя губа вверх
    N = nrm(V, T)
    X0, Y0, K, _, _ = tx.r[name]
    U = np.stack([(x + TX0) * 1000 * K + X0, (TZ0 - z) * 1000 * K + Y0], 1)
    g = Geo()
    g.add(V, T, np.where(H[T][:, :, 1].mean(1) < 0.012, SKINF, SKINN), N, U)
    J = lambda p: np.array([p[0], P0[0] + (p[1] - P0[0]) * cos(a) - (p[2] - P0[1]) * sin(a), P0[1] + (p[1] - P0[0]) * sin(a) + (p[2] - P0[1]) * cos(a)])
    if jaw > 0.02:
        # мешок рта: кромка губ, дальше внутрь — темно
        L = L[np.abs(H[L, 0]) < XC + 0.001]
        loop = np.concatenate([V[L], V[L + 1][::-1]])
        mid = loop.mean(0)
        rings = [loop]
        for sc_, d in ((0.93, 0.006), (1.12, 0.013), (1.16, 0.034), (0.55, 0.050)):
            q = mid + (loop - mid) * [sc_, 1, sc_] + [0, d, 0]
            rings.append(q)
        for i, (p, r) in enumerate(zip(rings, rings[1:])):
            n = len(p)
            for j in range(n):
                g.face([p[j], p[(j + 1) % n], r[(j + 1) % n], r[j]], LIPIN if i == 0 else MOUTH)
        c = rings[-1].mean(0)
        for j in range(n):
            g.face([rings[-1][j], rings[-1][(j + 1) % n], c], MOUTH)
        yl = loop[np.abs(loop[:, 0]) < 0.006, 1].min()  # передний край губ
        TT = np.linspace(-1, 1, 33)
        for L_, r, y0, h0, h1 in ((1, 0.0250, yl + 0.0105, MZ + 0.012, MZ - 0.0045), (-1, 0.0205, -0.0845, MZ - 0.016, MZ - 0.0015)):
            for u0, u1 in zip(TT, TT[1:]):
                P = []
                for u, h in ((u0, h0), (u1, h0), (u1, h1), (u0, h1)):
                    e = 0.0045 * abs(u) ** 3 * (1 if L_ > 0 else -1) if h == h1 else 0  # к уголкам зубы уходят под губу
                    q_ = (r * u, y0 + 0.0150 * u * u, h + e)
                    P.append(q_ if L_ > 0 else tuple(J(q_)))
                g.add(np.array(P), [(0, 1, 2), (0, 2, 3)], TEETH, un((0.030 * (u0 + u1) / 2 / r, -1, 0)))
        for i in range(-3, 4):  # тонкие щели
            u = i / 3.6
            quad(g, (0.0250 * u - 0.00022, yl + 0.0101 + 0.0150 * u * u, MZ - 0.0036), (1, 0, 0), (0, 0, 1), 0.00044, 0.0120, GAP)
        g.lathe([(0.0, -0.020), (0.012, -0.016), (0.017, -0.004), (0.016, 0.008), (0.010, 0.017), (0, 0.020)], TONG, T_(*J((0, -0.066, MZ - 0.0135))) @ R_("x", 82 + 17 * jaw) @ S_(1.0, 0.40, 0.95), 20, 40)
    _HD[k] = g.done()
    return _HD[k]


def rays(D, O):
    """Расстояние от O до головы по направлениям D."""
    A, B, C = (HV[HT[:, i]] * [1.06, 1, 1] for i in range(3))
    e1, e2 = B - A, C - A
    r = np.zeros(len(D))
    for i, d in enumerate(D):
        p = np.cross(d, e2)
        det = np.sum(e1 * p, 1)
        det = np.where(abs(det) < 1e-14, 1e-14, det)
        t = O - A
        u = np.sum(t * p, 1) / det
        q = np.cross(t, e1)
        v = (q @ d) / det
        w = np.sum(e2 * q, 1) / det
        ok = (u > -1e-4) & (v > -1e-4) & (u + v < 1.0001) & (w > 0)
        r[i] = w[ok].max() if ok.any() else 0
    return r


def hair():
    """Зачёсаны назад: пряди идут кругами вокруг оси уши—уши."""
    if "hair" in _HD:
        return _HD["hair"]
    O = np.array([0, 0.004, 0.012])
    na, nb_ = 121, 46
    al = np.radians(np.linspace(-68, 68, na))
    D, B0, B1 = [], [], []
    for a in al:
        q = abs(math.degrees(a))
        b0 = 49 + 7 * ss_(q, 14, 34) - 2 * ss_(q, 34, 44) - 58 * ss_(q, 44, 60)  # линия роста: лоб, залысина, висок
        b1 = 208 - 16 * ss_(q, 25, 62)
        B0.append(b0)
        B1.append(b1)
    B0, B1 = np.array(B0), np.array(B1)
    tt = np.linspace(0, 1, nb_)
    be = np.radians(B0[:, None] + (B1 - B0)[:, None] * tt[None])
    A = al[:, None] + 0 * be
    D = np.stack([np.sin(A), -np.cos(A) * np.cos(be), np.cos(A) * np.sin(be)], 2)
    r = rays(D.reshape(-1, 3), O).reshape(na, nb_)
    r = cv2.GaussianBlur(r.astype("f4"), (5, 5), 1.2).astype("f8")
    q = np.degrees(np.abs(A))
    b = np.degrees(be)
    th = 0.0075 + 0.0215 * np.exp(-(((b - 70) / 32) ** 2)) * (1 - ss_(q, 26, 56)) + 0.007 * np.exp(-(((b - 130) / 45) ** 2))
    n = np.degrees(A) / 9.4 + 0.40 * np.sin(np.degrees(A) * 0.23 + 1) + 0.30 * np.sin(b * 0.040 + np.degrees(A) * 0.15)
    saw = np.abs((n % 1.0) - 0.5) * 2
    th = th * (1 - (0.30 - 0.14 * ss_(q, 18, 40)) * saw**2.2)
    th = th * (0.22 + 0.78 * ss_(tt[None], 0.0, 0.10)) * (0.3 + 0.7 * ss_(1 - tt[None], 0, 0.1)) * (0.35 + 0.65 * ss_(68.5 - q, 0, 8))
    P = O + D * (r + th)[..., None]
    P0 = O + D * (r - 0.004)[..., None]
    V = P.reshape(-1, 3)
    i, j = np.meshgrid(np.arange(na - 1), np.arange(nb_ - 1), indexing="ij")
    a = (i * nb_ + j).ravel()
    T = np.concatenate([np.stack([a, a + nb_, a + nb_ + 1], 1), np.stack([a, a + nb_ + 1, a + 1], 1)])
    g = Geo()
    g.add(V, T, HAIR, nrm(V, T))
    # кромка волос
    E0 = np.concatenate([P[:, 0], P0[:, 0]])
    k = np.arange(na - 1)
    T = np.concatenate([np.stack([k, k + 1, k + na + 1], 1), np.stack([k, k + na + 1, k + na], 1)])
    g.add(E0, T, HAIR, nrm(E0, T))
    # выбившиеся пряди
    for x0, a0, L, dx, tw in ((-0.014, 52, 0.036, -0.020, 1.0),):
        C_, R_c = [], []
        for u in np.linspace(0, 1, 9):
            an = rad_(a0 + 14 - 52 * u * L / 0.05)
            dd = un([x0 / 0.10 + dx / 0.1 * u, -cos(an), sin(an)])
            rr_ = rays(dd[None], O)[0] + 0.010 * (1 - u) + 0.004 + 0.012 * sin(pi * u)
            C_.append(O + dd * rr_)
            R_c.append((0.0062 * (1 - u) ** 0.7 + 0.0006) * tw)
        g.tube(C_, np.array(R_c)[:, None, None], HAIR, 8)
    _HD["hair"] = g.done()
    return _HD["hair"]


def bust():
    """Шея, рубашка, галстук, пиджак; ноль — середина головы."""
    if "bust" in _HD:
        return _HD["bust"]
    g = Geo()
    n = 40
    A = np.linspace(0, 2 * pi, n, endpoint=False)
    ring = lambda z, w, d, y=0.0, p=2.3: [(w * np.sign(cos(a)) * abs(cos(a)) ** (2 / p), y + d * np.sign(sin(a)) * abs(sin(a)) ** (2 / p), z) for a in A]

    def skin(R, m, tol=40):
        V = np.array(R).reshape(-1, 3)
        T = []
        for k in range(len(R) - 1):
            for i in range(n):
                a, b = k * n + i, k * n + (i + 1) % n
                T += [(a, b, b + n), (a, b + n, a + n)]
        T = np.array(T)
        g.add(V, T, m, nrm(V, T))

    skin([ring(-0.066, 0.052, 0.054, 0.030, 2), ring(-0.110, 0.055, 0.056, 0.026, 2), ring(-0.150, 0.060, 0.060, 0.024, 2), ring(-0.200, 0.068, 0.064, 0.022, 2)], SKINN)
    B = [(-0.165, 0.066, 0.064, 0.026, 2), (-0.182, 0.105, 0.076, 0.030, 2), (-0.202, 0.165, 0.092, 0.034, 2.2), (-0.226, 0.205, 0.104, 0.036, 2.3), (-0.262, 0.226, 0.114, 0.034, 2.4), (-0.330, 0.232, 0.124, 0.028, 2.5), (-0.460, 0.214, 0.126, 0.022, 2.6), (-0.700, 0.200, 0.122, 0.020, 2.6)]
    skin([ring(-0.162, 0.064, 0.062, 0.026, 2), ring(-0.182, 0.092, 0.078, 0.028, 2), ring(-0.204, 0.100, 0.090, 0.032, 2.2)], SHIRT)
    skin([ring(*b) for b in B[1:]], JACK)
    bz = [-b[0] for b in B]

    def front(x, z):
        w, d, y0, p = (np.interp(-z, bz, [b[i] for b in B]) for i in range(1, 5))
        return y0 - d * np.maximum(0.0, 1 - np.minimum(1, np.abs(x) / w) ** p) ** (1 / p)

    def patch(P, off, m, thick=0.0, side=None):
        """Плоская выкройка (x, z) на груди."""
        C_ = []
        for a_, b_ in zip(P, P[1:] + P[:1]):
            n_ = max(1, int(np.hypot(a_[0] - b_[0], a_[1] - b_[1]) / 0.02))
            C_ += [np.array(a_) + (np.array(b_) - a_) * i / n_ for i in range(n_)]
        C_ = np.array(C_)
        for q in traps([C_]):
            for u0, u1 in ((0, 0.5), (0.5, 1)):
                a_, b_ = q[0] + (q[1] - q[0]) * u0, q[0] + (q[1] - q[0]) * u1
                c_, d_ = q[3] + (q[2] - q[3]) * u1, q[3] + (q[2] - q[3]) * u0
                V = np.array([(p[0], front(p[0], p[1]) - off, p[1]) for p in (a_, b_, c_, d_)])
                e = 0.004
                N = np.array([un((front(p[0] + e, p[1]) - front(p[0] - e, p[1]), -2 * e, front(p[0], p[1] + e) - front(p[0], p[1] - e))) for p in (a_, b_, c_, d_)])
                g.add(V, [(0, 1, 2), (0, 2, 3)], m, N)
        if thick:
            for a_, b_ in zip(C_, np.roll(C_, -1, 0)):
                f = [np.array([p[0], front(p[0], p[1]) - off, p[1]]) for p in (a_, b_)]
                o = np.array([0, thick, 0])
                g.face([f[0], f[1], f[1] + o, f[0] + o], side or m)

    patch([(-0.062, -0.176), (0.062, -0.176), (0.055, -0.300), (0.0, -0.470), (-0.055, -0.300)], 0.004, SHIRT)
    patch([(-0.017, -0.186), (0.017, -0.186), (0.011, -0.216), (-0.011, -0.216)], 0.016, TIE, 0.012)
    patch([(-0.011, -0.214), (0.011, -0.214), (0.027, -0.420), (0.0, -0.470), (-0.027, -0.420)], 0.011, TIE, 0.008)
    for s in (-1, 1):
        L = [(0.072, -0.176), (0.128, -0.232), (0.102, -0.262), (0.134, -0.276), (0.022, -0.500), (0.0, -0.500), (0.0, -0.480), (0.050, -0.300)]
        L = [(x * s, z) for x, z in L]
        patch(L if s > 0 else L[::-1], 0.012, JACKH, 0.011, JACK)
    # воротник
    for s in (-1, 1):
        P = [(0.005 * s, -0.052, -0.178), (0.034 * s, -0.046, -0.150), (0.063 * s, -0.004, -0.138), (0.070 * s, 0.045, -0.128)]
        Q = [(0.034 * s, -0.076, -0.222), (0.066 * s, -0.062, -0.196), (0.082 * s, -0.012, -0.172), (0.084 * s, 0.048, -0.164)]
        for i in range(3):
            g.face([P[i], P[i + 1], Q[i + 1], Q[i]], SHIRT)
            g.face([np.array(P[i]) * [0.93, 0.93, 1], np.array(P[i + 1]) * [0.93, 0.93, 1], P[i + 1], P[i]], SHIRT)
    _HD["bust"] = g.done()
    return _HD["bust"]


def drawings(tx):
    tx.add("face", TX0 * 2000, TZ0 * 2000, lambda c: drawface(c, dict(brow=1.0, lid=0.55)), 4.0)
    tx.add("face2", TX0 * 2000, TZ0 * 2000, lambda c: drawface(c, dict(brow=0.4, lid=0.0)), 4.0)
