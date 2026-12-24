"""Два кабинета «Завтра»: твой с жалюзи и шефа со шторами. Город за стеклом темнеет и загорается волной."""
import z1
from z1 import *
from z2 import cloth
import rooms, river, towers, desk
from go import Far, Near
from r5 import Place

OAK = mat2("ffffff", "d0c0c8", "54406e", "1a1028", "ffdca8", "7a6aa0", hard=0, tex=1, line=0.6, hiw=0.25, ref=0.16)
OAKS = mat2("8a5a44", "5a3834", "2a1830", "120a1a", "ffcf98", "5a4470", hard=0, line=0.6, hiw=0.5)
FRAMEB = mat2("4a5a94", "2a3666", "10183c", "060a1e", "b8ccff", "3a509c", line=0.55, hiw=0.7)
SLAT = mat2("7e92cc", "44558e", "1a2450", "0a1030", "dce8ff", "46609e", line=0.45, hiw=0.6)
WALLK = mat2("3c4a80", "232e5c", "0f1638", "060a1c", "8ea4e4", "2e4286", line=0.4, hiw=0.3)
ALU = mat2("d4dcf0", "8c98c0", "343f6c", "141a38", "ffffff", "8fa8e0", hard=0, line=0.6, hiw=0.9)
KEYB = mat2("2a3154", "191e38", "0a0d1e", "05060e", "7a88b8", "2c3868", line=0.4, hiw=0.3)
LAPS = lum("ffffff", 0.35, tex=1)
PLATE = mat2("ffffff", "e8d8c0", "7a5448", "2a1620", "fff6d8", "c8986a", hard=0, tex=1, line=0.6, hiw=0.7)
BRS = mat2("ffd98a", "d69a46", "6e3d30", "2c1520", "fff7dc", "d09a5a", hard=0, line=0.6, hiw=1.0, ref=0.25)
FOLDK = [mat2(a, b, c, "160a1c", d, b, line=0.6, hiw=0.5) for a, b, c, d in (("e8604c", "b83a3c", "4e1834", "ffc0a0"), ("4f86dc", "3058a8", "162458", "c0dcff"), ("f4ecdc", "cfc2c6", "57507c", "ffffff"), ("e8a244", "b8742c", "55301e", "ffe8b0"))]
LSHD = mat2("5a6cb0", "34427c", "141c44", "080c20", "d0dcff", "4660ac", hard=0, line=0.6, hiw=0.9)
LBULB = lum("fff0c4", 1.0)
# у шефа
LEA = mat2("c49a90", "8c6664", "3a2038", "170b16", "ffd8b0", "80608a", hard=0, tex=1, line=0.6, hiw=0.25)
LEAS = mat2("7c3f38", "50262c", "241024", "0f0710", "ffc09a", "6a3c60", hard=0, line=0.6, hiw=0.8)
MAHO = mat2("ffffff", "d6bcb8", "5a3a5c", "1c0e1e", "ffd8a0", "8a6480", hard=0, tex=1, line=0.6, hiw=0.25, ref=0.20)
MAHS = mat2("8e4634", "5c2a2a", "2a1226", "120812", "ffb888", "6a3450", hard=0, line=0.6, hiw=0.6)
PAGE = mat2("ffffff", "e4dce2", "7a6c98", "2a2040", "ffffff", "b0a0cc", hard=1, tex=1, line=0.7, hiw=0)
GREENG = mat2("3cbc7c", "1c8a5c", "0c3c3a", "06181e", "d8ffe4", "2c9a80", hard=0, line=0.6, hiw=1.0)
GREENL = lum("a8ffcc", 0.8)
STMP = mat2("d0402e", "982434", "3e0e28", "1a0614", "ffb8a0", "a83a50", hard=0, line=0.7, hiw=0.9)
FLOORK = mat2("a06048", "6a3a38", "2c1630", "130916", "ffc090", "5e3a5c", hard=0, line=0.35, hiw=0.1, ref=0.30)
VELK = mat2("e2404c", "9c1a38", "3c0e2a", "1a0614", "ff9a86", "74203f", hard=0, line=0.35, hiw=0.45)
CIGK, FIREK = mat2("b0744a", "7c4a34", "38202c", "160c14", "ffd0a0", "8a5a50", hard=0, line=0.5), lum("ff8a3c", 1.0)
SMK = [mat2("b8c4e8", "8c9ccc", "56649c", "2c3868", "dfe8ff", "8c9ccc", hard=0, line=0, hiw=0), mat2("a4b2dc", "7c8cc0", "4c5a92", "28335f", "cfdcff", "7c8cc0", hard=0, line=0, hiw=0)]
SMKH = lum("e8f0ff", 0.0)
FLOORD = mat2("38487e", "202c5a", "0d1434", "060a1c", "90a8ec", "2c4084", hard=0, line=0.25, hiw=0, ref=0.34)
_K = {}


# ------------------------------------------------------------ рисунки
def woodart(a, b, c_, seed):
    def f(c):
        w, h = 260, 110
        q = rnd(seed)
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, w, h, [a, b])))
        for i in range(150):  # волокно
            y = q.uniform(-4, h + 4)
            v, o = q.uniform(1.0, 4.5), q.uniform(0, 6.3)
            P = [(x, y + v * sin(x / 41 + o) + 0.8 * sin(x / 13 + 2 * o)) for x in np.linspace(-5, w + 5, 26)]
            c.drawPath(kit.curve(P), pt(c_ if i % 3 else "ffcf98", q.uniform(0.10, 0.42) * (1 if i % 3 else 0.45), q.uniform(0.18, 0.85)))
        for i in range(5):
            x, y, r = q.uniform(20, w - 20), q.uniform(12, h - 12), q.uniform(1.5, 3.4)
            for j in range(5):
                c.drawPath(ell(x, y, r * (1 + j) * 1.7, r * (0.35 + 0.35 * j)), pt(c_, 0.34, 0.4))
        c.drawRect(skia.Rect.MakeWH(w, h), pt("ffe0b0", 0.9, 1.6))

    return f


def lapart(c):
    w, h = 33.0, 21.0
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["16306e", "0c1a44"])))
    c.drawRect(skia.Rect.MakeWH(w, 3.0), pt("2a56b4"))
    lab(c, "КРЕДИТЫ", 6.2, 1.5, 1.25, BLACK(), pt("ffffff"))
    for i in range(5):
        c.drawLine(2, 6 + i * 2.7, 20.5, 6 + i * 2.7, pt("5f86d8", 0.35, 0.10))
    P = [(2, 16.2), (5, 15.0), (8, 15.6), (11, 12.4), (14, 11.6), (17, 8.2), (20.4, 5.2)]
    q = kit.curve(P)
    q2 = skia.Path(q)
    q2.lineTo(20.4, 17.6), q2.lineTo(2, 17.6), q2.close()
    c.drawPath(q2, pt("3fd0a0", 0.28))
    c.drawPath(q, pt("5cf0b4", 1, 0.55))
    c.drawPath(poly([(20.9, 3.9), (18.7, 5.0), (20.3, 6.6)]), pt("5cf0b4"))
    for i in range(4):
        y = 5.2 + i * 3.4
        c.drawPath(rr(22.2, y, 9.4, 2.6, 0.5), pt("2ec27a" if i < 3 else "f0a030"))
        lab(c, "ОДОБРЕНО" if i < 3 else "НОВЫЙ", 26.9, y + 1.3, 1.02, BLACK(), pt("ffffff"))
    c.drawPath(rr(0.1, 0.1, w - 0.2, h - 0.2, 0.3), pt("0a1230", 1, 0.5))


def plateart(s, w):
    def f(c):
        c.drawRect(skia.Rect.MakeWH(w, 7), pt(sh=lin(0, 0, w, 7, ["ffe6a6", "e8b45c", "ffdf96", "c98a40"], [0, 0.4, 0.62, 1])))
        c.drawPath(rr(0.5, 0.5, w - 1, 6, 0.5), pt("7a4a24", 0.8, 0.22))
        k = min(3.3, (w - 3.4) / lwid(s, 1.0, BLACK()))
        lab(c, s, w / 2 + 0.12, 3.62, k, BLACK(), pt("fff2c8", 0.8))
        lab(c, s, w / 2, 3.5, k, BLACK(), pt("4a2616"))

    return f


def fill(tx):
    import sumka

    tx.add("oak", 260, 110, woodart("a8694a", "8a4e3c", "4a2430", 4), 6.4)
    tx.add("maho", 260, 110, woodart("8e3f30", "6a2a2a", "2e0f1e", 9), 6.4)
    tx.add("lap", 33, 21, lapart, 26)
    tx.add("plate", 30, 7, plateart("КРЕДИТНЫЙ ОТДЕЛ", 30), 30)
    tx.add("chief", 20, 7, plateart("ШЕФ", 20), 30)
    tx.add("quilt", 1300, 760, sumka.quiltd, 1.25)
    tx.add("contract", 21, 29.7, desk.contract, 34)
    return tx


def atlas():
    if "tx" not in _K:
        tx = fill(Tex(4096, 4096))
        _K["tx"], _K["a"] = tx, tx.done()
    return _K["tx"]


def place(l_, fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0)):
    atlas()
    sk, skp = desk.plainsky("18264e", "31508c")
    return Place(_K["a"], np.full((8, 8, 3), 40, "u1"), (-5, 5, 1.0), sk, skp, L=tuple(un(np.array(l_, "f8"))), fog=fog)


# ------------------------------------------------------------ город: темно → волна света
def wave(R_, c=(540, 1180), soft=150.0, off=0.0):
    """R_ — радиус освещённого круга в точках кадра (0 — темно, большое — всё горит)."""

    def f(a, k):
        h, w = a.shape[:2]
        if R_ > 2600:
            return a
        y, x = np.mgrid[:h, :w].astype("f4") / k
        d = np.hypot((x - c[0]) * 1.25, y - c[1])
        m = np.clip((R_ - d) / soft + 0.5, 0, 1)[..., None] if R_ > 0 else np.zeros((h, w, 1), "f4")
        m = m * m * (3 - 2 * m)
        b = a[..., :3]
        L_ = b @ np.array([0.16, 0.55, 0.29], "f4")
        z = 74 * (1 - np.exp(-L_ / 96))  # окна погасли: яркое сжато, осталась луна
        dark = np.stack([z * 1.52 + 14, z * 0.74 + 5, z * 0.58 + 4], -1)
        o = dark * (1 - m) + b * m
        if R_ > 0:  # фронт волны
            q = np.exp(-(((d - R_) / (soft * 0.42)) ** 2))[..., None] * (np.clip(L_ / 70, 0.15, 1.4) * np.clip((y - 560) / 330, 0.10, 1.0))[..., None]
            o = o + q * np.array([30, 110, 170], "f4") * np.clip(1.25 - R_ / 2300, 0, 1)
        return np.dstack([np.clip(o, 0, 255), a[..., 3:] * m])

    return f


# ------------------------------------------------------------ твой кабинет: стекло y = 0, пол z = 0, камера в −y
def lamp(g, M, sh=LSHD, bulb=LBULB):
    """Настольная лампа на гнутой ножке; свет вниз."""
    g.lathe([(0, 0), (0.095, 0), (0.095, 0.014), (0.07, 0.026), (0.015, 0.032), (0, 0.034)], sh, M, 32)
    g.tube([(0, 0, 0.02), (0, -0.01, 0.20), (0.01, -0.02, 0.36), (0.06, -0.03, 0.455), (0.135, -0.04, 0.470)], 0.0085, ALU, 10, M=M) if False else None
    P = [(0, 0, 0.02), (-0.015, 0, 0.18), (0.0, 0, 0.34), (0.055, 0, 0.440), (0.135, 0, 0.462)]
    g.tube([tuple((M @ np.array([*p, 1.0]))[:3]) for p in kit_smooth(P)], 0.0085, ALU, 10)
    N = M @ T_(0.165, 0, 0.440) @ R_("y", 12)
    g.lathe([(0.020, 0.052), (0.034, 0.046), (0.070, 0.004), (0.098, -0.052), (0.100, -0.060)], sh, N, 32)
    g.lathe([(0.0, -0.030), (0.050, -0.034), (0.060, -0.044), (0, -0.050)], bulb, N, 20)


def kit_smooth(P, n=26):
    P = np.array(P, "f8")
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    from scipy.interpolate import PchipInterpolator

    return PchipInterpolator(s, P, axis=0)(np.linspace(0, s[-1], n))


def top_(g, tx, name, m, side, w, d, z, M, th=0.045):
    """Столешница с рисунком: середина верха — в нуле M."""
    g.box((0, 0, z - th / 2), (w, d, th), side, M, ch=0.010)
    x, y, s, W_, H__ = tx.r[name]
    k = min(W_ / w, H__ / d)
    a, b = W_ / 2, H__ / 2
    u = lambda px, py: (x + (a + px * k) * s, y + (b - py * k) * s)
    e = 0.008
    P = [(-w / 2 + e, -d / 2 + e), (w / 2 - e, -d / 2 + e), (w / 2 - e, d / 2 - e), (-w / 2 + e, d / 2 - e)]
    g.face([(p, q, z + 0.0012) for p, q in P], m, [u(*p) for p in P], M=M)


def mine():
    if "mine" in _K:
        return _K["mine"]
    tx = atlas()
    g = Geo()
    X0_ = (-3.15, -1.05, 1.05, 3.15)
    for x in X0_:
        g.box((x, 0, 2.2), (0.09, 0.16, 4.4), FRAMEB, ch=0.012)
    for z, h, d in ((0.24, 0.48, 0.30), (3.30, 0.07, 0.14), (4.30, 0.34, 0.34)):
        g.box((0, -0.02, z), (6.6, d, h), FRAMEB, ch=0.012)
    g.box((0, -0.19, 0.485), (6.6, 0.34, 0.03), ALU, ch=0.008)  # подоконник
    for s in (-1, 1):
        g.box((s * 3.35, -4, 2.2), (0.3, 8.4, 4.4), WALLK)
    g.box((0, -4, 4.52), (7, 8.6, 0.2), WALLK)
    for i in range(4):
        g.box((0, -0.9 - i * 1.5, 4.40), (4.6, 0.10, 0.05), FRAMEB)
    tiles(g, (-3.3, -8.2, 0), (1, 0, 0), (0, 1, 0), 6.6, 8.2, FLOORD, 11, 14)
    g.box((0, -4, -0.2), (7, 8.6, 0.34), WALLK)
    # стол
    M = T_(0.10, -1.42, 0) @ R_("z", -3)
    top_(g, tx, "oak", OAK, OAKS, 2.30, 0.92, 0.76, M)
    for s in (-1, 1):
        g.box((s * 1.02, 0, 0.36), (0.07, 0.80, 0.72), OAKS, M)
    # ноутбук: экран к тебе
    L_ = M @ T_(-0.40, 0.06, 0.762) @ R_("z", 13)
    g.box((0, -0.115, 0.009), (0.345, 0.235, 0.016), ALU, L_, ch=0.005)
    g.box((0, -0.095, 0.0180), (0.300, 0.120, 0.002), KEYB, L_)
    for i in range(4):
        for j in range(11):
            g.box((-0.131 + j * 0.0262, -0.053 - i * 0.0265, 0.0205), (0.0215, 0.0215, 0.004), ALU if (i, j) == (3, 5) else FRAMEB, L_, ch=0.0015)
    S = L_ @ T_(0, 0.002, 0.018) @ R_("x", -14)
    g.box((0, 0.004, 0.113), (0.345, 0.008, 0.226), KEYB, S, ch=0.004)
    quad(g, (-0.162, -0.0012, 0.012), (1, 0, 0), (0, 0, 1), 0.324, 0.206, LAPS, tx.full("lap"), S)
    # лампа, папки, табличка
    lamp(g, M @ T_(0.62, 0.20, 0.762) @ R_("z", 196))
    q = rnd(5)
    for i in range(6):
        g.box((q.uniform(-0.012, 0.012), q.uniform(-0.01, 0.01), 0.018 + i * 0.034), (0.235, 0.315, 0.029), FOLDK[(0, 2, 1, 3, 2, 0)[i]], M @ T_(0.93, 0.06, 0.762) @ R_("z", q.uniform(-9, 9) - 8), ch=0.006)
    T__ = M @ T_(0.20, -0.20, 0.762) @ R_("z", -7) @ R_("x", -16)
    g.box((0, 0.018, 0.040), (0.36, 0.034, 0.090), OAKS, T__, ch=0.005)
    quad(g, (-0.175, -0.0002, 0.003), (1, 0, 0), (0, 0, 1), 0.35, 0.0817, PLATE, tx.full("plate"), T__)
    _K["mine"] = g.done()
    return _K["mine"]


def blinds(k):
    """Жалюзи по трём пролётам; k — [поднято 0…1] на пролёт."""
    k = tuple(round(a * 80) / 80 for a in k)
    q = ("bl", k)
    if q not in _K:
        g = Geo()
        for i, a in enumerate(k):
            x = -2.1 + i * 2.1
            z0, z1_ = 0.56, 4.06
            n = 30
            low = mix(z0, z1_ - 0.30, a)
            for j in range(n):
                z = max(mix(z0, z1_, (j + 0.5) / n), low + 0.05 + 0.0085 * j)
                if z > z1_:
                    z = z1_ + 0.0015 * j
                tilt = mix(62, 12, cl(a * 6))
                g.box((x, -0.16, z), (1.96, 0.105, 0.006), SLAT, T_(0, 0, 0) @ T_(x, -0.16, z) @ R_("x", tilt) @ T_(-x, 0.16, -z))
            g.box((x, -0.16, low), (1.98, 0.06, 0.034), FRAMEB, ch=0.008)
            for s in (-0.62, 0.62):
                g.tube([(x + s, -0.16, low), (x + s, -0.16, z1_)], 0.004, SLAT, 4)
        _K[q] = g.done()
    return _K[q]


# ------------------------------------------------------------ кабинет шефа: стекло y = 0
def curtains(k, t):
    """Бархат с двух сторон, складки ходят; k = 1 — раздвинут."""
    g = Geo()
    for s in (-1, 1):
        x0, w = s * 2.75, mix(2.80, 1.18, k)
        u, v = np.linspace(0, 1, 150), np.linspace(0, 1, 12)
        U, V = np.meshgrid(u, v, indexing="ij")
        A = mix(0.055, 0.115, k)
        sw = 0.10 * (k * (1 - k) * 4) * np.sin(V * 2.2 + 0.4) + 0.012 * np.sin(t * 2.2 + V * 3)
        F_ = U * 2 * pi * 9 + 0.55 * np.sin(V * 3.1 + s)
        P = np.stack([x0 - s * (U * w + sw * U), -0.34 + A * (np.sin(F_) + 0.25 * np.sin(2 * F_ + 0.7)) * (0.75 + 0.35 * V), 3.86 - V * 3.84], -1)
        n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
        n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
        n = np.where(n[..., 1:2] > 0, -n, n)
        wheels.grid(g, P, n, VELK)
        E_, m = P[-7:], n[-7:]
        wheels.grid(g, E_ + m * 0.010, m, BRS)  # золотая кайма по краю
    return g.done()


def chair():
    """Кресло шефа спинкой к нам: стёжка, кант, гвозди. Сидящий смотрит в +y."""
    if "chair" in _K:
        return _K["chair"]
    tx = atlas()
    g = Geo()
    P_ = rooms.pillow
    P_(g, (0.74, 0.70, 0.20), LEAS, T_(0, 0.04, 0.50), 4.2)
    W_, Z0, Z1 = 0.40, 0.56, 1.36

    def back(U, V):  # спинка сзади: выпуклая, верх скруглён
        x = (0.5 - U) * 2
        w = W_ * (1 - 0.10 * (1 - V)) * np.sqrt(np.clip(1 - np.clip((V - 0.80) / 0.20, 0, 1) ** 2 * 0.30, 0, 1))
        z = Z0 + (Z1 - Z0) * V - 0.055 * (np.abs(x) ** 3) * np.clip((V - 0.6) / 0.4, 0, 1)
        y = -0.335 - 0.115 * V - 0.060 * np.cos(np.clip(x, -1, 1) * pi / 2) ** 0.8
        return np.stack([-x * w, y, z], -1)

    g.o = 90
    cloth(g, back, 40, 34, LEA, tx, "quilt", k=760.0)
    u = np.linspace(0, 1, 40)
    e = lambda a, b: back(np.full_like(u, a) if np.isscalar(a) else a, np.full_like(u, b) if np.isscalar(b) else b)
    R_c = np.concatenate([e(0.0, u), e(u, 1.0), e(1.0, u[::-1])])
    g.o = 91
    g.tube([tuple(p) for p in R_c[::3]], 0.021, LEAS, 10)
    s_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(R_c, axis=0), axis=1))])
    for a in np.arange(0.03, s_[-1], 0.045):  # латунные гвозди внутри канта
        i = np.searchsorted(s_, a)
        p = R_c[min(i, len(R_c) - 1)]
        c = np.array([0, p[1], 0.98])
        d = c - p
        p = p + d / np.linalg.norm(d) * 0.034 + [0, -0.012, 0]
        g.lathe([(0.0085, -0.002), (0.0075, 0.004), (0, 0.007)], BRS, T_(*p) @ R_("x", 90), 8)
    P_(g, (0.84, 0.16, 0.80), LEAS, T_(0, -0.33, 0.96) @ R_("x", 8), 5.0)
    for s in (-1, 1):
        P_(g, (0.15, 0.62, 0.13), LEAS, T_(s * 0.44, 0.02, 0.80), 4.0)
        g.box((s * 0.44, 0.08, 0.62), (0.06, 0.42, 0.26), MAHS, ch=0.012)
        P_(g, (0.13, 0.26, 0.50), LEAS, T_(s * 0.415, -0.24, 1.10) @ R_("z", s * 14), 4.0)
    g.lathe([(0.055, 0.12), (0.055, 0.42)], BRS, None, 14)
    for i in range(5):
        a = i * 2 * pi / 5 + 0.3
        g.tube([(0, 0, 0.16), (0.36 * cos(a), 0.36 * sin(a), 0.09)], 0.030, MAHS, 8)
    _K["chair"] = g.done()
    return _K["chair"]


def banker(g, M):
    """Лампа с зелёным козырьком."""
    g.lathe([(0, 0), (0.090, 0), (0.090, 0.010), (0.072, 0.020), (0.030, 0.026), (0.014, 0.05), (0.018, 0.07), (0.009, 0.09), (0.009, 0.285), (0.016, 0.30), (0, 0.312)], BRS, M, 32)
    a = np.linspace(-0.12, pi * 0.97, 22)
    x = np.linspace(-0.135, 0.135, 9)
    Xg, Ag = np.meshgrid(x, a, indexing="ij")
    P = np.stack([Xg, -0.066 * np.cos(Ag), 0.292 + 0.052 * np.sin(Ag)], -1)
    n = np.stack([0 * Ag, -np.cos(Ag), np.sin(Ag)], -1)
    wheels.grid(g, P, n, GREENG, None, M)
    for s in (0, -1):
        F_ = [(x[s], -0.066 * cos(q), 0.292 + 0.052 * sin(q)) for q in a]
        g.face(F_ if s == 0 else F_[::-1], GREENG, M=M)
    g.box((0, -0.004, 0.291), (0.235, 0.030, 0.014), LBULB, M, ch=0.004)
    g.box((0, -0.002, 0.2845), (0.262, 0.112, 0.002), GREENL, M)


def boss(bare=False):
    """bare — стол без договора, таблички и печати."""
    if ("boss", bare) in _K:
        return _K[("boss", bare)]
    tx = atlas()
    g = Geo()
    q = rnd(6)
    for i in range(14):  # паркет ёлочкой не нужен: доски вдоль
        for j in range(4):
            g.box((-3.1 + (i + 0.5) * 0.44, -5.2 + (j + 0.5) * 1.4 + (i % 2) * 0.6, -0.02), (0.43, 1.385, 0.04), FLOORK if q.random() < 0.75 else MAHS)
    g.box((0, -2.6, -0.24), (7, 6, 0.36), WALLK)  # перекрытие
    for x in (-0.98, 0.98):
        g.box((x, 0, 2.1), (0.085, 0.16, 4.2), BRS, ch=0.018)
    g.box((0, 0.05, 8.3), (9, 0.3, 8.0), MAHS)
    for s in (-1, 1):
        g.box((s * 3.2, -2.6, 2.2), (0.2, 6, 5), MAHS)
    for z, h, m in ((0.21, 0.42, MAHS), (2.95, 0.07, BRS), (4.15, 0.50, MAHS)):
        g.box((0, 0, z), (6.6, 0.22, h), m, ch=0.014)
    g.box((0, -0.16, 0.435), (6.6, 0.30, 0.035), BRS, ch=0.010)
    g.tube([(-3.2, -0.34, 3.88), (3.2, -0.34, 3.88)], 0.028, BRS, 10)
    # стол: дальний край y = −2.95
    M = T_(0, -3.44, 0) @ R_("z", 2)
    top_(g, tx, "maho", MAHO, MAHS, 2.60, 0.98, 0.79, M, 0.06)
    g.box((0, 0.492, 0.76), (2.58, 0.012, 0.028), BRS, M)
    g.box((0, 0.36, 0.38), (2.3, 0.10, 0.74), MAHS, M)
    banker(g, M @ T_(-0.50, 0.22, 0.792) @ R_("z", 14))
    if bare:
        _K[("boss", bare)] = g.done()
        return _K[("boss", bare)]
    C_ = M @ T_(-0.06, -0.12, 0.793) @ R_("z", 7)
    g.box((0.008, 0.004, 0.0015), (0.212, 0.299, 0.003), FOLDK[2], C_ @ R_("z", 2.5))
    quad(g, (-0.105, -0.1485, 0.0042), (1, 0, 0), (0, 1, 0), 0.21, 0.297, PAGE, tx.full("contract"), C_)
    N = M @ T_(0.235, 0.24, 0.792) @ R_("z", -8)
    g.box((0, 0.020, 0.030), (0.215, 0.060, 0.060), MAHS, N, ch=0.008)
    quad(g, (-0.100, -0.0108, -0.004), (1, 0, 0), (0, 0, 1), 0.20, 0.070, PLATE, tx.full("chief"), N)
    Z = M @ T_(0.27, 0.05, 0.792)  # печать ждёт
    g.box((0, 0, 0.012), (0.085, 0.040, 0.024), STMP, Z @ R_("z", 24), ch=0.005)
    g.lathe([(0.013, 0.022), (0.010, 0.040), (0.018, 0.062), (0.020, 0.080), (0.012, 0.094), (0, 0.098)], MAHS, Z, 20)
    _K[("boss", bare)] = g.done()
    return _K[("boss", bare)]
