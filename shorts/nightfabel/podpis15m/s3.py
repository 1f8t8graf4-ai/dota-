"""«Я дал тебе три секунды»: кулак пробивает полосы, счёт на пальцах, домик вдребезги."""
from kit import *
from lands import house
import s2

T3, T2, T1, T0, HIT = 236, 247, 257, 266, 273
COL = {3: ("27c4b4", "0f7f86", "073a4a", "7ff0dc"), 2: ("ffc23a", "ee7a26", "7a2620", "ffe79a"), 1: ("ff6a4a", "d0213c", "560a2e", "ffb09a")}


def shards(c, f, f0, key, fn, x0, y0, n=16):
    """Прошлая картинка разлетается осколками от удара в (x0, y0)."""
    im = cached(key, W, H, fn)
    q = rnd(77)
    a = np.sort((np.arange(n) + q.uniform(-0.3, 0.3, n)) * 2 * pi / n)
    t = max(0.0, f - f0)
    for ring in (0, 1):
        for i in range(n):
            a0, a1 = a[i], a[(i + 1) % n] + (2 * pi if i == n - 1 else 0)
            r0, r1 = (0, 430) if ring == 0 else (430, 1700)
            j = 0.5 * (a0 + a1) if ring else a0
            P = [(x0 + r * cos(b), y0 + r * sin(b)) for r, b in ((r0, a0), (r1, a0), (r1, a1), (r0, a1))]
            mx, my = np.mean([p[0] for p in P]), np.mean([p[1] for p in P])
            d = 0.5 * (a0 + a1)
            v = q.uniform(70, 130) * (1.25 if ring == 0 else 0.9)
            dx, dy = v * t * cos(d), v * t * sin(d) + 3.2 * t * t
            z = 1 + 0.05 * t
            c.save()
            c.translate(mx + dx, my + dy)
            c.rotate(q.uniform(-14, 14) * t)
            c.scale(z, z)
            c.translate(-mx, -my)
            p = poly(P)
            if t > 0:
                c.drawPath(p, pt("fff6e4", 1, 9))
            with clip(c, p):
                c.drawImage(im, 0, 0, SAMP)
            c.restore()


def ask(c, f):
    """Картинка дрожит и трескается: сейчас сквозь неё пройдёт кулак."""
    k = k01(f, 197.5, 206)
    if k <= 0:
        return s2.ask(c, f)
    a = 11 * k * k
    c.save()
    c.translate(540 + a * sin(f * 9.1), 960 + a * cos(f * 7.3))
    c.rotate(0.5 * k * sin(f * 8))
    c.scale(1 + 0.03 * k, 1 + 0.03 * k)
    c.translate(-540, -960)
    s2.ask(c, f)
    q = rnd(77)
    n = 16
    A = np.sort((np.arange(n) + q.uniform(-0.3, 0.3, n)) * 2 * pi / n)
    x0, y0 = 540, 1130
    for i, t in enumerate(A):
        j = out(f, 198 + (i * 5 % 7) * 0.5, 205, 2)
        L = 1500 * j
        if L < 8:
            continue
        g = rnd(i, 9)
        r = np.concatenate([[0], np.cumsum(g.uniform(60, 210, 14))])
        w = np.concatenate([[0], g.uniform(-30, 30, 14)])
        m = int(np.searchsorted(r, L))
        r_, w_ = np.append(r[:m], L), np.append(w[:m], np.interp(L, r, w))
        P = [(x0 + z * cos(t) - v * sin(t), y0 + z * sin(t) + v * cos(t)) for z, v in zip(r_, w_)]
        c.drawPath(poly([(x + 5, y + 7) for x, y in P], False), pt("120a24", 0.55, 12))
        c.drawPath(poly(P, False), pt("fffaf0", 1, 4 + 5 * k))
        if i % 2 and L > 520:  # ветка
            b = P[min(3, len(P) - 1)]
            e = t + (0.5 if i % 4 == 1 else -0.5)
            u_ = min(1, (L - 520) / 500) * 260
            c.drawPath(poly([b, (b[0] + 0.5 * u_ * cos(e + 0.2), b[1] + 0.5 * u_ * sin(e + 0.2)), (b[0] + u_ * cos(e), b[1] + u_ * sin(e))], False), pt("fffaf0", 1, 4))
    j = k01(f, 201, 205.5)
    for i in range(int(n * j)):
        p = [(x0 + 430 * cos(A[i]), y0 + 430 * sin(A[i])), (x0 + 430 * cos(A[(i + 1) % n]), y0 + 430 * sin(A[(i + 1) % n]))]
        c.drawPath(poly(p, False), pt("fffaf0", 1, 7))
    z = out(f, 198, 205.8, 2)
    c.drawPath(star(x0, y0, 30 + 120 * z, 9, 4, 0.5), pt("fff3cf"))
    c.drawPath(star(x0, y0, 16 + 70 * z, 9, 6, 0.5), pt("27c4b4"))
    c.restore()


def digit(c, s, x, y, size, col, line, a=1.0):
    text(c, s, x, y + size * 0.355, size, RUSSO(), pt(col, a))
    text(c, s, x, y + size * 0.355, size, RUSSO(), pt(line, a * 0.8, 6))


def bg(c, n, f, k=1.0):
    A, B, D, L = COL[n]
    P = ell(540, 1000, 1500 * k)
    with clip(c, P):
        c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 860, 1250, [A, B, D], [0, 0.55, 1])))
        for i in range(12):
            t = i * pi / 6 + f * 0.012
            c.drawPath(poly([(540, 860), (540 + 1900 * cos(t), 860 + 1900 * sin(t)), (540 + 1900 * cos(t + 0.26), 860 + 1900 * sin(t + 0.26))]), pt(L, 0.13))
        grain(c, skia.Rect.MakeWH(W, H), L, 0.10, 1.4, 6, 0.9)
    if k < 1:
        c.drawPath(P, pt(L, 1, 26))


def pose(f):
    """Какой рисунок руки сейчас."""
    S = [(T3 - 1.6, "zero-three", 4, "three"), (T2 - 1.2, "three-two", 3, "two"), (T1 - 1.2, "two-one", 3, "one"), (T0 - 4.4, "one-zero", 3, "zero")]
    n = "zero"
    for t, a, m, b in S:
        if f >= t:
            i = int((f - t) / 0.8)
            n = f"{a}-{i + 1}" if i < m else b
    return "c-" + n


def count(c, f):
    st = 3 if f < T2 else 2 if f < T1 else 1
    t = {3: 206, 2: T2, 1: T1}[st]
    if st < 3 and f < t + 4:
        bg(c, st + 1, f)
        bg(c, st, f, out(f, t - 0.6, t + 4, 2))
    else:
        bg(c, st, f)
    bump = max(spring(f, a, 0.8, 0.24) * b for a, b in ((215, 0.6), (220, 0.7), (229, 0.8), (T3, 1.3), (T2, 1), (T1, 1), (T0 - 3, 1)) if f >= a) if f >= 215 else 0
    # огромная цифра
    if f >= T3 - 1:
        s = back(f, t if st < 3 else T3 - 1, (t if st < 3 else T3 - 1) + 6, 2.4)
        with at(c, 540, 770, s, -5 + 5 * (st == 2)):
            digit(c, str(st), 22, 26, 1620, "120a24", "120a24", 0.22)
            digit(c, str(st), 0, 0, 1620, COL[st][3], "ffffff", 0.92)
    # кольцо-таймер
    r = 474 * (1 + 0.03 * bump)
    full_ = k01(f, 212, T3 - 1) if f < T3 else 1 - k01(f, T3, HIT)
    R = skia.Rect.MakeLTRB(540 - r, 800 - r, 540 + r, 800 + r)
    if f > 211:
        c.drawPath(ell(540, 800, r), pt("0a0a20", 0.30, 40))
        for i in range(60):
            a = i * pi / 30
            q0 = r - (52 if i % 5 else 74)
            c.drawLine(540 + q0 * sin(a), 800 - q0 * cos(a), 540 + (r - 32) * sin(a), 800 - (r - 32) * cos(a), pt("ffffff", 0.85 if i % 5 == 0 else 0.45, 9 if i % 5 == 0 else 5))
        p = skia.Path()
        p.addArc(R, -90, 359.9 * full_)
        c.drawPath(p, pt("ffffff", 1, 40))
        a = 2 * pi * full_
        c.drawCircle(540 + r * sin(a), 800 - r * cos(a), 36, pt("ffffff"))
        c.drawCircle(540 + r * sin(a), 800 - r * cos(a), 18, pt("e01f2d"))
    for a, s in ((215, 3), (220, 4), (229, 5), (T3, 6), (T2, 7), (T1, 8), (T0 - 3, 9)):
        if a <= f < a + 4:
            lines_burst(c, 540, 930, 420 + 60 * (f - a), 1500, 26, "ffffff", 0.55 * (1 - (f - a) / 4), s, 0.012)
    up = back(f, 205, 214, 1.5)
    jab = max([0.0] + [out(f, a - 1.6, a, 2) * (1 - io_(f, a + 0.6, a + 4.4)) * g for a, g in ((215, 0.8), (220, 0.9), (229, 1.25)) if a - 1.6 < f < a + 4.4])
    x = 540 + 6 * sin(f * 0.3)
    hand(c, pose(f), x, 2500 - 1150 * up + 150 * jab, 0.76 * (1 + 0.06 * bump + 0.30 * jab), 2.5 * sin(f * 0.21) - 5 * bump - 6 * jab, shadow=(26, 34, 26, 0.35))
    if f < 216:
        shards(c, f, 206, "askshot", lambda q: s2.ask(q, 206.0), 540, 1130)
        n = f - 206
        if n < 4:
            c.drawPath(star(540, 1130, 200 + 420 * out(n, 0, 3), 16, 9, 0.5), pt("fff3cf", 1 - k01(n, 1, 4)))


# ------------------------------------------------------------ кулак по домику
def piece(c, k):
    """Кусок домика по номеру."""
    q = rnd(k, 5)
    if k < 2:
        obj(c, poly([(-110, -30), (96, 14), (110, 40), (-96, 16)]), lin(-100, 0, 100, 0, ["ff6a4a", "a8263e"]), line="6d1a34", lw=4)
    elif k < 12:
        w = q.uniform(60, 130)
        obj(c, poly([(-w / 2, -11), (w / 2, -13), (w / 2 + 9, 9), (-w / 2 - 6, 12)]), lin(0, -12, 0, 12, ["fff4da", "e0b896"]), line="9a5a5a", lw=3)
    elif k < 24:
        obj(c, rr(-17, -11, 34, 22, 3), lin(0, -11, 0, 11, ["f0806a", "a03a3f"]))
    elif k == 24:
        obj(c, rr(-34, -56, 68, 112, 8), lin(-34, 0, 34, 0, ["2fa49a", "1c6f74"]), line="123c48", lw=4)
        c.drawCircle(20, 6, 6, pt("ffd23c"))
    else:
        c.drawCircle(0, 0, q.uniform(6, 11), pt("ff5f7a" if k % 2 else "3fa25c"))


def pane(c, x, y, s, r=0.0, a=1.0):
    """Окошко домика: оно же потом окно банка."""
    with at(c, x, y, s, r):
        c.drawRect(skia.Rect.MakeLTRB(-31, -55, 31, 55), pt(sh=lin(0, -55, 0, 55, ["ffe89a", "ffb648"])))
        c.drawRect(skia.Rect.MakeLTRB(-31, -55, 31, 55), pt("ffffff", 1, 7, cap=False))
        c.drawLine(0, -55, 0, 55, pt("ffffff", 1, 4.4, cap=False))
        c.drawLine(-31, -14, 31, -14, pt("ffffff", 1, 4.4, cap=False))


def smash(c, f):
    n = f - HIT
    q = spring(f, HIT, 1.8, 0.30)
    slow = n if n < 2.4 else 2.4 + (n - 2.4) * 0.55  # после удара время вязнет
    c.save()
    c.translate(W / 2 + 22 * q * sin(f * 9), 960 + 30 * q)
    z = 1.02 + 0.08 * out(f, T0, HIT) + (0.10 * exp(-n / 3) if n >= 0 else 0)
    c.rotate(-1.8 * q)
    c.scale(z, z)
    c.translate(-W / 2, -960)
    c.drawRect(skia.Rect.MakeLTRB(-150, -150, W + 150, H + 150), pt(sh=rad(560, 1100, 1300, ["ffe27a", "ffab2e", "e5542a", "7a1a2e"], [0, 0.30, 0.68, 1])))
    lines_burst(c, 560, 1240, 360, 2200, 30, "fff0b0", 0.42, 15, 0.034, f * 0.02)
    lines_burst(c, 560, 1240, 480, 2300, 24, "a8262e", 0.45, 16, 0.028, -f * 0.015)
    c.drawPath(poly([(-150, 1350), (W + 150, 1350), (W + 150, 2100), (-150, 2100)]), pt(sh=lin(0, 1350, 0, 2000, ["9a4a34", "5a2430", "2a0f24"])))
    for i in range(6):
        y = 1378 + i * i * 17 + i * 20
        c.drawPath(curve([(-150, y), (300, y + 8), (760, y - 6), (W + 150, y + 4)]), pt("c26a42", 0.35, 5 + i))
    c.drawLine(-150, 1352, W + 150, 1352, pt("ffc08a", 0.95, 7))
    d = in_(f, T0 + 3.4, HIT, 2.2)
    w = back(f, T0 - 3, T0 + 3.4, 1.2)  # замах: кулак уходит вверх, потом вниз
    fx, fy = mix(-190 - 60 * w, 0, d), mix(-700 - 150 * w, 0, d)
    if n >= 0:
        fx, fy = 0, -8 * abs(q)
    fx -= 900 * in_(f, 276.5, 283, 2)
    fy -= 500 * in_(f, 276.5, 283, 2)
    c.drawPath(ell(560 + 60 * (1 - d) * (n < 0), 1420, 330, 34), pt("2a0a1c", 0.55, blur=8))
    if n < 0:  # тень кулака накрывает домик
        c.drawPath(ell(560, 1420, mix(760, 420, d), mix(120, 60, d)), pt("2a0a1c", 0.18 + 0.4 * d, blur=20))
    if n < 0:
        with at(c, 560 + 5 * sin(f * 5) * d, 1412, 1.28, 0, 1.28 * (1 - 0.05 * d)):
            house(c)
    else:
        z = out(n, 0, 1.8, 2) * (1 - in_(n, 1.8, 5, 1.6))
        if z > 0.02:
            c.drawPath(star(560, 1330, 830 * z, 19, 23, 0.46), pt("fff3cf"))
        k = out(n, 0, 6)
        for w, r in ((30, 1.0), (10, 1.2)):
            c.drawPath(ell(560, 1410, (240 + 800 * k) * r, (60 + 220 * k) * r), pt("fff3cf", 1 - k, w * (1 - 0.7 * k)))
        g = rnd(31)
        for i in range(12):
            a = g.uniform(-pi, 0)
            rr_ = 120 + 520 * out(n, 0, 9) * g.uniform(0.5, 1)
            c.drawPath(ell(560 + rr_ * cos(a) * 1.15, 1400 + rr_ * sin(a) * 0.35, 70 * (1 - 0.6 * k01(n, 2, 10)) + 20), pt("ffe2b8", 0.75 * (1 - k01(n, 3, 10))))
    c.save()
    c.translate(640 + fx, 1400 + fy)
    c.rotate(33 - 22 * (1 - d))
    hand(c, "slam", 0, 0, 0.98 * (1 if n < 0 else 1 + 0.03 * q), 0)
    c.restore()
    if n >= 0:
        g = rnd(41)
        for i in range(31):
            a = -pi / 2 + g.uniform(-1.45, 1.45)
            v = g.uniform(90, 230)
            x = 560 + g.uniform(-90, 90) + v * slow * cos(a) * 0.86
            y = 1330 + g.uniform(-120, 40) + v * slow * sin(a) + 9 * slow * slow
            with at(c, x, y, g.uniform(1.1, 1.9) * (1 + 0.05 * slow), g.uniform(-60, 60) * slow + i * 37):
                piece(c, i)
    c.restore()
    if n >= 0:  # окошко летит в камеру
        k = in_(f, HIT + 1.5, 283, 2.6)
        pane(c, mix(mix(640, 800, out(n, 0, 5)), 540, k), mix(mix(1250, 700, out(n, 0, 5)), 960, k), mix(1.9, 19.2, k), 26 * (1 - k) * out(n, 0, 3))
    if 0 <= n < 1:
        c.drawRect(skia.Rect.MakeWH(W, H), pt("fff6e0", 0.75))
