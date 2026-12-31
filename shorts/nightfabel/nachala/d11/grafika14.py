"""Проба: люди «как Вадим у ChatGPT в зеркале». Свет на лице нарисован плоскостями, одежда в два ровных тона со светлой кромкой, тело и кисти остаются объёмными.
Включается последним импортом. Голова — та же функция golovy10.vadim, из которой вырос Вадим в зеркале, вместе с её «воздухом» (vozduh)."""
import numpy as np
import golovy10 as G10, kostyum10 as K10, obem11 as Ob, kozha11 as Zh
import lesha11 as LE, yulya11 as YU, glaza13, kostyum13, yulya14
from risunok import *
from risunok import vozduh

KTO = ("vadim", LE.W, YU.W)
# тепло слева, цветной отсвет справа, сила. Краски и плотность дымки — как в зеркале (zavtra/rush/mirror.py, actor)
VOZD = dict(vadim=("ffb45c", "ff3448", 1.0), lesha=("ffb866", "f0566c", 0.80), yulya=("ffb866", "f0566c", 0.80))
ROVNO = {}


# шея короче (Андрей: «шея жирафа»), галстук затянут: узел сидит в вороте, а не висит под ним
Ob.SHEYA.update({"vadim": 5.0, LE.W: 4.0, YU.W: 4.6})
Ob.GALY["vadim"], Ob.VOROT["vadim"] = 0.0, (0.0, 0.0)

_ku14, _vo14 = Ob._odezhda_kuski, Ob._vorotnichok


def _kuski14(who, zb):
    r = _ku14(who, zb)
    if who != "vadim":
        return r
    out = []
    for P, n in r[:-2]:  # ворот застёгнут: стойка из двух половин не нужна, её край торчал чертой над узлом
        if n == "rub":  # концы воротника ниже: голова села, и они лезли на челюсть
            P = P.copy()
            P[..., 1] = np.where(P[..., 1] < 5.0, 5.0 - (5.0 - P[..., 1]) * 0.42, P[..., 1])
        out.append((P, n))
    return out


def _vorot14(who):
    P = _vo14(who)
    if who == "vadim":
        P = P.copy()
        P[..., 1] += 1.5 * np.clip((P[..., 2] + 1.5) / 4.0, 0, 1)
    return P


Ob._odezhda_kuski, Ob._vorotnichok = _kuski14, _vorot14


class _Polno(Ob._Rovno):
    """Краски света и тени в рисунке не гасятся."""

    def __init__(s, who, kk=0.45, kt=0.40):
        super().__init__(who, kk, kt)
        if who in KTO:
            s.kk, s.kt = 1.0, 1.0


Ob._Rovno = _Polno


def _vadim(p, st, sv):
    n_, G10.nosogub = G10.nosogub, lambda *a, **k: None  # складки у рта старили его на десять лет
    try:
        return G10.vadim(p, st, dict(warm=VOZD["vadim"][0], rim=VOZD["vadim"][1], k=1.0))
    finally:
        G10.nosogub = n_


def _s_vozduhom(who, gol, ax, jx):
    """Готовое лицо и поверх него тот же нарисованный свет: тепло слева, холодная грань справа, две яркие кромки."""

    def f(p, st, sv):
        F = gol(p, st, sv)
        T, J = Turn(st["yaw"], 74), 5.5 * st["mo"]
        a, b, k = VOZD[who]
        vozduh(p, F, T, a, b, k, J, 0.80, L1=T.c((-ax + 3, 10), (-ax + 9, 52), (-jx + 6, 70 + J)), L2=T.c((ax - 4, 8), (ax - 7, 38, jx + 2, 58 + J)))
        return F

    return f


G10.GOL["vadim"] = _vadim
G10.GOL[LE.W] = _s_vozduhom(LE.W, G10.GOL[LE.W], 76, 46)
G10.GOL[YU.W] = _s_vozduhom(YU.W, G10.GOL[YU.W], 68, 42)

m2 = Ob.mat2
SKIN["vadim"].update(hi="ffce97", base="efba8e", mid="d29070", shade="9a564e")
SKIN[LE.W].update(hi="ffd0a0", base="f0bc94", mid="d39474", shade="a05e56", glow="ffdca6")
SKIN[YU.W].update(hi="ffce9c", base="efb990", mid="d29272", shade="a05c54", glow="ffdaa2")
for w_ in KTO:
    b_ = SKIN[w_]["base"]
    ROVNO[w_] = m2(b_, b_, mixc(b_, "8a5058", 0.12), "6c3844", b_, mixc(b_, "8a5058", 0.08), hard=0, hiw=0.0, line=0.45, tex=1)  # объём лица почти не спорит с рисунком
    Ob.MAT[w_]["kozha"] = ROVNO[w_]
    Ob.MAT[w_]["volos"] = m2("c89a5c", "c89a5c", "8c6038", "4a2c1c", "ffe0a0", "8c6038", hard=0, hiw=0.0, line=0.45, tex=1) if w_ == "vadim" else ROVNO[w_] if w_ == LE.W else m2("a8623e", "a8623e", "74402c", "38180f", "ffc08c", "74402c", hard=0, hiw=0.0, line=0.45, tex=1)
    Ob.MAT[w_]["kist"] = m2("eeba8c", "da9c76", "a4604f", "5c2c38", "ffd09c", "ac6850", hard=0, hiw=0.0, line=0.9)
SHEYA = m2("a8604c", "94503f", "6c3040", "482030", "e09a70", "6c3040", hard=0, hiw=0.0, line=0.45)
SHEYA_D = m2("c4805e", "a8644e", "7c4048", "542834", "e8a87c", "7c4048", hard=0, hiw=0.0, line=0.45)  # днём шея светлее
yulya14.yulya13.SHEYA_M = SHEYA_D
Ob.MAT["vadim"]["tkan"] = m2("41597a", "263d5c", "111d36", "070e1e", "8fb0d0", "1a2c48", hard=0, hiw=0.0, line=0.45, tex=1)
Ob.MAT["vadim"]["rub"] = m2("d9d8d4", "a9b4c0", "64748c", "2c3850", "f0eee8", "7484a0", hard=0, hiw=0.0, line=0.45, tex=1)
Ob.MAT["vadim"]["gal"] = m2("c03c3c", "8e2235", "4a1226", "260a18", "e5785b", "6a1a2c", hard=0, hiw=0.0, line=0.45, tex=1)
Ob.MAT[YU.W]["tkan"] = m2("a98ad4", "8c70ba", "594490", "2c2050", "e4d4ff", "6c54a0", hard=0, hiw=0.0, line=0.45, tex=1)

from r5 import NJ
from kraska import ss
import math
Ob.MAT[LE.W]["tkan"] = m2("64a077", "4a8a62", "1f4438", "0e2420", "b4e4c0", "2f6650", hard=0, hiw=0.0, line=0.45, tex=1)
TKANI = np.zeros(4096, "i4")
for w_ in KTO:
    for n_ in ("tkan", "rub", "gal", "sviter"):
        if n_ in Ob.MAT[w_]:
            TKANI[Ob.MAT[w_][n_]] = 1


@NJ
def _gladko(D, dep, mid, TK, F, sg, A, B):
    """Освещённость ткани сглажена по поверхности (через край рукава не перетекает): граница тени — одна плавная линия, а не рваные зубцы."""
    H, W = D.shape
    for os_ in range(2):
        X, Y = (D, A) if os_ == 0 else (A, B)
        for y in range(H):
            for x in range(W):
                m = mid[y, x]
                Y[y, x] = X[y, x]
                if m < 0 or TK[m] == 0 or D[y, x] < 0:
                    continue
                d0 = dep[y, x]
                s = sg * F / max(d0, 0.02)
                n = int(min(72.0, 2.2 * s))
                st = 1 + n // 30
                w, a = 0.0, 0.0
                for k in range(-n, n + 1, st):
                    u, v = (x + k, y) if os_ == 0 else (x, y + k)
                    if u < 0 or v < 0 or u >= W or v >= H or mid[v, u] < 0 or TK[mid[v, u]] == 0 or X[v, u] < 0:
                        continue
                    q = abs(dep[v, u] - d0)
                    if q > 0.030:
                        continue
                    g = math.exp(-0.5 * k * k / (s * s)) * (1 - q / 0.030)
                    w += g
                    a += g * X[v, u]
                if w > 0:
                    Y[y, x] = a / w


@NJ
def _tkan(out, mid, mk, TK, MT, D, B):
    H, W = mid.shape
    for y in range(H):
        for x in range(W):
            m = mid[y, x]
            if mk[y, x] < 2 or m < 0 or TK[m] == 0 or D[y, x] < 0:
                continue
            d, e = B[y, x], D[y, x]
            t, h = ss(0.34, 0.43, d), ss(0.48, 0.98, d)
            for i in range(3):
                lt, md, sd, bk = MT[m, 0, i], MT[m, 1, i], MT[m, 2, i], MT[m, 5, i]
                q = sd + (md - sd) * t + (lt - md) * h
                o = sd + (md - sd) * ss(0.0, 0.55, e) + (lt - md) * ss(0.40, 1.0, e)
                o = o + (bk - o) * 0.55 * ss(0.0, 0.22, e) * (1 - ss(0.22, 0.62, e))
                out[y, x, 2 - i] = int(min(255.0, max(0.0, float(out[y, x, 2 - i]) * q / max(o, 1.0))) + 0.5)


TEMN = np.ones((4096, 3))  # насколько темнее красок рисунка: против пересвета (светлая кожа в зеркале не ярче 205–215)
for m_, k_ in ((ROVNO["vadim"], (0.985, 0.985, 0.985)), (ROVNO[LE.W], (0.95, 0.91, 0.90)), (Ob.MAT[YU.W]["tkan"], (0.70, 0.66, 0.74)), (Ob.MAT[LE.W]["tkan"], (0.72, 0.76, 0.74))):
    TEMN[m_] = k_


@NJ
def _temnee(out, mid, mk, K):
    H, W = mid.shape
    for y in range(H):
        for x in range(W):
            m = mid[y, x]
            if mk[y, x] >= 2 and m >= 0 and K[m, 1] != 1:
                for i in range(3):
                    out[y, x, 2 - i] = int(min(255.0, out[y, x, 2 - i] * K[m, i] + 0.5))


_graf0, _BF = Zh._graf, {}
_FOK = [2000.0]


def _graf(out, nor, dep, mid, mk, KS, MT, D):
    K = KS * (1 - TKANI)
    _graf0(out, nor, dep, mid, mk, K, MT, D)
    k = D.shape
    if k not in _BF:
        _BF[k] = np.zeros(k, "f4"), np.zeros(k, "f4")
    A, B = _BF[k]
    T = KS * TKANI
    _gladko(D, dep, mid, T, _FOK[0], 0.0220, A, B)
    _tkan(out, mid, mk, T, MT, D, B)
    _temnee(out, mid, mk, TEMN)


Zh._graf = _graf
_vkl = Zh.vkl


def vkl(mats, pyatna, kisti=()):
    """Всё, что на человеке, кроме нарисованной головы, красится ровными тонами с чёткой границей."""
    k = set(kisti)
    for w_ in KTO:
        k |= {Ob.MAT[w_][n] for n in ("tkan", "rub", "gal", "kist") if n in Ob.MAT[w_]} | {SHEYA, SHEYA_D}
    _vkl(tuple(m for m in mats if m not in ROVNO.values()), pyatna, tuple(k))


Zh.vkl = vkl
_det = Ob.Obem.detali
_BORT = {}


def BORT():
    if not _BORT:
        from forma import mat2
        _BORT["m"] = mat2("5a7ba6", "41608c", "20355c", "0e1a36", "86a4c8", "31507c", hard=0, hiw=0.10, line=0.0)
    return _BORT["m"]


def _detali(s):
    D = _det(s)
    if s.who not in KTO or s.tolko or hasattr(s, "_g14"):
        return D
    from lib import Geo
    from forma import lum

    D = list(D)
    V, N, u, T, G = D[4]
    D[4] = (V, N, np.full_like(u, -1.0), T, np.full_like(G, SHEYA if s.who == "vadim" else SHEYA_D))
    if s.who == "vadim":  # светлая кромка по краям лацканов, ворота и карманов
        g, A, c = Geo(), s.B, BORT()  # 31.12: была светящаяся нитка в 1 точку — в движении она мигала; теперь это край самой ткани
        for P, nm in Ob._forma_kostyuma(s.who, s.P)[3]:
            if nm != "tkan":
                continue
            for j in (1, -2):
                q = P[4:-4:4, j] + [0, 0, 0.20]
                g.tube([tuple(p) for p in q @ A[:3, :3].T + A[:3, 3]], 0.0026, c, 8)
        e = g.done()
        n = len(D) - 3 * len(s.arms)
        D.insert(n, (e["V"], e["N"], np.full((len(e["V"]), 2), -1.0), e["T"], e["G"]))
    s._d, s._g14 = D, 1
    return D


Ob.Obem.detali = _detali
