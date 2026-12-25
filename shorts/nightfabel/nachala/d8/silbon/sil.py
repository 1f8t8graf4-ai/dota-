#!/usr/bin/env python3
"""«Духless» — герои в стиле «Эль Сильбона» (25.12, Андрей: «сделай слендермена в стиле эль сильбона и Мишу и Юлю»).

Стиль: толстый тёмный контур у героя, плоский цвет + одна тень и кромка света, глаза — чёрные овалы с бликом,
нос — галочка, рот — одна линия, румянец; руки — варежки, у монстров — длинные пальцы с суставами;
фон слоями без контура, свечение, лёгкое зерно. Каждая деталь рисуется отдельно вокруг своего шарнира —
так её потом можно двигать (перекладка, как в «Эль Сильбоне»).

  python sil.py <папка> slender|misha|yulia|all
"""
import math, os, random, sys
import numpy as np
import skia

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, '..', 'fonts', 'Montserrat-ExtraBold.ttf')
OUT = '#120c16'   # контур героев
OW = 7.0          # толщина контура


# ---------- краски и формы ----------
def C(h, a=1.0):
    h = h.lstrip('#')
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), max(0, min(255, int(a * 255))))


def paint(c, a=1.0, w=0.0, blur=0.0, cap='round', blend=None):
    p = skia.Paint(AntiAlias=True, Color=C(c, a))
    if w:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap(skia.Paint.kRound_Cap if cap == 'round' else skia.Paint.kButt_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if blend:
        p.setBlendMode(blend)
    return p


def sm(pts, closed=True):
    """гладкая кривая через точки (Катмулл—Ром)"""
    path = skia.Path()
    n = len(pts)
    path.moveTo(*pts[0])
    for i in (range(n) if closed else range(n - 1)):
        p0 = pts[(i - 1) % n] if closed else pts[max(i - 1, 0)]
        p1 = pts[i]
        p2 = pts[(i + 1) % n] if closed else pts[i + 1]
        p3 = pts[(i + 2) % n] if closed else pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        path.cubicTo(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    if closed:
        path.close()
    return path


def poly(pts, closed=True):
    path = skia.Path()
    path.moveTo(*pts[0])
    for p in pts[1:]:
        path.lineTo(*p)
    if closed:
        path.close()
    return path


def ov(cx, cy, rx, ry, rot=0.0):
    path = skia.Path()
    path.addOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry))
    if rot:
        path.transform(skia.Matrix.RotateDeg(rot, (cx, cy)))
    return path


def rrect(x, y, w, h, r):
    path = skia.Path()
    path.addRRect(skia.RRect.MakeRectXY(skia.Rect(x, y, x + w, y + h), r, r))
    return path


def thick(path, w, cap='round'):
    """линию толщины w — в закрытую форму"""
    p = paint('#000000', w=w, cap=cap)
    d = skia.Path()
    p.getFillPath(path, d)
    return d


def union(*ps):
    out = ps[0]
    for p in ps[1:]:
        out = skia.Op(out, p, skia.PathOp.kUnion_PathOp)
    return out


def moved(path, dx, dy):
    q = skia.Path(path)
    q.offset(dx, dy)
    return q


def fill(cv, path, c, a=1.0, blur=0.0, blend=None):
    cv.drawPath(path, paint(c, a, blur=blur, blend=blend))


def line(cv, path, w, c, a=1.0, cap='round', blur=0.0):
    cv.drawPath(path, paint(c, a, w=w, cap=cap, blur=blur))


def band(cv, path, c, d, a=1.0):
    """полоса у края формы: форма минус она же, сдвинутая на d"""
    cv.save()
    cv.clipPath(path, doAntiAlias=True)
    cv.clipPath(moved(path, d[0], d[1]), skia.ClipOp.kDifference, doAntiAlias=True)
    fill(cv, path, c, a)
    cv.restore()


def piece(cv, path, c, light=(-0.7, -0.7), shade=None, sw=26.0, rim=None, rw=7.0, ow=OW, oc=OUT, line_=True):
    """деталь героя: заливка, тень с дальней от света стороны, кромка света, контур"""
    fill(cv, path, c)
    lx, ly = light
    if shade:
        band(cv, path, shade, (lx * sw, ly * sw))
    if rim:
        band(cv, path, rim, (-lx * rw, -ly * rw))
    if line_ and ow:
        line(cv, path, ow, oc)


def inside(cv, path):
    cv.save()
    cv.clipPath(path, doAntiAlias=True)


def glow(cv, x, y, r, c, a=0.5, blend=skia.BlendMode.kScreen):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((x, y), r, [C(c, a), C(c, a * 0.35), C(c, 0)], [0, 0.45, 1]))
    p.setBlendMode(blend)
    cv.drawCircle(x, y, r, p)


def vgrad(cv, rect, c0, c1, a0=1.0, a1=1.0):
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([(rect[0], rect[1]), (rect[0], rect[3])], [C(c0, a0), C(c1, a1)]))
    cv.drawRect(skia.Rect(*rect), p)


def eye(cv, x, y, rx=13, ry=19, look=(0, 0), lash=0):
    """глаз как в «Эль Сильбоне»: чёрный овал и белый блик"""
    fill(cv, ov(x + look[0], y + look[1], rx, ry), '#120c16')
    fill(cv, ov(x + look[0] + rx * 0.38, y + look[1] - ry * 0.42, rx * 0.34, rx * 0.34), '#ffffff')
    if lash:
        s = 1 if lash > 0 else -1
        line(cv, sm([(x + s * rx * 0.7, y - ry * 0.75), (x + s * rx * 1.25, y - ry * 1.05), (x + s * rx * 1.6, y - ry * 1.05)], False), 5, OUT)
        line(cv, sm([(x + s * rx * 0.95, y - ry * 0.35), (x + s * rx * 1.55, y - ry * 0.5)], False), 4.5, OUT)


def finger(cv, pts, w, c, shade=None, joints=True, tip=None):
    """палец-трубка с суставами (костлявые пальцы монстров)"""
    path = sm(pts, False)
    line(cv, path, w + 2 * OW * 0.8, OUT)
    if joints:
        for p in pts[1:-1]:
            fill(cv, ov(p[0], p[1], w * 0.68 + OW * 0.8, w * 0.68 + OW * 0.8), OUT)
    line(cv, path, w, c)
    if joints:
        for p in pts[1:-1]:
            fill(cv, ov(p[0], p[1], w * 0.68, w * 0.68), c)
    if shade:
        line(cv, moved(path, -w * 0.22, w * 0.1), w * 0.34, shade, 0.9)
    if tip:
        a, b = pts[-2], pts[-1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        t = poly([(b[0] + nx * w * 0.45, b[1] + ny * w * 0.45), (b[0] + ux * w * 1.6, b[1] + uy * w * 1.6), (b[0] - nx * w * 0.45, b[1] - ny * w * 0.45)])
        fill(cv, t, tip)
        line(cv, t, 3, OUT)


def mitt(cv, x, y, s=1.0, rot=0.0, c='#f0c9a8', shade='#d6a688', thumb=1, fingers=3, light=(-0.7, -0.7)):
    """кисть-варежка: ладонь, большой палец, линии пальцев"""
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    cv.scale(s, s)
    palm = sm([(-30, -26), (0, -34), (30, -26), (36, 6), (26, 34), (0, 40), (-26, 34), (-36, 6)])
    th = sm([(thumb * 26, -6), (thumb * 52, -24), (thumb * 60, -6), (thumb * 44, 14)])
    piece(cv, th, c, light, shade, 10, ow=OW / s)
    piece(cv, palm, c, light, shade, 14, ow=OW / s)
    for i in range(fingers - 1):
        fx = -14 + i * 16 if fingers == 3 else -18 + i * 12
        line(cv, sm([(fx, 40), (fx + 1, 22)], False), 4.5 / s, OUT)
    cv.restore()


def palm_open(cv, x, y, s=1.0, rot=0.0, c='#f0c9a8', shade='#d6a688', light=(-0.7, -0.7), thumb=-1):
    """открытая ладонь к зрителю: пальцы отдельными капсулами, большой палец в сторону"""
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    cv.scale(s, s)
    for k, (fx, L) in enumerate(((-24, 46), (-8, 56), (8, 54), (23, 44))):
        f = thick(sm([(fx, -10), (fx + (fx * 0.12), -10 - L)], False), 17)
        piece(cv, f, c, light, shade, 5, ow=OW / s)
    th = thick(sm([(thumb * 26, 14), (thumb * 46, -4), (thumb * 54, -22)], False), 18)
    piece(cv, th, c, light, shade, 5, ow=OW / s)
    palm = sm([(-32, -16), (0, -22), (32, -16), (36, 12), (24, 38), (0, 44), (-24, 38), (-36, 12)])
    piece(cv, palm, c, light, shade, 12, ow=OW / s)
    line(cv, sm([(-14, 8), (0, 18), (14, 10)], False), 4 / s, shade)
    cv.restore()


# ---------- обработка кадра ----------
def finish(img, grain=5.5, vig=0.32, seed=7):
    a = img.astype(np.float32)
    h, w = a.shape[:2]
    rng = np.random.default_rng(seed)
    n = rng.normal(0, grain, (h // 2, w // 2)).astype(np.float32)
    n = np.repeat(np.repeat(n, 2, 0), 2, 1)[:h, :w]
    a[..., :3] += n[..., None]
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w * 0.62)) ** 2 + ((yy - h * 0.46) / (h * 0.62)) ** 2)
    a[..., :3] *= (1 - vig * np.clip(r - 0.55, 0, 1) ** 1.4)[..., None]
    return np.clip(a, 0, 255).astype(np.uint8)


def subs(cv, words, y=1330, size=64, hi='#ff5c7c'):
    """субтитры как в «Эль Сильбоне»: белые, одно слово розовым, тёмная обводка"""
    tf = skia.Typeface.MakeFromFile(FONT)
    font = skia.Font(tf, size)
    widths = [font.measureText(w + ' ') for w, _ in words]
    x = (W - sum(widths) + font.measureText(' ')) / 2
    for (w, h), ww in zip(words, widths):
        blob = skia.TextBlob(w, font)
        o = paint('#0b0f1e', w=12)
        cv.drawTextBlob(blob, x, y, o)
        cv.drawTextBlob(blob, x, y, paint(hi if h else '#ffffff'))
        x += ww


def save(surface, path):
    im = surface.makeImageSnapshot()
    img = im.toarray(colorType=skia.kRGBA_8888_ColorType)
    img = finish(img)
    skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType).save(path, skia.kPNG)


def grass(cv, x, y, n=9, hmin=40, hmax=110, c='#0f1a2e', tip='#2a4266', seed=0, lean=0.0):
    rnd = random.Random(seed)
    for i in range(n):
        bx = x + rnd.uniform(-28, 28)
        hh = rnd.uniform(hmin, hmax)
        ww = rnd.uniform(7, 13)
        tx = bx + rnd.uniform(-22, 22) + lean * hh
        blade = poly([(bx - ww / 2, y), (tx, y - hh), (bx + ww / 2, y)])
        fill(cv, blade, c)
        cv.save()
        cv.clipPath(blade, doAntiAlias=True)
        fill(cv, poly([(bx - 40, y - hh * 0.55), (bx + 40, y - hh * 0.55), (bx + 40, y - hh - 4), (bx - 40, y - hh - 4)]), tip, 0.55)
        cv.restore()


# ---------- Слендермен в ночном лесу ----------
def slender(out):
    s = skia.Surface(W, H)
    cv = s.getCanvas()
    LT = (0.62, -0.78)    # свет луны сверху справа
    vgrad(cv, (0, 0, W, H), '#0a1130', '#1e2d60')
    rnd = random.Random(3)
    for i in range(70):
        fill(cv, ov(rnd.uniform(0, W), rnd.uniform(0, 900), 1.6, 1.6), '#dfe6ff', rnd.uniform(0.25, 0.8))
    glow(cv, 840, 250, 340, '#8aa2ff', 0.32)
    fill(cv, ov(840, 250, 68, 68), '#e9eeff')
    for cx, cy, r in ((818, 232, 13), (862, 270, 9), (848, 222, 6), (826, 280, 7)):
        fill(cv, ov(cx, cy, r, r), '#c5cff0')
    # дальние стволы в дымке
    for i, x in enumerate((40, 150, 270, 410, 520, 700, 790, 930, 1030)):
        w = 18 + (i * 7) % 14
        fill(cv, poly([(x - w / 2, -10), (x + w / 2, -10), (x + w / 2 + 3, 1400), (x - w / 2 - 3, 1400)]), '#2b3f76')
    fill(cv, poly([(0, 980), (W, 940), (W, 1420), (0, 1420)]), '#7f97d6', 0.16, blur=40)
    # средние стволы с сучками
    for i, x in enumerate((95, 330, 760, 990)):
        w = 40 + (i * 11) % 22
        tr = poly([(x - w / 2, -10), (x + w / 2, -10), (x + w / 2 + 6, 1420), (x - w / 2 - 6, 1420)])
        fill(cv, tr, '#1b2a55')
        band(cv, tr, '#2c4380', (-LT[0] * 8, -LT[1] * 8))
        for k in range(3):
            by = 320 + k * 260 + (i * 90) % 140
            sgn = 1 if (i + k) % 2 else -1
            line(cv, sm([(x + sgn * w * 0.4, by), (x + sgn * (w * 0.5 + 60), by - 50), (x + sgn * (w * 0.5 + 95), by - 60)], False), 9, '#1b2a55')
    fill(cv, poly([(0, 1180), (W, 1150), (W, 1460), (0, 1470)]), '#90a6dd', 0.14, blur=30)
    # земля и тропа
    gp = poly([(0, 1390), (W, 1370), (W, H), (0, H)])
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([(0, 1370), (0, H)], [C('#18233f'), C('#0a0f1e')]))
    cv.drawPath(gp, p)
    fill(cv, sm([(470, 1400), (690, 1395), (760, 1500), (720, 1700), (560, 1920), (300, 1920), (420, 1700), (440, 1500)]), '#223057', 0.75)

    # --- Слендермен (детали по порядку: дальняя рука, ноги, шея, пиджак, рубашка, галстук, голова, ближняя рука) ---
    SU, SUs, SUr = '#161925', '#0b0d15', '#3e5290'
    SK, SKs = '#e8eaf2', '#b5bccf'
    def sleeve(pts, w):
        return thick(sm(pts, False), w)
    # дальняя рука (справа на экране)
    rarm = [(694, 596), (722, 700), (740, 846), (734, 980), (727, 1096)]
    piece(cv, sleeve(rarm, 44), SU, LT, SUs, 14, SUr, 6)
    piece(cv, sleeve([(728, 1082), (726, 1104)], 46), '#d6dbe8', LT, '#a9b1c7', 10)
    # ноги
    for leg in (((580, 930), (566, 1060), (560, 1205), (557, 1330), (556, 1445)),
                ((632, 930), (648, 1070), (657, 1210), (653, 1330), (650, 1452))):
        piece(cv, union(thick(sm(list(leg[:3]), False), 54), thick(sm(list(leg[2:]), False), 44)), SU, LT, SUs, 14, SUr, 6)
    for (ax, ay), tx in (((556, 1445), 500), ((650, 1452), 594)):
        shoe = sm([(ax + 20, ay - 18), (ax + 22, ay + 18), (tx, ay + 30), (tx - 14, ay + 22), (ax - 24, ay - 6)])
        piece(cv, shoe, '#0e1018', LT, '#05060a', 8, '#46598f', 4)
    # шея
    piece(cv, sleeve([(586, 500), (596, 540), (603, 572)], 34), '#d9dce8', LT, '#a7aec3', 10)
    # пиджак
    jk = sm([(512, 598), (548, 568), (580, 558), (628, 552), (668, 562), (700, 584), (708, 640), (692, 760),
             (674, 870), (684, 992), (640, 975), (606, 988), (574, 972), (544, 996), (546, 870), (528, 760), (506, 652)])
    piece(cv, jk, SU, LT, SUs, 26, SUr, 7)
    # рубашка и галстук
    sh = sm([(570, 560), (586, 640), (603, 772), (619, 640), (634, 554), (602, 566)])
    piece(cv, sh, '#dfe3ee', LT, '#a8b0c5', 12, ow=5)
    tie = poly([(596, 586), (609, 586), (617, 750), (603, 792), (589, 750)])
    piece(cv, tie, '#0a0b12', ow=4)
    piece(cv, poly([(593, 568), (612, 566), (610, 588), (595, 588)]), '#0a0b12', ow=4)
    for pts in (((572, 562), (581, 640), (594, 712)), ((634, 556), (625, 640), (612, 712))):
        line(cv, sm(list(pts), False), 5, '#05060b')
    # голова: гладкий овал без лица, наклонена к ребёнку
    hd = ov(574, 452, 62, 86, -16)
    piece(cv, hd, SK, LT, SKs, 30, '#ffffff', 6)
    fill(cv, ov(560, 470, 34, 18, -16), '#c9cfdd', 0.35)
    # ближняя рука (слева на экране)
    larm = [(522, 604), (500, 720), (480, 852), (472, 980), (468, 1104)]
    piece(cv, sleeve(larm, 46), SU, LT, SUs, 14, SUr, 6)
    piece(cv, sleeve([(469, 1090), (468, 1112)], 48), '#d6dbe8', LT, '#a9b1c7', 10)
    # кисти: ладонь и длинные пальцы с суставами
    for (wx, wy), side in (((468, 1118), -1), ((727, 1110), 1)):
        palm = sm([(wx - 18, wy), (wx + 18, wy), (wx + 22, wy + 36), (wx, wy + 52), (wx - 22, wy + 36)])
        piece(cv, palm, SK, LT, SKs, 9, ow=6)
        for k in range(4):
            bx = wx - 15 + k * 10
            ang = math.radians(92 + side * (k - 1.5) * 7)
            pts = [(bx, wy + 46)]
            L = (58, 50, 42)
            a = ang
            for seg in L:
                a += side * math.radians(4 + k * 2)
                pts.append((pts[-1][0] + math.cos(a) * seg, pts[-1][1] + math.sin(a) * seg))
            finger(cv, pts, 11, SK, SKs)
        finger(cv, [(wx - side * 20, wy + 24), (wx - side * 40, wy + 60), (wx - side * 46, wy + 98)], 11, SK, SKs)

    # ближние стволы по краям
    for x0, x1, k in ((-20, 110, 1), (975, 1100, -1)):
        tr = poly([(x0, -10), (x1, -10), (x1 + 8 * k, H + 10), (x0 - 8 * k, H + 10)])
        fill(cv, tr, '#0c1430')
        band(cv, tr, '#22356b', (-LT[0] * 10, -LT[1] * 10))
        for yy in range(120, H, 230):
            line(cv, sm([((x0 + x1) / 2 - 18, yy), ((x0 + x1) / 2 - 8, yy + 70), ((x0 + x1) / 2 - 16, yy + 140)], False), 5, '#070b1c')

    # ребёнок со спины с фонариком
    KC, KCs, KCr = '#f2c53d', '#c18f1d', '#ffe7a1'
    piece(cv, sm([(232, 1785), (236, 1838), (276, 1846), (282, 1786)]), '#33262a', ow=6)
    piece(cv, sm([(298, 1786), (300, 1840), (344, 1846), (350, 1788)]), '#33262a', ow=6)
    coat = sm([(250, 1572), (300, 1556), (352, 1574), (372, 1680), (392, 1790), (300, 1806), (206, 1792), (228, 1680)])
    piece(cv, coat, KC, LT, KCs, 24, KCr, 6)
    line(cv, sm([(300, 1600), (302, 1720), (300, 1800)], False), 4, '#a8781a')
    piece(cv, thick(sm([(262, 1590), (226, 1680), (222, 1736)], False), 40), KC, LT, KCs, 12, KCr, 5)
    mitt(cv, 222, 1752, 0.62, 10, '#f0c9a8', '#d6a688')
    piece(cv, thick(sm([(338, 1588), (378, 1606), (408, 1596)], False), 40), KC, LT, KCs, 12, KCr, 5)
    hood = sm([(300, 1428), (348, 1452), (366, 1512), (350, 1570), (300, 1584), (250, 1570), (234, 1512), (254, 1452)])
    piece(cv, hood, KC, LT, KCs, 28, KCr, 7)
    line(cv, sm([(272, 1446), (300, 1500), (330, 1446)], False), 4, '#a8781a', 0.8)
    # фонарик и луч
    fl = poly([(404, 1580), (452, 1562), (458, 1580), (410, 1600)])
    piece(cv, fl, '#8d919c', LT, '#5c606a', 6, ow=5)
    mitt(cv, 414, 1592, 0.55, -20, '#f0c9a8', '#d6a688')
    beam = skia.Paint(AntiAlias=True)
    beam.setShader(skia.GradientShader.MakeLinear([(456, 1572), (760, 1380)], [C('#fff1c2', 0.62), C('#fff1c2', 0.0)]))
    beam.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    beam.setBlendMode(skia.BlendMode.kScreen)
    cv.drawPath(poly([(456, 1566), (760, 1250), (880, 1470), (458, 1586)]), beam)
    glow(cv, 640, 1450, 230, '#ffe9b0', 0.22)
    glow(cv, 458, 1574, 40, '#fff6d8', 0.9)
    # трава спереди, светлячки
    for i, x in enumerate((60, 180, 470, 820, 960, 1040)):
        grass(cv, x, 1925, 12, 60, 170, '#0a1324', '#24406a', seed=i, lean=0.1)
    rnd = random.Random(11)
    for i in range(14):
        x, y = rnd.uniform(120, 980), rnd.uniform(900, 1500)
        glow(cv, x, y, 22, '#ffe58a', 0.8)
        fill(cv, ov(x, y, 3, 3), '#fff7cc')
    subs(cv, [('Он', 0), ('ближе,', 1), ('чем', 0), ('кажется', 0)], y=1395)
    save(s, out)


# ---------- Миша в VIP клуба ----------
def misha(out):
    s = skia.Surface(W, H)
    cv = s.getCanvas()
    LT = (-0.7, -0.72)                       # тёплая лампа слева сверху
    vgrad(cv, (0, 0, W, H), '#2b1236', '#12081a')
    rnd = random.Random(5)
    for i in range(26):
        x, y, r = rnd.uniform(0, W), rnd.uniform(80, 1050), rnd.uniform(18, 58)
        c = rnd.choice(['#ffb347', '#ff4fb3', '#4fd6ff', '#ff8a5c'])
        fill(cv, ov(x, y, r, r), c, rnd.uniform(0.12, 0.3), blur=5, blend=skia.BlendMode.kScreen)
    # неон VOODOO
    tf = skia.Typeface.MakeFromFile(FONT)
    font = skia.Font(tf, 150)
    blob = skia.TextBlob('VOODOO', font)
    tw = font.measureText('VOODOO')
    for w_, a_, b_ in ((26, 0.25, 18), (12, 0.6, 6), (5, 1.0, 0)):
        cv.drawTextBlob(blob, (W - tw) / 2, 330, paint('#ff4fc8', a_, w=w_, blur=b_, blend=skia.BlendMode.kScreen))
    cv.drawTextBlob(blob, (W - tw) / 2, 330, paint('#ffd6f4', 0.9, w=2.5))
    glow(cv, W / 2, 280, 520, '#ff3fb8', 0.16)
    # диван с каретной стяжкой
    sofa = rrect(90, 930, 900, 700, 120)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([(0, 930), (0, 1600)], [C('#5d1a2d'), C('#2a0a14')]))
    cv.drawPath(sofa, p)
    inside(cv, sofa)
    for yy in range(960, 1600, 92):
        for xx in range(110, 1000, 92):
            ox = 46 if (yy // 92) % 2 else 0
            fill(cv, ov(xx + ox, yy, 7, 7), '#1c050c')
            line(cv, poly([(xx + ox - 46, yy - 46), (xx + ox, yy), (xx + ox + 46, yy - 46)], False), 2.5, '#82304a', 0.6)
    cv.restore()
    band(cv, sofa, '#9b3a58', (8, 8), 0.8)
    # --- Миша ---
    SK, SKs, SKr = '#eab48e', '#c98d69', '#ff9bd8'
    SH, SHs, SHr = '#eef0f6', '#c3c8d6', '#ffc2ec'
    # туловище — белая рубашка
    body = sm([(318, 1010), (392, 948), (474, 920), (540, 960), (606, 920), (688, 948), (762, 1010), (776, 1130),
               (754, 1300), (746, 1520), (334, 1520), (326, 1300), (304, 1130)])
    piece(cv, body, SH, LT, SHs, 46, SHr, 8)
    for pts in (((430, 1090), (452, 1210), (444, 1330)), ((652, 1070), (636, 1200), (650, 1330))):
        line(cv, sm(list(pts), False), 4, '#b9bfcf')
    line(cv, sm([(540, 962), (540, 1520)], False), 4, '#a6acbd')
    for yy in (1040, 1140, 1240, 1340):
        piece(cv, ov(552, yy, 8, 8), '#f8f8fb', ow=3.5)
    # шея и цепь
    neck = sm([(484, 860), (596, 860), (606, 925), (540, 968), (474, 925)])
    piece(cv, neck, SK, LT, SKs, 18, ow=6)
    line(cv, sm([(492, 915), (516, 948), (540, 958), (564, 948), (588, 915)], False), 8, '#c48a1c')
    line(cv, sm([(492, 915), (516, 948), (540, 958), (564, 948), (588, 915)], False), 4, '#f6cd5a')
    # воротник
    for pts in (((482, 914), (540, 962), (506, 1000), (448, 946)), ((598, 914), (540, 962), (574, 1000), (632, 946))):
        piece(cv, poly(list(pts)), SH, LT, SHs, 10, ow=6)
    # голова: широкая, лысая, щетина
    ears = ((372, 712), (708, 712))
    for ex, ey in ears:
        e = ov(ex, ey, 27, 40)
        piece(cv, e, SK, LT, SKs, 10, ow=6)
        line(cv, sm([(ex + (6 if ex < 540 else -6), ey - 20), (ex + (-4 if ex < 540 else 4), ey), (ex + (6 if ex < 540 else -6), ey + 18)], False), 4.5, OUT)
    hd = sm([(540, 520), (640, 548), (700, 640), (702, 760), (660, 846), (540, 884), (420, 846), (378, 760), (380, 640), (440, 548)])
    piece(cv, hd, SK, LT, SKs, 34, SKr, 7, line_=False)
    inside(cv, hd)
    fill(cv, sm([(372, 760), (430, 790), (540, 800), (650, 790), (708, 760), (708, 900), (372, 900)]), '#b98466', 0.38)
    rnd = random.Random(9)
    for i in range(170):
        x = rnd.uniform(400, 680)
        y = rnd.uniform(790, 880)
        if (x - 540) ** 2 / 160 ** 2 + (y - 770) ** 2 / 115 ** 2 < 1:
            fill(cv, ov(x, y, 1.6, 1.6), '#6f4a3a', 0.75)
    cv.restore()
    line(cv, hd, OW, OUT)
    fill(cv, ov(482, 588, 52, 22, -18), '#fff4ea', 0.55)
    # брови, глаза, очки
    line(cv, sm([(444, 640), (474, 624), (512, 628)], False), 13, '#2a1712')
    line(cv, sm([(568, 628), (606, 624), (636, 640)], False), 13, '#2a1712')
    eye(cv, 482, 702, 13, 19)
    eye(cv, 598, 702, 13, 19)
    for cx in (482, 598):
        g = rrect(cx - 50, 664, 100, 76, 22)
        fill(cv, g, '#9ed8ff', 0.13)
        inside(cv, g)
        line(cv, poly([(cx - 40, 760), (cx + 10, 650)], False), 14, '#ffffff', 0.28)
        cv.restore()
        line(cv, g, 7, '#1a1214')
    line(cv, sm([(532, 692), (540, 686), (548, 692)], False), 7, '#1a1214')
    line(cv, poly([(432, 690), (390, 682)], False), 6, '#1a1214')
    line(cv, poly([(648, 690), (690, 682)], False), 6, '#1a1214')
    # нос-галочка, улыбка, румянец
    line(cv, sm([(552, 728), (530, 760), (552, 772)], False), 7, OUT)
    fill(cv, ov(448, 786, 32, 15), '#ff8f8f', 0.28)
    fill(cv, ov(632, 786, 32, 15), '#ff8f8f', 0.28)
    mth = sm([(468, 800), (540, 808), (612, 800), (590, 846), (540, 862), (490, 846)])
    fill(cv, mth, '#3c1418')
    inside(cv, mth)
    fill(cv, poly([(450, 790), (630, 790), (630, 822), (450, 822)]), '#ffffff')
    fill(cv, ov(540, 868, 46, 24), '#d9505d')
    cv.restore()
    line(cv, mth, 6.5, OUT)
    # руки: левая со стаканом виски, правая открытой ладонью (рукава закатаны до локтя)
    piece(cv, thick(sm([(334, 1016), (300, 1110), (282, 1214)], False), 84), SH, LT, SHs, 22, SHr, 6)
    piece(cv, thick(sm([(286, 1220), (350, 1196), (418, 1158)], False), 60), SK, LT, SKs, 14, SKr, 5)
    piece(cv, thick(sm([(282, 1212), (292, 1222)], False), 88), SH, LT, SHs, 12, ow=6)
    # стакан
    gx, gy = 452, 1100
    glass = poly([(gx - 52, gy - 70), (gx + 52, gy - 70), (gx + 44, gy + 56), (gx - 44, gy + 56)])
    liquid = poly([(gx - 48, gy - 12), (gx + 48, gy - 12), (gx + 44, gy + 56), (gx - 44, gy + 56)])
    fill(cv, glass, '#cfeaff', 0.2)
    pl = skia.Paint(AntiAlias=True)
    pl.setShader(skia.GradientShader.MakeLinear([(0, gy - 12), (0, gy + 56)], [C('#f2a541', 0.92), C('#a8571b', 0.95)]))
    cv.drawPath(liquid, pl)
    for ix, iy in ((gx - 16, gy - 22), (gx + 18, gy - 30)):
        piece(cv, rrect(ix - 17, iy - 15, 34, 30, 7), '#f4fbff', ow=0)
    line(cv, poly([(gx - 30, gy - 60), (gx - 24, gy + 46)], False), 7, '#ffffff', 0.5)
    line(cv, glass, 6, OUT)
    mitt(cv, gx - 40, gy + 26, 0.95, -12, SK, SKs, thumb=1)
    # правая рука: локоть в сторону, ладонь к зрителю
    piece(cv, thick(sm([(746, 1016), (790, 1110), (818, 1206)], False), 84), SH, LT, SHs, 22, SHr, 6)
    piece(cv, thick(sm([(818, 1210), (836, 1130), (842, 1052)], False), 60), SK, LT, SKs, 14, SKr, 5)
    piece(cv, thick(sm([(816, 1200), (820, 1214)], False), 88), SH, LT, SHs, 12, ow=6)
    piece(cv, rrect(812, 1068, 60, 22, 8), '#d4a13a', ow=5)
    palm_open(cv, 846, 1010, 1.05, 10, SK, SKs, LT, thumb=-1)
    # стол с бутылкой спереди
    tb = poly([(0, 1470), (W, 1440), (W, H), (0, H)])
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([(0, 1440), (0, H)], [C('#2c1424'), C('#0d0610')]))
    cv.drawPath(tb, p)
    line(cv, poly([(0, 1470), (W, 1440)], False), 4, '#ff7ccc', 0.5)
    bt = sm([(150, 1180), (178, 1180), (182, 1270), (226, 1320), (232, 1600), (96, 1600), (100, 1320), (146, 1270)])
    piece(cv, bt, '#2a5a3a', (-0.7, -0.7), '#123020', 18, '#7fd6a0', 5)
    piece(cv, rrect(112, 1400, 108, 110, 10), '#efe3c6', ow=5)
    fill(cv, rrect(112, 1400, 108, 110, 10), '#c9a45a', 0.0)
    subs(cv, [('Миша', 0), ('Вуду', 1)], y=1700)
    save(s, out)


# ---------- Юля у витрины с мехами ----------
def yulia(out):
    s = skia.Surface(W, H)
    cv = s.getCanvas()
    LT = (-0.82, -0.4)                       # тёплая витрина слева
    vgrad(cv, (0, 0, W, H), '#18213a', '#0d1222')
    # витрина
    win = rrect(40, 520, 560, 800, 14)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([(0, 520), (0, 1320)], [C('#ffe2ad'), C('#f3b867')]))
    cv.drawPath(win, p)
    inside(cv, win)
    for i, (mx, c, cs) in enumerate(((150, '#e9e1d4', '#c4b8a4'), (320, '#9a6a4a', '#734b31'), (490, '#d2bf9a', '#a8946f'))):
        fill(cv, ov(mx, 640, 36, 42), '#c9b08a')
        coat = sm([(mx - 70, 700), (mx + 70, 700), (mx + 96, 1000), (mx + 110, 1290), (mx - 110, 1290), (mx - 96, 1000)])
        fill(cv, coat, c)
        band(cv, coat, cs, (-LT[0] * 18, -LT[1] * 18))
        rnd = random.Random(i)
        for k in range(40):
            yy = 720 + k * 14
            for sx in (-1, 1):
                xx = mx + sx * (70 + (yy - 700) * 0.14)
                fill(cv, ov(xx + rnd.uniform(-6, 6), yy, 13, 9), c)
        piece(cv, rrect(mx - 26, 1010, 52, 34, 5), '#ffffff', ow=3)
    cv.restore()
    line(cv, win, 16, '#2a2230')
    tf = skia.Typeface.MakeFromFile(FONT)
    font = skia.Font(tf, 96)
    tw = font.measureText('МЕХА')
    blob = skia.TextBlob('МЕХА', font)
    glow(cv, 320, 440, 240, '#ffd27a', 0.25)
    cv.drawTextBlob(blob, 320 - tw / 2, 480, paint('#ffd27a', 0.5, w=14, blur=8, blend=skia.BlendMode.kScreen))
    cv.drawTextBlob(blob, 320 - tw / 2, 480, paint('#ffe7b4'))
    # фонарь справа
    line(cv, poly([(1000, 300), (1000, 1420)], False), 16, '#0b0f1c')
    glow(cv, 960, 330, 260, '#a9c4ff', 0.35)
    fill(cv, rrect(920, 300, 90, 40, 10), '#dfe8ff')
    # мокрый тротуар с отражением витрины
    gp = poly([(0, 1380), (W, 1360), (W, H), (0, H)])
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([(0, 1360), (0, H)], [C('#1c2338'), C('#0a0e1a')]))
    cv.drawPath(gp, p)
    rnd = random.Random(4)
    for i in range(26):
        x = rnd.uniform(60, 600)
        line(cv, poly([(x, 1420), (x + rnd.uniform(-6, 6), 1420 + rnd.uniform(120, 380))], False), rnd.uniform(6, 16), '#ffc978', rnd.uniform(0.08, 0.25), blur=6)
    # --- Юля ---
    SK, SKs, SKr = '#f2caa8', '#d6a383', '#cfe0ff'
    PK, PKs, PKr = '#6d7442', '#4c522c', '#b8c7ff'
    FUR, FURs = '#ddcaa4', '#b19c77'
    HR, HRs = '#3a2218', '#20120c'
    # волосы сзади
    hb = sm([(540, 600), (660, 556), (790, 610), (816, 760), (812, 960), (780, 1010), (540, 1010), (508, 960), (504, 760)])
    piece(cv, hb, HR, LT, HRs, 26, ow=7)
    # ноги и кеды
    for x0, x1 in ((598, 590), (712, 724)):
        piece(cv, thick(sm([(x0, 1360), (x0 + (x1 - x0) * 0.5, 1470), (x1, 1585)], False), 70), '#2e3d61', LT, '#1d2843', 18, '#7b93d6', 5)
    for x1, d in ((590, -1), (724, 1)):
        sn = sm([(x1 - 40, 1576), (x1 + 40, 1576), (x1 + 44 + d * 16, 1610), (x1 + d * 10, 1626), (x1 - 46 + d * 14, 1612)])
        piece(cv, sn, '#e9ebf2', LT, '#b6bccb', 10, ow=6)
        line(cv, poly([(x1 - 44 + d * 12, 1614), (x1 + 44 + d * 14, 1614)], False), 6, '#3a3c48')
    # парка
    pk = sm([(560, 905), (660, 880), (760, 905), (806, 1060), (840, 1260), (850, 1392), (660, 1410), (470, 1392), (480, 1260), (514, 1060)])
    piece(cv, pk, PK, LT, PKs, 40, PKr, 7)
    line(cv, sm([(660, 958), (664, 1180), (662, 1404)], False), 5, '#3b4022')
    for x in (560, 712):
        piece(cv, rrect(x, 1200, 100, 66, 10), PK, LT, PKs, 10, ow=5)
        line(cv, poly([(x + 8, 1214), (x + 92, 1214)], False), 4, '#3b4022')
    for x in (636, 688):
        line(cv, sm([(x, 958), (x - 4, 1030), (x, 1072)], False), 4.5, '#e9e2cf')
    # тёмная кофта в вороте и меховой капюшон
    piece(cv, sm([(616, 880), (704, 880), (700, 960), (660, 984), (620, 960)]), '#2a2a32', ow=5)
    fur = []
    for k in range(26):
        a = math.radians(200 + k * (140 / 25))
        r = 118 + (10 if k % 2 else 0)
        fur.append((660 + math.cos(a) * r * 1.25, 925 + math.sin(a) * r * 0.55))
    for k in range(26):
        a = math.radians(-20 + k * (40 / 25))
        fur.append((660 + math.cos(a) * 150, 925 + math.sin(a) * 60))
    fu = sm(fur[:26] + [(500, 975), (560, 1000), (660, 992), (760, 1000), (820, 975)][::-1][::-1])
    piece(cv, sm([(520, 930), (560, 880), (620, 858), (700, 858), (760, 880), (800, 930), (770, 986), (700, 1000), (660, 970), (620, 1000), (550, 986)]), FUR, LT, FURs, 18, ow=7)
    rnd = random.Random(2)
    for k in range(30):
        x = rnd.uniform(530, 790)
        line(cv, sm([(x, 900 + rnd.uniform(0, 60)), (x + rnd.uniform(-10, 10), 918 + rnd.uniform(0, 60))], False), 3, '#a8916b', 0.7)
    # шея и голова
    piece(cv, sm([(626, 830), (694, 830), (696, 880), (660, 896), (624, 880)]), SK, LT, SKs, 12, ow=6)
    hd = sm([(660, 560), (760, 588), (794, 690), (770, 800), (716, 852), (660, 868), (604, 852), (550, 800), (526, 690), (560, 588)])
    piece(cv, hd, SK, LT, SKs, 30, SKr, 6)
    # лицо: решительное
    line(cv, sm([(574, 660), (604, 664), (632, 678)], False), 9, '#2a1610')
    line(cv, sm([(688, 678), (716, 664), (746, 660)], False), 9, '#2a1610')
    eye(cv, 612, 712, 12, 18, lash=-1)
    eye(cv, 708, 712, 12, 18, lash=1)
    line(cv, sm([(668, 736), (650, 764), (668, 774)], False), 6, OUT)
    fill(cv, ov(588, 778, 28, 13), '#ff8c8c', 0.4)
    fill(cv, ov(732, 778, 28, 13), '#ff8c8c', 0.4)
    line(cv, sm([(632, 806), (660, 800), (688, 806)], False), 6.5, OUT)
    # чёлка и пряди по бокам, пробор посередине
    lft = sm([(660, 566), (604, 576), (556, 616), (530, 700), (532, 820), (548, 930), (566, 960), (574, 860), (566, 740), (584, 650), (626, 600)])
    rgt = sm([(660, 566), (716, 576), (764, 616), (790, 700), (788, 820), (772, 930), (754, 960), (746, 860), (754, 740), (736, 650), (694, 600)])
    for pth in (lft, rgt):
        piece(cv, pth, HR, LT, HRs, 16, '#6a4532', 5)
    for pts in (((640, 586), (596, 630), (574, 720), (566, 830)), ((680, 586), (724, 630), (746, 720), (754, 830)), ((612, 590), (560, 660), (548, 800))):
        line(cv, sm(list(pts), False), 4, '#1a0c08', 0.85)
    line(cv, sm([(646, 590), (612, 612), (594, 660)], False), 5, '#7a5240', 0.8)
    # руки с ведром краски
    piece(cv, thick(sm([(548, 960), (520, 1080), (560, 1200), (610, 1250)], False), 74), PK, LT, PKs, 18, PKr, 6)
    piece(cv, thick(sm([(772, 960), (800, 1080), (760, 1200), (712, 1252)], False), 74), PK, LT, PKs, 18, PKr, 6)
    bx, by = 660, 1330
    bucket = poly([(bx - 96, by - 60), (bx + 96, by - 60), (bx + 76, by + 92), (bx - 76, by + 92)])
    piece(cv, bucket, '#9aa4b1', LT, '#6c7482', 24, '#e4ecff', 5)
    for yy in (by - 20, by + 40):
        line(cv, poly([(bx - 90 + (yy - by + 60) * 0.13, yy), (bx + 90 - (yy - by + 60) * 0.13, yy)], False), 4, '#5d6573')
    top = ov(bx, by - 60, 96, 20)
    piece(cv, top, '#c9202c', ow=5)
    fill(cv, ov(bx - 26, by - 64, 34, 7), '#ff6a6a', 0.7)
    drip = sm([(bx + 30, by - 50), (bx + 44, by - 46), (bx + 46, by + 8), (bx + 38, by + 22), (bx + 30, by + 8)])
    piece(cv, drip, '#c9202c', ow=4)
    line(cv, sm([(bx - 92, by - 62), (bx - 60, by - 170), (bx, by - 190), (bx + 60, by - 170), (bx + 92, by - 62)], False), 7, '#3a3f4a')
    mitt(cv, 614, 1248, 0.95, -18, SK, SKs, thumb=1)
    mitt(cv, 708, 1250, 0.95, 18, SK, SKs, thumb=-1)
    # снег
    rnd = random.Random(8)
    for i in range(110):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, 1700), rnd.uniform(2, 5.5)
        fill(cv, ov(x, y, r, r), '#ffffff', rnd.uniform(0.35, 0.85), blur=r * 0.4)
    subs(cv, [('Слабый.', 0), ('Жадный.', 1), ('Высокомерный.', 0)], y=1760, size=50)
    save(s, out)


if __name__ == '__main__':
    od = sys.argv[1]
    os.makedirs(od, exist_ok=True)
    what = sys.argv[2] if len(sys.argv) > 2 else 'all'
    for name, fn in (('slender', slender), ('misha', misha), ('yulia', yulia)):
        if what in (name, 'all'):
            fn(os.path.join(od, name + '.png'))
            print('ok', name)
