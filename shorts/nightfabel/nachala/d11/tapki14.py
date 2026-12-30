"""Детские домашние тапки-зайцы (30.12): открытая пятка, подошва, стелька, меховой край, уши, мордочка. Ноль под щиколоткой, носок в −y — как у прежнего тапка из f15."""
from obsch14 import *
from forma import grid, rbox

_M = {}
PLUSH = mat2("f4f0ec", "c8bccc", "6c6484", "2c2840", "ffffff", "b0a4bc", hard=0, hiw=0.05, line=0.5)
UHO = mat2("ffb0b8", "d87c94", "8c4468", "4c2440", "ffe0e4", "b86c84", hard=0, hiw=0.05, line=0.3)
STEL = mat2("8cb4e8", "5c80bc", "2c4070", "141e3c", "d0e4ff", "5070a8", hard=0, hiw=0.05, line=0.4)
PODO = mat2("e8a868", "b87448", "6c3c34", "341c20", "ffe0b0", "9c5c40", hard=0, hiw=0.2, line=0.5)
GLAZ = mat2("302838", "1c1824", "0c0a14", "040408", "ffffff", "2c2438", hard=0, hiw=1.0, line=0.2)
MEH = mat2("ffffff", "dcd0e0", "8078a0", "3c3454", "ffffff", "c4b8d0", hard=0, hiw=0.0, line=0.35)
L0, L1, SH = 0.045, -0.165, 0.043  # пятка, носок, полуширина


def _w(s):
    """Полуширина подошвы вдоль стопы: s = 0 пятка, 1 носок."""
    return SH * np.interp(s, [0, 0.05, 0.18, 0.40, 0.62, 0.82, 0.94, 1.0], [0.20, 0.62, 0.86, 0.80, 0.98, 1.0, 0.72, 0.22])


def tapok(sd=1):
    """sd — какая нога: уши чуть разные."""
    if sd in _M:
        return _M[sd]
    g = Geo()
    y_ = lambda s: L0 + (L1 - L0) * s
    # подошва и стелька
    ss_ = np.linspace(0, 1, 30)
    kr = [(_w(s) * 1.06, y_(s)) for s in ss_] + [(-_w(s) * 1.06, y_(s)) for s in ss_[::-1]]
    P = np.array(kr + kr[:1])
    q = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    q /= q[-1]
    px, py = (lambda u: np.interp(u, q, P[:, 0])), (lambda u: np.interp(u, q, P[:, 1]))
    for fl in (False, True):
        grid(g, lambda u, v: (px(u) * (1 - 0.03 * np.cos(2 * pi * v)), py(u), 0.001 + 0.016 * v), 90, 4, PODO, cu=True, flip=fl)
    n = len(ss_)
    for z, m in ((0.017, STEL),):
        for i in range(n - 1):
            a, b = ss_[i], ss_[i + 1]
            g.face([(-_w(a) * 1.04, y_(a), z), (_w(a) * 1.04, y_(a), z), (_w(b) * 1.04, y_(b), z), (-_w(b) * 1.04, y_(b), z)][::-1], m)
    # верх: купол от середины до носка
    s0 = 0.42

    def verh(u, v, d=0.0):
        s = s0 + (1 - s0) * v
        a = pi * u
        h = 0.052 * np.interp(v, [0, 0.35, 0.7, 0.9, 1.0], [1.0, 0.98, 0.78, 0.48, 0.10]) + d
        w = _w(s) * 1.10 + d
        zagib = 0.016 * (1 - v) ** 3 * np.sin(a)  # край выреза чуть подаётся к пятке по бокам
        return w * np.cos(a), y_(s) + 0.012 * np.cos(a) ** 2 * (1 - v) - zagib * 0.3, 0.014 + h * np.sin(a) ** 0.72

    grid(g, verh, 40, 24, PLUSH), grid(g, lambda u, v: verh(u, v, -0.003), 40, 24, STEL, flip=True)
    # меховой валик по вырезу
    R = [tuple(float(np.asarray(k)) for k in verh(u, 0.0)) for u in np.linspace(0.0, 1.0, 26)]
    g.tube(R, 0.0085, MEH, 12)
    for i, u in enumerate(np.linspace(0.02, 0.98, 30)):
        p = np.array([float(np.asarray(k)) for k in verh(u, 0.0)]) + np.array([0, 0.003 * (-1) ** i, 0.002])
        g.lathe([(0, -0.0075), (0.0075, 0), (0, 0.0075)], MEH, T_(*p), 8, 60)
    # мордочка
    tch = lambda u, v, d=0.0: np.array([float(np.asarray(k)) for k in verh(u, v, d)])
    for s in (-1, 1):
        p = tch(0.5 + s * 0.155, 0.62, 0.0005)
        g.lathe([(0.0056 * sin(a), 0.0056 * -cos(a)) for a in np.linspace(0, pi, 10)], GLAZ, T_(*p), 18, 60)
        c_ = tch(0.5 + s * 0.09, 0.80, 0.001)  # щёчки
        g.lathe([(0.0095 * sin(a), 0.0095 * -cos(a)) for a in np.linspace(0, pi, 12)], MEH, T_(*c_) @ np.diag([1.1, 0.8, 0.8, 1]), 20, 60)
    p = tch(0.5, 0.72, 0.004)
    g.lathe([(0.0062 * sin(a), 0.0062 * -cos(a)) for a in np.linspace(0, pi, 10)], UHO, T_(*p) @ np.diag([1.25, 1, 0.85, 1]), 18, 60)
    # уши лежат назад и в стороны
    for s in (-1, 1):
        O = tch(0.5 + s * 0.13, 0.22, 0.002)
        zg = 1.0 if s == sd else 0.4  # одно ухо согнуто сильнее
        M = T_(*O) @ R_("z", -s * 26) @ R_("x", 28)
        for m, k, d, fl in ((PLUSH, 1.0, 0.0, False), (PLUSH, 1.0, -0.005, True), (UHO, 0.62, 0.0012, False)):
            def U_(u, v, k=k, d=d):
                w = 0.0165 * k * np.sin(pi * np.clip(v * (0.92 if k == 1 else 0.86) + 0.08, 0, 1)) ** 0.6
                yy = 0.086 * (v if k == 1 else 0.10 + 0.80 * v)
                x = w * (2 * u - 1)
                z = d - 0.004 * (2 * u - 1) ** 2 - zg * 0.055 * np.clip(v - 0.45, 0, 1) ** 1.5
                q_ = np.stack([x, yy, z, np.ones_like(x)], -1) @ M.T
                return q_[..., 0], q_[..., 1], q_[..., 2]
            grid(g, U_, 10, 16, m, flip=not fl)
        g.tube([tuple((M @ np.array([0.0165 * sin(pi * min(1, v * 0.92 + 0.08)) ** 0.6 * e, 0.086 * v, -0.0065 - zg * 0.055 * max(0, v - 0.45) ** 1.5, 1]))[:3]) for v, e in [(v, -1) for v in np.linspace(0.02, 1, 12)] + [(v, 1) for v in np.linspace(1, 0.02, 12)]], 0.0032, MEH, 6)
    _M[sd] = g.done()
    return _M[sd]
