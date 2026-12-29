"""Вид из кабинета шефа: та же вечерняя Москва, но внизу сразу видно реку: гранитная набережная с фонарями, мост с арками, катер со следом.
Картина кругом в тех же градусах, что gorod7.moskva: X — азимут (растёт влево), Y — высота."""
import math

import cv2
import numpy as np
import skia

import go, gorod7
from gorod7 import *

AZ0, EL0, K_ = gorod7.SKP
_N = {}
X = lambda az: (AZ0 - az) * K_
Y = lambda el: (EL0 - el) * K_
VODA = -1.75  # где начинается вода у дальнего берега


def _most(u):
    """Мост: u 0 у дальнего берега, 1 у ближнего. → азимут, верх проезжей части, высота над водой (градусы)."""
    return 99.0 + 25.0 * u ** 1.35, -1.15 - 5.4 * u ** 1.45 + 0.35 * math.sin(math.pi * u), 0.62 + 3.3 * u ** 1.3


def _put(P, zam=True):
    p = skia.Path()
    p.moveTo(*P[0])
    for q in P[1:]:
        p.lineTo(*q)
    if zam:
        p.close()
    return p


def _fonar(c, x, y, h, w=3.0, k=1.0):
    """Фонарь: столб с шаром, ореол. y — низ."""
    c.drawLine(x, y, x, y - h, pt("241c40", 1, w))
    c.drawLine(x + w * 0.3, y, x + w * 0.3, y - h, pt("d8a880", 0.6, w * 0.3))
    c.drawCircle(x, y - h, 9 * k * w, pt("ffb860", 0.22, blur=4 * k * w)), c.drawCircle(x, y - h, 4.2 * k * w, pt("ffc878", 0.45, blur=1.6 * w)), c.drawCircle(x, y - h, 1.7 * w, pt("fff4d0"))


def reka():
    """→ (картина, skp)."""
    if "r" in _N:
        return _N["r"]
    im = gorod7.moskva(1.0, False)[0].copy()
    h, w = im.shape[:2]
    yv = int(Y(VODA))
    # вода: перевёрнутый город, сплющенный и смазанный вниз
    n = h - yv
    src = im[yv - 40 - int(n / 0.62) if yv - 40 - int(n / 0.62) > 0 else 0 : yv - 40][::-1]
    m = cv2.resize(src, (w, max(1, int(len(src) * 0.62))), interpolation=cv2.INTER_AREA)[:n]
    if len(m) < n:
        m = np.concatenate([m, np.repeat(m[-1:], n - len(m), 0)])
    m = cv2.GaussianBlur(m, (0, 0), sigmaX=2.0, sigmaY=11).astype("f4")
    q = rnd(8)
    yy = np.arange(n)
    dx = (np.sin(yy * 0.55) * 1.2 + np.sin(yy * 0.23 + 1) * 2.2 + np.sin(yy * 0.09) * 3.5) * (0.4 + yy / n * 3.0)
    gx, gy = np.meshgrid(np.arange(w, dtype="f4"), yy.astype("f4"))
    m = cv2.remap(m, gx + dx[:, None].astype("f4"), gy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a, b = np.array([104, 66, 132], "f4"), np.array([16, 26, 74], "f4")
    k = np.clip(yy / (8.5 * K_), 0, 1)[:, None, None] ** 0.7
    im[yv:] = np.clip(m * (0.62 - 0.30 * k) + (a + (b - a) * k) * (0.50 + 0.20 * k), 0, 255).astype("u1")
    A = np.dstack([im, np.full((h, w), 255, "u1")]).copy()
    sf = skia.Surface(A, colorType=skia.kRGBA_8888_ColorType)
    c = sf.getCanvas()
    # рябь: короткие чёрточки, ближе — крупнее
    for _ in range(5200):
        d = q.random() ** 1.6 * 13.0
        s = 0.35 + d * 0.32
        x, y = q.uniform(0, w), Y(VODA - 0.06 - d)
        L = q.uniform(7, 26) * s
        t = q.random()
        c.drawPath(_put([(x, y), (x + L * 0.5, y - 0.9 * s), (x + L, y), (x + L * 0.5, y + 0.9 * s)]), pt("cfd4ff" if t < 0.45 else "ffb890" if t < 0.62 else "0c1238", q.uniform(0.10, 0.30) if t < 0.62 else q.uniform(0.15, 0.40)))
    # дальний берег: гранитная стенка, фонари и их дорожки в воде
    y0, y1 = Y(-1.12), Y(VODA)
    for az in np.arange(26, 150, 0.92):
        x = X(az)
        y = y1 + 2
        for j in range(15):  # дорожка: рваные мазки прямо под фонарём, вниз
            r = 1 - j / 15
            c.drawPath(rr(x - (2.0 + 0.55 * j) + 2.4 * math.sin(j * 1.9 + az), y, 4.0 + 1.1 * j, 3.6, 1.8), pt("ffc878", 0.62 * r ** 1.2))
            y += 5.6 + 0.35 * j
    c.drawRect(skia.Rect.MakeLTRB(0, y0, w, y1), pt(sh=lin(0, y0, 0, y1, ["9c7c94", "5a4672", "2c2450"])))
    for i in range(int(w / 26)):
        c.drawLine(26 * i, y0 + 4, 26 * i, y1, pt("2c2450", 0.45, 1.2))
    c.drawRect(skia.Rect.MakeLTRB(0, y0 - 2, w, y0 + 3), pt("ffd8a0", 0.9)), c.drawRect(skia.Rect.MakeLTRB(0, y1 - 1.5, w, y1 + 2.5), pt("0c1034", 0.8))
    for az in np.arange(26, 150, 0.92):
        _fonar(c, X(az), y0, 17, 1.7, 1.1)
    # мост
    U_ = np.linspace(0, 1, 121)
    M = np.array([_most(u) for u in U_])
    pts = lambda e: [(X(z[0]), Y(z[1] - e * z[2])) for z in M]
    otr = pts(1.0) + [(X(z[0]), Y(z[1] - 1.9 * z[2])) for z in M][::-1]
    c.drawPath(_put(otr), pt("0c1034", 0.42, blur=5))  # отражение
    ver, niz = pts(0.0), pts(1.0)
    OP = [0.0, 0.17, 0.34, 0.53, 0.75, 1.0]
    body = _put(ver + niz[::-1])
    for i in range(5):  # арки
        z = np.array([_most(OP[i] + (OP[i + 1] - OP[i]) * v) for v in np.linspace(0.085, 0.915, 40)])
        v = np.linspace(-1, 1, 40)
        D = [(X(z[j][0]), Y(z[j][1] - z[j][2] * (0.30 + 0.72 * abs(v[j]) ** 2.6))) for j in range(40)]
        N_ = [(X(z[j][0]), Y(z[j][1] - z[j][2] * 1.04)) for j in range(40)]
        body = skia.Op(body, _put(D + N_[::-1]), skia.PathOp.kDifference_PathOp)
    x0, x1 = X(M[-1][0]), X(M[0][0])
    c.drawPath(body, pt(sh=lin(x0, 0, x1, 0, ["e0a888", "b88494", "8c6c90"])))
    for e, col, al, ww in ((0.03, "fff0c8", 1.0, 0.045), (0.16, "5c3c60", 0.75, 0.035), (0.21, "ffd0a0", 0.45, 0.02)):  # карниз
        for i in range(120):
            p, r = M[i], M[i + 1]
            c.drawLine(X(p[0]), Y(p[1] - e * p[2]), X(r[0]), Y(r[1] - e * r[2]), pt(col, al, max(1.0, ww * p[2] * K_)))
    c.save(), c.clipPath(body, True)
    for i in range(5):  # тень внутри арок у опор и блики фонарей на камне
        for u, sd in ((OP[i], 1), (OP[i + 1], -1)):
            z = _most(u)
            xx = X(z[0])
            c.drawCircle(xx, Y(z[1] - 0.95 * z[2]), 0.5 * z[2] * K_, pt("3a2450", 0.45, blur=0.12 * z[2] * K_))
    c.restore()
    for u in np.linspace(0.03, 0.97, 13) ** 0.92:
        z = _most(u)
        _fonar(c, X(z[0]), Y(z[1]), 0.62 * z[2] * K_, max(1.3, 0.050 * z[2] * K_), 0.9)
        y = Y(z[1] - 1.06 * z[2])
        for j in range(12):
            c.drawPath(rr(X(z[0]) - (0.05 + 0.012 * j) * z[2] * K_ + 2.5 * math.sin(j * 2.1 + u * 9), y, (0.10 + 0.024 * j) * z[2] * K_, 0.05 * z[2] * K_ + 1, 2), pt("ffc070", 0.42 * (1 - j / 12)))
            y += 0.105 * z[2] * K_ + 2
    for i, u in enumerate(np.linspace(0.05, 0.98, 17)):  # машины
        z = _most(u)
        c.drawCircle(X(z[0]), Y(z[1] + 0.05 * z[2]), max(1.6, 0.045 * z[2] * K_), pt("ff5048" if i % 2 else "fff4d8", 0.95))
    # ближний берег: гранитный парапет и крупные фонари
    pb = lambda az: -9.1 - 0.035 * (az - 80) + 0.0006 * (az - 95) ** 2
    AZ = np.linspace(20, 150, 200)
    T = [(X(a_), Y(pb(a_))) for a_ in AZ]
    c.drawPath(_put(T + [(X(150), h), (X(20), h)]), pt("1c1a40"))
    c.drawPath(_put(T + [(p[0], p[1] + 34) for p in T[::-1]]), pt(sh=lin(0, Y(-9), 0, Y(-10.6), ["c89c98", "74587c", "3a2c58"])))
    c.drawPath(_put([(p[0], p[1] - 5) for p in T] + [(p[0], p[1] + 5) for p in T[::-1]]), pt("ffe0b8"))
    for a_ in np.arange(21, 150, 3.4):
        c.drawRect(skia.Rect.MakeXYWH(X(a_) - 9, Y(pb(a_)) - 9, 18, 46), pt("a88494")), c.drawRect(skia.Rect.MakeXYWH(X(a_) - 11, Y(pb(a_)) - 13, 22, 6), pt("ffe8c8"))
    for a_ in np.arange(22.7, 150, 6.8):
        _fonar(c, X(a_), Y(pb(a_)) + 2, 96, 5.0, 0.9)
    sf.flushAndSubmit()
    im = cv2.GaussianBlur(A[..., :3], (0, 0), 0.7)
    _N["r"] = im, gorod7.SKP
    return _N["r"]


def okno(v, t=0.0, up=5.0, turn=0.0, zoom=1.0, soft=2.0, kater=(112.0, -4.9, -1.1), k_=1.0):
    """Как gorod7.okno, но с рекой. По воде идёт катер: kater — (азимут, высота, градусов в секунду)."""
    E, A, f, r = v
    n = np.asarray(A, "f8") - np.asarray(E, "f8")
    az, el = math.atan2(n[1], n[0]) + math.radians(turn), math.atan2(n[2], math.hypot(n[0], n[1])) + math.radians(up)
    E2 = np.array([E[0], E[1], 6.0])
    A2 = E2 + 10 * np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])

    def over(c, *a):
        kk = c.getTotalMatrix().getScaleX()
        w = go.View(E2, A2, f * zoom, int(round(1080 * kk)), int(round(1920 * kk)), r)

        # картина ложится по направлениям взгляда: у gorod7 ниже горизонта — ровная вода без берегов
        ww, hh = w.W, w.H
        im, (a0_, e0_, kp) = reka()
        gx, gy = np.meshgrid((np.arange(ww, dtype="f4") + 0.5 - ww / 2) / w.F, -(np.arange(hh, dtype="f4") + 0.5 - hh / 2) / w.F)
        R = w.R.astype("f4")
        dx, dy, dz = (R[0, i] * gx + R[1, i] * gy + R[2, i] for i in range(3))
        mx = (a0_ - np.degrees(np.arctan2(dy, dx))) * kp
        my = (e0_ - np.degrees(np.arctan2(dz, np.hypot(dx, dy)))) * kp
        pic = cv2.remap(im, mx.astype("f4"), my.astype("f4"), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if soft:
            pic = cv2.GaussianBlur(pic, (0, 0), max(0.3, 0.5 * soft * kk))
        c.save(), c.scale(1 / kk, 1 / kk)
        c.drawImage(skia.Image.fromarray(np.dstack([pic, np.full((hh, ww), 255, "u1")]).copy(), colorType=skia.kRGBA_8888_ColorType), 0, 0)
        c.restore()

        def P(az_, el_):
            a_, e_ = math.radians(az_), math.radians(el_)
            d = w.R @ np.array([math.cos(e_) * math.cos(a_), math.cos(e_) * math.sin(a_), math.sin(e_)])
            return (540 + w.F / kk * d[0] / d[2], 960 - w.F / kk * d[1] / d[2]) if d[2] > 0.05 else None

        a0, e0, sp = kater
        a_ = a0 + sp * t
        p, p2 = P(a_, e0), P(a_ + 1.0, e0)
        if p is None or p2 is None:
            return
        g = math.hypot(p2[0] - p[0], p2[1] - p[1])  # точек кадра в градусе
        nap = 1.0 if sp < 0 else -1.0  # плывёт вправо, если азимут убывает
        c.save(), c.translate(*p), c.rotate(math.degrees(math.atan2(p[1] - p2[1], p[0] - p2[0]))), c.scale(g * nap * k_, g * k_)
        # след: два уса и пена
        for s in (-1, 1):
            c.drawPath(_put([(1.05, 0.06), (-6.5, 0.10 + s * 0.62 + 0.25), (-6.5, 0.10 + s * 0.62 + 0.34), (0.8, 0.12)]), skia.Paint(AntiAlias=True, Shader=lin(1.0, 0, -6.5, 0, [C("ffffff", 0.75), C("c8d0ff", 0.0)])))
        c.drawPath(_put([(-0.95, 0.02), (-7.0, 0.05), (-7.0, 0.42), (-0.9, 0.17)]), skia.Paint(AntiAlias=True, Shader=lin(-0.9, 0, -7.0, 0, [C("f4f6ff", 0.85), C("c8d0ff", 0.0)])))
        for i in range(10):
            x_ = -1.1 - 0.55 * i - 0.25 * math.sin(t * 5 + i)
            c.drawPath(ell(x_, 0.12 + 0.03 * i * math.sin(i * 2.3), 0.16 + 0.02 * i, 0.035), pt("ffffff", 0.55 * (1 - i / 10)))
        # отражение, корпус, окна, огни
        c.drawPath(_put([(-1.0, 0.12), (1.15, 0.12), (0.8, 0.52), (-0.9, 0.52)]), pt("ffc070", 0.30, blur=0.06))
        c.drawPath(_put([(-1.05, -0.12), (1.35, -0.17), (1.02, 0.14), (-0.95, 0.14)]), pt("f4f0ff")), c.drawPath(_put([(-1.0, 0.03), (1.16, 0.03), (1.02, 0.14), (-0.95, 0.14)]), pt("c83c4c"))
        c.drawPath(rr(-0.80, -0.44, 1.35, 0.32, 0.05), pt("dcd4f0")), c.drawPath(rr(-0.86, -0.50, 1.50, 0.08, 0.03), pt("ffffff"))
        for i in range(5):
            c.drawPath(rr(-0.72 + 0.25 * i, -0.37, 0.18, 0.17, 0.03), pt("ffd070"))
        c.drawPath(rr(0.05, -0.76, 0.42, 0.27, 0.05), pt("e8e0f8")), c.drawPath(rr(0.24, -0.71, 0.18, 0.13, 0.02), pt("8cc4ff"))
        c.drawLine(-0.35, -0.50, -0.35, -0.95, pt("dcd4f0", 1, 0.04)), c.drawCircle(-0.35, -0.97, 0.06, pt("ff5048")), c.drawCircle(1.30, -0.16, 0.05, pt("a0ffb0"))
        c.restore()
        # вода живёт: огоньки мерцают
        q = rnd(23)
        for i in range(90):
            a1, e1, ph = a0 + q.uniform(-24, 24), -2.1 - 6.4 * q.random() ** 1.3, q.random()
            z = max(0.0, math.sin(2 * math.pi * (t * (0.7 + 0.6 * ph) + ph))) ** 3
            u = P(a1, e1)
            if u is None or z < 0.05:
                continue
            L = g * (0.10 - 0.035 * e1)
            c.drawPath(ell(u[0], u[1], L, max(0.9, L * 0.11)), pt("ffe0b0" if i % 3 else "e8ecff", 0.75 * z))

    return gorod7.okno(v, gorod7.moskva(2.0, False), up, soft=0.5, over=over, turn=turn, zoom=zoom)


def kab(v, t=0.0, soft=2.4):
    """Окно кабинета, как его видят все сцены там."""
    return okno(v, t, 1.0, turn=8, zoom=0.80, soft=soft, kater=(101.0 - 0.5 * (t % 40), -4.6, 0.0))


if __name__ == "__main__":
    import sys

    im, _ = reka()
    cv2.imwrite(sys.argv[1], im[int(Y(18)) : int(Y(-14)), int(X(125)) : int(X(75))][..., ::-1])
