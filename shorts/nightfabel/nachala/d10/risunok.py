"""Люди «Подписи» приёмом Вадима из мокрого зеркала (../../zavtra/rush/mirror.py): переход света по лицу, крупные грани, тёмно-кожная линия вместо
чёрного контура, тёплый край слева и цветной край справа. Кто есть кто, черепа и мимика — как у принятых плоских людей ../d9/pero/golovy.js.

Две мерки. Голова рисуется в мерке зеркала (глаза около y = 0, подбородок 98, полуширина 72), тело — в мерке d9 (подбородок 0, единица 0,92 см);
одна единица d9 = 8,2 единицы зеркала, поэтому камеры, наклоны и кивки сцен подходят без правок.
"""
import math
from math import asin, cos, sin
import skia

K = 8.2  # единиц зеркала в единице d9


def argb(s, a=1.0):
    s = s.lstrip("#")
    v = int(s, 16) if len(s) == 8 else (255 << 24) | int(s, 16)
    return (int(((v >> 24) & 255) * max(0.0, min(1.0, a))) << 24) | (v & 0xFFFFFF)


def mixc(a, b, k):
    a, b = a.lstrip("#")[-6:], b.lstrip("#")[-6:]
    return "".join("%02x" % int(round(int(a[i : i + 2], 16) * (1 - k) + int(b[i : i + 2], 16) * k)) for i in (0, 2, 4))


mix = lambda a, b, k: a + (b - a) * k
cl = lambda x, a=0.0, b=1.0: max(a, min(b, x))


def S(x, a, b):
    t = cl((x - a) / (b - a))
    return t * t * (3 - 2 * t)


def path(pts, closed=True):
    p = skia.Path()
    p.moveTo(*map(float, pts[0]))
    for q in pts[1:]:
        q = [float(v) for v in q]
        {2: p.lineTo, 4: p.quadTo, 6: p.cubicTo}[len(q)](*q)
    if closed:
        p.close()
    return p


def G(y0, y1, *cs):
    return [0, y0, 0, y1, cs]


def X(x0, x1, *cs):
    return [x0, 0, x1, 0, cs]


def D(x0, y0, x1, y1, *cs):
    return [x0, y0, x1, y1, cs]


class Pero:
    """Холст в единицах рисунка: P — форма, L — линия, E — овал, glow — мягкое пятно. Цвет — hex (можно с прозрачностью спереди) или переход."""

    def __init__(s, c, px=1.0):
        s.c, s.px = c, px  # px — точек кадра в единице: тоньше точки линии не бывает

    def paint(s, col, w=0.0, blur=0.0, a=1.0):
        p = skia.Paint(AntiAlias=True)
        if isinstance(col, str):
            p.setColor(argb(col, a))
        else:
            n = len(col[4])
            st = list(col[5]) if len(col) > 5 else [i / (n - 1) for i in range(n)]
            p.setShader(skia.GradientShader.MakeLinear([(col[0], col[1]), (col[2], col[3])], [argb(x) for x in col[4]], st))
            p.setAlphaf(cl(a))
        if w:
            m = 0.85 / s.px
            if w < m:
                p.setAlphaf(p.getAlphaf() * w / m)
                w = m
            p.setStyle(skia.Paint.kStroke_Style)
            p.setStrokeWidth(w)
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setStrokeJoin(skia.Paint.kRound_Join)
        if blur:
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        return p

    def P(s, col, *pts, blur=0.0, a=1.0):
        s.c.drawPath(pts[0] if isinstance(pts[0], skia.Path) else path(pts), s.paint(col, 0, blur, a))

    def L(s, col, w, *pts, blur=0.0, a=1.0):
        s.c.drawPath(pts[0] if isinstance(pts[0], skia.Path) else path(pts, False), s.paint(col, w, blur, a))

    def T(s, col, w, *pts, t0=0.0, t1=0.0, a=1.0):
        """Линия с нажимом: к концам тоньше (t0, t1 — доля толщины в начале и в конце)."""
        p = path(pts, False)
        m = skia.PathMeasure(p, False)
        n, le = 22, m.getLength()
        if le < 1e-3:
            return
        A, B = [], []
        for i in range(n + 1):
            u = i / n
            (q, t) = m.getPosTan(le * u)
            k = mix(t0, 1, S(u, 0, 0.45)) * mix(t1, 1, S(1 - u, 0, 0.45))
            r = max(w * k / 2, 0.30 / s.px)
            A.append((q.x() - t.y() * r, q.y() + t.x() * r))
            B.append((q.x() + t.y() * r, q.y() - t.x() * r))
        s.c.drawPath(path(A + B[::-1]), s.paint(col, 0, 0, a))

    def E(s, col, x, y, rx, ry=None, a=1.0, blur=0.0):
        ry = rx if ry is None else ry
        s.c.drawOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), s.paint(col, 0, blur, a))

    def glow(s, x, y, r, col, a):
        """a — 0…255, как в зеркале."""
        sh = skia.GradientShader.MakeRadial((x, y), r, [(int(cl(a, 0, 255) * f) << 24) | (int(col, 16) & 0xFFFFFF) for f in (1, 0.49, 0.20, 0.052, 0)])
        s.c.drawCircle(x, y, r, skia.Paint(Shader=sh, AntiAlias=True))

    def tr(s, x=0, y=0, k=1, a=0, sy=None):
        s.c.save()
        s.c.translate(x, y)
        s.c.rotate(a)
        s.c.scale(k, k if sy is None else sy)

    def pop(s):
        s.c.restore()

    def clip(s, *pts):
        s.c.save()
        s.c.clipPath(pts[0] if isinstance(pts[0], skia.Path) else path(pts), skia.ClipOp.kIntersect, True)


def flip(pts):
    """Зеркально по x, порядок точек тот же."""
    return [tuple(-v if i % 2 == 0 else v for i, v in enumerate(q)) for q in pts]


# ------------------------------------------------------------------ поворот головы
class Turn:
    """Точки лица едут по цилиндру, дальняя сторона сжимается; контур почти на месте."""

    def __init__(s, yaw=0.0, R=74.0):
        s.a, s.R = yaw, R

    def one(s, x, y, h=0.0):
        if not s.a:
            return x, y
        r = s.R + h
        b = asin(cl(x / s.R, -0.995, 0.995))
        return r * sin(b + s.a) - r * sin(b) + x, y

    def __call__(s, *pts, h=0.0):
        return [tuple(z for i in range(0, len(q), 2) for z in s.one(q[i], q[i + 1], h)) for q in pts]

    def c(s, *pts, k=9.0):
        """Контур: чуть сдвигается целиком, низ сильнее."""
        return [tuple(v + s.a * k * (0.55 + 0.45 * S(q[i + 1], -20, 95)) if i % 2 == 0 else v for i, v in enumerate(q)) for q in pts]


# ------------------------------------------------------------------ краски
SKIN = dict(
    # hi — освещённая сторона, base, mid — к тени, shade — боковая грань, deep — под челюстью, glow — грань лба, nose — грань носа, line — линии
    vadim=dict(hi="ffce97", base="efba8e", mid="d99777", shade="ac675b", deep="753743", glow="ffda9d", ear="b67060", line="864253", crease="994e46", nose="b9765e", strip="ffdea3", lip="ad5e51", lipL="dc9270", socket="54382138"),
    shef=dict(hi="ffcb9c", base="e9b48e", mid="cf8f78", shade="a2605a", deep="6d3440", glow="ffd9ab", ear="b0695c", line="7e4049", crease="8e4a45", nose="b0705f", strip="ffe0b0", lip="a55b52", lipL="d48d72", socket="50382138"),
    parizh=dict(hi="ffd4ac", base="eebf9f", mid="d29a88", shade="a56a68", deep="70404c", glow="ffe2bd", ear="b47268", line="84485a", crease="955250", nose="b57a6e", strip="ffe9c4", lip="a8625c", lipL="d99a84", socket="58382140"),
    misha=dict(hi="f9bf8b", base="dfa27a", mid="bf7f62", shade="925148", deep="5f2e38", glow="ffcf97", ear="a05f4e", line="733a40", crease="84453f", nose="a0634f", strip="ffd6a0", lip="9c5648", lipL="cc8468", socket="58301c30"),
)


# ------------------------------------------------------------------ части лица
def ear(p, x, y, s, pal, k=1.0, lit=False):
    p.tr(x, y, s * k, 0, k)
    p.P(D(-6, -20, 14, 20, mixc(pal["ear"], pal["base"], 0.55 if lit else 0.10), pal["ear"], mixc(pal["ear"], pal["deep"], 0.35)), (-9, -17), (12, -34, 19, -16, 10, 5), (5, 23, -8, 22, -9, 16))
    p.P(pal["deep"], (3, -13), (11, -17, 12, -8, 8, 3), (5, 9, 1, 8, 2, 2), (6, -4, 5, -9, 3, -13), a=0.42)
    p.L(pal["line"], 2, (3, -10), (10, -13, 4, 0, 1, 3), a=0.9)
    p.pop()


def glaz(p, T, s, st, q, pal):
    """Глаз и бровь. st: o — раскрыт (1 — спокойно, 0 — закрыт), gx, gy — взгляд, by, bi, bo — брови, up — какая поднята; q — мерки героя."""
    ez = q.get("ez", 1.0)
    cx, cy = T.one(s * q.get("ex", 30), q.get("ey", 0))
    near = 1 - 0.30 * max(0.0, s * T.a / 0.6) * 2
    p.tr(cx, cy, s * near * ez * 0.88, 0, ez)
    o = st.get("o", 1.0)
    lid = q.get("lid", 0.0)
    h = 5.75 * cl(o, 0, 1.6) * q.get("eo", 1.0)
    up, dn = 1.36 - 0.52 * lid, 0.90 - 0.10 * lid
    p.P(pal["socket"], (-21, -10), (-13, -20, 17, -24, 24, -6), (18, 3), (-17, 4))
    if lid:  # тяжёлое веко: освещённая складка над глазом
        p.P(mixc(pal["base"], pal["shade"], 0.30), (-18, 0), (-11, -11 - h * 0.35, 8, -13 - h * 0.35, 21, -3), (11, -(up + 0.10) * h - 2, -8, -(up + 0.24) * h - 2, -18, 0), a=0.55 + 0.35 * lid)
    shape = [(-16, 2), (-9, -up * h, 8, -(up + 0.02) * h, 17, 0), (11, dn * h, -6, (dn + 0.02) * h, -16, 2)]
    if h > 0.7:
        p.P(G(-9, 9, "a89a9c", "fbf1e4", "f6dcc8"), *shape)
        p.clip(*shape)
        f = 1 if s > 0 else -1
        p.tr((st.get("gx", 0) / (near * ez * 0.88)) * f, -0.6 + st.get("gy", 0) / ez)
        r = q.get("ir", 1.0)
        p.E("162135", 0, 0, 7.1 * r, 7.8 * r)
        p.E(G(-6, 7, *q["iris"]), 0, 0, 6.05 * r, 6.8 * r)
        p.E("0f1220", 0, 0, 3.9 * r, 4.7 * r)
        p.E("ffffff", -2.7 * f * r, -3.0 * r, 1.25 * r, 1.2 * r)
        p.pop()
        p.P(pal["deep"], (-17, 3), (-9, -up * h - 3, 8, -up * h - 3, 18, -2), (10, -up * h * 0.42, -8, -up * h * 0.42, -17, 3), a=0.34)  # тень века на глазу
        p.c.restore()
    # верхняя линия века: толстая, сходит к углам
    lw = q.get("lash", 1.0)
    p.P(q.get("lashc", "271e30"), (-17, 2.2), (-8, -(up + 0.30) * h - 2 * lw, 10, -(up + 0.13) * h - 2.3 * lw, 20.5, -2.2), (14, 1), (8, -(up - 0.24) * h, -7, -(up - 0.10) * h, -17, 2.2))
    p.T(pal["crease"], 1.25, (-15, -4.6), (-8, -13.5 - h * 0.25, 9, -14.5 - h * 0.25, 21, -5.5), t0=0.2, t1=0.3, a=0.35 + 0.45 * lid)
    p.T(pal["crease"], 1.15, (-10, 9), (3, 14, 15, 7), t0=0.2, t1=0.2)
    for j in range(q.get("bags", 0)):
        p.T(pal["crease"], 1.35, (-14, 11 + j * 4.2), (1, 20.5 + j * 4, 18, 10 + j * 4), t0=0.1, t1=0.1, a=0.62)
    p.T(pal["crease"], 1.0, (17, 4), (22, 6), t0=0.6, t1=0.1)
    for j in range(q.get("lap", 0)):
        p.T(pal["crease"], 1.0, (23, -3 + j * 3.6), (31, -6.5 + j * 5.6), t0=0.8, t1=0.1, a=0.6)
    # бровь: толстая грань со светлой кромкой сверху
    w = q.get("bw", 1.0)
    lift = st.get("up", 0) * s > 0
    b = -14.0 + q.get("bdy", 0) + st.get("by", 0) - (4.6 if lift else 0)
    inn, ou = b + q.get("bin", 0) + st.get("bi", 0) + 1.6 * st.get("fur", 0), b + q.get("bou", 0) + st.get("bo", 0)
    ix = -22 - 2.2 * st.get("fur", 0)
    col = q["brow"]
    B = [(ix, inn), (ix + 3.5, inn - 7 * w), (5, (inn + ou) / 2 - 5.4 * w - 4), (15, ou - 3 * w - 2.6), (24, ou + 5), (9, (inn + ou) / 2 - 1.4), (-15, mix(inn, ou, 0.25) + 1.6)]
    p.P(D(-22, 0, 24, 0, mixc(col, q["browL"], 0.18), col, mixc(col, "120a14", 0.25)), *B)
    p.L(q["browL"], 1.2, (ix + 3.4, inn - 6.4 * w), (4, (inn + ou) / 2 - 5.4 * w - 4.2, 14, ou - 3 * w - 3.0), a=0.75)
    p.pop()


def nos(p, T, pal, w=1.0, y0=-8, y1=34, dy=0.0):
    """Нос: теневая грань справа, светлая полоска, низ одной линией."""
    f = lambda x, y, h=0: T((x * w, y0 + (y + 8) * (y1 - y0) / 42 + dy), h=h)[0]
    p.P(pal["nose"], f(3, -8, 4), (*f(4, 16, 14), *f(13, 28, 14)), f(0, 34, 14), f(-12, 29, 12), f(2, 26, 16))
    p.P(pal["deep"], f(-10, 29.4, 11), (*f(-5, 28.6, 13), *f(-1, 33, 15)), (*f(6, 30, 13), *f(12, 28.6, 11)), (*f(8, 34, 13), *f(0, 38, 14)), (*f(-6, 35, 13), *f(-10, 29.4, 11)), a=0.26)
    p.T(pal["line"], 2.0, f(-12, 29, 10), (*f(-6, 27.6, 13), *f(-1, 32.4, 15)), (*f(8, 29, 13), *f(12, 28.4, 10)), t0=0.35, t1=0.35)
    p.L(pal["strip"], 3.0, f(-2, 6, 14), f(-6, 21.5, 16), a=0.92)


def rot(p, T, y, st, pal, w=1.0, lipH=1.0, us=False):
    """Рот: o — открыт 0…1, sm — улыбка −1…1, sk — ухмылка правым углом, z — зубы."""
    o, sm, sk, z = st.get("mo", 0), st.get("sm", 0), st.get("sk", 0), st.get("z", 0)
    x, yy = T.one(0, y)
    ww = w * (1 + 0.12 * max(sm, 0) - 0.05 * max(-sm, 0) - 0.10 * o + 0.10 * z)
    p.tr(x, yy, ww * (1 - 0.14 * abs(T.a) / 0.6), 0, 1)
    h = o * 19 + z * 7.5
    cl_, cr = 4 - 5.4 * sm, 4 - 5.4 * sm - 7.5 * sk
    lp = lipH
    if not us:
        p.P(pal["lip"], (-24, cl_), (-13, -3 - h * 0.26, -5, -4.2 - h * 0.26, 0, -3 - h * 0.26), (7, -5 - h * 0.26, 19, -1 - 3 * sk, 23, cr), (12, h * 0.8 + 5.6 * lp, -11, h * 0.9 + 6 * lp, -24, cl_))
    else:
        p.P(pal["lip"], (-22, cl_), (-9, 1 + h * 0.3, 9, 1 + h * 0.3, 21, cr), (12, h * 0.8 + 5.6 * lp, -11, h * 0.9 + 6 * lp, -22, cl_))
    if h > 1.0:
        M = [(-22.5, cl_), (-16, -1 - h * 0.28, -6, -2 - h * 0.27, 0, -1 - h * 0.28), (9, -3 - h * 0.24, 20, 1 - 3 * sk, 22.5, cr), (13, h * 0.74, -9, h * 0.77, -22.5, cl_)]
        p.P("3a1822", *M)
        p.clip(*M)
        p.E("8a3a42", 1, h * 0.92, 13, h * 0.42)
        p.P(G(-6, 4, "f3dfc6", "d8bda4"), (-24, cl_ - 2), (-10, -6 - h * 0.30, 10, -6 - h * 0.30, 24, cr - 2), (14, 1.4 + 2.4 * z + h * 0.02, -13, 1.4 + 2.6 * z + h * 0.02, -24, cl_ - 2))
        if z > 0.5:
            p.P(G(3, 9, "d8bda4", "b79a88"), (-17, 6 - 4 * sm), (0, h * 0.62, 17, 6 - 4 * sm), (0, h * 0.95, -17, 6 - 4 * sm), a=0.55)
            for i in range(-2, 3):
                p.L("8a5a50", 0.7, (i * 6.0, -6), (i * 6.0, 3), a=0.38)
        p.c.restore()
        p.T("401c26", 1.9, (-23, cl_), (-14, -2 - h * 0.27, -6, -2.5 - h * 0.27, 0, -1.6 - h * 0.28), (9, -3.4 - h * 0.24, 20, 0.6 - 3 * sk, 23, cr), t0=0.5, t1=0.5)
    else:
        p.T("401c26", 2.7, (-24, cl_), (-10, 1.6 + 2.5 * sm, 8, 1.3 + 2.5 * sm - 1.5 * sk, 24, cr), t0=0.35, t1=0.35)
    p.T(pal["lipL"], 1.6, (-9, h * 0.62 + 4), (-4, h * 0.73 + 5, 5, h * 0.67 + 4), t0=0.3, t1=0.3)
    p.T(pal["crease"], 1.7, (-11, h * 0.72 + 10), (2, h * 0.75 + 13, 9, h * 0.72 + 10), t0=0.2, t1=0.2, a=0.8)
    for q, cy in ((-1, cl_), (1, cr)):
        p.T(pal["crease"], 1.6, (q * 24, cy - 2), (q * 28, cy, q * 27, cy + 4), t0=0.4, t1=0.4, a=0.8)
    p.pop()


def vozduh(p, C, T, warm="ffbf78", rim="f37259", k=1.0, jaw=0.0, a=1.0, L1=None, L2=None):
    """Воздух сцены на голове: тепло слева, холодная тень, цветной отсвет справа — и два ярких края."""
    p.clip(C)
    p.P(X(-73, 72, "4affde83", "00ff9a54", "17215d90", "5a233868", "92352042"), (-130, -190), (130, -190), (130, 140), (-130, 140), a=0.95 * a)
    p.P(G(38, 112 + jaw, "00222255", "59333047"), (-130, 38), (130, 38), (130, 140), (-130, 140), a=a)
    p.glow(-61, -19, 93, warm, int(66 * k))
    p.glow(74, 30, 70, rim, int(96 * k))
    p.c.restore()
    if L1:
        p.T(warm, 2.1, *L1, t0=0.3, t1=0.3)
    if L2:
        p.T(rim, 2.7, *L2, t0=0.35, t1=0.35)
