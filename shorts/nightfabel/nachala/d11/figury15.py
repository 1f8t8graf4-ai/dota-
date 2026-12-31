"""Фигуры Юли и Лёши. Подключать последним: после yulya14, lesha13 и kostyum13.
Юля: взрослая женщина — открытая шея, уже плечи, грудь под свитером, талия, бёдра, тонкие руки, тёмно-каштановые волосы, без складок у рта и глаз.
Лёша: девять лет — торс и руки короче, плечи уже, тонкая шея, поэтому голова крупнее тела, как у ребёнка."""
from math import pi
import numpy as np, cv2
import kostyum10 as K10, obem11 as Ob
import yulya11 as YU, yulya13, yulya14 as YU14, lesha11 as LE, lesha13 as L13
from risunok import *

Y, L = YU.W, LE.W
s_ = Ob._s
_K = {}

# ------------------------------------------------------------ Юля: мерки
KY, SHIR, NIZ = 0.90, 1.02, 1.5  # торс короче, уже, а плечи ниже подбородка: видна шея
K10.MK[Y].update(w=0.86, W=14.0, n=4.7)  # 31.12: «будто страдает анорексией» — плечи, руки, талия и шея плотнее
yulya13._K.clear(), YU14._K.clear()
_kosy = YU14.kosy
YU14.kosy = lambda x, y: _kosy(np.asarray(x) * 1.16, y)


def figura(P, pered):
    """P — сетка торса в единицах костюма (y вниз от подбородка). Талия, бёдра, грудь."""
    P = P.copy()
    x, y, z = P[..., 0].copy(), P[..., 1], P[..., 2].copy()
    tal = np.exp(-(((y - 40) / 10.5) ** 2))
    P[..., 0] = x * (1 - 0.10 * tal + 0.05 * s_(50, 62, y) - 0.20 * np.exp(-(((y - 11) / 7.5) ** 2)))  # плечо торса прячется в рукав
    P[..., 2] = z * (1 - (0.12 if pered else 0.05) * tal)
    if pered:
        gr = np.zeros_like(x)
        for x0 in (-5.0, 5.0):
            v = np.where(y < 25.0, (y - 25.0) / 7.6, (y - 25.0) / 4.9)  # сверху полого, снизу круче
            gr = np.maximum(gr, np.exp(-(np.abs((x - x0) / 5.1) ** 2.3) - np.abs(v) ** 2.2))
        most = 0.62 * np.exp(-((x / 3.2) ** 2)) * np.exp(-np.abs((y - 24.0) / 6.0) ** 2.4)  # свитер натянут между
        P[..., 2] += 4.3 * np.maximum(gr, most)
        P[..., 2] -= 0.55 * np.exp(-(((y - 33.0) / 2.6) ** 2)) * np.exp(-((x / 9.0) ** 2))
    else:
        P[..., 2] -= 1.1 * np.exp(-(((y - 58) / 9.0) ** 2))
    return P


_forma0 = YU14._forma  # форма до складок и вязки: косы лягут уже по фигуре


def _forma(who, P):
    if who != Y:
        return _forma0(who, P)
    k = ("ф", P.get("ty", 62))
    if k not in _K:
        r = _forma0(who, P)
        _K[k] = (figura(r[0], True), figura(r[1], False), *r[2:])
    return _K[k]


YU14._forma = _forma

# ------------------------------------------------------------ тело опускается под голову, руки тоньше и короче
_init, _ry = Ob.Obem.__init__, YU14._r0
LK = 0.76  # торс мальчика вместо 0,80


def _nov(s, who, *a, **k):
    _init(s, who, *a, **k)
    if who == Y:
        G = np.eye(4)
        G[:3, :3] /= Ob.KG
        G[1, 3] = -98 / Ob.KG + Ob.SHEYA[who]
        s.H0 = s.B @ G  # голова, как если бы она смотрела прямо: по ней висят концы волос
        s.B = s.B.copy()
        s.B[:3, 3] -= s.up * s.u * NIZ
        s.B[:3, 1] *= KY
        s.B[:3, 0] *= SHIR
    elif who == L:
        s.B = s.B.copy()
        s.B[:3, 1] *= LK / L13.KY
        s.B[:3, 0] *= 0.89
        s.B[:3, 3] -= s.up * s.u * 0.8


def _r0(s, sd, Wr, ps, fing, back, stol, pole, h, r):
    if s.who != Y:
        return _ry(s, sd, Wr, ps, fing, back, stol, pole, h, r)
    o, at = (Ob.LU, Ob.LF), s.at
    Ob.LU, Ob.LF = o[0] * 0.91, o[1] * 0.92
    s.at = lambda x, y, z: at(x - sd * (2.3 if sd > 0 else 2.0), y - (0.4 if sd > 0 else 2.8), z)  # рукав садится на плечо выше и ближе к шее
    try:
        return _ry(s, sd, Wr, ps, fing, back, stol, pole, h, (r[0] * 1.10, r[1] * 1.08, r[2] * 1.06))
    finally:
        Ob.LU, Ob.LF = o
        s.at = at


Ob.Obem.__init__, YU14._r0 = _nov, _r0
L13.KR = 0.75

# ------------------------------------------------------------ Юля: волосы тёмный каштан, лицо моложе
CV = {"b0704a": "3c2823", "8a4f36": "2c1d1a", "643628": "1e1314", "472420": "150c0f", "c8845a": "4c342c", "4a2620": "1a0f12", "3c1e1c": "180e10"}
_D, _T0 = YU.D, YU14._T0
YU.D = lambda *a: _D(*[CV.get(x, x) if isinstance(x, str) else x for x in a])
YU14._T0 = lambda s, col, w, *z, **k: _T0(s, CV.get(col, col), w, *z, **k)
Ob.MAT[Y]["volos"] = Ob.mat2("3c2823", "271a18", "120b0e", "080507", "9c7464", "1e1314", hard=0, hiw=0.30, line=0.14, tex=1)
SVET = Ob.mat2("4e352c", "34231e", "181012", "0a0608", "b88c78", "261816", hard=0, hiw=0.40, line=0.10, tex=1)  # пряди, что ловят свет
SKIN[Y].update(crease="eab596")
import glaza13

glaza13.Q[Y].update(brow="3a2420", browL="6c463a")

# ------------------------------------------------------------ Юля: длинные прямые волосы, пробор посередине
YU.LIN = ((-55, 57), (-67, 34, -75, 4), (-83, -40, -82, -88, -55, -109), (-30, -125, 30, -126, 54, -110), (81, -88, 83, -40, 76, 4), (66, 34, 57, 57),
          (59, 32, 61, 6), (58, -30, 34, -62, 1.5, -87), (-1.5, -87), (-34, -62, -58, -30, -60, 6), (-58, 32, -55, 57))
YU.PRY = [(q * x0, y0, q * x1, y1, q * x2, y2, c, w, a) for q in (-1, 1) for x0, y0, x1, y1, x2, y2, c, w, a in (
    (3, -91, 44, -80, 66, -10, "4a2620", 2.2, 0.7), (3, -100, 52, -98, 74, -20, "4a2620", 1.8, 0.6), (3, -106, 44, -112, 80, -46, "4a2620", 1.6, 0.5),
    (3, -98, 48, -90, 70, -14, "e0a070", 2.0, 0.8), (3, -103, 50, -104, 78, -34, "e8ac7a", 2.6, 0.8), (3, -112, 36, -118, 74, -72, "e0a070", 1.6, 0.7))]
Ob.PROBOR[Y] = (0, -98, 11.0, 1.2)
NIZV = 6.0  # с какой высоты волосы висят отвесно
VN, VNK = 96, 132  # строк по длине и точек по обхвату
DLINA = 236.0  # докуда пряди: единицы головы от глаз вниз, это середина груди


def _obhvat(m):
    """r(y, θ) — как далеко от оси головы лежит её поверхность; θ от лица (0) к затылку (π)."""
    k = "обхват"
    if k not in _K:
        P = Ob._forma_golovy(Y, m.P)
        Q = np.concatenate([P[0].reshape(-1, 3), P[1].reshape(-1, 3)])
        yy, tt = np.linspace(-124, 90, 72), np.linspace(0, pi, 37)
        th, R = np.arctan2(np.abs(Q[:, 0]), Q[:, 2]), np.hypot(Q[:, 0], Q[:, 2])
        G = np.zeros((72, 37))
        for i, y in enumerate(yy):
            a = np.abs(Q[:, 1] - y) < 4.0
            for j, t in enumerate(tt):
                b = a & (np.abs(th - t) < 0.10)
                G[i, j] = R[b].max() if b.any() else (R[a].max() if a.any() else 4.0)
        _K[k] = yy, tt, cv2.GaussianBlur(G.astype("f4"), (0, 0), 1.2).astype("f8")
    return _K[k]


def _r(m, y, t):
    from scipy.ndimage import map_coordinates

    yy, tt, G = _obhvat(m)
    return map_coordinates(G, [np.clip((y - yy[0]) / (yy[1] - yy[0]), 0, 71), np.clip(t / (tt[1] - tt[0]), 0, 36)], order=1, mode="nearest")


def _polotno(m, sd, zad, t):
    """Полотно волос: замкнутая лента толщиной в палец, снаружи борозды прядей. zad — то, что падает за плечи."""
    a = np.linspace(0, 2 * pi, VNK, endpoint=False)
    f = (1 - np.cos(a)) / 2  # 0 — край у лица, 1 — край сзади
    b_ = np.sin(a)
    kon = DLINA - (30 if zad else 0) + 9 * np.sin(5.1 * f + sd) + 6 * np.sin(13.0 * f + 2 * sd) + 7 * np.sin(33.0 * f + sd) + 5 * np.sin(71.0 * f) - (26 * (f - 0.45) ** 2 * 4 if not zad else 0)  # концы неровные
    u = np.linspace(0, 1, VN)[:, None]
    y = -116 + (kon[None] + 116) * u
    F = np.broadcast_to(f[None], y.shape)
    s = lambda p, q: s_(p, q, y)
    if zad:
        th = 1.30 + (pi - 1.30) * F
    else:
        t0 = np.interp(y, [-112, -98, -84, -60, -30, 0, 40, 90], [0.02, 0.05, 0.24, 0.52, 0.70, 0.76, 0.76, 0.74])
        th = t0 + (1.75 - t0) * F
    r = _r(m, np.minimum(y, NIZV), th)  # ниже скул волосы висят отвесно
    r = np.maximum(r, _r(m, np.minimum(y, 88.0), th)) + 0.6 + 3.6 * s(-104, -30)
    x, z = r * np.sin(th), r * np.cos(th)
    n = 1 - s(70, 165)
    if zad:
        x1, z1 = 74 * np.cos((F) * pi / 2) + 2, -46 - 26 * np.sin(F * pi / 2)
    else:
        x1, z1 = 33 + 43 * F + 5 * np.sin(0.013 * y + 1.0), 52 - 18 * F
    x, z = x * n + x1 * (1 - n), z * n + z1 * (1 - n)
    P = np.stack([sd * x, y, z], -1)
    # толщина и борозды: вдоль наружной нормали
    nx, nz = np.sin(th) * n + (0.35 if not zad else 0.2) * (1 - n), np.cos(th) * n + (0.94 if not zad else -0.98) * (1 - n)
    L_ = np.hypot(nx, nz)
    nx, nz = nx / L_, nz / L_
    tl = (5.2 if not zad else 6.0) * (0.14 + 0.86 * s(-112, -30)) * (1 - 0.90 * u**5)
    g = 1.7 * np.cos(27 * F + 0.8 * np.sin(0.017 * y + sd)) + 0.9 * np.cos(46 * F + 1.2 * np.sin(0.011 * y) + 2) + 0.45 * np.cos(83 * F + 0.7 * sd) + 0.40 * np.cos(141 * F + 0.9 * np.sin(0.02 * y))
    d = tl * b_[None] + np.where(b_[None] > 0, g * np.clip(b_[None] * 2.5, 0, 1), 0) * s(-104, -60)
    P[..., 0] += sd * nx * d
    P[..., 2] += nz * d
    return P, (1 - n), np.stack([sd * nx, 0 * nx, nz], -1)


def volosy(X, m, t=0.0):
    """Кладёт причёску на m. Сверху волосы идут за головой, снизу лежат на груди и спине."""
    Pf, Pb = Ob._forma_kostyuma(Y, m.P)[:2]
    Bi = np.linalg.inv(m.B)
    kach = 1.6 * np.sin(1.7 * t)
    for zad in (True, False):
        for sd in (-1, 1):
            P, n, nar = _polotno(m, sd, zad, t)
            sh = P.shape
            P[..., 0] += kach * n
            V = P.reshape(-1, 3)
            w = n.reshape(-1, 1)
            Q = (V @ m.H[:3, :3].T + m.H[:3, 3]) * (1 - w) + (V @ m.H0[:3, :3].T + m.H0[:3, 3]) * w
            q = Q @ Bi[:3, :3].T + Bi[:3, 3]  # на ткань, а не в неё
            T = _derevo(Pf if not zad else Pb, zad)
            dd, i = T[0].query(q[:, :2])
            z = T[1][i]
            a = np.sign(np.sin(np.tile(np.linspace(0, 2 * pi, VNK, endpoint=False), VN)))
            kr = np.clip((q[:, 1] - 1.0) / 3.0, 0, 1) * np.clip(1.6 - dd, 0, 1)
            if zad:
                niz = z - 0.5 - 0.9 * (a > 0)
                q[:, 2] = np.where(q[:, 2] > niz, q[:, 2] * (1 - kr) + niz * kr, q[:, 2])
            else:
                niz = z + 0.35 + 1.0 * np.clip(np.sin(np.tile(np.linspace(0, 2 * pi, VNK, endpoint=False), VN)), 0, 1)
                e = np.clip((q[:, 1] - 10.0) / 8.0, 0, 1)
                q[:, 2] = np.where(q[:, 2] < niz, q[:, 2] * (1 - kr) + niz * kr, q[:, 2] * (1 - e * kr) + (niz + 0.25 * (q[:, 2] - niz)) * e * kr)
            zz = cv2.GaussianBlur(q[:, 2].reshape(sh[:2]).astype("f4"), (1, 17), 0, sigmaY=2.6).ravel().astype("f8")  # без ступеньки у ворота
            q[:, 2] = np.minimum(zz, q[:, 2]) if zad else np.maximum(zz, q[:, 2])
            V = (q @ m.B[:3, :3].T + m.B[:3, 3]).reshape(sh)
            N = Ob._norm(V, True)
            c = V.mean(1, keepdims=True)
            if ((N * (V - c)).sum(-1)).mean() < 0:
                N = -N
            tr = Ob._setka(sh[0], sh[1], True)
            X.add(dict(V=V.reshape(-1, 3), N=N.reshape(-1, 3), U=np.full((len(q), 2), -1.0), T=tr, G=np.where(_svet(tr, sd, zad), SVET, Ob.MAT[Y]["volos"])))


def _svet(tr, sd, zad):
    j = np.tile(np.arange(len(tr) // 2) % VNK, 2)  # оба треугольника клетки одного цвета, иначе край пилой
    f = (1 - np.cos(2 * pi * (j + 0.5) / VNK)) / 2
    return (np.cos(17 * f + 1.3 * sd + zad) > 0.72) & (j < VNK // 2)


def _derevo(P, zad):
    from scipy.spatial import cKDTree

    k = ("дерево", zad)
    if k not in _K:
        P = P.copy()  # по гладкой груди: вязка под волосами не проступает
        P[..., 2] = np.maximum(cv2.GaussianBlur(P[..., 2].astype("f4"), (0, 0), 6, borderType=cv2.BORDER_REPLICATE), P[..., 2] - 0.4) if not zad else P[..., 2]
        Q = P.reshape(-1, 3)
        _K[k] = cKDTree(Q[:, :2]), Q[:, 2]
    return _K[k]


YU.pryadi = volosy
_det = Ob.Obem.detali


def _detali(s):
    D = _det(s)
    if s.who == Y and not s.tolko and not hasattr(s, "_f15"):
        for i in (2, 3):  # уши под волосами
            V = D[i][0]
            D[i] = (V * 0 + s.lic(0, 0, 0), *D[i][1:])
        s._f15 = 1
    return D


Ob.Obem.detali = _detali
