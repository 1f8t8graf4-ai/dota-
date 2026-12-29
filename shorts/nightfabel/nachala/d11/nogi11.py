"""Ноги людям слоя d11: штанина со стрелкой и складками, ботинок с подошвой и шнурками. Метры, человек лицом в −y."""
from forma import *

TUFM = mat2("4a3438", "281a20", "0e080d", "050306", "f0c8a8", "4c3848", hard=0, hiw=0.9, line=0.40)
PODM = mat2("6c5248", "44302c", "1c1214", "0a0608", "c8a890", "54404c", hard=0, hiw=0.2, line=0.35)
NOSOK = mat2("2c3048", "1c2034", "0c0e1c", "05060c", "8c94c0", "2c3458", hard=0, hiw=0.1, line=0.2)


def put_(P, n=14):
    """Плавный путь ноги: через точки, у колена круче."""
    from scipy.interpolate import PchipInterpolator

    P = np.asarray(P, "f8")
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    return PchipInterpolator(s, P)(np.linspace(0, s[-1], (len(P) - 1) * n + 1))


def shtanina(g, P, m, r=(0.098, 0.070, 0.062, 0.066), k=36, seed=0, M=None, up=(0, -1, 0.25), cap=False):
    """P — таз … колено … щиколотка; r — радиус у таза, колена, икры и низа. up — куда смотрит стрелка."""
    C_ = put_(P)
    n = len(C_)
    q = rnd(40 + seed)
    f1, f2, f3 = q.uniform(0, 6, 3)
    d = np.gradient(C_, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    # где колено: самый крутой поворот
    b = np.linalg.norm(np.gradient(d, axis=0), axis=1)
    ik = int(np.argmax(b[3:-3])) + 3 if b.max() > 0.01 else n // 2
    uk = ik / (n - 1)
    U_ = np.zeros((n, 3))
    u0 = np.asarray(up, "f8")
    for i in range(n):  # рамка без скрутки
        u0 = u0 - d[i] * (u0 @ d[i])
        u0 = u0 / np.linalg.norm(u0)
        U_[i] = u0
    S = np.cross(d, U_)

    def f(u, v):
        i = np.clip((u * (n - 1)).round().astype(int), 0, n - 1)
        a = 2 * pi * v
        R = np.interp(u, [0, uk, uk + (1 - uk) * 0.45, 1], r)
        crease = 0.006 * np.exp(-((np.minimum(a, 2 * pi - a) / 0.11) ** 2)) * np.clip(1.3 - 2.2 * np.abs(u - uk * 0.6), 0.25, 1)
        z1 = 0.0045 * np.sin(u * 70 + 2.6 * np.cos(a + f1) + f1) * np.exp(-(((u - uk) / 0.11) ** 2)) * np.clip(0.4 - np.cos(a), 0, 1.2)
        z2 = 0.0040 * np.sin(u * 52 + 3.0 * np.cos(a + f2) + f2) * np.exp(-(((u - 0.06) / 0.14) ** 2))
        z3 = 0.0050 * np.sin(u * 60 + 2.2 * np.cos(a - f3)) * np.exp(-(((u - 0.96) / 0.07) ** 2))
        R = R + crease + z1 + z2 + z3
        p = C_[i] + U_[i] * (np.cos(a) * R)[..., None] + S[i] * (np.sin(a) * R * 1.04)[..., None]
        return p[..., 0], p[..., 1], p[..., 2]

    grid(g, f, n - 1, k, m, None, M, cv=True, flip=True)
    if cap:
        g.add(*_blin(C_[-1], d[-1], U_[-1], r[-1] * 0.97), NOSOK, None, None, M)


def _blin(c, d, u, r, n=20):
    s = np.cross(d, u)
    a = np.arange(n) / n * 2 * pi
    V = np.vstack([c, c + r * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * s)])
    T = np.stack([np.zeros(n, int), 1 + np.arange(n), 1 + (np.arange(n) + 1) % n], 1)
    return V, T


def tufla(g, M, m=TUFM, pod=PODM, l=0.285, shnur=None, krug=False):
    """Ботинок: ноль — под щиколоткой на полу, носок в −y."""
    # вдоль: s = 0 пятка, 1 носок
    S_y = lambda s: 0.075 - l * s
    W_ = lambda s: np.interp(s, [0, 0.06, 0.25, 0.45, 0.68, 0.86, 0.96, 1], [0.004, 0.027, 0.032, 0.034, 0.044, 0.038, 0.022, 0.004])
    if krug:  # крупный план: носок и пятка круглые, без углов
        from scipy.interpolate import PchipInterpolator as Pc
        w0 = Pc([0, 0.25, 0.45, 0.70, 0.86, 1], [0.031, 0.0325, 0.034, 0.0440, 0.0425, 0.036])
        W_ = lambda s: w0(s) * np.sqrt(np.clip(1 - (np.maximum(np.asarray(s) - 0.80, 0) / 0.2005) ** 2, 0, 1)) * np.sqrt(np.clip(1 - (np.maximum(0.12 - np.asarray(s), 0) / 0.1205) ** 2, 0, 1))
    H_ = lambda s: np.interp(s, [0, 0.05, 0.22, 0.40, 0.55, 0.72, 0.90, 1], [0.060, 0.092, 0.096, 0.080, 0.060, 0.046, 0.036, 0.020])
    sm = lambda F, s: (F(np.clip(s - 0.03, 0, 1)) + 2 * F(s) + F(np.clip(s + 0.03, 0, 1))) / 4

    def verh(u, v):
        a = pi * v
        e = lambda x, p: np.sign(x) * np.abs(x) ** p
        x = sm(W_, u) * e(np.cos(a), 0.62)
        z = 0.020 + (sm(H_, u) - 0.020) * np.abs(np.sin(a)) ** 0.62
        z = z + 0.004 * np.exp(-(((u - 0.70) / 0.02) ** 2)) * np.sin(a) - 0.0025 * np.exp(-(((u - 0.735) / 0.012) ** 2)) * np.sin(a)
        return x, S_y(u), z

    grid(g, verh, 46, 22, m, None, M, flip=True)
    n = 64 if krug else 30
    s = 0.5 - 0.5 * np.cos(np.linspace(0, pi, n)) if krug else np.linspace(0, 1, n)
    R = np.stack([(sm(W_, s) + 0.005), S_y(s) * 1.012], 1)
    P = np.vstack([R, (R * [-1, 1])[::-1]]) * [1, -1]
    g.prism([tuple(p) for p in P], 0.006, 0.024, pod, (np.eye(4) if M is None else M) @ R_("x", 90))  # подошва лежит: контур в x–y, толщина по z
    g.box((0, 0.048, 0.010), (0.062, 0.062, 0.020), pod, M, ch=0.003)
    c = shnur or mat2("c8b0a0", "8c7468", "3c2c34", "100a10", "ffffff", "9c8088", hard=0, line=0.2)
    for i in range(4):  # шнурки
        u = 0.44 + 0.055 * i
        y, z = S_y(u), float(sm(H_, np.array(u))) + 0.001
        g.tube([(-0.017, y, z - 0.005), (0, y - 0.002, z + 0.0015), (0.017, y, z - 0.005)], 0.0024, c, 6, M)


def sidit(g, m, tuf=TUFM, x=0.10, z=0.585, kn=(0.128, -0.47, 0.605), st=(0.125, -0.50), y0=-0.02, tap=0.0, sm=0.03):
    """Ноги сидящего: таз на высоте z, колени kn, ступни st. tap — на сколько градусов поднят носок правой (для нас левой) ноги."""
    for i, s in enumerate((-1, 1)):
        fx, fy = s * st[0] + (0.02 if s > 0 else 0), st[1] - (sm if s > 0 else 0)
        K = np.array([s * kn[0], kn[1], kn[2]])
        A = np.array([fx, fy + 0.02, 0.105])
        shtanina(g, [(s * 0.085, y0, z), (s * (0.085 + kn[0]) / 2, (y0 + kn[1]) / 2, (z + kn[2]) / 2 + 0.012), (K[0], K[1] + 0.03, K[2] - 0.002), (K[0], K[1] - 0.030, K[2] - 0.085), tuple((K + A) / 2 + [0, 0.012, 0]), tuple(A)], m, seed=i)
        a = tap if s < 0 else 0.0
        M = T_(fx, fy + 0.03, 0) @ R_("z", s * 9) @ T_(0, 0.075, 0) @ R_("x", -a) @ T_(0, -0.075, 0)
        g.lathe([(0.036, 0.06), (0.034, 0.16)], NOSOK, T_(fx, fy + 0.022, 0), 18)
        tufla(g, M, tuf)
