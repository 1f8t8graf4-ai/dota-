"""Люди «Подписи» v2 одной рисовкой — как Вадим из «Драйва»: плоскости света, глаз с бликом, тонкие линии.

У каждого свой череп: контур лица и макушка задаются своими точками (лоб, скула, щека, угол челюсти,
подбородок), а не общим контуром «Драйва» с растяжкой. Глаза, нос и рот стоят на своих местах
(у ребёнка глаза ниже середины головы, у старика подбородок тяжелее).
Руки — на суставах «Драйва 2» (figure.arm): плечо, локоть и кисть считаются в объёме, рукав гнётся в локте.

bust(кто, выражение, x, y, масштаб, arms=("down", "down")) — голова в (x, y), лицо шириной ≈ 145·масштаб.
Лист для проверки: python lyudi.py лист out.jpg
"""
import sys
from math import sin

import kit  # noqa: F401  пути к «Драйву 2»
import body as Bd
import heads as Hd
import lica
import kisti  # noqa: F401  плоские кисти вместо картинок «Драйва 2»
from figure import CLOTH, Lens, arm, v
from heads import SK, Build, Turn, air
from kit import G, L, P, X, m, mix, pop, tr

# ——— палитры кожи ———
TANNED, OLD, DARKER = Hd.TANNED, Hd.OLD, Hd.DARKER
FAIR = dict(Hd.BLOND, hi="ffd9b6", base="f3c3a2", mid="dca085", shade="b37466", glow="ffe2c0", ear="c07c6c", line="8c4a58", nose="c88672", hi2="ffe6c6")
PALE = dict(Hd.BLOND, hi="fbdcc8", base="ecc4ae", mid="d3a291", shade="a97b78", glow="ffe5d2", ear="be8a80", line="8a5a62", nose="c4917f", hi2="fde8d8")
RUDDYF = dict(OLD, hi="f8c2a0", base="e2a68a", mid="c98670", shade="9c5a56", glow="ffd0ae", ear="ad6a5e", nose="b46c5c")


def catmull(pts, closed=True):
    """Гладкий контур через точки: Catmull-Rom → кривые Безье в формате путей «Драйва»."""
    n = len(pts)
    out = [pts[0]]
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        out.append((*c1, *c2, *p2))
    return out


def mirror_half(half):
    """Правая половина (сверху вниз до середины подбородка) → весь симметричный контур."""
    left = [(-x, y) for x, y in reversed(half) if x > 0.5]
    return half + left


def face_pts(spec, j=0.0):
    """Лицо целиком: лоб дугой до линии волос (fh), дальше по своей половине вниз и зеркально."""
    h = [(x, y + (j if y > 50 else j * max(0, (y - 20) / 30))) for x, y in spec["face"]]
    xt, yt = h[0]
    fh = spec.get("fh", yt - 44)
    brow = [(-xt * 0.72, fh + 10), (0, fh), (xt * 0.72, fh + 10)]
    return brow + mirror_half(h)


def crown_pts(spec):
    """Макушка по эллипсу от виска до темени: округлая, без плоской крышки."""
    from math import cos, pi, sin
    xt, yt = spec["face"][0]
    top, bulge = spec["top"], spec.get("bulge", 1.06)
    rx, ry = xt * bulge, yt - top
    return [(rx * cos(a), yt - ry * sin(a)) for a in [pi / 2 * k / 6 for k in range(7)]][::-1]


def width_at(spec, y):
    h = spec["face"]
    for (x0, y0), (x1, y1) in zip(h, h[1:]):
        if y0 <= y <= y1:
            return x0 + (x1 - x0) * (y - y0) / max(1e-6, y1 - y0)
    return h[0][0]


def skull_pts(spec, j=0.0):
    """Контур лица вместе с макушкой — область, где лежит свет сцены."""
    crown = crown_pts(spec)  # от темени (0, top) к боку головы (rx, yt)
    half = [(x, y + (j if y > 50 else j * max(0, (y - 20) / 30))) for x, y in spec["face"]]
    pts = [(-x, y) for x, y in reversed(crown) if x > 0.5] + crown + half[1:] + [(-x, y) for x, y in reversed(half[1:]) if x > 0.5]
    return catmull(pts)


class Head:
    """Голова человека по своему черепу."""

    def __init__(self, spec, st):
        self.s, self.st = spec, st
        self.B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), open_=7 * st.get("open", 0))
        self.j = self.B.j

    def C(self, *pts):
        return self.B.c(*pts)

    def F(self, *pts, h=0.0):
        return self.B.f(*pts, h=h)

    def contour(self):
        return self.C(*catmull(face_pts(self.s, self.j)))

    def skull(self):
        return self.C(*skull_pts(self.s, self.j))

    def ears(self, pal):
        a = self.B.T.a
        ey = self.s.get("eary", 10)
        ew = width_at(self.s, ey) - 2
        k = self.s.get("eark", 1.0)
        for sd in (-1, 1):
            if sd * a > -0.12 and 1 - max(0, sd * a) * 2.2 > 0.1:
                Hd.one_ear(sd * ew + a * 9, ey + 3, sd * (1 - max(0, sd * a) * 1.8) * k, pal, k)

    def skin(self, pal, young=False):
        s, j, a = self.s, self.j, self.B.T.a
        fw = width_at(s, 10) / 70.0
        self.ears(pal)
        cont = self.contour()
        P([-61, -25, 64, 28, [pal["hi"], pal["base"], pal["mid"]]], *cont)
        o = -a * 34
        m.c.save()
        m.c.clipPath(m.path(cont), True)
        sx = lambda x: x * fw
        P(("b0" if young else "ff") + pal["shade"], *self.C((sx(43) + o, -70), (120, -74), (120, 15), (120, 80, 90, 120 + j), (40, 140 + j, 10, 125 + j), (-12, 115 + j), (-32, 104 + j, -49, 82 + j), (0, 96 + j, sx(27) + o * 0.3, 86 + j), (sx(50) + o * 0.7, 58, sx(41) + o, 38), (sx(51) + o, 19), (sx(53) + o, -29)))
        P(pal["glow"], *self.C((-sx(67), -40), (-sx(34), -68), (sx(16), -76), (-sx(38), -33, -sx(65), -20)))
        cy = max(y for _, y in s["face"]) + j
        P("50" + pal["shade"], *self.C((-sx(40), cy - 26), (-sx(20), cy - 6, sx(20), cy - 6, sx(40), cy - 26), (sx(50), cy + 30), (-sx(50), cy + 30)))
        if young:
            for sd in (-1, 1):
                m.E("22ff7a7a", sd * sx(40), 36, 20, 12)
        m.c.restore()
        if not young:
            for sd in (-1, 1):
                L("40" + pal["line"], 1.1, *self.F((sd * 15, 31), (sd * 21, 34, sd * 26, 43)))
        L(pal["line"], 1.1, *self.F((-9, cy - 22), (0, cy - 19, 9, cy - 22)))

    def features(self, pal, eye_spec):
        s, st = self.s, self.st
        for sd in (-1, 1):
            tr(self.B.T.a * 9, 0)
            Hd.eye(self.B.T, sd, st, eye_spec)
            pop()
        ny, nl, nw = s.get("nose", (0, 1.0, 1.0))
        tr(0, ny - 8 * (nl - 1), 1, 0, nl)
        Hd.nose(self.B, pal, nw)
        pop()
        tr(self.B.T.a * 9, 0)
        Hd.mouth(self.B.T, s.get("my", 54) + self.j * 0.2, st, eye_spec)
        pop()

    def air(self, warm, rim, k=1.0):
        air(self.B, warm, rim, k, self.skull())


# ——— черепа: правая половина лица (висок → подбородок) и макушка (темя → висок) ———
SPEC = dict(
    max=dict(face=[(68, -52), (72, 4), (67, 40), (61, 64), (44, 88), (17, 100), (0, 102)], top=-116, fh=-94, my=56, nose=(0, 1.05, 1.0)),
    shef=dict(face=[(74, -46), (80, 8), (84, 44), (82, 72), (62, 98), (32, 111), (0, 113)], top=-112, fh=-90, bulge=1.03, my=61, nose=(2, 1.08, 1.2), eary=8),
    paris=dict(face=[(64, -58), (66, -2), (57, 36), (50, 68), (34, 96), (12, 114), (0, 116)], top=-124, fh=-98, my=63, nose=(0, 1.22, 0.92)),
    misha=dict(face=[(78, -42), (80, 6), (80, 40), (77, 70), (55, 95), (24, 105), (0, 106)], top=-114, fh=-92, bulge=1.02, my=56, nose=(0, 1.0, 1.12)),
    yulia=dict(face=[(66, -48), (68, 2), (62, 36), (47, 70), (19, 94), (0, 96)], top=-108, fh=-90, my=56, nose=(0, 0.88, 0.82)),
    lyosha=dict(face=[(74, -40), (75, 8), (71, 38), (56, 66), (24, 88), (0, 90)], top=-118, fh=-90, bulge=1.05, my=54, nose=(4, 0.84, 0.82), eark=1.06, eary=12),
)


def head_max(st, warm, rim, rk=1.0):
    h = Head(SPEC["max"], st)
    a = h.B.T.a
    H = lambda *p: h.F(*p, h=2)
    P(G(-120, 25, "3a262b", "1c131c"), *h.C((-66 - a * 24, 16), (-88 - a * 20, -30, -82, -96, -36, -112), (8, -126, 62, -116, 76, -64), (88 - a * 20, -20, 68 - a * 22, 16), (40, 0), (-40, 0)))
    h.skin(TANNED)
    Hd.shadow_beard(h.B, "4a2f36", "40", "24")
    h.features(TANNED, dict(SK, ex=30, ey=0, iris=("1b2c40", "4f7f9a", "b5d3dc"), brow="2e1c24", browL="7a4f48", browW=1.12, lip="a65a4f"))
    P(G(-128, -8, "6d4a40", "402a2e", "21161e"), *H((-70, 0), (-82, -44, -82, -94, -46, -114), (-12, -134, 36, -132, 60, -108), (78, -90, 80, -44, 70, 0), (64, -22), (64, -48, 54, -62), (36, -76, 14, -70, -10, -68), (-38, -66, -58, -54, -62, -28), (-64, -12)))
    P("2a1a20", *H((-62, -22), (-58, -56, -30, -60, -8, -64), (20, -70, 40, -72, 54, -60), (38, -84, 6, -80, -20, -76), (-50, -72, -64, -50, -62, -22)))
    L("a87a5e", 2.6, *H((-74, -40), (-72, -100, -28, -122, 14, -122)))
    for i in range(4):
        L("7d5548", 1.5, *H((-64 + i * 6, -46 - i * 8), (-48 + i * 5, -90 - i * 5, -10 + i * 6, -94 - i * 7, 34 + i * 5, -104 + i * 3)))
    if st.get("smirk", 0) > 0.2 or st.get("smile", 0) > 0.3:
        L("80" + TANNED["line"], 1.4, *h.F((30, 38), (38, 44, 35, 58)))
    h.air(warm, rim, rk)


def head_shef(st, warm, rim, rk=1.0):
    h = Head(SPEC["shef"], st)
    H = lambda *p: h.F(*p, h=2)
    h.skin(RUDDYF)
    ln = RUDDYF["line"]
    for sd in (-1, 1):
        L("90" + ln, 1.4, *h.F((sd * 17, 33), (sd * 36, 46, sd * 38, 66)))
        L("70" + ln, 1.3, *h.F((sd * 50, 70 + h.j), (sd * 54, 86 + h.j, sd * 40, 98 + h.j)))
    L("60" + ln, 1.2, *h.F((-30, 104 + h.j), (0, 110 + h.j, 30, 104 + h.j)))
    for i, y in enumerate((-40, -50)):
        L("55" + ln, 1.1, *h.F((-30 + i * 4, y), (-8, y - 4, 6, y), (20, y + 3, 32 - i * 4, y - 1)))
    h.features(RUDDYF, dict(SK, ex=31, ey=2, lid=0.45, bags=1, iris=("22303a", "5c7482", "a9b8bb"), brow="3a3034", browL="8a8086", browW=1.15, browUp=4.5, lip="a55d54", lipH=0.7, lidc="d29a80"))
    lica.glasses(h.B)
    P(G(-118, -20, "7a706a", "463c38", "241e20"), *H((-76, -18), (-84, -58, -74, -100, -30, -112), (10, -120, 60, -112, 76, -86), (86, -60, 82, -36, 76, -18), (66, -34), (62, -60, 44, -74, 24, -72), (8, -86, -20, -84, -34, -72), (-52, -70, -64, -56, -68, -30)))
    L("c8c0b8", 2.2, *H((-78, -40), (-74, -92, -30, -112, 10, -114)))
    for sd in (-1, 1):
        P("a8a09c", *H((sd * 76, -18), (sd * 80, -36, sd * 76, -50), (sd * 68, -44)))
    h.air(warm, rim, rk)


def head_paris(st, warm, rim, rk=1.0):
    h = Head(SPEC["paris"], st)
    H = lambda *p: h.F(*p, h=2)
    h.skin(OLD)
    ln = OLD["line"]
    for sd in (-1, 1):
        L("b0" + ln, 1.5, *h.F((sd * 14, 36), (sd * 30, 50, sd * 32, 72)))
        P("40" + OLD["shade"], *h.F((sd * 40, 34), (sd * 56, 40, sd * 54, 62), (sd * 46, 56)))
    for i, y in enumerate((-48, -60, -72)):
        L("55" + ln, 1.0, *h.F((-26, y), (0, y - 4, 26, y)))
    h.features(OLD, dict(SK, ex=28, ey=-2, lid=0.32, iris=("22303a", "5c7482", "a9b8bb"), brow="8a8089", browL="ece6e2", browW=0.95, browUp=2, lip="a45c54", lipH=0.6, lidc="d29a80", mw=0.92))
    P("c8c2c4", *h.F((-26, 53), (-10, 47, 10, 47, 26, 53), (12, 54, -12, 54, -26, 53)))
    P(G(-140, -40, "fffaf2", "cfc8cd", "8b8394"), *H((-66, -40), (-74, -96, -40, -134, 0, -138), (40, -134, 72, -100, 66, -40), (58, -76, 30, -90, 0, -92), (-30, -90, -58, -76, -66, -40)))
    for i in range(5):
        L("a8a2ac", 1.3, *H((-50 + i * 24, -90 + abs(i - 2) * 2), (-46 + i * 22, -118, -40 + i * 20, -134)))
    h.air(warm, rim, rk)


def head_misha(st, warm, rim, rk=1.0):
    h = Head(SPEC["misha"], st)
    a, pal = h.B.T.a, DARKER
    sk = h.skull()
    P([-60, -110, 60, 10, [pal["glow"], pal["base"], pal["mid"]]], *sk)
    m.c.save()
    m.c.clipPath(m.path(sk), True)
    o = -a * 34
    m.c.drawPath(m.path(h.C((46 + o, -60), (52 + o, -94, 30 + o, -114, 8, -132), (120, -140), (120, 10), (56 + o, 10))), Hd.paint("e0" + pal["shade"], 5))
    m.c.drawPath(m.path(h.C((-60, -50), (-56, -96, -28, -110, 6, -112), (-22, -100, -44, -84, -48, -48))), Hd.paint("90fff0cc", 4))
    m.c.restore()
    h.skin(pal)
    Hd.shadow_beard(h.B, "3a2226", "70", "40")
    h.features(pal, dict(SK, ex=31, lid=0.18, iris=("2a1712", "6d4024", "c08a50"), brow="35201f", browL="7c5145", browW=1.3, lip="a45a4a"))
    for sd in (-1, 1):
        L("70" + pal["line"], 1.3, *h.F((sd * 18, 33), (sd * 32, 40, sd * 36, 56)))
    h.air(warm, rim, rk)
    if st.get("paci", 0):
        pacifier()


def yulia_back(st):
    """Волосы Юли за спиной: рисуются до парки, поэтому не закрывают грудь."""
    a = st.get("yaw", 0)
    P(G(-110, 260, "2a2230", "16121c", "0c0a12"), (-82 - a * 20, -40), (-94, -104, -40, -126, 4, -124), (52, -124, 96, -100, 88, -40), (98, 40, 104, 160, 116, 250), (70, 262, -70, 262, -116, 250), (-104, 160, -98, 40, -82 - a * 20, -40))


def head_yulia(st, warm, rim, rk=1.0):
    h = Head(SPEC["yulia"], st)
    H = lambda *p: h.F(*p, h=2)
    if not st.get("body"):
        yulia_back(st)
    h.skin(FAIR, young=True)
    h.features(FAIR, dict(SK, ex=29, ez=1.12, lid=0.05, iris=("1d1614", "4a3a2e", "a08260"), brow="2a1c20", browL="6a5458", browW=0.66, browUp=2.0, lip="c96a6e", lipL="eeaaa4", lipH=1.25, crease="e0aa98", lidc="f0bca4", mw=0.86, socket="40603848"))
    for sd in (-1, 1):
        x, y = h.B.T.one(sd * 29, 0)
        L("c0181018", 2.2, *h.F((x - sd * 17, y - 1), (x - sd * 4, y - 9, x + sd * 10, y - 8, x + sd * 21, y - 4)))
    P(G(-124, -20, "3a3040", "1e1824", "120e16"), *H((-70, -30), (-78, -86, -44, -122, 0, -124), (44, -122, 78, -86, 70, -30), (62, -64, 34, -86, 2, -96), (-30, -86, -62, -64, -70, -30)))
    for sd in (-1, 1):
        P(G(-40, 200, "2a2232", "17121c", "0e0b12"), *H((sd * 58, -70), (sd * 94, -36, sd * 100, 60, sd * 102, 150), (sd * 106, 190, sd * 98, 210, sd * 88, 214), (sd * 76, 180, sd * 70, 120, sd * 66, 60), (sd * 62, 10, sd * 56, -26, sd * 58, -70)))
        for k in range(3):
            L("50786a80", 1.3, *H((sd * (66 + k * 9), -20), (sd * (78 + k * 8), 60, sd * (84 + k * 5), 140, sd * (88 + k * 3), 200)))
    L("a0605870", 2, *H((-4, -96), (-30, -110, -50, -100)))
    h.air(warm, rim, rk * 0.9)


def head_lyosha(st, warm, rim, rk=1.0):
    h = Head(SPEC["lyosha"], st)
    a, pal = h.B.T.a, PALE
    sk = h.skull()
    P([-60, -120, 60, 10, [pal["glow"], pal["base"], pal["mid"]]], *sk)
    m.c.save()
    m.c.clipPath(m.path(sk), True)
    o = -a * 34
    m.c.drawPath(m.path(h.C((48 + o, -60), (54 + o, -100, 32 + o, -120, 8, -150), (120, -150), (120, 10), (58 + o, 10))), Hd.paint("a0" + pal["shade"], 5))
    m.c.drawPath(m.path(h.C((-60, -56), (-56, -104, -28, -120, 4, -122), (-22, -110, -42, -92, -46, -54))), Hd.paint("a0fff4e6", 4))
    m.c.restore()
    h.skin(pal, young=True)
    for sd in (-1, 1):
        x, y = h.B.T.one(sd * 29, 4)
        L("2aa07a88", 5, *h.F((x - 13, y + 12), (x, y + 17, x + 13, y + 12)))
    h.features(pal, dict(SK, ex=29, ey=4, ez=1.16, lid=0.0, iris=("1c2430", "4f6a80", "b6c8d2"), brow="40b08a84", browL="d0aca4", browW=0.5, lip="c98a84", lipL="eebab0", lipH=0.85, crease="e2b8a8", lidc="eec8b4", mw=0.78, socket="38806070"))
    h.air(warm, rim, rk * 0.8)


def head_vadim(st, warm, rim, rk=1.0):
    Hd.head_vadim(st, warm, rim, rk)


def pacifier():
    """Соска во рту Миши: «Имидж, Макс. Имидж!»"""
    tr(0, 60)
    P(G(-14, 14, "ff8fd0", "e44a9c", "9a2068"), (-30, -9), (30, -9), (34, 0, 30, 10), (-30, 10), (-34, 0, -30, -9))
    m.E("f4f0ff", 0, 0, 13, 13)
    m.E("d03a8c", 0, 0, 9, 9)
    L("d0ffffff", 2, (-24, -6), (-6, -8))
    L("c0f0d0ff", 3, (0, 10), (-14, 26, -2, 40, 0, 40), (2, 40, 14, 26, 0, 10))
    pop()


def red_nose(st, k=1.0):
    x, y = Build(Turn(st.get("yaw", 0), st.get("nod", 0))).f((2, 26), h=18)[0]
    m.E("701010", x + 2, y + 4, 19 * k, 18 * k)
    P([0, y - 18 * k, 0, y + 18 * k, ["ff5a4a", "e01c1c", "8e0a12"]], (x - 18 * k, y), (x - 18 * k, y - 18 * k, x + 18 * k, y - 18 * k, x + 18 * k, y), (x + 18 * k, y + 18 * k, x - 18 * k, y + 18 * k, x - 18 * k, y))
    m.E("c0ffffff", x - 6 * k, y - 7 * k, 5 * k, 4 * k)


HEADS = dict(max=head_max, maxd=head_max, clown=head_max, shef=head_shef, paris=head_paris, misha=head_misha, vadim=head_vadim, yulia=head_yulia, lyosha=head_lyosha)


def head(who, st, warm="ffbf78", rim="f37259", rk=1.0):
    HEADS[who](st, warm, rim, rk)
    if who == "clown" or st.get("nose"):
        red_nose(st, st.get("nose", 1.0))


# ——— одежда ———
CLOTH["olive"] = dict(deep="2a2e1a", dark="3f4428", base="5e6339", lit="7a7f4c", hi="a9ae74", line="b4b884")
CLOTH["pjs"] = dict(deep="5a7290", dark="7a92ae", base="9cb2c8", lit="bccde0", hi="dfe8f2", line="eef2f8")
Bd.WEAR["paris"] = dict(cl="coal", tie=("2f3a5c", "1c2440", "0b1020"), skin=Bd.RUDDY, wide=0.94, neck=(36, "b0705f", "7a4744"))
Bd.WEAR["max"] = dict(Bd.WEAR["max"], neck=(40, "b8735c", "80443f"))
Bd.WEAR["vadim"] = dict(Bd.WEAR["vadim"], neck=(40, "a35d4c", "753743"))
Bd.WEAR["shef"] = dict(cl="coal", tie=("a8323c", "701a2a", "2c0a18"), stripe="d8a860", skin=Bd.RUDDY, wide=1.18, neck=(54, "a8685c", "743f42"), vest=True)
SKIN = dict(max=Bd.TAN, maxd=Bd.TAN, clown=Bd.TAN, shef=Bd.RUDDY, paris=Bd.RUDDY, misha=Bd.OLIVE, vadim=Bd.hand.SKIN,
            yulia=dict(Bd.hand.SKIN, hi="ffdcc0", base="f2c4a6", mid="dca288", shade="b47864", deep="7a4048"),
            lyosha=dict(Bd.hand.SKIN, hi="fbe0d0", base="ecc8b4", mid="d4a694", shade="aa7c78", deep="7a5058"))
CL = dict(max="blue", maxd="blue", clown="blue", shef="coal", paris="coal", misha="linen", vadim="navy", yulia="olive", lyosha="pjs")
WIDE = dict(shef=1.18, paris=0.94, misha=1.10, yulia=0.9, lyosha=0.72)


def parka(breath=0.0, rim="74cadd", warm="edac71", hem=560):
    """Оливковая парка Юли с меховым капюшоном."""
    y = -3 * breath
    body = [(-48, 70), (-100, 96 + y, -160, 100 + y, -176, 140 + y), (-160, 320), (-152, 450, -150, hem), (150, hem), (152, 450, 160, 320), (176, 140 + y), (160, 100 + y, 100, 96 + y, 48, 70)]
    P(X(-180, 180, "8a8f5a", "6f7444", "4f5432", "5e6339", "3c4026"), *body)
    m.c.save()
    m.c.clipPath(m.path(body), True)
    for q in ([(-120, 200), (-90, 260, -100, 360, -126, 430)], [(60, 220), (96, 300, 90, 400, 120, 470)], [(-10, 300), (-14, 400, -6, 480, -12, hem)]):
        L("90343820", 4, *q)
    m.c.restore()
    fur = [(-176, 128), (-150, 74, -90, 56, -46, 74), (-20, 110, 20, 110, 46, 74), (90, 56, 150, 74, 176, 128), (150, 150, 110, 132, 70, 132), (30, 150, -30, 150, -70, 132), (-110, 132, -150, 150, -176, 128)]
    P(G(56, 150, "efe4cf", "cbb796", "8f7a5c"), *fur)
    for i in range(46):
        u = i / 45
        x = mix(-168, 168, u)
        yy = 92 + 30 * abs(2 * u - 1) ** 1.6 - 18 * (1 - abs(2 * u - 1))
        L("b0f6eedc" if i % 2 else "a0a08a6a", 2.2, (x, yy), (x + 5 * sin(i * 1.7), yy - 16 - 6 * sin(i * 2.9)))
    L("c0" + warm, 2.4, (-170, 132 + y), (-150, 104 + y, -104, 98 + y))
    L("90" + rim, 2.4, (104, 98 + y), (150, 100 + y, 172, 124 + y))


def pajama(breath=0.0, rim="74cadd", warm="edac71", hem=520):
    """Больничная пижама Лёши в полоску, узкие детские плечи."""
    y = -2 * breath
    body = [(-38, 60), (-80, 80 + y, -124, 86 + y, -138, 120 + y), (-128, 300), (-122, 420, -120, hem), (120, hem), (122, 420, 128, 300), (138, 120 + y), (124, 86 + y, 80, 80 + y, 38, 60)]
    P(X(-140, 140, "c6d6e6", "a7bcd2", "8aa2bc", "9cb2c8", "6f86a2"), *body)
    m.c.save()
    m.c.clipPath(m.path(body), True)
    for k in range(-7, 8):
        L("5a7898b8", 7, (k * 38, 40), (k * 38 + 30, hem))
    m.c.restore()
    P("eef2f8", (-50, 70), (-10, 120), (0, 104), (10, 120), (50, 70), (30, 66), (0, 92), (-30, 66))
    L("c0" + warm, 2.2, (-132, 116 + y), (-116, 90 + y, -80, 84 + y))
    L("90" + rim, 2.2, (80, 84 + y), (116, 88 + y, 134, 110 + y))


def dirt():
    """Мусор на костюме: пятна, очистки, мокрые разводы."""
    for (x, y, r, c) in ((-120, 220, 34, "70283018"), (90, 300, 26, "60302818"), (-40, 420, 40, "60241c12"), (130, 160, 22, "70404a20")):
        m.E(c, x, y, r, r * 0.7)
    P("c8b23c", (-150, 150), (-120, 132, -96, 150, -104, 176), (-128, 182, -150, 168, -150, 150))
    L("7a6420", 2, (-146, 154), (-120, 146, -108, 170))
    P("8a9a7a", (80, 400), (120, 380), (140, 420), (100, 440))


# ——— руки: куда тянется запястье (в объёме), поза кисти, куда смотрят пальцы и ладонь ———
# s = +1 правая рука в кадре, −1 левая; координаты как в «Драйве»: плечи на y≈146, z — к зрителю.
# последний флаг: рука перед лицом — рисуется после головы.
def arm_pose(name, s, k=0.0):
    if name == "down":
        return v(s * 214, 640, 40), "rest", (s * 0.08, 1, 0.05), (-s, 0, 0.25), v(s * 0.4, 0.1, -0.9), False
    if name == "table":
        return v(s * 104, 486, 220), "table", (-s * 0.95, 0.10, 0.28), (0, 1, 0.12), v(s * 0.8, 0.7, -0.2), False
    if name == "chin":
        return v(s * 74, 186, 176), "loose", (-s * 0.25, -0.95, 0.12), (-s * 0.95, 0.1, 0.35), v(s * 0.55, 1, 0.35), True
    if name == "point":
        return v(s * 56, 300, 340), "point", (-s * 0.08, -0.05, 1.0), (0, 1, 0.05), v(s * 0.9, 0.6, -0.3), True
    if name == "phone":
        return v(s * 92, 120, 60), "phone", (0, -1, 0.1), (-s, 0, 0.3), v(s * 0.7, 0.9, -0.3), True
    if name == "glass":
        return v(s * 194, 382, 250), "glass", (-s * 0.86, -0.42, 0.18), (-s * 0.38, 0.2, -0.9), v(s, 0.9, -0.2), False
    if name == "wave":
        return v(s * (282 - 30 * k), 190 - 22 * k, 150), "reach", (s * (0.52 - 0.7 * k), -0.80, 0.25), (-s * 0.42, -0.18, 0.88), v(s * 0.25, 1, -0.05), False
    if name == "open":
        return v(s * 160, 380, 270), "open", (-s * 0.35, -0.2, 0.9), (0, -1, 0.3), v(s * 0.9, 0.6, -0.2), False
    if name == "fist":
        return v(s * 140, 400, 240), "fist", (-s * 0.6, -0.4, 0.6), (-s * 0.3, 0.3, 0.9), v(s * 0.9, 0.7, -0.2), False
    if name == "give":
        return v(s * 120, 330, 380), "give", (-s * 0.2, 0.1, 1.0), (0, -1, 0.2), v(s * 0.9, 0.6, -0.4), True
    raise KeyError(name)


def Bd_who(who):
    return {"maxd": "max", "clown": "max", "yulia": "max", "lyosha": "max"}.get(who, who)


def draw_arm(who, name, s, breath=0.0, k=0.0, turn=0.0):
    """Рука по суставам «Драйва 2»; кисть — плоская (kisti.py)."""
    sh = Bd.shoulders(Bd_who(who), turn, breath)
    S0 = sh[s]
    if who == "yulia":
        S0 = S0 * v(0.9, 1.0, 1.0)
    W0, pose, finger, palm, pole, _ = arm_pose(name, s, k)
    small = who == "lyosha"
    if small:
        S0 = S0 * v(0.72, 0.9, 1.0)
        W0 = W0 * v(0.74, 0.84, 0.8)
    if name == "phone":
        from kit import col as _c
        import skia as _sk
        tr(float(W0[0]) * 1.03 - s * 8, float(W0[1]) - 74, 1, -s * 6)
        m.c.drawRRect(_sk.RRect.MakeRectXY(_sk.Rect.MakeLTRB(-26, -62, 26, 62), 9, 9), _sk.Paint(AntiAlias=True, Color=_c("101418")))
        m.c.drawRRect(_sk.RRect.MakeRectXY(_sk.Rect.MakeLTRB(-22, -50, 22, 50), 4, 4), _sk.Paint(AntiAlias=True, Color=_c("cfe6ff")))
        pop()
    if name == "glass":
        Bd.glass((float(W0[0]) - s * 66 + 8, float(W0[1]) - 16), 1.12)
    arm(s, S0, W0, Lens(2100, 250), CLOTH[CL[who]], pose, finger, palm, pole, SKIN[who], l1=158 if small else 205, l2=146 if small else 186,
        rim="90f39a62", wide=WIDE.get(who, 1.0), rolled=who == "misha", watch=who == "misha" and s > 0, hand_size=0.86 if small else 1.06,
        shirt="6f7444" if who == "yulia" else ("dfe8f2" if small else "d5dbe0"))


# шея: полуширина (в единицах тела), палитра — от лица
NECK = dict(max=(38, TANNED), maxd=(38, TANNED), clown=(38, TANNED), shef=(52, RUDDYF), paris=(32, OLD), misha=(50, DARKER), vadim=(38, Hd.BLOND), yulia=(27, FAIR), lyosha=(25, PALE))
CHIN = dict(vadim=97)
_NECK_NOW = [None]
Bd.neck = lambda spec, dx=0: _NECK_NOW[0]() if _NECK_NOW[0] else None  # шея — своя, по форме головы, в том же месте, что у «Драйва»
for _w in ("max", "vadim", "boss", "paris", "shef"):
    Bd.WEAR[_w] = dict(Bd.WEAR[_w], neck=(Bd.WEAR[_w]["neck"][0], "00000000", "00000000"))


def neck(who, breath=0.0):
    """Шея от ушей под челюстью в воротник: светлая сторона, тень справа, тень под подбородком."""
    nw, pal = NECK[who]
    hs, up = HEAD_K.get(who, (0.86, 24))
    chin = CHIN.get(who, max(y for _, y in SPEC.get(who if who in SPEC else "max", SPEC["max"])["face"]))
    y0 = (chin - 46) * hs - up
    yc = chin * hs - up - 2 * breath
    P(pal["mid"], (-nw, y0), (nw, y0), (nw + 4, yc), (nw + 10, 160), (-nw - 10, 160), (-nw - 4, yc))
    P(pal["shade"], (nw * 0.25, y0), (nw, y0), (nw + 4, yc), (nw + 10, 160), (nw * 0.15, 160), (nw * 0.35, yc + 10))
    m.E("70" + pal["shade"], 0, yc + 4, nw * 0.95, 14)
    P("60" + pal["line"], (-nw * 0.45, yc + 26), (-nw * 0.2, yc + 50), (-nw * 0.1, 160), (-nw * 0.3, 160), (-nw * 0.55, yc + 40))
    L("70" + pal["glow"], 2, (-nw + 2, y0 + 10), (-nw - 2, yc + 20))


# голова к телу: масштаб и насколько поднять над воротником (видна шея). Плечи ≈ 3 ширины головы.
HEAD_K = dict(shef=(0.88, 14), paris=(0.84, 30), misha=(0.86, 20), yulia=(0.86, 30), lyosha=(0.84, 20), vadim=(0.86, 24))


def bust(who, st, x, y, s, warm="ffbf78", rim="f37259", rk=1.0, turn=0.0, breath=0.0, roll=0.0, hem=640, body=True, arms=("down", "down"), wave=0.0):
    """Человек по пояс: голова в (x, y), лицо шириной ≈ 145·s. arms — (левая, правая) позы или None."""
    tr(x, y, s)
    front = []
    if body:
        if who == "yulia":
            yulia_back(st)
        for sd, nm in zip((-1, 1), arms):
            pass
        _NECK_NOW[0] = (lambda: neck(who, breath)) if who in NECK else None
        if who in ("yulia",):
            neck(who, breath)
        elif who == "lyosha":
            tr(0, 8, 0.8)
            neck(who, breath)
            pop()
        for sd, nm in zip((-1, 1), arms):
            if nm == "down":
                draw_arm(who, nm, sd, breath, wave, turn)
        if who == "yulia":
            parka(breath, rim, warm, hem)
            st = dict(st, body=1)
        elif who == "lyosha":
            tr(0, 8, 0.8)
            pajama(breath, rim, warm, hem)
            pop()
        else:
            Bd.torso(Bd_who(who), turn, hem, breath, rim=rim, warm=warm, square=who in ("paris", "vadim"))
            _NECK_NOW[0] = None
            if who == "maxd":
                dirt()
        for sd, nm in zip((-1, 1), arms):
            if nm and nm != "down":
                if arm_pose(nm, sd)[5]:
                    front.append((sd, nm))
                else:
                    draw_arm(who, nm, sd, breath, wave, turn)
    hs, up = HEAD_K.get(who, (0.86, 24))
    tr(0, -2 * breath - up, hs, roll)
    head(who, st, warm, rim, rk)
    pop()
    for sd, nm in front:
        draw_arm(who, nm, sd, breath, wave, turn)
    pop()


EX = dict(
    calm=dict(), talk=dict(open=0.55, up=0.2), smile=dict(smile=1.0, open=0.3, teeth=1.0, squint=0.4, up=0.15), shout=dict(open=1.0, wide=0.9, up=0.9, sad=0.4),
    angry=dict(angry=1.0, squint=0.35, smile=-0.5), shock=dict(up=1.0, wide=0.8, open=0.55), smirk=dict(gx=0.75, smirk=1.0, cock=1.0, squint=0.35),
    sad=dict(sad=1.0, smile=-0.6, gy=0.4, lid=0.3), bored=dict(lid=0.55, gy=0.2, smile=-0.2), want=dict(wide=0.4, gx=0.3, gy=-0.3, open=0.12, up=0.3),
)

if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "лист":
    import cv2

    who = [("maxd", "shout", ("down", "phone")), ("shef", "talk", ("table", "table")), ("paris", "smile", ("down", "open")), ("misha", "smile", ("wave", "glass")),
           ("vadim", "angry", ("down", "point")), ("yulia", "smirk", ("down", "chin")), ("lyosha", "smile", ("down", "give")), ("clown", "smile", ("down", "down"))]
    m.begin(2400, 2000)
    m.R(m.G(0, 2000, "38506c", "1c2a42"), 0, 0, 2400, 2000)
    for i, (w, e, a) in enumerate(who):
        r, cidx = divmod(i, 4)
        bust(w, dict(EX[e]), 300 + cidx * 600, 300 + r * 960, 1.15, hem=600, arms=a, wave=0.5)
    im = m.v.C.b[:, :, :3]
    cv2.imwrite(sys.argv[2], cv2.cvtColor(im, cv2.COLOR_RGB2BGR), [1, 92])
