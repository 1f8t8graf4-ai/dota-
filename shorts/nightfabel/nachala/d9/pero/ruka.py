"""Рука целиком пером nightB: плечо → рукав → манжета → кисть. Форма считается в 3D камерой сцены, рисуется плоско: заливка, одна тень, ровная линия.

Кисть — готовая рука CC0 (kist.py), рукав и манжета — трубки по суставам. Всё кладётся в один буфер глубины, поэтому манжета сама правильно
закрывает запястье, а палец — палец. Обводятся части целиком (фаланги, манжета, рукав), рваных линий от сетки нет.
"""
import math
import cv2
import numba as nb
import numpy as np
import skia
from kist import OL, _outer, _path, _runs, _soft, _topo, axes, mesh, pose, un

CUFF, SLV = 16, 17  # номера частей после 0…15 (кисть)


@nb.njit(cache=True, fastmath=True)
def _normals(P, T):
    N = np.zeros_like(P)
    for i in range(T.shape[0]):
        a, b, c = T[i, 0], T[i, 1], T[i, 2]
        ux, uy, uz = P[b, 0] - P[a, 0], P[b, 1] - P[a, 1], P[b, 2] - P[a, 2]
        vx, vy, vz = P[c, 0] - P[a, 0], P[c, 1] - P[a, 1], P[c, 2] - P[a, 2]
        x, y, z = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        for k in (a, b, c):
            N[k, 0] += x
            N[k, 1] += y
            N[k, 2] += z
    for i in range(N.shape[0]):
        n = math.sqrt(N[i, 0] ** 2 + N[i, 1] ** 2 + N[i, 2] ** 2) + 1e-12
        N[i, 0] /= n
        N[i, 1] /= n
        N[i, 2] /= n
    return N


@nb.njit(cache=True, fastmath=True)
def _fill(X, Y, Q, T, G, LT, A, H, W):
    """Буфер глубины: 1/z, часть, освещённость, ноготь."""
    Z = np.zeros((H, W), np.float32)
    I = np.full((H, W), -1, np.int16)
    K = np.zeros((H, W), np.float32)
    B = np.zeros((H, W), np.uint8)
    for i in range(T.shape[0]):
        a, b, c = T[i, 0], T[i, 1], T[i, 2]
        q0, q1, q2 = Q[a], Q[b], Q[c]
        if q0 <= 0 or q1 <= 0 or q2 <= 0:
            continue
        x0, y0, x1, y1, x2, y2 = X[a], Y[a], X[b], Y[b], X[c], Y[c]
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(d) < 1e-9:
            continue
        i0, i1 = max(0, math.ceil(min(x0, x1, x2))), min(W - 1, math.floor(max(x0, x1, x2)))
        j0, j1 = max(0, math.ceil(min(y0, y1, y2))), min(H - 1, math.floor(max(y0, y1, y2)))
        e = 1.0 / d
        for y in range(j0, j1 + 1):
            for x in range(i0, i1 + 1):
                u = ((x - x0) * (y2 - y0) - (x2 - x0) * (y - y0)) * e
                v = ((x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)) * e
                if u < -1e-6 or v < -1e-6 or u + v > 1.000001:
                    continue
                z = q0 * (1 - u - v) + q1 * u + q2 * v
                if z > Z[y, x]:
                    Z[y, x], I[y, x] = z, G[i]
                    K[y, x] = LT[a] * (1 - u - v) + LT[b] * u + LT[c] * v
                    B[y, x] = A[i]
    return Z, I, K, B


def tube(C, r, n=26, flat=1.0, up=(0, 0, 1.0)):
    """Трубка с ровными торцами: точки, грани. flat — сплющить поперёк up."""
    C, r = np.asarray(C, "f8"), np.asarray(r, "f8")
    D = np.gradient(C, axis=0)
    D /= np.maximum(np.linalg.norm(D, axis=1, keepdims=True), 1e-9)
    u = np.asarray(up, "f8")
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    V = []
    for c, d, q in zip(C, D, r):
        u = u - d * (u @ d)
        if np.linalg.norm(u) < 1e-6:
            u = np.cross(d, [1.0, 0, 0])
        u = un(u)
        w = np.cross(d, u)
        V.append(c + q * (np.outer(np.cos(a) * flat, u) + np.outer(np.sin(a), w)))
    m = len(C)
    V = np.concatenate(V + [C[:1], C[-1:]])
    i, j = np.meshgrid(np.arange(m - 1), np.arange(n), indexing="ij")
    A, B = i * n + j, i * n + (j + 1) % n
    T = np.concatenate([np.stack([A, A + n, B], -1).reshape(-1, 3), np.stack([B, A + n, B + n], -1).reshape(-1, 3)])
    j = np.arange(n)
    T = np.concatenate([T, np.stack([np.full(n, m * n), j, (j + 1) % n], 1), np.stack([np.full(n, m * n + 1), (m - 1) * n + (j + 1) % n, (m - 1) * n + j], 1)])
    return V, T.astype("i4")


def bend(S, E, W, r, n=7):
    """Плечо–локоть–запястье со скруглённым локтем."""
    a, b = S - E, W - E
    la, lb = np.linalg.norm(a), np.linalg.norm(b)
    k = min(r, 0.45 * min(la, lb))
    p0, p2 = E + a / la * k, E + b / lb * k
    t = np.linspace(0, 1, n)[:, None]
    q = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * E + t**2 * p2
    A = S + (p0 - S) * np.linspace(0, 1, 6)[:-1, None]
    B = p2 + (W - p2) * np.linspace(0, 1, 7)[1:, None]
    return np.concatenate([A, q, B]), len(A) + n // 2


def elbow(S, W, pole, Lu, Lf):
    """Локоть: длины плеча и предплечья постоянные, сгиб в сторону pole."""
    S, W = np.asarray(S, "f8"), np.asarray(W, "f8")
    d = W - S
    D = np.linalg.norm(d)
    if D > (Lu + Lf) * 0.999:
        k = D / ((Lu + Lf) * 0.999)
        Lu, Lf = Lu * k, Lf * k
    u = d / max(D, 1e-9)
    a = (Lu * Lu - Lf * Lf + D * D) / (2 * D)
    h = math.sqrt(max(Lu * Lu - a * a, 0))
    p = np.asarray(pole, "f8")
    p = un(p - u * (p @ u))
    return S + u * a + p * h


class Ruka:
    """v — камера; S, E, W — плечо, локоть, запястье в мире (S=None — только кисть с манжетой); ps — поза кисти;
    fing, back — куда пальцы и тыльная сторона; k — метр в единицах мира; r — радиусы рукава, м (плечо, локоть, край)."""

    def __init__(s, v, S, E, W, ps, fing, back, left=False, k=1.0, L=(-0.86, -0.30, 0.41), r=(0.066, 0.060, 0.047), size=1.0, res=1.0, th=0.04, cuff=True, fold=0.0045, dark=0.0):
        s.k, s.v = k, v
        V, J, N = pose(ps)
        T, PA, NA = _topo()
        keep = np.all(V[T][:, :, 1] > -0.034, axis=1) if S is not None or cuff else np.ones(len(T), bool)
        T, PA, NA = T[keep], PA[keep], NA[keep]
        if left:
            V, J, N = V * [-1, 1, 1], J * [-1, 1, 1, -1, 1, 1], N * [-1, 1, 1]
        s.R = R = axes(fing, back)
        W = np.asarray(W, "f8")
        h = size * k
        P, G, TT, NN = [V @ R.T * h + W], [PA], [T], [NA]
        n0 = len(V)
        L = un(L)
        lt = [_normals(P[0], T if not left else T[:, ::-1]) @ L]

        def add(C, rad, part, flat=1.0, up=(0, 0, 1.0)):
            nonlocal n0
            a, t = tube(C, rad, flat=flat, up=up)
            nn = _normals(a, t)
            q = a[0] - np.asarray(C[0])
            if nn[0] @ q < 0:
                nn = -nn
            P.append(a), TT.append(t + n0), G.append(np.full(len(t), part)), NN.append(np.zeros(len(t), bool)), lt.append(nn @ L)
            n0 += len(a)

        s.folds = []
        if S is not None:
            S, E = np.asarray(S, "f8"), np.asarray(E, "f8")
            f = un(W - E)
            X_, ie = bend(S, E, W - f * 0.030 * k, 0.065 * k)
            l_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(X_, axis=0), axis=1))])
            u = l_ / l_[-1]
            ue = u[ie]
            rad = np.where(u < ue, r[0] + (r[1] - r[0]) * u / ue, r[1] + (r[2] - r[1]) * np.clip((u - ue) / (1 - ue), 0, 1) ** 1.1) * k
            # ткань: у локтя собирается, у края чуть свободнее
            rad = rad * (1 + 0.035 * np.exp(-(((u - ue) / 0.05) ** 2)))
            ph = np.linspace(math.radians(84), math.radians(16), 6)  # плечо закруглено
            d0 = un(X_[1] - X_[0])
            add(np.concatenate([X_[0] - d0 * (np.sin(ph) * r[0] * k)[:, None], X_]), np.concatenate([np.cos(ph) * r[0] * k, rad]), SLV)
            if dark:  # рука с теневой стороны: тело закрывает её от света, к кисти свет возвращается
                q_ = np.clip(((P[-1] - S) @ un(E - S)) / np.linalg.norm(E - S), 0, 1)
                lt[-1] = lt[-1] - dark * (1 - q_) ** 0.7
            s.cl, s.rad, s.ie = X_, rad, ie
        else:
            f = un(np.asarray(fing, "f8")) if E is None else un(W - np.asarray(E, "f8"))
        if cuff:
            C = np.array([W - f * a * k for a in (0.060, 0.035, 0.012, 0.004)])
            add(C, np.array([0.036, 0.0365, 0.037, 0.037]) * k * size, CUFF, flat=0.90, up=R[:, 2])
        P, T, G, NA, lt = np.concatenate(P), np.concatenate(TT).astype("i4"), np.concatenate(G).astype("i2"), np.concatenate(NN).astype("u1"), np.concatenate(lt).astype("f4")
        c = (P - v.E) @ v.R.T
        z = np.where(c[:, 2] > 0.02 * k, c[:, 2], np.nan)
        x, y = v.W / 2 + v.F * c[:, 0] / z, v.H / 2 - v.F * c[:, 1] / z
        q = np.where(np.isnan(z), -1.0, 1 / np.where(np.isnan(z), 1.0, z))
        i = np.unique(T)
        i = i[q[i] > 0]
        x0, x1, y0, y1 = max(x[i].min(), -500), min(x[i].max(), v.W + 500), max(y[i].min(), -500), min(y[i].max(), v.H + 500)
        s.box = (x0, y0, x1, y1)
        s.a = a = min(3.0, 900.0 / max(x1 - x0, y1 - y0, 1)) * res
        a = s.a = max(a, 0.8)
        o = s.o = np.array([x0 - 6 / a, y0 - 6 / a])
        W_, H_ = int((x1 - x0) * a) + 14, int((y1 - y0) * a) + 14
        Z, I, K, B = _fill(np.nan_to_num((x - o[0]) * a, nan=-1e6), np.nan_to_num((y - o[1]) * a, nan=-1e6), q, T, G, lt, NA, H_, W_)
        s.Z, s.I = Z, I
        dep = np.where(I >= 0, 1 / np.maximum(Z, 1e-9), 1e6) / h  # метры кисти
        sg = 1.5 * a
        bk = lambda P_: P_ / a + o
        m = (I >= 0).astype("u1") * 255
        s.sil = _path([bk(p) for p in _outer(m, sg)])
        s.fill, s.shade, ln = {}, {}, []
        E5 = np.ones((3, 3), "u1")
        parts = [(g, (I == g)) for g in range(0, 18) if (I == g).sum() > 30]
        hand = (I >= 0) & (I <= 15)
        for nm, mk in (("hand", hand), ("cuff", I == CUFF), ("slv", I == SLV)):
            if mk.sum() < 30:
                continue
            f_ = cv2.dilate(mk.astype("u1") * 255, E5) if nm != "slv" else mk.astype("u1") * 255
            s.fill[nm] = _path([bk(p) for p in _outer(f_, sg, 20)])
            s.fill[nm].setFillType(skia.PathFillType.kEvenOdd)
        # тень: по частям, край ровный
        sh = {"hand": np.zeros((H_, W_), "f4"), "cuff": None, "slv": None}
        for g, mk in parts:
            yy, xx = np.where(mk)
            b = (8.0 if g < 16 else 5.0) * a
            p_ = int(2 * b)
            ya, yb, xa, xb = max(yy.min() - p_, 0), min(yy.max() + p_, H_), max(xx.min() - p_, 0), min(xx.max() + p_, W_)
            q_ = 3 if b > 7 else 2 if b > 3 else 1
            M_ = mk[ya:yb, xa:xb].astype("f4")
            sz = (max((xb - xa) // q_, 1), max((yb - ya) // q_, 1))
            f1 = cv2.resize(M_, sz, interpolation=cv2.INTER_AREA)
            f2 = cv2.resize(K[ya:yb, xa:xb] * M_, sz, interpolation=cv2.INTER_AREA)
            A = cv2.GaussianBlur(f2, (0, 0), b / q_) / np.maximum(cv2.GaussianBlur(f1, (0, 0), b / q_), 1e-3)
            A = cv2.resize(A, (xb - xa, yb - ya), interpolation=cv2.INTER_LINEAR)
            d = ((A < th) & (M_ > 0)).astype("u1") * 255
            nm = "hand" if g < 16 else "cuff" if g == CUFF else "slv"
            if nm == "hand":
                sh["hand"][ya:yb, xa:xb] = np.maximum(sh["hand"][ya:yb, xa:xb], d)
            else:
                w_ = np.zeros((H_, W_), "u1")
                w_[ya:yb, xa:xb] = cv2.dilate(d, E5)
                sh[nm] = w_
        for nm, w_ in sh.items():
            if w_ is not None:
                s.shade[nm] = _path([bk(p) for p in _outer(w_.astype("u1"), sg * (1.0 if nm == "hand" else 2.2), int(16 * a))])
                s.shade[nm].setFillType(skia.PathFillType.kEvenOdd)
        # линии внутри: где часть ближе того, что за ней, и по стыкам кожа — манжета — рукав
        lim = [[W_ - 1], [H_ - 1]]
        for g, mk in parts:
            C, _ = cv2.findContours(mk.astype("u1"), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            for c_ in C:
                p = c_[:, 0]
                if len(p) < 24:
                    continue
                D = np.roll(p, -4, 0) - np.roll(p, 4, 0)
                n = np.stack([D[:, 1], -D[:, 0]], 1) / np.maximum(np.linalg.norm(D, axis=1), 1e-6)[:, None]
                qx, qy = np.clip((p + n * max(2.0, 1.2 * a)).round().astype(int).T, 0, lim)
                if (I[qy, qx] == g).mean() > 0.5:
                    n = -n
                    qx, qy = np.clip((p + n * max(2.0, 1.2 * a)).round().astype(int).T, 0, lim)
                own, th_, I2 = dep[p[:, 1], p[:, 0]], dep[qy, qx], I[qy, qx]
                j_ = (I2 >= 0) & (I2 != g)
                on = j_ & (th_ - own > 0.0038)
                if g >= 16:
                    on |= j_ & (I2 < g)
                on = cv2.morphologyEx(np.concatenate([on] * 3).astype("u1")[None], cv2.MORPH_CLOSE, np.ones((1, 9), "u1"))[0][len(on) : 2 * len(on)] > 0
                for i_, l in _runs(on):
                    if l >= 9 * a:
                        ln.append(bk(_soft(p[(i_ + np.arange(l)) % len(p)].astype("f8"), sg, l == len(p))))
        s.lines = _path(ln, False)
        s.nails = _path([bk(p) for g in (3, 6, 9, 12, 15) for p in (lambda f_: _outer(f_, 1.2 * a, 12) if (f_ > 0).sum() > 30 * a * a else [])(((I == g) & (B > 0)).astype("u1") * 255)])

        def proj(Q_):
            C = (np.asarray(Q_) - v.E) @ v.R.T
            return np.stack([v.W / 2 + v.F * C[:, 0] / C[:, 2], v.H / 2 - v.F * C[:, 1] / C[:, 2]], 1), C[:, 2]

        def seen(xy, zz, tol, ok):
            i_ = ((xy - o) * a).round().astype(int)
            f_ = (i_[:, 0] >= 0) & (i_[:, 0] < W_) & (i_[:, 1] >= 0) & (i_[:, 1] < H_)
            r_ = np.zeros(len(xy), bool)
            j_ = i_[f_]
            r_[f_] = (1 / np.maximum(Z[j_[:, 1], j_[:, 0]], 1e-9) > zz[f_] - tol) & np.isin(I[j_[:, 1], j_[:, 0]], ok)
            return r_

        cr = []
        GG = lambda q_: np.asarray(q_) @ R.T * h + W
        for f_ in range(1, 5):  # складки на суставах с тыльной стороны
            for i_, w_ in ((1, 0.0052), (2, 0.0042)):
                e_ = f_ * 3 + i_
                a0, a1 = J[e_, :3], J[e_, 3:]
                up = un(N[e_] + N[e_ - 1])
                P0 = a0 + up * (0.0092 if i_ == 1 else 0.0075)
                if (R @ up) @ un(v.E - GG(P0[None])[0]) < 0.30:
                    continue
                fu = un(a1 - a0)
                sd = un(np.cross(fu, up))
                t = np.linspace(-1, 1, 7)
                for o_ in (-0.0013, 0.0015):
                    xy, zz = proj(GG(P0 + sd * (t * w_)[:, None] + fu * (o_ + 0.0011 * (1 - t**2) * np.sign(o_))[:, None] - up * (0.0016 * t**2)[:, None]))
                    if seen(xy[3:4], zz[3:4], 0.006 * h, (e_, e_ + 1))[0]:
                        cr.append(xy)
        s.creases = _path(cr, False)
        # складки ткани: веером от внутренней стороны локтя и у края рукава
        fo = []
        if S is not None and fold:
            up1, up2 = un(S - E), un(W - E)
            inn = un(up1 + up2) if np.linalg.norm(up1 + up2) > 0.15 else un(np.cross(up1, v.R[2]))
            D = np.gradient(X_, axis=0)
            D /= np.linalg.norm(D, axis=1, keepdims=True)
            LQ = l_ / k
            le = LQ[ie]

            def arc(u0, u1, a0, a1, m=12):
                """Кривая на рукаве: от (длина u0, угол a0 от внутренней стороны локтя) до (u1, a1)."""
                Q_ = []
                for t_ in np.linspace(0, 1, m):
                    l0 = (u0 + (u1 - u0) * t_) * k
                    i1 = int(np.clip(np.searchsorted(l_, l0), 1, len(X_) - 1))
                    w1 = np.clip((l0 - l_[i1 - 1]) / max(l_[i1] - l_[i1 - 1], 1e-9), 0, 1)
                    c1, d1, r1 = X_[i1 - 1] * (1 - w1) + X_[i1] * w1, un(D[i1 - 1] * (1 - w1) + D[i1] * w1), rad[i1 - 1] * (1 - w1) + rad[i1] * w1
                    n1 = un(inn - d1 * (inn @ d1))
                    b1 = np.cross(d1, n1)
                    an = math.radians(a0 + (a1 - a0) * t_)
                    Q_.append(c1 + r1 * 1.01 * (math.cos(an) * n1 + math.sin(an) * b1))
                return np.array(Q_)

            for sg_ in (-1, 1):
                for u0, u1, a0, a1 in ((le - 0.004, le - 0.055, 8, 96), (le + 0.006, le + 0.018, 12, 104), (le + 0.018, le + 0.072, 6, 84), (LQ[-1] - 0.045, LQ[-1] - 0.020, 60, 118), (0.075, 0.115, 40, 100)):
                    xy, zz = proj(arc(u0, u1, a0 * sg_, a1 * sg_))
                    ok = seen(xy, zz, 0.012 * k, (SLV,))
                    for i_, l in _runs(ok) if not ok.all() else [(0, len(ok))]:
                        if l >= 5 and i_ + l <= len(xy):
                            fo.append(xy[i_ : i_ + l])
        s.fold = _path(fo, False)

    def draw(s, c, F, cl, sh=("#ece8df", "#9c958a"), lw=2.3, seam=None, rim=None, under=None):
        """F — краски лица; cl — ткань (c, s, d); sh — рубашка (свет, тень). seam — где не обводить рукав (плечо уходит в пиджак)."""
        from pero import color

        P = lambda col, a=1.0: skia.Paint(AntiAlias=True, Color4f=color(col, a))

        def st(p, col, a, w):
            q = P(col, a)
            q.setStyle(skia.Paint.kStroke_Style)
            q.setStrokeWidth(w)
            q.setStrokeCap(skia.Paint.kRound_Cap)
            q.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(p, q)

        c.save()
        for nm, a, b in (("slv", cl["c"], cl["s"]), ("cuff", *sh), ("hand", F["sk"], F["ss"])):
            if nm not in s.fill:
                continue
            c.drawPath(s.fill[nm], P(a))
            c.save()
            c.clipPath(s.fill[nm], skia.ClipOp.kIntersect, True)
            if nm in s.shade:
                c.drawPath(s.shade[nm], P(b))
            if rim:
                col, dx, dy, al = rim
                q = skia.Path(s.sil)
                q.offset(dx, dy)
                c.save()
                c.clipPath(q, skia.ClipOp.kDifference, True)
                c.drawPath(s.fill[nm], P(col, al * (0.55 if nm == "hand" else 0.8)))
                c.restore()
            c.restore()
        if "hand" in s.fill:
            c.save()
            c.clipPath(s.fill["hand"], skia.ClipOp.kIntersect, True)
            c.drawPath(s.nails, P("#ffffff", 0.16))
            st(s.nails, F["sd"], 0.75, 0.42 * lw)
            st(s.creases, F["sd"], 0.55, 0.42 * lw)
            c.restore()
        st(s.fold, cl["d"], 0.95, 0.75 * lw)
        c.save()
        if seam is not None:
            c.clipPath(seam, skia.ClipOp.kDifference, True)
        st(s.lines, "#" + OL, 1.0, 0.86 * lw)
        st(s.sil, "#" + OL, 1.0, 1.0 * lw)
        c.restore()
        c.restore()
