"""Лица. Вадим A2 перенесён из «Драйва» точь-в-точь; остальные нарисованы тем же приёмом, у каждого своя форма."""

from math import asin, cos, sin

import skia
from figure import G, L, P, R, S, X, glow, m, mix, paint, pop, tr

E = lambda *a: m.E(*a)  # слой создаётся заново на каждый кадр


class Turn:
    """Поворот головы: точки едут по цилиндру, дальняя сторона сжимается."""

    def __init__(self, yaw=0.0, nod=0.0):
        self.a, self.n = yaw, nod

    def one(self, x, y, h=0.0, R=74.0):
        if not self.a and not self.n:
            return x, y
        r = R + h
        a = asin(max(-0.995, min(0.995, x / R)))
        return r * sin(a + self.a), y + self.n * r * cos(a) * 0.9

    def __call__(self, pts, h=0.0):
        return [tuple(z for i in range(0, len(q), 2) for z in self.one(q[i], q[i + 1], h)) for q in pts]


def eye(T, s, st, spec):
    """Глаз и бровь. st: взгляд gx, gy, веко lid 0…1, моргание blink, бровь up/angry/sad."""
    cx, cy = T.one(s * spec["ex"], spec.get("ey", 0))
    near = 1 - 0.32 * max(0, s * T.a / 0.6)
    side_x = s * near * spec.get("ez", 1.0) * 0.9
    tr(cx, cy, side_x, 0, spec.get("ez", 1.0))
    h = 5.9 * (1 + 0.35 * st.get("wide", 0) - 0.40 * st.get("squint", 0)) * (1 - st.get("blink", 0))
    up = 1.34 - 0.62 * spec.get("lid", 0)
    P(spec["socket"], (-21, -10), (-13, -20, 17, -24, 24, -6), (18, 3), (-17, 4))
    shape = [(-16, 2), (-9, -up * h, 8, -(up + 0.02) * h, 17, 0), (11, 0.88 * h, -6, 0.9 * h, -16, 2)]
    if h > 0.6:
        P(G(-9, 9, "aea1a2", "fff6e9", "ffe4cd"), *shape)
        m.c.save()
        m.c.clipPath(m.path(shape), True)
        tr(st.get("gx", 0) * 6.0 / near * s * s * (1 if side_x > 0 else -1), -0.7 + st.get("gy", 0) * 4)
        E("162135", 0, 0, 7.2, 7.9)
        E(G(-6, 7, *spec["iris"]), 0, 0, 6.1, 6.9)
        E("101324", 0, 0, 3.9, 4.8)
        E("ffffff", -2.6 * (1 if side_x > 0 else -1), -3, 1.35, 1.35)
        pop()
        m.c.restore()
    P("271e30", (-17, 2), (-8, -(up + 0.32) * h - 2, 10, -(up + 0.12) * h - 2.4, 20, -2), (14, 1), (8, -(up - 0.24) * h, -7, -(up - 0.10) * h, -17, 2))
    if spec.get("lid", 0) > 0.3:
        P(spec["lidc"], (-17, 0), (-10, -13, 8, -15, 21, -3), (10, -(up + 0.14) * h - 2.5, -8, -(up + 0.3) * h - 2, -17, 0))
        L("8a" + spec["crease"], 1.2, (-15, -3), (-8, -13, 8, -15, 20, -5))
    L(spec["crease"], 1, (-10, 9), (3, 14, 15, 7))
    for j in range(spec.get("bags", 0)):
        L("a0" + spec["crease"], 1.3, (-13, 12 + j * 4), (2, 19 + j * 4, 17, 10 + j * 4))
    L(spec["crease"], 0.9, (17, 4), (22, 6))
    # бровь
    w = spec["browW"]
    b = -14 - 6.5 * st.get("up", 0) - (5 * st.get("cock", 0) if s > 0 else 0) + 2.4 * st.get("angry", 0)
    inn = b - 5 * st.get("sad", 0) + 5.5 * st.get("angry", 0)
    out_ = b + 3.5 * st.get("sad", 0) - 5 * st.get("angry", 0) - spec.get("browUp", 0)
    ix = -22 - 2.5 * st.get("angry", 0)
    P(spec["brow"], (ix, inn), (ix + 3, inn - 7 * w), (5, b - 5.5 * w - 4), (15, b - 3 * w - 3), (24, out_ + 5), (9, b - 1.5), (-15, mix(inn, b, 0.4) + 1.5))
    L("90" + spec["browL"], 1.2, (ix + 3, inn - 6 * w), (4, b - 5.4 * w - 4, 14, b - 3 * w - 3))
    pop()


def mouth(T, y, st, spec):
    """Рот: open 0…1, smile −1…1, smirk поднимает правый угол."""
    o, sm, sk = st.get("open", 0), st.get("smile", 0), st.get("smirk", 0)
    x, yy = T.one(0, y)
    w = spec.get("mw", 1.0) * (1 + 0.10 * sm + 0.1 * st.get("spread", 0) - 0.12 * o)
    tr(x, yy, w * (1 - 0.16 * abs(T.a) / 0.6), st.get("tilt", 0), 1)
    h = o * 20
    cl, cr = 4 - 5 * sm, 4 - 5 * sm - 7 * sk
    P(spec["lip"], (-24, cl), (-13, -3 - h * 0.26, -5, -4 - h * 0.26, 0, -3 - h * 0.26), (7, -5 - h * 0.26, 19, -1 - 3 * sk, 23, cr), (12, h * 0.8 + 5.5 * spec.get("lipH", 1), -11, h * 0.9 + 6 * spec.get("lipH", 1), -24, cl))
    if h > 1.2:
        P("401c26", (-22, cl), (-16, -1 - h * 0.28, -6, -2 - h * 0.27, 0, -1 - h * 0.28), (9, -3 - h * 0.24, 20, 1, 22, cr), (13, h * 0.74, -9, h * 0.77, -22, cl))
        P("ecd4b6", (-16, 1 - h * 0.17), (-7, -2 - h * 0.22, 7, -2 - h * 0.22, 16, 1 - h * 0.17), (10, 1 + 2.5 * st.get("teeth", 0), -11, 1 + 2.5 * st.get("teeth", 0), -16, 1 - h * 0.17))
    else:
        L("401c26", 2.3, (-23, cl), (-9, 1.5 + 2.6 * sm, 8, 1.2 + 2.6 * sm, 23, cr))
    L(spec["lipL"], 1.3, (-9, h * 0.62 + 4), (-4, h * 0.73 + 5, 5, h * 0.67 + 4))
    L("a0" + spec["crease"], 1.5, (-11, h * 0.72 + 10), (2, h * 0.75 + 13, 9, h * 0.72 + 10))
    for q, cy in ((-1, cl), (1, cr)):
        L("b0" + spec["crease"], 1.5, (q * 24, cy - 2), (q * 28, cy, q * 27, cy + 4))
    pop()


SK = dict(crease="994e46", lip="ad5e51", lipL="dc9270", lidc="dda27c", socket="54382138")


class Build:
    """Форма лица: контур Вадима, у каждого своя ширина лба, скул, челюсти и подбородка."""

    def __init__(self, T, top=1.0, cheek=1.0, jaw=1.0, chin=0.0, open_=0.0):
        self.T, self.k, self.chin, self.j = T, (top, cheek, jaw), chin, open_

    def w(self, y):
        a, b, c = self.k
        return mix(a, b, S(y, -60, 15)) if y < 15 else mix(b, c, S(y, 15, 70))

    def c(self, *pts):
        """Точки контура: ширина по высоте, сдвиг при повороте."""
        o = []
        for q in pts:
            z = []
            for i in range(0, len(q), 2):
                x, y = q[i], q[i + 1]
                z += [x * self.w(y) + self.T.a * 9, y + self.chin * S(y, 55, 95)]
            o.append(tuple(z))
        return o

    def f(self, *pts, h=0.0):
        """Черты лица: едут по дуге при повороте."""
        return [tuple(x + (self.T.a * 9 if i % 2 == 0 else 0) for i, x in enumerate(q)) for q in self.T(pts, h)]


def contour(j):
    return [(-72, -44), (-66, -88, 59, -97, 70, -47), (68, 11), (64, 45, 59, 66 + j), (36, 86 + j, 24, 96 + j, 8, 97 + j), (-17, 98 + j), (-32, 98 + j, -57, 72 + j, -61, 62 + j), (-71, 12)]


def one_ear(x, y, s, pal, k=1.0):
    tr(x, y, s * k, 0, k)
    P(pal["ear"], (-9, -17), (12, -34, 19, -16, 10, 5), (5, 23, -8, 22, -9, 16))
    L(pal["line"], 2, (3, -10), (10, -13, 4, 0, 1, 3))
    pop()


def skin(B, pal, ears=1.0):
    """Кожа и плоскости света: формы из портрета A2, палитра своя."""
    j, a = B.j, B.T.a
    for s in (-1, 1):
        if s * a > -0.12 and 1 - max(0, s * a) * 2.2 > 0.1:
            one_ear(s * 70 * B.w(10) + a * 9, 13, s * (1 - max(0, s * a) * 1.8), pal, ears)
    P([-61, -25, 64, 28, [pal["hi"], pal["base"], pal["mid"]]], *B.c(*contour(j)))
    o = -a * 34
    m.c.save()
    m.c.clipPath(m.path(B.c(*contour(j))), True)
    P(("ff" if abs(a) < 0.05 else "b8") + pal["shade"], *B.c((43 + o, -66), (90, -70), (90, 15), (90, 56, 80, 86 + j), (40, 120 + j, 10, 110 + j), (-12, 105 + j), (-32, 96 + j, -49, 76 + j), (0, 91 + j, 27 + o * 0.3, 82 + j), (50 + o * 0.7, 56, 41 + o, 37), (51 + o, 19), (53 + o, -29)))
    P(pal["glow"], *B.c((-67, -38), (-34, -66), (16, -73), (-38, -31, -65, -18)))
    m.c.restore()
    for s in (-1, 1):
        if s * a <= -0.12:
            x = B.T.one(s * 68 * B.w(10), 0)[0] + a * 9
            q = dict(pal, ear=pal["mid"])
            m.c.drawPath(m.path([(x - s * 4, -8), (x + s * 9, -14, x + s * 14, 2), (x + s * 12, 22, x + s * 2, 32), (x - s * 8, 20, x - s * 4, -8)]), paint("50" + pal["shade"], 5))
            one_ear(x + s * 1, 13, s * 0.96, q, ears)
            L("90" + pal["base"], 5, (x - s * 6, 2), (x - s * 4, 20))
            break
    # мягкие щёки
    for s in (-1, 1):
        P("33" + pal["line"], *B.f((s * 63, 11), (s * 54, 31), (s * 33, 33), (s * 51, 25)))
        L("62" + pal["line"], 1.1, *B.f((s * 15, 31), (s * 21, 34, s * 26, 43)))
    L(pal["line"], 1.2, *B.f((-9, 76 + j + B.chin * 0.5), (1, 79 + j + B.chin * 0.5, 10, 75 + j + B.chin * 0.5)))


def nose(B, pal, w=1.0):
    t = B.T.a
    f = lambda x, y, h=0: B.f((x * w, y), h=h)[0]
    s = -1 if t < -0.15 else 1
    top, mid_, tipR, bot, tipL = f(3 * s, -8, 4), f(4 * s, 16, 14), f(13 * s, 28, 14), f(0, 34, 14), f(-12 * s, 29, 12)
    P(pal["nose"], top, (*mid_, *tipR), bot, tipL, f(2 * s, 26, 16))
    L(pal["line"], 1.65, f(-11, 29, 10), (*f(-6, 28, 13), *f(-1, 32, 15)), (*f(8, 29, 13), *f(11, 29, 10)))
    L(pal["hi2"], 3, f(-2 * s, 7, 14), f(-6 * s, 22, 16))


def air(B, warm="ffbf78", rim="f37259", k=1.0, top=None):
    """Воздух сцены на лице: тёплый край слева, холодная тень, красный отсвет справа. Как у Вадима."""
    j = B.j
    m.c.save()
    m.c.clipPath(m.path(top or B.c((-72, -44), (-83, -111, 2, -119, 43, -88), (85, -80, 73, -25, 68, 11), (64, 45, 59, 66 + j), (36, 86 + j, 24, 96 + j, 8, 97 + j), (-17, 98 + j), (-32, 98 + j, -57, 72 + j, -61, 62 + j), (-71, 12))), True)
    R(X(-73, 72, "4fffde83", "00ff9a54", "17215d90", "5a233868", "92352042"), -90, -135, 90, 112)
    R(G(38, 110, "00222255", "59333047"), -90, 38, 90, 120)
    glow(-61, -19, 93, warm, int(60 * k))
    glow(71, 28, 69, rim, int(100 * k))
    m.c.restore()
    L(warm, 1.6, *B.c((-68, 10), (-59, 58), (-42, 77 + j)))
    L(rim, 2, *B.c((67, 8), (64, 41, 54, 65 + j)))


def feat(B, st, spec, pal, my=53, nw=1.0):
    for s in (-1, 1):
        tr(B.T.a * 9, 0)
        eye(B.T, s, st, spec)
        pop()
    nose(B, pal, nw)
    tr(B.T.a * 9, 0)
    mouth(B.T, my + B.j * 0.2, st, spec)
    pop()


BLOND = dict(hi="ffce97", base="efba8e", mid="d99777", shade="ac675b", glow="ffda9d", ear="b67060", line="864253", nose="b9765e", hi2="ffdea3")
TANNED = dict(BLOND, hi="ffcb95", base="e9b288", mid="cf8d6f", shade="a15d54", glow="ffd69b", ear="ab6656")
OLD = dict(BLOND, hi="fcc9a2", base="e8b194", mid="cf8c78", shade="a4625f", glow="ffd8b2", ear="b06c62", nose="b26e62")
DARKER = dict(BLOND, hi="ffc88e", base="e5aa7c", mid="c98764", shade="9a584d", glow="ffd394", ear="a8624e", nose="ad6a50")


def head_vadim(st, warm="ffbf78", rim="f37259", rk=1.0):
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), open_=8 * st.get("open", 0))
    skin(B, BLOND)
    feat(B, st, dict(SK, ex=30, iris=("16243c", "457482", "a5c1bb"), brow="512938", browL="ab6242", browW=1.0), BLOND)
    H = lambda *p: B.f(*p, h=2) if B.T.a else list(p)
    P(G(-106, -10, "f2c07b", "b98049", "69443a"), *H((-70, 4), (-81, -44, -80, -88, -36, -100), (-3, -113, 36, -102, 43, -88), (69, -87, 85, -52, 69, 7), (58, -12), (55, -53, 37, -68), (17, -53, -28, -57, -54, -35), (-64, -27, -70, 4)))
    P("784432", *H((-73, -17), (-62, -61, -19, -49, 36, -74), (14, -51, -20, -52, -45, -40), (-62, -32, -64, -13), (-68, -1)))
    L("ffe29d", 3, *H((-74, -41), (-65, -105, 1, -105, 32, -91)))
    for i in range(3):
        L("eeb670", 1.6, *H((-68 + 5 * i, -40 - i * 7), (-44, -83 - i * 9, 8, -68 - i * 9, 32, -86 - i * 2)))
    L("ffd293", 2, *H((44, -83), (67, -74, 65, -42)))
    P("90553a", *H((38, -73), (1, -37, -20, -54, -44, -25), (-30, -54, 16, -56, 38, -73)))
    L("ffecb3", 2.1, *H((-70, -18), (-68, 12), (-61, 48)))
    air(B, warm, rim, rk)
    for i in range(6):
        L("96ffdf94", 1.2, *H((-71 + i * 3, -45 - i * 6), (-59, -92 - i * 3, 2, -80 - i * 5, 36, -90)))
    P("855033", *H((34, -72), (18, -52, -29, -56, -37, -20), (-38, -51, 12, -54, 34, -72)))
    L("ffcf86", 1, *H((-37, -28), (-27, -58, 17, -49, 36, -73)))


def shadow_beard(B, col, a1, a2):
    """Щетина мягким тоном: без чёткого края."""
    j = B.j
    m.c.save()
    m.c.clipPath(m.path(B.c(*contour(j))), True)
    p = m.path(B.f((-73, 8), (-60, 40, -46, 46, -34, 44), (-18, 36, -8, 38, 0, 39), (8, 38, 18, 36, 34, 44), (46, 46, 60, 40, 73, 8)) + [(95, 130), (-95, 130)])
    m.c.drawPath(p, paint(a1 + col, 9))
    m.c.drawPath(p, paint(a2 + col, 3))
    m.c.restore()


def head_max(st, warm="ffbf78", rim="f37259", rk=1.0):
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=0.98, cheek=0.99, jaw=0.96, chin=3, open_=8 * st.get("open", 0))
    a = B.T.a
    # затылок виден при повороте
    P(G(-105, 25, "3a262b", "1c131c"), *B.c((-66 - a * 24, 16), (-86 - a * 20, -30, -80, -88, -34, -98), (8, -110, 60, -104, 74, -60), (86 - a * 20, -20, 68 - a * 22, 16), (40, 0), (-40, 0)))
    skin(B, TANNED)
    shadow_beard(B, "4a2f36", "40", "24")
    x, y = B.f((0, 60 + B.j * 0.4))[0]
    P("50" + TANNED["base"], (x - 25, y - 6), (x, y - 14, x + 25, y - 6), (x, y + 10, x - 25, y - 6))
    feat(B, st, dict(SK, ex=30, iris=("1b2c40", "4f7f9a", "b5d3dc"), brow="2e1c24", browL="7a4f48", browW=1.12, lip="a65a4f"), TANNED, my=54)
    H = lambda *p: B.f(*p, h=2)
    # короткая тёмная стрижка: одна крупная форма и пробор, тонкие пряди
    P(G(-112, -8, "6d4a40", "402a2e", "21161e"), *H((-69, 2), (-80, -40, -80, -84, -46, -99), (-14, -118, 34, -116, 58, -94), (76, -80, 78, -42, 68, 2), (62, -20), (62, -44, 52, -58), (36, -70, 14, -64, -10, -62), (-38, -60, -56, -50, -60, -26), (-63, -12)))
    P("2a1a20", *H((-61, -20), (-58, -52, -30, -56, -8, -60), (20, -66, 40, -68, 53, -57), (38, -80, 6, -76, -20, -72), (-50, -68, -64, -48, -61, -20)))
    L("a87a5e", 2.6, *H((-73, -38), (-72, -92, -28, -108, 14, -107)))
    for i in range(4):
        L("7d5548", 1.5, *H((-64 + i * 6, -44 - i * 8), (-48 + i * 5, -84 - i * 5, -10 + i * 6, -84 - i * 7, 34 + i * 5, -92 + i * 3)))
    L("8c6252", 1.8, *H((56, -90), (71, -74, 67, -40)))
    if st.get("smirk", 0) > 0.2 or st.get("smile", 0) > 0.3:
        L("80" + TANNED["line"], 1.4, *B.f((30, 36), (38, 42, 35, 56)))
    air(B, warm, rim, rk)
    for i in range(5):
        L("70e0a880", 1.1, *H((-70 + i * 4, -46 - i * 7), (-58 + i * 3, -92 - i * 2, -14, -92 - i * 4, 30, -100)))


def head_boss(st, warm="ffbf78", rim="f37259", rk=1.0):
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=1.0, cheek=1.03, jaw=1.09, chin=4, open_=8 * st.get("open", 0))
    a = B.T.a
    P(G(-105, 30, "cfc9ce", "8d8696"), *B.c((-67 - a * 24, 24), (-86 - a * 20, -24, -82, -84, -38, -98), (6, -112, 60, -106, 75, -62), (86 - a * 20, -18, 67 - a * 22, 24), (40, 0), (-40, 0)))
    skin(B, OLD, 1.06)
    ln = OLD["line"]
    # возраст тонкими линиями
    for i, y in enumerate((-37, -46)):
        L("66" + ln, 1.2, *B.f((-32 + i * 4, y), (-10, y - 5, 4, y), (18, y + 3, 34 - i * 4, y - 1)))
    for s in (-1, 1):
        L("a0" + ln, 1.4, *B.f((s * 16, 31), (s * 31, 42, s * 33, 60)))
        L("60" + ln, 1.1, *B.f((s * 45, 66 + B.j), (s * 46, 78 + B.j, s * 35, 88 + B.j)))
        L("70" + ln, 1.0, *B.f((s * 53, 4), (s * 61, 9)))
        L("70" + ln, 1.0, *B.f((s * 53, 0), (s * 62, -1)))
        if st.get("angry", 0) > 0.15:
            L("90" + ln, 1.3, *B.f((s * 5, -13), (s * 7, -20, s * 5, -26)))
    feat(B, st, dict(SK, ex=30, ez=0.97, lid=0.42, bags=1, iris=("22303a", "5c7482", "a9b8bb"), brow="8a8089", browL="ece6e2", browW=1.12, browUp=3.5, lip="a55d54", lipH=0.75, lidc="d29a80"), OLD, my=57, nw=1.14)
    H = lambda *p: B.f(*p, h=2)
    # седина той же лепки: зачёс назад и вбок
    P(G(-112, 0, "fffaf2", "cfc8cd", "8b8394"), *H((-70, 8), (-82, -36, -80, -84, -42, -99), (-8, -116, 40, -112, 58, -92), (78, -78, 79, -40, 69, 8), (61, -14), (61, -44, 48, -62), (34, -76, 14, -74, 0, -70), (-26, -62, -52, -56, -58, -30), (-63, -14)))
    P("9d95a4", *H((-62, -16), (-58, -52, -32, -60, -4, -70), (14, -76, 32, -78, 47, -64), (34, -88, 4, -84, -18, -78), (-50, -70, -66, -50, -62, -16)))
    L("ffffff", 2.8, *H((-74, -36), (-72, -94, -26, -108, 14, -104)))
    for i in range(4):
        L("a69fae", 1.5, *H((-66 + i * 6, -42 - i * 8), (-50 + i * 5, -84 - i * 5, -10 + i * 6, -86 - i * 6, 36 + i * 4, -92 + i * 3)))
    L("f4eff0", 1.8, *H((56, -88), (72, -72, 67, -34)))
    air(B, warm, rim, rk)
    for i in range(5):
        L("90fff6e6", 1.1, *H((-70 + i * 4, -44 - i * 7), (-58 + i * 3, -90 - i * 2, -14, -92 - i * 4, 32, -98)))


def head_misha(st, warm="ffbf78", rim="f37259", rk=1.0):
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=0.99, cheek=1.02, jaw=1.02, chin=2, open_=8 * st.get("open", 0))
    a, pal = B.T.a, DARKER
    top = [(-73, 2), (-82, -62, -56, -110, -2, -111), (54, -110, 80, -62, 70, 2)]
    P([-60, -100, 60, 10, [pal["glow"], pal["base"], pal["mid"]]], *B.c(*top))
    m.c.save()
    m.c.clipPath(m.path(B.c(*top)), True)
    o = -a * 34
    m.c.drawPath(m.path(B.c((43 + o, -60), (48 + o, -84, 30 + o, -100, 8, -114), (110, -120), (110, 10), (52 + o, 10))), paint("e0" + pal["shade"], 5))
    m.c.drawPath(m.path(B.c((-58, -48), (-54, -86, -28, -99, 4, -99), (-22, -90, -42, -76, -46, -46))), paint("90fff0cc", 4))
    m.c.restore()
    skin(B, pal, 0.98)
    # стык лба и темени закрыт общим тоном
    m.c.drawPath(m.path(B.c((-66, -44), (-30, -78, 10, -84, 34, -72), (20, -58), (-20, -60, -48, -48, -62, -32))), paint("ff" + pal["hi"], 7))
    shadow_beard(B, "3a2226", "66", "38")
    x, y = B.f((0, 58 + B.j * 0.4))[0]
    P("60" + pal["base"], (x - 26, y - 6), (x, y - 15, x + 26, y - 6), (x, y + 12, x - 26, y - 6))
    L("60" + pal["line"], 1.2, *B.f((-30, -40), (-8, -45, 4, -41), (18, -38, 32, -42)))
    feat(B, st, dict(SK, ex=30, lid=0.18, iris=("2a1712", "6d4024", "c08a50"), brow="35201f", browL="7c5145", browW=1.22, lip="a45a4a"), pal, my=54, nw=1.10)
    for s in (-1, 1):
        L("70" + pal["line"], 1.3, *B.f((s * 17, 31), (s * 31, 38, s * 34, 52)))
    full = B.c((-73, 2), (-82, -62, -56, -110, -2, -111), (54, -110, 80, -62, 70, 2), (66, 45, 59, 66 + B.j), (36, 86 + B.j, 24, 96 + B.j, 8, 97 + B.j), (-17, 98 + B.j), (-32, 98 + B.j, -57, 72 + B.j, -61, 62 + B.j))
    air(B, warm, rim, rk, full)
    L("c0" + warm, 1.6, *B.c((-73, 2), (-78, -58, -56, -102, -16, -109)))


HEADS = dict(max=head_max, boss=head_boss, misha=head_misha, vadim=head_vadim)
