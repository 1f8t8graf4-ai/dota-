"""Живая кожа: свет немного проходит внутрь. Ложится поверх ../d11/kraska.py, рисунок лица не размывает.

    import kozha11 as Z
    Z.vkl({номера материалов кожи}, pyatna)   # pyatna — [(x, y, z, радиус, сила)] в мире: нос, уши, щёки, суставы пальцев

Три вещи: 1) граница света и тени мягкая, красный уходит дальше синего; 2) тонкое (пальцы, край уха) краснеет, если свет сзади:
толщина берётся из карты теней; 3) где кровь ближе к коже, там розовее. Выключить: Z.vykl()."""
import math, os
import numpy as np
import kraska
from r5 import NJ
from kraska import ss, tenavg

SIG = np.array([0.0130, 0.0052, 0.0028])  # докуда расходится свет под кожей, м: красный, зелёный, синий
TOL = np.array([0.0150, 0.0042, 0.0026])  # на какой толщине свет насквозь слабеет в e раз
SILA = [1.0, 0.46, 1.0]  # мягкая граница, свет насквозь, румянец
_k = np.arange(40) + 0.5
_a = _k * 2.399963
TP = np.stack([np.sqrt(_k / 40) * np.cos(_a), np.sqrt(_k / 40) * np.sin(_a)], 1)
KOZ, KIS, PYT = np.zeros(4096, "i4"), np.zeros(4096, "i4"), [np.zeros((0, 5))]
_B = {}


def vkl(mats, pyatna, kisti=()):
    """kisti — материалы, которые красятся как рисунок: свет и тень двумя ровными тонами."""
    KOZ[:] = 0
    KIS[:] = 0
    KIS[list(kisti)] = 1
    if os.environ.get("KOZHA", "1") != "0":
        KOZ[list(mats)] = 1
    PYT[0] = np.asarray(pyatna, "f8").reshape(-1, 5)


def vykl():
    KOZ[:] = 0
    KIS[:] = 0


@NJ
def _q(MT, m, i, df):
    """Краска кожи при освещённости df — та же, что в kraska."""
    lt, md, sd, bk = MT[m, 0, i], MT[m, 1, i], MT[m, 2, i], MT[m, 5, i]
    q = sd + (md - sd) * ss(0.0, 0.55, df)
    q += (lt - md) * ss(0.40, 1.0, df)
    return q + (bk - q) * 0.55 * ss(0.0, 0.22, df) * (1 - ss(0.22, 0.62, df))


@NJ
def _dolya(pos, nor, dep, mid, mk, KZ, L, ten, D):
    H, W = mid.shape
    for y in range(H):
        for x in range(W):
            D[y, x] = -1.0
            m = mid[y, x]
            if mk[y, x] == 0 or m < 0 or KZ[m] == 0:
                continue
            ndl = nor[y, x, 0] * L[0] + nor[y, x, 1] * L[1] + nor[y, x, 2] * L[2]
            sf = tenavg(ten, dep, nor, x, y) if ndl > -0.30 else 0.0
            D[y, x] = (0.62 * ss(-0.12, 0.90, ndl) + 0.38 * ss(0.10, 0.34, ndl)) * sf


@NJ
def _zhiv(out, pos, nor, dep, mid, mk, KZ, MT, F, L, SH, sh, D, P, SG, TL, SL, TP):
    H, W = mid.shape
    S = SH.shape[0]
    w, a = np.zeros(3), np.zeros(3)
    for y in range(H):
        for x in range(W):
            m = mid[y, x]
            if mk[y, x] < 2 or D[y, x] < 0:
                continue
            p0, p1, p2 = pos[y, x, 0], pos[y, x, 1], pos[y, x, 2]
            r = min(70.0, 2.3 * SG[0] * F / max(dep[y, x], 0.02))
            for i in range(3):
                w[i], a[i] = 1.0, D[y, x]
            for k in range(TP.shape[0]):
                X, Y = int(x + r * TP[k, 0] + 0.5), int(y + r * TP[k, 1] + 0.5)
                if X < 0 or Y < 0 or X >= W or Y >= H or D[Y, X] < 0:
                    continue
                d2 = (pos[Y, X, 0] - p0) ** 2 + (pos[Y, X, 1] - p1) ** 2 + (pos[Y, X, 2] - p2) ** 2
                for i in range(3):
                    z = math.exp(-0.5 * d2 / (SG[i] * SG[i]))
                    w[i] += z
                    a[i] += z * D[Y, X]
            ndl = nor[y, x, 0] * L[0] + nor[y, x, 1] * L[1] + nor[y, x, 2] * L[2]
            nas = ss(-0.20, 0.35, -ndl) * SL[1]
            t = 9.0
            if nas > 0:
                e = sh[4, 1]
                u = (p0 * sh[0, 0] + p1 * sh[0, 1] + p2 * sh[0, 2]) * sh[3, 0] + sh[3, 1]
                v = (p0 * sh[1, 0] + p1 * sh[1, 1] + p2 * sh[1, 2]) * sh[3, 0] + sh[3, 2]
                z = p0 * sh[2, 0] + p1 * sh[2, 1] + p2 * sh[2, 2]
                q, n = 0.0, 0
                for k in range(0, TP.shape[0], 4):
                    i, j = int(u + 0.003 * sh[3, 0] * TP[k, 0] + 0.5), int(v + 0.003 * sh[3, 0] * TP[k, 1] + 0.5)
                    if 0 <= i < S and 0 <= j < S:
                        q += min(0.2, max(e, SH[j, i] - z))
                        n += 1
                if n > 0:
                    t = q / n
            b = 0.0
            for k in range(P.shape[0]):
                d2 = (P[k, 0] - p0) ** 2 + (P[k, 1] - p1) ** 2 + (P[k, 2] - p2) ** 2
                if d2 < 9 * P[k, 3] ** 2:
                    b = max(b, P[k, 4] * math.exp(-d2 / (P[k, 3] * P[k, 3])))
            b *= SL[2]
            for i in range(3):
                c = float(out[y, x, 2 - i])
                q0, q1 = _q(MT, m, i, D[y, x]), _q(MT, m, i, a[i] / w[i])
                c *= 1 + (q1 / max(q0, 1.0) - 1) * SL[0]
                c += (255.0 if i == 0 else 96.0 if i == 1 else 62.0) * math.exp(-t / TL[i]) * nas
                c *= 1 + b * (0.060 if i == 0 else -0.225 if i == 1 else -0.175)
                out[y, x, 2 - i] = int(min(255.0, max(0.0, c)) + 0.5)


@NJ
def _graf(out, nor, dep, mid, mk, KS, MT, D):
    """Кисть как в рисунке: ровный светлый тон, ровная тень, узкий чёткий переход; лампы и затенение сцены остаются."""
    H, W = mid.shape
    for y in range(H):
        for x in range(W):
            m = mid[y, x]
            if mk[y, x] < 2 or m < 0 or KS[m] == 0 or D[y, x] < 0:
                continue
            d = D[y, x]
            t, h = ss(0.40, 0.50, d), ss(0.80, 0.88, d)
            for i in range(3):
                lt, md, sd = MT[m, 0, i], MT[m, 1, i], MT[m, 2, i]
                q = sd + (md - sd) * t + (lt - md) * h
                c = float(out[y, x, 2 - i]) * (q / max(_q(MT, m, i, d), 1.0))
                out[y, x, 2 - i] = int(min(255.0, max(0.0, c)) + 0.5)


def install(r5):
    old = r5.shade

    def shade(pos, nor, dep, mid, oid, uv, lod, mk, bias, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, *q):
        old(pos, nor, dep, mid, oid, uv, lod, mk, bias, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, *q)
        if not KOZ.any() and not KIS.any():
            return
        k = mid.shape
        if k not in _B:
            _B[k] = np.zeros(k, "f4")
        D = _B[k]
        L = np.asarray(L, "f8")
        if KIS.any():
            _dolya(pos, nor, dep, mid, mk, KIS, L, kraska._AO[k][2], D)
            _graf(out, nor, dep, mid, mk, KIS, MT, D)
        if not KOZ.any():
            return
        _dolya(pos, nor, dep, mid, mk, KOZ, L, kraska._AO[k][2], D)
        _zhiv(out, pos, nor, dep, mid, mk, KOZ, MT, float(F), L, SH, sh, D, PYT[0], SIG, TOL, np.asarray(SILA, "f8"), TP)

    r5.shade = shade


def pyatna(m):
    """Где кровь ближе: кончик носа, уши, щёки, подбородок; кончики и суставы пальцев. m — человек obem11."""
    k = float(np.linalg.norm(m.H[:3, 0]))
    out = [(*m.lic(x, y, z), r * k, s) for x, y, z, r, s in (
        (0, 36, 117, 15, 0.70), (-88, 10, -8, 24, 1.0), (88, 10, -8, 24, 1.0), (-46, 38, 78, 27, 0.60), (46, 38, 78, 27, 0.60), (0, 84, 92, 16, 0.35))]
    for a in m.arms:
        J = a["J"][:, :3]
        for f in range(5):  # у пальца три сустава: основание, середина, верхний; кончик — дальше по той же линии
            j0, j1, j2 = J[3 * f], J[3 * f + 1], J[3 * f + 2]
            ko = j2 + (j2 - j1) / max(np.linalg.norm(j2 - j1), 1e-6) * 0.017 * a["h"]
            out += [(*ko, 0.0120 * a["h"], 0.70), (*j2, 0.0100 * a["h"], 0.28), (*j1, 0.0125 * a["h"], 0.42)]
            if f:
                out.append((*j0, 0.0150 * a["h"], 0.42))
    return out
