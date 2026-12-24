"""Машины: кузов — одна гладкая поверхность вокруг, на неё накладываются стёкла, фонари, швы и номер. Метры, едет в +y."""
from lib import *
from scipy.interpolate import PchipInterpolator as Pch

PAINT = mat2("4170d8", "2247a4", "0d1b50", "050a24", "dbe8ff", "3560d0", hard=0, line=0.5, hiw=0.0, ref=0.62)
PAINTC = mat2("4170d8", "2247a4", "0d1b50", "050a24", "dbe8ff", "3560d0", hard=0, line=0.5, hiw=0.0, tex=1, cut=2, ref=0.62)
GLS = mat2("1c2c58", "111c40", "080e26", "04081a", "bcd4ff", "28427c", hard=0, line=0.4, hiw=0, ref=0.92)
SEAMM = mat2("0c1638", "0a1230", "060a20", "04081a", "0c1638", "0c1638", hard=0, line=0, hiw=0)
CHR = mat2("f4f8ff", "a9bbe0", "3a4a7e", "141d44", "ffffff", "8fb0ea", hard=0, line=0.4, hiw=0.6, ref=0.55)
BLK = mat2("2a3358", "181f3c", "0a0e22", "04061a", "6f82b8", "26355e", hard=0, line=0.4, hiw=0.3)
TIREM = mat2("2c3454", "1b213c", "0b0f24", "050818", "6b7cae", "2a3a66", hard=0, line=0.5, hiw=0.25)
RIMM = mat2("e6eeff", "a9b9dc", "3b4a7a", "121a40", "ffffff", "7f9fe0", hard=0, line=0.6, hiw=0.7, ref=0.25)
DISCM = mat2("7787ae", "55648e", "20294e", "0d1433", "b9c8ee", "4a5f9a", hard=0, line=0.4)
CALI = mat2("ff5a4a", "e0282e", "74122c", "3a0818", "ffb8a0", "ff5a4a", line=0.6)
LENS = lum("f0202c", 0.75)
LENSB = lum("ff6a4c", 1.0)
LENSD = mat2("b8202c", "8a1424", "480a1c", "24040e", "ffa090", "c02c34", hard=0, line=0.5, hiw=0.4, ref=0.4)
PLATE = mat2("ffffff", "eef2ff", "9fb0da", "2a3560", "ffffff", "cfe0ff", tex=1, hiw=0, line=0.8)
HEADM = lum("fff6d8", 1.0)
TAXIB = lum("ffb52a", 0.8, tex=1)
_V = {}


def drawings(tx):
    """Маска кузова с колёсными арками, номер, шашечки."""

    def mask(k):
        a = CARS[k]

        def f(c):
            c.drawRect(skia.Rect.MakeLTRB(-1, -1, 9, 4), pt("000000", 0.5))
            for y in a["ax"]:
                c.drawCircle(4 + y, 2 - a["rw"] - 0.015, a["arch"], pt("000000", 1, mode="Clear"))

        return f

    for k in CARS:
        tx.add("mask" + k, 8, 2, mask(k), 100)

    def plate(c):
        c.drawPath(rr(0, 0, 52, 11.2, 1.2), pt("10172e"))
        c.drawPath(rr(0.5, 0.5, 51, 10.2, 0.9), pt("f6f8ff"))
        lab(c, "О 029 МК", 20.6, 5.7, 6.2, MANR(800), pt("10172e"))
        c.drawRect(skia.Rect.MakeXYWH(40.6, 0.5, 0.45, 10.2), pt("10172e"))
        lab(c, "197", 46.4, 4.2, 4.3, MANR(800), pt("10172e"))
        lab(c, "RUS", 44.6, 8.8, 1.9, MANR(700), pt("10172e"))
        for i, q in enumerate(("ffffff", "2a4ac0", "d8242c")):
            c.drawRect(skia.Rect.MakeXYWH(47.4, 7.9 + i * 0.62, 2.6, 0.62), pt(q))

    tx.add("plate", 52, 11.2, plate, 8)

    def taxi(c):
        c.drawPath(rr(0, 0, 60, 17, 4), pt("ffc23c"))
        lab(c, "ТАКСИ", 30, 6.4, 7.0, BLACK(), pt("20140c"))
        for i in range(15):
            for j in range(2):
                if (i + j) % 2:
                    c.drawRect(skia.Rect.MakeXYWH(i * 4, 11.6 + j * 2.4, 4, 2.4), pt("20140c"))

    tx.add("taxi", 60, 17, taxi, 5)


class Shell:
    """Замкнутая поверхность: u — вокруг (0 зад, 0.25 правый бок, 0.5 перёд), v — снизу вверх."""

    def __init__(s, w, y0, y1, n0, n1, prof, sh, z0, wd=None):
        s.w, s.y0, s.y1, s.n0, s.n1, s.sh, s.z0, s.wd = w, y0, y1, n0, n1, sh, z0, wd
        P = np.array(prof, "f8")
        s.p = [Pch(P[:, 0], P[:, i]) for i in range(1, P.shape[1])]
        th = np.linspace(0, 2 * pi, 6001)
        ex, ey = s.plan(th)
        X, Y = ex * w / 2, np.where(ey < 0, -ey * y0, ey * y1)
        L = np.r_[0, np.cumsum(np.hypot(np.diff(X), np.diff(Y)))]
        s.U, s.TH = L / L[-1], th

    def plan(s, th):
        a, b = np.sin(th), -np.cos(th)
        n = np.where(b < 0, s.n0, s.n1)
        return np.sign(a) * np.abs(a) ** (2 / n), np.sign(b) * np.abs(b) ** (2 / n)

    def __call__(s, u, v):
        u, v = np.broadcast_arrays(np.asarray(u, "f8"), np.asarray(v, "f8"))
        ex, ey = s.plan(np.interp(u % 1.0, s.U, s.TH))
        a, r, f, q = (p(np.clip(v, 0, 1)) for p in s.p)
        Y = np.where(ey < 0, -ey * (s.y0 + r), ey * (s.y1 - f))
        X = ex * (s.w / 2 - a)
        if s.wd:
            X = X * s.wd(Y, v)
        return np.stack([X, Y, s.z0 + q * (s.sh(Y) - s.z0)], -1)

    def nor(s, u, v, e=2e-3):
        v = np.clip(v, e, 1 - e)
        a, b = s(u + e, v) - s(u - e, v), s(u, v + e) - s(u, v - e)
        n = np.cross(a, b)
        return n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)

    def patch(s, g, u0, u1, lo, hi, m, off=0.0, nu=24, nv=3, uv=None, M=None):
        """Лоскут поверхности: u от u0 до u1, снизу lo, сверху hi (число или функция от 0…1)."""
        q, w = np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)
        fl = lambda f: np.array([f(x) for x in q]) if callable(f) else np.full(nu + 1, float(f))
        a, b = fl(lo), fl(hi)
        UU = np.repeat((u0 + (u1 - u0) * q)[:, None], nv + 1, 1)
        VV = a[:, None] * (1 - w) + b[:, None] * w
        P, N = s(UU, VV), s.nor(UU, VV)
        P = P + N * off
        return grid(g, P, N, m, None if uv is None else uv(P), M)

    def line(s, g, L, w, m, off=0.003, M=None):
        """Полоска шириной w по точкам [(u, v)]."""
        L = np.array(L, "f8")
        P, N = s(L[:, 0], L[:, 1]), s.nor(L[:, 0], L[:, 1])
        d = np.gradient(P, axis=0)
        c = np.cross(N, d)
        c /= np.maximum(np.linalg.norm(c, axis=1, keepdims=True), 1e-9)
        P = P + N * off
        return grid(g, np.stack([P - c * w / 2, P + c * w / 2], 1), np.stack([N, N], 1), m, None, M)

    def ux(s, x, v, side=1):
        """u, при котором задняя стенка на расстоянии x от середины."""
        u = np.linspace(0, 0.13, 400)
        return side * float(np.interp(x, s(u, v)[:, 0], u))

    def uy(s, y, v, side=1):
        """u, при котором бок на расстоянии y вдоль машины."""
        u = np.linspace(0.03, 0.47, 800)
        return side * float(np.interp(y, s(u, v)[:, 1], u))


def grid(g, P, N, m, uv=None, M=None):
    a, b = P.shape[:2]
    i, j = np.meshgrid(np.arange(a - 1), np.arange(b - 1), indexing="ij")
    k = (i * b + j).ravel()
    T = np.concatenate([np.stack([k, k + b, k + b + 1], 1), np.stack([k, k + b + 1, k + 1], 1)])
    return g.add(P.reshape(-1, 3), T, m, N.reshape(-1, 3), None if uv is None else uv.reshape(-1, 2), M)


def capn(P):
    """Нормали сетки высот."""
    a, b = np.gradient(P, axis=0), np.gradient(P, axis=1)
    n = np.cross(a, b)
    n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9)
    return np.where(n[..., 2:] < 0, -n, n)


def cap(g, S, crown, m, ny=44, nx=16, v=1.0):
    """Крышка сверху: от борта до борта, чуть выпуклая."""
    u = np.linspace(0, 0.5, 900)
    R = S(u, v)
    ya, yb = R[0, 1], R[-1, 1]
    y = ya + (yb - ya) * (0.5 - 0.5 * np.cos(np.linspace(0, pi, ny + 1)))
    h = np.interp(y, R[:, 1], R[:, 0])
    z = np.interp(y, R[:, 1], R[:, 2])
    s = np.linspace(-1, 1, nx + 1)
    P = np.stack([h[:, None] * s, np.repeat(y[:, None], nx + 1, 1), z[:, None] + crown(y)[:, None] * (1 - np.abs(s) ** 2.4)], 2)
    return grid(g, P, capn(P), m)


bump = lambda y, a, w: np.exp(-(((y - a) / w) ** 2))
PROF = [(0.00, 0.13, 0.20, 0.24, 0.00), (0.08, 0.05, 0.08, 0.10, 0.02), (0.16, 0.015, 0.02, 0.03, 0.10), (0.30, 0.0, 0.0, 0.0, 0.27), (0.50, 0.0, 0.02, 0.02, 0.51), (0.68, 0.006, 0.045, 0.07, 0.73), (0.82, 0.025, 0.060, 0.15, 0.885), (0.92, 0.062, 0.055, 0.26, 0.97), (1.00, 0.125, 0.085, 0.40, 1.00)]
ROOFP = [(0.0, 0.0, 0.0, 0.0, 0.0), (0.28, 0.20, 0.22, 0.24, 0.27), (0.55, 0.42, 0.50, 0.52, 0.57), (0.80, 0.70, 0.79, 0.80, 0.86), (0.93, 0.89, 0.94, 0.94, 0.965), (1.0, 1.0, 1.0, 1.0, 1.0)]


def roofp(dx, dr, df):
    return [(v, a * dx, r * dr, f * df, z) for v, a, r, f, z in ROOFP]


pl = lambda P: (lambda y, X=[p[0] for p in P], Z=[p[1] for p in P]: Pch(X, Z)(np.clip(y, X[0], X[-1])))
CARS = {  # ширина, зад, перёд, скругления, плечо по длине, крыша: зад/перёд внизу, сдвиги к верху, высота; оси, колесо, арка
    "coupe": dict(w=1.92, y0=-2.28, y1=2.36, n0=5.2, n1=3.4, sh=pl([(-2.3, 0.955), (-1.9, 0.975), (-1.2, 0.965), (0.0, 0.905), (1.2, 0.875), (1.9, 0.79), (2.36, 0.64)]), z0=0.19, ax=(-1.36, 1.42), rw=0.365, arch=0.425, tw=0.29, g=(1.52, -1.70, 1.16, 0.185, 1.08, 0.90, 1.315, 3.6, 3.4), crown=0.045),
    "sedan": dict(w=1.76, y0=-2.15, y1=2.15, n0=8.0, n1=6.0, sh=pl([(-2.2, 1.00), (-1.5, 1.00), (0.5, 0.97), (1.3, 0.95), (2.15, 0.84)]), z0=0.22, ax=(-1.25, 1.35), rw=0.32, arch=0.37, tw=0.22, g=(1.50, -1.45, 1.05, 0.15, 0.62, 0.72, 1.45, 6.0, 5.0), crown=0.035),
    "wagon": dict(w=1.78, y0=-2.15, y1=2.15, n0=8.0, n1=6.0, sh=pl([(-2.2, 1.02), (0.5, 0.98), (1.3, 0.96), (2.15, 0.84)]), z0=0.22, ax=(-1.25, 1.35), rw=0.32, arch=0.37, tw=0.22, g=(1.54, -2.06, 1.05, 0.14, 0.26, 0.74, 1.50, 7.0, 5.0), crown=0.035),
    "van": dict(w=2.02, y0=-2.60, y1=2.60, n0=9.0, n1=6.0, sh=pl([(-2.6, 1.22), (1.2, 1.20), (1.9, 1.08), (2.6, 0.96)]), z0=0.26, ax=(-1.55, 1.65), rw=0.35, arch=0.41, tw=0.24, g=(1.86, -2.52, 1.75, 0.10, 0.08, 0.78, 2.28, 9.0, 5.0), crown=0.04),
}


def shells(k):
    if ("sh", k) in _V:
        return _V[("sh", k)]
    a = CARS[k]
    ra, fa = a["ax"]
    wd = (lambda y, v: 1 + (0.040 * bump(y, ra, 0.62) + 0.026 * bump(y, fa, 0.55)) * bump(v, 0.58, 0.40) - 0.022 * bump(y, 0.05, 0.9) * bump(v, 0.34, 0.24)) if k == "coupe" else None
    B = Shell(a["w"], a["y0"], a["y1"], a["n0"], a["n1"], PROF, a["sh"], a["z0"], wd)
    w, y0, y1, dx, dr, df, top, n0, n1 = a["g"]
    G = Shell(w, y0, y1, n0, n1, roofp(dx, dr, df), lambda y: np.full_like(np.asarray(y, "f8"), top), 0.0)
    G.sh0 = a["sh"]
    f = G.__call__

    class Green(Shell):
        def __call__(s, u, v):
            P = Shell.__call__(s, u, v)
            z = s.p[3](np.clip(np.broadcast_to(v, P.shape[:-1]), 0, 1))
            b = a["sh"](P[..., 1]) + a["crown"] * (1 - np.clip(np.abs(P[..., 0]) / (a["w"] / 2 - 0.125), 0, 1) ** 2.4) - 0.012
            P[..., 2] = b + (top - b) * z
            return P

    G.__class__ = Green
    _V[("sh", k)] = B, G
    return B, G


def wheel(k, turn=None):
    """Колесо, ось вдоль x, наружу +x."""
    if ("w", k) in _V:
        return _V[("w", k)]
    a = CARS[k]
    r, w = a["rw"], a["tw"]
    X = R_("y", 90)
    g = Geo()
    g.lathe([(r * 0.70, -w / 2), (r * 0.93, -w / 2), (r, -w / 2 + 0.035), (r, w / 2 - 0.035), (r * 0.93, w / 2), (r * 0.74, w / 2), (r * 0.72, w / 2 - 0.02)], TIREM, X, 40)
    g.lathe([(r * 0.60, -w / 2 + 0.05), (r * 0.72, -w / 2 + 0.04), (r * 0.72, w / 2 - 0.015), (r * 0.755, w / 2 - 0.010), (r * 0.745, w / 2 - 0.004), (r * 0.69, w / 2 - 0.012), (r * 0.66, w / 2 - 0.05)], RIMM, X, 40)
    hero = k == "coupe"
    if hero:
        g.lathe([(0, w / 2 - 0.115), (r * 0.60, w / 2 - 0.115), (r * 0.60, w / 2 - 0.13)], DISCM, X, 36)
        for i in range(10):  # парные спицы
            for s in (-1, 1):
                b = R_("x", i * 36 + s * 5.5)
                P = [(w / 2 - 0.030, -0.013, 0.055), (w / 2 - 0.030, 0.013, 0.055), (w / 2 - 0.040, 0.010, r * 0.70), (w / 2 - 0.040, -0.010, r * 0.70)]
                Q = [(x - 0.035, y * 1.5, z) for x, y, z in P]
                g.loft(Q, P, RIMM, False, True, b)
        g.lathe([(0, w / 2 + 0.004), (0.045, w / 2), (0.062, w / 2 - 0.02), (0.066, w / 2 - 0.05)], CHR, X, 20)
    else:
        g.lathe([(0, w / 2 - 0.02), (r * 0.30, w / 2 - 0.015), (r * 0.62, w / 2 - 0.045), (r * 0.70, w / 2 - 0.03)], RIMM, X, 24)
        for i in range(6):
            g.box((w / 2 - 0.028, 0, r * 0.46), (0.02, 0.05, r * 0.24), BLK, R_("x", i * 60))
    _V[("w", k)] = g.done()
    return _V[("w", k)]


def body(tx, k):
    """Кузов без колёс."""
    if ("b", k) in _V:
        return _V[("b", k)]
    a = CARS[k]
    B, G = shells(k)
    hero = k == "coupe"
    g = Geo()
    side = lambda P: np.stack([np.interp(P[..., 1] + 4, (0, 8), [tx.uv("mask" + k, (0, 0))[0][0], tx.uv("mask" + k, (8, 0))[0][0]]), np.interp(2 - P[..., 2], (0, 2), [tx.uv("mask" + k, (0, 0))[0][1], tx.uv("mask" + k, (0, 2))[0][1]])], -1)
    nu, nv = (168, 30) if hero else (72, 12)
    B.patch(g, 0, 1, 0.0, 1.0, PAINTC, 0, nu, nv, side)
    ny = 44 if hero else 20
    cap(g, B, lambda y: a["crown"] * np.ones_like(y), PAINT, ny, 16 if hero else 8)
    G.patch(g, 0, 1, 0.0, 1.0, PAINT, 0, 120 if hero else 56, 12 if hero else 6)
    cap(g, G, lambda y: 0.045 * np.ones_like(y), PAINT, 18 if hero else 10, 12 if hero else 8)
    # днище и колёсные ниши
    g.box((0, 0, a["z0"] + 0.05), (a["w"] * 0.80, (a["y1"] - a["y0"]) * 0.90, 0.10), SEAMM)
    for y in a["ax"]:
        for s in (-1, 1):
            r = a["arch"] + 0.01
            t = np.linspace(-0.35, pi + 0.35, 20)
            P0 = [(s * (a["w"] / 2 - 0.02), y + r * cos(q), a["rw"] + 0.015 + r * sin(q)) for q in t]
            P1 = [(s * (a["w"] / 2 - 0.45), p[1], p[2]) for p in P0]
            grid(g, np.stack([P0, P1], 1), np.stack([[(0, -cos(q), -sin(q))] * 2 for q in t]), SEAMM)
            g.face([(s * (a["w"] / 2 - 0.45), y - r, 0.1), (s * (a["w"] / 2 - 0.45), y + r, 0.1), (s * (a["w"] / 2 - 0.45), y + r, float(a["sh"](y + r)) - 0.07), (s * (a["w"] / 2 - 0.45), y - r, float(a["sh"](y - r)) - 0.07)], SEAMM)
            Q = []  # кромка арки лежит на кузове
            for q in np.linspace(-0.30, pi + 0.30, 26):
                yy, zz = y + (a["arch"] + 0.004) * cos(q), a["rw"] + 0.015 + (a["arch"] + 0.004) * sin(q)
                v = np.linspace(0, 1, 60)
                u = B.uy(yy, 0.5)
                S_l = B(np.full(60, u), v)
                x = np.interp(zz, S_l[:, 2], S_l[:, 0])
                Q.append((s * (x + 0.001), yy, max(zz, a["z0"] + 0.02)))
            g.tube(Q, 0.013 if hero else 0.016, PAINT, 6)
    glass(g, k, G, a, hero)
    lamps(g, tx, k, B, a, hero)
    seams(g, k, B, a, hero)
    _V[("b", k)] = g.done()
    return _V[("b", k)]


def glass(g, k, G, a, hero):
    y0, y1 = a["g"][1], a["g"][2]
    w = a["g"][0] / 2
    e = 0.004
    n = 28 if hero else 12
    r = G.ux(w * (0.82 if hero else 0.90), 0.1)
    G.patch(g, -r, r, 0.07, 0.95 if hero else 0.90, GLS, e, n, 10 if hero else 4)
    f = 0.5 - G.ux(w * 0.84, 0.1)
    G.patch(g, f, 1 - f, 0.05, 0.94, GLS, e, n, 8 if hero else 4)
    for s in (-1, 1):
        if hero:
            A, Z = G.uy(-1.02, 0.1), G.uy(0.92, 0.1)
            hi = lambda q: 0.12 + 0.78 * (cl(q / 0.36) ** 0.62) * (1 - 0.72 * cl((q - 0.62) / 0.38) ** 1.6)
            G.patch(g, s * A, s * Z, 0.09, hi, GLS, e, 40, 6)
            T = [(s * (A + (Z - A) * q), hi(q) + 0.02) for q in np.linspace(0, 1, 40)]
            G.line(g, T, 0.016, CHR, 0.006)
            G.line(g, [(s * (A + (Z - A) * q), 0.07) for q in np.linspace(0, 1, 30)], 0.018, CHR, 0.006)
            c = A + (Z - A) * 0.36
            G.line(g, [(s * c, 0.08), (s * (c + 0.002), 0.5), (s * (c + 0.004), 0.90)], 0.05, SEAMM, 0.007)
        else:
            Y = [(y0 + 0.22, -0.42), (-0.30, y1 - 0.42)] if k != "van" else [(0.55, y1 - 0.45)]
            for p, q in Y:
                G.patch(g, s * G.uy(p, 0.1), s * G.uy(q, 0.1), 0.10, 0.88, GLS, e, 10, 4)
    # щётка и антенна-плавник
    if hero:
        g.box((0, -0.55, 1.372), (0.05, 0.20, 0.045), BLK, ch=0.015)


def lamps(g, tx, k, B, a, hero):
    z = a["y0"]
    if hero:
        for s in (-1, 1):
            i, o = B.ux(0.30, 0.7), B.uy(-1.72, 0.7)
            lo = lambda q: 0.585 + 0.030 * (1 - q) + 0.10 * cl((q - 0.42) / 0.58) ** 1.5
            hi = lambda q: 0.725 + 0.045 * cl(q / 0.30) - 0.030 * cl((q - 0.5) / 0.5)
            B.patch(g, s * i, s * o, lo, hi, LENSD, 0.004, 40, 5)
            for d, t in ((0.022, 0.030), (0.074, 0.024)):  # две светящиеся дорожки
                B.patch(g, s * (i + (o - i) * 0.03), s * (i + (o - i) * 0.93), lambda q, d=d: lo(q * 0.90 + 0.03) + d * (1 - 0.55 * q), lambda q, d=d, t=t: lo(q * 0.90 + 0.03) + (d + t) * (1 - 0.55 * q), LENS if d > 0.03 else LENSB, 0.009, 36, 2)
        i = B.ux(0.30, 0.7)
        B.patch(g, -i, i, 0.690, 0.712, LENS, 0.006, 20, 1)
        B.patch(g, -B.ux(0.84, 0.8), B.ux(0.84, 0.8), 0.800, 0.816, CHR, 0.006, 40, 1)
        # птичка на крышке
        g.tube([(-0.055, z + 0.04, 0.80), (0, z + 0.036, 0.775), (0.055, z + 0.04, 0.80)], 0.007, CHR, 6)
        # ниша номера, номер, чёрный низ, трубы
        i = B.ux(0.36, 0.45)
        B.patch(g, -i, i, 0.335, 0.555, SEAMM, 0.003, 16, 2)
        i = B.ux(0.74, 0.2)
        B.patch(g, -i, i, 0.03, 0.205, BLK, 0.006, 30, 3)
        for x in (-0.36, -0.12, 0.12, 0.36):
            g.box((x, z + 0.05, 0.25), (0.012, 0.10, 0.085), BLK)
        for s in (-1, 1):
            g.lathe([(0.045, -0.02), (0.050, 0.0), (0.056, 0.02), (0.056, 0.16)], CHR, T_(s * 0.60, z - 0.025, 0.275) @ S_(1.55, 1, 1) @ R_("x", -90), 24)
            g.lathe([(0, 0.02), (0.046, 0.015)], SEAMM, T_(s * 0.60, z - 0.025, 0.275) @ S_(1.55, 1, 1) @ R_("x", -90), 24)
            B.patch(g, s * B.ux(0.62, 0.3), s * B.ux(0.84, 0.3), 0.275, 0.297, LENS, 0.006, 10, 1)
        quad(g, (-0.26, z - 0.012, 0.475), (1, 0, 0), (0, 0.02, 1), 0.52, 0.112, PLATE, tx.full("plate"))
        for s in (-1, 1):  # фары
            f = 0.5
            B.patch(g, s * (f - 0.028), s * (f - 0.080), 0.62, 0.72, HEADM, 0.006, 12, 2)
    else:
        for s in (-1, 1):
            h = {"sedan": (0.50, 0.66), "wagon": (0.46, 0.80), "van": (0.34, 0.62)}[k]
            i, o = B.ux(a["w"] / 2 * (0.56 if k == "sedan" else 0.74), 0.5), B.uy(a["y0"] + 0.22, 0.5)
            B.patch(g, s * i, s * o, h[0], h[1], LENSD, 0.006, 10, 2)
            B.patch(g, s * (i + (o - i) * 0.12), s * (i + (o - i) * 0.80), h[0] + 0.03, h[1] - 0.05, LENS, 0.012, 8, 1)
            B.patch(g, s * 0.452, s * 0.478, 0.50, 0.66, HEADM, 0.008, 6, 1)
        i = B.ux(a["w"] / 2 * 0.95, 0.2)
        B.patch(g, -i, i, 0.10, 0.26, BLK, 0.02, 14, 2)
        quad(g, (-0.26, z - 0.02, 0.50 if k != "van" else 0.62), (1, 0, 0), (0, 0, 1), 0.52, 0.112, PLATE, tx.full("plate"))


def seams(g, k, B, a, hero):
    if hero:
        v = np.linspace(0.12, 0.985, 24)
        for s in (-1, 1):
            for y, d in ((-0.62, 0.10), (0.82, -0.02)):
                B.line(g, [(s * B.uy(y + d * (1 - q), 0.5), q) for q in v], 0.008, SEAMM)
            B.line(g, [(s * u, 0.655) for u in np.linspace(B.uy(-1.62, 0.6), B.uy(2.0, 0.6), 50)], 0.012, HILM, 0.004)
            B.patch(g, s * B.uy(-0.52, 0.8), s * B.uy(-0.30, 0.8), 0.775, 0.80, CHR, 0.012, 6, 1)
            B.patch(g, s * B.uy(-0.98, 0.1), s * B.uy(1.0, 0.1), 0.05, 0.13, BLK, 0.008, 24, 2)
        q = B.ux(0.80, 0.6)
        B.line(g, [(u, 0.565) for u in np.linspace(-q, q, 40)], 0.008, SEAMM)
        for s in (-1, 1):
            B.line(g, [(s * B.ux(0.86, 0.9), w) for w in np.linspace(0.80, 0.99, 8)], 0.008, SEAMM)
        q = B.ux(0.90, 0.3)
        B.line(g, [(u, 0.325) for u in np.linspace(-q, q, 40)], 0.007, SEAMM)
    else:
        v = np.linspace(0.14, 0.98, 6)
        for s in (-1, 1):
            for y in ((-0.38, 0.62) if k != "van" else (0.5, 1.5)):
                B.line(g, [(s * B.uy(y, 0.5), q) for q in v], 0.012, SEAMM)
            B.line(g, [(s * u, 0.50) for u in np.linspace(B.uy(a["y0"] + 0.35, 0.5), B.uy(a["y1"] - 0.5, 0.5), 20)], 0.05, BLK, 0.004)
        q = B.ux(a["w"] / 2 * 0.9, 0.7)
        B.line(g, [(u, 0.70 if k != "van" else 0.66) for u in np.linspace(-q, q, 16)], 0.012, SEAMM)


HILM = mat2("9fc0ff", "6f98f0", "2a4aa8", "101f58", "ffffff", "8fb0ff", hard=0, line=0, hiw=0)


def side_mirror():
    """Боковое зеркало: корпус каплей, стекло смотрит назад."""
    g = Geo()
    S = Shell(0.29, -0.055, 0.10, 7.0, 2.6, [(0, 0.05, 0.004, 0.05, 0), (0.12, 0.012, 0.0, 0.015, 0.05), (0.35, 0, 0, 0, 0.32), (0.7, 0.002, 0, 0.004, 0.72), (0.9, 0.018, 0, 0.02, 0.95), (1, 0.05, 0.004, 0.05, 1.0)], lambda y: np.full_like(np.asarray(y, "f8"), 0.208), 0.0)
    S.patch(g, 0, 1, 0, 1, PAINT, 0, 72, 18)
    quad(g, (-0.133, -0.0575, 0.012), (1, 0, 0), (0, 0, 1), 0.266, 0.184, SEAMM)
    cap(g, S, lambda y: 0.006 * np.ones_like(y), PAINT, 12, 10)
    g.box((-0.145, 0.03, 0.03), (0.13, 0.045, 0.035), PAINT, ch=0.012)
    return g.done()


PLWH = lum("eef2ff", 0.0)


def far_car(tx, k):
    """Машина вдали: та же, но из сотен граней."""
    if ("far", k) not in _V:
        h = r4.Heap()
        car(tx, h, k, np.eye(4))
        P, N, T, G, U = h.done()
        G = np.where(G == PAINTC, PAINT, np.where(G == PLATE, PLWH, G))
        g = thin(dict(V=P, N=N, T=T, G=G, U=U), 0.13)
        _V[("far", k)] = g
    return _V[("far", k)]


def car(tx, X, k, M, roll=0.0, paint=None, steer=0.0, squat=0.0, sign=None, far=False):
    """Поставить машину. paint — {PAINT: краска, PAINTC: краска}; roll — на сколько градусов повёрнуты колёса."""
    a = CARS[k]
    if far:
        X.add(far_car(tx, k), M, None if paint is None else {PAINT: paint[0]})
        return X
    mt = None if paint is None else {PAINT: paint[0], PAINTC: paint[1]}
    X.add(body(tx, k), M @ T_(0, 0, 0) @ R_("x", squat), mt)
    w = wheel(k)
    for i, y in enumerate(a["ax"]):
        for s in (-1, 1):
            Q = T_(s * (a["w"] / 2 - a["tw"] / 2 - 0.035), y, a["rw"]) @ R_("z", steer * i) @ R_("x", -roll) @ (np.eye(4) if s > 0 else R_("z", 180))
            X.add(w, M @ Q)
    if k == "coupe":
        if "sm" not in _V:
            _V["sm"] = side_mirror()
        for s in (-1, 1):
            X.add(_V["sm"], M @ R_("x", squat) @ T_(s * 1.045, 0.72, 0.93) @ S_(s, 1, 1))
    if sign == "taxi":
        if "tx" not in _V:
            g = Geo()
            for s in (-1, 1):
                quad(g, (-0.30, s * 0.07, 0), (1, 0, 0) if s < 0 else (1, 0, 0), (0, 0, 1), 0.60, 0.17, TAXIB, tx.full("taxi"))
            g.box((0, 0, 0.085), (0.58, 0.12, 0.165), LENSO)
            _V["tx"] = g.done()
        X.add(_V["tx"], M @ T_(0, -0.2, a["g"][6] + 0.05))
    return X


LENSO = lum("ffb52a", 0.5)


def paints(c, ref=0.40):
    """Краска для машин потока: пара обычная и с арками."""
    q = [cmix(c, "ffffff", 0.34), c, cmix(c, "0c1440", 0.66), "0a1030", "ffffff", cmix(c, "6f9bff", 0.4)]
    return mat2(*q, hard=0, line=0.5, hiw=0.0, ref=ref), mat2(*q, hard=0, line=0.5, hiw=0.0, tex=1, cut=2, ref=ref)
