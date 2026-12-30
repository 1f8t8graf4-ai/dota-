"""Чужой клуб в финале. Андрей 30.12 про klub12: «это не клуб, а бар какой-то». Здесь сразу за перилами танцпол.
Столик стоит на помосте, пол зала всего на 0,9 м ниже, поэтому поднятые руки видны рядом с лицом того, кто сидит за столом.
Приметы места: тёмный прямой балкон поперёк зала, красный бархат, ледяные голубые лучи. Без вывески, без баров и люстр.
Единица — метр. Те же имена, что у klub12: init, zal, luchi, _R["pl"], LAT, POLV."""
import copy
import klub11 as K, nogi11 as N11
from klub11 import *
from klub12 import LAT, POLV, DER, BARH

BT = K.BT
Z0, HX, HY, HZ = 3.30, 11.0, 26.0, 13.5  # пол зала, полуширина, дальняя стена, потолок
RK13 = ("ff6a54", "a4e2ff", "ff9468", "a4e2ff")
TEL13 = ["4a1c30", "2c1024", "160818", "0a040c"]
LED, LED2, KRAY_B = lum("9cdcff", 0.8), lum("3c84bc", 0.5), lum("ff4a40", 0.85)
STENA = lum("ffffff", 0.30, tex=1)
TEMN = mat2("2c2028", "18101a", "0a060c", "050306", "9cc8e8", "2a2030", hard=0, hiw=0.5, line=0.30)
SIL = lum("ffffff", 0.0, tex=1, cut=1)
_R = {}


def _kist(p, tip, s):
    """Кисть у запястья p: ладонь с пальцами, кулак, два пальца или телефон. s — в какую сторону большой палец."""
    x, y = p
    o = [skia.Path().addOval(skia.Rect.MakeXYWH(x - 4.6, y - 10.5, 9.2, 11.5))]
    if tip == 0:
        F = [(-4.0, -9, -7.6, -17.5), (-1.4, -10, -2.6, -20.5), (1.3, -10, 2.2, -20.0), (3.9, -8.5, 6.6, -16.5), (s * 4.2, -3.5, s * 9.4, -8.6)]
    elif tip == 1:
        o.append(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 5.6, y - 12.0, 11.2, 9.6), 3.6, 3.6)))
        F = [(s * 4.4, -6, s * 1.0, -11.4)]
    elif tip == 2:
        F = [(-1.8, -9, -4.4, -20.5), (1.6, -9, 3.6, -20.5), (s * 4.0, -4, s * 1.5, -9)]
    else:
        o.append(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 4.2, y - 24, 8.4, 16.5), 1.2, 1.2)))
        F = [(s * 4.0, -5, s * 5.2, -13)]
    pa = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=2.7, StrokeCap=skia.Paint.kRound_Cap)
    for a, b, d, e in F:
        k, z = skia.Path(), skia.Path()
        k.moveTo(x + a, y + b), k.lineTo(x + d, y + e)
        pa.getFillPath(k, z)
        o.append(z)
    return o


def _ruka(P, w, tip, s):
    """Рука плечо — локоть — запястье, к запястью тоньше."""
    P = np.array(P, "f8")
    o = []
    for a, b, wa, wb in ((P[0], P[1], w[0], w[1]), (P[1], P[2], w[1], w[2])):
        d = b - a
        n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
        o.append(poly([tuple(a + n * wa), tuple(b + n * wb), tuple(b - n * wb), tuple(a - n * wa)]))
        o += [skia.Path().addCircle(*a, wa), skia.Path().addCircle(*b, wb)]
    return o + ([] if tip is None else _kist(P[2], tip, s))


def tanets(c, i):
    """Один человек на танцполе со спины, 130 × 250 сантиметров, ноги внизу листа: тёмный, свет сцены тонко по верхнему краю."""
    q = rnd(700 + i)
    zh = i % 5 in (1, 3)
    x0, y0, h = 65, 246, q.uniform(162, 170) if zh else q.uniform(174, 184)
    b, v = (18.5, i % 5) if zh else (23.0, i % 5)
    H_ = y0 - h
    pl_ = H_ + 32
    w = (5.6, 4.6, 3.0) if zh else (7.0, 5.6, 3.6)
    t = skia.Path()
    t.moveTo(x0 - 7, pl_ - 8), t.cubicTo(x0 - 9, pl_ - 1, x0 - b + 5, pl_ - 1, x0 - b, pl_ + 7)
    ta, be = (12.5, 19.5) if zh else (17.0, 17.5)
    t.cubicTo(x0 - b, pl_ + 26, x0 - ta, pl_ + 36, x0 - ta, pl_ + 52), t.cubicTo(x0 - ta - 2, pl_ + 62, x0 - be, pl_ + 70, x0 - be, pl_ + 84)
    t.lineTo(x0 - 14, y0), t.lineTo(x0 - 2, y0), t.lineTo(x0, pl_ + 100), t.lineTo(x0 + 2, y0), t.lineTo(x0 + 14, y0), t.lineTo(x0 + be, pl_ + 84)
    t.cubicTo(x0 + be, pl_ + 70, x0 + ta + 2, pl_ + 62, x0 + ta, pl_ + 52), t.cubicTo(x0 + ta, pl_ + 36, x0 + b, pl_ + 26, x0 + b, pl_ + 7)
    t.cubicTo(x0 + b - 5, pl_ - 1, x0 + 9, pl_ - 1, x0 + 7, pl_ - 8), t.close()
    A = [t]
    S_ = lambda s: (x0 + s * (b - w[0] + 0.5), pl_ + 8)
    vv = lambda s, dx, dy, ex, ey, tip: A.extend(_ruka([S_(s), (x0 + s * (b + dx), pl_ + dy), (x0 + s * (b + ex), pl_ + ey)], w, tip, -s))
    niz = lambda s: vv(s, 6, 36, 3, 62, None)
    p = i % 10
    if p == 0:  # обе вверх, ладони раскрыты
        vv(-1, 9, -14, 2, -44, 0), vv(1, 7, -17, -3, -48, 0)
    elif p == 1:
        vv(1, 8, -15, 3, -45, 2), niz(-1)
    elif p == 2:
        niz(-1), niz(1)
    elif p == 3:
        vv(-1, 11, -9, 6, -37, 0), vv(1, 10, 30, 6, 6, None)
    elif p == 4:
        vv(1, 6, -18, 1, -50, 1), niz(-1)
    elif p == 5:
        vv(-1, 8, -13, -4, -40, 3), niz(1)
    elif p == 6:
        niz(-1), vv(1, 12, 28, 8, 4, None)
    elif p == 7:
        vv(-1, 10, -12, 9, -42, 1), vv(1, 12, -8, 10, -36, 0)
    elif p == 8:
        vv(-1, 7, -16, 0, -46, 0), niz(1)
    else:
        niz(-1), niz(1)
    g = [skia.Path().addOval(skia.Rect.MakeXYWH(x0 - 8.8, H_, 17.6, 24)), skia.Path().addRect(skia.Rect.MakeXYWH(x0 - 5.5, H_ + 16, 11, 14))]
    if v == 1:  # длинные волосы
        k = skia.Path()
        k.moveTo(x0 - 11, H_ + 12), k.cubicTo(x0 - 11, H_ - 5, x0 + 11, H_ - 5, x0 + 11, H_ + 12), k.cubicTo(x0 + 13, H_ + 28, x0 + 12, H_ + 40, x0 + 9, H_ + 50), k.lineTo(x0 - 10, H_ + 48), k.cubicTo(x0 - 13, H_ + 38, x0 - 12, H_ + 26, x0 - 11, H_ + 12), k.close()
        g.append(k)
    elif v == 3:  # пучок
        g += [skia.Path().addOval(skia.Rect.MakeXYWH(x0 - 10, H_ - 1.5, 20, 22)), skia.Path().addCircle(x0 + 1, H_ - 5, 5.6)]
    elif v == 4:
        for a in np.linspace(-2.9, -0.2, 9):
            g.append(skia.Path().addCircle(x0 + 8.6 * cos(a), H_ + 10 + 10 * sin(a), 4.6))
    elif v == 0:
        g.append(skia.Path().addOval(skia.Rect.MakeXYWH(x0 - 9.8, H_ - 1.5, 19.6, 17)))
    F = skia.Path()
    for k in A + g:
        F = skia.Op(F, skia.Simplify(k), skia.PathOp.kUnion_PathOp)
    c.save(), c.clipPath(F, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeWH(130, 250), pt(sh=lin(0, H_ - 60, 0, H_ + 110, TEL13)))
    for _ in range(6):  # складки на спине
        x = x0 + q.uniform(-13, 13)
        c.drawPath(kit.curve([(x, pl_ + q.uniform(12, 24)), (x + q.uniform(-5, 5), pl_ + 44), (x + q.uniform(-8, 8), pl_ + q.uniform(60, 84))]), pt("0a0510", 0.45, 1.2))
    for dx, col in ((1.0, RK13[i % 4]), (-1.0, RK13[(i + 1) % 4])):
        o = skia.Path(F)
        o.offset(dx * 1.15, 1.75)
        k = skia.Op(F, o, skia.PathOp.kDifference_PathOp)
        for a, bl in ((0.70, 0.35), (0.30, 1.6)):
            c.drawPath(k, skia.Paint(AntiAlias=True, Shader=lin(0, H_ - 60, 0, H_ + 86, [C(col, a), C(col, 0.75 * a), C(col, 0.0)], [0, 0.55, 1]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, bl)))
    c.restore()


def stena(c):
    """Свет в дымке у дальней стены: середина сцены светлее, к краям и под потолком темно."""
    c.drawRect(skia.Rect.MakeWH(22, 10), pt("240a16"))
    for x, y, rx, ry, col, a in ((11, 5.6, 9.0, 4.2, "a02c48", 0.95), (11, 1.6, 9.5, 2.6, "7c2038", 0.85), (8.3, 5.4, 3.2, 2.6, "4c86b8", 0.55)):
        c.save(), c.translate(x, y), c.scale(rx, ry)
        c.drawRect(skia.Rect.MakeLTRB(-1, -1, 1, 1), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((0, 0), 1, [C(col, a), C(col, 0.45 * a), C(col, 0.0)], [0, 0.5, 1])))
        c.restore()


def init():
    if "зал" in _R:
        return _R
    tx = Tex(4096, 4096)
    for i in range(10):
        tx.add(f"ч{i}", 130, 250, lambda c, i=i: tanets(c, i), 4.0)
    tx.add("стена", 22, 10, stena, 60)
    g = Geo()
    for i in range(-6, 6):
        for j in range(0, 14):
            quad(g, (2 * i, 2 * j + 1.8, Z0), (1, 0, 0), (0, 1, 0), 1.98, 1.98, POLV)
    quad(g, (-HX, HY, Z0), (1, 0, 0), (0, 0, 1), 2 * HX, HZ - Z0, STENA, tx.full("стена")), quad(g, (-HX, HY, HZ), (1, 0, 0), (0, -1, 0), 2 * HX, HY + 3, TEMN)
    # бархат складками: боковые стены и занавес по краям сцены
    for s in (-1, 1):
        N11.grid(g, lambda u, v, s=s: (s * (HX - 0.30 - 0.16 * np.sin(2 * pi * 40 * v) - 0.05 * np.sin(2 * pi * 97 * v)), -3 + (HY + 3) * v, Z0 + (HZ - Z0) * u), 3, 520, BARH, None, None)
        N11.grid(g, lambda u, v, s=s: (s * (4.9 + 6.0 * v), HY - 0.55 - 0.20 * np.sin(2 * pi * 13 * v) - 0.06 * np.sin(2 * pi * 31 * v), Z0 + 1.2 + 5.2 * u), 3, 300, BARH, None, None)
    # сцена: тёмная стена с узкими ледяными полосами разной высоты, пульт
    rbox(g, (0, HY - 2.0, Z0 + 0.60), (17.0, 4.0, 1.2), 0.05, TEMN, n=1), g.box((0, HY - 4.03, Z0 + 1.12), (17.0, 0.04, 0.07), KRAY_B)
    for i in range(17):
        x, h = -4.4 + 0.55 * i, (3.6, 2.4, 3.1, 2.0)[i % 4]
        g.box((x, HY - 0.30, Z0 + 1.35 + h / 2), (0.10, 0.06, h), LED if i % 2 else LED2)
    rbox(g, (DX, HY - 2.6, Z0 + 1.72), (2.6, 0.8, 1.02), 0.05, TEMN, n=2), g.box((DX, HY - 3.02, Z0 + 2.18), (2.6, 0.03, 0.05), LED)
    # балкон поперёк зала: прямая тёмная линия
    BY, BZ = HY - 2.2, 8.45
    rbox(g, (0, BY + 1.4, BZ + 0.19), (2 * HX, 3.0, 0.38), 0.04, TEMN, n=1), g.box((0, BY - 0.12, BZ + 0.05), (2 * HX, 0.04, 0.06), KRAY_B)
    g.box((0, BY - 0.08, BZ + 1.42), (2 * HX, 0.08, 0.06), LAT)
    for i in range(47):
        g.tube([(-HX + 0.47 * i, BY - 0.08, BZ + 0.38), (-HX + 0.47 * i, BY - 0.08, BZ + 1.40)], 0.016, LAT, 5)
    # ферма с прожекторами под потолком
    for y in (8.0, 16.0):
        for dz in (0, 0.42):
            g.tube([(-HX, y, 11.4 + dz), (HX, y, 11.4 + dz)], 0.05, TEMN, 6)
        for i in range(24):
            g.tube([(-HX + 0.9 * i, y, 11.4 + 0.42 * (i % 2)), (-HX + 0.9 * i + 0.9, y, 11.82 - 0.42 * (i % 2))], 0.022, TEMN, 4)
    _R["зал"] = g.done()
    q, L_ = rnd(131), []
    for j in range(26):  # танцпол: ближние стоят реже, чтобы читались отдельные люди
        y = 2.75 + 0.78 * j
        for i in range(27):
            x = -8.6 + 0.68 * i + (0.34 if j % 2 else 0) + q.uniform(-0.14, 0.14)
            if q.random() < (0.30 if j < 3 else 0.08):
                continue
            L_.append((x, y + q.uniform(-0.18, 0.18), Z0, int(q.integers(0, 10)), q.uniform(0.92, 1.06), q.uniform(0, 1), q.random() < 0.5))
    for i in range(34):  # зрители на балконе
        if q.random() < 0.78:
            L_.append((-HX + 0.5 + 0.64 * i + q.uniform(-0.1, 0.1), BY + 0.25, BZ + 0.38, (1, 9, 2, 8, 6)[int(q.integers(0, 5))], q.uniform(0.94, 1.04), q.uniform(0, 1), q.random() < 0.5))
    L_.append((DX, HY - 2.0, Z0 + 1.2, 3, 1.05, 0.2, 0))  # диджей
    _R["люди"] = np.array(L_, "f8")
    _R["uv"] = np.array([np.array(tx.full(f"ч{i}"), "f8") for i in range(10)])
    pl = _R["pl"] = copy.copy(K.init()["pl"])
    pl.TX = tx.done()
    go.r5.mips(pl.TX)
    pl.L = np.array([-0.30, -0.70, 0.65])
    pl.fog = np.array([104, 28, 48, 4.0, 60.0, 1.0, 1.0], "f8")
    pl.tn = np.array([1.0, 0.72, 0.74, 1.0, 0.5])
    return _R


DX = -2.7  # где пульт: слева от головы Вадима


def tolpa(X, t, E, t0=0.0, vol=1.0):
    """Плоские силуэты, повёрнутые к камере; прыгают под долю, каждый со своим сдвигом."""
    A = _R["люди"]
    d = np.asarray(E, "f8")[:2] - A[:, :2]
    r = np.hypot(d[:, 0], d[:, 1])
    d = d / np.maximum(r[:, None], 1e-6)
    ux = np.stack([-d[:, 1], d[:, 0]], 1)
    ph = (t - t0) / BT + A[:, 5] * 0.28
    fl = A[:, 2] > Z0 + 0.1
    up = np.abs(np.sin(np.pi * ph)) ** 0.8 * np.where(fl, 0.03, 0.14) * vol
    sw = np.sin(np.pi * ph + A[:, 5] * 6) * np.where(fl, 0.03, 0.09) * vol
    s, n = A[:, 4], len(A)
    V = np.zeros((n, 4, 3))
    for k, (x, z) in enumerate(((-0.5, 0), (0.5, 0), (0.5, 1), (-0.5, 1))):
        w = x * K.TW * s + sw * z
        V[:, k, :2] = A[:, :2] + ux * w[:, None]
        V[:, k, 2] = A[:, 2] + z * K.TH * s + up - 0.03
    uv = _R["uv"][A[:, 3].astype(int)].copy()
    m = A[:, 6] > 0.5
    uv[m] = uv[m][:, [1, 0, 3, 2]]
    T = (np.array([[0, 1, 2], [0, 2, 3]])[None] + 4 * np.arange(n)[:, None, None]).reshape(-1, 3)
    X.add(dict(V=V.reshape(-1, 3), N=np.repeat(np.concatenate([d, np.zeros((n, 1))], 1), 4, 0), U=uv.reshape(-1, 2), T=T.astype("i4"), G=np.full(len(T), SIL, "i4"), O=np.repeat(np.arange(n), 2).astype("i4")))


def zal(X, t, E, t0=0.0, krasn=0.0):
    D = init()
    X.add(D["зал"])
    tolpa(X, t, E, t0)
    p = ((t - t0) / BT) % 1.0
    X.light((0, HY - 4, 7.0), "7cc8ff", 12, 1.0 - 0.25 * p), X.light((-7, 12, 9.0), "ff4048", 11, 0.9), X.light((7, 12, 9.0), "ff4048", 11, 0.9)
    if krasn:
        X.light((0, 9, 8), "ff3040", 13, 1.2 * krasn)


#        откуда            куда               краска   сила  ширина внизу
LUCH = (((-7.5, 16.0, 11.4), (4.6, 9.0, 4.9), "7cd4ff", 0.60, 0.75), ((6.5, 16.0, 11.4), (1.8, 14.0, 4.9), "ff6a5c", 0.30, 0.65), ((-1.0, 16.0, 11.4), (-5.0, 13.0, 4.9), "ff6a5c", 0.22, 0.55))


def luchi(v, t, t0=0.0, sila=1.0):
    """Один широкий ледяной луч и два слабых красных; упираются в толпу."""
    w = cam(v)

    def pr(p):
        d = (np.asarray(p, "f8") - w.E) @ w.R.T
        return None if d[2] < 0.3 else (d[0] / d[2] * w.F + w.W / 2, w.H / 2 - d[1] / d[2] * w.F, d[2])

    def f(c, *_):
        for i, (a, b, col, k, sh_) in enumerate(LUCH):
            A, B = pr(a), pr(np.array(b) + [0.7 * sin(0.55 * t + 2.1 * i), 0, 0])
            if A is None or B is None:
                continue
            d = np.array([B[0] - A[0], B[1] - A[1]])
            n = np.array([-d[1], d[0]]) / max(1.0, float(np.hypot(*d)))
            for q, o in ((1.0, 0.55), (0.55, 0.45)):  # мягкие края: широкий слабый и узкий сильнее
                r0, r1 = 0.10 * q / A[2] * w.F, sh_ * q / B[2] * w.F
                P = [(A[0] - n[0] * r0, A[1] - n[1] * r0), (A[0] + n[0] * r0, A[1] + n[1] * r0), (B[0] + n[0] * r1, B[1] + n[1] * r1), (B[0] - n[0] * r1, B[1] - n[1] * r1)]
                sh = skia.GradientShader.MakeLinear([skia.Point(A[0], A[1]), skia.Point(B[0], B[1])], [C(col, k * o * sila), C(col, 0.55 * k * o * sila), C(col, 0.0)], [0, 0.65, 1])
                c.drawPath(poly(P), skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16.0 * q)))

    return f
