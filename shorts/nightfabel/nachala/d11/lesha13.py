"""Лёша, тело девятилетнего. Подключать после lesha11: лицо и маска прежние, меняются торс, руки, кисти и рубашка.
Раньше ему уменьшали только ширину, а длина торса и рук оставалась взрослой: выходило длинное узкое тело с мужскими кистями."""
from math import pi
import numpy as np, cv2
import kostyum10 as K10, kist10, obem11 as Ob
import lesha11 as LE
from risunok import *

W = LE.W
KY, KR = 0.80, 0.80  # торс и руки короче взрослых во столько раз
KISTI = 0.80  # кисть меньше заказанной сценой
K10.MK[W].update(w=0.88, W=14.2, n=4.3)  # плечи чуть шире прежних, шея тоньше
Ob.SHEYA[W] = 2.0

SKIN[W].update(crease="f4c6b0", line="c08c80")  # складки у глаз и рта почти в цвет кожи: у ребёнка их нет
M_ = Ob.MAT[W]
M_["kozha"] = M_["volos"] = Ob.mat2("fbd6bf", "f2c3a9", "d79a88", "b87c70", "ffeadb", "e0a896", hard=0, hiw=0.10, line=0.10, tex=1)
M_["kist"] = Ob.mat2("fbd6bf", "f2c3a9", "dc9f8c", "b06e60", "ffeadb", "e4a896", hard=0, hiw=0.0, line=0.55)
M_["nogot"] = Ob.mat2("ffe4d8", "f8cdbd", "dfa394", "c08070", "fff4ec", "ecb4a4", hard=0, hiw=0.10, line=0.18)
M_["tkan"] = Ob.mat2("64a077", "4a8a62", "1f4438", "0e2420", "b4e4c0", "2f6650", hard=0, hiw=0.05, line=0.30, tex=1)

# ------------------------------------------------------------ тело
_init, _ruka0, _rukav0, _kp = Ob.Obem.__init__, Ob.Obem._ruka, Ob._rukav, Ob.kist_prost
_DK = {}


def _nov(s, who, *a, **k):
    _init(s, who, *a, **k)
    if who == W:
        s.B = s.B.copy()
        s.B[:3, 1] *= KY  # голова уже посажена, ниже подбородка всё короче


def kist_det(ps):
    """Детская кисть: те же позы, пальцы короче и тоньше, косточек и сухожилий нет."""
    k = ps if isinstance(ps, str) else tuple((a, round(float(b), 2)) for a, b in ps if b > 1e-2)
    if k not in _DK:
        L = [(k, 1.0)] if isinstance(k, str) else k
        w = sum(b for _, b in L)
        V, J, N = kist10.sobrat({nm: sum(np.array(kist10.POZY[a][nm], "f8") * (b / w) for a, b in L) for nm in ("thumb",) + kist10.FING}, 0.90, 0.98)
        _kp("open2")  # соседство точек лежит в общем складе
        A, P = Ob._PK["A"], V.copy()
        for _ in range(60):
            P = P + 0.60 * (A @ P - P)
            P = P - 0.618 * (A @ P - P)
        _DK[k] = P * [0.90, 1, 0.94], np.concatenate([J[:, :3] * [0.90, 1, 0.94], J[:, 3:6] * [0.90, 1, 0.94]], 1), N
    return _DK[k]


def _rukav_d(S, E, Wr, r, k=1.0, vn=(0, 0, 1.0)):
    """Рукав велик: свободный, с глубокими заломами на локте и двойным подворотом."""
    P, C, rad = _rukav0(S, E, Wr, r, k, vn)
    n, m = P.shape[:2]
    c = P.mean(1, keepdims=True)
    s = np.linspace(0, 1, n)[:, None]
    a = np.linspace(0, 2 * pi, m, endpoint=False)[None]
    d = 0.055 * np.sin(17 * s + 1.3 * np.sin(a) + 0.6) * np.clip(np.cos(a - 1.0) + 0.4, 0, 1) + 0.045 * np.sin(31 * s + 2.0 * np.sin(a + 0.8)) * np.clip(np.cos(a + 1.4) + 0.2, 0, 1)
    d *= np.clip(s * 6, 0, 1) * np.clip((1 - s) * 7, 0, 1)
    return c + (P - c) * (1 + d)[..., None], C, rad


def _ruka(s, sd, Wr, ps, fing, back, stol, pole, h, r):
    if s.who != W:
        return _ruka0(s, sd, Wr, ps, fing, back, stol, pole, h, r)
    o = Ob.LU, Ob.LF, Ob.kist_prost, Ob._rukav
    Ob.LU, Ob.LF, Ob.kist_prost, Ob._rukav = o[0] * KR, o[1] * KR, kist_det, _rukav_d
    try:
        a = _ruka0(s, sd, Wr, ps, fing, back, stol, pole, h * KISTI, (r[0], r[1], 0.0335))
    finally:
        Ob.LU, Ob.LF, Ob.kist_prost, Ob._rukav = o
    # подворот вместо белой манжеты: два витка той же рубашки
    f, k = un(a["W"] - a["E"]), s.k
    t = np.linspace(0, 2 * pi, 48, endpoint=False)
    u = un(a["R"][:, 2] - f * (a["R"][:, 2] @ f))
    w = np.cross(f, u)
    R0 = 0.0425
    V = []
    for z, q in ((-0.058, 0.80), (-0.057, 1.02), (-0.052, 1.09), (-0.040, 1.11), (-0.033, 1.07), (-0.031, 1.02), (-0.029, 1.08), (-0.020, 1.12), (-0.010, 1.09), (-0.006, 1.02), (-0.006, 0.90), (-0.020, 0.80)):
        e = 1 + 0.025 * np.sin(3 * t + 40 * z)
        V.append(a["W"] + f * (z - 0.012) * k + (q * R0 * k * e)[:, None] * (np.outer(np.cos(t) * 0.94, u) + np.outer(np.sin(t), w)))
    a["man"] = np.array(V)
    return a


un = Ob.un
Ob.Obem.__init__, Ob.Obem._ruka = _nov, _ruka

# ------------------------------------------------------------ рубашка
_forma = Ob._forma_kostyuma
_KF = {}


def skladki(x, y):
    """Свободная рубашка: длинные мягкие складки от плеч, сборка по бокам, заломы у пояса. x, y — единицы костюма."""
    s = Ob._s
    z = np.zeros_like(x)
    for x0, y0, x1, y1, w, k in ((-11.5, 11, -7.0, 40, 1.5, 0.62), (11.8, 11, 8.5, 36, 1.6, 0.66), (-4.5, 26, -9.5, 58, 1.7, 0.58), (6.0, 28, 10.5, 60, 1.7, 0.60), (3.2, 40, 5.0, 66, 1.4, 0.42), (-13.5, 24, -10.5, 50, 1.3, 0.55), (13.0, 30, 12.0, 58, 1.3, 0.50)):
        L = np.hypot(x1 - x0, y1 - y0)
        cx, cy = (x1 - x0) / L, (y1 - y0) / L
        u, t = (x - x0) * cx + (y - y0) * cy, -(x - x0) * cy + (y - y0) * cx
        t = t + 0.9 * np.sin(u * 0.16 + x0)
        e = s(-1, L * 0.30, u) * (1 - s(L * 0.60, L * 1.05, u))
        z += k * e * (np.exp(-((t / w) ** 2)) - 0.75 * np.exp(-(((t - 1.75 * w) / (1.1 * w)) ** 2)))
    for y0, k, f in ((47, 0.30, 0.0), (54, 0.36, 1.4), (61, 0.30, 2.6)):
        z += k * np.exp(-(((y - y0 - 1.6 * np.sin(x * 0.33 + f)) / 1.5) ** 2)) * s(4, 10, np.abs(x))
    return z


def _forma_k(who, P):
    if who != W:
        return _forma(who, P)
    k = (P.get("ty", 62),)
    if k not in _KF:
        r = _forma(who, P)
        Pf = r[0].copy()
        N = Ob._norm(cv2.GaussianBlur(Pf.astype("f4"), (0, 0), 3, borderType=cv2.BORDER_REPLICATE).astype("f8"))
        if N[150, 110, 2] < 0:
            N = -N
        S = np.linspace(-1, 1, Pf.shape[1])[None]
        kr = Ob._s(0.0, 0.25, 1 - np.abs(S))
        Pf = Pf + N * (skladki(Pf[..., 0] / 0.88, Pf[..., 1]) * kr)[..., None]
        _KF[k] = (Pf, *r[1:])
    return _KF[k]


Ob._forma_kostyuma = _forma_k
_det = Ob.Obem.detali


def _detali(s):
    if s.who != W or s.tolko or hasattr(s, "_l13"):
        return _det(s)
    D = _det(s)
    V, N, u, T, G = D[6]  # перёд рубашки: клетка гнётся вместе со складками
    x, y = (u[:, 0] - Ob.TOX) / Ob.TT + Ob.TB[0], (u[:, 1] - Ob.HOY) / Ob.TT + Ob.TB[1]
    e = 0.35
    gx, gy = (skladki((x + e) / 0.88, y) - skladki((x - e) / 0.88, y)) / (2 * e), (skladki(x / 0.88, y + e) - skladki(x / 0.88, y - e)) / (2 * e)
    u = u.copy()
    gx, gy = np.clip(gx, -0.55, 0.55), np.clip(gy, -0.55, 0.55)
    u[:, 0] += 0.75 * gx * Ob.TT
    u[:, 1] += (0.60 * gy + 0.5 * np.sin(x * 0.30 + 0.8) + 0.9 * np.maximum(np.abs(x) - 8, 0) * 0.16) * Ob.TT  # к бокам полосы опускаются: ткань висит
    D[6] = (V, N, u, T, G)
    n = len(D) - 3 * len(s.arms)
    for i in range(len(s.arms)):  # подворот в клетку
        V, N, u, T, G = D[n + 3 * i + 1]
        m = 48
        j = np.arange(len(V))
        a, b = (j % m) / m, (j // m)
        u = np.stack([(-9 + 18 * np.abs(2 * a - 1) - Ob.TB[0]) * Ob.TT + Ob.TOX, (24 + 1.5 * b - Ob.TB[1]) * Ob.TT + Ob.HOY], 1)
        D[n + 3 * i + 1] = (V, N, u, T, np.full_like(G, M_["tkan"]))
    s._l13 = 1
    return D


Ob.Obem.detali = _detali


# ------------------------------------------------------------ лицо: рисунок прежний, без старческих складок у носа и бугра вокруг рта
_rel = Ob._relef


def _relef(x, y, J=0.0, who="shef"):
    z = _rel(x, y, J, who)
    if who != W:
        return z
    a, b, g, S_ = np.abs(x * 1.04), np.where(y > 0, y * 1.08, y) - 2, Ob._g, Ob._s
    z = z + 0.40 * 2.4 * np.exp(-(((a - (19 + 15 * S_(30, 66, b))) / 4.0) ** 2)) * S_(28, 38, b) * (1 - S_(62, 76, b))
    z -= 0.40 * 4.0 * g(a, b, 0, 58 + J * 0.3, 27, 15) + 0.40 * 4.5 * g(a, b, 0, 89 + J, 21, 11)
    return z + 1.6 * g(np.abs(x), y, 40, 38, 20, 16)  # щёки полнее


Ob._relef = _relef


# ------------------------------------------------------------ штаны: рубашка короче кадра, под ней должно быть тело
SHT = Ob.mat2("8c96b8", "5c6688", "2a3150", "141830", "d0d8f4", "4a5478", hard=0, hiw=0.05, line=0.30)


def shtany():
    if "штаны" not in _KF:
        import nogi11 as N11
        from lib import Geo

        g = Geo()
        for i, s in enumerate((-1, 1)):
            N11.shtanina(g, [(s * 0.034, 0.0, 0.72), (s * 0.042, 0.0, 0.60), (s * 0.048, 0.0, 0.40), (s * 0.050, 0.0, 0.25), (s * 0.052, 0.0, 0.10)], SHT, r=(0.055, 0.052, 0.050, 0.054), seed=i)
        _KF["штаны"] = g.done()
    return _KF["штаны"]
