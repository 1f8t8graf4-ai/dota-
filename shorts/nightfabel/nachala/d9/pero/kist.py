"""Кисть пером nightB: форма — готовая рука CC0 (../nabor/pod/mesh), рисунок — как у лица: плоская заливка, одна жёсткая тень, тонкая ровная линия.

Кисть ставится в мир сцены (запястье, куда смотрят пальцы, куда смотрит тыльная сторона) и на каждый кадр обводится заново из камеры сцены:
силуэт, линии там, где один палец закрывает другой, ногти, складки на суставах. Рваных линий от сетки нет: обводятся фаланги целиком.
"""
import math, os
import cv2
import numba as nb
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
POD = os.environ.get("POD", os.path.join(HERE, "..", "..", "nabor", "pod"))
_M = {}
OL = "0c0f17"


def un(a):
    a = np.asarray(a, "f8")
    return a / max(np.linalg.norm(a), 1e-12)


def mesh(name):
    if name not in _M:
        z = np.load(f"{POD}/mesh/{name}.npz")
        _M[name] = z["v"].astype("f8"), z["j"].astype("f8"), z["n"].astype("f8")
    return _M[name]


def _topo():
    """Общее для всех поз: грани, часть каждой грани (0 — ладонь, 1…15 — фаланги), ногти."""
    if "topo" not in _M:
        z = np.load(f"{POD}/mesh/open1.npz")
        v, t, g, j = z["v"].astype("f8"), z["t"].astype("i4"), z["g"], z["j"].astype("f8")
        keep = np.all(v[t][:, :, 1] > -0.055, axis=1)  # дальше — запястье, оно в манжете
        t, g = t[keep], g[keep]
        D, S = np.full(len(v), 1e9), np.zeros(len(v), "i4")
        for k in range(15):
            a, b = j[k, :3], j[k, 3:]
            u = b - a
            L = u @ u
            s = (v - a) @ u / L
            d = np.linalg.norm(v - a - np.clip(s, 0, 1)[:, None] * u, axis=1)
            lim = 0.35 if k == 0 else 0.10 if k % 3 == 0 else -9  # от середины пясти большого и чуть выше костяшки
            d = np.where(s < lim, 1e9, d)
            m = (d < D) & (d < 0.021)
            D[m], S[m] = d[m], k + 1
        P = np.zeros(len(t), "i4")  # грань — той фаланге, где большинство вершин
        q = S[t]
        P[:] = np.where((q[:, 0] == q[:, 1]) | (q[:, 0] == q[:, 2]), q[:, 0], q[:, 1])
        for i, k in enumerate((3, 6, 9, 12, 15)):
            P[g == i + 1] = k
        _M["topo"] = t, P, (g > 0)
    return _M["topo"]


def pose(p):
    """Поза: имя или [(имя, доля), …] — позы смешиваются по вершинам."""
    if isinstance(p, str):
        return mesh(p)
    k = tuple((a, round(float(b), 3)) for a, b in p if b > 1e-3)
    if len(k) == 1:
        return mesh(k[0][0])
    if k not in _M:
        if len(_M) > 80:
            for q in [q for q in _M if isinstance(q, tuple)]:
                _M.pop(q)
        w = sum(b for _, b in k)
        _M[k] = tuple(sum(mesh(a)[i] * (b / w) for a, b in k) for i in range(3))
    return _M[k]


@nb.njit(cache=True, fastmath=True)
def _rast(X, Y, Q, T, P, NA, V, H, W):
    """Глубина (1/z), часть, ноготь и нормаль в каждой точке."""
    Z = np.zeros((H, W), np.float32)
    I = np.full((H, W), -1, np.int32)
    for i in range(T.shape[0]):
        a, b, c = T[i, 0], T[i, 1], T[i, 2]
        x0, y0, x1, y1, x2, y2 = X[a], Y[a], X[b], Y[b], X[c], Y[c]
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(d) < 1e-9:
            continue
        i0, i1 = max(0, math.ceil(min(x0, x1, x2))), min(W - 1, math.floor(max(x0, x1, x2)))
        j0, j1 = max(0, math.ceil(min(y0, y1, y2))), min(H - 1, math.floor(max(y0, y1, y2)))
        for y in range(j0, j1 + 1):
            for x in range(i0, i1 + 1):
                u = ((x - x0) * (y2 - y0) - (x2 - x0) * (y - y0)) / d
                v = ((x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)) / d
                if u < -1e-6 or v < -1e-6 or u + v > 1 + 1e-6:
                    continue
                z = Q[a] * (1 - u - v) + Q[b] * u + Q[c] * v
                if z > Z[y, x]:
                    Z[y, x], I[y, x] = z, i
    return Z, I


def _runs(ok):
    """Подряд идущие True по кругу: [(начало, длина)]."""
    n = len(ok)
    if ok.all():
        return [(0, n)]
    if not ok.any():
        return []
    s = int(np.argmin(ok))
    r, i = [], 0
    q = np.roll(ok, -s)
    while i < n:
        if q[i]:
            j = i
            while j < n and q[j]:
                j += 1
            r.append(((i + s) % n, j - i))
            i = j
        else:
            i += 1
    return r


def _soft(P, s, closed):
    """Сгладить ломаную вдоль неё самой: s — сигма в точках."""
    n = len(P)
    if n < 5 or s < 0.3:
        return P
    r = int(3 * s) + 1
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / s) ** 2)
    k /= k.sum()
    if closed:
        m = int(math.ceil(r / n))
        Q = np.concatenate([P] * (2 * m + 1))
        return np.stack([np.convolve(Q[:, i], k, "same") for i in (0, 1)], 1)[m * n : (m + 1) * n]
    A = 2 * P[0] - P[1 : min(n, r + 1)][::-1]
    B = 2 * P[-1] - P[max(0, n - 1 - r) : -1][::-1]
    Q = np.concatenate([A, P, B])
    return np.stack([np.convolve(Q[:, i], k, "same") for i in (0, 1)], 1)[len(A) : len(A) + n]


def _path(L, closed=True):
    p = skia.Path()
    for P in L:
        if len(P) < 3:
            continue
        P = P[:: max(1, len(P) // 160)] if len(P) > 200 else P
        if closed:
            M = (P + np.roll(P, -1, 0)) / 2
            p.moveTo(*map(float, M[-1]))
            for a, b in zip(P, M):
                p.quadTo(float(a[0]), float(a[1]), float(b[0]), float(b[1]))
            p.close()
        else:
            p.moveTo(*map(float, P[0]))
            for a, b in zip(P[1:-1], (P[1:-1] + P[2:]) / 2):
                p.quadTo(float(a[0]), float(a[1]), float(b[0]), float(b[1]))
            p.lineTo(*map(float, P[-1]))
    return p


def _outer(m, s, lo=60):
    C, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    return [_soft(c[:, 0].astype("f8"), s, True) for c in C if len(c) > lo]


def axes(fing, back):
    """Оси кисти в мире: y — куда пальцы, z — куда тыльная сторона, x — от большого пальца (правая рука)."""
    y = un(fing)
    z = np.asarray(back, "f8")
    z = un(z - y * (z @ y))
    return np.stack([np.cross(y, z), y, z], 1)


class Kist:
    """Одна кисть, обведённая из камеры v. p — запястье в мире, R — оси (axes), left — левая рука, k — во сколько раз больше настоящей (м → единицы мира)."""

    def __init__(s, v, ps, p, R, left=False, k=1.0, L=(-0.62, -0.68, 0.38), ss=None, th=0.10, soft=1.0):
        V, J, N = pose(ps)
        T, PA, NA = _topo()
        if left:
            V, J, N = V * [-1, 1, 1], J * [-1, 1, 1, -1, 1, 1], N * [-1, 1, 1]
        s.R, s.p, s.k = np.asarray(R, "f8"), np.asarray(p, "f8"), k
        w = V @ s.R.T * k + s.p
        c = (w - v.E) @ v.R.T
        z = np.maximum(c[:, 2], 1e-3)
        x, y = v.W / 2 + v.F * c[:, 0] / z, v.H / 2 - v.F * c[:, 1] / z
        u = np.unique(T)
        x0, x1, y0, y1 = x[u].min(), x[u].max(), y[u].min(), y[u].max()
        s.box = (x0, y0, x1, y1)
        g = max(x1 - x0, y1 - y0, 1.0)
        s.a = a = ss or min(4.0, 760.0 / g)  # точек растра в точке кадра
        o = np.array([x0 - 6 / a, y0 - 6 / a])
        W_, H_ = int((x1 - x0) * a) + 14, int((y1 - y0) * a) + 14
        X, Y = (x - o[0]) * a, (y - o[1]) * a
        Z, I = _rast(X, Y, 1 / z, T, PA, NA, V, H_, W_)
        s.ok = I >= 0
        m = np.where(s.ok, 255, 0).astype("u1")
        dep = np.where(s.ok, 1 / np.maximum(Z, 1e-9), 1e6) / k  # метры
        pa = np.where(s.ok, PA[np.maximum(I, 0)], -1)
        na = s.ok & NA[np.maximum(I, 0)]
        q = a * soft * 1.5  # сигма сглаживания
        back_ = lambda P: P / a + o
        s.sil = _path([back_(P) for P in _outer(m, q)])
        # линии: край фаланги там, где за ней дальше лежит другая часть кисти
        s.ln = []
        E = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
        d0 = cv2.dilate(np.where(s.ok, dep, 0).astype("f4"), E)
        for k_ in range(0, 16):
            f = (pa == k_).astype("u1") * 255
            if (f > 0).sum() < 40:
                continue
            C, _ = cv2.findContours(f, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            for c_ in C:
                P = c_[:, 0]
                if len(P) < 24:
                    continue
                D = np.roll(P, -4, 0) - np.roll(P, 4, 0)
                n = np.stack([D[:, 1], -D[:, 0]], 1) / np.maximum(np.linalg.norm(D, axis=1), 1e-6)[:, None]
                h = max(2.0, 1.2 * a)
                qx, qy = np.clip((P + n * h).round().astype(int).T, 0, [[W_ - 1], [H_ - 1]])
                if (pa[qy, qx] == k_).mean() > 0.5:  # нормаль смотрела внутрь
                    n = -n
                    qx, qy = np.clip((P + n * h).round().astype(int).T, 0, [[W_ - 1], [H_ - 1]])
                own = dep[P[:, 1], P[:, 0]]
                on = (pa[qy, qx] >= 0) & (pa[qy, qx] != k_) & (dep[qy, qx] - own > 0.0038)
                on = cv2.morphologyEx(np.concatenate([on] * 3).astype("u1")[None], cv2.MORPH_CLOSE, np.ones((1, 9), "u1"))[0][len(on) : 2 * len(on)] > 0
                for i, l in _runs(on):
                    if l < 9 * a:
                        continue
                    r = P[(i + np.arange(l)) % len(P)].astype("f8")
                    s.ln.append(back_(_soft(r, q, l == len(P))))
        s.lines = _path(s.ln, False)
        # тень: одна, с ровным краем
        fn = np.cross(w[T[:, 1]] - w[T[:, 0]], w[T[:, 2]] - w[T[:, 0]])
        vn = np.zeros_like(w)
        for i in range(3):
            for ax in range(3):
                vn[:, ax] += np.bincount(T[:, i], fn[:, ax], len(w))
        vn /= np.maximum(np.linalg.norm(vn, axis=1, keepdims=True), 1e-12)
        if (vn[u] * (w[u] - w[u].mean(0))).sum() < 0:
            vn = -vn
        l_ = (vn @ un(L)).astype("f4")
        lit = np.where(s.ok, l_[T[np.maximum(I, 0)]].mean(-1), 0).astype("f4")
        b = 5.0 * a * soft
        ok = s.ok.astype("f4")
        # внутри каждой фаланги размываем отдельно, чтобы край тени не лез на соседний палец
        acc, cnt = np.zeros_like(lit), np.zeros_like(lit)
        z_ = 2 if a > 1.6 else 1
        for k_ in np.unique(pa[s.ok]):
            f = (pa == k_).astype("f4")
            f_ = cv2.resize(f, None, fx=1 / z_, fy=1 / z_, interpolation=cv2.INTER_AREA)
            q_ = cv2.resize(lit * f, None, fx=1 / z_, fy=1 / z_, interpolation=cv2.INTER_AREA)
            A = cv2.GaussianBlur(q_, (0, 0), b / z_) / np.maximum(cv2.GaussianBlur(f_, (0, 0), b / z_), 1e-3)
            A = cv2.resize(A, (W_, H_), interpolation=cv2.INTER_LINEAR)
            acc += A * f
        s.lit = acc
        sh = ((acc < th) & s.ok).astype("u1") * 255
        s.sh = _path([back_(P) for P in _outer(sh, q, int(14 * a))])
        s.sh.setFillType(skia.PathFillType.kEvenOdd)
        # ногти — только если видны широко
        s.nl = []
        for k_ in (3, 6, 9, 12, 15):
            f = (na & (pa == k_)).astype("u1") * 255
            if (f > 0).sum() > 30 * a * a:
                s.nl += [back_(P) for P in _outer(f, 1.2 * a, 12)]
        s.nails = _path(s.nl)
        # складки на суставах: две короткие дужки поперёк пальца с тыльной стороны
        s.cr = []
        G = lambda P: (np.asarray(P) @ s.R.T * k + s.p)
        for f in range(1, 5):
            for i, w_ in ((1, 0.0052), (2, 0.0042)):
                a0, a1, nn = J[f * 3 + i, :3], J[f * 3 + i, 3:], N[f * 3 + i]
                up = un(nn + N[f * 3 + i - 1])
                P0 = a0 + up * (0.0092 if i == 1 else 0.0075)
                W0 = G(P0)
                d_ = un(v.E - W0)
                if (s.R @ up) @ d_ < 0.30:
                    continue
                fu, sd = un(a1 - a0), None
                sd = un(np.cross(fu, up))
                for o_ in (-0.0013, 0.0015):
                    t = np.linspace(-1, 1, 7)
                    P = P0 + sd * (t * w_)[:, None] + fu * (o_ + 0.0011 * (1 - t**2) * np.sign(o_))[:, None] - up * (0.0016 * t**2)[:, None]
                    C = (G(P) - v.E) @ v.R.T
                    xy = np.stack([v.W / 2 + v.F * C[:, 0] / C[:, 2], v.H / 2 - v.F * C[:, 1] / C[:, 2]], 1)
                    mx, my = ((xy[3] - o) * a).round().astype(int)
                    if 0 <= mx < W_ and 0 <= my < H_ and dep[my, mx] * k > C[3, 2] - 0.006 * k and pa[my, mx] in (f * 3 + i, f * 3 + i + 1):
                        s.cr.append(xy)
        s.creases = _path(s.cr, False)

    def draw(s, c, F, lw=2.3, w=1.0, crease=0.55, rim=None):
        """F — краски лица: sk, ss, sd, rim. lw — толщина линии лица в точках кадра."""
        from pero import color

        P = lambda col, a=1.0: skia.Paint(AntiAlias=True, Color4f=color(col, a))
        c.save()
        c.drawPath(s.sil, P(F["sk"]))
        c.save()
        c.clipPath(s.sil, skia.ClipOp.kIntersect, True)
        c.drawPath(s.sh, P(F["ss"]))
        c.drawPath(s.nails, P("#ffffff", 0.16))
        c.restore()

        def st(p, col, a, k):
            q = P(col, a)
            q.setStyle(skia.Paint.kStroke_Style)
            q.setStrokeWidth(k)
            q.setStrokeCap(skia.Paint.kRound_Cap)
            q.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(p, q)

        st(s.nails, F["sd"], 0.75, 0.42 * lw * w)
        if crease:
            st(s.creases, F["sd"], crease, 0.42 * lw * w)
        st(s.lines, "#" + OL, 1.0, 0.86 * lw * w)
        st(s.sil, "#" + OL, 1.0, 1.0 * lw * w)
        c.restore()
