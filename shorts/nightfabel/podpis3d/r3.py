"""Объёмная сцена, покрашенная как рисунок: плоские тона, одна чёткая тень, тонкие линии, световые кромки.

Кадр — среднее из нескольких проходов. В каждом чуть сдвинуты точки и время, отсюда гладкий край и смаз.
"""
import math
import numba as nb
import numpy as np

NJ = nb.njit(cache=True, fastmath=True)
FAR = 1e9


@NJ
def raster(X, Y, Q, T, Z, I, A):
    """Q = 1/глубина, больше — ближе. I — номер треугольника, A — место внутри него."""
    H, W = Z.shape
    Z[:] = 0
    I[:] = -1
    for i in range(T.shape[0]):
        a, b, c = T[i, 0], T[i, 1], T[i, 2]
        q0, q1, q2 = Q[a], Q[b], Q[c]
        if q0 <= 0 or q1 <= 0 or q2 <= 0:
            continue
        x0, y0, x1, y1, x2, y2 = X[a], Y[a], X[b], Y[b], X[c], Y[c]
        xa, xb, ya, yb = min(x0, x1, x2), max(x0, x1, x2), min(y0, y1, y2), max(y0, y1, y2)
        if xb < 0 or yb < 0 or xa > W - 1 or ya > H - 1:
            continue
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(d) < 1e-9:
            continue
        i0, i1, j0, j1 = max(0, math.ceil(xa)), min(W - 1, math.floor(xb)), max(0, math.ceil(ya)), min(H - 1, math.floor(yb))
        ux, uy, vx, vy = (y2 - y0) / d, -(x2 - x0) / d, -(y1 - y0) / d, (x1 - x0) / d
        for y in range(j0, j1 + 1):
            u = (i0 - x0) * ux + (y - y0) * uy
            v = (i0 - x0) * vx + (y - y0) * vy
            for x in range(i0, i1 + 1):
                if u >= -1e-6 and v >= -1e-6 and u + v <= 1.000001:
                    z = q0 + u * (q1 - q0) + v * (q2 - q0)
                    if z > Z[y, x]:
                        Z[y, x] = z
                        I[y, x] = i
                        A[y, x, 0] = u
                        A[y, x, 1] = v
                u += ux
                v += vx


@NJ
def resolve(Z, I, A, T, Q, N, U, G, O, E, R, F, jx, jy, pos, nor, dep, mid, oid, uv):
    H, W = Z.shape
    for y in range(H):
        b = (H * 0.5 - y - jy) / F
        for x in range(W):
            a = (x + jx - W * 0.5) / F
            dx = R[0, 0] * a + R[1, 0] * b + R[2, 0]
            dy = R[0, 1] * a + R[1, 1] * b + R[2, 1]
            dz = R[0, 2] * a + R[1, 2] * b + R[2, 2]
            i = I[y, x]
            w = 1 / Z[y, x] if i >= 0 else FAR
            g = -E[2] / dz if dz < -1e-6 else FAR
            if g < w and g < 600:  # земля — просто плоскость z = 0
                mid[y, x], oid[y, x], dep[y, x] = 0, 0, g
                nor[y, x, 0], nor[y, x, 1], nor[y, x, 2] = 0, 0, 1
                pos[y, x, 0], pos[y, x, 1], pos[y, x, 2] = E[0] + dx * g, E[1] + dy * g, 0
            elif i >= 0:
                t0, t1, t2 = T[i, 0], T[i, 1], T[i, 2]
                u, v = A[y, x, 0], A[y, x, 1]
                k0, k1, k2 = (1 - u - v) * Q[t0] * w, u * Q[t1] * w, v * Q[t2] * w
                nx = k0 * N[t0, 0] + k1 * N[t1, 0] + k2 * N[t2, 0]
                ny = k0 * N[t0, 1] + k1 * N[t1, 1] + k2 * N[t2, 1]
                nz = k0 * N[t0, 2] + k1 * N[t1, 2] + k2 * N[t2, 2]
                s = 1 / math.sqrt(nx * nx + ny * ny + nz * nz + 1e-12)
                if nx * dx + ny * dy + nz * dz > 0:
                    s = -s
                nor[y, x, 0], nor[y, x, 1], nor[y, x, 2] = nx * s, ny * s, nz * s
                pos[y, x, 0], pos[y, x, 1], pos[y, x, 2] = E[0] + dx * w, E[1] + dy * w, E[2] + dz * w
                uv[y, x, 0] = k0 * U[t0, 0] + k1 * U[t1, 0] + k2 * U[t2, 0]
                uv[y, x, 1] = k0 * U[t0, 1] + k1 * U[t1, 1] + k2 * U[t2, 1]
                mid[y, x], oid[y, x], dep[y, x] = G[i], O[i], w
            else:
                mid[y, x], oid[y, x], dep[y, x] = -1, -1, FAR
                pos[y, x, 0], pos[y, x, 1], pos[y, x, 2] = dx, dy, dz


@NJ
def balls(B, BM, E, R, F, jx, jy, pos, nor, dep, mid, oid):
    """Клубы дыма: шары без сетки. Столбцы B: место, радиус, середина всего облака — свет ложится на облако целиком."""
    H, W = dep.shape
    for k in range(B.shape[0]):
        r = B[k, 3]
        if r <= 0:
            continue
        c0, c1, c2 = B[k, 0] - E[0], B[k, 1] - E[1], B[k, 2] - E[2]
        cx = c0 * R[0, 0] + c1 * R[0, 1] + c2 * R[0, 2]
        cy = c0 * R[1, 0] + c1 * R[1, 1] + c2 * R[1, 2]
        cz = c0 * R[2, 0] + c1 * R[2, 1] + c2 * R[2, 2]
        if cz - r < 0.25:
            continue
        q = F * r / (cz - r) * 1.1 + 2
        px, py = W * 0.5 + F * cx / cz - jx, H * 0.5 - F * cy / cz - jy
        cc = c0 * c0 + c1 * c1 + c2 * c2 - r * r
        for y in range(max(0, int(py - q)), min(H, int(py + q) + 1)):
            b = (H * 0.5 - y - jy) / F
            for x in range(max(0, int(px - q)), min(W, int(px + q) + 1)):
                a = (x + jx - W * 0.5) / F
                dx = R[0, 0] * a + R[1, 0] * b + R[2, 0]
                dy = R[0, 1] * a + R[1, 1] * b + R[2, 1]
                dz = R[0, 2] * a + R[1, 2] * b + R[2, 2]
                aa, bb = dx * dx + dy * dy + dz * dz, dx * c0 + dy * c1 + dz * c2
                D = bb * bb - aa * cc
                if D < 0:
                    continue
                t = (bb - math.sqrt(D)) / aa
                if t < dep[y, x] and E[2] + dz * t > 0:
                    dep[y, x], mid[y, x], oid[y, x] = t, BM[k], 900
                    pos[y, x, 0], pos[y, x, 1], pos[y, x, 2] = E[0] + dx * t, E[1] + dy * t, E[2] + dz * t
                    g0, g1, g2 = pos[y, x, 0] - B[k, 4], pos[y, x, 1] - B[k, 5], pos[y, x, 2] - B[k, 6]
                    g = 1 / math.sqrt(g0 * g0 + g1 * g1 + g2 * g2 + 1e-6)
                    n0, n1, n2 = 0.42 * (dx * t - c0) / r + g0 * g, 0.42 * (dy * t - c1) / r + g1 * g, 0.42 * (dz * t - c2) / r + g2 * g
                    g = 1 / math.sqrt(n0 * n0 + n1 * n1 + n2 * n2 + 1e-6)
                    nor[y, x, 0], nor[y, x, 1], nor[y, x, 2] = n0 * g, n1 * g, n2 * g


@NJ
def ss(a, b, x):
    k = (x - a) / (b - a)
    k = 0.0 if k < 0 else 1.0 if k > 1 else k
    return k * k * (3 - 2 * k)


@NJ
def tap(T, u, v, o):
    """Точка рисунка с плавным переходом между пикселями."""
    H, W = T.shape[0], T.shape[1]
    u = min(max(u - 0.5, 0.0), W - 1.001)
    v = min(max(v - 0.5, 0.0), H - 1.001)
    i, j = int(u), int(v)
    a, b = u - i, v - j
    for k in range(T.shape[2]):
        o[k] = (T[j, i, k] * (1 - a) + T[j, i + 1, k] * a) * (1 - b) + (T[j + 1, i, k] * (1 - a) + T[j + 1, i + 1, k] * a) * b


@NJ
def shade(pos, nor, dep, mid, oid, uv, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, soot, out):
    """MT: свет, основа, тень, линия, штрих, отсвет. FL: жёсткая, светится, линии, штрих, рисунок, копоть, свет в тени."""
    H, W = dep.shape
    # свет в осях экрана: по нему кладутся отсвет и штрих на круглых вещах
    lx, ly = L[0] * R[0, 0] + L[1] * R[0, 1] + L[2] * R[0, 2], L[0] * R[1, 0] + L[1] * R[1, 1] + L[2] * R[1, 2]
    q = 1 / math.sqrt(lx * lx + ly * ly + 1e-9)
    lx, ly = lx * q, ly * q
    t4, c, d8 = np.zeros(4, np.float32), np.zeros(3, np.float32), np.zeros((8, 2), np.int64)
    S = SH.shape[0]
    for y in range(H):
        for x in range(W):
            m = mid[y, x]
            w = dep[y, x]
            if m < 0:
                dx, dy, dz = pos[y, x, 0], pos[y, x, 1], pos[y, x, 2]
                az, el = math.degrees(math.atan2(dy, dx)), math.degrees(math.atan2(dz, math.sqrt(dx * dx + dy * dy)))
                tap(SK, (sk[0] - az) * sk[2], (sk[1] - el) * sk[2], t4[:3])
                c[0], c[1], c[2] = t4[0], t4[1], t4[2]
            else:
                p0, p1, p2 = pos[y, x, 0], pos[y, x, 1], pos[y, x, 2]
                n0, n1, n2 = nor[y, x, 0], nor[y, x, 1], nor[y, x, 2]
                ndl = n0 * L[0] + n1 * L[1] + n2 * L[2]
                hard, emi, lw, hiw, tex, sooty = FL[m, 0], FL[m, 1], FL[m, 2], FL[m, 3], FL[m, 4], FL[m, 5]
                lit = 1.0 if ndl > 0.06 else 0.0
                if lit > 0 and emi == 0:
                    a0, a1, a2 = p0 + n0 * 0.035, p1 + n1 * 0.035, p2 + n2 * 0.035
                    u = (a0 * sh[0, 0] + a1 * sh[0, 1] + a2 * sh[0, 2]) * sh[3, 0] + sh[3, 1]
                    v = (a0 * sh[1, 0] + a1 * sh[1, 1] + a2 * sh[1, 2]) * sh[3, 0] + sh[3, 2]
                    i, j = int(u), int(v)
                    if 0 <= i < S and 0 <= j < S:
                        if SH[j, i] > a0 * sh[2, 0] + a1 * sh[2, 1] + a2 * sh[2, 2] + sh[4, 0] + 0.03:
                            lit = 0.0
                f = 1 - math.exp(-max(0.0, w - fog[3]) / fog[4])
                if m == 0:  # земля: рисунок сверху
                    tap(GT, (p0 - gt[0]) * gt[2], (gt[1] - p1) * gt[2], t4[:3])
                    k = 1.0 if lit > 0 else 0.46
                    c[0], c[1], c[2] = t4[0] * k, t4[1] * k, t4[2] * (k * 0.86 + 0.14)
                else:
                    k = ss(0.22, 0.95, ndl)
                    g = 0.93 + 0.12 * ss(0.0, 3.4, p2)
                    fl = max(0.0, 0.62 * n0 + 0.55 * n1 + 0.30 * n2)
                    ta = 0.0
                    if tex > 0 and uv[y, x, 0] >= 0:
                        tap(TX, uv[y, x, 0], uv[y, x, 1], t4)
                        ta = t4[3] / 255.0
                    for i in range(3):
                        lt, md, sd, bk = MT[m, 0, i], MT[m, 1, i], MT[m, 2, i], MT[m, 5, i]
                        if emi > 0:
                            q = md
                        elif lit > 0:
                            q = (md + (lt - md) * k) * g
                        else:
                            q = sd + (md - sd) * 0.16 * ss(-0.7, 0.6, n2) + (bk - sd) * 0.30 * fl
                        if ta > 0:
                            z = t4[i]
                            if emi == 0 and lit == 0:
                                r = sd / max(md, 1.0)
                                z *= 0.30 if r < 0.30 else 0.72 if r > 0.72 else r
                            elif emi == 0:
                                z *= 0.90 + 0.14 * k
                            q += (z - q) * ta
                        c[i] = min(q, 255.0)
                    if hard == 0 and emi == 0:
                        a, b = n0 * R[0, 0] + n1 * R[0, 1] + n2 * R[0, 2], n0 * R[1, 0] + n1 * R[1, 1] + n2 * R[1, 2]
                        sd = a * lx + b * ly
                        z = ss(0.64, 0.70, -sd) * 0.42
                        h = ss(0.72, 0.75, sd) * (1 - ss(0.86, 0.89, sd)) * hiw * lit
                        for i in range(3):
                            c[i] += (MT[m, 5, i] - c[i]) * z
                            c[i] += (MT[m, 4, i] - c[i]) * h
                    if sooty > 0 and soot[3] > 0:
                        a, b, z = p0 - soot[0], p1 - soot[1], p2 - soot[2]
                        h = math.sin(a * 9.1 + 2.2 * math.sin(z * 3.7 + b)) + math.sin(z * 7.9 + 1.9 * math.sin(a * 4.1 - b * 3.0)) + math.sin(b * 8.3 + a * 3.1 + 1.6 * math.sin(z * 4.9))
                        z = math.sqrt(a * a + b * b + (z - 1.15) * (z - 1.15))  # края обуглены, середина почти чистая
                        h = (0.16 + 0.62 * ss(1.05, 1.2, 0.33 * h + 1.55 * ss(0.75, 1.80, z))) * soot[3]
                        c[0] += (30 - c[0]) * h
                        c[1] += (22 - c[1]) * h
                        c[2] += (36 - c[2]) * h
                # прожектор подсвечивает то, на что попал
                a, b, z = p0 - lamp[0], p1 - lamp[1], p2 - lamp[2]
                s = a * lamp[3] + b * lamp[4] + z * lamp[5]
                if s > 0 and emi == 0:
                    r2 = a * a + b * b + z * z
                    if s * s > lamp[6] * r2 and (a * n0 + b * n1 + z * n2) < 0:
                        k = 0.30 * max(0.0, 1 - s / lamp[7])
                        c[0] += (255 - c[0]) * k
                        c[1] += (238 - c[1]) * k
                        c[2] += (176 - c[2]) * k
                # линии: тёмная там, где вещь заходит за вещь, светлая — на освещённом ребре
                u = F / w
                if lw > 0:
                    r = 3 if u > 420 else 2 if u > 75 else 1
                    e = int(0.71 * r + 0.5)
                    d8[0, 0], d8[0, 1], d8[1, 0], d8[1, 1], d8[2, 0], d8[2, 1], d8[3, 0], d8[3, 1] = r, 0, -r, 0, 0, r, 0, -r
                    d8[4, 0], d8[4, 1], d8[5, 0], d8[5, 1], d8[6, 0], d8[6, 1], d8[7, 0], d8[7, 1] = e, e, -e, e, e, -e, -e, -e
                    ink, li = 0.0, 0.0
                    ps = r / u
                    for i in range(8):
                        X, Y = x + d8[i, 0], y + d8[i, 1]
                        if X < 0 or Y < 0 or X >= W or Y >= H:
                            continue
                        mq = mid[Y, X]
                        if mq < 0 or (mq == 0 and m == 0):
                            continue
                        a, b, z = pos[Y, X, 0] - p0, pos[Y, X, 1] - p1, pos[Y, X, 2] - p2
                        h = a * n0 + b * n1 + z * n2
                        if h > 0.05 + 2.2 * ps and dep[Y, X] < w:
                            ink = 1.0
                            break
                        if m == 0 or oid[Y, X] == 900:
                            continue
                        nn = n0 * nor[Y, X, 0] + n1 * nor[Y, X, 1] + n2 * nor[Y, X, 2]
                        if nn < 0.86 and a * a + b * b + z * z < 30 * ps * ps:
                            if h > 0.05 * ps:
                                ink = max(ink, 0.62)
                            elif h < -0.05 * ps and hard > 0:
                                z = nor[Y, X, 0] * L[0] + nor[Y, X, 1] * L[1] + nor[Y, X, 2] * L[2]
                                if ndl >= z:
                                    li = 1.0
                    if ink > 0:
                        k = ink * lw * (1 - f)
                        for i in range(3):
                            c[i] += (MT[m, 3, i] - c[i]) * k
                    elif li > 0 and emi == 0:
                        k = hiw * (1 - f) * (1.0 if lit > 0 else 0.22)
                        for i in range(3):
                            c[i] += (MT[m, 4, i] - c[i]) * k
                for i in range(3):
                    c[i] += (fog[i] - c[i]) * f
            # луч прожектора в воздухе
            b = (H * 0.5 - y) / F
            a = (x - W * 0.5) / F
            d0 = R[0, 0] * a + R[1, 0] * b + R[2, 0]
            d1 = R[0, 1] * a + R[1, 1] * b + R[2, 1]
            d2 = R[0, 2] * a + R[1, 2] * b + R[2, 2]
            m0, m1, m2 = E[0] - lamp[0], E[1] - lamp[1], E[2] - lamp[2]
            da, ma = d0 * lamp[3] + d1 * lamp[4] + d2 * lamp[5], m0 * lamp[3] + m1 * lamp[4] + m2 * lamp[5]
            dd, dm, mm = d0 * d0 + d1 * d1 + d2 * d2, d0 * m0 + d1 * m1 + d2 * m2, m0 * m0 + m1 * m1 + m2 * m2
            A2, B2, C2 = da * da - lamp[6] * dd, da * ma - lamp[6] * dm, ma * ma - lamp[6] * mm
            D = B2 * B2 - A2 * C2
            if D > 0 and abs(A2) > 1e-9:
                r = math.sqrt(D)
                a, b = (-B2 - r) / A2, (-B2 + r) / A2
                if a > b:
                    a, b = b, a
                if A2 > 0:
                    if ma + da * (b + 1) > 0:
                        a, b = b, FAR
                    else:
                        a, b = 0.0, a
                a, b = max(a, 0.0), min(b, w)
                if da > 0:
                    b = min(b, (lamp[7] - ma) / da)
                elif da < 0:
                    a = max(a, (lamp[7] - ma) / da)
                if b > a:
                    s = ma + da * (a + b) * 0.5
                    if s > 0:
                        k = (b - a) * math.sqrt(dd) / (2 * s * math.sqrt(1 / lamp[6] - 1) + 1e-6)
                        k = ss(0.0, 0.62, k) * (1 - s / lamp[7]) ** 1.25 * lamp[8]
                        c[0] += (255 - c[0]) * k
                        c[1] += (241 - c[1]) * k
                        c[2] += (190 - c[2]) * k
            out[y, x, 0], out[y, x, 1], out[y, x, 2], out[y, x, 3] = int(c[2] + 0.5), int(c[1] + 0.5), int(c[0] + 0.5), 255


class View:
    """Глаз в E смотрит в точку at. fov — ширина обзора в градусах."""

    def __init__(s, E, at, fov, W, H, roll=0.0):
        s.E = np.asarray(E, "f8")
        f = np.asarray(at, "f8") - s.E
        f /= np.linalg.norm(f)
        r = np.cross(f, [0, 0, 1.0])
        r /= np.linalg.norm(r)
        u = np.cross(r, f)
        a = math.radians(roll)
        r, u = r * math.cos(a) + u * math.sin(a), u * math.cos(a) - r * math.sin(a)
        s.R = np.stack([r, u, f])
        s.F = W / 2 / math.tan(math.radians(fov) / 2)
        s.W, s.H = W, H

    def to2d(s, p):
        c = (np.asarray(p, "f8") - s.E) @ s.R.T
        return s.W / 2 + s.F * c[..., 0] / c[..., 2], s.H / 2 - s.F * c[..., 1] / c[..., 2], c[..., 2]


class Shot:
    """Память под один размер кадра."""

    def __init__(s, W, H, S=2048):
        s.W, s.H, s.S = W, H, S
        f, i = "f4", "i4"
        s.Z, s.I, s.A = np.zeros((H, W), f), np.zeros((H, W), i), np.zeros((H, W, 2), f)
        s.pos, s.nor, s.dep = np.zeros((H, W, 3), f), np.zeros((H, W, 3), f), np.zeros((H, W), f)
        s.mid, s.oid, s.uv = np.zeros((H, W), "i2"), np.zeros((H, W), "i2"), np.zeros((H, W, 2), f)
        s.SZ, s.SI, s.SA = np.zeros((S, S), f), np.zeros((S, S), i), np.zeros((S, S, 2), f)
        s.out = np.zeros((H, W, 4), "u1")

    def go(s, view, P, N, sc, L, centre, half, B=None, BM=None, jit=(0, 0), sj=(0, 0), lamp=None, soot=(0, 0, 0, 0)):
        L = np.asarray(L, "f8") / np.linalg.norm(L)
        # карта тени
        a = np.cross(L, [0, 0, 1.0])
        a /= np.linalg.norm(a)
        b = np.cross(a, L)
        k = s.S / (2 * half)
        M = np.zeros((5, 3))
        M[0], M[1], M[2] = a, b, L
        M[3] = k, s.S / 2 - k * (a @ centre) + sj[0], s.S / 2 - k * (b @ centre) + sj[1]
        M[4, 0] = 200.0
        Q = P @ L + 200.0
        raster(P @ a * k + M[3, 1], P @ b * k + M[3, 2], Q, sc["T"], s.SZ, s.SI, s.SA)
        # кадр
        c = (P - view.E) @ view.R.T
        q = np.where(c[:, 2] > 0.03, 1 / np.maximum(c[:, 2], 0.03), 0.0)
        X = s.W / 2 + view.F * c[:, 0] * q - jit[0]
        Y = s.H / 2 - view.F * c[:, 1] * q - jit[1]
        raster(X, Y, q, sc["T"], s.Z, s.I, s.A)
        resolve(s.Z, s.I, s.A, sc["T"], q, N, sc["U"], sc["G"], sc["O"], view.E, view.R, view.F, jit[0], jit[1], s.pos, s.nor, s.dep, s.mid, s.oid, s.uv)
        if B is not None and len(B):
            balls(np.asarray(B, "f8"), np.asarray(BM, "i4"), view.E, view.R, view.F, jit[0], jit[1], s.pos, s.nor, s.dep, s.mid, s.oid)
        shade(s.pos, s.nor, s.dep, s.mid, s.oid, s.uv, sc["MT"], sc["FL"], view.E, view.R, view.F, L, s.SZ, M, sc["TX"], sc["GT"], sc["gt"], sc["SK"], sc["sk"], sc["fog"], np.asarray(lamp, "f8"), np.asarray(soot, "f8"), s.out)
        return s.out
