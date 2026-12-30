"""Океан (30.12): вода считается точка за точкой. Валы, большая волна с просветом солнца через гребень, падающий гребень, пена кружевом, берег с накатом.
Камера смотрит ровно вперёд (горизонт посередине кадра), крен и наклон не нужны."""
from obsch14 import *
import math, skia, numba as nb, cv2

T_N = 512


def _okna(q, n, N=T_N):
    """Соты пены: расстояние до границы ячейки, плитка без шва."""
    P = q.random((n, 2)) * N
    D = np.full((2, N, N), 1e9, "f4")
    Y, X = np.mgrid[0:N, 0:N].astype("f4")
    for x, y in P:
        dx, dy = np.abs(X - x), np.abs(Y - y)
        d = np.hypot(np.minimum(dx, N - dx), np.minimum(dy, N - dy))
        m = d < D[0]
        D[1] = np.where(m, D[0], np.minimum(D[1], d))
        D[0] = np.where(m, d, D[0])
    e = (D[1] - D[0]) / math.sqrt(N * N / n)
    return e


def _shum(q, okt=5, N=T_N):
    F = np.zeros((N, N), "f4")
    for o in range(okt):
        k = 4 * 2 ** o
        a = q.random((k, k)).astype("f4")
        a = np.pad(a, 3, mode="wrap")
        b = cv2.resize(a, None, fx=N // k, fy=N // k, interpolation=cv2.INTER_CUBIC)
        s = 3 * (N // k)
        F += b[s:s + N, s:s + N] * 0.5 ** o
    F -= F.min()
    return F / F.max()


_T = {}


def tkani():
    if not _T:
        q = np.random.default_rng(24)
        e = _okna(q, 90)
        e2 = _okna(q, 420)
        f = _shum(q)
        sh = np.roll(e, 0)
        X, Y = np.meshgrid(np.arange(T_N, dtype="f4"), np.arange(T_N, dtype="f4"))
        w = lambda a: cv2.remap(np.pad(a, 64, mode="wrap"), X + 64 + 46 * (f - 0.5), Y + 64 + 46 * (np.roll(f, 200, 0) - 0.5), cv2.INTER_LINEAR)  # соты кривые, как живая пена
        _T["кр"] = np.ascontiguousarray(np.minimum(w(e), 0.6 * w(e2) + 0.10).astype("f4"))
        _T["ш"] = np.ascontiguousarray(f.astype("f4"))
        g = _shum(q, 6)
        _T["ш2"] = np.ascontiguousarray(g.astype("f4"))
    return _T["кр"], _T["ш"], _T["ш2"]


cl_ = lambda x: 0.0 if x < 0 else (1.0 if x > 1 else x)
C3 = lambda h: [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
NEBO = np.array([C3(k) for k in ("ffe08c", "ffb868", "ff8c60", "e8648c", "a850a8", "5c40a0", "302c78")], "f8")
TELO = np.array([C3(k) for k in ("0a2c50", "0c5474", "109c9c", "2cc8b0", "88e8a8", "ffeca0")], "f8")


@nb.njit(fastmath=True, error_model="numpy")
def tex(A, u, v):
    N = 512
    u = (u - math.floor(u)) * N
    v = (v - math.floor(v)) * N
    i, j = int(u), int(v)
    a, b = u - i, v - j
    i, j = i & 511, j & 511
    i1, j1 = (i + 1) & 511, (j + 1) & 511
    return (A[j, i] * (1 - a) + A[j, i1] * a) * (1 - b) + (A[j1, i] * (1 - a) + A[j1, i1] * a) * b


@nb.njit(fastmath=True, error_model="numpy")
def sm(a, b, x):
    k = (x - a) / (b - a)
    k = 0.0 if k < 0 else (1.0 if k > 1 else k)
    return k * k * (3 - 2 * k)


@nb.njit(fastmath=True, error_model="numpy")
def lom(P, k):
    n = P.shape[0] - 1
    k = 0.0 if k < 0 else (0.9999 if k > 0.9999 else k)
    i = int(k * n)
    a = k * n - i
    return P[i, 0] * (1 - a) + P[i + 1, 0] * a, P[i, 1] * (1 - a) + P[i + 1, 1] * a, P[i, 2] * (1 - a) + P[i + 1, 2] * a


@nb.njit(fastmath=True, error_model="numpy")
def zyb(x, y, t, WV, ft):
    """Высота и уклон зыби; ft — размер точки кадра на воде: мельче неё волны не считаем."""
    z = gx = gy = 0.0
    for i in range(WV.shape[0]):
        kx, ky, a, om, ph, lam = WV[i, 0], WV[i, 1], WV[i, 2], WV[i, 3], WV[i, 4], WV[i, 5]
        w = 1 - sm(0.20 * lam, 0.55 * lam, ft)
        if w <= 0.01:
            continue
        th = kx * x + ky * y + om * t + ph
        e = math.exp(math.sin(th) - 1) * a * w
        z += e - 0.42 * a * w
        c = e * math.cos(th)
        gx += c * kx
        gy += c * ky
    return z, gx, gy


# B: 0 гребень y, 1 высота, 2 где валится (x), 3 длина падающего края, 4 кривизна, 5 ширина спины, 6 скорость, с которой вода бежит мимо (м/с), 7 правый спад
@nb.njit(fastmath=True, error_model="numpy")
def val(x, y, t, B, SH):
    """Большая волна: высота, высота гребня тут, расстояние вперёд от гребня, доля падающего края."""
    H = B[1]
    if H <= 0:
        return 0.0, 0.0, 0.0, 0.0, 0.0
    xr = x - B[2]
    yc = B[0] + B[4] * xr * xr + 0.10 * math.sin(0.9 * x + 0.8 * t)
    Hx = H * (0.50 + 0.50 * sm(-3.2, 0.6, xr)) * (1 - 0.55 * sm(1.6, B[7], xr))
    pen = 1 - sm(-0.9, 0.5, xr)  # слева уже белая вода
    if pen > 0.01:
        Hx *= 1 + pen * 0.34 * (tex(SH, x * 0.16 + 0.10 * t, 0.10 * t + 0.21 * y) - 0.45)
    Hx *= 1 + 0.035 * (tex(SH, x * 0.33 + 0.15 * t, 0.12 * t) - 0.5)
    cov = 0.0
    if B[3] > 0:
        cov = (B[3] - xr) / B[3]
        cov = 0.0 if cov < 0 else (1.0 if cov > 1 else cov)
        cov = cov ** 1.25
        Hx += 0.16 * H / 2.6 * (tex(SH, x * 1.1 + 0.3 * t, 0.7 * t) - 0.45) * sm(0.04, 0.5, cov)
    d = yc - y
    if d > 0:
        de = d - 0.55 * cov * (1 - pen) - 0.5 * pen
        if de < 0:
            z = Hx * (1 - 0.10 * (d / (0.55 * cov * (1 - pen) + 0.5 * pen + 1e-6)) ** 2)
        else:
            f = 0.10 * min(1.0, cov * 6 + pen)
            z = Hx * (1 - f) * math.exp(-(math.sqrt(de * de + 0.02) - 0.1414) / (0.60 * (Hx / 2.6) + 0.16))
        z -= 0.16 * H / 2.6 * math.exp(-((d - 3.4) / 1.5) ** 2)
    else:
        z = Hx * math.exp(-(d / B[5]) ** 2)
    return z, Hx, d, cov, pen


# S: 0 берег ли, 1 линия берега y, 2 уклон, 3 докуда добежала вода (y), 4 толщина кружева
@nb.njit(fastmath=True, error_model="numpy")
def pesok(x, y, S, SH):
    return S[2] * (S[1] - y) + 0.030 * (tex(SH, x * 0.21, y * 0.21) - 0.5) * sm(0.0, 1.5, S[3] - y)


@nb.njit(fastmath=True, error_model="numpy")
def kraj(x, t, S, SH):
    return S[3] + 0.9 * (tex(SH, x * 0.16 + 0.3, 0.02 * t) - 0.5) + 0.07 * math.sin(3.1 * x + 1.3 * t) + 0.16 * math.sin(1.3 * x - 0.4 * t)


@nb.njit(fastmath=True, error_model="numpy")
def more(out, Ex, Ey, Ez, f, t, WV, B, S, sx, sz, KR, SH, S2, NB, TB):
    """out — H×W×4 BGRA с готовой прозрачностью; sx, sz — где солнце (наклоны луча)."""
    H, W = out.shape[0], out.shape[1]
    hy = H * 0.5
    M = 620
    Y0, Y1 = 0.55, 520.0
    q = (Y1 / Y0) ** (1.0 / M)
    sl = 1 / math.sqrt(1 + sx * sx + sz * sz)
    Sx, Sy, Sz = sx * sl, sl, sz * sl
    D = np.zeros(H)
    for i in range(W):
        dx = (i + 0.5 - W * 0.5) / f
        top = H
        d0, r0 = Y0, float(H + 50)
        d_ = Y0
        for k in range(M):
            x, y = Ex + dx * d_, Ey + d_
            ft = d_ / f * (1 + d_ / Ez * 0.35)
            z = zyb(x + B[6] * t, y, t, WV, ft)[0]
            if B[1] > 0:
                b = val(x, y, t, B, SH)
                z = z * (1 - 0.75 * min(1.0, b[0] / B[1])) + b[0]
            if S[0] > 0:
                hs = pesok(x, y, S, SH)
                z = z * sm(S[1] - 1.0, S[1] + 5.0, y)
                if hs > z:
                    z = hs
            r = hy - (z - Ez) / d_ * f
            if r < top:
                a = max(0, int(math.ceil(r)))
                for j in range(a, top):
                    u = (j - r0) / (r - r0) if abs(r - r0) > 1e-6 else 1.0
                    D[j] = d0 + (d_ - d0) * min(1.0, max(0.0, u))
                top = a
            d0, r0 = d_, r
            d_ *= q
        for j in range(H):
            if j < top:
                out[j, i, 0] = out[j, i, 1] = out[j, i, 2] = out[j, i, 3] = 0
                continue
            d = D[j]
            x, y = Ex + dx * d, Ey + d
            ft = d / f * (1 + d / Ez * 0.35)
            xs = x + B[6] * t  # вода бежит мимо: камера едет вместе с доской
            z, gx, gy = zyb(xs, y, t, WV, ft)
            bz = Hx = db = cov = pen = 0.0
            if B[1] > 0:
                e = 0.03 + 0.4 * ft
                bz, Hx, db, cov, pen = val(x, y, t, B, SH)
                w = 1 - 0.75 * min(1.0, bz / B[1])
                gx = gx * w + (val(x + e, y, t, B, SH)[0] - bz) / e
                gy = gy * w + (val(x, y + e, t, B, SH)[0] - bz) / e
                z = z * w + bz
            # мелкая рябь
            rk = 1 - sm(0.02, 0.10, ft)
            n1 = tex(S2, xs * 0.33 + 0.05 * t, y * 0.33 + 0.07 * t) - tex(S2, xs * 0.33 + 0.02 + 0.05 * t, y * 0.33 + 0.07 * t)
            n2 = tex(S2, xs * 0.33 + 0.05 * t, y * 0.33 + 0.07 * t) - tex(S2, xs * 0.33 + 0.05 * t, y * 0.33 + 0.02 + 0.07 * t)
            gx += 1.3 * n1 * rk
            gy += 1.3 * n2 * rk
            hs = -9.0
            if S[0] > 0:
                hs = pesok(x, y, S, SH)
                z = z * sm(S[1] - 1.0, S[1] + 5.0, y)
            dz = (hy - (j + 0.5)) / f
            l = 1 / math.sqrt(1 + dx * dx + dz * dz)
            vx, vy, vz = dx * l, l, dz * l
            nl = 1 / math.sqrt(1 + gx * gx + gy * gy)
            nx, ny, nz = -gx * nl, -gy * nl, nl
            c = -(vx * nx + vy * ny + vz * nz)
            c = 0.0 if c < 0 else c
            rx, ry, rz = vx + 2 * c * nx, vy + 2 * c * ny, vz + 2 * c * nz
            rz = abs(rz)
            F = 0.03 + 0.97 * (1 - c) ** 5
            Fb = math.floor(F * 4 + 0.5 + 0.0) / 4
            F = 0.45 * F + 0.55 * (Fb if abs(F * 4 + 0.5 - math.floor(F * 4 + 0.5) - 0.5) < 0.42 else F)
            sk0, sk1, sk2 = lom(NB, math.sqrt(rz) * 1.05)
            su = rx * Sx + ry * Sy + rz * Sz
            su = 0.0 if su < 0 else su
            zr = su ** 14
            sk0 += zr * (1.0 - sk0) * 0.7
            sk1 += zr * (0.80 - sk1) * 0.7
            sk2 += zr * (0.50 - sk2) * 0.7
            # толща
            tr = 0.10 + 0.55 * max(0.0, z) * max(0.0, vx * Sx + vy * Sy) ** 6 * (1 - sm(20, 90, d))
            dal = 1.0
            if B[1] > 0 and Hx > 0.05:
                hr = min(0.999, max(0.02, bz / Hx))
                th = B[5] * math.sqrt(-math.log(hr)) * 0.72 + max(0.0, db) * 0.8
                st = tex(S2, xs * 0.40, bz * 0.16 + db * 0.10 - 0.25 * t) - 0.5
                tr += (0.86 * math.exp(-th * 0.66 / max(0.35, B[1] / 2.6)) + 0.16 * st) * min(1.0, Hx) * (0.55 + 0.45 * math.exp(-((x - Ex) / max(d, 1.0) - sx) ** 2 * 9))
            b0, b1, b2 = lom(TB, tr)
            o0, o1, o2 = b0 + (sk0 - b0) * F, b1 + (sk1 - b1) * F, b2 + (sk2 - b2) * F
            # солнечные зайчики: резкие, рисованные
            sp = sm(0.985, 0.992, su) * sm(1.5, 7.0, d)
            o0 += (1.0 - o0) * sp
            o1 += (0.95 - o1) * sp
            o2 += (0.74 - o2) * sp
            # пена
            pn, sv = 0.0, 1.0
            if B[1] > 0 and Hx > 0.05:
                sl_ = db + (Hx - bz) * 1.1  # длина вниз по склону
                q1 = tex(KR, xs * 0.40, sl_ * 0.21 + 0.22 * t + 0.10 * xs)
                rv = sm(0.42, 0.70, tex(SH, xs * 0.17, sl_ * 0.13 + 0.10 * t + 0.3))
                sh1 = tex(SH, x * 0.30, sl_ * 0.30 - 0.5 * t)
                if db > -0.8:
                    kr = 1 - bz / Hx  # 0 у гребня, 1 у подошвы
                    xr = x - B[2]
                    # падающий край: полотно с рваным низом
                    if cov > 0 and db > -0.05:
                        nz_ = cov * 1.08 + 0.16 * (tex(SH, x * 0.42, 0.30 * t) - 0.5) + 0.05 * math.sin(9 * x + 2 * t)
                        kp = sm(0.02, -0.05, kr - nz_)
                        str_ = tex(S2, x * 1.6, bz * 0.12 + 0.55 * t)
                        bl = sm(0.30, 0.62, str_ + 0.55 * cov - 0.25 * (1 - kr / max(nz_, 0.05)) + 0.25 * sm(-0.16, 0.0, kr - nz_))
                        pn = max(pn, kp * bl)
                        if kp > 0.02:
                            sv = 0.58 + 0.55 * sm(0.32, 0.62, tex(S2, x * 2.4, bz * 0.17 + 0.62 * t))
                        ten = sm(0.0, 0.03, kr - nz_) * (1 - sm(0.03, 0.34, kr - nz_)) * min(1.0, cov * 3) * (1 - pen)
                        o0 *= 1 - 0.62 * ten
                        o1 *= 1 - 0.50 * ten
                        o2 *= 1 - 0.36 * ten
                    # кромка гребня
                    gr = sm(0.10, 0.02, abs(db) + 0.06 * (sh1 - 0.5)) * sm(B[7], 2.0, xr)
                    pn = max(pn, gr * 0.95)
                    # кружево по склону
                    kn = (0.035 + 0.16 * sm(4.0, 0.0, xr) * (0.35 + 0.65 * kr)) * rv + 0.002
                    pn = max(pn, 0.80 * sm(kn, kn * 0.35, q1) * sm(0.03, 0.3, rv) * sm(0.03, 0.22, kr) * (1 - 0.4 * sm(3.0, 7.0, xr)))
                pe = pen * sm(-1.4, -0.3, db) * (1 - sm(2.2, 4.8, db + 1.5 * (sh1 - 0.5)))
                if pe > 0.02:
                    pn = max(pn, sm(0.30, 0.55, pe + 0.5 * (sh1 - 0.5)))
                    lu = tex(SH, xs * 0.40 + 0.10 * t, (bz * 0.9 + db) * 0.40 - 0.45 * t)
                    sv = 0.55 + 0.60 * sm(0.35, 0.62, lu) - 0.25 * sm(0.15, 0.75, 1 - bz / Hx) 
                if db > 1.2:  # вода перед волной вся в кружеве
                    q3 = tex(KR, xs * 0.30, y * 0.30 + 0.10 * t)
                    r3 = sm(0.46, 0.74, tex(SH, xs * 0.12 + 0.5, y * 0.16 + 0.03 * t))
                    pn = max(pn, 0.85 * sm(0.15 * r3 + 0.002, 0.002, q3) * sm(0.04, 0.4, r3) * sm(1.2, 3.0, db))
            else:
                q3 = tex(KR, xs * 0.26 + 0.01 * t, y * 0.26 + 0.03 * t)
                r3 = sm(0.56, 0.80, tex(SH, x * 0.060, y * 0.040 + 0.01 * t) + 0.10 * z)
                pn = max(pn, 0.80 * sm(0.17 * r3 + 0.002, 0.002, q3) * sm(0.05, 0.5, r3) * (1 - sm(0.05, 0.25, ft)))
            # берег
            if S[0] > 0:
                ye = kraj(x, t, S, SH)
                if hs > z - 0.002:  # песок виден или накрыт тонкой водой
                    gr_ = tex(S2, x * 2.3, y * 2.3)
                    rb = tex(SH, x * 0.42, y * 1.9)
                    li = 0.80 + 0.22 * sm(0.42, 0.58, rb) + 0.30 * (gr_ - 0.5)
                    p0, p1, p2 = 0.93 * li, 0.67 * li, 0.50 * li + 0.06
                    mo = sm(-0.95, -0.25, y - ye)  # мокрый песок: темнее и зеркалит небо
                    s0, s1, s2 = lom(NB, math.sqrt(abs(vz)) * 0.95)
                    zr2 = math.exp(-((x - Ex) / d - sx) ** 2 * 26)
                    s0 += (1.0 - s0) * 0.75 * zr2
                    s1 += (0.86 - s1) * 0.75 * zr2
                    s2 += (0.56 - s2) * 0.75 * zr2
                    kz = 0.62 + 0.10 * (rb - 0.5)
                    p0, p1, p2 = p0 * (1 - 0.45 * mo), p1 * (1 - 0.48 * mo), p2 * (1 - 0.34 * mo)
                    p0, p1, p2 = p0 + (s0 - p0) * mo * kz, p1 + (s1 - p1) * mo * kz, p2 + (s2 - p2) * mo * kz
                    vo = sm(-0.01, 0.02, y - ye)
                    if vo > 0:
                        q4 = tex(KR, x * 0.24 + 0.02 * t, y * 0.24 - 0.06 * t)
                        w0, w1, w2 = p0 * 0.62 + 0.08, p1 * 0.70 + 0.14, p2 * 0.80 + 0.16
                        w0, w1, w2 = w0 + (s0 - w0) * 0.35, w1 + (s1 - w1) * 0.35, w2 + (s2 - w2) * 0.35
                        p0, p1, p2 = p0 + (w0 - p0) * vo, p1 + (w1 - p1) * vo, p2 + (w2 - p2) * vo
                        yy = y - ye
                        fp = max(sm(0.22, 0.10, yy + 0.16 * (tex(SH, x * 0.9, 0.05 * t) - 0.5)), 0.95 * sm(0.13 * math.exp(-yy * 0.35) + 0.02, 0.02, q4))
                        fs = 0.80 + 0.30 * sm(0.0, 0.10, yy) * (0.4 + tex(SH, x * 1.3, y * 1.3 - 0.1 * t))
                        p0, p1, p2 = p0 + (1.00 * fs - p0) * fp, p1 + (0.93 * fs - p1) * fp, p2 + (0.90 * fs - p2) * fp
                    else:
                        tn = 0.30 * sm(-0.07, -0.005, y - ye)  # тень под кромкой пены
                        p0, p1, p2 = p0 * (1 - tn), p1 * (1 - tn), p2 * (1 - tn)
                    o0, o1, o2 = p0, p1, p2
                    pn = 0.0
                else:
                    q4 = tex(KR, x * 0.17 + 0.02 * t, y * 0.17 - 0.06 * t)
                    pn = max(pn, 0.9 * sm(0.10, 0.03, q4) * (1 - sm(4.0, 9.0, y - S[1])))
            if pn > 0:
                li = 0.5 + 0.5 * (nx * 0.25 - ny * 0.25 + nz * 0.8)
                k0, k1, k2 = 0.80 + 0.22 * li, 0.72 + 0.24 * li, 0.80 + 0.14 * li
                w = max(0.0, vx * Sx + vy * Sy) ** 8
                k0, k1, k2 = k0 + 0.10 * w, k1 + 0.05 * w, k2 - 0.10 * w
                k0, k1, k2 = k0 * (0.55 + 0.45 * sv), k1 * (0.42 + 0.58 * sv), k2 * (0.66 + 0.34 * sv)
                o0, o1, o2 = o0 + (k0 - o0) * pn, o1 + (k1 - o1) * pn, o2 + (k2 - o2) * pn
            # воздух над водой
            ai = sm(25, 330, d) * 0.80
            zr = math.exp(-(dx - sx) ** 2 * 10)
            o0 += (1.00 - o0) * ai
            o1 += (0.62 + 0.20 * zr - o1) * ai
            o2 += (0.46 - o2) * ai
            # чернильный край гребня
            if j == top or j == top + 1:
                if d < 60:
                    kk = 0.40 * (1 - sm(20, 60, d))
                    o0 *= 1 - kk
                    o1 *= 1 - kk
                    o2 *= 1 - 0.6 * kk
            o0 = min(1.0, max(0.0, o0))
            o1 = min(1.0, max(0.0, o1))
            o2 = min(1.0, max(0.0, o2))
            out[j, i, 0] = int(o2 * 255)
            out[j, i, 1] = int(o1 * 255)
            out[j, i, 2] = int(o0 * 255)
            out[j, i, 3] = 255


def volny(q, L):
    """L: (длина, высота, угол) → таблица волн."""
    o = []
    for lam, a, ug in L:
        k = 2 * pi / lam
        r = math.radians(ug)
        o.append((k * math.sin(r), k * math.cos(r), a, math.sqrt(9.81 * k), q.uniform(0, 6.28), lam))
    return np.array(o, "f8")


def voda(c, t, E, fov, WV, B=None, S=None, solnce=(0.0, 0.06)):
    """Нарисовать воду (и берег) поверх неба. solnce — наклоны луча: вправо, вверх."""
    KR, SH, S2 = tkani()
    kk = c.getTotalMatrix().getScaleX()
    W, H = int(round(1080 * kk)), int(round(1920 * kk))
    out = np.zeros((H, W, 4), "u1")
    f = W / 2 / math.tan(math.radians(fov) / 2)
    more(out, float(E[0]), float(E[1]), float(E[2]), f, float(t), WV, np.array(B if B is not None else [0.0] * 8, "f8"), np.array(S if S is not None else [0.0] * 5, "f8"), float(solnce[0]), float(solnce[1]), KR, SH, S2, NEBO, TELO)
    im = skia.Image.fromarray(out, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
    c.drawImageRect(im, skia.Rect.MakeWH(1080, 1920), skia.SamplingOptions(skia.FilterMode.kLinear))


class Glaz:
    """Проекция той же камеры в точки кадра 1080 × 1920."""

    def __init__(s, E, fov):
        s.E, s.f = np.asarray(E, float), 540 / math.tan(math.radians(fov) / 2)

    def __call__(s, x, y, z):
        d = max(0.05, y - s.E[1])
        return 540 + s.f * (x - s.E[0]) / d, 960 - s.f * (z - s.E[2]) / d, s.f / d


def solnce(c, g, sx, sz, r=88):
    """Большое закатное солнце и сияние вокруг."""
    x, y = 540 + g.f * sx, 960 - g.f * sz
    for R, a in ((980, 0.62), (520, 0.75), (260, 0.9)):
        c.drawCircle(x, y, R, skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), R, [C("ffe890", a), C("ff9c50", a * 0.45), C("ff6850", 0)], [0, 0.35, 1]), BlendMode=skia.BlendMode.kScreen))
    c.drawCircle(x, y, r * 1.15, pt("fff0b0", 0.75, blur=14)), c.drawCircle(x, y, r, pt("fffbe4"))
    return x, y


def blesk(c, g, t, sx, n=420, y0=3.0, y1=260.0, seed=3, sh=0.10, a=0.9, z=0.0):
    """Солнечная дорожка вдаль: короткие чёрточки вспыхивают и гаснут."""
    q = np.random.default_rng(seed)
    for i in range(n):
        d = y0 * (y1 / y0) ** q.random()
        x = (sx + q.normal(0, sh * (0.35 + 1.4 / (1 + 0.10 * d)))) * d
        w, om, ph = q.uniform(0.10, 0.55), q.uniform(3.0, 8.0), q.uniform(0, 6.28)
        k = math.sin(om * t + ph)
        if k < 0.15:
            continue
        X, Y, m = g(g.E[0] + x, g.E[1] + d, z)
        L = w * m * (0.6 + 0.4 * k) + 3
        h = min(9.0, 1.6 + 0.030 * m)
        c.drawPath(ell(X, Y, L, h), pt("fff4c4" if q.random() < 0.7 else "ffd080", a * min(1.0, 1.6 * k)))


def list_palmy(c, x, y, ug, L, t, k=1.0, kr=("1c1840", "3c2c5c"), svet="ff9c70", seed=0):
    """Ветка пальмы: дуга и узкие листья, сквозь просветы видно небо."""
    q = np.random.default_rng(seed)
    a = math.radians(ug + 2.2 * math.sin(1.5 * t + seed))
    P = []
    for i in range(27):
        u = i / 26
        b = a + 0.95 * u * u * (1 if math.cos(a) > 0 else -1) + 0.05 * math.sin(2.3 * t + 3 * u + seed)
        P.append((x, y))
        x, y = x + L / 26 * math.cos(b), y + L / 26 * math.sin(b)
    for i in range(2, 27):
        u = i / 26
        dx, dy = P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]
        r = math.atan2(dy, dx)
        l_ = L * 0.30 * math.sin(pi * (0.12 + 0.84 * u)) ** 0.8
        for sd in (-1, 1):
            g_ = r + sd * (1.12 - 0.42 * u) + 0.10 * math.sin(2.6 * t + 0.5 * i + seed) + q.uniform(-0.08, 0.08)
            ex, ey = P[i][0] + l_ * math.cos(g_), P[i][1] + l_ * math.sin(g_) + 0.10 * l_
            mx, my = (P[i][0] + ex) / 2 + 0.10 * l_ * math.sin(g_) * sd, (P[i][1] + ey) / 2 - 0.06 * l_
            w = 0.030 * L * k * (1 - 0.4 * u)
            p = skia.Path()
            p.moveTo(*P[i]), p.quadTo(mx - w * math.sin(g_), my + w * math.cos(g_), ex, ey), p.quadTo(mx + w * math.sin(g_), my - w * math.cos(g_), *P[i]), p.close()
            c.drawPath(p, pt(kr[0] if sd > 0 else kr[1]))
            if sd < 0:
                e = skia.Path()
                e.moveTo(*P[i]), e.quadTo(mx - w * math.sin(g_), my + w * math.cos(g_), ex, ey)
                c.drawPath(e, pt(svet, 0.65, 2.0 * k))
    p = skia.Path()
    p.moveTo(*P[0]), [p.lineTo(*q_) for q_ in P[1:]]
    c.drawPath(p, pt(kr[0], 1, 0.018 * L)), c.drawPath(p, pt(svet, 0.5, 0.005 * L))


def proba(png, B=None, S=None, t=1.0, E=(0, 0, 1.3), fov=46, WV=None, k=0.5, sol=(0.03, 0.08)):
    import time
    a = np.zeros((int(1920 * k), int(1080 * k), 4), "u1")
    sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(a.shape[1], a.shape[0], skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
    c = sf.getCanvas()
    c.scale(k, k), c.drawPaint(pt(sh=lin(0, 0, 0, 960, ["302c78", "a850a8", "ff8c60", "ffe08c"])))
    solnce(c, Glaz(E, fov), *sol)
    T0 = time.time()
    voda(c, t, E, fov, WV, B, S, sol)
    print(png, round(time.time() - T0, 2), "с")
    sf.flushAndSubmit(), cv2.imwrite(png, a[..., :3])


if __name__ == "__main__":
    import sys
    q = np.random.default_rng(7)
    ZY = volny(q, [(30, 1.35, 5), (17, 0.62, -13), (8.2, 0.24, 22), (4.6, 0.11, -30), (2.7, 0.045, 12), (1.6, 0.024, -48), (0.95, 0.013, 40), (0.6, 0.007, -10)])
    ML = volny(q, [(9, 0.06, 6), (4.6, 0.05, -30), (2.7, 0.03, 12), (1.6, 0.018, -48), (0.95, 0.010, 40), (0.6, 0.006, -10)])
    o = sys.argv[1]
    proba(o + "1.png", E=(0, 0, 1.5), WV=ZY), proba(o + "1.png", E=(0, 0, 1.5), WV=ZY)
    proba(o + "2.png", B=[6.8, 2.6, -3.0, 3.2, 0.012, 4.0, 1.0, 14.0], E=(0, 0, 1.1), fov=40, WV=ML, sol=(0.10, 0.24))
    proba(o + "3.png", B=[13.0, 0.75, 2.0, 1.2, 0.004, 2.2, 1.0, 16.0], S=[1, 7.5, 0.055, 3.4, 0], E=(0, 0, 0.98), fov=46, WV=ML, sol=(-0.16, 0.10))
