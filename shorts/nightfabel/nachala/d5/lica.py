"""Лица: гладкая объёмная голова, а черты, свет и тени на ней нарисованы.

Голова смотрит в −y, ноль — между глаз, метры. Рисунок лица — вид спереди в миллиметрах: x вправо, y вниз, (0, 0) между глаз.
Лист делится на две полосы (глаза и рот), поэтому взгляд, веки, брови и рот меняются отдельно.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "..", "d3"), os.path.join(HERE, "..", "d4"), HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
from lib import *
from man import nrm

FACE = mat2("ffffff", "ffffff", "ffffff", "43182c", "ffffff", "ffffff", emit=1, tex=1, line=0.62, hiw=0)
HAIRC = mat2("ffffff", "ffffff", "ffffff", "2c1420", "ffffff", "ffffff", emit=1, tex=1, line=0.5, hiw=0, cut=1)
EARM = mat2("ffffff", "ffffff", "ffffff", "43182c", "ffffff", "ffffff", emit=1, tex=1, line=0.6, hiw=0)
SPLIT = 17.0  # где шов между полосой глаз и полосой рта
FW, FT, FB = 92.0, 136.0, 112.0  # полуширина листа, верх, низ
KF = 5.4  # точек на миллиметр


def ss(x, a, b):
    q = np.clip((np.asarray(x, "f8") - a) / (b - a), 0, 1)
    return q * q * (3 - 2 * q)


# ------------------------------------------------------------ форма
#       y,   w,   перёд, зад, квадратность
RINGS = np.array([
    (-123.0, 1.0, -8.0, 12.0, 2.0), (-121.0, 17.0, 10.0, 31.0, 2.0), (-115.0, 31.0, 32.0, 51.0, 2.0), (-104.0, 45.0, 50.0, 69.0, 2.1),
    (-90.0, 55.5, 63.0, 81.0, 2.2), (-72.0, 63.5, 72.0, 91.0, 2.3), (-50.0, 69.0, 77.5, 96.0, 2.35), (-25.0, 72.0, 79.0, 98.0, 2.35),
    (0.0, 72.5, 77.0, 98.0, 2.35), (20.0, 71.5, 78.0, 95.0, 2.4), (38.0, 70.0, 80.0, 90.0, 2.45), (54.0, 67.5, 81.0, 82.0, 2.5),
    (68.0, 63.5, 80.5, 66.0, 2.6), (80.0, 57.0, 79.5, 44.0, 2.6), (90.0, 47.5, 77.0, 18.0, 2.5), (97.0, 34.0, 71.0, -14.0, 2.35), (100.5, 19.0, 63.0, -34.0, 2.1)])
NU, NV = 129, 112
_G = {}


def nose(x, v, k=1.0):
    H_ = np.interp(v, [-20, -10, 0, 12, 24, 32, 36, 39.5, 41.5, 44], [0, 3.0, 5.0, 10.5, 16.5, 21.0, 20.5, 13.0, 5.0, 0]) * k
    W_ = np.interp(v, [-20, 0, 12, 24, 32, 37, 42], [8, 7.5, 9.5, 12.5, 17, 17.5, 15])
    q = np.clip(np.abs(x) / W_, 0, 1)
    return H_ * (1 - q**2.1) ** 1.25


def grid(o=None):
    """Точки головы: (NV, NU, 3) в миллиметрах, x вправо, y от зрителя, v вниз."""
    o = o or {}
    k = ("grid", tuple(sorted(o.items())))
    if k in _G:
        return _G[k]
    from scipy.interpolate import PchipInterpolator

    R = RINGS.copy()
    if "jaw" in o:  # ширина челюсти
        R[:, 1] *= 1 + (o["jaw"] - 1) * ss(R[:, 0], 10, 70)
    if "wide" in o:
        R[:, 1] *= o["wide"]
    s = np.r_[0, np.cumsum(np.hypot(np.diff(R[:, 0]), np.diff(R[:, 1]) * 0.8))]
    f = PchipInterpolator(s, R)
    v, w, F_, B_, p = f(np.linspace(0, s[-1], NV)).T
    t = np.linspace(-1, 1, NU)
    th = pi * np.sign(t) * np.abs(t) ** 1.6
    c, q = np.cos(th), np.sin(th)
    e = 2 / p[:, None]
    x = w[:, None] * np.sign(q) * np.abs(q) ** e
    yc, d = (B_ - F_) / 2, (B_ + F_) / 2
    y = yc[:, None] - d[:, None] * np.sign(c) * np.abs(c) ** e
    V = np.stack([x, y, np.broadcast_to(v[:, None], x.shape)], 2)
    a, z = np.abs(x), V[..., 2]
    g = np.where(c[None] > 0, 1.0, 0.0) * ss(c, 0.0, 0.35)[None]
    out_ = nose(x, z, o.get("nose", 1.0))
    out_ = out_ + 2.6 * np.exp(-(((z + 18) / 7) ** 2)) * ss(56 - a, 0, 22)  # надбровье
    out_ = out_ - 5.0 * np.exp(-(((a - 30) / 15) ** 2 + ((z - 1) / 9) ** 2))  # глазницы
    out_ = out_ + 2.6 * np.exp(-(((a - 43) / 16) ** 2 + ((z - 24) / 15) ** 2))  # скулы
    out_ = out_ + 4.0 * np.exp(-((x / 25) ** 2 + ((z - 53) / 14) ** 2))  # губы
    out_ = out_ - 2.2 * np.exp(-((x / 18) ** 2 + ((z - 68) / 6) ** 2))
    out_ = out_ + 4.6 * np.exp(-((x / 21) ** 2 + ((z - 87) / 9) ** 2))  # подбородок
    if o.get("puff"):  # надутые щёки
        q = np.exp(-(((a - 40) / 17) ** 2 + ((z - 50) / 17) ** 2))
        out_ = out_ + 10.0 * o["puff"] * q
        V[..., 0] *= 1 + 0.11 * o["puff"] * np.exp(-(((z - 50) / 20) ** 2))
    V[..., 1] -= out_ * g
    _G[k] = V
    return V


def cells(nu, nv):
    i, j = np.meshgrid(np.arange(nv - 1), np.arange(nu - 1), indexing="ij")
    a = (i * nu + j).ravel()
    return np.concatenate([np.stack([a, a + 1, a + nu + 1], 1), np.stack([a, a + nu + 1, a + nu], 1)])


def mm(V):
    """Миллиметры рисунка → метры сцены."""
    return np.stack([V[..., 0], V[..., 1], -V[..., 2]], -1) * 0.001


def jawed(V, j):
    """Челюсть вниз на j миллиметров."""
    if not j:
        return V
    V = V.copy()
    z, y = V[..., 2], V[..., 1]
    k = ss(z, 50, 66) * ss(-y, -40, 30)
    V[..., 2] += j * k
    V[..., 1] += 0.30 * j * k
    V[..., 0] *= 1 - 0.0022 * j * k
    return V


def head(tx, who, eyes, mouth, jaw=0.0, shape=None):
    """Собрать голову: кто, какие глаза, какой рот, насколько опущена челюсть."""
    k = ("head", who, eyes, mouth, round(jaw * 4) / 4, tuple(sorted(shape.items())) if shape else 0)
    if k in _G:
        return _G[k]
    shape = dict(WHO[who].get("shape", {}), **(shape or {}))
    V0 = grid(shape)
    V = jawed(V0, k[4])
    P = mm(V).reshape(-1, 3)
    T = cells(NU, NV)
    N = nrm(P, T)
    g = Geo()
    x, v, y = V0[..., 0].ravel(), V0[..., 2].ravel(), V0[..., 1].ravel()
    top = v[T].mean(1) < SPLIT
    front = y[T].mean(1) < 30
    under = (v[T].mean(1) > 40) & (N[T].mean(1)[:, 2] < -0.55) & (y[T].mean(1) > -58)
    for sel, name, v0 in ((top, f"{who}:{eyes}", -FT), (~top & ~under, f"{who}:{mouth}", SPLIT - 2)):
        X0, Y0, K, w, h = tx.r[name]
        U = np.stack([X0 + (np.clip(x, -FW + 1, FW - 1) + FW) * K, Y0 + np.clip(v - v0, 0.5, h - 0.5) * K], 1)
        g.add(P, T[sel], FACE, N, U)
    if under.any():
        g.add(P, T[under], WHO[who]["under"], N)
    h = WHO[who].get("hair")
    if h:
        hair(g, tx, who, shape, h)
    ears(g, tx, who, shape, eyes[-1] if eyes[-1] in "12" else "")
    _G[k] = g.done()
    return _G[k]


# ------------------------------------------------------------ волосы: та же голова, но толще; край вырезан рисунком
HB = 34.0  # низ листа волос


def hair(g, tx, who, shape, h):
    V0 = grid(shape)
    P0 = mm(V0).reshape(-1, 3)
    T = cells(NU, NV)
    N = nrm(P0, T).reshape(NV, NU, 3)
    x, y, v = V0[..., 0], V0[..., 1], V0[..., 2]
    th = h["thick"](x, y, v)
    n = np.stack([N[..., 0], N[..., 1], -N[..., 2]], -1)
    c = np.array([0.0, 8.0, -30.0])  # наружу от середины черепа
    n = n * np.sign(np.sum(n * (V0 - c), -1, keepdims=True))
    V = V0 + n * th[..., None]
    P = mm(V).reshape(-1, 3)
    keep = v.reshape(-1)[T].mean(1) < HB + 14
    front = y.reshape(-1)[T].mean(1) < 36
    X0, Y0, K, w, hh = tx.r[f"{who}:hair"]
    vx, vv = V[..., 0].ravel(), V[..., 2].ravel()
    U = np.stack([X0 + np.clip((vx + 100) * K, 1, w * K - 1), Y0 + np.clip((vv + 158) * K, 1, hh * K - 1)], 1)
    NN = nrm(P, T)
    g.o = 2
    g.add(P, T[keep & front], HAIRC, NN, U)
    g.add(P, T[keep & ~front], h["back"], NN)
    g.o = 1


def ears(g, tx, who, shape, sfx=""):
    """Уши: сплюснутые шары, рисунок в своих осях."""
    a, b = np.meshgrid(np.linspace(0, 2 * pi, 29), np.linspace(0, pi, 15))
    S = np.stack([np.sin(b) * np.cos(a), np.cos(b), np.sin(b) * np.sin(a)], -1).reshape(-1, 3)
    T = cells(29, 15)
    wd = shape.get("wide", 1.0) if shape else 1.0
    for s in (-1, 1):
        ang = rad_(42)
        ax, az = np.array([s * sin(ang), cos(ang), 0]), np.array([s * cos(ang), -sin(ang), 0])  # вдоль уха наружу и лицом вперёд
        c = np.array([s * 72.5 * wd, 11.0, 13.0]) + ax * 9.0
        q = S * [16.5, 30.0, 6.5]
        q[:, 0] *= 1 - 0.20 * ss(q[:, 1], 0, 30)  # мочка у́же
        V = c + q[:, :1] * ax + q[:, 1:2] * [0, 0, 1.0] + q[:, 2:3] * az
        P = mm(V)
        X0, Y0, K, w, h = tx.r[f"{who}:ear{'L' if s < 0 else 'R'}{sfx}"]
        U = np.stack([X0 + (q[:, 0] + 18) * K, Y0 + (q[:, 1] + 32) * K], 1)
        g.o = 3
        g.add(P, T, EARM, nrm(P, T), U)
    g.o = 1


# ------------------------------------------------------------ рисунок
def taper(P, w, n=36, tip=0.0):
    """Мазок по гладкой линии P; w(u) — толщина вдоль."""
    m = skia.PathMeasure(kit.curve(P), False)
    L = m.getLength()
    A, B = [], []
    for i in range(n + 1):
        u = i / n
        p, d = m.getPosTan(L * u)
        k = w(u) / 2 if callable(w) else np.interp(u, np.linspace(0, 1, len(w)), w) / 2
        A.append((p.x() - d.y() * k, p.y() + d.x() * k))
        B.append((p.x() + d.y() * k, p.y() - d.x() * k))
    return poly(A + B[::-1])


def stroke(c, P, w, col, a=1.0):
    c.drawPath(taper(P, w), pt(col, a))


class Clip:
    def __init__(s, c, p):
        s.c, s.p = c, p

    def __enter__(s):
        s.c.save()
        s.c.clipPath(s.p, doAntiAlias=True)

    def __exit__(s, *a):
        s.c.restore()


NIGHT = dict(
    base=["fbd9a6", "f1be8b", "dd9d78", "bd7868"], shade="8e4a5c", shade2="65304c", half="c47c69", line="4e1c34", deep="321022",
    low="a4627a", hi="ffedc8", rim="ff4a42", lipu="a3525a", lipd="cc8270", brow="5c3236", browl="85503f", white="f6ebe0", whites="cbb7c2",
    iris=("1b2a40", "3e617f", "82a8b2"), cheek="d9685c", wet=True)


def skin(c, p, o):
    """Свет и тени лица без черт."""
    c.drawRect(skia.Rect.MakeLTRB(-FW, -FT, FW, FB), pt(sh=lin(-74, 0, 74, 0, p["base"], [0, 0.36, 0.66, 1])))
    c.drawRect(skia.Rect.MakeLTRB(-FW, 20, FW, FB), pt(sh=lin(0, 22, 0, 104, [C(p["low"], 0.0), C(p["low"], 0.55)])))
    # боковая плоскость справа — одна тень с чётким краем
    c.drawPath(kit.curve([(38, -140), (43, -92), (45, -62), (45, -36), (52, -16), (58, 2), (56, 16), (47, 30), (40, 44), (41, 58), (43, 70), (36, 84), (20, 97), (4, 112), (120, 130), (120, -140)], True), pt(p["half"], 0.55))
    side = kit.curve([(47, -140), (50, -92), (51, -62), (50, -38), (56, -18), (62, 1), (60, 17), (51, 32), (45, 45), (46, 58), (48, 70), (41, 84), (26, 98), (10, 112), (120, 130), (120, -140)], True)
    c.drawPath(side, pt(p["shade"], 0.88))
    with Clip(c, side):
        c.drawRect(skia.Rect.MakeLTRB(40, -FT, FW, FB), pt(sh=lin(52, 0, 76, 0, [C(p["shade2"], 0.0), C(p["shade2"], 0.75)])))
    # низ челюсти слева: мягкий поворот формы
    c.drawPath(kit.curve([(-76, 40), (-66, 56), (-58, 71), (-44, 84), (-24, 93), (0, 97), (24, 97), (40, 120), (-80, 120)], True), pt(p["half"], 0.60))
    c.drawPath(kit.curve([(-70, 30), (-58, 38), (-44, 46), (-38, 60), (-44, 74), (-54, 74), (-64, 58)], True), pt(p["half"], 0.34))
    # свет слева: скула, лоб
    c.drawPath(kit.curve([(-70, -8), (-60, 8), (-44, 21), (-30, 25), (-38, 32), (-56, 30), (-69, 16)], True), pt(p["hi"], 0.50))
    c.drawPath(ell(-41, 34, 17, 10), pt(p["cheek"], 0.20, blur=5))
    # контровой свет: слева тёплый, справа красный
    k0, k1 = p.get("rimk", (1.0, 1.0))  # у широкой головы кромка дальше от середины
    kx = lambda P: [(x * (k0 + (k1 - k0) * float(ss(y, 0, 55))) if abs(x) < 89 else x, y) for x, y in P] if (k0, k1) != (1.0, 1.0) else P
    c.drawPath(kit.curve(kx([(-73.6, -30), (-71.2, 0), (-70.5, 24), (-68.0, 46), (-61.5, 66), (-65, 70), (-90, 60), (-90, -30)]), True), pt(p.get("riml", "fff0c4"), 0.85))
    if p.get("rim"):
        c.drawPath(kit.curve(kx([(67.5, -18), (66.5, 6), (65.5, 28), (62.5, 50), (56, 70), (45, 86), (50, 92), (92, 70), (92, -20)]), True), pt(sh=lin(62, 0, 72.5, 0, [C(p["rim"], 0.0), C(p["rim"], 0.62)])))
        c.drawPath(kit.curve(kx([(72.4, -18), (71.6, 6), (70.4, 28), (67.4, 50), (61, 70), (50.5, 87), (54, 94), (92, 70), (92, -20)]), True), pt(cmix(p["rim"], "ffb08a", 0.25), 0.95))


def nosed(c, p, o):
    """Нос: плоскость в тени, спинка, ноздри."""
    c.drawPath(kit.curve([(4, -17), (6, -6), (6.5, 6), (9.5, 18), (16, 28), (17.5, 34), (13.5, 38.5), (6, 38), (1, 39.5), (2.5, 33), (3.5, 24), (1.5, 10), (0.5, -4)], True), pt(p["shade"], 0.78 * p.get("nosea", 1.0)))
    c.drawPath(kit.curve([(-14.5, 33), (-11, 37), (-6, 37), (0, 40.6), (6, 38), (12, 38.4), (16.5, 34.5), (15.5, 40), (8, 42), (0, 43.5), (-8, 41.5), (-14, 39)], True), pt(p["shade2"], 0.80))
    stroke(c, [(-9.5, 38.2), (-6.2, 36.6), (-3.4, 38.0)], [0.6, 2.4, 0.6], p["deep"], 0.9)
    stroke(c, [(9.5, 38.4), (6.4, 36.8), (3.6, 38.0)], [0.6, 2.4, 0.6], p["deep"], 0.9)
    stroke(c, [(-13.6, 29.5), (-14.6, 34.0), (-12.2, 37.4)], [0.3, 1.0, 0.4], p["line"], 0.55)
    stroke(c, [(-2.6, 4), (-2.4, 14), (-3.6, 25)], [0.6, 3.0, 4.6, 2.0], p["hi"], 0.85)
    c.drawPath(ell(-4.0, 30.5, 2.6, 2.1), pt("ffffff", 0.75))
    stroke(c, [(9, -16), (6.4, -7), (7, 5)], [0.3, 1.1, 0.3], p["line"], 0.6)


def eye(c, p, s, e):
    """Глаз: s — сторона (−1 слева на картинке), e — открытие, взгляд, брови."""
    op = e["open"] * (1.0 if s < 0 else e.get("wink", 0.94))
    lx, ly = e.get("look", (0, 0))
    dark = s > 0
    c.save()
    c.translate(s * 30.5, 0)
    c.scale(s * p.get("eyek", 1.0), p.get("eyek", 1.0))  # внешний угол теперь справа
    y0 = 1.0
    # глазница: тень от брови, одна, с чётким краем
    c.drawPath(kit.curve([(-19, -13), (-6, -15.5), (10, -14.5), (21, -8), (22, 0), (17, 5), (4, 9.6), (-9, 8.4), (-16.5, 4.6), (-19.5, -3)], True), pt(p["shade"], 0.46 if not dark else 0.62))
    up = lambda k: [(-14.0, y0 + 3.0), (-9.5, y0 - 1.6 * k), (-2, y0 - 4.7 * k), (6, y0 - 4.7 * k), (11.5, y0 - 2.0 * k), (14.6, y0 + 1.8)]
    lo = [(14.6, y0 + 1.8), (9, y0 + 4.6), (0, y0 + 5.6), (-8, y0 + 4.9), (-14.0, y0 + 3.0)]
    kk = mix(-0.72, 1.0, op)  # закрытое веко ложится на нижнее
    U_ = up(kk)
    if op > 0.06:
        E = kit.curve(U_ + lo[1:-1], True)
        c.drawPath(E, pt(p["white"] if not dark else p["whites"]))
        with Clip(c, E):
            ix, iy = lx * s, y0 - 0.2 + ly
            r = 6.5
            c.drawPath(ell(ix, iy, r + 0.9), pt(p["iris"][0]))
            c.drawPath(ell(ix, iy, r - 0.5), pt(p["iris"][1]))
            c.drawPath(kit.curve([(ix - 5, iy + 1), (ix - 3, iy + 5), (ix + 3, iy + 5), (ix + 5, iy + 1), (ix, iy + 2.6)], True), pt(p["iris"][2], 0.85))
            c.drawPath(ell(ix, iy, 3.0), pt("0b0e1c"))
            c.drawPath(kit.curve([(a, b + 0.0) for a, b in U_] + [(a, b + 3.4) for a, b in U_[::-1]], True), pt("4a2440", 0.62))  # тень века на белке
            c.drawPath(ell(ix - 2.2 * s, iy - 1.7, 1.45), pt("ffffff", 0.95))
            c.drawPath(ell(ix + 2.3 * s, iy + 2.5, 0.65), pt("ffffff", 0.6))
            c.drawPath(ell(-13.2, y0 + 2.9, 2.0, 1.4), pt("d9756a", 0.9))
    # веко: тяжёлое, с кромкой
    lidtop = [(-15.0, y0 - 1.6), (-9, y0 - 6.0), (0, y0 - 8.9), (8, y0 - 8.4), (14.6, y0 - 4.2), (17.6, y0 + 1.2)]
    c.drawPath(kit.curve(lidtop + U_[::-1], True), pt(p["half"] if not dark else p["shade"], 0.92))
    c.drawPath(taper(lidtop, [0.3, 1.0, 1.3, 1.1, 0.4]), pt(p["line"], 0.72))
    c.drawPath(taper(U_ + [(16.4, y0 + 2.6)], [0.9, 2.2, 2.9, 3.0, 2.6, 0.5]), pt("2c1220"))
    c.drawPath(taper(lo[::-1], [0.4, 0.9, 1.1, 1.3, 0.8]), pt(p["line"], 0.62))
    # мешок под глазом
    bag = p.get("bag", 1.0)
    stroke(c, [(-11, y0 + 9.4), (-2, y0 + 12.6), (9, y0 + 11.0), (15, y0 + 7.2)], [0.2, 1.1, 1.0, 0.2], p["line"], 0.50 * bag)
    for i in range(p.get("lash", 0)):  # ресницы
        x = 9.5 + i * 3.4
        y = np.interp(x, [a for a, _ in U_], [b for _, b in U_])
        stroke(c, [(x, y), (x + 3.4 + i * 0.7, y - 2.6 - 0.4 * i), (x + 7.0 + i * 0.9, y - 6.6 + 1.0 * i)], [2.1, 1.4, 0.2], "2c1220")
    c.drawPath(kit.curve([(-12, y0 + 7.6), (0, y0 + 9.0), (12, y0 + 6.6), (8, y0 + 10.8), (-2, y0 + 12.4), (-9, y0 + 10.6)], True), pt(p["hi"] if not dark else p["half"], 0.42 * bag))
    for a, b in () if bag < 0.5 else (((18.5, y0 + 4), (24, y0 + 7)), ((19.4, y0 + 0.6), (25.4, y0 + 0.6))):
        stroke(c, [a, b], [0.3, 0.9, 0.2], p["line"], 0.45)
    # бровь: клин
    bi, bm, bo = e["brow"] if s < 0 else e.get("browR", e["brow"])
    B = [(-19.5, bi), (-8, bi * 0.42 + bm * 0.58 - 0.8), (7, bm - 1.0), (18, bo - 2.0), (25, bo + 3)]
    q = taper(B, [z * p.get("browk", 1.0) for z in (4.6, 7.4, 8.6, 8.2, 7.2, 6.0, 4.6, 0.8)])
    c.drawPath(q, pt(p["brow"]))
    with Clip(c, q):
        c.drawPath(taper([(a, b - 2.6) for a, b in B], [1.6, 2.0, 1.8, 1.2, 0.4]), pt(p["browl"], 0.85))
        for i in range(4):
            x = -16 + i * 9.0
            y = np.interp(x, [b[0] for b in B], [b[1] for b in B])
            stroke(c, [(x - 1.5, y + 3.0), (x + 5.0, y - 1.6)], [0.2, 0.9, 0.2], p["deep"], 0.28)
    c.restore()


def eyesart(p, e):
    """Полоса глаз."""

    def f(c):
        c.translate(FW, FT)
        skin(c, p, e)
        if p.get("crown"):
            p["crown"](c, p)
        if e.get("cast"):
            e["cast"](c, p)
        # складки лба
        k = e.get("fur", 0.6)
        for y, w in ((-44, 25), (-37, 20)):
            stroke(c, [(-w - 6, y + 1.5), (-w * 0.4, y - 1.2 + (e["brow"][0] + 21) * 0.10), (w * 0.5, y - 1.0), (w + 4, y + 1.8)], [0.2, 1.1, 1.0, 0.2], p["line"], 0.42 * k)
        for s in (-1, 1):
            stroke(c, [(s * 5.2, -14), (s * 6.2, -21), (s * 4.6, -28)], [0.2, 1.4, 0.3], p["line"], 0.65 * k)
        nosed(c, p, e)
        for s in (-1, 1):
            eye(c, p, s, e)
        if p.get("wet"):
            drops(c)

    return f


def moutha(c, p, m):
    """Рот: m — open (мм), w (полуширина), corner (уголки: + вниз), teeth, skew."""
    if m.get("wave"):  # сжатый волной рот: сейчас стошнит
        P = [(-17, 55), (-11, 51.5), (-5, 55.5), (1, 51.5), (7, 55.5), (13, 52), (18, 56)]
        c.drawPath(taper([(x, y + 2.6) for x, y in P], [1, 5, 6, 6, 6, 5, 1]), pt(p["lipd"], 0.8))
        c.drawPath(taper(P, [0.8, 2.6, 2.8, 2.6, 2.8, 2.6, 0.8]), pt(p["deep"], 0.95))
        for s in (-1, 1):
            stroke(c, [(s * 19, 33), (s * 26, 41), (s * 27, 52), (s * 23, 62)], [0.3, 1.5, 1.4, 0.2], p["line"], 0.6)
            c.drawPath(ell(s * 42, 48, 13, 11), pt(p["hi"], 0.34 if s < 0 else 0.12, blur=3))
        return
    y0, w, op, cr, sk = 53.0, m.get("w", 20.0), m["open"], m.get("corner", 1.5), m.get("skew", 0.0)
    L, R = (-w, y0 + cr + sk), (w, y0 + cr - sk)
    a = op * 0.36  # верхняя губа поднимается, нижняя опускается
    b = op - a
    UP = [L, (-w * 0.55, y0 - a * 0.80 - 0.4 + sk * 0.5), (-w * 0.16, y0 - a - 0.9), (0, y0 - a - 0.2), (w * 0.16, y0 - a - 0.9), (w * 0.55, y0 - a * 0.80 - 0.4 - sk * 0.5), R]
    DN = [R, (w * 0.60, y0 + b * 0.80 + 0.3), (w * 0.22, y0 + b + 0.5), (-w * 0.22, y0 + b + 0.5), (-w * 0.60, y0 + b * 0.80 + 0.3), L]
    tu, td = m.get("up", 3.4), m.get("dn", 5.2)
    # верхняя губа темнее, нижняя светлее
    c.drawPath(kit.curve([L] + [(-w * 0.52, UP[1][1] - tu * 0.62), (-w * 0.17, UP[2][1] - tu), (0, UP[3][1] - tu * 0.74), (w * 0.17, UP[4][1] - tu), (w * 0.52, UP[5][1] - tu * 0.62)] + [R] + UP[1:-1][::-1], True), pt(p["lipu"], p.get("lipa", 0.62)))
    c.drawPath(kit.curve([R, (w * 0.56, DN[1][1] + td * 0.62), (w * 0.20, DN[2][1] + td), (-w * 0.20, DN[3][1] + td), (-w * 0.56, DN[4][1] + td * 0.62), L] + DN[1:-1][::-1], True), pt(p["lipd"], p.get("lipa", 0.62)))
    c.drawPath(kit.curve([(-w * 0.44, DN[3][1] + td * 0.34), (0, DN[3][1] + td * 0.26), (w * 0.30, DN[2][1] + td * 0.36), (w * 0.2, DN[2][1] + td * 0.62), (-w * 0.30, DN[3][1] + td * 0.62)], True), pt("ffc7a6", 0.45))
    if op > 0.8:
        M_ = kit.curve(UP + DN[1:-1], True)
        c.drawPath(M_, pt("34101f"))
        with Clip(c, M_):
            if m.get("tongue", op > 9):
                c.drawPath(ell(-1, y0 + b + 2.5, w * 0.56, max(2.5, op * 0.30)), pt("a83f48"))
                c.drawPath(ell(-2, y0 + b + 2.0, w * 0.30, max(1.4, op * 0.14)), pt("c9605e", 0.8))
            h = min(m.get("teeth", 5.4), op * 0.62)
            T_ = kit.curve([(-w * 0.86, UP[1][1] - 2), (-w * 0.40, UP[2][1] - 3), (w * 0.40, UP[4][1] - 3), (w * 0.86, UP[5][1] - 2), (w * 0.74, UP[5][1] + h * 0.72), (w * 0.34, UP[4][1] + h), (0, UP[3][1] + h), (-w * 0.34, UP[2][1] + h), (-w * 0.74, UP[1][1] + h * 0.72)], True)
            c.drawPath(T_, pt("f3e2cd"))
            with Clip(c, T_):
                c.drawPath(kit.curve([(q[0], q[1]) for q in UP] + [(q[0], q[1] + 1.9) for q in UP[::-1]], True), pt("8a5560", 0.55))
                c.drawRect(skia.Rect.MakeLTRB(w * 0.30, 20, w, 90), pt("a87a84", 0.60))
            if m.get("low"):  # нижние зубы: оскал
                c.drawPath(kit.curve([(-w * 0.66, y0 + b * 0.62), (0, y0 + b - m["low"]), (w * 0.66, y0 + b * 0.62), (w * 0.5, y0 + b + 6), (-w * 0.5, y0 + b + 6)], True), pt("e2cdbb"))
    c.drawPath(taper(UP, [0.6, 1.5, 1.7, 1.3, 1.7, 1.5, 0.6]), pt(p["deep"], 0.95))
    if op > 0.8:
        c.drawPath(taper(DN, [0.4, 1.0, 1.1, 1.0, 0.4]), pt(p["deep"], 0.7))
    for s, q in ((-1, L), (1, R)):  # ямки в уголках
        stroke(c, [(q[0] - s * 1.0, q[1] - 0.4), (q[0] + s * 2.6, q[1] + 0.9 + 0.3 * cr)], [1.6, 1.0, 0.2], p["deep"], 0.75)
    yl = y0 + b + td
    c.drawPath(kit.curve([(-w * 0.56, yl + 1.6), (0, yl + 2.6), (w * 0.60, yl + 1.4), (w * 0.44, yl + 6.4), (0, yl + 7.6), (-w * 0.40, yl + 6.2)], True), pt(p["shade"], 0.60))
    stroke(c, [(0.5, 84.0), (-0.6, 88.0), (0.6, 92.5)], [0.3, 1.5, 0.3], p["line"], 0.45)
    # складки от носа
    n = m.get("fold", 0.7)
    stroke(c, [(-17.5, 32), (-23.5, 38), (-w - 6.5, 49), (-w - 7.5, 58 + op * 0.25)], [0.3, 1.5, 1.3, 0.2], p["line"], 0.62 * n)
    stroke(c, [(18.5, 32), (24.5, 38), (w + 6.5, 48), (w + 7.0, 57 + op * 0.25)], [0.3, 1.5, 1.3, 0.2], p["deep"], 0.60 * n)
    c.drawPath(kit.curve([(-19, 33), (-25, 39.5), (-w - 8, 50), (-w - 9, 57), (-w - 14, 47), (-28, 35)], True), pt(p["hi"], 0.30))
    if m.get("stub"):
        c.drawPath(kit.curve([(-60, 44), (-34, 52), (-w - 9, 60), (-14, 72), (0, 75), (14, 72), (w + 9, 60), (40, 50), (64, 44), (50, 92), (0, 106), (-52, 88)], True), pt(m["stub"], 0.16, blur=3))


def moutharts(p, m):
    def f(c):
        c.translate(FW, -(SPLIT - 2))
        skin(c, p, m)
        nosed(c, p, m)
        moutha(c, p, m)
        if p.get("wet"):
            drops(c)

    return f


def earart(p, side):
    """Ухо в своих осях: x наружу."""
    dark = side > 0

    def f(c):
        c.translate(18, 32)
        b = p["base"]
        c.drawRect(skia.Rect.MakeLTRB(-20, -34, 20, 34), pt(cmix(b[1], p["shade"], 0.22) if not dark else p["shade"]))
        if not dark:
            c.drawRect(skia.Rect.MakeLTRB(9.5, -34, 20, 20), pt(p["hi"], 0.75))
        elif p.get("rim"):
            c.drawRect(skia.Rect.MakeLTRB(9.0, -34, 20, 34), pt(p["rim"], 0.92))
        q = p["shade"] if not dark else p["shade2"]
        c.drawPath(kit.curve([(-14, -8), (-8, -17), (0, -20), (6, -15), (7, -4), (3, 6), (-4, 13), (-12, 12), (-16, 4)], True), pt(q, 0.80))
        c.drawPath(kit.curve([(-14, -2), (-8, -8), (-2, -7), (0, 0), (-4, 7), (-11, 9)], True), pt(p["shade2"] if not dark else p["deep"], 0.75))
        stroke(c, [(-10, -20), (0, -25), (9, -19), (11, -5), (6, 9), (-1, 17)], [0.4, 1.4, 1.6, 1.4, 0.3], p["line"], 0.65)
        stroke(c, [(-12, 14), (-5, 16), (0, 12)], [0.4, 1.2, 0.3], p["line"], 0.5)

    return f


# ------------------------------------------------------------ Вадим
def vthick(x, y, v):
    """Чёлка набок: пробор справа на картинке, объём слева."""
    top = ss(-v, 20, 85)
    left = ss(34 - x, 0, 26)
    fr_ = ss(-y, -30, 40)
    th = 4.5 + 5.0 * top + 8.5 * top * left * (0.45 + 0.55 * fr_) + 2.0 * ss(-v, -10, 30)
    part = np.exp(-(((x - 35) / 5.5) ** 2)) * ss(-v, 55, 75) * ss(-y, -40, 0)
    return th - 5.0 * part


PV = (36.0, -85.0)  # начало пробора на рисунке
# край чёлки слева направо: одна гладкая волна
FRINGE = [(-71.0, 9), (-69.0, -6), (-66.0, -20), (-59.0, -33), (-46.0, -44.5), (-28.0, -54.0), (-8.0, -62.5), (12.0, -71.0), (26.0, -78.5), PV]
RIGHT = [PV, (45, -74), (54, -60), (60.5, -44), (64.5, -26), (66.5, -10), (66.0, 3), (70.5, 9)]
LOCKS = [([(6, -70), (-14, -58), (-29, -41), (-33.5, -20)], [3.4, 3.6, 2.6, 1.5]), ([(-4, -66), (-26, -52), (-42, -36), (-47.5, -21)], [2.6, 2.8, 2.0, 1.3])]  # мокрые пряди на лбу


def edge(L, sharp=()):
    """Гладкая линия через точки, острая в sharp."""
    q = skia.Path()
    i0 = 0
    for i in sorted(sharp) + [len(L) - 1]:
        c = kit.curve(L[i0 : i + 1])
        if i0 == 0:
            q.addPath(c)
        else:
            q.addPath(c, 0, 0, skia.Path.AddPathMode.kExtend_AddPathMode)
        i0 = i
    return q


def vhair(p):
    lt, md, dk, ln = p.get("hair", ("e9bd76", "c28a49", "7c4c33", "ffe6b0"))

    def f(c):
        c.translate(100, 158)
        P = edge(FRINGE + RIGHT[1:], {len(FRINGE) - 1})
        for z in ((104, 9), (104, -170), (-104, -170), (-104, 9)):
            P.lineTo(*z)
        P.close()
        for L, w in LOCKS:  # пряди торчат из чёлки
            c.drawPath(taper(L, [x + 1.4 for x in w[:-1]] + [w[-1] + 0.9]), pt("5a3026"))
            c.drawPath(taper(L, w), pt(md))
            stroke(c, [(x - 0.5, y - 0.6) for x, y in L], [w[0] * 0.3, w[1] * 0.3, 0.6, 0.3], ln, 0.8)
        c.save()
        c.clipPath(P, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(-104, -170, 104, 40), pt(sh=lin(-84, -30, 84, -60, [lt, cmix(lt, md, 0.5), md, dk, cmix(dk, "4a2038", 0.55)], [0, 0.22, 0.52, 0.80, 1])))
        # нижняя волна чёлки темнее: одна тень с чётким краем
        c.drawPath(kit.curve([(-104, 12), (-79, -14), (-70, -36), (-56, -53), (-34, -65), (-10, -74), (14, -82), PV, (44, -60), (0, 40), (-104, 40)], True), pt(cmix(md, dk, 0.55), 0.72))
        # блик волной
        c.drawPath(kit.curve([(-88, -60), (-70, -88), (-40, -110), (-4, -121), (24, -118), (4, -110), (-24, -101), (-50, -85), (-70, -58), (-80, -36)], True), pt(ln, 0.50))
        c.drawPath(kit.curve([(-76, -40), (-60, -62), (-36, -79), (-6, -91), (14, -93), (-10, -83), (-36, -70), (-57, -52), (-69, -32)], True), pt(ln, 0.28))
        # пряди: ровные линии от пробора к левому виску
        for i in range(9):
            u = i / 8
            a = (PV[0] - 1 - 3 * u, PV[1] - 1 - 9 * u)
            b = (mix(8, -4, u), mix(-79, -131, u))
            d = (mix(-34, -60, u), mix(-61, -112, u))
            e = (mix(-69, -92, u), mix(-22, -58, u))
            stroke(c, [a, b, d, e], [0.2, 1.3, 1.5, 0.9, 0.2], ln if i % 2 else dk, 0.60 if i % 2 else 0.42)
        # правая сторона: коротко, вниз
        c.drawPath(kit.curve([(PV[0], PV[1] - 2), (47, -78), (60, -52), (66, -26), (72, 14), (110, 14), (110, -170), (44, -170)], True), pt(dk, 0.62))
        for i in range(4):
            x = 46 + i * 9
            stroke(c, [(PV[0] + 3 + i * 3, PV[1] - 6 - i * 6), (x + 5, -84 - i * 3), (x + 15, -50), (x + 20, -18)], [0.2, 1.2, 1.1, 0.2], ln if i % 2 else dk, 0.36)
        # светлая кромка края
        c.drawPath(kit.curve([(x - 0.4, y - 1.8) for x, y in FRINGE]), pt(ln, 0.72, 1.5))
        c.drawPath(kit.curve([(-104, 14), (-70, 14), (-69, -4), (-73, -30), (-80, -60), (-104, -80)], True), pt(ln, 0.34))
        c.drawPath(P, pt("4a2420", 0.75, 1.3))
        c.restore()

    return f


def vcast(c, p):
    """Тень чёлки и прядей на лбу: тот же край, сдвинутый от света."""
    q = edge([(x + 3.0, y + 8.0) for x, y in FRINGE] + [(50, -62), (57, -46), (62, -18)], {len(FRINGE) - 1})
    for z in ((92, -18), (92, -140), (-92, -140), (-92, 9)):
        q.lineTo(*z)
    q.close()
    c.drawPath(q, pt(p["shade"], 0.56))
    for L, w in LOCKS:
        c.drawPath(taper([(x + 4.0, y + 4.5) for x, y in L], [x * 0.9 for x in w]), pt(p["shade"], 0.50))


def drops(c, seed=3, n=15, lo=-60, hi=98):
    """Капли дождя на коже."""
    q = rnd(seed)
    for i in range(n):
        x, y = q.uniform(-62, 58), q.uniform(lo, hi)
        if abs(abs(x) - 30) < 19 and -24 < y < 16 or abs(x) < 28 and 38 < y < 80:
            continue
        r = q.uniform(0.8, 1.9)
        c.drawPath(ell(x + 0.5, y + 0.9, r * 1.05, r * 1.25), pt("7a3448", 0.45))
        c.drawPath(ell(x, y, r, r * 1.2), pt("ffe9d2", 0.55))
        c.drawPath(ell(x - r * 0.3, y - r * 0.4, r * 0.38, r * 0.42), pt("ffffff", 0.95))
        if i % 4 == 0:  # след стекающей капли
            stroke(c, [(x + 0.6, y - r), (x - 0.4, y - 7), (x + 0.5, y - 15)], [r * 1.1, r * 0.8, 0.2], "fff2e0", 0.38)


WHO = dict(vadim=dict(
    shape=dict(jaw=1.03), under=mat2("9c4a58", "8f4054", "6a2a44", "43182c", "ffffff", "b25a62", hard=0, line=0.5, hiw=0),
    hair=dict(thick=vthick, back=mat2("d8a258", "a8713c", "5c3528", "2c1420", "ffeab4", "c88048", hard=0, hiw=0.6))))

# взгляд и брови: open, look (мм), brow (внутренний, середина, внешний край; меньше — выше)
EYES = dict(
    plea=dict(open=1.0, look=(0, 0), brow=(-22.5, -20.0, -13.0), browR=(-23.5, -22.0, -15.0), fur=1.0),
    yell=dict(open=0.82, look=(0, 0), brow=(-16.0, -19.0, -15.0), browR=(-17.0, -21.0, -17.0), fur=1.0),
    side=dict(open=0.92, look=(3.4, 0.4), brow=(-20.5, -20.0, -13.5), browR=(-22.0, -22.0, -15.5), fur=0.8),
    half=dict(open=0.52, look=(0, 1.0), brow=(-20.0, -18.5, -12.5), browR=(-21.0, -20.0, -14.0), fur=0.7),
    shut=dict(open=0.0, look=(0, 1.0), brow=(-17.5, -17.0, -12.0), browR=(-18.5, -18.5, -13.5), fur=0.9))
MOUTHS = dict(
    shut=dict(open=0.0, w=18.5, corner=2.6, skew=-0.5, fold=0.6),
    talk=dict(open=7.0, w=19.0, corner=2.0, skew=-0.7, fold=0.75),
    call=dict(open=9.5, w=21.0, corner=2.6, skew=-0.9, fold=1.0, teeth=4.8, tongue=False),
    yell=dict(open=18.5, w=22.0, corner=2.6, skew=-1.0, fold=1.0, teeth=6.0),
    grit=dict(open=8.0, w=23.0, corner=3.2, skew=-0.8, fold=1.0, teeth=4.6, low=3.0))


def drawings(tx, who="vadim", p=NIGHT, eyes=None, mouths=None):
    for k in eyes or EYES:
        tx.add(f"{who}:{k}", 2 * FW, FT + SPLIT + 2, eyesart(p, dict(EYES[k], cast=vcast if who == "vadim" else None)), KF)
    for k in mouths or MOUTHS:
        tx.add(f"{who}:{k}M", 2 * FW, FB - SPLIT + 2, moutharts(p, MOUTHS[k]), KF)
    tx.add(f"{who}:earL", 36, 64, earart(p, -1), 5)
    tx.add(f"{who}:earR", 36, 64, earart(p, 1), 5)
    tx.add(f"{who}:hair", 200, 158 + HB, vhair(p), 4.6)
