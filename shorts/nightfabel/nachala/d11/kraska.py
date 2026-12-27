"""Краска слоя d11: ../d7/r7 плюс мягкий свет на всех вещах, тень у касаний, блики от ламп и тонкий контур.

Сцену можно оставить в прежней краске: Place.tn = (1, 1, 1, 0). Пятое число tn — блеск земли 0…1."""
from r5 import *
from r5 import nb, tap, tapm, ss, room, envat, FAR

# деление на ноль и испорченные точки не роняют кадр: такие точки закрашиваются дымкой ниже
NJ = nb.njit(cache=True, fastmath={"contract", "afn", "arcp", "reassoc", "nsz"}, error_model="numpy")

RIM = 2.5  # толщина контура в точках кадра 1080×1920
RAG = 1.0  # насколько рваные клубы


@NJ
def hsh(i, j, k):
    n = (i * 374761393 + j * 668265263 + k * 2147483647) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0


@NJ
def n3(x, y, z):
    """Гладкий шум 0…1."""
    i, j, k = math.floor(x), math.floor(y), math.floor(z)
    a, b, c = x - i, y - j, z - k
    a, b, c = a * a * (3 - 2 * a), b * b * (3 - 2 * b), c * c * (3 - 2 * c)
    i, j, k = int(i), int(j), int(k)
    o = 0.0
    for p in range(2):
        for q in range(2):
            for r in range(2):
                o += (a if p else 1 - a) * (b if q else 1 - b) * (c if r else 1 - c) * hsh(i + p, j + q, k + r)
    return o


@NJ
def dirt(s, p0, p1, p2, n0, n1, n2, lit, ndl, c):
    """Грязь держится на вещи. s: [4:16] — мир → вещь, 16 — сколько грязи 0…1, 17:20 — откуда летела (в осях вещи),
    20:26 — где лизнули (отрезок), 26 — ширина, 27 — доля пути; 28 — копоть 0…1; 29:32 — краска грязи."""
    x = s[4] * p0 + s[5] * p1 + s[6] * p2 + s[7]
    y = s[8] * p0 + s[9] * p1 + s[10] * p2 + s[11]
    z = s[12] * p0 + s[13] * p1 + s[14] * p2 + s[15]
    a, b, d = s[4] * n0 + s[5] * n1 + s[6] * n2, s[8] * n0 + s[9] * n1 + s[10] * n2, s[12] * n0 + s[13] * n1 + s[14] * n2
    g = 1 / math.sqrt(a * a + b * b + d * d + 1e-9)
    f = (a * s[17] + b * s[18] + d * s[19]) * g
    if s[16] > 0:
        w = 0.60 * n3(x * 1.7 + 3, y * 1.7, z * 1.7) + 0.27 * n3(x * 4.3, y * 4.3 + 5, z * 3.1) + 0.13 * n3(x * 11, y * 11, z * 9 + 2)
        th = 0.80 - 0.44 * s[16] * ss(-0.25, 0.75, f) - 0.10 * s[16] * ss(1.9, 0.3, z)
        th -= s[32] * s[16] * ss(0.35, 0.80, -a * g) * ss(2.9, 2.2, z)  # стена, которую будут лизать, вся в грязи
        v = w - th
        q = n3(x * 8.5 + 9, y * 8.5, z * 8.5) - (0.90 - 0.13 * s[16] * ss(-0.6, 0.5, f))  # мелкие брызги
        v = max(v, q * 0.8)
        wet = 0.0
        if s[27] > 0:  # чистая мокрая полоса от языка
            e0, e1, e2 = (s[23] - s[20]) * s[27], (s[24] - s[21]) * s[27], (s[25] - s[22]) * s[27]
            k = max(0.0, min(1.0, ((x - s[20]) * e0 + (y - s[21]) * e1 + (z - s[22]) * e2) / (e0 * e0 + e1 * e1 + e2 * e2 + 1e-9)))
            r = math.sqrt((x - s[20] - k * e0) ** 2 + (y - s[21] - k * e1) ** 2 + (z - s[22] - k * e2) ** 2)
            r += 0.10 * (n3(x * 6, y * 6, z * 2.5) - 0.5)
            if a * g > 0.2:
                r = 9.0
            if r < s[26]:
                v = -1.0
                wet = ss(s[26], s[26] - 0.06, r)
            rdg = ss(s[26] + 0.10, s[26] + 0.02, r)  # валик грязи, сдвинутой языком
        else:
            rdg = 0.0
        if v > 0:
            k = 1.0 if lit > 0 else 0.55
            h = 0.62 if v < 0.012 else 1.22 if v < 0.040 else 1.0  # край комка: тень, потом блик
            h += 0.45 * rdg
            for i in range(3):
                t = s[29 + i] * k * h * (0.92 + 0.16 * ss(0.2, 0.9, ndl))
                c[i] = min(255.0, t + (6.0 if i == 2 and lit == 0 else 0.0))
        elif wet > 0:
            k = ss(0.56, 0.70, n3(x * 15, y * 15, z * 1.1 + 4))  # мокрые потёки вдоль языка
            for i in range(3):
                c[i] += (min(255.0, c[i] * 0.92 + (34.0 if i == 2 else 20.0)) - c[i]) * wet
                c[i] += (255.0 - c[i]) * wet * (0.18 + 0.62 * k)
    if s[28] > 0:  # копоть от выстрела: рваная, гуще кверху и к краям
        w = 0.55 * n3(x * 1.9 + 7, y * 1.9, z * 1.9) + 0.30 * n3(x * 5.1, y * 5.1, z * 4.0 + 3) + 0.15 * n3(x * 13, y * 13 + 1, z * 11)
        k = ss(0.0, 0.05, w - (0.66 - 0.24 * ss(0.6, 2.1, math.sqrt(x * x + y * y + (z - 1.5) * (z - 1.5))))) * s[28]
        o = 0.18 + 0.66 * k
        c[0] += (26 - c[0]) * o * s[28]
        c[1] += (20 - c[1]) * o * s[28]
        c[2] += (32 - c[2]) * o * s[28]


@NJ
def balls(B, BM, E, R, F, jx, jy, pos, nor, dep, mid, oid):
    """Клубы дыма и комья: шары с рваным краем, без сетки. Столбцы B: место, радиус, середина всего облака — свет ложится на облако целиком."""
    H, W = dep.shape
    for k in range(B.shape[0]):
        r = B[k, 3]
        k0 = (B[k, 4] * 3.7 + B[k, 5] * 1.3) % 7.0
        if r <= 0:
            continue
        c0, c1, c2 = B[k, 0] - E[0], B[k, 1] - E[1], B[k, 2] - E[2]
        cx = c0 * R[0, 0] + c1 * R[0, 1] + c2 * R[0, 2]
        cy = c0 * R[1, 0] + c1 * R[1, 1] + c2 * R[1, 2]
        cz = c0 * R[2, 0] + c1 * R[2, 1] + c2 * R[2, 2]
        if cz - r < 0.25:
            continue
        q = F * r / (cz - r) * 1.32 + 2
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
                z = bb / aa  # ближе всего к середине клуба
                e0, e1, e2 = dx * z - c0, dy * z - c1, dz * z - c2
                h2 = e0 * e0 + e1 * e1 + e2 * e2
                if h2 > r * r * 1.7:
                    continue
                h = math.sqrt(max(0.0, r * r - h2) + 1e-9)
                g = 1.0 / math.sqrt(aa)
                e0, e1, e2 = e0 - dx * g * h, e1 - dy * g * h, e2 - dz * g * h
                g = 1.0 / math.sqrt(e0 * e0 + e1 * e1 + e2 * e2 + 1e-9)
                e0, e1, e2 = e0 * g, e1 * g, e2 * g
                s0, s1, s2 = B[k, 0] * 0.45 + k0, B[k, 1] * 0.45, B[k, 2] * 0.45
                bump = (n3(e0 * 1.7 + s0, e1 * 1.7 + s1, e2 * 1.7 + s2) - 0.5) * 0.62 + (n3(e0 * 4.1 + s1, e1 * 4.1 + s2, e2 * 4.1 + s0) - 0.5) * 0.36
                rr_ = r * (1.0 + RAG * bump)
                if h2 > rr_ * rr_:
                    continue
                t = z - math.sqrt((rr_ * rr_ - h2) / aa)
                if t < dep[y, x] and E[2] + dz * t > 0:
                    dep[y, x], mid[y, x], oid[y, x] = t, BM[k], 900
                    pos[y, x, 0], pos[y, x, 1], pos[y, x, 2] = E[0] + dx * t, E[1] + dy * t, E[2] + dz * t
                    g0, g1, g2 = pos[y, x, 0] - B[k, 4], pos[y, x, 1] - B[k, 5], pos[y, x, 2] - B[k, 6]
                    g = 1 / math.sqrt(g0 * g0 + g1 * g1 + g2 * g2 + 1e-6)
                    n0, n1, n2 = 0.62 * (dx * t - c0) / r + 0.8 * g0 * g + 0.55 * bump, 0.62 * (dy * t - c1) / r + 0.8 * g1 * g - 0.4 * bump, 0.62 * (dz * t - c2) / r + 0.8 * g2 * g + 0.5 * bump
                    g = 1 / math.sqrt(n0 * n0 + n1 * n1 + n2 * n2 + 1e-6)
                    nor[y, x, 0], nor[y, x, 1], nor[y, x, 2] = n0 * g, n1 * g, n2 * g


TAPS = np.array([(math.cos(i * 2.399963) * math.sqrt((i + 0.5) / 16), math.sin(i * 2.399963) * math.sqrt((i + 0.5) / 16)) for i in range(16)])


@NJ
def shadef(SH, sh, a0, a1, a2, rot):
    """Доля света в точке: у самого касания тень чёткая, дальше от вещи — мягче."""
    S = SH.shape[0]
    u = (a0 * sh[0, 0] + a1 * sh[0, 1] + a2 * sh[0, 2]) * sh[3, 0] + sh[3, 1]
    v = (a0 * sh[1, 0] + a1 * sh[1, 1] + a2 * sh[1, 2]) * sh[3, 0] + sh[3, 2]
    z = a0 * sh[2, 0] + a1 * sh[2, 1] + a2 * sh[2, 2] + sh[4, 0] + 2.2 * sh[4, 1]
    co, si = math.cos(rot), math.sin(rot)
    d, n = 0.0, 0
    for q in range(0, 16, 2):
        x, y = TAPS[q, 0] * co - TAPS[q, 1] * si, TAPS[q, 0] * si + TAPS[q, 1] * co
        i, j = int(u + 15.0 * x + 0.5), int(v + 15.0 * y + 0.5)
        if 0 <= i < S and 0 <= j < S and SH[j, i] > z:
            d += SH[j, i] - z
            n += 1
    if n == 0:
        return 1.0
    r = max(1.6, min(17.0, d / n * 0.10 * sh[3, 0]))
    k = 0.0
    for q in range(16):
        x, y = TAPS[q, 0] * co - TAPS[q, 1] * si, TAPS[q, 0] * si + TAPS[q, 1] * co
        i, j = int(u + r * x + 0.5), int(v + r * y + 0.5)
        if 0 <= i < S and 0 <= j < S and SH[j, i] > z:
            continue
        k += 1.0
    return k / 16


@NJ
def tenmap(pos, nor, dep, mid, mk, FL, L, SH, sh, soft, raw):
    """Доля света в каждой точке: кружок проб повёрнут узором 4 × 4, его потом сглаживает tenavg."""
    H, W = mid.shape
    for y in range(H):
        for x in range(W):
            raw[y, x] = -1.0
            m = mid[y, x]
            if mk[y, x] == 0 or m < 0:
                continue
            hard = FL[m, 0]
            if not (hard == 2 or (soft and FL[m, 1] == 0 and hard < 2)):
                continue
            n0, n1, n2 = nor[y, x, 0], nor[y, x, 1], nor[y, x, 2]
            raw[y, x] = 0.0
            if n0 * L[0] + n1 * L[1] + n2 * L[2] > (-0.25 if hard == 2 else -0.30):
                z = sh[4, 1] * (2.0 if hard == 2 else 1.6)
                raw[y, x] = shadef(SH, sh, pos[y, x, 0] + n0 * z, pos[y, x, 1] + n1 * z, pos[y, x, 2] + n2 * z, ((x & 3) * 4 + (y & 3)) * 0.392699 + sh[3, 1] * 9.0)


@NJ
def tenavg(raw, dep, nor, x, y):
    """Среднее по квадрату 4 × 4, не переходя через край вещи и через ребро."""
    H, W = raw.shape
    z = dep[y, x]
    a, b = 0.0, 0.0
    for j in range(-2, 2):
        Y = y + j
        if Y < 0 or Y >= H:
            continue
        for i in range(-2, 2):
            X = x + i
            if X < 0 or X >= W:
                continue
            r = raw[Y, X]
            if r < 0 or abs(dep[Y, X] - z) > 0.03 * z:
                continue
            if nor[Y, X, 0] * nor[y, x, 0] + nor[Y, X, 1] * nor[y, x, 1] + nor[Y, X, 2] * nor[y, x, 2] < 0.85:
                continue
            a += r
            b += 1.0
    return a / b if b > 0 else max(0.0, raw[y, x])


@NJ
def aomap(pos, nor, dep, mid, mk, F, o, tmp):
    """Затемнение в складках, стыках и под вещами, вполовину мельче кадра."""
    H, W = mid.shape
    h, w = o.shape
    for y in range(h):
        for x in range(w):
            X0, Y0 = min(W - 1, 2 * x), min(H - 1, 2 * y)
            tmp[y, x] = 0.0
            if mk[Y0, X0] == 0 or mid[Y0, X0] < 0:
                continue
            p0, p1, p2 = pos[Y0, X0, 0], pos[Y0, X0, 1], pos[Y0, X0, 2]
            n0, n1, n2 = nor[Y0, X0, 0], nor[Y0, X0, 1], nor[Y0, X0, 2]
            u = F / min(max(dep[Y0, X0], 0.05), 1e6)
            rot = ((x & 3) * 4 + (y & 3)) * 0.392699
            co, si = math.cos(rot), math.sin(rot)
            t = 0.0
            for e in range(3):
                R = H * (0.007 if e == 0 else 0.021 if e == 1 else 0.056)
                rw = R / u
                a = 0.0
                for q in range(e & 1, 16, 2):
                    dx, dy = TAPS[q, 0] * co - TAPS[q, 1] * si, TAPS[q, 0] * si + TAPS[q, 1] * co
                    X, Y = int(X0 + R * dx + 0.5), int(Y0 + R * dy + 0.5)
                    if X < 0 or Y < 0 or X >= W or Y >= H or mid[Y, X] < 0:
                        continue
                    d0, d1, d2 = pos[Y, X, 0] - p0, pos[Y, X, 1] - p1, pos[Y, X, 2] - p2
                    l = math.sqrt(d0 * d0 + d1 * d1 + d2 * d2) + 1e-9
                    c = (d0 * n0 + d1 * n1 + d2 * n2) / l
                    if c > 0.10:
                        a += min(1.0, (c - 0.10) * 1.5) * max(0.0, 1 - l / (2.4 * rw))
                t += a / 8 * (0.85 if e == 2 else 1.0)
            tmp[y, x] = min(1.0, t * 1.15)
    for y in range(h):  # сгладить зерно, не переходя через край вещи
        for x in range(w):
            X0, Y0 = min(W - 1, 2 * x), min(H - 1, 2 * y)
            if mk[Y0, X0] == 0 or mid[Y0, X0] < 0:
                o[y, x] = 0.0
                continue
            z = dep[Y0, X0]
            a, b = 0.0, 0.0
            for j in range(-2, 2):
                for i in range(-2, 2):
                    X, Y = x + i, y + j
                    if X < 0 or Y < 0 or X >= w or Y >= h:
                        continue
                    q = dep[min(H - 1, 2 * Y), min(W - 1, 2 * X)]
                    if abs(q - z) > 0.06 * z:
                        continue
                    a += tmp[Y, X]
                    b += 1.0
            o[y, x] = a / b if b > 0 else tmp[y, x]


@NJ
def occl(pos, nor, mid, x, y, u):
    """Затемнение в складках и стыках: насколько соседние точки закрывают эту. 0…1."""
    H, W = mid.shape
    p0, p1, p2 = pos[y, x, 0], pos[y, x, 1], pos[y, x, 2]
    n0, n1, n2 = nor[y, x, 0], nor[y, x, 1], nor[y, x, 2]
    o = 0.0
    for e in range(2):
        R = H * (0.022 if e else 0.008)
        rw = R / u
        a = 0.0
        for q in range(16):
            X, Y = int(x + R * TAPS[q, 0] + 0.5), int(y + R * TAPS[q, 1] + 0.5)
            if X < 0 or Y < 0 or X >= W or Y >= H or mid[Y, X] < 0:
                continue
            d0, d1, d2 = pos[Y, X, 0] - p0, pos[Y, X, 1] - p1, pos[Y, X, 2] - p2
            l = math.sqrt(d0 * d0 + d1 * d1 + d2 * d2) + 1e-9
            c = (d0 * n0 + d1 * n1 + d2 * n2) / l
            if c > 0.12:
                a += min(1.0, (c - 0.12) * 1.5) * max(0.0, 1 - l / (2.6 * rw))
        o += a / 16
    return min(1.0, o * 1.45)


@NJ
def shade_(pos, nor, dep, mid, oid, uv, lod, mk, bias, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, EV, lg, LT, rm, GD, gd, tn, soot, sl, AO, TEN):
    """Как в ../d7/r7, плюс мягкий свет: SOFT — насколько плавный переход, AO — тень у касаний."""
    soft = tn.shape[0] < 4 or tn[3] > 0
    glo = tn[4] if tn.shape[0] > 4 else 0.0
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
                sfm = soft and emi == 0
                ao = AO[min(AO.shape[0] - 1, y >> 1), min(AO.shape[1] - 1, x >> 1)] if sfm else 0.0
                sf = 0.0
                if sfm and hard < 2 and ndl > -0.30:
                    sf = tenavg(TEN, dep, nor, x, y)
                    lit = 1.0 if sf * ndl > 0.10 else 0.0
                elif lit > 0 and emi == 0:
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
                    if sfm:
                        k = (gt[3] + (1 - gt[3]) * sf) * (1 - 0.72 * ao)
                    if gd[0] > 0:
                        z = GD[int(p1 * gd[0]) % GD.shape[0], int(p0 * gd[0]) % GD.shape[1]] / 128.0 - 1.0
                        k *= 1.0 + z * gd[1] * max(0.0, 1.0 - w / max(gd[2], 1e-6))
                    c[0], c[1], c[2] = min(255.0, t4[0] * k), min(255.0, t4[1] * k), min(255.0, t4[2] * (k * 0.86 + 0.14))
                else:
                    k = ss(0.22, 0.95, ndl)
                    sfv = hard == 2 or sfm
                    if sfv:  # мягкая краска: переливы вместо ступеньки
                        if hard == 2:
                            sf = 0.0
                            if ndl > -0.25:
                                sf = tenavg(TEN, dep, nor, x, y)
                            if not soft:
                                ao = occl(pos, nor, mid, x, y, F / min(max(w, 0.02), 1e6))
                            df = ss(-0.22, 0.98, ndl) * sf
                        else:
                            df = ss(-0.12, 0.90, ndl)
                            df = (0.62 * df + 0.38 * ss(0.10, 0.34, ndl)) * sf
                        d0, d1, d2 = E[0] - p0, E[1] - p1, E[2] - p2
                        s = 1 / math.sqrt(d0 * d0 + d1 * d1 + d2 * d2 + 1e-9)
                        d0, d1, d2 = d0 * s, d1 * s, d2 * s
                        nv = max(0.0, n0 * d0 + n1 * d1 + n2 * d2)
                        a, b, z = L[0] + d0, L[1] + d1, L[2] + d2
                        s = 1 / math.sqrt(a * a + b * b + z * z + 1e-9)
                        sp = max(0.0, (a * n0 + b * n1 + z * n2) * s)
                        sp = (0.55 * sp ** 14 + 0.6 * sp ** 60) * hiw * sf
                        if hard == 1:
                            sp *= 0.45
                        rmz = (1 - nv) ** 3 * (0.25 + 0.75 * ss(-0.1, 0.7, n2)) * (1 - ao)
                        lit = 1.0 if df > 0.45 else 0.0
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
                        elif sfv:
                            q = sd + (md - sd) * ss(0.0, 0.55, df)
                            q += (lt - md) * ss(0.40, 1.0, df)
                            q += (bk - q) * 0.55 * ss(0.0, 0.22, df) * (1 - ss(0.22, 0.62, df))
                            q *= 0.90 + 0.16 * ss(-0.8, 0.8, n2)
                        elif lit > 0:
                            q = (md + (lt - md) * k) * g
                        else:
                            q = sd + (md - sd) * 0.16 * ss(-0.7, 0.6, n2) + (bk - sd) * 0.30 * fl
                        if ta > 0:
                            z = t4[i]
                            if sfv:
                                z *= min(1.04 if md > 200 else 1.2, q / max(md, 1.0))
                            elif emi == 0 and lit == 0:
                                r = sd / max(md, 1.0)
                                z *= 0.30 if r < 0.30 else 0.72 if r > 0.72 else r
                            elif emi == 0:
                                z *= 0.90 + 0.14 * k
                            if FL[m, 6] == 2:
                                q = q * (1 - ta) + z
                            else:
                                q += (z - q) * ta
                        if sfv and emi == 0:
                            q *= 1 - ao * (0.66 - 0.10 * (i == 2) + 0.05 * (i == 1))
                            q += (MT[m, 4, i] - q) * min(1.0, sp + (0.20 if hard == 2 else 0.13 * hiw) * rmz)
                        c[i] = min(q, 255.0)
                    if emi > 0:
                        glow = FL[m, 7] * (ta if tex > 0 and FL[m, 6] == 0 else 1.0)
                    if hard == 0 and emi == 0 and not sfm:
                        a, b = n0 * R[0, 0] + n1 * R[0, 1] + n2 * R[0, 2], n0 * R[1, 0] + n1 * R[1, 1] + n2 * R[1, 2]
                        sd = a * lx + b * ly
                        z = ss(0.64, 0.70, -sd) * 0.42
                        h = ss(0.72, 0.75, sd) * (1 - ss(0.86, 0.89, sd)) * hiw * lit
                        for i in range(3):
                            c[i] += (MT[m, 5, i] - c[i]) * z
                            c[i] += (MT[m, 4, i] - c[i]) * h
                if soot[3] > 0 and sl[m] > 0 and soot.shape[0] < 20:  # копоть: края обуглены, середина почти чистая
                    a, b, z = p0 - soot[0], p1 - soot[1], p2 - soot[2]
                    h = math.sin(a * 9.1 + 2.2 * math.sin(z * 3.7 + b)) + math.sin(z * 7.9 + 1.9 * math.sin(a * 4.1 - b * 3.0)) + math.sin(b * 8.3 + a * 3.1 + 1.6 * math.sin(z * 4.9))
                    z = math.sqrt(a * a + b * b + (z - 1.15) * (z - 1.15))
                    h = (0.16 + 0.62 * ss(1.05, 1.2, 0.33 * h + 1.55 * ss(0.75, 1.80, z))) * soot[3]
                    c[0] += (30 - c[0]) * h
                    c[1] += (22 - c[1]) * h
                    c[2] += (36 - c[2]) * h
                if soot.shape[0] >= 40 and sl[m] > 0 and emi == 0:
                    dirt(soot, p0, p1, p2, n0, n1, n2, lit, ndl, c)
                if emi == 0:
                    for i in range(3):
                        c[i] = min(255.0, c[i] * tn[i])
                    v0, v1, v2 = E[0] - p0, E[1] - p1, E[2] - p2
                    s = 1 / math.sqrt(v0 * v0 + v1 * v1 + v2 * v2 + 1e-9)
                    v0, v1, v2 = v0 * s, v1 * s, v2 * s
                    gls = glo if m == 0 else hiw * (1.0 if hard != 1 else 0.6)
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
                                fa = (1 - s / r) ** 2 * LT[i, 7]
                                if soft and gls > 0:
                                    a, b, z = a / s + v0, b / s + v1, z / s + v2
                                    q = max(0.0, (a * n0 + b * n1 + z * n2) / math.sqrt(a * a + b * b + z * z + 1e-9))
                                    spl = (0.16 * q ** 22 + 0.42 * q ** 120) * gls * fa * (1 - ao)
                                else:
                                    spl = 0.0
                                k = (ss(-0.05, 1.0, k) if soft or FL[m, 0] == 2 else ss(0.0, 0.55, k)) * fa * (1 - 0.7 * ao)
                                for q in range(3):
                                    c[q] = min(255.0, c[q] + (c[q] * 0.75 + 0.25 * (MT[m, 1, q] if m > 0 else c[q])) * k * LT[i, 3 + q] + 170.0 * spl * LT[i, 3 + q])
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
                u = F / min(max(w, 0.02), 1e6)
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
                            elif h < -0.05 * ps and hard == 1:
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
                if lw > 0 and m > 0 and emi == 0:  # край вещи: своя тёмная краска, толще внутренних линий
                    r = max(1, int(H / 1920.0 * RIM + 0.5))
                    e = max(1, int(0.71 * r + 0.5))
                    d8[0, 0], d8[0, 1], d8[1, 0], d8[1, 1], d8[2, 0], d8[2, 1], d8[3, 0], d8[3, 1] = r, 0, -r, 0, 0, r, 0, -r
                    d8[4, 0], d8[4, 1], d8[5, 0], d8[5, 1], d8[6, 0], d8[6, 1], d8[7, 0], d8[7, 1] = e, e, -e, e, e, -e, -e, -e
                    ps = r / u
                    for i in range(8):
                        X, Y = x + d8[i, 0], y + d8[i, 1]
                        if X < 0 or Y < 0 or X >= W or Y >= H:
                            continue
                        mq = mid[Y, X]
                        if mq == m and dep[Y, X] < w + 1.2:
                            continue
                        if mq < 0 or dep[Y, X] > w + max(0.55, 9.0 * ps):
                            k = 0.92 * lw * (1 - f)
                            for j in range(3):
                                c[j] += (MT[m, 3, j] - c[j]) * k
                            break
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
            for i in range(3):
                if not (c[i] >= 0.0):
                    c[i] = fog[i]
                elif c[i] > 255.0:
                    c[i] = 255.0
            if not (glow >= 0.0):
                glow = 0.0
            out[y, x, 0], out[y, x, 1], out[y, x, 2], out[y, x, 3] = int(c[2] + 0.5), int(c[1] + 0.5), int(c[0] + 0.5), int(min(max(glow, 0.0), 1.0) * 255)


_AO = {}


def shade(pos, nor, dep, mid, oid, uv, lod, mk, bias, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, EV, lg, LT, rm, GD, gd, tn, soot, sl):
    H, W = mid.shape
    k = (H, W)
    if k not in _AO:
        _AO[k] = np.zeros((H // 2 + 1, W // 2 + 1), "f4"), np.zeros((H // 2 + 1, W // 2 + 1), "f4"), np.zeros((H, W), "f4")
    ao, tmp, ten = _AO[k]
    tn = np.asarray(tn, "f8")
    if len(tn) < 4 or tn[3] > 0:
        aomap(pos, nor, dep, mid, mk, F, ao, tmp)
    tenmap(pos, nor, dep, mid, mk, FL, L, SH, sh, bool(len(tn) < 4 or tn[3] > 0), ten)
    shade_(pos, nor, dep, mid, oid, uv, lod, mk, bias, MT, FL, E, R, F, L, SH, sh, TX, GT, gt, SK, sk, fog, lamp, hgt, out, EV, lg, LT, rm, GD, gd, tn, soot, sl, ao, ten)


def install(r5):
    r5.shade, r5.balls = shade, balls
