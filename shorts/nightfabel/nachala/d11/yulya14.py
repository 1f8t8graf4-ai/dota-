"""Юля в новом виде финала: уши чистой кожей, волосы широкими прядями, свитшот со складками и резинками, бейдж волонтёра.
Подключать после yulya13 и glaza13. Бейдж — отдельная вещь: beydzh() рисует лист, nadet(m) отдаёт сетку и место на груди."""
from math import pi
import numpy as np, cv2, skia
import kostyum10 as K10, obem11 as Ob
import yulya11 as YU, yulya13, glaza13
from forma import *
from risunok import *

W = YU.W
K10.MK[W].update(w=0.86, W=13.6)
YU.TK.update(hi="a98fd2", base="9a80c6", mid="8c72b8", shade="6c549c")  # рисунок свитшота темнее: на свету он выгорал в белый
Ob.MAT[W]["tkan"] = Ob.mat2("a68bcf", "8f74ba", "644e96", "30235a", "f0e4ff", "7e64b0", hard=0, hiw=0.04, line=0.28, tex=1)
Ob.MAT[W]["rub"] = Ob.mat2("a98cd2", "9074bc", "604a92", "30235a", "f0e4ff", "7458a4", hard=0, hiw=0.04, line=0.45)
Ob.MAT[W]["kist"] = Ob.mat2("f4cbb0", "e9b699", "c88c7c", "8c5248", "ffeedc", "d69a88", hard=0, hiw=0.0, line=0.60)
Ob.MAT[W]["kozha"] = Ob.mat2("f4cbb0", "e9b699", "c88c7c", "8c5248", "ffeedc", "d69a88", hard=0, hiw=0.10, line=0.10, tex=1)
yulya13.SHEYA_M = Ob.mat2("ecbea2", "dea88c", "b87e70", "8c5248", "ffeedc", "c88c7a", hard=0, hiw=0.06, line=0.08)
Ob.MAT[W]["volos"] = Ob.mat2("b87448", "8c5236", "42231c", "241010", "ffcc98", "6c3c2a", hard=0, hiw=0.22, line=0.14, tex=1)
_K, _T0 = {}, Pero.T


def _golova(p, st, sv):
    """То же лицо, но светлые пряди шире и мягче: тонкие читались царапинами."""
    def T(s, col, w, *z, t0=0.0, t1=0.0, a=1.0):
        if col in ("e0a070", "e8ac7a", "a8684a"):
            col, w, a = "c8845a", 6.5, 0.42
        elif col in ("4a2620", "3c1e1c"):
            w, a = 3.4, 0.45
        return _T0(s, col, w, *z, t0=t0, t1=t1, a=a)

    Pero.T = T
    try:
        return _g(p, st, sv)
    finally:
        Pero.T = _T0


_g = Ob.G10.GOL[W]
Ob.G10.GOL[W] = _golova


def skladki(x, y):
    """Свитшот: мягкие складки от подмышек к середине, напуск над резинкой."""
    s = Ob._s
    z = np.zeros_like(x)
    for x0, y0, x1, y1, w, k in ((-12.0, 17, -3.0, 25, 1.6, 0.50), (-12.5, 21, -4.5, 33, 1.7, 0.46), (12.0, 17, 3.0, 26, 1.6, 0.52), (12.5, 22, 5.0, 35, 1.7, 0.46), (-11.5, 38, -4.0, 45, 1.6, 0.40), (11.5, 40, 3.5, 48, 1.7, 0.42), (-6.0, 46, -7.5, 60, 1.6, 0.36), (5.5, 48, 7.0, 61, 1.6, 0.36)):
        L = np.hypot(x1 - x0, y1 - y0)
        cx, cy = (x1 - x0) / L, (y1 - y0) / L
        u, t = (x - x0) * cx + (y - y0) * cy, -(x - x0) * cy + (y - y0) * cx
        t = t + 0.8 * np.sin(u * 0.22 + x0)
        e = s(-1, L * 0.25, u) * (1 - s(L * 0.55, L * 1.05, u))
        z += k * e * (np.exp(-((t / w) ** 2)) - 0.75 * np.exp(-(((t - 1.75 * w) / (1.1 * w)) ** 2)))
    return z


_forma, _r0, _det0, _ruk0 = Ob._forma_kostyuma, Ob.Obem._ruka, Ob.Obem.detali, Ob._rukav


def _forma_k(who, P):
    if who != W:
        return _forma(who, P)
    k = P.get("ty", 62)
    if k not in _K:
        r = _forma(who, P)
        Pf = r[0].copy()
        N = Ob._norm(cv2.GaussianBlur(Pf.astype("f4"), (0, 0), 3, borderType=cv2.BORDER_REPLICATE).astype("f8"))
        if N[150, 110, 2] < 0:
            N = -N
        kr = Ob._s(0.0, 0.25, 1 - np.abs(np.linspace(-1, 1, Pf.shape[1])[None]))
        _K[k] = (Pf + N * (skladki(Pf[..., 0], Pf[..., 1]) * kr)[..., None], *r[1:])
    return _K[k]


def _ruka(s, sd, Wr, ps, fing, back, stol, pole, h, r):
    if s.who != W:
        return _r0(s, sd, Wr, ps, fing, back, stol, pole, h, r)
    at = s.at  # свитшот свободный: рукав начинается выше и шире и накрывает плечо, иначе видно кукольный шарнир
    s.at = lambda x, y, z: at(x + sd * (0.9 if sd > 0 else -0.6), y - (3.4 if sd > 0 else 0.6), z)
    try:
        a = _r0(s, sd, Wr, ps, fing, back, stol, pole, h * 0.90, (0.0560, 0.0480, 0.0350) if sd > 0 else (0.0500, 0.0450, 0.0345))
    finally:
        del s.at
    f, k = Ob.un(a["W"] - a["E"]), s.k  # резинка рукава рубчиком вместо белой манжеты
    t = np.linspace(0, 2 * pi, 96, endpoint=False)
    u = Ob.un(a["R"][:, 2] - f * (a["R"][:, 2] @ f))
    w = np.cross(f, u)
    V = []
    for z, q in ((-0.062, 0.86), (-0.060, 1.02), (-0.054, 1.06), (-0.030, 1.00), (-0.010, 0.98), (-0.004, 0.94), (-0.006, 0.82), (-0.020, 0.78)):
        e = 0.0372 * q * k * (1 + 0.030 * np.sign(np.sin(24 * t)) * np.abs(np.sin(24 * t)) ** 0.6)
        V.append(a["W"] + f * (z - 0.010) * k + e[:, None] * (np.outer(np.cos(t) * 0.92, u) + np.outer(np.sin(t), w)))
    a["man"] = np.array(V)
    return a


def _detali(s):
    if s.who != W:
        return _det0(s)
    o, Ob.UHO_CHISTO = Ob.UHO_CHISTO, True
    try:
        return _det0(s)
    finally:
        Ob.UHO_CHISTO = o


Ob._forma_kostyuma, Ob.Obem._ruka, Ob.Obem.detali = _forma_k, _ruka, _detali

# ворот свитшота: тот же валик, но ниже и рубчиком
_vor = Ob._vorotnichok


def _vorot(who):
    if who != W:
        return _vor(who)
    if "ворот" not in _K:
        P = _vor(who)
        c = P.mean(0, keepdims=True)
        t = np.linspace(0, 2 * pi, 4 * P.shape[1], endpoint=False)
        i = np.arange(P.shape[1])
        P = np.stack([np.stack([np.interp(t, np.linspace(0, 2 * pi, P.shape[1] + 1), np.r_[P[a, i, b], P[a, 0, b]]) for b in range(3)], -1) for a in range(P.shape[0])])
        c = P.mean(0, keepdims=True)
        _K["ворот"] = c + (P - c) * np.array([0.70, 0.86, 0.70]) * (1 + 0.045 * np.sin(76 * t))[None, :, None]
    return _K["ворот"]


Ob._vorotnichok = _vorot

# ------------------------------------------------------------ бейдж
SLOVA = dict(ru=("ВОЛОНТЁР", "ЮЛЯ"), de=("EHRENAMT", "JULIA"), en=("VOLUNTEER", "JULIA"))
BEY = lum("ffffff", 0.0, tex=1)
BEYM = mat2("ffffff", "ece8e0", "9a98a8", "4c5068", "ffffff", "b8b8c8", hard=0, hiw=0.5, line=0.30, tex=1)
ZAZH = mat2("e8ecf4", "a8b0c0", "4c5468", "20283c", "ffffff", "8890a4", hard=0, hiw=1.0, line=0.35)
BW, BH = 0.074, 0.050


def beydzh(c, yaz="ru"):
    """Карточка 74 × 50 миллиметров."""
    a, b = SLOVA[yaz]
    c.drawPath(rr(0, 0, 74, 50, 5), pt("fbf8f0"))
    c.save(), c.clipPath(rr(0, 0, 74, 50, 5), skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeWH(74, 16), pt("2c9c94"))
    c.restore()
    lab(c, a, 37, 8.2, 9.5 * min(1, 62 / lwid(a, 9.5, BLACK())), BLACK(), pt("ffffff"))
    lab(c, b, 37, 32.5, 25 * min(1, 58 / lwid(b, 25, BLACK())), BLACK(), pt("28304c"))


def nadet(m, tx, X):
    """Бейдж на груди справа от зрителя: лежит на ткани, наклонён по ней, сверху зажим."""
    Pf = Ob._forma_kostyuma(W, m.P)[0]
    x, y = 6.6, 24.5
    d = np.hypot(Pf[..., 0] - x, Pf[..., 1] - y)
    i = np.unravel_index(int(np.argmin(d)), d.shape)
    q = Pf[max(0, i[0] - 22) : i[0] + 22, max(0, i[1] - 14) : i[1] + 14].reshape(-1, 3)
    c = q.mean(0)
    _, _, vt = np.linalg.svd(q - c)
    A = m.B[:3, :3]
    n = Ob.un(np.linalg.inv(A).T @ (vt[2] * np.sign(vt[2][2])))
    p = A @ np.array([x, y, float(q[:, 2].max())]) + m.B[:3, 3] + n * 0.003
    vv = -A[:, 1] / np.linalg.norm(A[:, 1])
    vv = Ob.un(vv - n * (vv @ n) + 0.05 * A[:, 0] / np.linalg.norm(A[:, 0]))
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = np.cross(vv, n), vv, n, p
    g = Geo()
    rbox(g, (0, 0, 0), (BW + 0.002, BH + 0.002, 0.0030), 0.0012, ZAZH, M, n=2)
    g.face([tuple((M @ np.r_[a, b, 0.0017, 1])[:3]) for a, b in ((-BW / 2, -BH / 2), (BW / 2, -BH / 2), (BW / 2, BH / 2), (-BW / 2, BH / 2))], BEYM, tx.full("бейдж"))
    rbox(g, (0, BH / 2 + 0.004, 0.001), (0.016, 0.014, 0.005), 0.0015, ZAZH, M, n=2)
    X.add(g.done())
