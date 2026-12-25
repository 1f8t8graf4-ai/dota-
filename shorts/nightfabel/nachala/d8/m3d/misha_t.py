"""Миша способом танка (25.12; Андрей: «танк, трактор — всё ахуенно, ты можешь этим же способом людей сделать»).

Как у танка: всё собрано кодом из простых объёмов (кольца-сечения, трубки, шары, пластины) и отрисовано тем же
рендером podpis3d/r3.py — плоские краски, резкая граница света и тени, линии по силуэту.
Голова, нос, уши, глаза, веки, брови, рот, рубашка, руки до кисти — свои. Щетина — рисунок на голове.
Готовая только кисть — та же заготовка CC0 с позами пальцев, что у руки с домиком (nachala/nabor/pod/mesh).

python misha_t.py <выход.png>
"""
import os, sys
from math import sqrt, radians, degrees
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'podpis3d'))
from base import *
from look1 import halton
from scipy.interpolate import PchipInterpolator
import skia

POD = os.environ['POD']

SKIN = mat('f6c7a0', 'e6a882', '8f6379', '4a2431', 'fff0e0', 'c4848f', hard=1, line=0.85, hiw=0.5)
SKINT = mat('f6c7a0', 'e6a882', '8f6379', '4a2431', 'fff0e0', 'c4848f', hard=1, line=0.85, hiw=0.5, tex=1)
SHIRT = mat('f6f7fb', 'e2e5f0', '8c8fb6', '373a5a', 'ffffff', 'b5b9d8', hard=1, line=0.85, hiw=0.6)
BROW = mat('4a3036', '3a242a', '1e1218', '0c0608', '7a5a60', '4a3036', hard=1, line=0.5, hiw=0.2)
SCL = mat('fbf8f3', 'eeeae4', 'a8a0b8', '3a3448', 'ffffff', 'd2cfe2', hard=1, line=0.6, hiw=0.4)
IRIS = mat('5a3a2a', '432a1e', '22140f', '0a0606', 'a07a62', '4a3022', hard=1, line=0.2, hiw=0)
SHINE = mat('ffffff', 'ffffff', 'ffffff', 'ffffff', 'ffffff', 'ffffff', emit=1, line=0, hiw=0)
MOUTH = mat('5a1a28', '4a1420', '260a12', '100408', '7a2a38', '5a1a28', hard=1, line=0.4, hiw=0)
TEETH = mat('fbf8f2', 'efe9e0', 'a8a0b0', '4a4458', 'ffffff', 'e0dcf0', hard=1, line=0.5, hiw=0.3)
BTN = mat('dfe1ea', 'c3c6d4', '7a7d9a', '30324a', 'ffffff', 'b0b3cb', hard=1, line=0.6, hiw=0.4)
NAILM = mat('ffe0cc', 'f2c2aa', 'b48a96', '6a4450', 'ffffff', 'f2c2aa', hard=1, line=0.4)


# ---------------------------------------------------------------- сборка поверхностей
def nrm(a):
    return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)


def tri_add(g, V, T, M, N, uv=None):
    """треугольники с гладкими нормалями; обход граней поворачиваем по нормалям"""
    V, T, N = np.asarray(V, 'f8'), np.asarray(T, 'i4').copy(), np.asarray(N, 'f8')
    fn = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
    fl = (fn * N[T].sum(1)).sum(1) < 0
    T[fl] = T[fl][:, ::-1]
    g.add(V, T, np.asarray(M), N, uv)


def grid(g, V, m, N=None, closed=True, poles=(None, None), uv=None):
    """сетка колец V[i, j] -> грани; m — материал или функция (i, j) -> материал / None;
    poles — (точка, нормаль, материал[, uv]) снизу (у кольца 0) и сверху (у последнего)"""
    V = np.asarray(V, 'f8')
    Ni, Nj, _ = V.shape
    if N is None:
        du = (np.roll(V, -1, 1) - np.roll(V, 1, 1)) if closed else np.gradient(V, axis=1)
        dv = np.gradient(V, axis=0)
        N = np.cross(du, dv)
        if (N * (V - V.mean(1, keepdims=True))).sum() < 0:
            N = -N
    N = nrm(N)
    idx = lambda i, j: i * Nj + j % Nj
    T, M = [], []
    for i in range(Ni - 1):
        for j in range(Nj if closed else Nj - 1):
            mm = m(i, j) if callable(m) else m
            if mm is None:
                continue
            a, b, c, d = idx(i, j), idx(i, j + 1), idx(i + 1, j + 1), idx(i + 1, j)
            T += [(a, b, c), (a, c, d)]
            M += [mm, mm]
    VV, NN = list(V.reshape(-1, 3)), list(N.reshape(-1, 3))
    UU = list(uv.reshape(-1, 2)) if uv is not None else None
    for k, pole in enumerate(poles):
        if pole is None:
            continue
        p, pn, mm, puv = (tuple(pole) + (None,))[:4]
        i = 0 if k == 0 else Ni - 1
        q = len(VV)
        VV.append(np.asarray(p, 'f8')); NN.append(nrm(np.asarray(pn, 'f8')))
        if UU is not None:
            UU.append(np.asarray(puv if puv is not None else (-1, -1), 'f8'))
        for j in range(Nj):
            T.append((q, idx(i, j), idx(i, j + 1))); M.append(mm(i, j) if callable(mm) else mm)
    tri_add(g, np.array(VV), np.array(T), np.array(M), np.array(NN), None if UU is None else np.array(UU))


def ellipsoid(g, c, r, m, R=np.eye(3), n=16, rings=10, zcut=None):
    """эллипсоид (rx, ry, rz) с гладкими нормалями; zcut — оставить только верх (от −1 до 1 по rz)"""
    rx, ry, rz = r
    a0 = 0.0 if zcut is None else np.arccos(-zcut)
    A = np.linspace(a0, pi, rings + 1)
    A = A[1:-1] if zcut is None else A[:-1]
    ph = 2 * pi * (np.arange(n) + 0.5) / n
    P = np.stack([np.outer(np.sin(A), np.cos(ph)) * rx, np.outer(np.sin(A), np.sin(ph)) * ry, np.outer(-np.cos(A), np.ones(n)) * rz], -1)
    Nl = P / np.array([rx * rx, ry * ry, rz * rz])
    V, N = P @ R.T + c, Nl @ R.T
    top = (np.array([0, 0, rz]) @ R.T + c, np.array([0, 0, 1.0]) @ R.T, m)
    bot = None if zcut is not None else (np.array([0, 0, -rz]) @ R.T + c, np.array([0, 0, -1.0]) @ R.T, m)
    grid(g, V, m, N, True, (bot, top))


def Rxyz(ax=0.0, ay=0.0, az=0.0):
    a, b, c = radians(ax), radians(ay), radians(az)
    X = np.array([[1, 0, 0], [0, cos(a), -sin(a)], [0, sin(a), cos(a)]])
    Y = np.array([[cos(b), 0, sin(b)], [0, 1, 0], [-sin(b), 0, cos(b)]])
    Z = np.array([[cos(c), -sin(c), 0], [sin(c), cos(c), 0], [0, 0, 1]])
    return Z @ Y @ X


def cr(P, k=8):
    """кривая Катмулла — Рома через точки"""
    P = np.asarray(P, 'f8')
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1:i + 3]
        for t in np.linspace(0, 1, k, endpoint=False):
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2])
    return np.array(out)


def tube(g, P, rad, m, n=16, up=(0, 0, 1.0), caps=(True, True)):
    """трубка по точкам; rad[i] — радиус или (по «верху», по «боку»); рамки без перекрута"""
    P = np.asarray(P, 'f8')
    D = nrm(np.gradient(P, axis=0))
    u = np.asarray(up, 'f8') - D[0] * (D[0] @ np.asarray(up, 'f8'))
    if np.linalg.norm(u) < 1e-6:
        u = np.cross(D[0], [1.0, 0, 0])
    u = nrm(u)
    ph = 2 * pi * (np.arange(n) + 0.5) / n
    R = []
    for i, p in enumerate(P):
        d = D[i]
        u = nrm(u - d * (d @ u))
        w = np.cross(d, u)
        ru, rw = (rad[i], rad[i]) if np.isscalar(rad[i]) else rad[i]
        R.append(p + np.outer(np.cos(ph) * ru, u) + np.outer(np.sin(ph) * rw, w))
    R = np.array(R)
    poles = ((P[0], -D[0], m) if caps[0] else None, (P[-1], D[-1], m) if caps[1] else None)
    grid(g, R, m, None, True, poles)


def orient(P, d):
    """порядок точек пластины: нормаль многоугольника — по d"""
    P = [np.asarray(p, 'f8') for p in P]
    n = sum(np.cross(P[i] - P[0], P[i + 1] - P[0]) for i in range(1, len(P) - 1))
    return P if n @ d > 0 else P[::-1]


def slab(g, P, d, m):
    """плоская пластина: многоугольник P (лицом против d), толщина — вектор d"""
    A = orient(P, d)
    B = [p + d for p in A]
    g.loft(A, B, m)
    g.face(A[::-1], m)
    g.face(B, m)


# ---------------------------------------------------------------- голова
CHIN = 1.50
HEAD = np.array([  # h от низа подбородка, cy, rx, ryf (вперёд), ryb (назад), e (квадратность)
    (0.000, -0.050, 0.034, 0.028, 0.028, 2.2),
    (0.020, -0.040, 0.072, 0.058, 0.048, 2.6),
    (0.050, -0.016, 0.092, 0.090, 0.082, 2.9),
    (0.085, -0.002, 0.097, 0.106, 0.104, 3.0),
    (0.125, 0.006, 0.099, 0.114, 0.116, 2.9),
    (0.165, 0.010, 0.099, 0.115, 0.121, 2.6),
    (0.205, 0.014, 0.095, 0.109, 0.119, 2.35),
    (0.240, 0.018, 0.080, 0.092, 0.102, 2.2),
    (0.262, 0.021, 0.056, 0.066, 0.072, 2.08),
    (0.274, 0.022, 0.030, 0.036, 0.040, 2.0),
])
HPI = [PchipInterpolator(HEAD[:, 0], HEAD[:, k]) for k in range(1, 6)]
NH = 40


def hpar(h):
    return [float(f(h)) for f in HPI]


def head_xy(h, th):
    """точка кольца головы на высоте h под углом th (0 — вперёд, +90° — к +x)"""
    cy, rx, ryf, ryb, e = hpar(h)
    s, c = sin(th), cos(th)
    x = rx * np.sign(s) * abs(s) ** (2 / e)
    y = cy - (ryf if c > 0 else ryb) * np.sign(c) * abs(c) ** (2 / e)
    return x, y


def front_y(x, h):
    cy, rx, ryf, ryb, e = hpar(h)
    s = min(abs(x) / rx, 0.999) ** (e / 2)
    return cy - ryf * sqrt(max(1 - s * s, 0.0)) ** (2 / e)


AT = 2048
U_OF = lambda th: (degrees(th) + 180) / 360 * AT
V_OF = lambda h: (0.30 - h) / 0.33 * AT


def stubble_atlas():
    """щетина: мягкая тень по линии бороды + точки; координаты — угол вокруг головы и высота"""
    a = np.zeros((AT, AT, 4), 'u1')
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    c = s.getCanvas()
    P = [(-82, 0.150), (-74, 0.108), (-60, 0.088), (-42, 0.081), (-25, 0.086), (-11, 0.091), (0, 0.090), (11, 0.091), (25, 0.086), (42, 0.081),
         (60, 0.088), (74, 0.108), (82, 0.150), (98, 0.122), (104, 0.03), (70, -0.03), (0, -0.04), (-70, -0.03), (-104, 0.03), (-98, 0.122)]
    X = lambda t: (t + 180) / 360 * AT
    pts = [(X(t), V_OF(h)) for t, h in P]
    path = skia.Path()
    path.moveTo((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2)
    for i in range(len(pts)):
        p, q = pts[i], pts[(i + 1) % len(pts)]
        path.quadTo(p[0], p[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    path.close()
    p = skia.Paint(AntiAlias=True, Color=skia.Color(58, 40, 62, 120))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
    c.drawPath(path, p)
    q = np.random.default_rng(7)
    c.save(); c.clipPath(path, doAntiAlias=True)
    for _ in range(9000):
        c.drawCircle(float(q.uniform(X(-105), X(105))), float(q.uniform(V_OF(0.16), V_OF(-0.05))), float(q.uniform(1.6, 3.0)),
                     skia.Paint(AntiAlias=True, Color=skia.Color(44, 28, 40, int(q.uniform(70, 150)))))
    c.restore()
    s.flushAndSubmit()
    return a


def head(g, P):
    """голова в покое: низ подбородка на высоте CHIN, лицом к −Y"""
    H = np.concatenate([np.linspace(0.0, 0.03, 4)[:-1], np.linspace(0.03, 0.23, 18)[:-1], np.linspace(0.23, 0.272, 6)])
    TH = 2 * pi * (np.arange(NH) + 0.5) / NH
    TH2 = np.where(TH <= pi, TH, TH - 2 * pi)
    V = np.array([[(*head_xy(h, th), CHIN + h) for th in TH] for h in H])
    UV = np.array([[(U_OF(t), V_OF(h)) for t in TH2] for h in H])

    def m(i, j):
        return SKINT if abs(TH2[j]) < radians(120) and H[i] < 0.17 else SKIN
    cy0 = hpar(0)[0]
    bot = (np.array([0, cy0 + 0.004, CHIN - 0.003]), np.array([0, -0.25, -1.0]), SKINT, np.array([U_OF(0), V_OF(-0.012)]))
    top = (np.array([0, hpar(0.272)[0], CHIN + 0.278]), np.array([0, 0, 1.0]), SKIN)
    g.o = 20
    grid(g, V, m, None, True, (bot, top), UV)

    # нос одной формой: от переносицы к кончику, кончик круглый
    pts, rr = [], []
    for t, h, du, ru, rw in ((0.0, 0.150, -0.004, 0.006, 0.007), (0.35, 0.130, 0.004, 0.009, 0.009), (0.7, 0.112, 0.012, 0.012, 0.012), (1.0, 0.100, 0.016, 0.0135, 0.0155)):
        pts.append(np.array([0, front_y(0, h) - du, CHIN + h])); rr.append((ru, rw))
    P0 = cr(pts, 5)
    R0 = [tuple(np.interp(np.linspace(0, 1, len(P0)), np.linspace(0, 1, len(rr)), [r[k] for r in rr])) for k in (0, 1)]
    R0 = list(zip(*R0))
    d = nrm(P0[-1] - P0[-2])
    for a in (0.45, 0.75, 0.93, 0.99):
        P0 = np.vstack([P0, pts[-1] + d * 0.0125 * sin(a * pi / 2)])
        R0.append((rr[-1][0] * cos(a * pi / 2), rr[-1][1] * cos(a * pi / 2)))
    tube(g, P0, R0, SKIN, 16, up=(0, -1.0, 0.2))
    for sx in (-1, 1):
        ellipsoid(g, pts[-1] + np.array([sx * 0.0125, 0.008, -0.004]), (0.0070, 0.0075, 0.0062), SKIN, np.eye(3), 12, 7)
    # уши
    g.o = 21
    for sx in (-1, 1):
        cy, rx = hpar(0.125)[:2]
        ellipsoid(g, np.array([sx * (rx + 0.002), cy + 0.012, CHIN + 0.123]), (0.009, 0.020, 0.031), SKIN, Rxyz(az=sx * 18, ay=sx * 8), 12, 8)
        ellipsoid(g, np.array([sx * (rx + 0.008), cy + 0.010, CHIN + 0.121]), (0.0035, 0.011, 0.019), SKIN, Rxyz(az=sx * 18, ay=sx * 8), 10, 6)

    # глаза: белок, радужка, блик, тяжёлое верхнее веко с тёмной кромкой
    lid = P.get('lid', 0.45)
    lx, lz = P.get('look', (0.0, 0.0))
    for sx in (-1, 1):
        ex, eh = sx * 0.0365, 0.140
        ey = front_y(ex, eh)
        c = np.array([ex, ey + 0.0035, CHIN + eh])
        Re = Rxyz(az=-sx * 12)
        g.o = 22
        ellipsoid(g, c, (0.0150, 0.0085, 0.0112), SCL, Re, 16, 10)
        ic = c + np.array([lx * 0.0050 + sx * 0.0008, -0.0083, lz * 0.0035 - 0.0006])
        ellipsoid(g, ic, (0.0078, 0.0030, 0.0084), IRIS, Re, 14, 8)
        ellipsoid(g, ic + np.array([0.0030, -0.0026, 0.0034]), (0.0019, 0.0010, 0.0019), SHINE, np.eye(3), 8, 5)
        # веко: верх эллипсоида чуть больше белка; кромка — тёмная трубка по краю
        g.o = 20
        zc = 1 - 2 * lid
        Rl = Rxyz(az=-sx * 12, ax=6)
        rl = (0.0168, 0.0108, 0.0128)
        ellipsoid(g, c + np.array([0, -0.0005, 0]), rl, SKIN, Rl, 18, 8, zcut=zc)
        a = np.arccos(-zc)
        ph = np.linspace(1.08 * pi, 1.92 * pi, 15)
        edge = np.stack([np.cos(ph) * sin(a) * rl[0], np.sin(ph) * sin(a) * rl[1], np.full_like(ph, -cos(a) * rl[2])], 1) @ Rl.T + c + [0, -0.0010, 0]
        g.o = 23
        rr = 0.0012 + 0.0013 * np.sin(np.linspace(0, pi, len(edge)))
        tube(g, edge, rr, BROW, 8)
        # брови: толстые, внутренний край ниже (насупленность — frown)
        fr_, br = P.get('frown', 0.0), P.get('brow', 0.0)
        bz = 0.169 + br * 0.006
        pts = []
        for t, x in zip((0.0, 0.5, 1.0), (0.014, 0.036, 0.058)):
            hh = bz + (-0.004 - 0.006 * fr_) * (1 - t) + 0.004 * sin(pi * t) - 0.002 * t
            pts.append((sx * x, front_y(x, hh) - 0.0012, CHIN + hh))
        pts = cr(pts, 6)
        g.o = 24
        rr = [(0.0058 - 0.0024 * t, 0.0036) for t in np.linspace(0, 1, len(pts))]
        tube(g, pts, rr, BROW, 10, up=(0, -0.25, 1.0))

    # рот: улыбка — тёмная щель с зубами
    sm_, op = P.get('smile', 0.8), P.get('open', 0.4)
    mh, mw = 0.056, 0.027 + 0.004 * sm_
    xs = np.linspace(-mw, mw, 13)
    top_ = [(x, mh + 0.007 * sm_ * (x / mw) ** 2 + 0.0015 * op) for x in xs]
    bot_ = [(x, mh - (0.012 * op + 0.0035) * (1 - (x / mw) ** 2) ** 0.8 + 0.007 * sm_ * (x / mw) ** 2) for x in xs[::-1]]
    g.o = 25
    poly = [np.array([x, front_y(x, h) - 0.0006, CHIN + h]) for x, h in top_ + bot_]
    cen = np.mean(poly, 0) + [0, 0.0015, 0]
    for i in range(len(poly)):
        g.face([cen, poly[(i + 1) % len(poly)], poly[i]], MOUTH)
    if op > 0.05:
        tz = [(x, mh + 0.007 * sm_ * (x / mw) ** 2 - 0.0045 * op * (1 - (x / mw) ** 2)) for x in xs[2:-2]]
        tt = [np.array([x, front_y(x, h) - 0.0010, CHIN + h]) for x, h in [(x, h - 0.0004) for x, h in top_[2:-2]] + tz[::-1]]
        cen = np.mean(tt, 0)
        for i in range(len(tt)):
            g.face([cen, tt[(i + 1) % len(tt)], tt[i]], TEETH)


# ---------------------------------------------------------------- тело
TORSO = np.array([  # z, cy, rx, ryf, ryb, e
    (0.97, 0.000, 0.170, 0.132, 0.110, 2.6),
    (1.06, -0.012, 0.180, 0.156, 0.112, 2.6),
    (1.16, -0.010, 0.188, 0.146, 0.114, 2.7),
    (1.26, -0.004, 0.198, 0.130, 0.114, 2.8),
    (1.335, 0.000, 0.206, 0.118, 0.110, 2.9),
    (1.385, 0.004, 0.200, 0.100, 0.100, 2.8),
    (1.420, 0.006, 0.150, 0.082, 0.086, 2.5),
    (1.445, 0.008, 0.078, 0.070, 0.072, 2.1),
])
TPI = [PchipInterpolator(TORSO[:, 0], TORSO[:, k]) for k in range(1, 6)]


def tpar(z):
    return [float(f(z)) for f in TPI]


def torso_y(x, z):
    cy, rx, ryf, ryb, e = tpar(z)
    s = min(abs(x) / rx, 0.999) ** (e / 2)
    return cy - ryf * sqrt(max(1 - s * s, 0.0)) ** (2 / e)


def torso(g, P):
    Z = np.linspace(0.97, 1.445, 26)
    TH = 2 * pi * (np.arange(40) + 0.5) / 40
    V = []
    for z in Z:
        cy, rx, ryf, ryb, e = tpar(z)
        row = []
        for th in TH:
            s, c = sin(th), cos(th)
            row.append((rx * np.sign(s) * abs(s) ** (2 / e), cy - (ryf if c > 0 else ryb) * np.sign(c) * abs(c) ** (2 / e), z))
        V.append(row)
    V = np.array(V)

    def tm(i, j):
        p = (V[i, j] + V[i + 1, (j + 1) % len(TH)]) / 2
        return SHIRT
    g.o = 1
    grid(g, V, tm, None, True, ((np.array([0, 0, 0.97]), np.array([0, 0, -1.0]), SHIRT), None))
    # вырез: кожа по форме рубашки
    zz = np.linspace(1.350, 1.446, 10)
    VV = np.array([[(x, torso_y(x, z) - 0.0012, z) for x in np.linspace(-1, 1, 9) * (0.004 + 0.62 * (z - 1.350))] for z in zz])
    grid(g, VV, SKIN, None, False)
    # шея
    g.o = 2
    tube(g, [np.array([0, 0.012, 1.40]), np.array([0, 0.006, 1.455]), np.array([0, -0.004, CHIN + 0.06])], [0.068, 0.067, 0.064], SKIN, 20)
    # воротник: стойка сзади и по бокам, отложенные концы
    g.o = 4
    TH = np.linspace(radians(40), radians(320), 24)
    R = np.array([[(sin(t) * (0.074 + dr), 0.008 - cos(t) * (0.072 + dr), z) for t in TH] for z, dr in ((1.432, 0.004), (1.478, 0.016))])
    grid(g, R, SHIRT, None, False)
    Rin = R.copy(); Rin[:, :, :2] = (R[:, :, :2] - [0, 0.008]) * 0.95 + [0, 0.008]
    grid(g, Rin[:, ::-1], SHIRT, None, False)
    for sx in (-1, 1):
        pts = [np.array([sx * 0.050, -0.064, 1.476]), np.array([sx * 0.100, torso_y(0.1, 1.44) - 0.004, 1.444]),
               np.array([sx * 0.080, torso_y(0.08, 1.385) - 0.006, 1.385]), np.array([sx * 0.010, torso_y(0.01, 1.395) - 0.008, 1.395])]
        slab(g, pts, np.array([0, 0.006, 0]), SHIRT)
    # пуговицы
    g.o = 5
    for z in (1.31, 1.22, 1.13, 1.04):
        y = torso_y(0, z)
        g.lathe([(0.0, 0.0), (0.0078, 0.0), (0.0078, 0.0022), (0.0, 0.0032)], BTN, T_(0.0, y - 0.0005, z) @ R_('x', 90), 14)


def ik2(S, T, L1, L2, pole):
    d = T - S
    D = min(np.linalg.norm(d), (L1 + L2) * 0.999)
    u = d / np.linalg.norm(d)
    a = (L1 * L1 - L2 * L2 + D * D) / (2 * D)
    h = sqrt(max(L1 * L1 - a * a, 0))
    pd = pole - u * (pole @ u)
    pd /= np.linalg.norm(pd)
    return S + u * a + pd * h, S + u * D


def arm(g, S, E, W, sx, o):
    S0 = S + np.array([-sx * 0.05, 0.0, 0.012])
    d = nrm(W - E)
    P = cr([S0, S, E, W - d * 0.03], 10)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    L /= L[-1]
    r = np.interp(L, [0, 0.15, 0.55, 1.0], [0.060, 0.061, 0.050, 0.043])
    g.o = o
    tube(g, P, r, SHIRT, 18, up=(0, 0, 1.0))
    ellipsoid(g, S + np.array([sx * 0.000, 0.004, -0.026]), (0.060, 0.064, 0.054), SHIRT, np.eye(3), 18, 10)
    g.o = o + 1
    tube(g, [W - d * 0.062, W - d * 0.03, W + d * 0.004], [0.047, 0.048, 0.048], SHIRT, 18, up=(0, 0, 1.0))


HM = {}


def hand_mesh(name):
    if name not in HM:
        z = np.load(f'{POD}/mesh/{name}.npz')
        v, t, gg = z['v'].astype('f8'), z['t'].astype('i4'), z['g']
        keep = np.all(v[t][:, :, 1] > -0.040, axis=1)
        HM[name] = (v, t[keep], gg[keep])
    return HM[name]


def hand(g, W, E, name, left, roll=0.0, k=1.22, dorsal=(0, 0, 1.0), bend=0.0):
    """name — поза или (поза А, поза Б, доля Б): позы одной сетки, смешиваем точки"""
    if isinstance(name, str):
        v, t, gg = hand_mesh(name)
    else:
        a, b, w = name
        va, t, gg = hand_mesh(a)
        v = va * (1 - w) + hand_mesh(b)[0] * w
    if left:
        v = v * [-1, 1, 1]
        t = t[:, ::-1]
    y = nrm(nrm(W - E) * (1 - bend) + np.array([0, 0, 1.0]) * bend)
    dz = np.asarray(dorsal, 'f8')
    zz = nrm(dz - y * (y @ dz))
    xx = np.cross(y, zz)
    R = np.stack([xx, y, zz], 1)
    a = radians(roll)
    R = R @ np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]])
    hw = (v * k) @ R.T + W + y * 0.004
    n = np.zeros_like(hw)
    fn = np.cross(hw[t[:, 1]] - hw[t[:, 0]], hw[t[:, 2]] - hw[t[:, 0]])
    for i in range(3):
        np.add.at(n, t[:, i], fn)
    g.add(hw, t, np.where(gg == 0, SKIN, NAILM), n)


def merge(g, sc, R=np.eye(3), piv=np.zeros(3)):
    g.V.append((sc['V'] - piv) @ R.T + piv)
    g.N.append(sc['N'] @ R.T)
    g.U.append(sc['U']); g.T.append(sc['T'] + g.k); g.G.append(sc['G']); g.O.append(sc['O'])
    g.k += len(sc['V'])


HS = 1.12


def misha(P):
    g = Geo()
    torso(g, P)
    for side, sx, o in (('L', 1, 10), ('R', -1, 12)):
        S = np.array([sx * 0.214, 0.006, 1.366])
        E, W = ik2(S, P['wrist' + side], 0.29, 0.255, P['pole' + side])
        u = P.get('up' + side, 0.0)
        if u > 0:
            E, W = E * (1 - u) + np.asarray(P['elbow' + side]) * u, np.asarray(P['wrist' + side], 'f8')
        arm(g, S, E, W, sx, o)
        g.o = 14 + (side == 'R')
        hand(g, W, E, P['hand' + side], side == 'L', P.get('roll' + side, 0), dorsal=P.get('dorsal' + side, (0, 0, 1.0)), bend=P.get('bend' + side, 0.0))
    gh = Geo()
    head(gh, P)
    hd = gh.done()
    hd['V'] = (hd['V'] - [0, 0.004, CHIN]) * HS + [0, 0.004, CHIN]
    Rh = Rxyz(az=P.get('yaw', 0)) @ Rxyz(ax=-P.get('nod', 0)) @ Rxyz(ay=P.get('tilt', 0))
    merge(g, hd, Rh, np.array([0, 0.004, 1.46]))
    return g


POSE = dict(wristL=np.array([0.10, -0.31, 1.072]), wristR=np.array([-0.12, -0.32, 1.072]),
            poleL=np.array([1.0, 0.7, -0.5]), poleR=np.array([-1.0, 0.7, -0.5]),
            yaw=-7, nod=3, tilt=0, smile=0.85, open=0.45, lid=0.42, look=(-0.35, 0.0), brow=0.2, frown=0.0,
            handL='open2', handR='relax', rollL=4, rollR=-6)


def render(g, out, E=(0.34, -1.30, 1.52), at=(0.0, -0.08, 1.40), fov=31, W_=720, H_=1280, n=6, atlas=None):
    sc = g.done()
    s = dict(MT=np.array(MATS, 'f4'), FL=np.array(FLG, 'f4'), TX=atlas if atlas is not None else stubble_atlas(),
             GT=np.full((64, 64, 3), (40, 28, 52), 'u1'), gt=np.array([-20.0, 20.0, 64 / 40.0]),
             SK=np.full((64, 64, 3), (30, 20, 40), 'u1'), sk=np.array([180.0, 90.0, 64 / 360.0]),
             fog=np.array([34, 22, 46, 4.0, 30.0]), T=sc['T'], G=sc['G'], O=sc['O'], U=sc['U'])
    sh = Shot(W_, H_, 2048)
    L = np.array([-0.55, -0.62, 0.56])
    lamp = np.array([0, 0, -100, 0, 0, 1, 0.999, 1, 0.0])
    acc = np.zeros((H_, W_, 4), 'u4')
    for i in range(n):
        acc += sh.go(View(E, at, fov, W_, H_), sc['V'], sc['N'], s, L, np.array([0, -0.1, 1.2]), 1.4, None, None,
                     (halton(i + 1, 2) - 0.5, halton(i + 1, 3) - 0.5), (halton(i + 1, 5) - 0.5, halton(i + 1, 7) - 0.5), lamp, (0, 0, 0, 0))
    im = ((acc + n // 2) // n).astype('u1')[..., :3]
    cv2.imwrite(out, im)
    return im


def scene(P):
    from misha3d import vip
    g = misha(P)
    vip(g)
    return g


if __name__ == '__main__':
    out = sys.argv[1]
    A = stubble_atlas()
    render(scene(POSE), out, atlas=A)
    render(scene(POSE), out.replace('.png', '_face.png'), E=(0.16, -0.66, 1.66), at=(0.0, -0.02, 1.64), fov=27, W_=720, H_=900, atlas=A)
    print('ok')
