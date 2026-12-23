"""Ролик 2, начало с середины действия: мусоровоз, пресс, «Давит!», отмотка к полумиллиону, подпись."""
import copy
from lib import *
import night, mixkit as K, musor as Mu
from musor import F0, HW, ZC, DEEP

# ------------------------------------------------------------ время слов (черновой голос)
SLAM = 1.92  # плита упала
PUSH = 5.20  # «Давит!»
YP = [(0.0, 0.32), (2.22, 0.32), (2.40, 1.00), (2.66, 1.02), (2.84, 1.66), (3.36, 1.70), (PUSH, 1.90), (PUSH + 0.13, 2.16), (7.80, 2.38)]  # лицо плиты по ходу кузова
T2, T3, T4, DUR = 3.36, 7.86, 11.36, 14.28
V, XL, Y0 = 5.5, -3.6, 118.0


# ------------------------------------------------------------ утро
def dawnsky():
    w, h, k = 5760, 1360, 16.0
    a = np.zeros((h, w, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    X, Y = (lambda az: ((180.0 - az) % 360) * k), (lambda el: (80 - el) * k)
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, Y(80), 0, Y(0), ["3a5cc0", "5a86e0", "94b4f4", "ffd6b8", "ffb074", "ff9a5c"], [0, 0.45, 0.70, 0.88, 0.965, 1])))
    sx, sy = X(-89.0), Y(8.5)
    for r, al in ((420, 0.10), (270, 0.16), (165, 0.24)):
        c.drawCircle(sx, sy, r, pt("fff0c0", al))
    q = rnd(12)
    for i in range(52):
        x, el, L = q.uniform(0, w), q.uniform(6, 34), q.uniform(200, 640)
        y, t = Y(el), q.uniform(10, 24)
        col = "ffe4d0" if el < 16 else "f0d8f4"
        for dx, dy, l in ((0, 0, 1), (q.uniform(-0.3, 0.3), -0.9, 0.55), (q.uniform(-0.3, 0.3), 0.9, 0.62)):
            for o in (-w, 0, w):
                c.drawPath(rr(o + x + dx * L - L * l / 2, y + dy * t - t / 2, L * l, t, t / 2), pt(col, 0.55))
    c.drawCircle(sx, sy, 92, pt("fffbe6"))
    c.drawRect(skia.Rect.MakeLTRB(0, Y(0), w, h), pt("ff9a5c"))
    s.flushAndSubmit()
    return a[..., :3].copy(), (180.0, 80.0, k)


_D = {}


def dawn():
    """Та же улица, но рассвет: солнце в конце проспекта, низко."""
    if "pl" in _D:
        return _D["pl"]
    d = night.street()
    Mu.init()
    p = copy.copy(d["pl"])
    p.SK, p.sk = dawnsky()
    p.sk = np.array(p.sk, "f8")
    a, e = rad_(-89.0), rad_(12.0)
    p.L = np.array([cos(e) * cos(a), cos(e) * sin(a), sin(e)])
    p.fog = np.array([255, 186, 140, 40.0, 210.0, 0.55, 46.0], "f8")
    p.tn = np.array([1.42, 1.10, 1.00])
    p.EV = np.clip(p.EV.astype("f8") * [1.0, 1.05, 1.35] + [18, 14, 26], 0, 255).astype("u1") if p.EV.shape[-1] == 3 else p.EV
    p.bias = 0.03
    p.gt = p.gt.copy()
    p.gt[3] = 0.72
    _D["pl"] = p
    return p


def truck(t):
    """Где машина: едет по проспекту, кузов чуть покачивает."""
    return T_(XL, Y0 + V * t, 0.012 * sin(t * 17) * sin(t * 5.1)) @ R_("y", 0.35 * sin(t * 6.3)) @ R_("x", 0.22 * sin(t * 9.1 + 1))


yp = lambda t: key1(t, YP)
JERK = [(SLAM, 1.0), (2.40, 0.6), (2.84, 0.8), (PUSH + 0.10, 1.0)]


def crowat(t):
    """Место вороны, взмах, клюв."""
    p0 = np.array([-0.300, 1.985, F0 + 0.850])
    if t < 1.40:
        n = 0.0
        for a in (0.10, 0.44):
            n += 54 * max(0.0, 1 - abs(t - a - 0.07) / 0.10)
        yaw = 34 - 50 * io_(t, 0.60, 0.72) + 6 * sin(t * 9) * (t > 0.7)
        op = 1.0 if 0.80 < t < 1.18 and (t < 0.96 or t > 1.02) else 0.0
        hop = 0.02 * max(0.0, sin((t - 0.80) * 26)) * (0.80 < t < 1.16)
        cr = -0.03 * io_(t, 1.28, 1.38)
        lift = 22 * op
        return T_(*(p0 + [0, 0, hop + cr])) @ R_("z", yaw) @ R_("x", -n + lift), None, op
    u = (t - 1.40) / 0.56
    P = key(u, [(0, p0), (0.30, (-0.12, 1.45, F0 + 1.02)), (0.62, (0.05, 0.62, F0 + 0.98)), (1.0, (0.22, -1.2, F0 + 1.05)), (1.6, (0.6, -5.2, F0 + 2.4))])
    fl = 52 * sin((t - 1.40) * 2 * pi * 6.5 + 0.8)
    return T_(*P) @ R_("z", mix(-16, 168, io_(u, 0.0, 0.22))) @ R_("x", 12), fl, 0.6 if u < 0.5 else 0.0


def inside(X, t, y=None, Q=None):
    """Кузов со всем, что в нём; Q — матрица машины."""
    Q = truck(t) if Q is None else Q
    J = Mu.junk()
    y = yp(t) if y is None else y
    z = 2.36 * (1 - in_(t, SLAM - 0.24, SLAM, 2.0))
    X.add(Mu.hold(), Q)
    if t > SLAM - 0.24:
        q = sum(k * exp(-(t - a) * 16) * sin((t - a) * 70) for a, k in JERK if t >= a)
        X.add(Mu.plate(), Q @ T_(0, y, F0 + z + 0.02 + 0.012 * q))
    PR = Mu.press(y if t > SLAM - 0.05 else -5)
    for (x, _, zb, r, m, a, bx, by, i), (yy, s) in zip(Mu.LAY, PR):
        q = sum(k * 0.05 * exp(-(t - b) * 7) * sin((t - b) * 24 + i) for b, k in JERK if t >= b)
        k = 1 / s**0.42
        if i in (10, 11) and t > PUSH - 0.1:  # ближние узлы уходят вниз, чтобы не закрывать телефон
            zb -= (0.34 if i == 10 else 0.22) * io_(t, PUSH, PUSH + 0.16)
        M = Q @ T_(x * (1 + 0.04 * (1 - s)), yy, zb + r * 0.10 * (k - 1) + max(0, q) * 0.7) @ S_(k, s, k * (1 + q)) @ R_("z", a) @ R_("x", bx) @ R_("y", by) @ S_(r)
        X.add(Mu.bag(i % 6, m), M)
    # мелочь: своё место, едет вместе с мешками
    def put(g, x, y0, zz, R, r=0.12, k=1.0):
        q = sum(p * 0.09 * exp(-(t - b) * 6) * abs(sin((t - b) * 13 + x * 9)) for b, p in JERK if t >= b)
        yy = max(y0, y + r) if t > SLAM - 0.05 else y0
        X.add(J[g], Q @ T_(x, yy, zz + q) @ R @ S_(k))
        return yy

    bx = 0.40
    by = 1.30
    gap = max(0.0, y + 0.22 - by) if t > SLAM else 0.0  # коробку мнёт
    sq = max(0.22, 1 - gap / 0.42)
    X.add(J["box"], Q @ T_(bx, max(by, y + 0.02 + 0.20 * sq), F0 + 0.50) @ R_("z", 10 * sq) @ R_("x", 7 * (1 - sq)) @ S_(1 + 0.10 * (1 - sq), sq, 1 + 0.12 * (1 - sq)))
    put("pizza", 0.72, 2.42, F0 + 0.80, R_("z", 24) @ R_("x", 14) @ R_("y", 16), 0.2)
    put("banana", -0.60, 2.62, F0 + 0.865, R_("z", 12) @ R_("x", 8), 0.1, 1.25)
    if t < T2 - 0.05:  # вблизи у телефона от рыбки виден один хвост, он читается как осколок
        put("fish", -0.46, 1.42, F0 + 0.60, R_("z", 28) @ R_("x", 44), 0.2, 1.1)
    put("bottle", 0.30, 2.14, F0 + 0.60, R_("z", 60) @ R_("x", 82), 0.12)
    put("bottleb", -0.42, 1.12, F0 + 0.62, R_("z", 20) @ R_("x", 24), 0.1)
    put("can0", 0.52, 1.88, F0 + 0.60, R_("z", 30) @ R_("x", 78), 0.1, 1.2)
    put("can1", -0.52, 2.02, F0 + 0.66, R_("y", 70), 0.1, 1.2)
    put("apple", 0.50, 2.70, F0 + 0.80, R_("x", 30), 0.05, 1.3)
    # фонарь под потолком качается, мигалка
    a = sum(p * 26 * exp(-(t - b) * 2.4) * sin((t - b) * 13) for b, p in JERK if t >= b) + 2 * sin(t * 6)
    L = Q @ T_(0, 2.05, ZC - 0.06) @ R_("x", a) @ T_(0, 0, -0.10)
    X.add(Mu._M["lamp"], L)
    p = (L @ [0, 0, -0.35, 1])[:3]
    X.light(p, "fff0cc", 4.4, 1.05)
    on = t > SLAM
    for s in (-1, 1):
        X.add(Mu._M["beon" if on else "beoff"], Q @ T_(s * 0.86, 0.62, ZC - 0.10) @ R_("x", 180) @ S_(1.15))
    if on:
        w = 0.5 + 0.5 * sin((t - SLAM) * 2 * pi * 2.4 - pi / 2)
        p = (Q @ [0, 1.4, ZC - 0.5, 1])[:3]
        X.light(p, "ff2a30", 4.6, 0.25 + 0.95 * w)
    return Q


def me(X, t, Q):
    """Ноги: лежат на мешках, поджимаются, когда плита рядом."""
    u = 0.30 * io_(t, 2.24, 2.42) + 0.55 * io_(t, 2.70, 2.88) + 0.9 * io_(t, PUSH, PUSH + 0.14)
    b = 0.012 * sin(t * 2 * pi * 1.1)
    A = [(-0.215, 2.02 + 0.24 * u, F0 + 0.60 + 0.12 * u + b), (0.205, 2.05 + 0.24 * u, F0 + 0.56 + 0.14 * u + b)]
    X.add(Mu.legs((0, 2.95, F0 + 0.36), A, (16 - 8 * u, 20 - 10 * u), (20 - 6 * u, 24 - 8 * u)), Q)


def s1(t):
    """Мусоровоз изнутри: ворона, ноги, улица; падает плита и едет на зрителя."""
    pl = dawn()
    X = Heap()
    Q = truck(t)
    inside(X, t, None, Q)
    me(X, t, Q)
    if t < 2.0:
        M, fl, op = crowat(t)
        Mu.putcrow(X, Q @ M @ S_(1.12), fl, op)
        d = night.street()
        X.add(d["low"]).add(d["front"]).add(d["street"])
        night.flow(X, t, y0=-60, seed=7, n=30, ahead=170, hole=(XL, Y0 + V * t + 2, 9.0), eye=(XL, Y0 + V * t), lod=30.0)
        p = (Q @ [0, -0.7, F0 + 1.6, 1])[:3]
        X.light(p, "ffb878", 5.4, 1.7 * (1 - io_(t, SLAM - 0.2, SLAM)))
    if t > SLAM - 0.02:
        dust(X, t, Q)
    sh = shake(t, [(a, 0.05 * k, 7.0) for a, k in JERK])
    u = out(t, 0.0, 0.95, 2.2)
    E = np.array([0.02, 3.52 + 0.04 * u, F0 + 1.20 + 0.06 * u + 0.008 * sin(t * 7)])
    a = np.array([-0.10 + 0.10 * u, 0.6, F0 + 0.70 - 0.02 * u])
    g = io_(t, 2.96, 3.3)
    E = E + np.array([0, 0.10 * g, 0.05 * g])
    e_ = (Q @ [*(E + sh * 0.5), 1])[:3]
    a_ = (Q @ [*(a + sh), 1])[:3]
    fov = 50 + 8 * u - 2 * g
    return pl, X, (e_, a_, fov, -7 * (1 - u) + 1.2 * sin(t * 4.1)), ((Q @ [0, 1.2, 1.5, 1])[:3], 6.5), None, None


def dust(X, t, Q):
    """Пыль и искры от упавшей плиты."""
    for a, k in JERK:
        u = t - a
        if not 0 <= u < 0.75:
            continue
        q = rnd(int(a * 100))
        n = 22 if a == SLAM else 10
        for i in range(n):
            f = u / (0.42 + 0.3 * q.random())
            x = q.uniform(-1.0, 1.0)
            v = q.uniform(0.5, 1.6) * k
            r = q.uniform(0.05, 0.13) * (0.4 + f) * (1 - cl((f - 0.55) / 0.45) ** 1.6)
            z = F0 + 0.06 + q.uniform(0.1, 0.9) * u
            if f < 1 and r > 0.008:
                p = (Q @ [x + 0.2 * (q.random() - 0.5) * f, yp(t) + 0.08 + v * u * (1 - 0.4 * f), z, 1])[:3]
                X.ball(DUSTM[i % 2], p, r)
        for i in range(18 if a == SLAM else 26):
            f = u / (0.18 + 0.3 * q.random())
            s = q.choice([-1, 1])
            v = np.array([-s * q.uniform(0.2, 2.2), q.uniform(0.6, 3.4), q.uniform(0.6, 3.2)])
            o = np.array([s * (HW - 0.10), yp(t) if a != SLAM else 0.32, F0 + (0.05 if a == SLAM else q.uniform(0.3, 1.9))])
            p = o + v * u + np.array([0, 0, -4.9 * u * u])
            if f < 1 and p[2] > F0:
                p = (Q @ [*p, 1])[:3]
                X.ball(SPK[i % 2], p, 0.016 * (1 - f) ** 0.5)


DUSTM = [mat2("fff0dc", "e4c8b8", "8a6a90", "3a2a4c", "ffffff", "e0a890", line=0, hiw=0), mat2("f0dcd0", "ccb0ac", "7a5c84", "3a2a4c", "ffffff", "d09c90", line=0, hiw=0)]
SPK = [lum("ffb04a", 1.0), lum("ffe8a0", 1.0)]


# ------------------------------------------------------------ телефон
PW, PH = 0.0673, 0.1383  # корпус, м
RED, CALM = "ff3b45", "5ec8ff"
ICON = ("без звука", "клавиши", "динамик", "добавить", "видео", "контакты")


def icon(c, i):
    """Значок кнопки, поле 24×24 с нулём посередине."""
    w = pt("ffffff")
    l = pt("ffffff", 1, 2.0, cap=1)
    if i == 0:
        c.drawPath(rr(-3.4, -10, 6.8, 12, 3.4), w)
        c.drawPath(kit.curve([(-6.5, -2), (-5, 4), (0, 6.2), (5, 4), (6.5, -2)]), l)
        c.drawLine(0, 6.4, 0, 10, l)
        c.drawLine(-9, -9, 9, 10, l)
    elif i == 1:
        for x in (-7, 0, 7):
            for y in (-7, 0, 7):
                c.drawCircle(x, y, 2.1, w)
    elif i == 2:
        c.drawPath(poly([(-10, -3.6), (-6, -3.6), (0, -9), (0, 9), (-6, 3.6), (-10, 3.6)]), w)
        for r in (5, 9):
            c.drawPath(kit.curve([(2 + r * 0.35, -r * 0.75), (2 + r * 0.75, 0), (2 + r * 0.35, r * 0.75)]), l)
    elif i == 3:
        c.drawLine(-9, 0, 9, 0, pt("ffffff", 1, 2.6, cap=1))
        c.drawLine(0, -9, 0, 9, pt("ffffff", 1, 2.6, cap=1))
    elif i == 4:
        c.drawPath(rr(-11, -6.5, 14, 13, 3), w)
        c.drawPath(poly([(4.5, -1.5), (11, -6), (11, 6), (4.5, 1.5)]), w)
    else:
        c.drawCircle(0, -4, 4.4, w)
        c.drawPath(kit.curve([(-9, 9), (-7, 2.6), (0, 1.4), (7, 2.6), (9, 9)], True), w)


CRK = None
TICKS = (6.62, 7.02, 7.30, 7.52, 7.68)  # стекло трескается дальше


def cracks(n=15, seed=5):
    """Трещины на стекле: лучи и перемычки. [(ломаная, толщина, когда)] в долях ширины экрана."""
    global CRK
    if CRK is None:
        q = rnd(seed)
        CRK, A = [], np.sort(np.linspace(0, 2 * pi, n, endpoint=False) + q.uniform(-0.14, 0.14, n))
        R = []
        for a in A:
            P, r, b = [(0.0, 0.0)], 0.0, a
            while r < 2.1:
                r += q.uniform(0.09, 0.20)
                b += q.uniform(-0.09, 0.09)
                P.append((r * cos(b), r * sin(b)))
            CRK.append((P, q.uniform(1.0, 2.2), 0.0))
            R.append(P)
        for i in range(n):
            for j in (1, 2, 4, 6):
                if q.random() < 0.72:
                    a, b = R[i], R[(i + 1) % n]
                    CRK.append(([a[min(j, len(a) - 1)], ((a[min(j, len(a) - 1)][0] + b[min(j, len(b) - 1)][0]) / 2 * 0.93, (a[min(j, len(a) - 1)][1] + b[min(j, len(b) - 1)][1]) / 2 * 0.93), b[min(j, len(b) - 1)]], 1.0, 0.1 * j))
    return CRK


VOICE_ = [(3.60, 4.40, 0.42), (4.53, 5.09, 1.0), (5.17, 5.58, 1.25)]


def loudness(t):
    k = 0.0
    for a, b, g in VOICE_:
        if a - 0.05 < t < b + 0.12:
            k = max(k, g * min(1, (t - a + 0.05) / 0.06, (b + 0.12 - t) / 0.14) * (0.72 + 0.28 * abs(sin(t * 31))))
    return k


def screen(c, t):
    """Экран звонка 375×667 без выреза: обычный, пока кричат — красный, потом спокойный голос."""
    W_, H_ = 375, 667
    calm = io_(t, 5.98, 6.25)
    lo = loudness(t)
    c.drawRect(skia.Rect.MakeWH(W_, H_), pt(sh=lin(0, 0, 0, H_, [cmix("22335e", "123a5c", calm), cmix("141c3a", "0c2440", calm), "080c1c"], [0, 0.55, 1])))
    if lo > 0:
        c.drawRect(skia.Rect.MakeWH(W_, H_), pt(RED, 0.30 * min(1, lo)))
    f = MANR(700)
    lab(c, "6:12", W_ / 2, 13, 9.5, f, pt("ffffff"))
    c.drawPath(rr(W_ - 40, 7.5, 24, 11.5, 3.2), pt("ffffff", 1, 1.2))
    c.drawPath(rr(W_ - 38.2, 9.3, 3.6, 7.9, 1.4), pt(RED))
    c.drawPath(rr(W_ - 14.6, 11, 1.9, 4.6, 0.9), pt("ffffff"))
    lab(c, "4%", W_ - 55, 13, 9, f, pt(RED))
    for i in range(4):
        c.drawPath(rr(12 + i * 5.2, 17.6 - (4 + 2.4 * i), 3.4, 4 + 2.4 * i, 1), pt("ffffff", 1 if i < 2 else 0.35))
    lab(c, "112", W_ / 2, 84, 46, MANR(800), pt("ffffff"))
    lab(c, "Служба спасения", W_ / 2, 135, 16.5, MANR(700), pt("cfe0ff"))
    s = int(max(0, t - T2) * 1.0) + 7
    lab(c, "00:%02d" % s, W_ / 2, 166, 13.5, MANR(600), pt("8fb0e8"))
    # голос полосками
    y0 = 236
    q = rnd(int(t * 24))
    n = 31
    for i in range(n):
        x = W_ / 2 + (i - (n - 1) / 2) * 10.4
        e = exp(-(((i - (n - 1) / 2) / 9.0) ** 2))
        a = 3 + 62 * lo * (0.35 + 0.65 * q.random()) * (0.25 + 0.75 * e)
        c.drawPath(rr(x - 2.6, y0 - a / 2, 5.2, a, 2.6), pt(cmix("8fb0e8", RED, min(1, lo * 1.4)), 1 - calm))
    k = 1 - calm
    if k > 0.01:
        for i in range(6):
            x, y = W_ / 2 + (i % 3 - 1) * 98, 338 + (i // 3) * 104
            c.drawCircle(x, y, 33, pt("ffffff", 0.17 * k))
            c.saveLayerAlpha(None, int(255 * k))
            c.save()
            c.translate(x, y)
            c.scale(1.18, 1.18)
            icon(c, i)
            c.restore()
            lab(c, ICON[i], x, y + 47, 7.6, MANR(600), pt("dbe6ff"))
            c.restore()
    if calm > 0.01:  # спокойный круг: вдох
        cx, cy = W_ / 2, 372
        b = 0.50 * io_(t, 6.35, 7.62) + 0.10
        for r, al in ((1.55, 0.13), (1.28, 0.20), (1.0, 0.95)):
            c.drawCircle(cx, cy, (62 + 78 * b) * r, pt(sh=lin(cx, cy - 120, cx, cy + 120, ["9fe4ff", CALM, "3a7ce8"]), a=al * calm) if r == 1.0 else pt(CALM, al * calm))
        lab(c, "вдох", cx, cy, 24 + 14 * b, MANR(800), pt("ffffff", calm))
    c.drawCircle(W_ / 2, 580, 36, pt("ff3b30"))
    c.save()
    c.translate(W_ / 2, 580)
    c.drawPath(kit.curve([(-19, 5), (-18, -3), (-9, -7.5), (0, -8.6), (9, -7.5), (18, -3), (19, 5), (10.5, 6.6), (9.0, 0.6), (0, -0.8), (-9.0, 0.6), (-10.5, 6.6)], True), pt("ffffff"))
    c.restore()


def phone(c, t):
    """Телефон целиком: корпус 673×1383 точек, экран посередине, трещины."""
    c.drawPath(rr(-6, -6, 685, 1395, 98), pt("0a0c1a"))
    c.drawPath(rr(0, 0, 673, 1383, 92), pt(sh=lin(0, 0, 673, 0, ["8d97bd", "e6ecff", "9aa4c8", "4c547c"], [0, 0.03, 0.5, 1])))
    c.drawPath(rr(9, 9, 655, 1365, 84), pt("10121f"))
    c.drawPath(rr(286, 70, 100, 13, 6.5), pt("2c3048"))
    c.drawCircle(250, 76, 7, pt("2a3560"))
    c.drawCircle(336, 1290, 47, pt("1a1d2e"))
    c.drawCircle(336, 1290, 47, pt("5a6288", 1, 4))
    c.drawPath(rr(319, 1273, 34, 34, 9), pt("5a6288", 1, 4))
    c.save()
    c.translate(37, 158)
    k = 599 / 375
    c.scale(k, k)
    c.clipRect(skia.Rect.MakeWH(375, 667), skia.ClipOp.kIntersect, True)
    screen(c, t)
    c.restore()
    g = skia.Path()  # блик на стекле
    c.save()
    c.clipPath(rr(9, 9, 655, 1365, 84), skia.ClipOp.kIntersect, True)
    c.drawPath(poly([(430, -10), (700, -10), (700, 560), (170, 1390), (-20, 1390)]), pt("ffffff", 0.055))
    u = t - PUSH - 0.05
    if u > 0:
        c.translate(470, 560)
        r = min(0.42, 0.42 * u / 0.08) + sum(0.116 * cl((t - a) / 0.05) for a in TICKS)
        for P, w, a in cracks():
            m = max(2, int(math.ceil(len(P) * r))) if a == 0 else len(P) if r > a + 0.06 else 0
            if m:
                Q = poly([(x * 660, y * 660) for x, y in P[:m]], False) if False else line_([(x * 660, y * 660) for x, y in P[:m]])
                c.save()
                c.translate(2.5, 3)
                c.drawPath(Q, pt("0a0c1a", 0.7, 2.6 * w))
                c.restore()
                c.drawPath(Q, pt("f2f8ff", 0.95, 1.7 * w))
        c.drawCircle(0, 0, 13, pt("f2f8ff", 0.9))
    c.restore()


def line_(P):
    p = skia.Path()
    p.moveTo(*[float(v) for v in P[0]])
    for q in P[1:]:
        p.lineTo(*[float(v) for v in q])
    return p


def s2(t):
    """Телефон на мешке перед плитой: крик, рывок, трещина, спокойный голос."""
    pl = dawn()
    X = Heap()
    Q = truck(t)
    inside(X, t, None, Q)
    dust(X, t, Q)
    lo = loudness(t)
    sh = shake(t, [(PUSH + 0.10, 0.05, 6.0)]) + 0.006 * lo * np.array([sin(t * 91), 0, cos(t * 83)])
    u = io_(t, PUSH - 0.02, PUSH + 0.14)
    w = cl((t - 5.9) / 1.95)
    E = np.array([0.0, 3.10, F0 + 1.30])
    p = -15.0
    f = np.array([0.0, -cos(rad_(p)), sin(rad_(p))])
    up = np.array([0.0, sin(rad_(p)), cos(rad_(p))])
    k = K.pop(t, T2 - 0.02, 0.34, 1.3)
    d = 0.156 - 0.006 * cl((t - T2) / 1.8) - 0.026 * u - 0.010 * w
    C_ = E + f * d + up * (0.003 - 0.10 * (1 - k) + 0.007 * io_(t, 5.55, 6.15))
    a = rad_(4.0 * (1 - u) - 2.0 * u + 0.8 * sin(t * 2.3) + 5 * lo * sin(t * 57) * 0.35)
    x = np.array([-cos(a), 0, 0]) + up * sin(a)
    y = up * cos(a) + np.array([sin(a), 0, 0])
    tl_ = 9 * (1 - u) * (1 - 0.3 * w)
    y = y * cos(rad_(tl_)) + f * sin(rad_(tl_))
    G_ = [C_ - x * PW / 2 - y * PH / 2, C_ + x * PW / 2 - y * PH / 2, C_ + x * PW / 2 + y * PH / 2, C_ - x * PW / 2 + y * PH / 2]

    def over(c, view, z):
        P = [(Q @ [*g, 1])[:3] for g in G_]
        B = [(Q @ [*(g + f * 0.0075 + np.array([0, 0, -0.0006])), 1])[:3] for g in G_]
        K.pic(c, view, z, B, 673, 1383, lambda c: c.drawPath(rr(-4, -4, 681, 1391, 96), pt("2a2e4a")))
        K.pic(c, view, z, P, 673, 1383, lambda c: phone(c, t))

    e_ = (Q @ [*(E + sh * 0.12), 1])[:3]
    a_ = (Q @ [*(E + f * 3 + sh * 1.6), 1])[:3]
    X.light((Q @ [0, 2.7, F0 + 1.35, 1])[:3], cmix("9fb8ff", RED, min(1, lo)), 1.6, 0.5 + 0.5 * lo)
    return pl, X, (e_, a_, 47 + 3 * u, 1.4 * sin(t * 3.1)), ((Q @ [0, 1.8, 1.5, 1])[:3], 5.0), None, over


# ------------------------------------------------------------ отмотка и башня
_X = {}


def sky2(k):
    """Небо, свет и туман между рассветом (0) и ночью (1)."""
    k = round(cl(k) * 10) / 10
    if k not in _X:
        A, B = dawn(), night.street()["pl"]
        p = copy.copy(A)
        if "s" not in _X:
            _X["s"] = [cv2.resize(q.SK, (2880, 680), interpolation=cv2.INTER_AREA).astype("f4") for q in (A, B)]
        a, b = _X["s"]
        m = lambda u, v: np.asarray(u, "f8") * (1 - k) + np.asarray(v, "f8") * k
        p.SK, p.sk = np.clip(a * (1 - k) + b * k, 0, 255).astype("u1"), np.array([180.0, 80.0, 8.0])
        p.EV = np.clip(m(A.EV, B.EV), 0, 255).astype("u1")
        p.fog, p.tn, p.gt = m(A.fog, B.fog), m(A.tn, B.tn), m(A.gt, B.gt)
        p.L = un(m(A.L * [1, 1, 1.6], B.L))
        p.bias = 0.05
        _X[k] = p
    return _X[k]


OUTT = 8.20  # вылетели из кузова
YR = 92.0  # где машина в этой сцене
N500, NGOD = 9.70, 10.76


def s3(t):
    """Отмотка: плита назад, вылет через проём, утро становится ночью, взлёт вдоль башни."""
    import towers as B, n1
    B.Geo = n1.Calm
    X = Heap()
    k = io_(t, 8.10, 8.62)
    d = K.town(X)
    Q = T_(XL, YR - 7.0 * (t - T3), 0)
    X.add(Mu.outside(), Q)
    for M in Mu._M["ow"]:
        X.add(Mu._M["owg"], Q @ M)
    if t < 9.4:
        u = in_(t, T3, T3 + 0.20, 1.0)
        z = T3 - 0.02 + 0.0 * u
        y = 2.38 * (1 - u) + 0.32 * u
        inside_back(X, t, y, 2.36 * io_(t, T3 + 0.20, T3 + 0.36), Q)
    B.tower(X, d["tx"], 0.0, 0.0, K.pop(t, N500, 0.40), K.pop(t, NGOD, 0.34))
    night.flow(X, t, seed=9, n=24, eye=(0, -400), hole=(XL, YR, 14.0))
    bx, by = B.BX, B.BY
    q0 = (Q @ [0, 3.10, F0 + 1.30, 1])[:3]
    q1 = (Q @ [0, 0.4, F0 + 1.35, 1])[:3]
    E = key(t, [(T3, q0), (T3 + 0.18, q0), (OUTT, (XL, YR - 5.6, 2.5)), (8.44, (XL + 0.9, YR - 13.4, 3.1)), (8.80, (XL + 1.9, YR - 14.6, 3.7)), (9.14, (14, YR - 6, 22)), (9.58, (bx - 26, by - 58, 48)), (10.4, (bx - 12, by - 60, 74)), (T4, (bx - 4, by - 54, 88))])
    s = io_(t, 8.08, 8.38)  # разворот назад, лицом к машине
    A0 = E + np.array([0.6 * sin(pi * s), -cos(pi * s), -0.10 + 0.06 * s]) * 10 if s < 1 else None
    A1 = key(t, [(8.36, (XL + 0.3, YR - 4, 2.9)), (8.78, (XL + 0.5, YR - 6, 3.2)), (9.14, (bx - 18, by, 60)), (9.58, (bx - 2, by, 96)), (T4, (bx, by, 112))])
    a = A1 if s >= 1 else E + un(A0 - E) * 10 * 1.0
    if s >= 1:
        g = io_(t, 8.38, 8.56)
        d0 = np.array([0.0, 1.0, -0.04])
        a = E + un(d0 * (1 - g) + un(a - E) * g) * 10
    c0 = key(t, [(T3, (XL, YR - 4, 0)), (8.95, (XL, YR - 4, 0)), (9.35, (bx, by, 80)), (T4, (bx, by, 90))])
    h = key1(t, [(T3, 9.0), (8.95, 12.0), (9.35, 110.0), (T4, 110.0)])
    v = 1 - io_(t, 9.2, 9.6)
    return sky2(k), X, (E, a, key1(t, [(T3, 50), (OUTT, 60), (8.44, 52), (8.80, 50), (9.14, 64), (9.8, 58), (T4, 56)]), 0.0), (c0, h), None, None


def inside_back(X, t, y, z, Q):
    """Кузов в обратную сторону: мешки расправляются, плита ушла вверх."""
    J = Mu.junk()
    X.add(Mu.hold(), Q)
    if z < 2.3:
        X.add(Mu.plate(), Q @ T_(0, y, F0 + z))
    PR = Mu.press(y)
    for (x, _, zb, r, m, a, bx, by, i), (yy, s) in zip(Mu.LAY, PR):
        k = 1 / s**0.42
        X.add(Mu.bag(i % 6, m), Q @ T_(x, yy, zb) @ S_(k, s, k) @ R_("z", a) @ R_("x", bx) @ R_("y", by) @ S_(r))
    X.add(J["box"], Q @ T_(0.40, max(1.30, y + 0.3), F0 + 0.50) @ R_("z", 10))
    X.add(Mu._M["lamp"], Q @ T_(0, 2.05, ZC - 0.16))
    for s in (-1, 1):
        X.add(Mu._M["beoff"], Q @ T_(s * 0.86, 0.62, ZC - 0.10) @ R_("x", 180) @ S_(1.15))
    X.light((Q @ [0, 1.9, ZC - 0.5, 1])[:3], "fff0cc", 5.4, 1.2)


# ------------------------------------------------------------ подпись, трещина, снова мусоровоз
CRA, FALL = 12.72, 13.10


def s4(t):
    import n1
    u = 14.42 + (t - T4) * (15.22 - 14.42) / 1.02 if t < T4 + 1.02 else 15.22 + (t - T4 - 1.02) * 0.30
    return n1.s6(min(u, 15.36))


def s5(t):
    """Тот же кузов, что на первом кадре: время подходит к нулю, и ролик начинается снова без шва."""
    return s1(t - DUR)


def shards(n=13, seed=3):
    if "sh" not in _X:
        q = rnd(seed)
        cx, cy = 700.0, 1235.0
        A = np.sort(np.linspace(0, 2 * pi, n, endpoint=False) + q.uniform(-0.12, 0.12, n))
        R = [0, 190, 520, 2600]
        P = lambda i, j: np.array([cx, cy]) + (R[j] * (1 + 0.22 * sin(i * 2.7 + j)) if j < 3 else R[3]) * np.array([cos(A[i % n] + 0.05 * sin(j * 3 + i)), sin(A[i % n] + 0.05 * sin(j * 3 + i))])
        S__ = []
        for i in range(n):
            for j in range(3):
                T_z = [P(i, j), P(i, j + 1), P(i + 1, j + 1), P(i + 1, j)]
                if j == 0:
                    T_z = [np.array([cx, cy]), P(i, 1), P(i + 1, 1)]
                c = np.mean([np.clip(p, [0, 0], [1080, 1920]) for p in T_z], 0)
                S__.append((np.array(T_z), c, q.uniform(-1, 1), q.uniform(0.0, 0.16), q.uniform(-1, 1), j))
        _X["sh"] = S__, (cx, cy)
    return _X["sh"]


def post(im, t, z):
    """Трещина бежит от подписи, потом кадр осыпается осколками, а за ним кузов мусоровоза."""
    if t < CRA:
        return im
    L, C = shards()
    h, w = im.shape[:2]
    k = w / 1080
    if t < FALL:
        o = np.ascontiguousarray(np.clip(im, 0, 255).astype("u1"))
        r = cl((t - CRA) / 0.26) * 2300
        for P, c, *_ in L:
            for a, b in zip(P, np.roll(P, -1, 0)):
                da, db_ = np.hypot(*(a - C)), np.hypot(*(b - C))
                if da > db_:
                    a, b, da, db_ = b, a, db_, da
                if da < r:
                    if db_ > r:
                        b = a + (b - a) * (r - da) / max(1.0, db_ - da)
                    p, q = [tuple(int(v * k * 16) for v in e) for e in (a, b)]
                    m = int(3 * k * 16)
                    cv2.line(o, (p[0] + m, p[1] + m), (q[0] + m, q[1] + m), (40, 14, 26), max(1, int(7 * k)), cv2.LINE_AA, 4)
                    cv2.line(o, p, q, (252, 248, 240), max(1, int(3.4 * k)), cv2.LINE_AA, 4)
        return o
    u0 = t - FALL
    if u0 > 1.05:
        return im
    if ("c", w) not in _X:
        q = cv2.imread(os.path.join(os.environ["CARDS"], "n2_crack.png"))
        _X["c", w] = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA if q.shape[1] > w else cv2.INTER_CUBIC)
    src = _X["c", w]
    o = np.clip(im, 0, 255).astype("f4") * (0.30 + 0.70 * io_(t, FALL, FALL + 0.30))
    for P, c, r, dl, sx, j in sorted(L, key=lambda q: -q[5]):
        N = []
        for e in np.linspace(0, 1 / 55, 6):  # след от движения
            u = max(0.0, u0 + e - dl * (0.6 + 0.4 * j))
            M = cv2.getRotationMatrix2D((float(c[0] * k), float(c[1] * k)), 60 * r * u, 1 - 0.35 * min(1, u))
            M[:, 2] += [260 * sx * u * k, 2600 * u * u * k]
            N.append(M)
        A, B_ = np.zeros((h, w, 3), "f4"), np.zeros((h, w, 1), "f4")
        hit = False
        for M in N:
            Q = (P * k) @ M[:, :2].T + M[:, 2]
            if Q[:, 1].min() > h or Q[:, 0].max() < 0 or Q[:, 0].min() > w:
                continue
            hit = True
            x0, y0 = [int(max(0, v)) for v in np.floor(Q.min(0) - 3)]
            x1, y1 = int(min(w, Q[:, 0].max() + 4)), int(min(h, Q[:, 1].max() + 4))
            if x1 <= x0 or y1 <= y0:
                continue
            D = M.copy()
            D[:, 2] -= [x0, y0]
            m = np.zeros((y1 - y0, x1 - x0), "u1")
            F_ = [np.round((Q - [x0, y0]) * 16).astype("i4")]
            cv2.fillPoly(m, F_, 255, cv2.LINE_AA, 4)
            q = cv2.warpAffine(src, D, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            cv2.polylines(q, F_, True, (252, 248, 240), max(1, int(3.0 * k)), cv2.LINE_AA, 4)
            a = m[..., None].astype("f4") / 255 / len(N)
            A[y0:y1, x0:x1] += q * a
            B_[y0:y1, x0:x1] += a
        if hit:
            o = o * (1 - B_) + A
    return o


def rewind(c, t):
    """Значок отмотки и сорванные строки."""
    if T3 <= t < 9.0:
        a = 1 - io_(t, 8.75, 9.0)
        if (t * 5) % 1 < 0.74:
            for i in (0, 1):
                x = 92 + i * 62
                c.drawPath(poly([(x, 300), (x + 58, 262), (x + 58, 338)]), pt("0d1220", 0.45 * a, blur=6))
                c.drawPath(poly([(x, 300), (x + 58, 262), (x + 58, 338)]), pt("ffffff", a))
        q = rnd(int(t * 30))
        for i in range(7):
            y, h_ = q.uniform(0, 1920), q.uniform(3, 12)
            c.drawRect(skia.Rect.MakeXYWH(q.uniform(-200, 500), y, q.uniform(300, 1100), h_), pt("ffffff", 0.16 * a))


def shout(c, t):
    """Крик краснеет по краям кадра."""
    k = min(1.0, loudness(t))
    if k > 0.02:
        sh = skia.GradientShader.MakeRadial((540, 860), 1220, [skia.Color(255, 40, 40, 0), skia.Color(255, 40, 40, 0), skia.Color(255, 30, 40, int(175 * k))], [0, 0.52, 1])
        c.drawRect(skia.Rect.MakeWH(1080, 1920), skia.Paint(Shader=sh))


def caw(c, t):
    if 0.80 < t < 1.42:
        k = K.pop(t, 0.80, 0.16) * (1 - io_(t, 1.30, 1.42))
        if k > 0.02:
            c.save()
            c.translate(300, 770)
            c.rotate(-10 + 2 * sin(t * 26))
            c.scale(k, k)
            for st, p in ((1, pt("2a1c30", 1, 20)), (0, pt("ffffff"))):
                if st:
                    p.setStyle(skia.Paint.kStrokeAndFill_Style)
                    p.setStrokeJoin(skia.Paint.kRound_Join)
                lab(c, "КАР!", 0, 0, 58, BLACK(), p)
            c.restore()


def top(c, t):
    caw(c, t)
    if T2 < t < 6:
        shout(c, t)
    rewind(c, t)


def build():
    dawn(), Mu.hold(), Mu.plate(), Mu.junk()
    for i, b in enumerate(Mu.LAY):
        Mu.bag(i % 6, b[4])


s1.build = s2.build = s5.build = build
SHOTS = [(s1, 0.0, None), (s2, T2, ("рывок", 0, -26, 0.10)), (s3, T3, None), (s4, T4, ("рывок", 0, 40, 0.12)), (s5, FALL, None)]
TITLES = [
    ([("Ты", 0.0), ("просыпаешься", 0.12), ("|в", 0.78), ("мусоровозе.", 0.88)], 1.72),
    ([("И", 1.80), ("стена", 1.88), ("едет", 2.22), ("|на", 2.62), ("тебя.", 2.72)], 3.36),
    ([("Ты", 3.47), ("кричишь", 3.57), ("в", 3.95), ("трубку:", 4.07)], 4.48),
    ([("«Помогите!", 4.53), ("Давит!»", 5.17)], 5.95),
    ([("А", 6.06), ("тебе:", 6.16), ("|«Дышите", 6.70), ("глубже».", 7.10)], 7.90),
    ([("А", 8.18), ("ведь", 8.26), ("ещё", 8.36), ("недавно", 8.56)], 8.90),
    ([("ты", 8.94), ("зарабатывал", 9.10), ("|полмиллиона", 9.70), ("евро", 10.36), ("в", 10.74), ("год.", 10.84)], 11.36),
    ([("Всё", 11.49), ("испортила", 11.69), ("|одна", 12.41), ("подпись.", 12.73)], 13.70),
]
