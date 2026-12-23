"""Тот же художник, что ../d3/r4.py, но быстрее и без ряби.

Что добавлено: тень и вещи раскладываются строками (в 3–8 раз быстрее), у рисунков есть уменьшенные копии
для дальних мест, отражение считается вполовину мельче, повторные проходы идут только там, где картинка меняется.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "d3"))
import r4
from r4 import *
from r4 import FAR, NJ, NOLAMP, Under, balls, cv2, envat, h01, math, nb, nearclip, np, room, ss, tap


@NJ
def span(f0, k, a, b):
    """Оставить от [a, b] место, где f0 + k·x >= 0."""
    if k > 1e-12:
        return max(a, -f0 / k), b
    if k < -1e-12:
        return a, min(b, -f0 / k)
    return (a, b) if f0 >= 0 else (1.0, 0.0)


@NJ
def depth(X, Y, Q, T, Z):
    """Только глубина: карта тени."""
    H, W = Z.shape
    Z[:] = 0
    e = 1e-6
    for i in range(T.shape[0]):
        a, b, c = T[i, 0], T[i, 1], T[i, 2]
        x0, y0, x1, y1, x2, y2 = X[a], Y[a], X[b], Y[b], X[c], Y[c]
        xa, xb, ya, yb = min(x0, x1, x2), max(x0, x1, x2), min(y0, y1, y2), max(y0, y1, y2)
        if xb < 0 or yb < 0 or xa > W - 1 or ya > H - 1:
            continue
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(d) < 1e-9:
            continue
        i0, i1, j0, j1 = max(0, math.ceil(xa)), min(W - 1, math.floor(xb)), max(0, math.ceil(ya)), min(H - 1, math.floor(yb))
        if i1 < i0 or j1 < j0:
            continue
        ux, uy, vx, vy = (y2 - y0) / d, -(x2 - x0) / d, -(y1 - y0) / d, (x1 - x0) / d
        q0, zu, zv = Q[a], Q[b] - Q[a], Q[c] - Q[a]
        zx = np.float32(zu * ux + zv * vx)
        for y in range(j0, j1 + 1):
            u, v = -x0 * ux + (y - y0) * uy, -x0 * vx + (y - y0) * vy
            p, q = span(u + e, ux, float(i0), float(i1))
            p, q = span(v + e, vx, p, q)
            p, q = span(1 + e - u - v, -ux - vx, p, q)
            if q < p:
                continue
            s, t = math.ceil(p), math.floor(q)
            z0 = np.float32(q0 + u * zu + v * zv + s * (zu * ux + zv * vx))
            R = Z[y, s : t + 1]
            for k in range(t - s + 1):
                z = z0 + zx * np.float32(k)
                R[k] = z if z > R[k] else R[k]


@NJ
def raster(X, Y, Q, T, Z, I, G, FL, U, TX):
    """Глубина и номер грани. У вещей с вырезом пустые места рисунка пропускаются."""
    H, W = Z.shape
    Z[:] = 0
    I[:] = -1
    h, w_ = TX.shape[0], TX.shape[1]
    e = 1e-6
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
        if i1 < i0 or j1 < j0:
            continue
        cut = FL[G[i], 6]
        ux, uy, vx, vy = (y2 - y0) / d, -(x2 - x0) / d, -(y1 - y0) / d, (x1 - x0) / d
        zu, zv = q1 - q0, q2 - q0
        zx = np.float32(zu * ux + zv * vx)
        for y in range(j0, j1 + 1):
            u, v = -x0 * ux + (y - y0) * uy, -x0 * vx + (y - y0) * vy
            p, q = span(u + e, ux, float(i0), float(i1))
            p, q = span(v + e, vx, p, q)
            p, q = span(1 + e - u - v, -ux - vx, p, q)
            if q < p:
                continue
            s, t = math.ceil(p), math.floor(q)
            z0 = np.float32(q0 + u * zu + v * zv + s * (zu * ux + zv * vx))
            R, J = Z[y, s : t + 1], I[y, s : t + 1]
            if cut > 0:
                th = 127 if cut == 1 else 60
                for k in range(t - s + 1):
                    z = z0 + zx * np.float32(k)
                    if z > R[k]:
                        f, g = u + (s + k) * ux, v + (s + k) * vx
                        k0, k1, k2 = (1 - f - g) * q0 / z, f * q1 / z, g * q2 / z
                        m, n = int(k0 * U[a, 0] + k1 * U[b, 0] + k2 * U[c, 0]), int(k0 * U[a, 1] + k1 * U[b, 1] + k2 * U[c, 1])
                        if 0 <= m < w_ and 0 <= n < h and TX[n, m, 3] > th:
                            R[k], J[k] = z, i
            else:
                n = np.int32(i)
                for k in range(t - s + 1):
                    z = z0 + zx * np.float32(k)
                    o = z > R[k]
                    R[k] = z if o else R[k]
                    J[k] = n if o else J[k]


@NJ
def resolve(Z, I, T, X, Y, Q, N, U, G, E, R, F, jx, jy, far, mk, pos, nor, dep, mid, oid, uv, lod):
    H, W = Z.shape
    for y in range(H):
        b = (H * 0.5 - y - jy) / F
        for x in range(W):
            if mk[y, x] == 0:
                continue
            a = (x + jx - W * 0.5) / F
            dx = R[0, 0] * a + R[1, 0] * b + R[2, 0]
            dy = R[0, 1] * a + R[1, 1] * b + R[2, 1]
            dz = R[0, 2] * a + R[1, 2] * b + R[2, 2]
            i = I[y, x]
            w = 1 / Z[y, x] if i >= 0 else FAR
            g = -E[2] / dz if dz < -1e-6 and E[2] > 0 else FAR
            if g < w and g < far:  # земля — просто плоскость z = 0
                mid[y, x], oid[y, x], dep[y, x] = 0, 0, g
                nor[y, x, 0], nor[y, x, 1], nor[y, x, 2] = 0, 0, 1
                pos[y, x, 0], pos[y, x, 1], pos[y, x, 2] = E[0] + dx * g, E[1] + dy * g, 0
                lod[y, x] = g / F * math.sqrt(min(g / max(E[2], 1e-3), 14.0))
            elif i >= 0:
                t0, t1, t2 = T[i, 0], T[i, 1], T[i, 2]
                q0, q1, q2 = Q[t0], Q[t1], Q[t2]
                x0, y0, x1, y1, x2, y2 = X[t0], Y[t0], X[t1], Y[t1], X[t2], Y[t2]
                d = 1 / ((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0))
                ux, uy, vx, vy = (y2 - y0) * d, -(x2 - x0) * d, -(y1 - y0) * d, (x1 - x0) * d
                u, v = (x - x0) * ux + (y - y0) * uy, (x - x0) * vx + (y - y0) * vy
                k0, k1, k2 = (1 - u - v) * q0 * w, u * q1 * w, v * q2 * w
                nx = k0 * N[t0, 0] + k1 * N[t1, 0] + k2 * N[t2, 0]
                ny = k0 * N[t0, 1] + k1 * N[t1, 1] + k2 * N[t2, 1]
                nz = k0 * N[t0, 2] + k1 * N[t1, 2] + k2 * N[t2, 2]
                s = 1 / math.sqrt(nx * nx + ny * ny + nz * nz + 1e-12)
                if nx * dx + ny * dy + nz * dz > 0:
                    s = -s
                nor[y, x, 0], nor[y, x, 1], nor[y, x, 2] = nx * s, ny * s, nz * s
                pos[y, x, 0], pos[y, x, 1], pos[y, x, 2] = E[0] + dx * w, E[1] + dy * w, E[2] + dz * w
                mid[y, x], oid[y, x], dep[y, x] = G[i], 1, w
                e, f = k0 * U[t0, 0] + k1 * U[t1, 0] + k2 * U[t2, 0], k0 * U[t0, 1] + k1 * U[t1, 1] + k2 * U[t2, 1]
                uv[y, x, 0], uv[y, x, 1] = e, f
                if U[t0, 0] >= 0:  # на сколько точек рисунка сдвиг на точку экрана
                    a0, a1, b0, b1, c1, c2 = U[t0, 0] * q0, U[t0, 1] * q0, U[t1, 0] * q1, U[t1, 1] * q1, U[t2, 0] * q2, U[t2, 1] * q2
                    gx, gy = (q1 - q0) * ux + (q2 - q0) * vx, (q1 - q0) * uy + (q2 - q0) * vy
                    ex, ey = ((b0 - a0) * ux + (c1 - a0) * vx - e * gx) * w, ((b0 - a0) * uy + (c1 - a0) * vy - e * gy) * w
                    fx, fy = ((b1 - a1) * ux + (c2 - a1) * vx - f * gx) * w, ((b1 - a1) * uy + (c2 - a1) * vy - f * gy) * w
                    m, n = ex * ex + fx * fx, ey * ey + fy * fy
                    lod[y, x] = math.sqrt(max(m, n)) * 0.7 + math.sqrt(min(m, n)) * 0.3
                else:
                    lod[y, x] = 1.0
            else:
                mid[y, x], oid[y, x], dep[y, x] = -1, -1, FAR
                pos[y, x, 0], pos[y, x, 1], pos[y, x, 2] = dx, dy, dz


@NJ
def tapm(M, u, v, l, o):
    """Точка рисунка из копии нужной мелкости. l — точек рисунка на точку экрана."""
    k = 0
    while k < len(M) - 1 and l > 1.42:
        l *= 0.5
        k += 1
    s = 1.0 / (1 << k)
    tap(M[k], u * s, v * s, o)


@NJ
def shade(pos, nor, dep, mid, oid, uv, lod, mk, bias, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, EV, lg, LT, rm, GD, gd, tn, soot, sl):
    """Как в r4, но рисунки берутся из TX и GT по копиям, а точки без отметки mk пропускаются."""
    H, W = dep.shape
    lx, ly = L[0] * R[0, 0] + L[1] * R[0, 1] + L[2] * R[0, 2], L[0] * R[1, 0] + L[1] * R[1, 1] + L[2] * R[1, 2]
    q = 1 / math.sqrt(lx * lx + ly * ly + 1e-9)
    lx, ly = lx * q, ly * q
    t4, c, d8 = np.zeros(4, np.float32), np.zeros(3, np.float32), np.zeros((8, 2), np.int64)
    ev = np.zeros(3, np.float32)
    S = SH.shape[0]
    for y in range(H):
        for x in range(W):
            if mk[y, x] < 2:
                continue
            m = mid[y, x]
            w = dep[y, x]
            glow = 0.0
            if m < 0:
                dx, dy, dz = pos[y, x, 0], pos[y, x, 1], pos[y, x, 2]
                az, el = math.degrees(math.atan2(dy, dx)), math.degrees(math.atan2(dz, math.sqrt(dx * dx + dy * dy)))
                tap(SK, ((sk[0] - az) % 360.0) * sk[2], (sk[1] - el) * sk[2], t4[:3])
                c[0], c[1], c[2] = t4[0], t4[1], t4[2]
            else:
                p0, p1, p2 = pos[y, x, 0], pos[y, x, 1], pos[y, x, 2]
                n0, n1, n2 = nor[y, x, 0], nor[y, x, 1], nor[y, x, 2]
                ndl = n0 * L[0] + n1 * L[1] + n2 * L[2]
                hard, emi, lw, hiw, tex = FL[m, 0], FL[m, 1], FL[m, 2], FL[m, 3], FL[m, 4]
                lit = 1.0 if ndl > 0.06 else 0.0
                if lit > 0 and emi == 0:
                    a0, a1, a2 = p0 + n0 * sh[4, 1], p1 + n1 * sh[4, 1], p2 + n2 * sh[4, 1]
                    u = (a0 * sh[0, 0] + a1 * sh[0, 1] + a2 * sh[0, 2]) * sh[3, 0] + sh[3, 1]
                    v = (a0 * sh[1, 0] + a1 * sh[1, 1] + a2 * sh[1, 2]) * sh[3, 0] + sh[3, 2]
                    i, j = int(u + 0.5), int(v + 0.5)
                    if 0 <= i < S and 0 <= j < S:
                        if SH[j, i] > a0 * sh[2, 0] + a1 * sh[2, 1] + a2 * sh[2, 2] + sh[4, 0] + sh[4, 1]:
                            lit = 0.0
                f = 1 - math.exp(-max(0.0, w - fog[3]) / fog[4])
                f *= fog[5] + (1 - fog[5]) * math.exp(-max(0.0, p2) / fog[6])
                if m == 0:
                    tapm(GT, (p0 - gt[0]) * gt[2], (gt[1] - p1) * gt[2], lod[y, x] * gt[2] * bias, t4[:3])
                    k = 1.0 if lit > 0 else gt[3]
                    if gd[0] > 0:
                        z = GD[int(p1 * gd[0]) % GD.shape[0], int(p0 * gd[0]) % GD.shape[1]] / 128.0 - 1.0
                        k *= 1.0 + z * gd[1] * max(0.0, 1.0 - w / gd[2])
                    c[0], c[1], c[2] = min(255.0, t4[0] * k), min(255.0, t4[1] * k), min(255.0, t4[2] * (k * 0.86 + 0.14))
                else:
                    k = ss(0.22, 0.95, ndl)
                    g = 0.93 + 0.12 * ss(0.0, hgt, p2)
                    fl = max(0.0, 0.62 * n0 + 0.55 * n1 + 0.30 * n2)
                    ta = 0.0
                    if tex > 0 and uv[y, x, 0] >= 0:
                        tapm(TX, uv[y, x, 0], uv[y, x, 1], lod[y, x] * bias, t4)
                        ta = t4[3] / 255.0
                        if FL[m, 6] == 1:
                            ta = 1.0
                        elif FL[m, 6] == 2:
                            ta = max(0.0, min(1.0, (ta - 0.5) * 2.0))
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
                            if FL[m, 6] == 2:
                                q = q * (1 - ta) + z
                            else:
                                q += (z - q) * ta
                        c[i] = min(q, 255.0)
                    if emi > 0:
                        glow = FL[m, 7] * (ta if tex > 0 and FL[m, 6] == 0 else 1.0)
                    if hard == 0 and emi == 0:
                        a, b = n0 * R[0, 0] + n1 * R[0, 1] + n2 * R[0, 2], n0 * R[1, 0] + n1 * R[1, 1] + n2 * R[1, 2]
                        sd = a * lx + b * ly
                        z = ss(0.64, 0.70, -sd) * 0.42
                        h = ss(0.72, 0.75, sd) * (1 - ss(0.86, 0.89, sd)) * hiw * lit
                        for i in range(3):
                            c[i] += (MT[m, 5, i] - c[i]) * z
                            c[i] += (MT[m, 4, i] - c[i]) * h
                if soot[3] > 0 and sl[m] > 0:  # копоть: края обуглены, середина почти чистая
                    a, b, z = p0 - soot[0], p1 - soot[1], p2 - soot[2]
                    h = math.sin(a * 9.1 + 2.2 * math.sin(z * 3.7 + b)) + math.sin(z * 7.9 + 1.9 * math.sin(a * 4.1 - b * 3.0)) + math.sin(b * 8.3 + a * 3.1 + 1.6 * math.sin(z * 4.9))
                    z = math.sqrt(a * a + b * b + (z - 1.15) * (z - 1.15))
                    h = (0.16 + 0.62 * ss(1.05, 1.2, 0.33 * h + 1.55 * ss(0.75, 1.80, z))) * soot[3]
                    c[0] += (30 - c[0]) * h
                    c[1] += (22 - c[1]) * h
                    c[2] += (36 - c[2]) * h
                if emi == 0:
                    for i in range(3):
                        c[i] = min(255.0, c[i] * tn[i])
                    for i in range(LT.shape[0]):
                        a, b, z = LT[i, 0] - p0, LT[i, 1] - p1, LT[i, 2] - p2
                        r2 = a * a + b * b + z * z
                        r = LT[i, 6]
                        if r2 < r * r:
                            s = math.sqrt(r2) + 1e-6
                            k = (a * n0 + b * n1 + z * n2) / s
                            if LT[i, 8] != 0 or LT[i, 9] != 0 or LT[i, 10] != 0:
                                q = -(a * LT[i, 8] + b * LT[i, 9] + z * LT[i, 10]) / s
                                k *= ss(LT[i, 11] - 0.06, LT[i, 11] + 0.05, q)
                            if k > 0:
                                k = ss(0.0, 0.55, k) * (1 - s / r) ** 2 * LT[i, 7]
                                for q in range(3):
                                    c[q] = min(255.0, c[q] + (c[q] * 0.75 + 0.25 * (MT[m, 1, q] if m > 0 else c[q])) * k * LT[i, 3 + q])
                rf = FL[m, 5]
                if rf > 0:
                    d0, d1, d2 = p0 - E[0], p1 - E[1], p2 - E[2]
                    s = 1 / math.sqrt(d0 * d0 + d1 * d1 + d2 * d2 + 1e-9)
                    d0, d1, d2 = d0 * s, d1 * s, d2 * s
                    if rf >= 2:
                        k = room(TX[0], rm, p0, p1, p2, n0, n1, d0, d1, d2, ev)
                        for i in range(3):
                            c[i] = min(255.0, ev[i])
                        glow = k * FL[m, 7]
                        rf -= 2
                    q = -(d0 * n0 + d1 * n1 + d2 * n2)
                    envat(EV, lg, p0, p1, p2, d0 + 2 * q * n0, d1 + 2 * q * n1, d2 + 2 * q * n2, ev)
                    q = 1 - max(0.0, min(1.0, q))
                    k = min(1.0, rf * (0.16 + 0.84 * q * q * q))
                    z = (ev[0] + ev[1] + ev[2]) / 765.0
                    k = min(1.0, k + rf * 0.55 * ss(0.62, 0.95, z))
                    for i in range(3):
                        c[i] += (ev[i] - c[i]) * k
                    glow = max(glow, rf * 0.35 * ss(0.80, 1.0, z))
                a, b, z = p0 - lamp[0], p1 - lamp[1], p2 - lamp[2]
                s = a * lamp[3] + b * lamp[4] + z * lamp[5]
                if s > 0 and emi == 0:
                    r2 = a * a + b * b + z * z
                    if s * s > lamp[6] * r2 and (a * n0 + b * n1 + z * n2) < 0:
                        k = 0.30 * max(0.0, 1 - s / lamp[7])
                        c[0] += (255 - c[0]) * k
                        c[1] += (238 - c[1]) * k
                        c[2] += (176 - c[2]) * k
                u = F / w
                if lw > 0:
                    r = 3 if u > 420 else 2 if u > 75 else 1
                    if H > 1500:
                        r += 1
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
                        if h > gd[3] + 2.2 * ps and dep[Y, X] < w:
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
                glow *= 1 - 0.6 * f
            if lamp[8] > 0:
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
            out[y, x, 0], out[y, x, 1], out[y, x, 2], out[y, x, 3] = int(c[2] + 0.5), int(c[1] + 0.5), int(c[0] + 0.5), int(min(max(glow, 0.0), 1.0) * 255)


@NJ
def trim(mk, mid, cm, lut, o):
    """Считать только то, что видно в окне, и вещи, которые вылезают за его край."""
    for y in range(mk.shape[0]):
        for x in range(mk.shape[1]):
            k = mk[y, x]
            if k == 2 and cm[y, x] == 0:
                m = mid[y, x]
                if m <= 0 or lut[m] == 0:
                    k = 1
            o[y, x] = k


@NJ
def wetmix(out, ref, mid, pos, dep, mk, GW, gw, E, amt):
    """Отражение в мокрой земле: сильнее вдаль, рвётся рябью. ref — вполовину мельче кадра."""
    H, W = mid.shape
    h, w_ = GW.shape
    t4 = np.zeros(4, np.float32)
    for y in range(H):
        for x in range(W):
            if mid[y, x] != 0 or mk[y, x] < 2:
                continue
            p0, p1, w = pos[y, x, 0], pos[y, x, 1], dep[y, x]
            i, j = int((p0 - gw[0]) * gw[2]), int((gw[1] - p1) * gw[2])
            if not (0 <= i < w_ and 0 <= j < h):
                k = gw[3]
            else:
                k = GW[j, i] / 255.0
            if k <= 0:
                continue
            q = 1 - abs(E[2]) / w
            k *= amt * (0.22 + 0.78 * q * q)
            s = 160.0 / (w + 4) * H / 960.0
            Y = y + s * 0.16 * (math.sin(p0 * 7.3 + 3 * math.sin(p1 * 2.1)) + math.sin(p1 * 9.1 + 2 * math.sin(p0 * 3.7)))
            tap(ref, x * 0.5 + 0.25, Y * 0.5 + 0.25, t4)
            for c in range(3):
                a = float(out[y, x, c])
                out[y, x, c] = int(min(255.0, a * (1 - 0.55 * k) + t4[c] * k))
            a = float(out[y, x, 3])
            out[y, x, 3] = int(min(255.0, max(a, t4[3] * k * 0.8)))


@NJ
def eye(P, E, R):
    """Точки в осях глаза."""
    o = np.empty((P.shape[0], 3))
    for i in range(P.shape[0]):
        a, b, c = P[i, 0] - E[0], P[i, 1] - E[1], P[i, 2] - E[2]
        for k in range(3):
            o[i, k] = a * R[k, 0] + b * R[k, 1] + c * R[k, 2]
    return o


@NJ
def sun(P, M):
    """Точки на карте тени."""
    n = P.shape[0]
    X, Y, Q = np.empty(n), np.empty(n), np.empty(n)
    k = M[3, 0]
    for i in range(n):
        a, b, c = P[i, 0], P[i, 1], P[i, 2]
        X[i] = (a * M[0, 0] + b * M[0, 1] + c * M[0, 2]) * k + M[3, 1]
        Y[i] = (a * M[1, 0] + b * M[1, 1] + c * M[1, 2]) * k + M[3, 2]
        Q[i] = a * M[2, 0] + b * M[2, 1] + c * M[2, 2] + 2000.0
    return X, Y, Q


@NJ
def crossing(T, C, near):
    """0 — никто не пересекает плоскость глаза, 1 — есть такие, 2 — часть вещей целиком сзади."""
    r = 0
    for i in range(T.shape[0]):
        b = (C[T[i, 0], 2] < near) + (C[T[i, 1], 2] < near) + (C[T[i, 2], 2] < near)
        if b == 1 or b == 2:
            return 1
    return r


@NJ
def screen(C, near, W, H, F, jx, jy):
    n = C.shape[0]
    X, Y, Q = np.empty(n), np.empty(n), np.empty(n)
    for i in range(n):
        q = 1 / max(C[i, 2], near * 0.5)
        X[i], Y[i], Q[i] = W * 0.5 + F * C[i, 0] * q - jx, H * 0.5 - F * C[i, 1] * q - jy, q if C[i, 2] >= near else -1.0
    return X, Y, Q


_M = {}
NOSL = np.zeros(4096, "u1")


def mips(a, n=6):
    """Рисунок и его уменьшенные вдвое копии."""
    k = id(a)
    if k not in _M or _M[k][0] is not a:
        L = [np.ascontiguousarray(a)]
        while len(L) < n:
            h, w = L[-1].shape[:2]
            b = cv2.resize(L[-1], (max(2, w // 2), max(2, h // 2)), interpolation=cv2.INTER_AREA)
            L.append(np.ascontiguousarray(b))
        _M[k] = a, tuple(L)
    return _M[k][1]


class Half:
    """Глаз под землёй, кадр вполовину мельче: отражение."""

    def __init__(s, v):
        s.E, s.R, s.F, s.W, s.H = v.E * [1, 1, -1], v.R * [1, 1, -1], v.F / 2, v.W // 2, v.H // 2


class Buf:
    def __init__(s, W, H):
        f = "f4"
        s.Z, s.I = np.zeros((H, W), f), np.zeros((H, W), "i4")
        s.pos, s.nor, s.dep, s.lod = np.zeros((H, W, 3), f), np.zeros((H, W, 3), f), np.zeros((H, W), f), np.zeros((H, W), f)
        s.mid, s.oid, s.uv = np.zeros((H, W), "i2"), np.zeros((H, W), "i2"), np.zeros((H, W, 2), f)
        s.out, s.all, s.trim = np.zeros((H, W, 4), "u1"), np.full((H, W), 2, "u1"), np.zeros((H, W), "u1")


class Shot:
    def __init__(s, W, H, S=2048):
        s.W, s.H, s.S = W, H, S
        s.a, s.b, s.SZ = Buf(W, H), None, np.zeros((S, S), "f4")

    @property
    def mid(s):
        return s.a.mid

    def go(s, view, X, pl, MT, FL, centre, half, jit=(0, 0), sj=(0, 0), lamp=None, B=None, BM=None, near=0.05, LT=None, mk=None, bias=0.5, shadow=True, line=0.05, cm=None, lut=None):
        """mk: 0 — не трогать, 1 — нужна соседям, 2 — считать. bias — насколько резче брать рисунки."""
        LT = pl.LT if LT is None or not len(LT) else np.asarray(LT, "f8")
        P, N, T, G, U = X
        L = pl.L / np.linalg.norm(pl.L)
        a = np.cross(L, [0, 0, 1.0])
        a /= np.linalg.norm(a)
        b = np.cross(a, L)
        k = s.S / (2 * half)
        M = np.zeros((5, 3))
        M[0], M[1], M[2] = a, b, L
        M[3] = k, s.S / 2 - k * (a @ centre) + sj[0], s.S / 2 - k * (b @ centre) + sj[1]
        M[4, 0], M[4, 1] = 2000.0, pl.bias * max(1.0, half / 14)
        if shadow:
            depth(*sun(P, M), T, s.SZ)
        lamp = NOLAMP if lamp is None else np.asarray(lamp, "f8")
        TX, GT, gd = mips(pl.TX), mips(pl.GT), np.array([*pl.gd, line], "f8")

        soot, sl = np.asarray(getattr(pl, "soot", (0.0, 0.0, 0.0, 0.0)), "f8"), getattr(pl, "sl", NOSL)

        def one(v, q_, mk, j, wetb, bias):
            c = eye(P, v.E, v.R)
            T2, G2, C2, N2, U2 = nearclip(T, G, c, N, U, near) if crossing(T, c, near) else (T, G, c, N, U)
            x, y, q = screen(C2, near, v.W, v.H, v.F, j[0], j[1])
            raster(x, y, q, T2, q_.Z, q_.I, G2, FL, U2, pl.TX)
            resolve(q_.Z, q_.I, T2, x, y, q, N2, U2, G2, v.E, v.R, v.F, j[0], j[1], pl.far, mk, q_.pos, q_.nor, q_.dep, q_.mid, q_.oid, q_.uv, q_.lod)
            if B is not None and len(B) and not wetb:
                balls(np.asarray(B, "f8"), np.asarray(BM, "i4"), v.E, v.R, v.F, j[0], j[1], q_.pos, q_.nor, q_.dep, q_.mid, q_.oid)
            if cm is not None and not wetb:
                trim(mk, q_.mid, cm, lut, q_.trim)
                mk = q_.trim
            shade(q_.pos, q_.nor, q_.dep, q_.mid, q_.oid, q_.uv, q_.lod, mk, bias, MT, FL, v.E, v.R, v.F, L, s.SZ, M, TX, GT, pl.gt, pl.SK, pl.sk, pl.fog, lamp, pl.hgt, q_.out, pl.EV, pl.lg, LT, pl.rm, pl.GD, gd, pl.tn, soot, sl)

        mk = s.a.all if mk is None else mk
        if pl.wet > 0:
            if s.b is None:
                s.b = Buf(s.W // 2, s.H // 2)
            one(Half(view), s.b, s.b.all, (jit[0] / 2, jit[1] / 2), True, 1.0)
            n = max(3, int(s.H * pl.smear / 2)) | 1
            ref = cv2.blur(cv2.blur(s.b.out, (1, n)), (1, max(1, int(n * 0.6)) | 1))
            one(view, s.a, mk, jit, False, bias)
            wetmix(s.a.out, ref, s.a.mid, s.a.pos, s.a.dep, mk, pl.GW, pl.gw, view.E, pl.wet)
        else:
            one(view, s.a, mk, jit, False, bias)
        return s.a.out


# ------------------------------------------------------------ сложение проходов
@NJ
def accum(acc, cnt, lo, hi, im, mk, first):
    """Сложить проход. Пока first — ещё и запомнить, где точки разные."""
    H, W = cnt.shape
    for y in range(H):
        for x in range(W):
            if not first and mk[y, x] < 2:
                continue
            for c in range(4):
                v = im[y, x, c]
                acc[y, x, c] += v
                if first:
                    if v < lo[y, x, c]:
                        lo[y, x, c] = v
                    if v > hi[y, x, c]:
                        hi[y, x, c] = v
            cnt[y, x] += 1


@NJ
def differ(lo, hi, th, o):
    H, W = o.shape
    for y in range(H):
        for x in range(W):
            d = 0
            for c in range(3):
                d = max(d, int(hi[y, x, c]) - int(lo[y, x, c]))
            o[y, x] = 1 if d > th else 0


class Sum:
    """Сумма проходов одного кадра."""

    K, TH = 4, 5  # сколько проходов на разведку и какая разница уже видна

    def __init__(s, W, H):
        s.acc, s.cnt = np.zeros((H, W, 4), "u4"), np.zeros((H, W), "u4")
        s.lo, s.hi, s.i, s.mk = np.full((H, W, 4), 255, "u1"), np.zeros((H, W, 4), "u1"), 0, None

    def add(s, im):
        accum(s.acc, s.cnt, s.lo, s.hi, im, s.mk if s.mk is not None else np.zeros((1, 1), "u1"), s.i < s.K)
        s.i += 1

    def mask(s):
        """Какие точки ещё считать; None — все."""
        if s.i < s.K:
            return None
        if s.mk is None:
            o = np.zeros(s.cnt.shape, "u1")
            differ(s.lo, s.hi, s.TH, o)
            a = cv2.dilate(o, np.ones((5, 5), "u1"))
            s.mk = np.where(a > 0, 2, cv2.dilate(a, np.ones((11, 11), "u1"))).astype("u1")
        return s.mk

    def done(s):
        return s.acc.astype("f4") / s.cnt[..., None]
