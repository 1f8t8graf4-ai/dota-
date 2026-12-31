"""Юля в новом виде финала: уши чистой кожей, волосы широкими прядями, свитшот со складками и резинками, бейдж волонтёра.
Подключать после yulya13 и glaza13. Бейдж — отдельная вещь: beydzh() рисует лист, nadet(m) отдаёт сетку и место на груди."""
from math import pi
import numpy as np, cv2, skia
import kostyum10 as K10, obem11 as Ob
import yulya11 as YU, yulya13, glaza13
from forma import *
from risunok import *
import kit

W = YU.W
K10.MK[W].update(w=0.86, W=13.6)
YU.TK.update(hi="a98fd2", base="9a80c6", mid="8c72b8", shade="6c549c")  # рисунок свитшота темнее: на свету он выгорал в белый
Ob.MAT[W]["tkan"] = Ob.mat2("a68bcf", "8f74ba", "644e96", "30235a", "f0e4ff", "7e64b0", hard=0, hiw=0.04, line=0.28, tex=1)
Ob.MAT[W]["rub"] = Ob.mat2("a98cd2", "9074bc", "604a92", "30235a", "f0e4ff", "7458a4", hard=0, hiw=0.04, line=0.45)
yulya13.SHEYA_M = Ob.mat2("efc4a8", "e0ae92", "a06a64", "8c5248", "ffeedc", "c88c7a", hard=0, hiw=0.06, line=0.08)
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
    return z * 0.8 + kosy(x, y)


def kosy(x, y):
    """Вязка: коса посередине груди и по бокам, рядом с ними узкие рубчики."""
    s = Ob._s
    z = np.zeros_like(x)
    for x0, faz in ((-0.4, 0.0), (-9.6, 1.6), (9.9, 1.6)):
        d = x - x0
        f = 2 * np.pi * y / 6.4 + faz
        a, b = d - 0.86 * np.sin(f), d + 0.86 * np.sin(f)
        ha, hb = np.sqrt(np.clip(1 - (a / 0.98) ** 2, 0, 1)) * (0.62 + 0.24 * np.cos(f)), np.sqrt(np.clip(1 - (b / 0.98) ** 2, 0, 1)) * (0.62 - 0.24 * np.cos(f))
        z += 0.80 * np.maximum(ha, hb) - 0.16 * np.exp(-(((np.abs(d) - 2.1) / 0.28) ** 2))
        z += 0.30 * np.exp(-(((np.abs(d) - 2.75) / 0.30) ** 2))
    return z * s(11.5, 14.5, y)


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
    # 31.12: край резинки садится на само запястье (по его сечению при любом изгибе): раньше торчало широкое рваное кольцо с дырой
    n = 192
    t = np.linspace(0, 2 * pi, n, endpoint=False)
    u = Ob.un(a["R"][:, 2] - f * (a["R"][:, 2] @ f))
    w = np.cross(f, u)
    D = (a["V"][np.unique(a["T"])] - a["W"]) / k
    z_ = D @ f
    D = D[(z_ > -0.030) & (z_ < -0.010)]
    x, y = D @ u, D @ w
    fi, ra = np.arctan2(y, x) % (2 * pi), np.hypot(x, y)
    b = np.full(36, np.nan)
    for q in range(36):
        d = np.abs((fi - (q + 0.5) * pi / 18 + pi) % (2 * pi) - pi) < 0.16
        if d.any():
            b[q] = np.quantile(ra[d], 0.97)
    b = np.where(np.isnan(b), 0.027, b).clip(0.018, 0.036)
    b = np.convolve(np.r_[b[-3:], b, b[:3]], np.array([1, 2, 3, 2, 1]) / 9.0, "same")[3:-3]
    zap = np.interp(t, (np.arange(38) - 0.5) * pi / 18, np.r_[b[-1], b, b[0]])
    V = []
    for z, q, m, dr, rb in ((-0.062, 0.86, 0, 0, 0), (-0.060, 1.02, 0, 0, 1), (-0.054, 1.05, 0, 0, 1), (-0.040, 1.02, 0.15, 0.0030, 1), (-0.026, 1.0, 0.50, 0.0030, 1), (-0.014, 1.0, 0.85, 0.0030, 0.9), (-0.007, 1.0, 1, 0.0030, 0.6),
                            (-0.0045, 1.0, 1, 0.0022, 0.3), (-0.0040, 1.0, 1, 0.0010, 0), (-0.0060, 1.0, 1, -0.0010, 0), (-0.020, 1.0, 1, -0.0040, 0)):
        e = ((0.0372 * q * np.hypot(np.cos(t) * 0.92, np.sin(t))) * (1 - m) + (zap + dr) * m + 0.0007 * rb * np.cos(32 * t)) * k
        V.append(a["W"] + f * (z - 0.010) * k + e[:, None] * (np.outer(np.cos(t), u) + np.outer(np.sin(t), w)))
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
REMESH = mat2("dce8f4", "a8bcd0", "5c6c84", "2c3850", "ffffff", "b8cce0", hard=0, hiw=0.8, line=0.2)
BW, BH = 0.074, 0.050


def beydzh(c, yaz="ru"):
    """Карточка 74 × 50 миллиметров."""
    a, b = SLOVA[yaz]
    c.drawPath(rr(0, 0, 74, 50, 5), pt("fbf8f0"))
    c.save(), c.clipPath(rr(0, 0, 74, 50, 5), skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeWH(74, 16), pt("2c9c94"))
    c.restore()
    lab(c, a, 37, 8.2, 9.5 * min(1, 62 / lwid(a, 9.5, BLACK())), BLACK(), pt("ffffff"))
    c.drawRect(skia.Rect.MakeXYWH(0, 15.4, 74, 0.6), pt("1c6c68"))
    c.drawPath(ell(66.5, 43.5, 4.6, 4.6), pt("ffc83c")), c.drawPath(ell(66.5, 43.5, 4.6, 4.6), pt("a86c14", 1, 0.4))  # наклейка: смайлик с красным носом
    for e in (-1, 1):
        c.drawPath(ell(66.5 + e * 1.6, 42.4, 0.5, 0.9), pt("3c2410"))
    c.drawPath(ell(66.5, 44.0, 0.95, 0.95), pt("e83028")), c.drawPath(kit.curve([(63.8, 44.6), (65.0, 46.5), (68.0, 46.5), (69.2, 44.6)]), pt("3c2410", 1, 0.5))
    lab(c, "Детская больница", 29.0, 45.2, 3.6, BOLD(), pt("5c6880"))
    lab(c, b, 37, 30.5, 25 * min(1, 58 / lwid(b, 25, BLACK())), BLACK(), pt("28304c"))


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
    m.beydzh = M
    g = Geo()
    rbox(g, (0, 0, 0), (BW + 0.002, BH + 0.002, 0.0030), 0.0012, ZAZH, M, n=2)
    g.face([tuple((M @ np.r_[a, b, 0.0017, 1])[:3]) for a, b in ((-BW / 2, -BH / 2), (BW / 2, -BH / 2), (BW / 2, BH / 2), (-BW / 2, BH / 2))], BEYM, tx.full("бейдж"))
    rbox(g, (0, BH / 2 - 0.0010, 0.0022), (0.0090, 0.0150, 0.0008), 0.0003, REMESH, M, n=1)
    g.lathe([(0, 0.0010), (0.0022, 0.0008), (0.0030, 0.0)], ZAZH, M @ T_(0, BH / 2 - 0.0045, 0.0026), 20, 50)
    rbox(g, (0, BH / 2 + 0.0095, 0.0018), (0.0150, 0.0110, 0.0040), 0.0014, ZAZH, M, n=2), rbox(g, (0, BH / 2 + 0.0165, 0.0040), (0.0120, 0.0060, 0.0024), 0.0010, ZAZH, M, n=2)
    g.lathe([(0, 0.0012), (0.0016, 0.0010), (0.0020, 0.0)], ZAZH, M @ T_(0, BH / 2 + 0.0095, 0.0036), 16, 50)
    X.add(g.done())
