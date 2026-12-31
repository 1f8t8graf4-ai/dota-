"""Кисти для вида «как Вадим у ChatGPT». Прежние: пальцы укорочены до 0,86 и утолщены в 1,16 (kist10), косточки стёрты (obem11.kist_prost), край тени — порог по шумной карте теней.
Здесь: свои пропорции; краска как рисунок — тёплый переход от запястья к кончикам, тень одной ровной плоскостью, тонкие блики по пальцам, ногти и складки на суставах.
Подключать последним, после grafika14. Работает для всех людей: у каждого свой набор красок (KR)."""
import math
import numpy as np
from scipy import sparse
import kist10, kist, obem11 as Ob, kraska, go, kozha11 as Zh
import grafika14 as GR
from r5 import NJ
from kraska import ss

kist10.sobrat.__defaults__ = (0.965, 1.03)
kist10.TOLB = 1.02
KTO = ("vadim", "ty", "muzh", "maks", "lesha", "yulya")
hx = lambda s: [int(s[i : i + 2], 16) for i in (0, 2, 4)]
# свет: запястье, середина, кончики; тень: запястье, кончики; блик; ноготь
KR = dict(
    vadim=("e8ae7c", "d88f64", "bd6850", "9c5c4c", "6c3440", "ffd9a0", "e2a084"),
    ty=("dca074", "ca835c", "ac5c48", "8e5046", "602e3a", "ffd29a", "d69478"),
    muzh=("d2966a", "bc7650", "9c5240", "804440", "542832", "ffc890", "c88868"),
)
KR["maks"], KR["lesha"], KR["yulya"] = KR["ty"], ("f0bd94", "ecb288", "e29c7c", "cc9070", "ac6e5e", "ffe0b4", "f0bca6"), ("ecb68c", "e2a67e", "d28c70", "b47c64", "8c5450", "ffdcaa", "eab09a")


def rovno(k):
    """Кисть одного тона (31.12): раньше пальцы уходили в рыжее, а тень — в бурое, и казались чужими. Теперь это та же кожа, чуть теплее и темнее."""
    a = [np.array(hx(q) if isinstance(q, str) else q, "f8") for q in k]
    m = lambda x, y, t: x + (y - x) * t
    return [m(a[0], a[1], 0.42), m(a[0], a[1], 0.62), m(a[0], a[2], 0.40), m(a[0], a[3], 0.66), m(a[0], a[4], 0.55), a[5], m(a[6], a[0], 0.25)]


RUKA, KRASKA = np.zeros(4096, "i4"), np.zeros((4096, 7, 3))
W0 = "b48c74"  # под краской ровный тон: движок добавляет к нему только лампы и тень касания
for w_ in KTO:
    if w_ not in Ob.MAT:
        continue
    n_ = Ob.mat2(W0, W0, W0, W0, W0, W0, hard=0, hiw=0.0, line=0.30)
    Ob.MAT[w_]["kist"] = Ob.MAT[w_]["nogot"] = n_
    RUKA[n_], KRASKA[n_] = 1, rovno(KR[w_])


# ------------------------------------------------------------ сетка: меньше сглаживания, рисунок кисти в координатах поверхности
_PK = {}


def kist_14(ps):
    k = ps if isinstance(ps, str) else tuple((a, round(float(b), 2)) for a, b in ps if b > 1e-2)
    if k not in _PK:
        if len(_PK) > 80:
            for q in [q for q in _PK if q != "A"]:
                _PK.pop(q)
        V, J, N = kist10.pose(ps)
        T, PA, NA = Ob._topo()
        if "A" not in _PK:
            n = len(V)
            e = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]])
            A = sparse.csr_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(n, n))
            A.data[:] = 1
            _PK["A"] = (sparse.diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A).tocsr()
        A, P = _PK["A"], V.copy()
        for _ in range(9):
            P = P + 0.60 * (A @ P - P)
            P = P - 0.625 * (A @ P - P)
        _PK[k] = P, J, N
    return _PK[k]


Ob.kist_prost = kist_14


def _uv():
    """На каждую точку сетки: u — путь от запястья (0) к кончику (1); v > 0 — внутри ногтя, v < 0 — складка на суставе."""
    z = np.load(f"{kist.POD}/mesh/open1.npz")
    v, t, g, j, n = z["v"].astype("f8"), z["t"].astype("i4"), z["g"], z["j"].astype("f8"), z["n"].astype("f8")
    un = lambda a: a / np.linalg.norm(a)
    _, _, _, W = kist10._baza()
    S = W.argmax(1)
    y0, U = 0.0, np.zeros((len(v), 2))
    for f in range(5):
        a, b = j[f * 3, :3], j[f * 3 + 2, 3:]
        L = np.linalg.norm(b)
        m = (S >= f * 3 + 1) & (S <= f * 3 + 3)
        U[m, 0] = np.linalg.norm(v[m], axis=1) / (L * 1.02)
    m = S == 0
    U[m, 0] = np.linalg.norm(v[m], axis=1) / 0.185 * np.where(v[m, 1] > -0.01, 1, 0)
    A = _PK.get("A")
    if A is None:
        kist_14("relax")
        A = _PK["A"]
    q = U[:, 0].copy()
    for _ in range(160):
        q = 0.4 * q + 0.6 * (A @ q)
    U[:, 0] = np.clip(q, 0, 1)
    U[:, 1] = -0.40  # гладкая кожа: ни ногтя, ни складки (с нулём по пальцу шла пунктирная ниточка)
    for f in range(5):
        q = np.unique(t[g == f + 1])
        c, no = v[q].mean(0), un(n[f * 3 + 2])
        ax = un(j[f * 3 + 2, 3:] - j[f * 3 + 2, :3])
        no = un(no - ax * (no @ ax))
        po = np.cross(ax, no)
        ha, hb = np.ptp(v[q] @ ax) / 2, np.ptp(v[q] @ po) / 2
        d = v - c
        x, y, h = d @ po / (hb * 0.92), d @ ax / (ha * 0.98), d @ no
        near = (np.abs(x) < 2.4) & (np.abs(y) < 2.4) & (h > -0.0045) & (S >= f * 3 + 2) & (S <= f * 3 + 3)
        s = 1 - (np.abs(x) ** 2.6 + np.abs(y) ** 2.8) ** (1 / 2.7)
        U[near, 1] = np.where(s[near] > -0.35, np.clip(s[near], -0.35, 1) + 0.0, U[near, 1])
        for b, ko, si in ((1, 3, 0.75), (2, 2, 0.55)) if f else ((1, 2, 0.6), (2, 2, 0.6)):  # складки: над серединой и над кончиком, сверху
            i = f * 3 + b
            P0, u = j[i, :3], un(j[i, 3:] - j[i - 1, :3])
            no = un(n[i] + n[i - 1])
            no = un(no - u * (no @ u))
            po = np.cross(u, no)
            d = v - P0
            a_, b_, h = d @ u, d @ po, d @ no
            r = np.sqrt(b_**2 + h**2)
            m = (np.abs(a_) < 0.010) & (h > 0.0010) & (r < 0.016)
            w = 0
            for q_ in range(ko):
                a0 = (q_ - (ko - 1) / 2) * 0.0030
                w = np.maximum(w, np.exp(-(((a_[m] - a0 - 22 * b_[m] ** 2 * np.sign(a0 + 1e-9)) / 0.00062) ** 2)) * (1 - 0.35 * abs(q_ - (ko - 1) / 2)))
            w = w * np.clip(1 - (np.abs(b_[m]) / 0.0068) ** 2, 0, 1)
            U[m, 1] = np.where(U[m, 1] > 0, U[m, 1], np.minimum(U[m, 1], -1 - si * w))
    return U


_U14 = {}


def uv14():
    if "u" not in _U14:
        _U14["u"] = _uv()
    return _U14["u"]


_det = Ob.Obem.detali


def _detali(s):
    D = _det(s)
    if hasattr(s, "_r14") or not s.arms:
        return D
    D = list(D)
    for i in range(len(s.arms)):
        k = len(D) - 1 - 3 * i
        V, N, u, T, G = D[k]
        if len(V) == len(uv14()):
            D[k] = (V, N, uv14(), T, G)
    s._d, s._r14 = D, 1
    return D


Ob.Obem.detali = _detali


# ------------------------------------------------------------ краска
@NJ
def _pokras(out, pos, nor, dep, mid, mk, uv, RU, KR_, W, E, L, B, SP):
    H, Wd = mid.shape
    for y in range(H):
        for x in range(Wd):
            m = mid[y, x]
            if mk[y, x] < 2 or m < 0 or RU[m] == 0 or B[y, x] < 0:
                continue
            d, s, v = B[y, x], uv[y, x, 0], uv[y, x, 1]
            n0, n1, n2 = nor[y, x, 0], nor[y, x, 1], nor[y, x, 2]
            a0, a1, a2 = E[0] - pos[y, x, 0], E[1] - pos[y, x, 1], E[2] - pos[y, x, 2]
            r = math.sqrt(a0 * a0 + a1 * a1 + a2 * a2)
            a0, a1, a2 = a0 / r, a1 / r, a2 / r
            nv = max(0.0, n0 * a0 + n1 * a1 + n2 * a2)
            t, h = ss(0.31, 0.50, d), ss(0.45, 0.98, d)
            h0, h1, h2 = SP[0] + a0, SP[1] + a1, SP[2] + a2
            r = math.sqrt(h0 * h0 + h1 * h1 + h2 * h2)
            nh = (n0 * h0 + n1 * h1 + n2 * h2) / r
            bl = ss(0.968, 0.982, nh) * ss(0.40, 0.62, d) * ss(0.47, 0.58, s)
            p = ss(0.30, 0.62, s)
            q_ = ss(0.62, 1.0, s)
            nog = ss(0.02, 0.10, v) if v > -0.5 else 0.0
            kr = (1 - ss(0.0, 0.13, abs(v - 0.02))) if v > -0.34 and v != 0.0 else 0.0
            sk = (-1 - v) if v < -1 else 0.0
            for i in range(3):
                lt = KR_[m, 0, i] + (KR_[m, 1, i] - KR_[m, 0, i]) * p + (KR_[m, 2, i] - KR_[m, 1, i]) * q_
                sd = KR_[m, 3, i] + (KR_[m, 4, i] - KR_[m, 3, i]) * ss(0.2, 1.0, s)
                lt = lt * (0.93 + 0.12 * h)
                c = sd + (lt - sd) * t
                c += (KR_[m, 6, i] * (0.55 + 0.45 * t) - c) * 0.62 * nog
                c += (KR_[m, 4, i] - c) * (0.42 * kr + 0.50 * sk)
                c += (KR_[m, 5, i] - c) * 0.62 * bl
                c *= 1 - 0.16 * (1 - ss(0.05, 0.42, nv))  # к краю формы чуть темнее: пальцы отделяются без обводки
                z = float(out[y, x, 2 - i]) / W[i]
                out[y, x, 2 - i] = int(min(255.0, max(0.0, c * min(z, 1.25))) + 0.5)


_B, SILA = {}, dict(SP=None)
_shade = None


def shade(pos, nor, dep, mid, oid, uv, lod, mk, bias, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, *q):
    _shade(pos, nor, dep, mid, oid, uv, lod, mk, bias, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, *q)
    k = mid.shape
    u = np.unique(mid[mid >= 0]) if mid.size else ()
    if not len(u) or not RUKA[u].any():
        return
    if k not in _B:
        _B[k] = [np.zeros(k, "f4") for _ in range(3)]
    D, A, B = _B[k]
    L = np.asarray(L, "f8")
    Zh._dolya(pos, nor, dep, mid, mk, RUKA, L, kraska._AO[k][2], D)
    GR._gladko(D, dep, mid, RUKA, float(F), 0.0052, A, B)
    SP = L if SILA["SP"] is None else np.asarray(SILA["SP"], "f8")
    _pokras(out, pos, nor, dep, mid, mk, uv, RUKA, KRASKA, np.array(hx(W0), "f8"), np.asarray(E, "f8"), L, B, SP / np.linalg.norm(SP))


def install():
    global _shade
    if go.r5.shade is not shade:
        _shade, go.r5.shade = go.r5.shade, shade


install()
