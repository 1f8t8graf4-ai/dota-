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
_VADIM_CONTOUR = Hd.contour
import lica
Hd.contour = _VADIM_CONTOUR  # lica ставит ровный контур — у всех снова череп Вадима

import numpy as _np

_YAW = [0.0]


def _bez(p0, pts):
    """Отрезки пути «Драйва» → ломаная."""
    out, cur = [], p0
    for q in pts:
        if len(q) == 2:
            seg = [(cur[0] + (q[0] - cur[0]) * t, cur[1] + (q[1] - cur[1]) * t) for t in _np.linspace(0, 1, 8)[1:]]
            cur = q
        elif len(q) == 4:
            c1, e = q[:2], q[2:]
            seg = [((1 - t) ** 2 * cur[0] + 2 * (1 - t) * t * c1[0] + t * t * e[0], (1 - t) ** 2 * cur[1] + 2 * (1 - t) * t * c1[1] + t * t * e[1]) for t in _np.linspace(0, 1, 14)[1:]]
            cur = e
        else:
            c1, c2, e = q[:2], q[2:4], q[4:]
            seg = [((1 - t) ** 3 * cur[0] + 3 * (1 - t) ** 2 * t * c1[0] + 3 * (1 - t) * t * t * c2[0] + t ** 3 * e[0], (1 - t) ** 3 * cur[1] + 3 * (1 - t) ** 2 * t * c1[1] + 3 * (1 - t) * t * t * c2[1] + t ** 3 * e[1]) for t in _np.linspace(0, 1, 20)[1:]]
            cur = e
        out += seg
    return [p0] + out


def _polar(pts, cy=20.0, n=120):
    a = _np.array(pts, float)
    ang = _np.arctan2(a[:, 1] - cy, a[:, 0])
    rad = _np.hypot(a[:, 0], a[:, 1] - cy)
    o = _np.argsort(ang)
    ang, rad = ang[o], rad[o]
    g = _np.linspace(-_np.pi, _np.pi, n, endpoint=False)
    return g, _np.interp(g, _np.concatenate([ang - 2 * _np.pi, ang, ang + 2 * _np.pi]), _np.concatenate([rad, rad, rad]))


def contour_yaw(j):
    """Анфас — ровный контур (средний между Вадимом и его зеркалом), при повороте — форма Вадима в ту же сторону."""
    v = _VADIM_CONTOUR(j)
    g, r = _polar(_bez(v[0], v[1:]))
    rm = _np.interp(_np.pi - g, _np.concatenate([g - 2 * _np.pi, g, g + 2 * _np.pi]), _np.concatenate([r, r, r]))
    sym = (r + rm) / 2
    a = _YAW[0]
    k = min(1.0, abs(a) / 0.3)
    tgt = r if a >= 0 else rm
    rr = sym + (tgt - sym) * k
    pts = [(float(_np.cos(t) * q), float(20 + _np.sin(t) * q)) for t, q in zip(g, rr)]
    return pts


Hd.contour = contour_yaw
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


def skin_soft(B, pal, ears=1.0):
    """skin() «Драйва» без линий щёк — для Юли и Лёши; румянец."""
    j, a = B.j, B.T.a
    for sd in (-1, 1):
        if sd * a > -0.12 and 1 - max(0, sd * a) * 2.2 > 0.1:
            Hd.one_ear(sd * 70 * B.w(10) + a * 9, 13, sd * (1 - max(0, sd * a) * 1.8), pal, ears)
    P([-61, -25, 64, 28, [pal["hi"], pal["base"], pal["mid"]]], *B.c(*Hd.contour(j)))
    o = -a * 34
    m.c.save()
    m.c.clipPath(m.path(B.c(*Hd.contour(j))), True)
    P("b0" + pal["shade"], *B.c((44 + o, -66), (90, -70), (90, 15), (90, 56, 80, 86 + j), (40, 120 + j, 10, 110 + j), (-12, 105 + j), (-32, 96 + j, -49, 76 + j), (0, 91 + j, 27 + o * 0.3, 82 + j), (50 + o * 0.7, 56, 42 + o, 37), (52 + o, 19), (54 + o, -29)))
    P(pal["glow"], *B.c((-67, -38), (-34, -66), (16, -73), (-38, -31, -65, -18)))
    m.c.restore()


def head_max(st, warm, rim, rk=1.0):
    Hd.head_max(st, warm, rim, rk)


def head_misha(st, warm, rim, rk=1.0):
    Hd.head_misha(st, warm, rim, rk)
    if st.get("paci", 0):
        pacifier()


def head_vadim(st, warm, rim, rk=1.0):
    Hd.head_vadim(st, warm, rim, rk)


def head_shef(st, warm, rim, rk=1.0):
    """Дед-начальник: тяжёлая нижняя часть лица, брыли, морщины, очки, тёмные волосы с проседью и залысинами."""
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=1.0, cheek=1.04, jaw=1.10, chin=5, open_=8 * st.get("open", 0))
    a = B.T.a
    P(G(-105, 30, "5a5254", "2e2628"), *B.c((-67 - a * 24, 24), (-86 - a * 20, -24, -82, -84, -38, -98), (6, -112, 60, -106, 75, -62), (86 - a * 20, -18, 67 - a * 22, 24), (40, 0), (-40, 0)))
    Hd.skin(B, RUDDYF, 1.06)
    ln = RUDDYF["line"]
    for i, y in enumerate((-37, -46)):
        L("66" + ln, 1.2, *B.f((-32 + i * 4, y), (-10, y - 5, 4, y), (18, y + 3, 34 - i * 4, y - 1)))
    for sd in (-1, 1):
        L("a0" + ln, 1.4, *B.f((sd * 16, 31), (sd * 31, 42, sd * 33, 60)))
        L("70" + ln, 1.2, *B.f((sd * 45, 64 + B.j), (sd * 47, 80 + B.j, sd * 35, 90 + B.j)))
    Hd.feat(B, st, dict(SK, ex=30, ez=0.97, lid=0.42, bags=1, iris=("22303a", "5c7482", "a9b8bb"), brow="3a3034", browL="8a8086", browW=1.12, browUp=3.5, lip="a55d54", lipH=0.75, lidc="d29a80"), RUDDYF, my=57, nw=1.14)
    lica.glasses(B)
    H = lambda *p: B.f(*p, h=2)
    P(G(-112, 0, "7a706a", "4a4040", "262022"), *H((-70, 8), (-82, -36, -80, -84, -42, -99), (-8, -116, 40, -112, 58, -92), (78, -78, 79, -40, 69, 8), (61, -14), (61, -44, 48, -62), (30, -70, 10, -66, -4, -74), (-22, -64, -46, -60, -58, -30), (-63, -14)))
    for i in range(4):
        L("a69c98", 1.4, *H((-66 + i * 6, -42 - i * 8), (-50 + i * 5, -84 - i * 5, -10 + i * 6, -86 - i * 6, 36 + i * 4, -92 + i * 3)))
    L("c8c0bc", 2.4, *H((-74, -36), (-72, -94, -26, -108, 14, -104)))
    air(B, warm, rim, rk)


def head_paris(st, warm, rim, rk=1.0):
    """Дед из Парижа: лицо уже и длиннее, седина гладко назад, тонкие усы."""
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=1.0, cheek=0.97, jaw=0.94, chin=7, open_=8 * st.get("open", 0))
    a = B.T.a
    P(G(-105, 30, "d8d2d6", "9a94a0"), *B.c((-67 - a * 24, 24), (-86 - a * 20, -24, -82, -84, -38, -98), (6, -112, 60, -106, 75, -62), (86 - a * 20, -18, 67 - a * 22, 24), (40, 0), (-40, 0)))
    Hd.skin(B, OLD, 1.0)
    ln = OLD["line"]
    for i, y in enumerate((-36, -45, -54)):
        L("5c" + ln, 1.1, *B.f((-30, y), (-6, y - 4, 10, y), (24, y + 2, 32, y - 1)))
    for sd in (-1, 1):
        L("b0" + ln, 1.5, *B.f((sd * 15, 31), (sd * 30, 44, sd * 32, 64)))
        P("38" + OLD["shade"], *B.f((sd * 40, 30), (sd * 56, 36, sd * 54, 58), (sd * 46, 52)))
    Hd.feat(B, st, dict(SK, ex=29, lid=0.34, iris=("22303a", "5c7482", "a9b8bb"), brow="9a9298", browL="ece6e2", browW=0.95, browUp=2, lip="a45c54", lipH=0.6, lidc="d29a80", mw=0.92), OLD, my=56, nw=1.0)
    P("cdc7c9", *B.f((-24, 49), (-8, 43, 8, 43, 24, 49), (12, 51, -12, 51, -24, 49)))
    H = lambda *p: B.f(*p, h=2)
    hair = H((-70, 6), (-82, -40, -80, -88, -42, -104), (-6, -120, 40, -116, 60, -96), (80, -80, 79, -40, 69, 6), (60, -20), (58, -54, 40, -70, 12, -76), (-16, -76, -46, -66, -58, -36), (-63, -16))
    P(G(-118, 0, "fffaf2", "d2ccd0", "908898"), *hair)
    m.c.save()
    m.c.clipPath(m.path(hair), True)
    for i in range(6):
        L("a8a2ac", 1.3, *H((-60 + i * 22, -70 - abs(i - 2.5) * 2), (-54 + i * 20, -96, -46 + i * 18, -114)))
    m.c.restore()
    air(B, warm, rim, rk)


def yulia_back(st, low=210):
    """Волосы Юли за спиной: мягкая масса до плеч с неровными концами; рисуется до парки."""
    a = st.get("yaw", 0)
    pts = [(-84 - a * 20, -40), (-96, -104, -40, -128, 4, -126), (52, -126, 98, -100, 88, -40), (100, 30, 104, low * 0.6, 98, low * 0.9)]
    for i in range(6, -1, -1):  # неровные концы прядей снизу
        x = -92 + i * 30.6
        pts.append((x + 15, low + 6 * ((i * 7) % 3), x + 4, low - 18 + 8 * ((i * 5) % 3), x, low + 4 * ((i * 3) % 2)))
    pts += [(-104, low * 0.6, -100, 30, -84 - a * 20, -40)]
    P(G(-110, low + 50, "2a2230", "16121c", "0c0a12"), *pts)


def head_yulia(st, warm, rim, rk=1.0):
    """Девушка 19 лет: тот же череп, челюсть уже и мягче, маленький подбородок; тонкие брови дугой,
    стрелки и ресницы, маленький прямой нос, полные губы, прядь на лбу."""
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=0.96, cheek=0.94, jaw=0.83, chin=-5, open_=7 * st.get("open", 0))
    if not st.get("body"):
        yulia_back(st, 120)
    pal = dict(FAIR, line="b46a74", nose="d49884")
    skin_soft(B, pal, 0.9)
    spec = dict(SK, ex=30, ez=1.16, lid=0.0, iris=("1d1614", "4a3a2e", "a08260"), brow="3a2830", browL="7a5a60", browW=0.46, browUp=4.5, lip="d0606a", lipL="f4b2ac", lipH=1.5, crease="eab4a4", lidc="f0bca4", mw=0.84, socket="30603848")
    st = dict(st, up=st.get("up", 0) + 0.25)
    for sd in (-1, 1):
        tr(B.T.a * 9, 0)
        Hd.eye(B.T, sd, st, spec)
        pop()
    for sd in (-1, 1):
        x, y = B.T.one(sd * 30, 0)
        L("e0140c14", 2.8, *B.f((x - sd * 17, y - 1), (x - sd * 4, y - 10, x + sd * 10, y - 9, x + sd * 22, y - 5)))
        L("e0140c14", 2.2, (x + sd * 21, y - 5), (x + sd * 29, y - 10))
        for k in range(3):
            L("c0140c14", 1.2, (x + sd * (4 + k * 7), y - 9 + k * 0.6), (x + sd * (5 + k * 8), y - 14 + k))
    tr(0, 3, 0.84)
    Hd.nose(B, pal, 0.76)
    pop()
    tr(B.T.a * 9, 0)
    Hd.mouth(B.T, 54 + B.j * 0.2, st, spec)
    pop()
    H = lambda *p: B.f(*p, h=2)
    P(G(-120, -20, "3a3040", "1e1824", "120e16"), *H((-72, -20), (-80, -84, -44, -120, 0, -122), (44, -120, 80, -84, 72, -20), (64, -62, 36, -84, 2, -92), (-30, -84, -64, -62, -72, -20)))
    # прядь на лоб, сбоку от пробора
    P(G(-100, -40, "2e2634", "18121e"), *H((-4, -94), (-26, -88, -50, -66, -62, -36), (-66, -20, -70, 0, -72, 10), (-60, -24, -44, -54, -10, -72), (-6, -84, -4, -94)))
    for sd in (-1, 1):
        P(G(-60, 200, "2a2232", "17121c", "0e0b12"), *H((sd * 62, -70), (sd * 88, -30, sd * 94, 50, sd * 92, 120), (sd * 90, 150, sd * 84, 168, sd * 80, 172), (sd * 74, 140, sd * 68, 80, sd * 64, 30), (sd * 60, -10, sd * 56, -36, sd * 62, -70)))
        L("60786a80", 1.2, *H((sd * 72, -20), (sd * 84, 40, sd * 86, 100, sd * 84, 150)))
    L("90605870", 2, *H((-2, -92), (-26, -108, -48, -100)))
    L("70806878", 1.6, *H((40, -112), (66, -96, 76, -50)))
    air(B, warm, rim, rk * 0.75)


def head_lyosha(st, warm, rim, rk=1.0):
    """Мальчик лет девяти после химии: тот же череп, лицо круглее и мягче, глаза крупнее, нос и рот меньше, лысый."""
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=1.03, cheek=0.99, jaw=0.88, chin=-7, open_=6 * st.get("open", 0))
    a, pal = B.T.a, PALE
    top = [(-73, 2), (-82, -64, -56, -112, -2, -113), (54, -112, 80, -64, 70, 2)]
    P([-60, -100, 60, 10, [pal["glow"], pal["base"], pal["mid"]]], *B.c(*top))
    m.c.save()
    m.c.clipPath(m.path(B.c(*top)), True)
    o = -a * 34
    m.c.drawPath(m.path(B.c((43 + o, -60), (48 + o, -86, 30 + o, -102, 8, -116), (110, -120), (110, 10), (52 + o, 10))), Hd.paint("c0" + pal["shade"], 5))
    m.c.drawPath(m.path(B.c((-58, -48), (-54, -88, -28, -101, 4, -101), (-22, -92, -42, -78, -46, -46))), Hd.paint("a0fff4e6", 4))
    m.c.restore()
    skin_soft(B, pal, 1.06)
    m.c.drawPath(m.path(B.c((-66, -44), (-30, -78, 10, -84, 34, -72), (20, -58), (-20, -60, -48, -48, -62, -32))), Hd.paint("ff" + pal["hi"], 7))
    for sd in (-1, 1):
        x, y = B.T.one(sd * 30, 3)
        L("30a07a88", 4, *B.f((x - 13, y + 12), (x, y + 16, x + 13, y + 12)))
    spec = dict(SK, ex=30, ey=3, ez=1.15, lid=0.0, iris=("1c2430", "4f6a80", "b6c8d2"), brow="48b08a84", browL="d0aca4", browW=0.55, lip="c98a84", lipL="eebab0", lipH=0.9, crease="e2b8a8", lidc="eec8b4", mw=0.8, socket="38806070")
    for sd in (-1, 1):
        tr(B.T.a * 9, 0)
        Hd.eye(B.T, sd, st, spec)
        pop()
    tr(0, 3, 0.86)
    Hd.nose(B, pal, 0.8)
    pop()
    tr(B.T.a * 9, 0)
    Hd.mouth(B.T, 52 + B.j * 0.2, st, spec)
    pop()
    full = B.c(*top, (66, 45), (59, 66 + B.j), (36, 86 + B.j, 24, 96 + B.j, 8, 97 + B.j), (-17, 98 + B.j), (-32, 98 + B.j, -57, 72 + B.j, -61, 62 + B.j))
    air(B, warm, rim, rk * 0.8, full)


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
    _YAW[0] = st.get("yaw", 0.0)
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
NECK = dict(max=(38, TANNED), maxd=(38, TANNED), clown=(38, TANNED), shef=(52, RUDDYF), paris=(32, OLD), misha=(50, DARKER), vadim=(38, Hd.BLOND), yulia=(24, FAIR), lyosha=(25, PALE))
CHIN = dict(vadim=97)
_NECK_NOW = [None]
Bd.neck = lambda spec, dx=0: _NECK_NOW[0]() if _NECK_NOW[0] else None  # шея — своя, по форме головы, в том же месте, что у «Драйва»
for _w in ("max", "vadim", "boss", "paris", "shef"):
    Bd.WEAR[_w] = dict(Bd.WEAR[_w], neck=(Bd.WEAR[_w]["neck"][0], "00000000", "00000000"))


def neck(who, breath=0.0):
    """Шея от ушей под челюстью в воротник: светлая сторона, тень справа, тень под подбородком."""
    nw, pal = NECK[who]
    hs, up = HEAD_K.get(who, (1.0, 0))
    chin = CHIN.get(who, 97)
    y0 = (chin - 46) * hs - up
    yc = chin * hs - up - 2 * breath
    P(pal["mid"], (-nw, y0), (nw, y0), (nw + 4, yc), (nw + 10, 160), (-nw - 10, 160), (-nw - 4, yc))
    P(pal["shade"], (nw * 0.25, y0), (nw, y0), (nw + 4, yc), (nw + 10, 160), (nw * 0.15, 160), (nw * 0.35, yc + 10))
    m.E("70" + pal["shade"], 0, yc + 4, nw * 0.95, 14)
    P("60" + pal["line"], (-nw * 0.45, yc + 26), (-nw * 0.2, yc + 50), (-nw * 0.1, 160), (-nw * 0.3, 160), (-nw * 0.55, yc + 40))
    L("70" + pal["glow"], 2, (-nw + 2, y0 + 10), (-nw - 2, yc + 20))


# голова к телу: масштаб и насколько поднять над воротником (видна шея). Плечи ≈ 3 ширины головы.
HEAD_K = dict(shef=(1.0, 0), paris=(1.0, 6), misha=(1.0, 0), yulia=(0.98, 14), lyosha=(1.08, 10), vadim=(1.0, 0), max=(1.0, 4), maxd=(1.0, 4), clown=(1.0, 4))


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
    hs, up = HEAD_K.get(who, (1.0, 0))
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
    import skia
    from kit import text

    # верх — головы крупно, низ — по грудь, как Вадим в зеркале «Драйва»
    who = [("max", "talk", 0.28, "мужчина · Макс"), ("misha", "smile", -0.28, "мужчина · Миша"), ("vadim", "angry", 0.28, "мужчина · Вадим"), ("shef", "talk", -0.25, "дед · шеф"),
           ("paris", "smile", 0.25, "дед · босс из Парижа"), ("yulia", "calm", -0.25, "девушка · Юля"), ("lyosha", "smile", 0.25, "мальчик · Лёша"), ("clown", "smile", -0.25, "Макс-клоун")]
    W2, H2 = 3200, 2100
    m.begin(W2, H2)
    m.R(m.G(0, H2, "38506c", "1c2a42"), 0, 0, W2, H2)
    for i, (w, e, yaw, lab) in enumerate(who):
        st = dict(EX[e], yaw=yaw)
        tr(200 + i * 400, 330, 1.75)
        head(w, dict(st, yaw=0.0), "ffbf78", "f37259")
        pop()
        m.c.save()
        m.c.clipRect(skia.Rect.MakeLTRB(i * 400 + 8, 760, i * 400 + 392, 1900))
        bust(w, dict(st), 200 + i * 400, 1130, 1.3, hem=700, arms=(None, None))
        m.c.restore()
        text(m.c, lab, 200 + i * 400, 2000, 34, "e8e8e8", "Manrope-SemiBold.ttf", shadow=0)
    im = m.v.C.b[:, :, :3]
    cv2.imwrite(sys.argv[2], cv2.cvtColor(im, cv2.COLOR_RGB2BGR), [1, 92])
