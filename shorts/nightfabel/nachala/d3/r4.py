"""Тот же рисованный объём, что в ../podpis3d/r3.py, и четыре добавки: рисунок с вырезом, мокрая дорога, свечение, туман по высоте.

Вещи складываются в Heap на каждый проход, поэтому в сцене может появляться и пропадать что угодно.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "podpis3d"))
import cv2
from r3 import FAR, NJ, View, balls, math, nb, np, ss, tap


@NJ
def raster(X, Y, Q, T, Z, I, A, G, FL, U, TX):
    """Как в r3, но у вещей с вырезом пустые места рисунка пропускаются."""
    H, W = Z.shape
    Z[:] = 0
    I[:] = -1
    h, w_ = TX.shape[0], TX.shape[1]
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
        cut = FL[G[i], 6] > 0
        cth = 127 if FL[G[i], 6] == 1 else 60
        i0, i1, j0, j1 = max(0, math.ceil(xa)), min(W - 1, math.floor(xb)), max(0, math.ceil(ya)), min(H - 1, math.floor(yb))
        ux, uy, vx, vy = (y2 - y0) / d, -(x2 - x0) / d, -(y1 - y0) / d, (x1 - x0) / d
        for y in range(j0, j1 + 1):
            u = (i0 - x0) * ux + (y - y0) * uy
            v = (i0 - x0) * vx + (y - y0) * vy
            for x in range(i0, i1 + 1):
                if u >= -1e-6 and v >= -1e-6 and u + v <= 1.000001:
                    z = q0 + u * (q1 - q0) + v * (q2 - q0)
                    if z > Z[y, x]:
                        ok = True
                        if cut:
                            k0, k1, k2 = (1 - u - v) * q0 / z, u * q1 / z, v * q2 / z
                            e, f = int(k0 * U[a, 0] + k1 * U[b, 0] + k2 * U[c, 0]), int(k0 * U[a, 1] + k1 * U[b, 1] + k2 * U[c, 1])
                            ok = 0 <= e < w_ and 0 <= f < h and TX[f, e, 3] > cth
                        if ok:
                            Z[y, x] = z
                            I[y, x] = i
                            A[y, x, 0] = u
                            A[y, x, 1] = v
                u += ux
                v += vx


@NJ
def resolve(Z, I, A, T, Q, N, U, G, E, R, F, jx, jy, far, pos, nor, dep, mid, oid, uv):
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
            g = -E[2] / dz if dz < -1e-6 and E[2] > 0 else FAR
            if g < w and g < far:  # земля — просто плоскость z = 0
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
                mid[y, x], oid[y, x], dep[y, x] = G[i], 1, w
            else:
                mid[y, x], oid[y, x], dep[y, x] = -1, -1, FAR
                pos[y, x, 0], pos[y, x, 1], pos[y, x, 2] = dx, dy, dz


@NJ
def nearclip(T, G, C, N, U, near):
    """Грани, которые пересекают плоскость глаза, режутся, а не пропадают."""
    n, m = T.shape[0], C.shape[0]
    k = 0
    for i in range(n):
        b = (C[T[i, 0], 2] < near) + (C[T[i, 1], 2] < near) + (C[T[i, 2], 2] < near)
        k += 1 if b == 1 or b == 2 else 0
    C2, N2, U2 = np.empty((m + 4 * k, 3)), np.empty((m + 4 * k, 3)), np.empty((m + 4 * k, 2))
    C2[:m], N2[:m], U2[:m] = C, N, U
    T2, G2 = np.empty((n + k, 3), np.int32), np.empty(n + k, np.int32)
    o = 0
    p = np.empty(4, np.int32)
    for i in range(n):
        b0, b1, b2 = C[T[i, 0], 2] < near, C[T[i, 1], 2] < near, C[T[i, 2], 2] < near
        b = int(b0) + int(b1) + int(b2)
        if b == 3:
            continue
        if b == 0:
            T2[o, 0], T2[o, 1], T2[o, 2], G2[o] = T[i, 0], T[i, 1], T[i, 2], G[i]
            o += 1
            continue
        c = 0
        for j in range(3):
            a, d = T[i, j], T[i, (j + 1) % 3]
            ia, id_ = C[a, 2] >= near, C[d, 2] >= near
            if ia:
                p[c] = a
                c += 1
            if ia != id_:
                s = (near - C[a, 2]) / (C[d, 2] - C[a, 2])
                for q in range(3):
                    C2[m, q] = C[a, q] + (C[d, q] - C[a, q]) * s
                    N2[m, q] = N[a, q] + (N[d, q] - N[a, q]) * s
                C2[m, 2] = near
                U2[m, 0], U2[m, 1] = U[a, 0] + (U[d, 0] - U[a, 0]) * s, U[a, 1] + (U[d, 1] - U[a, 1]) * s
                p[c] = m
                m += 1
                c += 1
        T2[o, 0], T2[o, 1], T2[o, 2], G2[o] = p[0], p[1], p[2], G[i]
        o += 1
        if c == 4:
            T2[o, 0], T2[o, 1], T2[o, 2], G2[o] = p[0], p[2], p[3], G[i]
            o += 1
    return T2[:o], G2[:o], C2[:m], N2[:m], U2[:m]


@NJ
def envat(EV, lg, p0, p1, p2, r0, r1, r2, o):
    """Что видно в блестящей вещи: нарисованная улица вокруг и настоящие фонари двумя рядами."""
    az, el = math.degrees(math.atan2(r1, r0)), math.degrees(math.atan2(r2, math.sqrt(r0 * r0 + r1 * r1)))
    h, w = EV.shape[0], EV.shape[1]
    tap(EV, ((180.0 - az) % 360.0) / 360.0 * w, (90.0 - el) / 180.0 * h, o)
    if lg[6] > 0 and r2 > 0.03:
        t = (lg[0] - p2) / r2
        if t > 0:
            x, y = p0 + r0 * t, p1 + r1 * t
            a = (abs(x - lg[7]) - lg[1]) / lg[4]
            b = (y - lg[3]) % lg[2]
            b = min(b, lg[2] - b) / lg[5]
            k = ss(1.0, 0.45, a * a + b * b) * lg[6] / (1 + 0.012 * t)
            o[0] += (255 - o[0]) * k
            o[1] += (226 - o[1]) * k
            o[2] += (170 - o[2]) * k


@NJ
def h01(a, b, c):
    q = math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453
    return q - math.floor(q)


@NJ
def room(RT, rm, p0, p1, p2, n0, n1, d0, d1, d2, o):
    """Комната за стеклом: задняя стена, потолок со светильником, пол, на полпути — рисунок из RT. Возвращает долю света."""
    if abs(n1) > abs(n0):
        u, du, dn, sd = p0, d0, abs(d1), 0.0 if n1 < 0 else 1.0
    else:
        u, du, dn, sd = p1, d1, abs(d0), 2.0 if n0 < 0 else 3.0
    cw, ch, dp = rm[2], rm[3], rm[4]
    i, j = math.floor((u - rm[0]) / cw), math.floor((p2 - rm[1]) / ch)
    a, b = (u - rm[0]) - i * cw, (p2 - rm[1]) - j * ch
    f, g, q = h01(i, j, sd + rm[5]), h01(i + 7, j, sd + rm[5]), h01(i, j + 3, sd + rm[5])
    on = 1.0 if f < rm[6] else 0.0
    t = dp / max(dn, 1e-6)
    kind = 0
    if d2 > 1e-6 and (ch - b) / d2 < t:
        t, kind = (ch - b) / d2, 1
    elif d2 < -1e-6 and -b / d2 < t:
        t, kind = -b / d2, 2
    if du > 1e-6 and (cw - a) / du < t:
        t, kind = (cw - a) / du, 3
    elif du < -1e-6 and -a / du < t:
        t, kind = -a / du, 3
    z = t * dn / dp
    x, y = a + du * t, b + d2 * t
    warm = 0.0 if g > 0.34 else 1.0
    if warm > 0:
        c0, c1, c2 = 255.0, 196.0, 118.0
    else:
        c0, c1, c2 = 150.0, 205.0, 255.0
    if g > 0.80:
        c0, c1, c2 = 226.0, 214.0, 255.0
    k = (0.94 - 0.30 * z) if kind == 0 else (0.80 - 0.22 * z) if kind == 1 else 0.36 if kind == 2 else (0.70 - 0.26 * z)
    if kind == 0:
        k *= 0.72 + 0.34 * (y / ch)
    if kind == 1 and 0.30 < z < 0.56 and 0.18 < x / cw < 0.82:
        k = 1.35
    o[0], o[1], o[2] = c0 * k, c1 * k, c2 * k
    m = 0.46 * dp / max(dn, 1e-6)
    if m < t and rm[9] > 0:
        x, y = (a + du * m) / cw, (b + d2 * m) / ch
        s = int(q * rm[9])
        e, r = int(rm[7] + (s + x) * rm[10]), int(rm[8] + (1 - y) * rm[11])
        if 0 <= r < RT.shape[0] and 0 <= e < RT.shape[1]:
            w = RT[r, e, 3] / 255.0
            for c in range(3):
                o[c] += (RT[r, e, c] * (0.55 + 0.45 * k) - o[c]) * w
    if q > 0.86:  # жалюзи
        w = 0.82 if (b * 9.0) % 1.0 > 0.24 else 0.55
        o[0], o[1], o[2] = c0 * w, c1 * w, c2 * w
    if on == 0:
        o[0], o[1], o[2] = 16 + o[0] * 0.10, 26 + o[1] * 0.12, 58 + o[2] * 0.20
    return on * min(k, 1.0)


@NJ
def shade(pos, nor, dep, mid, oid, uv, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, EV, lg, LT, rm, GD, gd, tn):
    """MT: свет, основа, тень, линия, штрих, отсвет. FL: жёсткая, светится, линии, штрих, рисунок, ---, вырез, свечение.
    fog: цвет, начало, длина, доля тумана наверху, высота слоя. hgt: на какой высоте вещи светлеют."""
    H, W = dep.shape
    lx, ly = L[0] * R[0, 0] + L[1] * R[0, 1] + L[2] * R[0, 2], L[0] * R[1, 0] + L[1] * R[1, 1] + L[2] * R[1, 2]
    q = 1 / math.sqrt(lx * lx + ly * ly + 1e-9)
    lx, ly = lx * q, ly * q
    t4, c, d8 = np.zeros(4, np.float32), np.zeros(3, np.float32), np.zeros((8, 2), np.int64)
    ev = np.zeros(3, np.float32)
    S = SH.shape[0]
    for y in range(H):
        for x in range(W):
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
                    i, j = int(u), int(v)
                    if 0 <= i < S and 0 <= j < S:
                        if SH[j, i] > a0 * sh[2, 0] + a1 * sh[2, 1] + a2 * sh[2, 2] + sh[4, 0] + sh[4, 1]:
                            lit = 0.0
                f = 1 - math.exp(-max(0.0, w - fog[3]) / fog[4])
                f *= fog[5] + (1 - fog[5]) * math.exp(-max(0.0, p2) / fog[6])
                if m == 0:
                    tap(GT, (p0 - gt[0]) * gt[2], (gt[1] - p1) * gt[2], t4[:3])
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
                        tap(TX, uv[y, x, 0], uv[y, x, 1], t4)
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
                # местный свет: фонари, фары, витрины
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
                # блеск: лак и стекло
                rf = FL[m, 5]
                if rf > 0:
                    d0, d1, d2 = p0 - E[0], p1 - E[1], p2 - E[2]
                    s = 1 / math.sqrt(d0 * d0 + d1 * d1 + d2 * d2 + 1e-9)
                    d0, d1, d2 = d0 * s, d1 * s, d2 * s
                    if rf >= 2:
                        k = room(TX, rm, p0, p1, p2, n0, n1, d0, d1, d2, ev)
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
                # прожектор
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
                glow *= 1 - 0.6 * f
            if lamp[8] > 0:  # луч прожектора в воздухе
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
def wetmix(out, ref, mid, pos, dep, GW, gw, E, amt):
    """Отражение в мокрой земле: сильнее вдаль, рвётся рябью."""
    H, W = mid.shape
    h, w_ = GW.shape
    for y in range(H):
        for x in range(W):
            if mid[y, x] != 0:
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
            Y = y + int(s * 0.16 * (math.sin(p0 * 7.3 + 3 * math.sin(p1 * 2.1)) + math.sin(p1 * 9.1 + 2 * math.sin(p0 * 3.7))))
            Y = 0 if Y < 0 else H - 1 if Y >= H else Y
            for c in range(3):
                a = float(out[y, x, c])
                out[y, x, c] = int(min(255.0, a * (1 - 0.55 * k) + float(ref[Y, x, c]) * k))
            a = float(out[y, x, 3])
            out[y, x, 3] = int(min(255.0, max(a, float(ref[Y, x, 3]) * k * 0.8)))


class Heap:
    """Куча вещей одного прохода."""

    def __init__(s):
        s.V, s.N, s.U, s.T, s.G, s.k, s.B, s.K = [], [], [], [], [], 0, [], []
        s.LT = []

    def light(s, p, col, r, k=1.0, d=None, c=0.0):
        """Местный свет: место, цвет, как далеко светит, сила; d и c — куда и под каким углом (косинус)."""
        q = [int(col[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
        d = (0, 0, 0) if d is None else np.asarray(d, "f8") / np.linalg.norm(d)
        s.LT.append([*p, *q, r, k, *d, c])
        return s

    def add(s, g, M=None, mt=None, V=None, N=None):
        """mt — чем покрасить: номер на всё или {было: стало}. V, N — другие точки той же сетки."""
        v, n = g["V"] if V is None else V, g["N"] if N is None else N
        if M is not None:
            A = M[:3, :3]
            v = v @ A.T + M[:3, 3]
            n = n @ np.linalg.inv(A)
        s.V.append(v)
        s.N.append(n)
        s.U.append(g["U"])
        s.T.append(g["T"] + s.k)
        G = g["G"]
        if mt is not None:
            if isinstance(mt, dict):
                G = G.copy()
                for a, b in mt.items():
                    G[g["G"] == a] = b
            else:
                G = np.full(len(G), mt) if np.isscalar(mt) else np.asarray(mt)
        s.G.append(G)
        s.k += len(v)
        return s

    def ball(s, m, p, r, c=None):
        s.B.append((*p, r, *(p if c is None else c)))
        s.K.append(m)

    def done(s):
        if not s.V:  # пусто: одна крошка под землёй
            return np.array([[0, 0, -900.0], [1e-3, 0, -900], [0, 1e-3, -900]]), np.tile([0, 0, 1.0], (3, 1)), np.array([[0, 1, 2]], "i4"), np.zeros(1, "i4"), np.full((3, 2), -1.0)
        N = np.concatenate(s.N)
        N = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
        return np.concatenate(s.V), N, np.concatenate(s.T).astype("i4"), np.concatenate(s.G).astype("i4"), np.concatenate(s.U).astype("f8")


NOLAMP = np.array([0, 0, -500.0, 0, 0, 1.0, 0.99, 1.0, 0.0])


class Place:
    """Где всё происходит: земля, небо, свет, туман, рисунки."""

    def __init__(s, TX, GT, gt, SK, sk, L=(-0.56, -0.50, 0.70), fog=(74, 116, 184, 13.0, 62.0, 1.0, 1.0), GW=None, gw=None, wet=0.0, hgt=3.4, dark=0.46, bias=0.035, far=600.0):
        s.TX, s.GT, s.SK, s.GW = TX, GT, SK, GW
        s.gt, s.sk = np.array([*gt[:3], dark], "f8"), np.array(sk, "f8")
        s.gw = None if gw is None else np.array(gw, "f8")
        s.L, s.fog, s.wet, s.hgt, s.bias, s.far = np.array(L, "f8"), np.array(fog, "f8"), wet, hgt, bias, far
        s.EV, s.lg, s.LT, s.rm = np.zeros((2, 4, 3), "u1"), np.zeros(8), np.zeros((0, 12)), np.zeros(12)
        s.GD, s.gd, s.smear = np.full((2, 2), 128, "u1"), np.zeros(3), 0.012
        s.tn = np.ones(3)  # общий цвет света: ночь, рассвет, день


class Under:
    """Тот же глаз, отражённый в земле."""

    def __init__(s, v):
        s.E, s.R, s.F, s.W, s.H = v.E * [1, 1, -1], v.R * [1, 1, -1], v.F, v.W, v.H


class Shot:
    def __init__(s, W, H, S=2048):
        s.W, s.H, s.S = W, H, S
        f, i = "f4", "i4"
        s.Z, s.I, s.A = np.zeros((H, W), f), np.zeros((H, W), i), np.zeros((H, W, 2), f)
        s.pos, s.nor, s.dep = np.zeros((H, W, 3), f), np.zeros((H, W, 3), f), np.zeros((H, W), f)
        s.mid, s.oid, s.uv = np.zeros((H, W), "i2"), np.zeros((H, W), "i2"), np.zeros((H, W, 2), f)
        s.SZ, s.SI, s.SA = np.zeros((S, S), f), np.zeros((S, S), i), np.zeros((S, S, 2), f)
        s.out, s.ref = np.zeros((H, W, 4), "u1"), None

    def go(s, view, X, pl, MT, FL, centre, half, jit=(0, 0), sj=(0, 0), lamp=None, B=None, BM=None, near=0.05, LT=None):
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
        raster(P @ a * k + M[3, 1], P @ b * k + M[3, 2], P @ L + 2000.0, T, s.SZ, s.SI, s.SA, G, FL, U, pl.TX)
        lamp = NOLAMP if lamp is None else np.asarray(lamp, "f8")

        def one(v, out, wetb):
            c = (P - v.E) @ v.R.T
            T2, G2, C2, N2, U2 = nearclip(T, G, c, N, U, near)
            q = 1 / np.maximum(C2[:, 2], near * 0.5)
            raster(s.W / 2 + v.F * C2[:, 0] * q - jit[0], s.H / 2 - v.F * C2[:, 1] * q - jit[1], q, T2, s.Z, s.I, s.A, G2, FL, U2, pl.TX)
            resolve(s.Z, s.I, s.A, T2, q, N2, U2, G2, v.E, v.R, v.F, jit[0], jit[1], pl.far, s.pos, s.nor, s.dep, s.mid, s.oid, s.uv)
            if B is not None and len(B) and not wetb:
                balls(np.asarray(B, "f8"), np.asarray(BM, "i4"), v.E, v.R, v.F, jit[0], jit[1], s.pos, s.nor, s.dep, s.mid, s.oid)
            shade(s.pos, s.nor, s.dep, s.mid, s.oid, s.uv, MT, FL, v.E, v.R, v.F, L, s.SZ, M, pl.TX, pl.GT, pl.gt, pl.SK, pl.sk, pl.fog, lamp, pl.hgt, out, pl.EV, pl.lg, LT, pl.rm, pl.GD, pl.gd, pl.tn)

        if pl.wet > 0:
            if s.ref is None:
                s.ref = np.zeros((s.H, s.W, 4), "u1")
            one(Under(view), s.ref, True)
            ref = cv2.blur(cv2.blur(s.ref, (1, max(3, int(s.H * pl.smear)) | 1)), (3, max(3, int(s.H * pl.smear * 0.6)) | 1))
            one(view, s.out, False)
            wetmix(s.out, ref, s.mid, s.pos, s.dep, pl.GW, pl.gw, view.E, pl.wet)
        else:
            one(view, s.out, False)
        return s.out
