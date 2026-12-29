"""Вадим со спины, в полный рост: мокрый пиджак, светлые волосы, руки в 3D — раскинуты «куда?!», потом хватается за голову.
Мерка как в beg10: U = 1,03 см, подбородок — ноль рисунка, y вниз; x — вправо по экрану, y — от зрителя."""
import math
import numpy as np
import skia
import ploskiy  # noqa: подключает папку с рисунком людей
import kist10
from beg10 import Zerk, Noga10, napr, smes, U, TAZ, BED, GOL, LU, LF, podnyata, proyma, _S
from kist import un
from kostyum10 import MK
from risunok import Pero, argb, cl, mix, mixc, path
from ruki10 import TKAN, Ruka10

W_ = MK["vadim"]["w"]
KOJA = ("f0b48c", "d08a68", "9c5c50")
VOL = ("f2cc84", "d8a452", "a87436", "6c4426")


def P_(col, a=1.0, w=0.0, blur=0.0, sh=None):
    p = skia.Paint(AntiAlias=True, Color=argb(col, a))
    if sh is not None:
        p.setShader(sh), p.setAlphaf(a)
    if w:
        p.setStyle(skia.Paint.kStroke_Style), p.setStrokeWidth(w), p.setStrokeCap(skia.Paint.kRound_Cap), p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def grad(x0, y0, x1, y1, cs, ps=None):
    return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [argb(c) if isinstance(c, str) else c for c in cs], ps)


def cub(*z):
    p = skia.Path()
    p.moveTo(*z[0])
    for q in z[1:]:
        p.cubicTo(*q) if len(q) == 6 else p.quadTo(*q) if len(q) == 4 else p.lineTo(*q)
    return p


def golova(c, rim, warm, kiv=0.0, t=0.0):
    """Затылок: мокрые светлые волосы, уши, шея с воротом."""
    c.save(), c.translate(0, -2), c.rotate(kiv), c.translate(0, 2)
    # шея
    n = cub((-6.2, 6), (-5.6, 1, -5.4, -4, -6.0, -9), (6.0, -9), (5.4, -4, 5.6, 1, 6.2, 6))
    n.close()
    c.drawPath(n, P_("ffffff", sh=grad(-6.4, 0, 6.4, 0, [KOJA[0], KOJA[1], KOJA[2]], [0, 0.55, 1])))
    c.drawPath(cub((-6, -5), (-2, -2, 2, -2, 6, -5), (6, -9), (-6, -9)), P_("5c3438", 0.45, blur=0.9))
    for s in (-1, 1):  # уши
        e = cub((s * 7.8, -15.4), (s * 10.6, -17.6, s * 11.2, -13.0, s * 9.8, -10.4), (s * 9.0, -8.6, s * 8.0, -8.8, s * 7.7, -10.2))
        e.close()
        c.drawPath(e, P_(KOJA[0] if s < 0 else KOJA[1])), c.drawPath(e, P_(KOJA[2], 0.8, 0.22))
        c.drawPath(cub((s * 8.4, -14.4), (s * 10.0, -15.4, s * 10.1, -12.6, s * 8.9, -11.0)), P_(KOJA[2], 0.75, 0.30))
    h = cub((-5.6, -2.2), (-7.4, -5.6, -9.2, -10.0, -9.3, -15.0), (-9.6, -21.8, -6.6, -25.6, -3.0, -26.4), (-1.6, -27.8, 0.6, -27.0, 1.6, -27.6), (6.0, -27.2, 9.8, -21.8, 9.3, -15.0), (9.2, -10.0, 7.4, -5.6, 5.6, -2.2),
            (4.6, -1.0, 3.8, -2.6, 2.9, -1.4), (2.0, -0.4, 1.2, -2.2, 0.3, -1.0), (-0.9, 0.0, -1.6, -2.0, -2.6, -1.2), (-3.8, -0.4, -4.6, -2.6, -5.6, -2.2))
    h.close()
    c.drawPath(h, P_("ffffff", sh=grad(-9, -20, 9, -8, VOL[:3], [0, 0.45, 1])))
    c.save(), c.clipPath(h, skia.ClipOp.kIntersect, True)
    c.drawPath(cub((-9, -2), (-4, -6.5, 4, -6.5, 9, -2), (9, 2), (-9, 2)), P_(VOL[3], 0.60, blur=1.6))
    r = np.random.default_rng(4)
    for i in range(34):  # пряди от макушки вниз
        a = -1.25 + 2.5 * (i + 0.5) / 34 + r.normal(0, 0.03)
        x0, y0 = 1.4 + 1.6 * math.sin(a), -23.4 + 0.9 * abs(a)
        x1, y1 = 9.2 * math.sin(a * 0.92), -2.0 - 10.5 * (1 - math.cos(a * 0.9))
        col = VOL[2] if i % 3 else ("fff0c0" if a < 0.2 else VOL[0])
        c.drawPath(cub((x0, y0), (mix(x0, x1, 0.45) + 2.4 * math.sin(a), y0 + 3.4, x1 * 1.06, mix(y0, y1, 0.62), x1, y1 + r.uniform(-1, 1))), P_(col, 0.75 if i % 3 else 0.55, 0.26 if i % 3 else 0.40))
    c.drawPath(cub((1.4, -23.6), (3.2, -24.6, 4.0, -22.4, 2.2, -21.8)), P_(VOL[2], 0.8, 0.3))  # макушка-завиток
    c.restore()
    for dx, col, a in ((0.55, warm, 0.8), (-0.55, rim, 0.9)):
        z = skia.Path(h)
        z.offset(dx, 0.15)
        c.save(), c.clipPath(h, skia.ClipOp.kIntersect, True), c.clipPath(z, skia.ClipOp.kDifference, True), c.drawPaint(P_(col, a)), c.restore()
    c.drawPath(h, P_("2c1a20", 0.7, 0.20))
    c.restore()


def pidjak(c, sc, rim, warm, dysh=0.0, ty=75.0):
    """Спинка пиджака: шов, шлица, ворот, складки между лопаток, вода на плечах."""
    q = TKAN["vadim"]
    w = W_
    b = cub((-6.0, 1.6), (-9.5, 4.6, -15.0, 5.2, -18.6 * w, 7.0), (-20.8 * w, 8.2, -20.6 * w, 12.5, -19.6 * w, 17.5), (-18.6 * w, 25, -16.6 * w, 34, -16.0 * w, 43 + dysh), (-16.2 * w, 54, -17.8 * w, 64, -18.4 * w, ty),
            (-9, ty + 2.2, 9, ty + 2.2, 18.4 * w, ty), (17.8 * w, 64, 16.2 * w, 54, 16.0 * w, 43 + dysh), (16.6 * w, 34, 18.6 * w, 25, 19.6 * w, 17.5), (20.6 * w, 12.5, 20.8 * w, 8.2, 18.6 * w, 7.0), (15.0, 5.2, 9.5, 4.6, 6.0, 1.6))
    b.close()
    c.drawPath(b, P_("ffffff", sh=grad(-20, 20, 20, 34, [q["hi"], q["base"], q["mid"], q["shade"], q["deep"]], [0, 0.22, 0.50, 0.80, 1])))
    c.save(), c.clipPath(b, skia.ClipOp.kIntersect, True)
    c.drawPath(cub((-3, 14), (-6, 24, -5, 36, -1.0, 44), (3, 36, 4, 24, 2, 14)), P_(q["deep"], 0.32, blur=2.6))  # ложбина спины
    c.drawPath(cub((-17, 40), (-8, 47, 8, 47, 17, 40), (17, 46), (8, 52, -8, 52, -17, 46)), P_(q["deep"], 0.34, blur=1.6))  # талия
    for z in (((-17.5, 14.5), (-11, 18.5, -7, 18.5, -3.0, 16.6)), ((17.5, 14.5), (11, 19.0, 7, 19.4, 3.0, 17.0)), ((-18.2, 19), (-13, 25, -10, 27, -6.0, 27.5)), ((18.2, 19), (13, 25.5, 10, 28, 6.0, 28.5)), ((-15.4, 43), (-11, 40, -8, 39.4, -5.0, 40.4)), ((15.4, 43), (11, 39.6, 8, 39, 5.0, 40))):
        c.drawPath(cub(*z), P_(q["deep"], 0.55, 0.85, 0.35)), c.drawPath(cub(*[tuple(np.array(k) + np.tile([0, -0.8], len(k) // 2)) for k in z]), P_(q["edge"], 0.30, 0.34, 0.12))
    c.drawPath(cub((0, 4), (0.5, 20, -0.3, 36, 0.1, 53)), P_(q["deep"], 0.9, 0.26)), c.drawPath(cub((0.4, 4), (0.9, 20, 0.1, 36, 0.5, 53)), P_(q["edge"], 0.28, 0.16))
    v = cub((-0.2, 52.5), (0.9, 60, 1.5, 68, 1.9, ty + 3), (-1.0, ty + 3), (-0.9, 66, -0.6, 58, -0.2, 52.5))
    v.close()
    c.drawPath(v, P_(q["deep"])), c.drawPath(cub((-0.2, 52.5), (-0.6, 58, -0.9, 66, -1.0, ty + 3)), P_(q["edge"], 0.5, 0.2))
    r = np.random.default_rng(9)
    for i in range(70):  # мокрые плечи
        x = r.uniform(-19, 19)
        y = 6.6 + 0.02 * x * x + r.exponential(4.0)
        c.drawCircle(x, y, r.uniform(0.10, 0.26), P_("eaf4ff", r.uniform(0.35, 0.9)))
    c.drawPath(cub((-19.0 * w, 8.6), (-14, 5.8, -9, 5.4, -6.4, 3.0)), P_("dcecff", 0.55, 0.9, 0.35)), c.drawPath(cub((19.0 * w, 8.6), (14, 5.8, 9, 5.4, 6.4, 3.0)), P_(rim, 0.55, 0.9, 0.35))
    c.restore()
    for dx, col, a in ((0.55, warm, 0.55), (-0.6, rim, 0.85)):
        z = skia.Path(b)
        z.offset(dx, 0.1)
        c.save(), c.clipPath(b, skia.ClipOp.kIntersect, True), c.clipPath(z, skia.ClipOp.kDifference, True), c.drawPaint(P_(col, a)), c.restore()
    c.drawPath(b, P_("0a1222", 0.65, 0.22))
    c.save(), c.translate(0, -2.4)
    s = cub((-6.8, 1.0), (-3, 3.0, 3, 3.0, 6.8, 1.0), (6.6, 4.2), (3, 6.4, -3, 6.4, -6.6, 4.2))
    s.close()
    c.drawPath(s, P_("ffffff", sh=grad(-7, 0, 7, 0, [q["sh"][0], q["sh"][1], q["sh"][2]])))  # рубашка
    k = cub((-7.6, 2.4), (-3.4, 5.0, 3.4, 5.0, 7.6, 2.4), (9.0, 6.6), (4.4, 11.0, -4.4, 11.0, -9.0, 6.6))
    k.close()
    c.drawPath(k, P_("ffffff", sh=grad(-8, 0, 8, 0, [q["hi"], q["base"], q["shade"]]))), c.drawPath(k, P_(q["deep"], 0.8, 0.24)), c.drawPath(cub((-7.0, 3.4), (-3.2, 5.8, 3.2, 5.8, 7.0, 3.4)), P_(q["edge"], 0.5, 0.22)), c.restore()


class Spina:
    """op 0…1 — руки: 0 раскинуты, 1 за голову. beg 0…1 — стоит или бежит прочь, shag — фаза бега; naklon — градусы."""

    def __init__(s, v, op=0.0, drozh=0.0, naklon=0.0, dysh=0.0, shag=0.0, beg=0.0, rim="8fb4ff", warm="ffcc8c", kiv=0.0, mah=0.0, vz=0.0):
        s.v, s.rim, s.warm, s.dysh, s.kiv = v, rim, warm, dysh, kiv
        b = 1.0 - beg
        sw = math.sin(2 * math.pi * (shag - 0.62)) * beg
        J = []
        for i, sd in enumerate((-1, 1)):
            bd, kl, ns = _S((shag + 0.5 * i) % 1.0) * beg + np.array([(4.0, 6.0, 0.0), (-5.0, 3.0, 0.0)][i]) * b
            m_ = np.array([1, -1, 1.0])  # вперёд — от зрителя
            H = np.array([sd * 0.092, 0, 0])
            K_ = H + napr(sd, bd, mix(1.0, 5.0, b)) * m_ * BED
            g = napr(sd, bd - kl, mix(-5.0, 3.0, b)) * m_
            A = K_ + g * GOL
            e = math.radians(ns)
            f = un(np.array([sd * mix(0.10, 0.42, b), math.cos(e), -math.sin(e)]))
            niz = min((A + g * 0.03 + f * t)[2] - h for t, h in ((-0.05, 0.030), (0.13, 0.042), (0.19, 0.020)))
            J.append([H, K_, A, f, niz, sd])
        q2 = (shag * 2 - 0.68) % 1.0
        hop = 0.045 * beg * max(0.0, math.sin(2 * math.pi * q2 / 0.64)) if q2 < 0.32 else 0.0
        z = -min(j[4] for j in J) + hop
        for j in J:
            for i in (0, 1, 2):
                j[i] = j[i] + [0, 0, z]
        d = -v.E[1]
        sc = s.sc = v.ppm * U * d / (d - 0.06)
        tl = math.radians(naklon - 3.4 * sw)
        px = v.xy([-math.sin(tl) * TAZ * U, -0.06, z + TAZ * U * math.cos(tl) * 0.978 - 0.010 * dysh])
        s.M = skia.Matrix()
        s.M.setTranslate(float(px[0]), float(px[1])), s.M.preRotate(math.degrees(tl)), s.M.preScale(sc, sc)
        pd = lambda sd: (lambda q: v.mir(q.x(), q.y(), 0.0))(s.M.mapXY(sd * 7.6, 58.0))
        s.nogi = [Noga10(v, j[5], pd(j[5]), j[0], j[1], j[2], j[3], sc, rim=rim, dark=0.10 if j[5] > 0 else 0.0) for j in J]
        tlr = 0.92 * U / 0.0092
        r = tuple(x * tlr for x in (0.060, 0.0525, 0.0425))
        ru = r[0] / U
        s.ruki, s.shov = [], []
        for sd in (1, -1):
            x, y = sd * (19.4 * W_ + 0.9 - ru), 6.9 + ru
            S2 = s.M.mapXY(x, y)
            S3 = v.mir(S2.x(), S2.y(), -0.05)
            dr = drozh * sd
            u1, f1 = un([sd * 0.93, 0.22, 0.10 + 0.10 * dr]), un([sd * 0.62, 0.34, 0.66 + 0.16 * dr])
            u2, f2 = un([sd * 0.86, -0.12, 0.50 + 0.03 * dr]), un([-sd * 0.70, 0.16, 0.60])
            u, f = smes(u1, u2, op), smes(f1, f2, op, (sd * 0.35, 0.05, 1.0))
            E3 = S3 + u * LU
            W3 = E3 + f * LF
            fi = smes([sd * 0.45, 0.25, 0.92], [-sd * 0.90, 0.05, 0.34], op, (sd * 0.1, 0.1, 1))
            ba = smes([0, -1.0, 0.18], [0.10 * sd, -1.0, 0.20], op)
            ps = [("open1", 1 - op), ("relax", op)]
            if beg > 0:  # руки ходят вразрез с ногами
                m_ = np.array([1, -1, 1.0])
                th = 32 * sw * sd - 10
                ub, fb = napr(sd, th, 14) * m_, napr(sd, th + 98, -16) * m_
                u, f = smes(u, ub, beg, (sd * 0.7, 0.1, -0.2)), smes(f, fb, beg, (sd * 0.6, 0.5, 0.3))
                fi, ba = smes(fi, fb, beg, (sd * 0.5, 0.5, 0.4)), smes(ba, [0.80 * sd, 0.1, 0.55], beg, (0.4 * sd, -0.6, 0.3))
                ps = [("open1", (1 - op) * (1 - beg)), ("relax", op * (1 - beg)), ("kulak", beg)]
            if mah > 0 and sd > 0:  # машет одной рукой над головой, vz — фаза взмаха
                c_ = math.sin(2 * math.pi * vz)
                u, f = smes(u, [sd * 0.62, 0.10, 0.62], mah, (sd, 0.35, 0.0)), smes(f, [sd * (0.10 + 0.42 * c_), 0.16, 0.96], mah, (sd * 0.9, 0.5, 0.4))
                fi, ba = smes(fi, [sd * (0.05 + 0.62 * c_), 0.10, 0.95], mah, (sd * 0.9, 0.5, 0.4)), smes(ba, [0.0, -1.0, 0.12], mah, (sd * 0.8, -0.4, 0.4))
                ps = [(a, b_ * (1 - mah)) for a, b_ in ps] + [("open2", mah)]
            E3 = S3 + u * LU
            W3 = E3 + f * LF
            R = Ruka10(v, "vadim", S3, E3, W3, ps, fi, ba, left=sd < 0, k=1.0, kist_=0.93 * U / 0.0092, r=r, dark=0.34 if sd > 0 else 0.0, sc=sc, rim=rim, warm=warm)
            s.ruki.append(R), s.shov.append(proyma(s.M, sc, x, y, ru, sd, "vadim")[:2] if u[2] < -0.35 else podnyata(s.M, sc, x, y, ru, sd, u))

    def draw(s, c):
        q = TKAN["vadim"]
        c.saveLayer(None, None)
        for g in sorted(s.nogi, key=lambda g: -g.dep):
            g.draw(c)
        c.save(), c.concat(s.M)
        z = cub((-13.0, 62), (13.0, 62), (13.4, 76), (5, 80.6, -5, 80.6, -13.4, 76))
        z.close()
        c.drawPath(z, P_("ffffff", sh=grad(-13, 0, 13, 0, [q["mid"], q["shade"], q["deep"]])))
        c.drawPath(cub((-20, 72), (20, 72), (20, 79), (6, 83, -6, 83, -20, 79)), P_(q["deep"], 0.7, blur=1.4))
        c.restore(), c.restore()
        c.save(), c.concat(s.M)
        pidjak(c, s.sc, s.rim, s.warm, s.dysh)
        golova(c, s.rim, s.warm, s.kiv)
        c.restore()
        for R, (rez, nit) in zip(s.ruki, s.shov):
            R.draw(c, rez, nit)


_F = {}


def postavit(c, v, p, fig, key, rost=1.65, ten=0.5, otr=0.30, temno=0.0):
    """Поставить рисунок в мир: v — камера кадра, p — точка земли, fig(ppm, w, h) → рисующая функция(c), низ ног в h/2 + 1,15 м.
    Картинка рисуется один раз на key; под ногами тень и отражение в мокрой дороге."""
    import go, mixkit as MX

    kk = c.getTotalMatrix().getScaleX()
    view = go.View(*v[:3], int(round(1080 * kk)), int(round(1920 * kk)), v[3])
    X_, Y_, Z_ = MX.p2(view, kk, np.array([[p[0], p[1], 0.0], [p[0], p[1], rost]]))
    if min(Z_) < 0.3:
        return
    A, B = np.array([X_[0], Y_[0]], "f8"), np.array([X_[1], Y_[1]], "f8")
    m = float(np.linalg.norm(B - A) / rost)
    if key not in _F:
        while len(_F) > 6:
            _F.pop(next(iter(_F)))
        ppm = max(60.0, min(1400.0, m * kk))
        w, h = int(2.6 * ppm), int(2.9 * ppm)
        a = np.zeros((h, w, 4), "u1")
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
        k = sf.getCanvas()
        fig(ppm, w, h)(k)
        if temno:  # ночь: сверху чуть, к ногам темнее
            y0, y1 = h / 2 - 0.85 * ppm, h / 2 + 1.15 * ppm
            k.drawRect(skia.Rect.MakeWH(w, h), skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [argb("16245c", 0.25 * temno), argb("080c30", temno)])))
        sf.flushAndSubmit()
        _F[key] = skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), w / 2, h / 2 + 1.15 * ppm, ppm
    im, ox, oy, ppm = _F[key]
    c.save()
    c.translate(*map(float, A)), c.rotate(math.degrees(math.atan2(B[0] - A[0], A[1] - B[1])))
    k = m / ppm
    if otr:
        c.save(), c.scale(k, -k)
        c.drawImage(im, -ox, -oy, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=otr, ImageFilter=skia.ImageFilters.Blur(0.012 * ppm, 0.045 * ppm)))
        c.restore()
    if ten:
        c.drawOval(skia.Rect.MakeLTRB(-0.32 * m, -0.035 * m, 0.32 * m, 0.05 * m), P_("050818", ten, blur=max(0.03 * m, 1)))
    c.scale(k, k)
    c.drawImage(im, -ox, -oy, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), None)
    c.restore()


def list_(ppm=420, h0=1.3, d=4.0, **k):
    """Проба: картинка на сером."""
    w, h = int(2.0 * ppm), int(2.3 * ppm)
    a = np.zeros((h, w, 4), "u1")
    sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
    c = sf.getCanvas()
    c.clear(argb("2c3454"))
    Spina(Zerk(d, ppm, w, h, h0), **k).draw(c)
    sf.flushAndSubmit()
    return a[..., :3].copy()


if __name__ == "__main__":
    import sys, cv2

    cv2.imwrite(sys.argv[1], np.hstack([list_(300, op=0.0), list_(300, beg=0.5, shag=0.1)] + [list_(300, beg=1, shag=x) for x in (0.0, 0.17, 0.34, 0.5, 0.67, 0.84)]), [1, 90])
