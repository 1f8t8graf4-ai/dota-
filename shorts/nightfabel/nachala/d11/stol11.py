"""Дорогой стол: полированный шпон, кожаный бювар с золотой строчкой, лампа, часы, чашка, стакан с ручками. Единица — 5 см, если не сказано другое."""
from forma import *
import stol
from nebo11 import fbm

KOZH = mat2("4a5a5c", "26353a", "0c1418", "04080c", "a8bcc0", "3c5058", hard=0, hiw=0.55, line=0.4, tex=1)
KOZHK = mat2("8a5038", "57281f", "220d12", "100609", "ffd0a8", "7a4038", hard=0, hiw=0.75, line=0.4, tex=1)
LAT = mat2("ffe2a0", "d49c40", "68401e", "2a160c", "fffbe6", "eab664", hard=0, hiw=1.0, line=0.35, ref=0.18)
MED = mat2("f0a878", "b06038", "50241c", "200c0a", "fff0dc", "c87850", hard=0, hiw=1.0, line=0.35, ref=0.16)
FARF = mat2("ffffff", "e4e2ea", "8a88b0", "3a3858", "ffffff", "b8b4d8", hard=0, hiw=0.9, line=0.4)
KOFE = mat2("6a3c22", "44220f", "1c0c08", "0c0504", "ffd8a8", "6a3c28", hard=0, hiw=1.0, line=0)
ZEL = mat2("5ee09a", "1c9a62", "07443c", "03201e", "f0fff4", "2cb880", hard=0, hiw=1.0, line=0.35, ref=0.16)
ZELV = lum("d8ffd8", 0.35)
LAMPB = lum("fff2c8", 0.8)
CHER = mat2("3a4260", "1a1f36", "080a16", "030409", "d8e2ff", "46527c", hard=0, hiw=0.9, line=0.35, ref=0.10)
STAL = mat2("e6ecfa", "9aa6c8", "3c4668", "141a30", "ffffff", "8c9cd0", hard=0, hiw=1.0, line=0.35, ref=0.20)
_T = {}


def verh(seed=3, half=24.0, n=4096, tone=0):
    """Крышка стола: красное дерево под лаком. Возвращает рисунок, (x0, y1, точек на единицу)."""
    key = (seed, half, n, tone)
    if key not in _T:
        p = os.path.join(os.environ.get("KESH", "/tmp"), f"verh11-{seed}-{half:g}-{n}-{tone}.npy")
        if not os.path.exists(p):
            m = n // 2
            y, x = np.mgrid[:m, :m] / m * 2 * half
            a = fbm(m, m, m // 5, seed, 3)
            b = cv2.resize(fbm(m, 64, 8, seed + 1, 3), (m, m), interpolation=cv2.INTER_CUBIC)  # вытянуто вдоль волокна
            u = y * 0.62 + 2.6 * a + 0.9 * b
            r = 0.5 + 0.5 * np.sin(2 * pi * u)
            r = r ** 2.2
            q = np.random.default_rng(seed)
            f = cv2.GaussianBlur(q.normal(0, 1, (m, m)).astype("f4"), (0, 0), sigmaX=38, sigmaY=0.7)
            f = f / f.std()
            g = cv2.GaussianBlur(q.normal(0, 1, (m, m)).astype("f4"), (0, 0), sigmaX=150, sigmaY=2.6)
            g = g / g.std()
            v = np.clip(0.46 - 0.26 * r + 0.085 * f + 0.11 * g, 0, 1)
            S = [np.array([int(h[i : i + 2], 16) for i in (0, 2, 4)], "f4") for h in ((("2c100e", "6a2a1c", "a8573a") if tone == 0 else ("1c1410", "4a3224", "8a6444")))]
            v = v[..., None]
            im = np.where(v < 0.5, S[0] + (S[1] - S[0]) * v * 2, S[1] + (S[2] - S[1]) * (v - 0.5) * 2)
            im = np.clip(im, 0, 255).astype("u1")
            im = cv2.resize(im, (n, n), interpolation=cv2.INTER_CUBIC)
            np.save(p + f".{os.getpid()}.npy", im)
            os.replace(p + f".{os.getpid()}.npy", p)
        _T[key] = np.load(p), (-half, half, n / (2 * half))
    return _T[key]


def volokno(n=512):
    """Мелкое волокно для Place.GD: 128 — без изменений."""
    q = np.random.default_rng(2)
    a = cv2.GaussianBlur(np.tile(q.normal(0, 1, (n, n)).astype("f4"), (3, 3)), (0, 0), sigmaX=22, sigmaY=0.8)[n : 2 * n, n : 2 * n]
    a = a / a.std()
    return np.clip(128 + 42 * a, 0, 255).astype("u1")


def kozha(c, w, h, col="3c4c50", k=1.0, n=9000, seed=2):
    """Рисунок тиснёной кожи w × h."""
    q = rnd(seed)
    c.drawRect(skia.Rect.MakeWH(w, h), pt(col))
    for _ in range(n):
        x, y, r = q.uniform(0, w), q.uniform(0, h), q.uniform(0.03, 0.09) * k
        c.drawPath(ell(x, y, r * q.uniform(0.8, 1.5), r), pt("000000" if q.random() < 0.55 else "ffffff", q.uniform(0.02, 0.07)))


def byuvarart(c, w=60, h=40):
    """Бювар: кожа, двойная золотая строчка, угловые накладки."""
    kozha(c, w, h, "2c3c40", 1.4, 16000)
    for e, t in ((1.5, 0.14), (2.0, 0.07)):
        c.drawPath(rr(e, e, w - 2 * e, h - 2 * e, 0.5), pt("e2b45a", 0.95, t))
    d = pt("c89a48", 0.8, 0.10)
    d.setPathEffect(skia.DashPathEffect.Make([0.5, 0.28], 0))
    c.drawPath(rr(0.55, 0.55, w - 1.1, h - 1.1, 0.4), d)


def byuvar(tx, w, h, name="бювар", z=0.05):
    """Кожаный бювар w × h единиц."""
    g = Geo()
    rbox(g, (0, 0, z / 2), (w, h, z), z * 0.48, KOZH, n=3, uv=rect(tx, name))
    x, y = tx.uv(name, (5, 5))[0]
    for a in g.U:
        a[a[:, 0] < 0] = (x, y)
    return g.done()


def lampa(k=1.0):
    """Лампа банкира: латунная нога, зелёный колпак, цепочка. Возвращает (вещь, свет под колпаком)."""
    g = Geo()
    s = lambda P: [tuple(q) for q in np.maximum(desk_smooth(P), [[0, -9]])]
    g.lathe(s([(0, 0.62), (0.55, 0.60), (1.3, 0.42), (1.75, 0.26), (1.86, 0.12), (1.86, 0.0)]), LAT, None, 52)
    g.lathe(s([(0.55, 0.60), (0.30, 0.85), (0.24, 1.2), (0.36, 1.5), (0.24, 1.8), (0.18, 2.6), (0.18, 4.2), (0.30, 4.5), (0.22, 4.8), (0.0, 4.95)]), LAT, None, 30)
    a = np.linspace(0, 1, 22)
    for sx in (-1, 1):  # дужки к колпаку
        g.tube([(sx * 2.35 * sin(u * pi / 2), 0, 4.55 + 1.05 * (1 - cos(u * pi / 2)) + 0.25 * sin(u * pi)) for u in a], 0.07, LAT, 10)
        g.lathe([(0, -0.14), (0.20, -0.10), (0.24, 0), (0.20, 0.10), (0, 0.14)], LAT, T_(sx * 2.62, 0, 5.62) @ R_("y", 90), 20)

    def shade(u, v):  # полуцилиндр с закруглёнными торцами
        x = (2 * u - 1)
        e = np.sqrt(np.clip(1 - np.abs(x) ** 5, 0.02, 1))
        b = -0.16 + (pi + 0.10) * v
        return 2.6 * x, -1.22 * e * np.cos(b), 5.05 + 0.98 * e * np.sin(b)

    grid(g, shade, 34, 26, ZEL, flip=True)
    grid(g, lambda u, v: tuple(np.array(q) * s_ + o for q, s_, o in zip(shade(u, v), (0.985, 0.95, 0.95), (0, 0, 0.24))), 20, 16, ZELV)
    for i in range(9):
        g.lathe([(0, -0.055), (0.055, 0), (0, 0.055)], LAT, T_(1.3, -0.35, 4.75 - 0.125 * i), 8)
    g.lathe([(0, -0.12), (0.09, -0.06), (0.11, 0.05), (0, 0.13)], LAT, T_(1.3, -0.35, 3.58), 12)
    b = Geo()
    b.lathe([(0, -1.9), (0.24, -1.8), (0.26, 0), (0.24, 1.8), (0, 1.9)], LAMPB, T_(0, 0, 5.28) @ R_("y", 90), 14)
    return g.done(), b.done()


def desk_smooth(P, n=7):
    import desk

    return desk.smooth(P, n)


def chashka(k=1.0):
    """Чашка кофе на блюдце с золотой каймой."""
    g = Geo()
    S = [tuple(q) for q in desk_smooth([(0.0, 0.07), (0.5, 0.06), (0.62, 0.10), (1.25, 0.22), (1.55, 0.34)], 6)]
    g.lathe([(max(0, a), b) for a, b in S], FARF, None, 52)
    g.lathe([(1.55, 0.34), (1.58, 0.36), (1.56, 0.39), (1.50, 0.37)], LAT, None, 52)
    C_ = [(max(0, a), b) for a, b in desk_smooth([(0.0, 0.14), (0.50, 0.16), (0.58, 0.24), (0.74, 0.52), (0.90, 0.92), (0.95, 1.32)], 7)]
    g.lathe(C_, FARF, None, 48)
    g.lathe([(0.95, 1.32), (0.965, 1.36), (0.93, 1.37), (0.90, 1.32)], LAT, None, 48)
    g.lathe([(0.91, 1.34), (0.86, 0.95)], FARF, None, 48)
    g.lathe([(0.0, 1.13), (0.89, 1.13)], KOFE, None, 40)
    P = desk_smooth([(0.80, 1.12), (1.22, 1.18), (1.42, 0.92), (1.24, 0.58), (0.76, 0.52)], 8)
    g.tube([(x, 0, z) for x, z in P], 0.085, FARF, 12)
    return g.done()


def stakan():
    """Медный стакан с ручками и карандашами."""
    g = Geo()
    g.lathe([(0, 0.0), (0.95, 0.0), (1.0, 0.05), (1.0, 2.5), (1.03, 2.58), (0.96, 2.62), (0.92, 2.5), (0.90, 0.3)], MED, None, 48)
    q = rnd(3)
    for i, m in enumerate((CHER, LAT, STAL, CHER, mat2("ffd45c", "e39a1c", "70402a", "2a1418", "fff2b4", "b87a58", hard=0, hiw=0.8, line=0.4))):
        a, r = i * 1.256 + 0.3, 0.55
        M = T_(r * cos(a), r * sin(a), 0.4) @ R_("z", math.degrees(a)) @ R_("y", 9 + 4 * q.random())
        L = 3.6 + 0.8 * q.random()
        g.lathe([(0.12, 0), (0.13, L * 0.55), (0.14, L * 0.56), (0.13, L - 0.4), (0.10, L - 0.05), (0, L)], m, M, 14)
        if m in (CHER, STAL):
            g.lathe([(0.145, L * 0.60), (0.155, L * 0.61), (0.155, L * 0.63), (0.145, L * 0.64)], LAT, M, 14)
    return g.done()


def ciferblat(c):
    """Циферблат настольных часов, 10 × 10."""
    c.drawRect(skia.Rect.MakeWH(10, 10), pt("141a30"))
    c.drawCircle(5, 5, 4.9, pt(sh=skia.GradientShader.MakeRadial(skia.Point(4, 3.6), 6, [C("2c3860"), C("0e1428")])))
    c.drawCircle(5, 5, 4.55, pt("e8c070", 0.9, 0.08))
    for i in range(60):
        a = i * pi / 30
        r = 3.9 if i % 5 == 0 else 4.2
        c.drawLine(5 + r * sin(a), 5 - r * cos(a), 5 + 4.4 * sin(a), 5 - 4.4 * cos(a), pt("f4d48c", 1, 0.16 if i % 5 == 0 else 0.05))


def chasy(tx, name="часы"):
    """Настольные часы в латунном круге на подставке; лицо в −y."""
    g = Geo()
    M = T_(0, 0, 1.95) @ R_("x", 90)
    g.lathe([(0, -0.5), (1.4, -0.5), (1.62, -0.38), (1.70, 0.0), (1.70, 0.30), (1.60, 0.42), (1.48, 0.36), (1.46, 0.30)], MED, M, 60)
    a = np.arange(48) / 48 * 2 * pi
    x, y, k, _, _ = tx.r[name]
    g.face([(1.47 * cos(b), 1.47 * sin(b), 0.30) for b in a], mat2("ffffff", "e8e4f0", "8a88b0", "10142a", "ffffff", "9098c8", tex=1, hiw=0, hard=0, line=0), [(x + (5 + 4.9 * cos(b)) * k, y + (5 - 4.9 * sin(b)) * k) for b in a], M)
    for an, l, w in ((-55, 0.75, 0.07), (62, 1.15, 0.05)):
        g.box((0, l / 2 - 0.1, 0.34), (w, l, 0.02), LAT, M @ R_("z", an))
    g.lathe([(0, 0.38), (0.09, 0.37), (0.09, 0.30)], LAT, M, 14)
    rbox(g, (0, 0.05, 0.16), (3.3, 1.5, 0.32), 0.08, CHER, n=3)
    return g.done()


def fikus(seed=1, h=9.0, n=46, kl=1.0, ras=0.35):
    """Фикус: стволы и плотные блестящие листья."""
    g = Geo()
    q = rnd(seed)
    LS = [mat2(a, b, d, "04141a", "e0ffe8", e, hard=0, hiw=0.8, line=0.35) for a, b, d, e in (("3f8f64", "1f5c46", "0a2830", "3c8a78"), ("56a870", "2a7050", "0c3034", "4a9a80"), ("2f7458", "184a3e", "082228", "2f7470"))]
    ST = mat2("8a6a50", "5c4238", "281a20", "100a10", "d8b89a", "6a5050", hard=0, hiw=0.3, line=0.5)
    for j in range(3):
        P = [(0.3 * cos(2.1 * j) + (q.normal(0, ras) + 0.5 * ras * cos(2.1 * j)) * u * 2, 0.3 * sin(2.1 * j) + (q.normal(0, ras) + 0.5 * ras * sin(2.1 * j)) * u * 2, h * u) for u in np.linspace(0, 1, 6)]
        g.tube(desk3(P), 0.10, ST, 8)
        for i in range(n // 3):
            u = 0.25 + 0.75 * (i + q.random()) / (n / 3)
            k = u * 5
            a = np.array([np.interp(k, range(6), [p[e] for p in P]) for e in range(3)])
            an, el, l = q.uniform(0, 360), q.uniform(-25, 40), q.uniform(1.1, 1.9) * kl
            M = T_(*a) @ R_("z", an) @ R_("y", -el)

            def leaf(x, y, l=l):
                w = 0.36 * l * np.sin(pi * np.clip(x, 0.0, 1.0) ** 0.8) ** 0.8
                s = 2 * y - 1
                return l * x, w * s, 0.16 * l * np.sin(pi * x) - 0.30 * l * x ** 2 + 0.22 * w * np.abs(s)

            grid(g, leaf, 7, 4, LS[int(q.integers(3))], None, M)
    return g.done()


def desk3(P, n=5):
    P = np.asarray(P, "f8")
    from scipy.interpolate import CubicSpline

    s = np.linspace(0, 1, len(P))
    return CubicSpline(s, P)(np.linspace(0, 1, (len(P) - 1) * n + 1))


def okruzhenie():
    """Отражения для лака и латуни: лампа слева, окно с вечерним городом, тёмная комната."""
    import p01

    return p01.stolenv()
