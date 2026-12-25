"""Лица героев тем же приёмом, что Вадим A2 в зеркале (головы ChatGPT, drive2/heads.py).

Те же плоские формы, свет и контровой, те же глаза и рот. Своё у каждого: контур черепа, длина лица,
нос, рот, уши, волосы. Ничего не обводится с картинок: формы заданы руками по фото актёров.

Файлы ChatGPT не меняются — отсюда только импорт.
Запуск: python litsa.py <выход.jpg> [line|emo|<герой>]
"""

import sys
from pathlib import Path

D2 = Path(__file__).resolve().parents[3] / "zavtra" / "drive2"
sys.path.insert(0, str(D2))

import cv2  # noqa: E402
from figure import G, L, P, R, S, X, glow, m, mix, paint, pop, tr  # noqa: E402
import heads as H0  # noqa: E402
from heads import Build, Turn, one_ear, SK, TANNED, OLD, DARKER, BLOND  # noqa: E402

WARM, RIM = "ffbf78", "f37259"


class Build2(Build):
    """Как Build ChatGPT, но низ лица при повороте едет вместе с чертами (у ChatGPT подбородок стоял на месте)."""

    Rc = 84.0

    def tx(self, x, y, kk):
        from math import asin, sin
        x1 = x * self.w(y)
        a = self.T.a
        if not a:
            return x1
        xc = self.Rc * sin(asin(max(-0.995, min(0.995, x1 / self.Rc))) + a)
        return mix(x1, xc, kk) + a * 9

    def pts(self, pts, kfun):
        o = []
        for q in pts:
            z = []
            for i in range(0, len(q), 2):
                x, y = q[i], q[i + 1]
                z += [self.tx(x, y, kfun(y)), y + self.chin * S(y, 55, 95) + self.T.n * 20 * S(y, -20, 90)]
            o.append(tuple(z))
        return o

    def c(self, *pts):
        return self.pts(pts, lambda y: 0.82 * S(y, -40, 70))

    def kt(self, kk, *pts):
        return self.pts(pts, lambda y: kk)


# ---------------- общие куски (копии приёмов heads.py со своими параметрами) ----------------

def skin2(B, pal, cont, cy=97, ears=1.0, ear=(70, 13), cheeks=0.2, chinl=True, sa="ff", sb=0.0):
    """Кожа как у Вадима, но по своему контуру. cy — где подбородок (у Вадима 97)."""
    j, a, d = B.j, B.T.a, cy - 97
    for s in (-1, 1):
        if ears and s * a > -0.12 and 1 - max(0, s * a) * 2.2 > 0.1:
            one_ear(s * ear[0] * B.w(10) + a * 9, ear[1], s * (1 - max(0, s * a) * 1.8), pal, ears)
    P([-61, -25, 64, 28, [pal["hi"], pal["base"], pal["mid"]]], *B.c(*cont))
    o = -a * 34
    m.c.save()
    m.c.clipPath(m.path(B.c(*cont)), True)
    shp = B.c((43 + o, -66), (90, -70), (90, 15), (90, 56, 80, 86 + j + d), (40, 120 + j + d, 10, 110 + j + d), (-12, 105 + j + d), (-32, 96 + j + d, -49, 76 + j + d), (0, 91 + j + d, 27 + o * 0.3, 82 + j + d), (50 + o * 0.7, 56, 41 + o, 37), (51 + o, 19), (53 + o, -29))
    if sb:
        m.c.drawPath(m.path(shp), paint((sa if abs(a) < 0.05 else "b8") + pal["shade"], sb))
    else:
        P((sa if abs(a) < 0.05 else "b8") + pal["shade"], *shp)
    P(pal["glow"], *B.c((-67, -38), (-34, -66), (16, -73), (-38, -31, -65, -18)))
    m.c.restore()
    if ears:
        for s in (-1, 1):
            if s * a <= -0.12:
                x = B.T.one(s * (ear[0] - 2) * B.w(10), 0)[0] + a * 9
                q = dict(pal, ear=pal["mid"])
                m.c.drawPath(m.path([(x - s * 4, -8), (x + s * 9, -14, x + s * 14, 2), (x + s * 12, 22, x + s * 2, 32), (x - s * 8, 20, x - s * 4, -8)]), paint("50" + pal["shade"], 5))
                one_ear(x + s * 1, ear[1], s * 0.96, q, ears)
                L("90" + pal["base"], 5, (x - s * 6, 2), (x - s * 4, 20))
                break
    if cheeks:
        al = "%02x" % int(255 * cheeks)
        for s in (-1, 1):
            P(al + pal["line"], *B.f((s * 63, 11), (s * 54, 31), (s * 33, 33), (s * 51, 25)))
    if chinl:
        y = 76 + j + d + B.chin * 0.5
        L(pal["line"], 1.2, *B.f((-9, y), (1, y + 3, 10, y - 1)))


def stubble(B, cont, col, a1, a2, low=135):
    """Щетина мягким тоном, по своему контуру."""
    m.c.save()
    m.c.clipPath(m.path(B.c(*cont)), True)
    p = m.path(B.f((-75, 8), (-60, 40, -46, 46, -34, 44), (-18, 36, -8, 38, 0, 39), (8, 38, 18, 36, 34, 44), (46, 46, 60, 40, 75, 8)) + [(95, low), (-95, low)])
    m.c.drawPath(p, paint(a1 + col, 9))
    m.c.drawPath(p, paint(a2 + col, 3))
    m.c.restore()


def air2(B, outline, rimL, rimR, warm=WARM, rim=RIM, k=1.0):
    """Воздух сцены на лице: тёплый край слева, холодная тень, красный отсвет справа (как у Вадима)."""
    m.c.save()
    m.c.clipPath(m.path(B.c(*outline)), True)
    R(X(-73, 72, "4fffde83", "00ff9a54", "17215d90", "5a233868", "92352042"), -100, -140, 100, 140)
    R(G(38, 120, "00222255", "59333047"), -100, 38, 100, 140)
    glow(-61, -19, 93, warm, int(60 * k))
    glow(71, 28, 69, rim, int(100 * k))
    m.c.restore()
    L(warm, 1.6, *B.c(*rimL))
    L(rim, 2, *B.c(*rimR))


def nose2(B, pal, w=1.0, ln=1.0, tip=1.0, y0=0.0):
    """Нос Вадима с длиной и кончиком: ln тянет вниз от переносицы, tip — ширина кончика."""
    t = B.T.a
    f = lambda x, y, h=0: B.f((x * w, -8 + (y + 8) * ln + y0), h=h)[0]
    s = -1 if t < -0.15 else 1
    top, mid_, tipR, bot, tipL = f(3 * s, -8, 4), f(4 * s, 16, 14), f(13 * s * tip, 28, 14), f(0, 34, 14), f(-12 * s * tip, 29, 12)
    P(pal["nose"], top, (*mid_, *tipR), bot, tipL, f(2 * s, 26, 16))
    L(pal["line"], 1.65, f(-11 * tip, 29, 10), (*f(-6 * tip, 28, 13), *f(-1, 32, 15)), (*f(8 * tip, 29, 13), *f(11 * tip, 29, 10)))
    L(pal["hi2"], 3, f(-2 * s, 7, 14), f(-6 * s, 22, 16))


def mouth2(T, y, st, spec):
    """Рот Вадима; lipU — толщина верхней губы, lipH — нижней, down — опущенные углы."""
    o, sm, sk = st.get("open", 0), st.get("smile", 0) - spec.get("down", 0), st.get("smirk", 0)
    x, yy = T.one(0, y)
    w = spec.get("mw", 1.0) * (1 + 0.10 * sm + 0.1 * st.get("spread", 0) - 0.12 * o)
    tr(x, yy, w * (1 - 0.16 * abs(T.a) / 0.6), st.get("tilt", 0), 1)
    h = o * 20
    u = spec.get("lipU", 1.0)
    cl, cr = 4 - 5 * sm, 4 - 5 * sm - 7 * sk
    P(spec["lip"], (-24, cl), (-13, -3 * u - h * 0.26, -5, -4 * u - h * 0.26, 0, -2.6 * u - h * 0.26), (7, -5 * u - h * 0.26, 19, -1 - 3 * sk, 23, cr), (12, h * 0.8 + 5.5 * spec.get("lipH", 1), -11, h * 0.9 + 6 * spec.get("lipH", 1), -24, cl))
    if u > 1.15:  # верхняя губа темнее нижней — читается форма
        P(spec.get("lipT", "963f45"), (-23, cl), (-13, -3 * u - h * 0.26, -5, -4 * u - h * 0.26, 0, -2.6 * u - h * 0.26), (7, -5 * u - h * 0.26, 19, -1 - 3 * sk, 23, cr), (9, 0.5 - h * 0.2, -8, 0.5 - h * 0.2, -23, cl))
    if h > 1.2:
        P("401c26", (-22, cl), (-16, -1 - h * 0.28, -6, -2 - h * 0.27, 0, -1 - h * 0.28), (9, -3 - h * 0.24, 20, 1, 22, cr), (13, h * 0.74, -9, h * 0.77, -22, cl))
        P("ecd4b6", (-16, 1 - h * 0.17), (-7, -2 - h * 0.22, 7, -2 - h * 0.22, 16, 1 - h * 0.17), (10, 1 + 2.5 * st.get("teeth", 0), -11, 1 + 2.5 * st.get("teeth", 0), -16, 1 - h * 0.17))
    else:
        L(spec.get("lineC", "401c26"), spec.get("lineW", 2.3), (-23, cl), (-9, 1.5 + 2.6 * sm, 8, 1.2 + 2.6 * sm, 23, cr))
    L(spec["lipL"], 1.3, (-9, h * 0.62 + 4 * spec.get("lipH", 1)), (-4, h * 0.73 + 5 * spec.get("lipH", 1), 5, h * 0.67 + 4 * spec.get("lipH", 1)))
    L(spec.get("ulA", "a0") + spec["crease"], 1.5, (-11, h * 0.72 + 6 + 4 * spec.get("lipH", 1)), (2, h * 0.75 + 9 + 4 * spec.get("lipH", 1), 9, h * 0.72 + 6 + 4 * spec.get("lipH", 1)))
    for q, cy in ((-1, cl), (1, cr)):
        L(spec.get("cornerA", "b0") + spec["crease"], 1.5, (q * 24, cy - 2), (q * 28, cy, q * 27, cy + 4))
    pop()


def eye2(T, s, st, spec):
    """Глаз Вадима (eye из heads.py) + своё: ресницы и стрелка (lash), складка века (fold)."""
    H0.eye(T, s, st, spec)
    if not (spec.get("lash") or spec.get("fold")):
        return
    cx, cy = T.one(s * spec["ex"], spec.get("ey", 0))
    near = 1 - 0.32 * max(0, s * T.a / 0.6)
    side_x = s * near * spec.get("ez", 1.0) * 0.9
    tr(cx, cy, side_x, 0, spec.get("ez", 1.0))
    h = 5.9 * (1 + 0.35 * st.get("wide", 0) - 0.40 * st.get("squint", 0)) * (1 - st.get("blink", 0))
    up = 1.34 - 0.62 * spec.get("lid", 0)
    if spec.get("lash"):
        # линия верхнего века толще к краю и уходит стрелкой
        P(spec["lash"], (-15, 0), (-7, -(up + 0.42) * h - 2.4, 10, -(up + 0.22) * h - 2.8, 21, -3.5), (25, -6.5), (19, 1.5), (9, -(up - 0.12) * h, -6, -(up - 0.02) * h, -15, 0))
        for k in range(4):
            x0 = 4 + k * 4.2
            L(spec["lash"], 1.1, (x0, -(up + 0.1) * h - 1.6 + k * 0.6), (x0 + 3.2, -(up + 0.1) * h - 4.8 + k * 1.2))
    if spec.get("fold"):
        L(spec["fold"], 1.15, (-14, -(up + 0.55) * h - 2), (-5, -(up + 0.95) * h - 3.5, 9, -(up + 0.85) * h - 3.6, 19, -(up + 0.25) * h - 2))
    pop()


def feat2(B, st, spec, pal, my=53, nw=1.0, nl=1.0, tip=1.0, ny=0.0, mspec=None):
    for s in (-1, 1):
        tr(B.T.a * 9, 0)
        eye2(B.T, s, st, spec)
        pop()
    nose2(B, pal, nw, nl, tip, ny)
    tr(B.T.a * 9, 0)
    mouth2(B.T, my + B.j * 0.2, st, mspec or spec)
    pop()


def lock(Hf, col, root, tip, w, bend=0.0):
    """Прядь-листок: от корня к кончику, w — ширина у корня, bend — изгиб вбок."""
    (x0, y0), (x1, y1) = root, tip
    dx, dy = x1 - x0, y1 - y0
    ln = (dx * dx + dy * dy) ** 0.5 or 1
    nx, ny = -dy / ln, dx / ln
    bx, by = nx * bend * ln, ny * bend * ln
    a = (x0 + nx * w / 2, y0 + ny * w / 2)
    b = (x0 - nx * w / 2, y0 - ny * w / 2)
    P(col, *Hf(a, (a[0] + dx * 0.4 + bx, a[1] + dy * 0.4 + by, x1 - dx * 0.22 + bx * 0.5 + nx * w * 0.12, y1 - dy * 0.22 + by * 0.5 + ny * w * 0.12, x1, y1),
               (x1 - dx * 0.3 + bx * 0.5 - nx * w * 0.2, y1 - dy * 0.3 + by * 0.5 - ny * w * 0.2, b[0] + dx * 0.4 + bx, b[1] + dy * 0.4 + by, b[0], b[1])))


def soft(col, blur, *pts):
    m.c.drawPath(m.path(list(pts)), paint(col, blur))



def eye3(T, s, st, sp):
    """Глаз Вадима со своими параметрами: ew ширина, tilt подъём внешнего угла, ir радужка,
    uc сила складки под глазом, lash ресницы, fold складка века, brow: bY ниже, bArch дуга, bT тоньше, bushy."""
    cx, cy = T.one(s * sp["ex"], sp.get("ey", 0))
    near = 1 - 0.32 * max(0, s * T.a / 0.6)
    ez = sp.get("ez", 1.0)
    side_x = s * near * ez * 0.9
    tr(cx, cy, side_x, 0, ez)
    h = 5.9 * (1 + 0.35 * st.get("wide", 0) - 0.40 * st.get("squint", 0)) * (1 - st.get("blink", 0))
    up = 1.34 - 0.62 * sp.get("lid", 0)
    ew, tl = sp.get("ew", 1.0), sp.get("tilt", 0.0)
    X0, X1 = -16 * ew, 17 * ew
    P(sp.get("socket", "54382138"), (-21 * ew, -10), (-13 * ew, -20, 17 * ew, -24, 24 * ew, -6 - tl), (18 * ew, 3 - tl), (-17 * ew, 4))
    shape = [(X0, 2), (-9 * ew, -up * h, 8 * ew, -(up + 0.02) * h - tl * 0.6, X1, -tl), (11 * ew, 0.88 * h - tl * 0.4, -6 * ew, 0.9 * h, X0, 2)]
    if h > 0.6:
        P(G(-9, 9, "aea1a2", "fff6e9", "ffe4cd"), *shape)
        m.c.save()
        m.c.clipPath(m.path(shape), True)
        sx = 1 if side_x > 0 else -1
        tr(st.get("gx", 0) * 6.0 / near * s * s * sx, -0.7 + st.get("gy", 0) * 4)
        ir = sp.get("ir", 1.0)
        m.E("162135", 0, 0, 7.2 * ir, 7.9 * ir)
        m.E(G(-6, 7, *sp["iris"]), 0, 0, 6.1 * ir, 6.9 * ir)
        m.E("101324", 0, 0, 3.9 * ir, 4.8 * ir)
        m.E("ffffff", -2.6 * sx, -3, 1.35, 1.35)
        pop()
        m.c.restore()
    lw = sp.get("lidw", 1.0)
    P(sp.get("liner", "271e30"), (X0 - 1, 2), (-8 * ew, -(up + 0.32 * lw) * h - 2 * lw, 10 * ew, -(up + 0.12 * lw) * h - 2.4 * lw - tl * 0.6, X1 + 3, -2 - tl), (X1 - 3, 1 - tl), (8 * ew, -(up - 0.24) * h - tl * 0.6, -7 * ew, -(up - 0.10) * h, X0 - 1, 2))
    if sp.get("lid", 0) > 0.3:
        P(sp["lidc"], (X0 - 1, 0), (-10 * ew, -13, 8 * ew, -15, X1 + 4, -3 - tl), (10 * ew, -(up + 0.14) * h - 2.5, -8 * ew, -(up + 0.3) * h - 2, X0 - 1, 0))
        L("8a" + sp["crease"], 1.2, (X0 + 1, -3), (-8 * ew, -13, 8 * ew, -15, X1 + 3, -5 - tl))
    uc = sp.get("uc", 1.0)
    if uc > 0.02:
        L("%02x" % int(255 * min(1, uc)) + sp["crease"], 1, (-10 * ew, 9), (3 * ew, 14, 15 * ew, 7))
    for k in range(sp.get("bags", 0)):
        L("a0" + sp["crease"], 1.3, (-13 * ew, 12 + k * 4), (2 * ew, 19 + k * 4, 17 * ew, 10 + k * 4))
    cn = sp.get("corner", 1.0)
    if cn > 0.02:
        L("%02x" % int(255 * min(1, cn)) + sp["crease"], 0.9, (X1, 4 - tl), (X1 + 5, 6 - tl))
    if sp.get("lash"):
        P(sp["lash"], (X0 + 1, 0), (-7 * ew, -(up + 0.38) * h - 2.2, 10 * ew, -(up + 0.2) * h - 2.6 - tl * 0.6, X1 + 3, -3.2 - tl), (X1 + 6, -5.6 - tl * 1.3), (X1 + 1.5, 1.2 - tl), (9 * ew, -(up - 0.12) * h - tl * 0.6, -6 * ew, -(up - 0.02) * h, X0 + 1, 0))
        for k in range(3):
            x0 = (7 + k * 4.4) * ew
            L(sp["lash"], 1.0, (x0, -(up + 0.12) * h - 1.8 - k * 0.3 - tl * k / 5), (x0 + 2.6, -(up + 0.12) * h - 4.6 - k * 0.7 - tl * k / 5))
    if sp.get("fold"):
        L(sp["fold"], 1.15, (X0 + 2, -(up + 0.55) * h - 2), (-5 * ew, -(up + 0.95) * h - 3.5, 9 * ew, -(up + 0.85) * h - 3.6 - tl * 0.6, X1 + 2, -(up + 0.25) * h - 2 - tl))
    # бровь
    w = sp["browW"]
    b = -14 - 6.5 * st.get("up", 0) - (5 * st.get("cock", 0) if s > 0 else 0) + 2.4 * st.get("angry", 0) + sp.get("bY", 0)
    inn = b - 5 * st.get("sad", 0) + 5.5 * st.get("angry", 0)
    out_ = b + 3.5 * st.get("sad", 0) - 5 * st.get("angry", 0) - sp.get("browUp", 0)
    ix = -22 - 2.5 * st.get("angry", 0)
    ar, bt = sp.get("bArch", 0.0), sp.get("bT", 0.0)
    P(sp["brow"], (ix, inn), (ix + 3, inn - 7 * w), (5 + ar * 0.6, b - 5.5 * w - 4 - ar), (15, b - 3 * w - 3 - ar * 0.6), (24, out_ + 5), (9, b - 1.5 - ar * 0.5 - bt), (-15, mix(inn, b, 0.4) + 1.5 - bt))
    L("90" + sp["browL"], 1.2, (ix + 3, inn - 6 * w), (4, b - 5.4 * w - 4 - ar, 14, b - 3 * w - 3 - ar * 0.6))
    if sp.get("bushy"):
        for k in range(5):
            xk = ix + 6 + k * 8
            yk = b - 1.5 - ar * 0.3 - (1.5 if 1 <= k <= 3 else 0)
            L("70" + sp["browL"], 1.0, (xk, yk), (xk + 5, yk - 3.2))
        L("80" + sp["brow"], 1.4, (16, b - 3 * w - 1.5), (26, out_ + 7))
    pop()


def feat3(B, st, spec, pal, my=53, nw=1.0, nl=1.0, tip=1.0, mspec=None, nlw=1.65):
    for s in (-1, 1):
        tr(B.T.a * 9, 0)
        eye3(B.T, s, st, spec)
        pop()
    nose3(B, pal, nw, nl, tip, nlw)
    tr(B.T.a * 9, 0)
    mouth2(B.T, my + B.j * 0.2, st, mspec or spec)
    pop()


def nose3(B, pal, w=1.0, ln=1.0, tip=1.0, nlw=1.65):
    t = B.T.a
    f = lambda x, y, h=0: B.f((x * w, -8 + (y + 8) * ln), h=h)[0]
    s = -1 if t < -0.15 else 1
    top, mid_, tipR, bot, tipL = f(3 * s, -8, 4), f(4 * s, 16, 14), f(13 * s * tip, 28, 14), f(0, 34, 14), f(-12 * s * tip, 29, 12)
    P(pal["nose"], top, (*mid_, *tipR), bot, tipL, f(2 * s, 26, 16))
    L(pal["line"], nlw, f(-11 * tip, 29, 10), (*f(-6 * tip, 28, 13), *f(-1, 32, 15)), (*f(8 * tip, 29, 13), *f(11 * tip, 29, 10)))
    L(pal["hi2"], 3, f(-2 * s, 7, 14), f(-6 * s, 22, 16))


def neck(B, pal, w=30, top=55, bot=200):
    """Шея за головой: тот же свет, книзу растворяется."""
    x0 = B.T.a * 16
    P(G(top, bot, pal["mid"], pal["shade"], "00" + pal["shade"]), (x0 - w, top), (x0 + w, top), (x0 + w * 1.12, bot), (x0 - w * 1.12, bot))
    soft("a0" + pal["shade"], 7, (x0 - w * 1.2, top + 30), (x0 + w * 1.2, top + 30), (x0 + w * 1.2, top + 62), (x0 - w * 1.2, top + 56))
    L("60" + pal["glow"], 2, (x0 - w + 3, top + 70), (x0 - w * 1.08 + 3, bot - 30))

# ---------------- Макс (Козловский): прямоугольное лицо, квадратная челюсть, низкие прямые брови, чёлка ----------------

MAXP = dict(TANNED, hi="ffd0a2", base="ecb68e", mid="d39373", shade="a35e54", glow="ffdba6", ear="b06a5a", nose="be7b62")


def cont_max(j):
    return [(-70, -46), (-63, -92, 57, -99, 68, -49), (67, 4), (64, 38, 60, 70 + j), (55, 87 + j, 39, 97 + j, 20, 101 + j), (-16, 102 + j), (-37, 98 + j, -54, 87 + j, -60, 72 + j), (-65, 38, -69, 6)]


def head_max(st, warm=WARM, rim=RIM, rk=1.0, nk=True):
    st = dict(dict(up=-0.25, squint=0.12), **st)
    B = Build2(Turn(st.get("yaw", 0), st.get("nod", 0)), open_=8 * st.get("open", 0))
    a, pal, j = B.T.a, MAXP, B.j
    C = cont_max(j)
    Hh = lambda *p: B.kt(0.55, *p)
    if nk:
        neck(B, pal, 31)
    P(G(-118, 10, "3b2620", "170e12"), *B.kt(0.2, (-71, 10), (-82, -40, -80, -94, -36, -108), (10, -118, 68, -104, 76, -50), (80, -10, 70, 12), (40, 0), (-40, 0)))
    skin2(B, pal, C, cy=102, ear=(69, 10), cheeks=0.18)
    stubble(B, C, "4a2f36", "2c", "1a", 140)
    for s in (-1, 1):  # скула и впадина под ней
        soft(("38" if s > 0 else "26") + pal["shade"], 6, *B.f((s * 63, 16), (s * 55, 50), (s * 44, 46), (s * 50, 26)))
        L("50" + pal["glow"], 2.2, *B.f((s * 52, 8), (s * 60, 12, s * 63, 20)))
    m.c.save(); m.c.clipPath(m.path(B.c(*C)), True)
    soft("6a" + pal["shade"], 6, *Hh((-64, -46), (-30, -42), (-4, -34), (22, -38), (52, -46), (60, -64), (-60, -66)))
    m.c.restore()
    feat3(B, st, dict(SK, ex=29, ez=0.97, ew=1.02, socket="8a3a2238", uc=0.4, corner=0.6, iris=("1b2c40", "4f7f9a", "b5d3dc"), brow="2a1a20", browL="6e4a42", browW=1.32, bArch=-1.2, bY=2.0, fold="50" + pal["line"]),
          pal, my=57, nw=0.94, nl=1.1, tip=0.95,
          mspec=dict(SK, mw=0.98, lipH=1.2, lipU=1.05, lip="a65a4f", lipL="e09a78"))
    L("90" + pal["line"], 1.3, *B.f((1, 90 + j), (0, 97 + j)))
    if st.get("smirk", 0) > 0.2 or st.get("smile", 0) > 0.3:
        L("80" + pal["line"], 1.4, *B.f((31, 40), (39, 47, 36, 60)))
    P(G(-116, -30, "70503f", "3e2b2a", "1d131a"), *Hh((-69, 2), (-72, -34, -77, -76, -56, -96), (-24, -114, 28, -113, 54, -96), (73, -82, 74, -44, 68, -2), (63, -20),
        (62, -30, 61, -44, 57, -52), (54, -52, 50, -50, 47, -45), (44, -52, 40, -56, 34, -57), (28, -56, 24, -50, 21, -44), (18, -52, 12, -58, 4, -60),
        (-4, -61, -18, -62, -32, -63), (-44, -63, -52, -60, -56, -56), (-62, -48, -64, -30, -63, -14)))
    P("26181d", *Hh((-62, -20), (-60, -52, -36, -62, -10, -64), (16, -66, 40, -62, 54, -58), (36, -76, 0, -78, -26, -74), (-52, -70, -64, -50, -62, -20)))
    for q in (((-52, -92), (-20, -82, 20, -66, 46, -46)), ((-40, -100), (-6, -90, 26, -72, 30, -44)), ((-24, -106), (10, -98, 36, -82, 56, -56)), ((-60, -78), (-34, -70, -8, -62, 6, -46))):
        L("8a7a5a4a", 1.6, *Hh(q[0], q[1]))
    P("50b08a6c", *Hh((-60, -70), (-50, -96, -20, -108, 14, -108), (-14, -100, -40, -88, -52, -64)))
    for q in (((-46, -96), (-14, -88, 16, -72, 34, -54)), ((-30, -104), (2, -96, 30, -80, 48, -58))):
        L("90a57c62", 1.2, *Hh(q[0], q[1]))
    L("a87a5e", 2.4, *Hh((-72, -40), (-72, -92, -28, -110, 14, -110)))
    for i in range(4):
        L("7d5548", 1.4, *Hh((-62 + i * 7, -50 - i * 8), (-46 + i * 5, -86 - i * 5, -8 + i * 6, -90 - i * 6, 34 + i * 5, -96 + i * 3)))
    L("8c6252", 1.8, *Hh((58, -90), (72, -74, 68, -42)))
    out = [(-73, -44), (-84, -112, 2, -122, 46, -92), (88, -82, 74, -26, 68, 6)] + C[3:]
    air2(B, out, [(-70, 8), (-68, 50), (-50, 90 + j)], [(68, 8), (66, 48), (58, 82 + j)], warm, rim, rk)
    for i in range(5):
        L("70e0a880", 1.1, *Hh((-70 + i * 4, -46 - i * 7), (-58 + i * 3, -92 - i * 2, -14, -94 - i * 4, 30, -102)))


# ---------------- Миша: бритая голова (широкий низкий купол), широкие скулы, тяжёлые веки, щетина ----------------

MISHA = dict(DARKER, hi="ffc890", base="e3a679", mid="c78461", shade="98564b", glow="ffd396", ear="a8624e", nose="ad6a50")


def cont_misha(j):
    return [(-75, -40), (-70, -90, 64, -98, 74, -44), (75, 10), (73, 46, 67, 72 + j), (50, 92 + j, 30, 101 + j, 10, 102 + j), (-16, 102 + j), (-38, 101 + j, -63, 84 + j, -69, 70 + j), (-75, 40, -76, 10)]


def head_misha(st, warm=WARM, rim=RIM, rk=1.0, nk=True):
    st = dict(dict(up=-0.1, squint=0.18, smile=0.45), **st)
    B = Build2(Turn(st.get("yaw", 0), st.get("nod", 0)), open_=8 * st.get("open", 0))
    a, pal, j = B.T.a, MISHA, B.j
    C = cont_misha(j)
    o = -a * 34
    if nk:
        neck(B, pal, 34)
    dome = [(-77, 6), (-90, -58, -66, -101, 0, -102), (62, -101, 88, -58, 76, 6)]
    Dk = lambda *p: B.kt(0.25, *p)
    P([-60, -100, 60, 10, [pal["glow"], pal["base"], pal["mid"]]], *Dk(*dome))
    m.c.save(); m.c.clipPath(m.path(Dk(*dome)), True)
    m.c.drawPath(m.path(Dk((46 + o, -60), (52 + o, -84, 34 + o, -98, 8, -110), (112, -116), (112, 10), (56 + o, 10))), paint("e0" + pal["shade"], 5))
    m.c.drawPath(m.path(Dk((-60, -48), (-56, -84, -28, -96, 6, -96), (-22, -88, -44, -74, -48, -46))), paint("a0fff0cc", 5))
    m.c.drawPath(m.path(Dk((-77, 6), (-88, -46), (-80, -58), (-72, -8))), paint("22362020", 6))
    m.c.restore()
    skin2(B, pal, C, cy=102, ears=1.08, ear=(74, 12), cheeks=0.22)
    m.c.drawPath(m.path(B.c((-68, -44), (-30, -76, 10, -82, 36, -72), (20, -58), (-20, -62, -50, -50, -64, -34))), paint("ff" + pal["hi"], 7))
    stubble(B, C, "3a2226", "68", "3a", 140)
    x, y = B.f((0, 60 + j * 0.4))[0]
    P("60" + pal["base"], (x - 26, y - 6), (x, y - 15, x + 26, y - 6), (x, y + 12, x - 26, y - 6))
    L("40" + pal["line"], 1.1, *B.f((-26, -44), (-6, -49, 6, -45), (18, -42, 28, -45)))
    feat3(B, st, dict(SK, ex=31, ez=0.97, lid=0.38, lidc="cf8f6c", uc=0.55, corner=0.7, socket="7a3a2038", iris=("2a1712", "6d4024", "c08a50"), brow="2c1a1a", browL="74493e", browW=1.4, bArch=-0.6, bY=1.0),
          pal, my=57, nw=1.12, nl=1.0, tip=1.1,
          mspec=dict(SK, mw=1.12, lipH=1.0, lip="a45a4a", lipL="d88f6a"))
    for s in (-1, 1):
        L("80" + pal["line"], 1.35, *B.f((s * 18, 34), (s * 33, 41, s * 36, 56)))
        if st.get("smile", 0) > 0.3 or st.get("smirk", 0) > 0.3:
            for k in (-1, 0, 1):
                L("70" + pal["line"], 1.0, *B.f((s * 47, k * 4), (s * 54, k * 6 + 1)))
    full = Dk(*dome[:1]) + Dk(*dome[1:]) + B.c(*C[3:])
    m.c.save(); m.c.clipPath(m.path(full), True)
    R(X(-73, 72, "4fffde83", "00ff9a54", "17215d90", "5a233868", "92352042"), -100, -140, 100, 140)
    R(G(38, 120, "00222255", "59333047"), -100, 38, 100, 140)
    glow(-61, -19, 93, warm, int(60 * rk))
    glow(71, 28, 69, rim, int(100 * rk))
    m.c.restore()
    L(warm, 1.6, *Dk((-76, 6), (-86, -56, -62, -94, -18, -100)))
    L(rim, 2, *B.c((75, 10), (73, 48), (64, 82 + j)))


# ---------------- Шеф: лысина, седина по бокам, тяжёлое лицо, брыли, второй подбородок ----------------

BOSSP = dict(OLD, hi="fcc8a2", base="e8b094", mid="cf8b78", shade="a4625f", glow="ffd8b2", ear="b06c62", nose="c07668", hi2="ffd9b8")


def cont_boss(j):
    return [(-73, -44), (-67, -90, 59, -97, 71, -47), (74, 8), (77, 44, 73, 74 + j), (62, 96 + j, 38, 104 + j, 8, 105 + j), (-22, 104 + j), (-48, 101 + j, -71, 88 + j, -75, 74 + j), (-77, 40, -74, 8)]


def head_boss(st, warm=WARM, rim=RIM, rk=1.0, nk=True):
    st = dict(dict(up=0.0, squint=0.05), **st)
    B = Build2(Turn(st.get("yaw", 0), st.get("nod", 0)), open_=8 * st.get("open", 0))
    a, pal, j = B.T.a, BOSSP, B.j
    C = cont_boss(j)
    o = -a * 34
    Dk = lambda *p: B.kt(0.25, *p)
    if nk:
        neck(B, pal, 40, top=60)
    P(G(92, 124, pal["mid"], pal["shade"]), *B.c((-48, 90 + j), (-30, 120 + j, 30, 121 + j, 50, 90 + j)))
    for s in (-1, 1):  # седина сзади, выглядывает за черепом
        P(G(-70, 30, "8e8894", "5c5664"), *Dk((s * 76, 24), (s * 88, -6, s * 86, -44, s * 72, -62), (s * 68, -44), (s * 74, -10, s * 70, 14)))
    dome = [(-76, 2), (-88, -58, -64, -100, 0, -101), (60, -100, 86, -58, 75, 2)]
    P([-60, -100, 60, 10, [pal["glow"], pal["base"], pal["mid"]]], *Dk(*dome))
    m.c.save(); m.c.clipPath(m.path(Dk(*dome)), True)
    m.c.drawPath(m.path(Dk((46 + o, -60), (52 + o, -84, 34 + o, -98, 8, -110), (112, -116), (112, 10), (56 + o, 10))), paint("d8" + pal["shade"], 5))
    m.c.drawPath(m.path(Dk((-58, -48), (-54, -84, -28, -96, 6, -96), (-22, -88, -42, -74, -46, -46))), paint("b0fff4e4", 5))
    m.c.restore()
    skin2(B, pal, C, cy=105, ears=1.12, ear=(74, 15), cheeks=0.28)
    m.c.drawPath(m.path(B.c((-66, -44), (-30, -76, 10, -82, 34, -72), (20, -58), (-20, -60, -48, -48, -62, -32))), paint("ff" + pal["hi"], 7))
    L("90" + pal["line"], 1.3, *B.c((-30, 106 + j), (0, 113 + j, 30, 106 + j)))
    for s in (-1, 1):  # седые виски: растут на голове, прижаты, кончики над ушами
        lit = s < 0
        P(G(-52, 22, "e2dcdc" if lit else "a9a2aa", "aaa3ab" if lit else "7c7581", "7a7380" if lit else "554f5c"),
          *Dk((s * 70, -50), (s * 78, -42, s * 80, -30, s * 80, -20), (s * 83, -14), (s * 80, -6), (s * 82, 2), (s * 78, 8), (s * 79, 15), (s * 74, 18), (s * 70, 10), (s * 66, -8, s * 66, -30, s * 64, -44)))
        for k in range(4):
            L(("a0f6f2f0" if lit else "60c0bac4"), 1.0, *Dk((s * (67 + k * 2.5), -46 + k * 3), (s * (75 + k * 1.5), -30 + k * 4, s * (76 + k), -6 + k * 5, s * (74 + k * 0.5), 10)))
    glow(*B.f((0, 26))[0], 20, "e2725e", 44)
    for s in (-1, 1):
        glow(*B.f((s * 40, 30))[0], 22, "e07060", 30)
    ln = pal["line"]
    for i, yy in enumerate((-38, -48)):
        L("50" + ln, 1.2, *B.f((-32 + i * 4, yy), (-10, yy - 5, 4, yy), (18, yy + 3, 34 - i * 4, yy - 1)))
    for s in (-1, 1):
        L("a8" + ln, 1.6, *B.f((s * 18, 31), (s * 36, 44, s * 38, 64)))
        L("78" + ln, 1.3, *B.f((s * 32, 68 + j), (s * 40, 80 + j, s * 45, 92 + j)))
        L("50" + ln, 1.0, *B.f((s * 54, 4), (s * 62, 9)))
        if st.get("angry", 0) > 0.15:
            L("90" + ln, 1.3, *B.f((s * 5, -13), (s * 7, -20, s * 5, -26)))
    feat3(B, st, dict(SK, ex=30, ez=0.93, lid=0.56, bags=1, uc=0.8, corner=0.9, iris=("22303a", "5c7482", "a9b8bb"), brow="8a8089", browL="f0eae6", browW=1.3, bushy=1, bArch=0.5, browUp=3.0, lidc="d29a80", socket="6a382038"),
          pal, my=61, nw=1.24, nl=1.06, tip=1.2,
          mspec=dict(SK, mw=1.1, lipH=0.65, lipU=0.8, down=0.35, lip="a55d54", lipL="d89078"))
    full = Dk(*dome) + B.c(*C[3:])
    m.c.save(); m.c.clipPath(m.path(full), True)
    R(X(-73, 72, "4fffde83", "00ff9a54", "17215d90", "5a233868", "92352042"), -100, -140, 100, 140)
    R(G(38, 120, "00222255", "59333047"), -100, 38, 100, 140)
    glow(-61, -19, 93, warm, int(60 * rk))
    glow(71, 28, 69, rim, int(100 * rk))
    m.c.restore()
    L(warm, 1.6, *B.c((-75, 8), (-78, 46), (-62, 96 + j)))
    L(rim, 2, *B.c((74, 8), (76, 46), (66, 92 + j)))
    for i in range(4):
        L("60fff6e6", 1.1, *Dk((-74 + i * 3, -40 - i * 8), (-62 + i * 3, -84 - i * 3, -24, -96 - i * 2, 8, -100)))


# ---------------- Юля: женский череп — узкий подбородок, большие глаза, тонкие брови, полные губы, волосы до плеч ----------------

YULP = dict(BLOND, hi="ffe2c6", base="f7cdae", mid="e5b097", shade="c08478", glow="ffead0", ear="c58676", line="8e4c5a", nose="d89a88", hi2="fff0d8")


def cont_yul(j):
    return [(-63, -44), (-58, -90, 52, -96, 61, -46), (62, 2), (62, 30, 57, 52 + j), (46, 74 + j, 26, 88 + j, 6, 90 + j), (-6, 90 + j), (-26, 88 + j, -52, 70 + j, -58, 54 + j), (-63, 30, -64, 2)]


def fur(pts, r, col, col2):
    """Мех: волнистая кромка по линии точек."""
    from math import atan2, cos, sin
    path = []
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        a = atan2(y1 - y0, x1 - x0) - 1.5708
        mx, my = (x0 + x1) / 2 + cos(a) * r, (y0 + y1) / 2 + sin(a) * r
        path.append((x0, y0, mx, my))
    q = [pts[0]] + [(c[2], c[3], pts[i + 1][0], pts[i + 1][1]) for i, c in enumerate(path)]
    back = [(x - 0, y + r * 1.6) for x, y in reversed(pts)]
    P(G(min(p[1] for p in pts) - r, max(p[1] for p in pts) + 2 * r, col, col2), *q, *back)


def parka(turn=0.0, warm="edac71", rim="74cadd"):
    """Оливковая парка нараспашку, мех по капюшону и краю, тёмная кофта под ней."""
    import body
    w = 0.9
    T = body.Roll(turn, w)
    W = lambda x: x * w
    hood = [(W(-118), 128), (W(-112), 70, W(-60), 40, 0, 40), (W(60), 40, W(112), 70, W(118), 128)]
    P(G(40, 130, "4a4c2a", "2c2e18"), *T(*hood))
    bodyp = [(-46, 74), (W(-100), 94, W(-168), 94, W(-188), 132), (W(-166), 300), (W(-154), 420, W(-152), 524), (W(152), 524), (W(154), 420, W(166), 300), (W(188), 132), (W(168), 94, W(100), 94, 46, 74)]
    P(X(W(-200), W(200), "a2a56a", "767a44", "53562e", "666a3a", "44462a", "2e301c"), *bodyp)
    m.c.save(); m.c.clipPath(m.path(bodyp), True)
    for q in ([(-150, 190), (-118, 250, -122, 330, -146, 380), (-96, 320, -98, 240, -150, 190)], [(130, 200), (110, 260, 112, 330, 136, 380), (90, 320, 96, 240, 130, 200)]):
        m.c.drawPath(m.path(T(*q)), paint("70262814", 5))
    m.c.restore()
    P(G(80, 420, "2c2729", "121012"), *T((-42, 78), (42, 78), (58, 420), (-58, 420)))
    P(G(28, 150, YULP["mid"], YULP["shade"]), (-23, 28), (23, 28), (27, 104), (0, 146), (-27, 104))
    soft("80" + YULP["shade"], 5, (-24, 40), (24, 40), (24, 70), (-24, 64))
    for s in (-1, 1):
        lit = s < 0
        flap = T((s * 42, 80), (s * 118, 112), (s * 128, 524), (s * 60, 524), (s * 54, 300))
        P(G(80, 524, "8e9258" if lit else "6c7040", "606436" if lit else "4a4c2a", "3e4024"), *flap)
        L("9a" + ("c4c88a" if lit else "8a8e5a"), 1.4, *T((s * 54, 300), (s * 60, 524)))
        fur(T((s * 30, 64), (s * 40, 90), (s * 48, 120), (s * 52, 150), (s * 54, 180), (s * 56, 210), (s * 57, 240)), 4.5, "cdbb9a" if lit else "a08e72", "8a7860" if lit else "6a5a48")
    fur(T((W(-116), 126), (W(-104), 90), (W(-80), 62), (W(-50), 48), (W(-20), 42), (0, 41), (W(20), 42), (W(50), 48), (W(80), 62), (W(104), 90), (W(116), 126)), 5.5, "d6c4a2", "8f7d64")
    L("c0" + warm, 2.4, (W(-186), 128), (W(-166), 96, W(-118), 94))
    L("90" + rim, 2.4, (W(112), 94), (W(160), 94, W(186), 116))


def head_yulia(st, warm=WARM, rim=RIM, rk=1.0, nk=True, back=True):
    st = dict(dict(up=0.26, sad=0.16, smile=0.32, wide=0.36), **st)
    tr(0, 0, 0.95)
    B = Build2(Turn(st.get("yaw", 0), st.get("nod", 0)), open_=7 * st.get("open", 0))
    a, pal, j = B.T.a, YULP, B.j
    C = cont_yul(j)
    Hh = lambda *p: B.kt(0.45, *p)
    Hb = lambda *p: B.kt(0.15, *p)
    if back:  # волосы сзади: по черепу, за шеей, до лопаток
        P(G(-110, 200, "4a3029", "2c1b1a", "140c10"), *Hb((-74, -64), (-90, -128, 88, -128, 74, -64), (86, 10, 90, 110, 92, 178), (60, 186), (-60, 186), (-92, 178), (-90, 110, -86, 10, -74, -64)))
    if nk:
        neck(B, pal, 23, top=58)
    skin2(B, pal, C, cy=90, ears=0, cheeks=0.0, chinl=False, sa="a8", sb=7)
    feat3(B, st, dict(SK, ex=28, ez=1.15, ew=1.04, tilt=1.2, ir=1.12, uc=0.1, corner=0.0, iris=("2a1610", "6e3e24", "b77c4c"), brow="5a3a30", browL="9a6e5c", browW=0.58, bArch=1.8, bT=2.0, lash="22141a", lidw=0.7, fold="40" + pal["line"], socket="30382138", crease="b06a62"),
          pal, my=51, nw=0.74, nl=0.82, tip=0.8, nlw=1.1,
          mspec=dict(SK, mw=1.0, lipH=1.5, lipU=1.45, lip="d47678", lipT="b45c64", lipL="fab8a6", crease="b8766e", lineC="8a3440", lineW=1.6, cornerA="48"))
    for sx in (-1, 1):  # лёгкий румянец
        glow(*B.f((sx * 36, 34))[0], 24, "f08a80", 38)
    # пробор и две пряди вдоль лица, закрывают уши, кончики подкручены внутрь
    for s in (-1, 1):
        lit = s < 0
        P(G(-110, 190, "60402f" if lit else "4a2f29", "2f1d1c", "170e12"),
          *Hh((s * 3, -108), (s * 46, -120, s * 82, -100, s * 88, -56), (s * 96, -10, s * 94, 54, s * 100, 112), (s * 104, 152, s * 96, 178, s * 76, 186), (s * 80, 174, s * 72, 162, s * 64, 150),
              (s * 62, 100, s * 61, 50, s * 61, 10), (s * 60, -30, s * 46, -64, s * 22, -84), (s * 12, -92, s * 6, -99, s * 3, -106)))
        for k in range(4):
            L(("8aa4705a" if lit else "50784838"), 1.3, *Hh((s * (10 + k * 6), -98 + k * 3), (s * (50 + k * 5), -98 + k * 6, s * (76 + k * 2), -52 + k * 6, s * (82 + k * 2), 60 + k * 24)))
    # чёлка набок: от пробора через лоб к виску, прикрывает высокий лоб
    P(G(-106, -30, "5e3d30", "3a2520", "1e1214"), *Hh((6, -106), (-18, -104, -46, -90, -60, -62), (-66, -48, -64, -34, -62, -24), (-54, -34, -42, -42, -32, -48), (-18, -56, -6, -68, 2, -82), (6, -90, 8, -98, 6, -106)))
    L("80a4705a", 1.4, *Hh((2, -100), (-22, -96, -44, -80, -56, -44)))
    L("60c08a6a", 1.1, *Hh((-4, -92), (-20, -84, -36, -66, -46, -44)))
    P("38c08a6a", *Hh((-8, -104), (-40, -114, -68, -96, -78, -60), (-70, -70, -42, -98, -8, -100)))  # блик на волосах
    L("c06e4a3e", 2.2, *Hh((-8, -103), (-42, -112, -68, -90, -76, -48)))
    out = [(-64, -44), (-58, -100, 52, -104, 62, -46)] + C[2:]
    air2(B, out, [(-63, 8), (-60, 36), (-48, 70 + j)], [(62, 8), (61, 30), (52, 64 + j)], warm, rim, rk * 0.55)
    pop()


HEROES = dict(max=head_max, misha=head_misha, boss=head_boss, yulia=head_yulia)


def bust(n, st, turn=0.0, warm=WARM, rim=RIM):
    """По пояс: туловище и одежда ChatGPT (у Макса чёрный костюм, как в фильме), голова — наша."""
    import body
    body.WEAR.setdefault("max_k", dict(cl="black", tie=("4a4f5e", "23263a", "0c0d16"), skin=body.TAN, wide=0.98, neck=(42, "b9765f", "7f4440")))
    body.WEAR.setdefault("misha_k", dict(body.WEAR["misha"], neck=(52, "ad6a50", "6e3a35")))
    body.WEAR.setdefault("boss_k", dict(body.WEAR["boss"], neck=(56, "b8746a", "7a4648")))
    if n == "yulia":
        tr(0, 0, 0.95)
        Bb = Build2(Turn(st.get("yaw", 0), st.get("nod", 0)))
        P(G(-110, 200, "4a3029", "2c1b1a", "140c10"), *Bb.kt(0.15, (-74, -64), (-90, -128, 88, -128, 74, -64), (86, 10, 92, 110, 96, 190), (60, 200), (-60, 200), (-96, 190), (-92, 110, -86, 10, -74, -64)))
        pop()
        parka(turn, "edac71", "74cadd")
        head_yulia(st, warm, rim, nk=False, back=False)
        return
    if n == "vadim":
        body.torso("vadim", turn, rim="74cadd", warm="edac71")
        H0.HEADS["vadim"](st, warm, rim)
        return
    body.torso(n + "_k", turn, rim="74cadd", warm="edac71", square=False)
    HEROES[n](st, warm, rim, nk=False)
NAMES = dict(vadim="Вадим (ChatGPT)", max="Макс", misha="Миша", boss="Шеф", yulia="Юля")


def label(x, y, s):
    import skia
    f = skia.Font(skia.Typeface("DejaVu Sans"), 30)
    m.c.drawString(s, x - f.measureText(s) / 2, y, f, paint("c8d4e2"))


if __name__ == "__main__":
    out, mode = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "line")
    if mode == "line":
        W, Hh = 2350, 800
        m.begin(W, Hh)
        m.R(m.G(0, Hh, "38506c", "1c2a42"), 0, 0, W, Hh)
        for i, n in enumerate(("vadim", "max", "misha", "boss", "yulia")):
            import skia
            m.c.save()
            m.c.clipRect(skia.Rect.MakeXYWH(i * 470, 0, 470, 740))
            tr(235 + i * 470, 270, 1.3)
            bust(n, dict(), 0.0)
            pop()
            m.c.restore()
            label(235 + i * 470, 780, NAMES[n])
    else:
        import skia
        ex = [dict(), dict(yaw=0.3, smirk=0.8, cock=0.5, gx=0.4), dict(yaw=-0.3, angry=0.8, squint=0.3, gx=-0.3, smile=0.0, sad=0.0), dict(yaw=0.18, open=0.7, sad=0.6, wide=0.4, up=0.3)]
        rows = ("max", "misha", "boss", "yulia") if mode == "emo" else (mode,)
        W, Hh = 1600, 430 * len(rows)
        m.begin(W, Hh)
        m.R(m.G(0, Hh, "38506c", "1c2a42"), 0, 0, W, Hh)
        for r, n in enumerate(rows):
            for i, e in enumerate(ex):
                m.c.save()
                m.c.clipRect(skia.Rect.MakeXYWH(i * 400 + 4, r * 430 + 4, 392, 422))
                tr(200 + i * 400, 196 + r * 430, 1.42)
                bust(n, e, e.get("yaw", 0) * 0.35)
                pop()
                m.c.restore()
    cv2.imwrite(out, cv2.cvtColor(m.v.C.b[:, :, :3], cv2.COLOR_RGB2BGR), [1, 94])
