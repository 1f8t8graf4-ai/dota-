"""Твоё колено и ладонь на нём (проба 1). Раньше кисть стояла на кончиках пальцев с поднятой ладонью, а нога была гладкой трубой.
Здесь ладонь лежит вся, пальцы подогнаны к ноге по одному, ткань под ладонью проминается ровно по форме руки, вокруг складки и стрелка брюк."""
import math
import numpy as np, cv2
from scipy.ndimage import map_coordinates
import kist10, obem11 as Ob, f08
from f08 import A_, B_, RN, _F
from lib import T_
from obem11 import un
from r5 import NJ

NU, NV = 520, 300
# углы подобраны ulozhit(): каждый палец касается ткани подушечкой
kist10.POZY["kolen"] = dict(index=(3, 8.6, 10, 6), middle=(0, 4.4, 10, 6), ring=(-2, 1.0, 11, 7), little=(-5, 9.9, 13, 8), thumb=(-8, 2, 0, 6, 8))
kist10.POZY["nad"] = dict(index=(5, -5, 8, 5), middle=(0, -8, 8, 5), ring=(-3, -10, 9, 6), little=(-8, -3, 11, 7), thumb=(-4, -2, 0, 5, 7))  # ладонь уже легла, пальцы ещё подняты
W_L = np.array([0.212, -0.115, 4.8855])  # запястье, когда рука лежит: ладонь вдавлена на 5 мм
FING = un(np.array([-0.13, -0.985, 0.045]))
BACK = np.array([-0.11, -0.095, 0.99])
BACK = un(BACK - FING * (BACK @ FING))
_K = {}
KOLT = [None, None]  # краска брюк, ставит proba1


@NJ
def _kasanie(out, mid, mk, uv, m, S, CAP):
    H, W = mid.shape
    for y in range(H):
        for x in range(W):
            if mid[y, x] == m and mk[y, x] >= 2:
                for i in range(3):  # сукно не блестит: цветная лампа по складкам гаснет
                    c = float(out[y, x, 2 - i])
                    if c > CAP[i]:
                        out[y, x, 2 - i] = int(CAP[i] + 0.30 * (c - CAP[i]) + 0.5)
                q = -2.0 - uv[y, x, 1]  # нарисованный объём: круглый бок, складки, к зрителю темнее
                q = 1 - q if q > -0.5 else 1.0
                for i in range(3):
                    out[y, x, i] = int(min(255.0, max(0.0, out[y, x, i] * q)) + 0.5)
                a = min(1.0, max(0.0, -2.0 - uv[y, x, 0]))
                if a > 0:
                    a = a * a * (3 - 2 * a) * S
                    for i in range(3):
                        out[y, x, i] = int(out[y, x, i] * (1 - a) + 0.5)


def install():
    """Тень касания ложится поверх готовой краски ткани."""
    import go

    old = go.r5.shade

    def shade(pos, nor, dep, mid, oid, uv, lod, mk, bias, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, *q):
        old(pos, nor, dep, mid, oid, uv, lod, mk, bias, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, *q)
        if KOLT[0] is not None:
            _kasanie(out, mid, mk, uv, KOLT[0], 0.88, KOLT[1])

    go.r5.shade = shade


def os_nogi(sx):
    a, b = A_ * [sx, 1, 1], B_ * [sx, 1, 1]
    if sx < 0:
        a, b = a + [0.13, 0, 0], b + [0.10, -0.03, -0.008]
    P = np.array([a, a + (b - a) * 0.5 + [0, 0, 0.004], a + (b - a) * 0.90, b + [0, 0.030, -0.018], b + [0.004, 0.052, -0.075], b + [0.008, 0.030, -0.30], b + [0.010, 0.02, -0.52]])
    q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    s = np.linspace(0, q[-1], 2000)
    C = cv2.GaussianBlur(np.stack([np.interp(s, q, P[:, i]) for i in range(3)], 1), (1, 0), 0.001, sigmaY=42, borderType=1)
    r = cv2.GaussianBlur(np.interp(s, q, RN * np.array([1.10, 1.04, 1.0, 0.98, 0.92, 0.74, 0.66])).reshape(-1, 1), (1, 0), 0.001, sigmaY=30, borderType=1).ravel()
    return C, r, s, q


def forma(sx):
    """Сетка ноги: точки, наружное направление, путь вдоль ноги p (0 у колена, растёт к тебе) и поперёк q, м."""
    C, r, s, q = os_nogi(sx)
    u_ = np.r_[np.linspace(0, q[3] + 0.09, int(NU * 0.80)), np.linspace(q[3] + 0.09, s[-1], NU - int(NU * 0.80) + 1)[1:]]
    C = np.stack([np.interp(u_, s, C[:, i]) for i in range(3)], 1)
    r = np.interp(u_, s, r)
    D = np.gradient(C, axis=0)
    D /= np.linalg.norm(D, axis=1, keepdims=True)
    up = np.zeros_like(C)
    u = np.array([0, 0, 1.0])
    for i in range(len(C)):
        u = un(u - D[i] * (u @ D[i]))
        up[i] = u
    si = np.cross(D, up)
    a = np.linspace(-math.pi, math.pi, NV)
    n = np.cos(a)[None, :, None] * up[:, None] + np.sin(a)[None, :, None] * si[:, None]
    p = (q[3] - u_)[:, None] + 0 * a[None]
    qq = r[:, None] * a[None]
    h = 0.0020 * np.exp(-((np.abs(qq + 0.004) / 0.0052) ** 1.5)) * np.clip((p + 0.02) / 0.06, 0, 1)  # стрелка
    h -= 0.0012 * np.exp(-(((np.abs(qq) - 0.105) / 0.0016) ** 2))  # боковой шов
    RS, GR_ = np.zeros_like(qq), np.zeros_like(qq)  # тень складки и светлый гребень рядом
    if sx > 0:  # складки: от ладони к бёдрам, у сгиба колена
        # складка: (p, q) середины, направление от оси ноги в градусах, полудлина, ширина тени, сила, знак — с какой стороны тень
        for p0, q0, ug, L, w, k, z in ((0.262, -0.050, 24, 0.060, 0.0090, 0.90, -1), (0.268, 0.052, 156, 0.060, 0.0085, 0.85, 1), (0.245, -0.012, 66, 0.040, 0.0070, 0.55, 1),
                                       (0.200, -0.092, 34, 0.070, 0.0090, 1.00, 1), (0.120, -0.096, 20, 0.060, 0.0080, 0.95, 1), (0.045, -0.094, 6, 0.045, 0.0070, 0.80, 1),
                                       (0.150, 0.092, 148, 0.065, 0.0085, 0.95, -1), (0.060, 0.092, 162, 0.050, 0.0070, 0.80, -1), (0.345, -0.030, 58, 0.075, 0.0110, 0.75, 1), (0.390, 0.040, 122, 0.080, 0.0120, 0.75, -1)):
            c, d = math.cos(math.radians(ug)), math.sin(math.radians(ug))
            x, y = (p - p0) * c + (qq - q0) * d, (-(p - p0) * d + (qq - q0) * c) * z
            y = y + 4.0 * x**2
            e = np.clip(1 - (x / L) ** 2, 0, 1) ** 1.5  # к концам сходит на нет
            m = 0.0030
            RS = np.maximum(RS, k * e * np.clip((y + m) / (2 * m), 0, 1) * np.exp(-np.clip(y, 0, 1) / (w * (0.25 + 0.75 * e))))
            GR_ = np.maximum(GR_, k * e * np.exp(-(((y + 0.0042) / 0.0030) ** 2)))
            h += 0.0016 * k * e * (np.exp(-(((y + 0.6 * w) / w) ** 2)) - np.exp(-(((y - 0.4 * w) / (0.8 * w)) ** 2)))
    P = C[:, None] + n * (r[:, None] + h)[..., None]
    ss_ = lambda a_, b_, v: (lambda w_: w_ * w_ * (3 - 2 * w_))(np.clip((v - a_) / (b_ - a_), 0, 1))
    bok = 0.20 * ss_(0.35, 1.15, np.abs(a)[None])
    dal = 0.45 * ss_(0.12, 0.46, p) + 0.42 * (1 - ss_(-0.045, 0.045, p))  # у колена ткань уходит вниз, за сгиб: видно, что это колено
    _K["ris%d" % sx] = 1 - (1 - bok) * (1 - dal) * (1 - 0.46 * RS + 0.13 * GR_)
    return P, n


def _norm(P):
    du, dv = np.gradient(P, axis=0), np.gradient(P, axis=1)
    n = np.cross(du, dv)
    return n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12)


def ruka_lezhit(kto="vadim", poza="kolen"):
    """Кисть в мире, когда лежит: точки сетки."""
    m = Ob.Obem(kto, np.array([0.035, 0.370, 5.330]), dict(open=0.4), lean=21, roll=1.2)
    return m._ruka(1, W_L, [(poza, 1.0)], FING, BACK, None, (0.95, 0.10, -0.35), 0.95, (0.0595, 0.0530, 0.0430))


def verh(P):
    """Высота верха ноги над (x, y): карта 1 мм."""
    x0, y0 = 0.05, -0.45
    M = np.full((520, 320), -9.0, "f4")
    q = cv2.resize(P.astype("f4"), None, fx=5, fy=3, interpolation=cv2.INTER_LINEAR).reshape(-1, 3)
    i, j = np.round((q[:, 1] - y0) * 1000).astype(int), np.round((q[:, 0] - x0) * 1000).astype(int)
    ok = (i >= 0) & (j >= 0) & (i < 520) & (j < 320)
    np.maximum.at(M, (i[ok], j[ok]), q[ok, 2])
    M = cv2.erode(cv2.dilate(M, np.ones((7, 7))), np.ones((7, 7)))  # без дыр между точками
    return M, x0, y0


def ulozhit(kto="vadim"):
    """Подобрать сгиб каждого пальца, чтобы подушечка касалась ткани. Печатает углы: их потом вписать в POZY."""
    M, x0, y0 = verh(forma(1)[0])
    S = kist10._baza()[3].argmax(1)
    z_ = lambda V: map_coordinates(M, [(V[:, 1] - y0) * 1000, (V[:, 0] - x0) * 1000], order=1, cval=-9.0)
    import ruki14

    nm = ("thumb",) + kist10.FING
    lo, hi = np.full(5, -14.0), np.full(5, 40.0)
    base = {k: list(v) for k, v in kist10.POZY["kolen"].items()}
    for it in range(11):
        mid = (lo + hi) / 2
        for f, k in enumerate(nm):
            base[k][1] = mid[f]
        kist10.POZY["проба"] = {k: tuple(v) for k, v in base.items()}
        for d in (kist10._D, ruki14._PK):  # поза хранится под именем и под набором долей
            for q in [q for q in d if "проба" in str(q)]:
                d.pop(q)
        a = ruka_lezhit(kto, "проба")
        g = a["V"][:, 2] - z_(a["V"])
        for f in range(5):
            m = (S >= f * 3 + 2) & (S <= f * 3 + 3)
            q = np.percentile(g[m], 1.0)
            if q > -0.0012:
                lo[f] = mid[f]
            else:
                hi[f] = mid[f]
    lad = g[(S == 0) & (a["V"][:, 1] < W_L[1] - 0.02)]
    print("сгиб у ладони:", dict(zip(nm, mid.round(1))), "просвет ладони мм: мин %.1f, 10%% %.1f" % (lad.min() * 1000, np.percentile(lad, 10) * 1000))
    return mid


def noga(X, t, k=0.0, d=(0, 0, 0)):
    """k: 0 — рука ещё не легла, 1 — ткань промята. d — сдвиг колена."""
    if "P" not in _K:
        P0, n0 = forma(1)
        a = ruka_lezhit()
        V = a["V"]
        x0, y0 = 0.05, -0.45
        E = np.full((520, 320), 9.0, "f4")
        i, j = np.round((V[:, 1] - y0) * 1000).astype(int), np.round((V[:, 0] - x0) * 1000).astype(int)
        ok = (i >= 0) & (j >= 0) & (i < 520) & (j < 320)
        np.minimum.at(E, (i[ok], j[ok]), V[ok, 2])
        E = -cv2.dilate(-E, np.ones((3, 3)))
        e = map_coordinates(E, [(P0[..., 1] - y0) * 1000, (P0[..., 0] - x0) * 1000], order=1, cval=9.0)
        vn = n0[..., 2] > 0.15
        de = np.where(vn, np.clip(P0[..., 2] - e + 0.0005, 0, 0.012), 0).astype("f4")
        w = cv2.GaussianBlur(de, (0, 0), 3.0)
        de = np.maximum(de, 0.92 * w)
        de = np.maximum(de, 0.7 * cv2.GaussianBlur(de, (0, 0), 7.0))
        P1 = P0.copy()
        P1[..., 2] -= de
        # тень касания: чем ближе ткань к руке, тем темнее; чуть расползается и сдвинута от света
        zt = verh(P1)[0]
        g = np.where(E < 8, np.clip(E - zt, 0, 1), 1.0).astype("f4")
        o = np.exp(-g / 0.0075)
        a1, a2 = cv2.GaussianBlur(o, (0, 0), 2.2), cv2.GaussianBlur(np.roll(o, (3, 6), (0, 1)), (0, 0), 8.0)
        o = np.clip(np.maximum(1.10 * a1, 1.25 * a2), 0, 1)
        _K["ao"] = np.where(vn, map_coordinates(o, [(P1[..., 1] - y0) * 1000, (P1[..., 0] - x0) * 1000], order=1, cval=0.0), 0.0)
        _K["P"] = P0, P1
        _K["L"] = forma(-1)[0]
        _K["T"] = Ob._setka(NU, NV)
    P0, P1 = _K["P"]
    mt = KOLT[0]
    for nn, (P, dd) in enumerate(((P0 + (P1 - P0) * k if k else P0, np.asarray(d, "f8")), (_K["L"], np.zeros(3)))):
        N = _norm(P)
        if (N[40, NV // 2] @ [0, 0, 1.0]) < 0:
            N = -N
        U = np.full((P.shape[0] * P.shape[1], 2), -2.0)
        U[:, 1] -= _K["ris%d" % (-1 if nn else 1)].ravel()
        if nn == 0:
            U[:, 0] -= _K["ao"].ravel() * k
        X.add(dict(V=P.reshape(-1, 3) + dd, N=N.reshape(-1, 3), U=U, T=_K["T"], G=np.full(len(_K["T"]), mt)))
