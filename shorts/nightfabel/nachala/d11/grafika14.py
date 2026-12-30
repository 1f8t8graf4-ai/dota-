"""Проба: люди «как Вадим у ChatGPT в зеркале». Свет на лице нарисован плоскостями, одежда в два ровных тона со светлой кромкой, тело и кисти остаются объёмными.
Включается последним импортом. Голова — та же функция golovy10.vadim, из которой вырос Вадим в зеркале, вместе с её «воздухом» (vozduh)."""
import numpy as np
import golovy10 as G10, kostyum10 as K10, obem11 as Ob, kozha11 as Zh
import lesha11 as LE, yulya11 as YU, glaza13, kostyum13, yulya14
from risunok import *
from risunok import vozduh

KTO = ("vadim", LE.W, YU.W)
VOZD = dict(vadim=("ffbf78", "f0604c", 1.0), lesha=("ffd08c", "e8806c", 0.85), yulya=("ffd08c", "e8806c", 0.85))
ROVNO = {}


class _Polno(Ob._Rovno):
    """Краски света и тени в рисунке не гасятся."""

    def __init__(s, who, kk=0.45, kt=0.40):
        super().__init__(who, kk, kt)
        if who in KTO:
            s.kk, s.kt = 1.0, 1.0


Ob._Rovno = _Polno


def _vadim(p, st, sv):
    n_, G10.nosogub = G10.nosogub, lambda *a, **k: None  # складки у рта старили его на десять лет
    o = G10.vozduh  # холодная дымка поверх лица слабее, чем в зеркале под дождём: там она делала кожу серой
    G10.vozduh = lambda p_, C, T, warm, rim, k=1.0, jaw=0.0, a=1.0, **q: o(p_, C, T, warm, rim, k, jaw, 0.62, **q)
    try:
        return G10.vadim(p, st, dict(warm=VOZD["vadim"][0], rim=VOZD["vadim"][1], k=1.25))
    finally:
        G10.vozduh, G10.nosogub = o, n_


def _s_vozduhom(who, gol, ax, jx):
    """Готовое лицо и поверх него тот же нарисованный свет: тепло слева, холодная грань справа, две яркие кромки."""

    def f(p, st, sv):
        F = gol(p, st, sv)
        T, J = Turn(st["yaw"], 74), 5.5 * st["mo"]
        a, b, k = VOZD[who]
        vozduh(p, F, T, a, b, k, J, 0.42, L1=T.c((-ax + 3, 10), (-ax + 9, 52), (-jx + 6, 70 + J)), L2=T.c((ax - 4, 8), (ax - 7, 38, jx + 2, 58 + J)))
        return F

    return f


G10.GOL["vadim"] = _vadim
G10.GOL[LE.W] = _s_vozduhom(LE.W, G10.GOL[LE.W], 76, 46)
G10.GOL[YU.W] = _s_vozduhom(YU.W, G10.GOL[YU.W], 68, 42)

m2 = Ob.mat2
SKIN["vadim"].update(base="f6be8c", hi="ffd49c", mid="e09a74")
for w_ in KTO:
    b_ = SKIN[w_]["base"]
    ROVNO[w_] = m2(b_, b_, mixc(b_, "8a5058", 0.30), "6c3844", b_, mixc(b_, "8a5058", 0.20), hard=0, hiw=0.0, line=0.45, tex=1)  # объём лица почти не спорит с рисунком
    Ob.MAT[w_]["kozha"] = ROVNO[w_]
    Ob.MAT[w_]["volos"] = m2("c89a5c", "c89a5c", "8c6038", "4a2c1c", "ffe0a0", "8c6038", hard=0, hiw=0.0, line=0.45, tex=1) if w_ == "vadim" else ROVNO[w_] if w_ == LE.W else m2("a8623e", "a8623e", "74402c", "38180f", "ffc08c", "74402c", hard=0, hiw=0.0, line=0.45, tex=1)
    Ob.MAT[w_]["kist"] = m2("f8cc9c", "eab088", "b8705c", "6c3844", "ffe4b8", "c07c64", hard=0, hiw=0.0, line=0.9)
SHEYA = m2("c8866a", "ac6654", "7c3c48", "5a2834", "ffc890", "7c3c48", hard=0, hiw=0.0, line=0.45)
SHEYA_D = m2("e2a688", "cc8c70", "a4645c", "6c3844", "ffd8b0", "a4645c", hard=0, hiw=0.0, line=0.45)  # днём шея светлее
yulya14.yulya13.SHEYA_M = SHEYA_D
Ob.MAT["vadim"]["tkan"] = m2("4c78aa", "34587f", "182c48", "0a1628", "b4d4ec", "20385a", hard=0, hiw=0.0, line=0.45, tex=1)
Ob.MAT["vadim"]["rub"] = m2("f6f0e6", "d4d4dc", "8c90a8", "3c4460", "ffffff", "a0a4bc", hard=0, hiw=0.0, line=0.45, tex=1)
Ob.MAT["vadim"]["gal"] = m2("d8483c", "b02c30", "5c141c", "2c080e", "ff9880", "7c1c24", hard=0, hiw=0.0, line=0.45, tex=1)
Ob.MAT[YU.W]["tkan"] = m2("a98ad4", "8c70ba", "594490", "2c2050", "e4d4ff", "6c54a0", hard=0, hiw=0.0, line=0.45, tex=1)

_vkl = Zh.vkl


def vkl(mats, pyatna, kisti=()):
    """Всё, что на человеке, кроме нарисованной головы, красится ровными тонами с чёткой границей."""
    k = set(kisti)
    for w_ in KTO:
        k |= {Ob.MAT[w_][n] for n in ("tkan", "rub", "gal", "kist") if n in Ob.MAT[w_]} | {SHEYA, SHEYA_D}
    _vkl(tuple(m for m in mats if m not in ROVNO.values()), pyatna, tuple(k))


Zh.vkl = vkl
_det = Ob.Obem.detali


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
        g, A, c = Geo(), s.B, lum("9cc0e8", 0.0)
        for P, nm in Ob._forma_kostyuma(s.who, s.P)[3]:
            if nm != "tkan":
                continue
            for j in (1, -2):
                q = P[4:-4:4, j] + [0, 0, 0.10]
                g.tube([tuple(p) for p in q @ A[:3, :3].T + A[:3, 3]], 0.0011, c, 6)
        e = g.done()
        n = len(D) - 3 * len(s.arms)
        D.insert(n, (e["V"], e["N"], np.full((len(e["V"]), 2), -1.0), e["T"], e["G"]))
    s._d, s._g14 = D, 1
    return D


Ob.Obem.detali = _detali
