"""Макс на доске тёмным силуэтом против солнца (30.12, просьба Андрея: «дай нормальную позу и бородатого Максима, можешь просто силуэтом»).
Стойка как у живого сёрфера: доска вдоль хода, передняя нога на всей стопе, заднее колено подвёрнуто внутрь, корпус вперёд, передняя рука ведёт, задняя держит баланс.
Плоский рисунок в метрах (x вперёд, y вверх, 0 — палуба), каждая часть со своей кромкой света."""
import math, numpy as np, skia
from math import sin, cos, pi

V_ = lambda x, y: np.array([x, y], "f8")
un = lambda a: a / max(1e-9, float(np.hypot(*a)))
pr_ = lambda a: V_(-a[1], a[0])
mix = lambda a, b, k: a + (b - a) * k
nap = lambda g: V_(cos(math.radians(g)), sin(math.radians(g)))
cv = lambda h, a=1.0: skia.Color4f(int(h[:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a).toColor()


def gladko(P, zam=True):
    """Плавный контур через точки (Катмулл — Ром)."""
    P = np.asarray(P, "f8")
    n = len(P)
    p = skia.Path()
    p.moveTo(*map(float, P[0]))
    for i in range(n if zam else n - 1):
        a, b, c, d = (P[(i + k) % n] if zam else P[min(max(i + k, 0), n - 1)] for k in (-1, 0, 1, 2))
        p.cubicTo(*map(float, b + (c - a) / 6), *map(float, c - (d - b) / 6), *map(float, c))
    if zam:
        p.close()
    return p


def chlen(P, R, dop=()):
    """Рука или штанина: ось P с радиусами R → мягкий контур."""
    P, R = np.asarray(P, "f8"), np.asarray(R, "f8")
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    u = np.linspace(0, s[-1], 26)
    # ось сглажена у сустава
    X = np.stack([np.interp(u, s, P[:, i]) for i in (0, 1)], 1)
    for _ in range(5):
        X[1:-1] = 0.25 * X[:-2] + 0.5 * X[1:-1] + 0.25 * X[2:]
    r = np.interp(u, s, R)
    T = np.gradient(X, axis=0)
    T /= np.hypot(*T.T)[:, None]
    N = np.stack([-T[:, 1], T[:, 0]], 1)
    k0 = [X[0] - T[0] * r[0] * 0.75]
    k1 = [X[-1] + T[-1] * r[-1] * 0.55]
    return gladko(np.concatenate([X + N * r[:, None], k1, (X - N * r[:, None])[::-1], k0]))


def kolen(a, b, l1, l2, storona):
    """Сустав между точками a и b; storona — в какую сторону от прямой a→b сгибается (+1 влево от хода)."""
    d = b - a
    L = min(float(np.hypot(*d)), (l1 + l2) * 0.998)
    x = (l1 ** 2 - l2 ** 2 + L ** 2) / (2 * L)
    return a + un(d) * x + pr_(un(d)) * storona * math.sqrt(max(0.0, l1 ** 2 - x ** 2))


# голова в профиль, лицом вправо; единица — высота головы, 0 — низ подбородка без бороды, y вверх
PROFIL = [(0.30, 0.955), (0.40, 0.86), (0.445, 0.74), (0.452, 0.665), (0.432, 0.635), (0.470, 0.575), (0.525, 0.470), (0.530, 0.440), (0.452, 0.405), (0.448, 0.385), (0.482, 0.345), (0.468, 0.315), (0.445, 0.300), (0.474, 0.265), (0.462, 0.225)]
BORODA = [(0.462, 0.225), (0.492, 0.165), (0.505, 0.070), (0.478, -0.045), (0.400, -0.120), (0.290, -0.115), (0.175, -0.050), (0.075, 0.040), (0.010, 0.150), (-0.030, 0.290)]
ZATYLOK = [(-0.115, 0.250), (-0.215, 0.290), (-0.330, 0.420), (-0.385, 0.590), (-0.345, 0.790), (-0.215, 0.935), (-0.040, 1.005), (0.150, 1.010)]
VOLOSY = [(0.445, 0.770), (0.470, 0.900), (0.400, 1.030), (0.220, 1.110), (0.000, 1.105), (-0.220, 1.030), (-0.390, 0.880), (-0.500, 0.735), (-0.440, 0.700), (-0.520, 0.560), (-0.425, 0.560), (-0.440, 0.400), (-0.330, 0.400), (-0.250, 0.285), (-0.120, 0.300), (-0.070, 0.440), (-0.020, 0.520), (0.045, 0.560), (0.060, 0.690), (0.170, 0.800), (0.320, 0.800)]


class Figura:
    """n — время; pr — присед 0…1; ves — вперёд/назад −1…1; ruk — взмах рук −1…1."""

    def __init__(s, t, pr=0.5, ves=0.0, ruk=0.0):
        vb = 0.006 * sin(23 * t) + 0.004 * sin(37 * t + 1)
        s.t = t
        T = V_(-0.075 + 0.05 * ves, mix(0.70, 0.52, pr) + vb)  # таз
        za, pe = V_(-0.40, 0.075), V_(0.335, 0.070)  # щиколотки
        kp = kolen(T + V_(0.03, 0), pe, 0.43, 0.43, 1)
        kz = kolen(T - V_(0.03, 0.01), za, 0.40, 0.385, 1) * 0.55 + (T * 0.5 + za * 0.5 + V_(0.10, -0.03)) * 0.45  # колено внутрь: к нам в ракурсе
        nak = mix(66, 52, pr) - 5 * ves  # наклон корпуса от горизонта
        S1 = T + nap(nak + 9) * 0.27  # поясница
        Sh = S1 + nap(nak - 7) * 0.27  # основание шеи
        s.T, s.Sh, s.S1 = T, Sh, S1
        s.kp, s.kz, s.za, s.pe = kp, kz, za, pe
        hd = Sh + nap(nak - 6) * 0.055 + V_(0.012, 0.0)
        s.hd, s.hug = hd, -7 + 5 * ves  # голова смотрит вперёд, чуть вниз
        pl = Sh - nap(nak - 7) * 0.075
        g1 = 6 + 9 * ruk
        s.E1 = pl + V_(0.05, 0.0) + nap(g1 - 6) * 0.29
        s.W1 = s.E1 + nap(g1 + 10) * 0.265
        s.P1 = pl + V_(0.045, -0.005)
        g2 = 158 - 12 * ruk
        s.P2 = pl + V_(-0.05, 0.005)
        s.E2 = s.P2 + nap(g2) * 0.285
        s.W2 = s.E2 + nap(g2 - 50 - 8 * ruk) * 0.255
        s.nak = nak

    # ------------------------------------------------ части
    def noga(s, a, k, st):
        return chlen([a, k, st + V_(0, 0.055)], [0.098, 0.072, 0.054])

    def stopa(s, st, dl=0.235, na=0.0):
        """Босая стопа на доске, носком вперёд, штанина подвёрнута."""
        x, y = st
        P = [(-0.052, 0.050), (-0.066, -0.010), (-0.060, -0.055), (-0.030, -0.070), (0.050, -0.066), (0.120, -0.070), (dl - 0.055, -0.071), (dl - 0.040, -0.052), (0.130, -0.022), (0.060, 0.012), (0.036, 0.055)]
        return gladko([(x + a, y + b) for a, b in P])

    def podvorot(s, st, k):
        d = un(k - st)
        n = pr_(d)
        c = st + d * 0.062
        return gladko([c + n * 0.062 - d * 0.020, c + n * 0.066 + d * 0.022, c - n * 0.066 + d * 0.022, c - n * 0.062 - d * 0.020])

    def pidzhak(s):
        """Корпус в три четверти к нам: плечи, талия, полы отлетают назад."""
        n, u = pr_(nap(s.nak)), nap(s.nak)
        T, C = s.T, s.S1
        t = s.t
        f = lambda k, a: 0.5 * sin(17 * t + 2.1 * k) * a + 0.5 * sin(26 * t + 1.3 * k) * a
        K = s.Sh
        P = [K + n * 0.052 + u * 0.022, K + n * 0.135 - u * 0.032, K + n * 0.172 - u * 0.105, C + n * 0.150 + u * 0.02, C + n * 0.142 - u * 0.10, T + n * 0.165 + u * 0.02,
             T + V_(-0.245, 0.030 + f(0, 0.030)), T + V_(-0.375, 0.052 + f(1, 0.055)), T + V_(-0.365, -0.015 + f(1.4, 0.055)), T + V_(-0.250, -0.055 + f(2, 0.035)), T + V_(-0.150, -0.095 + f(3, 0.012)),
             T + V_(-0.030, -0.100), T + V_(0.085, -0.060), T - n * 0.108 + u * 0.05, C - n * 0.112, C - n * 0.140 + u * 0.10, K - n * 0.120 - u * 0.070, K - n * 0.060 + u * 0.012]
        return gladko(P)

    def rubashka(s):
        n, u = pr_(nap(s.nak)), nap(s.nak)
        K, C = s.Sh, s.S1
        return gladko([K + n * 0.012 + u * 0.030, K - n * 0.060 + u * 0.012, K - n * 0.108 - u * 0.075, C - n * 0.098 + u * 0.09, C - n * 0.060 - u * 0.02, C - n * 0.045 + u * 0.09, K - n * 0.030 - u * 0.075])

    def galstuk(s):
        """Галстук сносит назад, через плечо."""
        n, u = pr_(nap(s.nak)), nap(s.nak)
        A = s.Sh - n * 0.030 - u * 0.012
        t = s.t
        P = [A]
        for i in range(1, 9):
            k = i / 8
            P.append(A + V_(-0.60 * k, 0.050 * k + 0.075 * sin(pi * k)) + V_(0, (0.018 + 0.050 * k) * sin(13 * t - 5.2 * k) * k))
        P = np.array(P)
        R = np.array([0.016, 0.015, 0.018, 0.022, 0.026, 0.030, 0.034, 0.036, 0.012])
        return chlen(P, R)

    def kist(s, W, g, otkr=0.0):
        """Кисть: ладонь, четыре пальца веером (otkr — насколько раскрыты) и большой."""
        d, n = nap(g), pr_(nap(g))
        P = lambda a, b: W + d * a + n * b
        o = gladko([P(-0.030, 0.026), P(0.020, 0.035), P(0.070, 0.037), P(0.086, 0.030), P(0.088, -0.022), P(0.066, -0.034), P(0.020, -0.032), P(-0.030, -0.026)])
        for i, (y, l, u) in enumerate(((0.028, 0.066, 15), (0.0115, 0.080, 5), (-0.005, 0.077, -5), (-0.0205, 0.060, -16))):
            e = nap(g + u * (0.35 + 1.1 * otkr))
            A = P(0.070, y)
            o = skia.Op(o, chlen([A, A + e * l * 0.55, A + e * l * 0.96 - n * 0.004 * (1 - otkr)], [0.0100, 0.0092, 0.0076]), skia.PathOp.kUnion_PathOp)
        e, A = nap(g - 34 - 22 * otkr), P(0.012, -0.024)
        return skia.Op(o, chlen([A, A + e * 0.045, A + e * 0.072 + d * 0.012], [0.0135, 0.0115, 0.0085]), skia.PathOp.kUnion_PathOp)

    def golova(s, Z, H=0.245):
        a = math.radians(s.hug)
        q = np.array(Z) * H
        # перенести основание шеи (0.02, 0.10) в точку hd
        q = q - np.array([-0.03, 0.115]) * H
        R = np.array([[cos(a), -sin(a)], [sin(a), cos(a)]])
        return q @ R.T + s.hd + V_(0, 0.040)

    def lico(s):
        return gladko(s.golova(PROFIL + BORODA + ZATYLOK))

    def boroda(s):
        return gladko(s.golova([(0.452, 0.405), (0.488, 0.350), (0.445, 0.300), (0.474, 0.265)] + BORODA + [(0.030, 0.420), (0.110, 0.300), (0.230, 0.270), (0.330, 0.380), (0.410, 0.415)]))

    def volosy(s):
        P = s.golova(VOLOSY)
        for i, a in ((7, 0.020), (8, 0.010), (9, 0.024), (10, 0.010), (11, 0.018), (6, 0.010)):
            P[i] = P[i] + V_(-abs(a), a * sin(21 * s.t + i))
        return gladko(P)

    def sheya(s):
        n, u = pr_(nap(s.nak)), nap(s.nak)
        return chlen([s.Sh - u * 0.03, s.hd + V_(0.0, 0.055)], [0.066, 0.060])


# ------------------------------------------------------------ рисование
def risuy(c, X, Y, m, ug, t, pr=0.5, ves=0.0, ruk=0.0, solnce=(0.55, -0.85)):
    """X, Y — середина доски на экране, m — точек в метре, ug — наклон доски (градусы экрана)."""
    F = Figura(t, pr, ves, ruk)
    c.save(), c.translate(float(X), float(Y)), c.rotate(float(ug)), c.scale(float(m), float(-m))
    a = math.radians(-ug)
    sx, sy = solnce[0] * cos(a) - solnce[1] * sin(a), solnce[0] * sin(a) + solnce[1] * cos(a)
    L = V_(sx, -sy) / math.hypot(sx, sy)  # к солнцу, в осях фигуры
    AA = dict(AntiAlias=True)
    B = c.getLocalClipBounds()

    def chast(p, tem, sred, kr="ffe0a0", w=0.013, vod=0.30):
        """Тёмная часть, тонкая тёплая кромка со стороны солнца, снизу слабый отсвет воды."""
        c.save(), c.clipPath(p, skia.ClipOp.kIntersect, True)
        c.drawPath(p, skia.Paint(Color=cv(kr), **AA))
        q = skia.Path(p)
        q.offset(float(-L[0] * w), float(-L[1] * w))
        b = p.getBounds()
        sh = skia.GradientShader.MakeLinear([skia.Point(b.centerX(), b.bottom()), skia.Point(b.centerX(), b.top())], [cv(sred), cv(tem)], [0, 1])
        c.drawPath(q, skia.Paint(Shader=sh, **AA))
        q2 = skia.Path(p)
        q2.offset(float(L[0] * 0.010), float(L[1] * 0.010 + 0.004))
        inv = skia.Path()
        inv.addRect(B), inv.addPath(q2), inv.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(inv, skia.Paint(Color=cv("38c0b8", vod), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.006, False), **AA))
        c.restore()

    T1, T2 = "1a1242", "2c1f5c"  # ткань
    K1, K2 = "94504e", "c67a62"  # кожа против света
    # --- доска: нос вправо, задран
    d = skia.Path()
    d.moveTo(-0.96, 0.020), d.cubicTo(-0.60, 0.006, 0.30, -0.004, 0.62, 0.018), d.cubicTo(0.84, 0.036, 0.97, 0.082, 1.045, 0.150)
    d.cubicTo(0.98, 0.050, 0.80, -0.022, 0.55, -0.044), d.cubicTo(0.10, -0.068, -0.60, -0.050, -0.93, -0.022), d.cubicTo(-0.99, -0.008, -0.99, 0.012, -0.96, 0.020), d.close()
    # палуба видна узкой полосой, борт под ней
    pal = skia.Path()
    pal.moveTo(-0.96, 0.020), pal.cubicTo(-0.60, 0.052, 0.10, 0.048, 0.50, 0.052), pal.cubicTo(0.80, 0.066, 0.95, 0.100, 1.045, 0.150), pal.cubicTo(0.97, 0.082, 0.84, 0.036, 0.62, 0.018), pal.cubicTo(0.30, -0.004, -0.60, 0.006, -0.96, 0.020), pal.close()
    sh = lambda C_, P_: skia.GradientShader.MakeLinear([skia.Point(-0.96, 0), skia.Point(1.045, 0)], [cv(x) for x in C_], P_)
    c.drawPath(d, skia.Paint(Shader=sh(["0c5c68", "0c5c68", "b88890", "c89890", "a01c34", "a01c34"], [0, 0.18, 0.181, 0.84, 0.841, 1]), **AA))
    c.drawPath(pal, skia.Paint(Shader=sh(["28b0b0", "28b0b0", "fff0d4", "fff0d4", "ff5058", "ff5058"], [0, 0.18, 0.181, 0.84, 0.841, 1]), **AA))
    c.save(), c.clipPath(d, skia.ClipOp.kIntersect, True)
    c.drawPath(d, skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=0.012, Color=cv("3c1c4c", 0.55), **AA)), c.restore()
    fin = skia.Path()
    fin.moveTo(-0.80, -0.034), fin.cubicTo(-0.86, -0.10, -0.92, -0.15, -0.97, -0.17), fin.cubicTo(-0.90, -0.12, -0.78, -0.10, -0.68, -0.044), fin.close()
    c.drawPath(fin, skia.Paint(Color=cv("10304c"), **AA))
    # тень фигуры на палубе
    c.save(), c.clipPath(pal, skia.ClipOp.kIntersect, True)
    for q_ in (F.za, F.pe):
        c.drawOval(skia.Rect.MakeLTRB(float(q_[0] - 0.16), -0.02, float(q_[0] + 0.24), 0.07), skia.Paint(Color=cv("3c1c4c", 0.55), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.012), **AA))
    c.restore()
    dz = 0.045  # стопы стоят на палубе
    c.save(), c.translate(0, dz - 0.02)
    # --- дальние части
    chast(F.stopa(F.za), K1, K2), chast(F.noga(F.T - V_(0.03, 0.01), F.kz, F.za), T1, T2), chast(F.podvorot(F.za, F.kz), "241a54", "3a2a70")
    chast(chlen([F.P2, F.E2, F.W2], [0.080, 0.056, 0.042]), T1, T2)
    g2 = math.degrees(math.atan2(*(F.W2 - F.E2)[::-1]))
    man = lambda E, W: chlen([W + un(E - W) * 0.022, W + un(W - E) * 0.012], [0.040, 0.040])
    chast(man(F.E2, F.W2), "8478b8", "c0b4e0", w=0.008), chast(F.kist(F.W2 + un(F.W2 - F.E2) * 0.045, g2 - 12, 1.0), K1, K2, w=0.009)
    chast(F.galstuk(), "5c1038", "8c1c48", w=0.008)
    # --- корпус
    chast(F.stopa(F.pe), K1, K2)
    chast(F.noga(F.T + V_(0.03, 0), F.kp, F.pe), T1, T2), chast(F.podvorot(F.pe, F.kp), "241a54", "3a2a70")
    chast(F.sheya(), K1, K2, w=0.008)
    chast(F.pidzhak(), T1, T2)
    chast(F.rubashka(), "7c70b0", "a89cd4", w=0.008)
    # --- голова
    chast(F.lico(), K1, K2, w=0.011), chast(F.boroda(), "2c1420", "4c2430", w=0.008, vod=0.12), chast(F.volosy(), "2c1420", "4c2430", w=0.012, vod=0.12)
    # ухо и бровь — чтобы профиль читался
    G = F.golova([(0.030, 0.560), (-0.035, 0.545), (-0.050, 0.470), (-0.010, 0.390), (0.030, 0.420), (0.045, 0.500)])
    chast(gladko(G), "a45a54", "d08468", w=0.006)
    e = F.golova([(0.330, 0.615), (0.435, 0.628)])
    c.drawLine(*map(float, e[0]), *map(float, e[1]), skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=0.010, StrokeCap=skia.Paint.kRound_Cap, Color=cv("160820"), **AA))
    # --- передняя рука
    chast(chlen([F.P1, F.E1, F.W1], [0.084, 0.058, 0.043]), T1, T2)
    g1 = math.degrees(math.atan2(*(F.W1 - F.E1)[::-1]))
    chast(man(F.E1, F.W1), "8478b8", "c0b4e0", w=0.008), chast(F.kist(F.W1 + un(F.W1 - F.E1) * 0.045, g1 - 6, 0.35), K1, K2, w=0.009)
    c.restore()
    # --- вода держит доску: заливает борт к хвосту, по краю пена
    x = np.linspace(-1.12, 0.62, 60)
    k = np.clip((0.62 - x) / 1.74, 0, 1)
    vz = -0.052 + 0.058 * k ** 1.3 + 0.012 * np.sin(9 * x + 15 * t) * (0.4 + k) + 0.006 * np.sin(23 * x + 27 * t)
    niz = vz - 0.13 * np.clip(np.sin(np.pi * k), 0, 1) ** 0.6
    w = skia.Path()
    w.addPoly([skia.Point(float(a_), float(b_)) for a_, b_ in zip(x, vz)] + [skia.Point(float(a_), float(b_)) for a_, b_ in zip(x[::-1], niz[::-1])], True)
    c.drawPath(w, skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0.02), skia.Point(0, -0.15)], [cv("58d8c8", 0.92), cv("0c8c98", 0.0)], [0.15, 1]), **AA))
    h = 0.010 + 0.034 * k ** 1.5
    pn = [(a_, b_ + h_ * (0.7 + 0.5 * math.sin(31 * a_ + 19 * t))) for a_, b_, h_ in zip(x, vz, h)] + [(a_, b_ - 0.55 * h_ * (0.8 + 0.5 * math.sin(26 * a_ + 23 * t))) for a_, b_, h_ in zip(x[::-1], vz[::-1], h[::-1])]
    c.drawPath(gladko(pn), skia.Paint(Color=cv("fffaf0", 0.97), **AA))
    c.restore()


if __name__ == "__main__":
    import sys
    s = skia.Surface(1500, 1000)
    c = s.getCanvas()
    c.clear(cv("38b0a8"))
    risuy(c, 420, 880, 430, 4, 0.3, pr=0.35, ruk=0.4)
    risuy(c, 1120, 880, 430, -6, 0.9, pr=0.95, ves=0.4, ruk=-0.5)
    s.makeImageSnapshot().save(sys.argv[1], skia.kPNG)
