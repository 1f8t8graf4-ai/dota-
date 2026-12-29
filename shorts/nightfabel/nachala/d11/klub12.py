"""Другой клуб, не «Вуду»: красный бархат, длинный бар с подсвеченными полками во всю дальнюю стену, кольцевые люстры, полный танцпол.
Единица — метр. Танцпол z = 0, балкон со столиком у y = 0, бар в сторону +y. Люди и их прыжки берутся из klub11, краски свои."""
import copy
import klub11 as K, nogi11 as N11
from klub11 import *

HX, HY, HZ = K.HX, K.HY, K.HZ
K.RK = ("c8463c", "3f68b4", "c07c3c", "a8344a")
K.POZA = lambda i: (6, 6, 6, 5, 6, 6, 3, 6, 6, 6)[i % 10]  # больше голов и плеч, меньше поднятых рук
K.KRAY = 0.30
K.TEL = ["b0604c", "5a2a34", "2a121c", "14080e"]
BARH = mat2("b02c40", "7a1a2c", "300a18", "14050c", "ff9088", "8c2234", hard=0, hiw=0.22, line=0.10)
DER = mat2("5c3830", "38201e", "180d10", "0a0508", "e0a880", "4c2c28", hard=0, hiw=0.45, line=0.25)
LAT = mat2("f4c878", "b88440", "583418", "241208", "fff2cc", "a87838", hard=0, hiw=0.9, line=0.2)
POLV = mat2("3c2024", "221216", "0c060a", "050305", "ffb090", "3c2024", hard=0, hiw=0.8, line=0.15, ref=0.25)
YANT, YANT2, KRAS, SIN_ = lum("6a2c16", 0.55), lum("d87830", 0.75), lum("ff4a3c", 0.95), lum("5c9cff", 0.95)
LAMP = lum("ffa86c", 0.92)
BUT = [mat2(a, b, c, "180a08", "ffffff", b, hard=0, hiw=1.0, line=0.2) for a, b, c in (("ffd890", "c87a2c", "5c2c10"), ("a8e0b0", "3c8458", "123424"), ("f4f0ff", "a8b0d0", "4c5478"), ("ff9a78", "a83828", "401010"))]
_R = {}


def arka(g, x, w, h, z0, y, m, tolsh=0.10, n=20):
    """Светящийся контур арки."""
    P = [(x - w / 2, y, z0)] + [(x - w / 2 * cos(a), y, z0 + h - w / 2 + w / 2 * sin(a)) for a in np.linspace(0, pi, n)] + [(x + w / 2, y, z0)]
    g.tube(P, tolsh, m, 8)


def init():
    if "зал" in _R:
        return _R
    D0 = K.init()
    g = Geo()
    for i in range(-7, 7):
        for j in range(0, 19):
            quad(g, (2 * i, 2 * j - 2, 0.0), (1, 0, 0), (0, 1, 0), 1.98, 1.98, POLV)
    quad(g, (-HX, HY, 0), (1, 0, 0), (0, 0, 1), 2 * HX, HZ, DER), quad(g, (-HX, HY, HZ), (1, 0, 0), (0, -1, 0), 2 * HX, HY + 3, DER)
    # бар: пять арок, в каждой светлая стенка, полки и бутылки
    q = rnd(12)
    for k, x in enumerate((-9.6, -4.8, 0.0, 4.8, 9.6)):
        w, h = 4.0, 8.4 if k == 2 else 7.2
        P = [(x - w / 2 + 0.05, HY - 0.06, 1.2)] + [(x + w / 2 - 0.05, HY - 0.06, 1.2)] + [(x + (w / 2 - 0.05) * cos(a), HY - 0.06, 1.2 + h - w / 2 + (w / 2 - 0.05) * sin(a)) for a in np.linspace(0, pi, 24)]
        c_ = (x, HY - 0.06, 1.2 + h * 0.5)
        for a, b in zip(P, P[1:] + P[:1]):
            g.face([c_, a, b], YANT)
        arka(g, x, w, h, 1.2, HY - 0.16, KRAS if k % 2 else LAT)
        for j in range(8):
            z = 1.9 + 0.86 * j
            pol = w / 2 - 0.14 if z < 1.2 + h - w / 2 else math.sqrt(max(0.0, (w / 2) ** 2 - (z - 1.2 - h + w / 2) ** 2)) - 0.14
            if pol < 0.4:
                continue
            g.box((x, HY - 0.26, z), (2 * pol, 0.36, 0.06), DER), g.box((x, HY - 0.09, z + 0.16), (2 * pol, 0.04, 0.26), YANT2)  # полоса света над полкой
            n = int(2 * pol / 0.27)
            for i in range(n):
                if q.random() < 0.10:
                    continue
                r, b = q.uniform(0.08, 0.11), q.uniform(0.46, 0.66)
                g.lathe([(0, 0), (r, 0), (r, 0.62 * b), (0.35 * r, 0.78 * b), (0.35 * r, b), (0, b)], BUT[int(q.integers(0, 4))], T_(x - pol + 0.14 + 0.27 * i, HY - 0.26, z + 0.025), 10)
    rbox(g, (0, HY - 2.2, 0.62), (22.0, 0.9, 1.24), 0.05, DER, n=1), g.box((0, HY - 2.67, 1.20), (22.0, 0.05, 0.06), LAT), g.box((0, HY - 2.67, 0.30), (22.0, 0.04, 0.05), KRAS)
    # стены: бархат складками, между полотнами лампы; два яруса балконов
    for s in (-1, 1):
        def zan(u, v, s=s):
            y = -3 + (HY + 3) * v
            return s * (HX - 0.30 - 0.16 * np.sin(2 * pi * 46 * v) - 0.05 * np.sin(2 * pi * 113 * v)), y, HZ * u

        N11.grid(g, zan, 3, 560, BARH, None, None)
        for i in range(11):
            y = 1.6 + 2.9 * i
            for z in (2.3, 6.2, 9.4):
                g.lathe([(0, 0), (0.16, 0.02), (0.22, 0.34), (0.20, 0.36), (0, 0.30)], LAMP, T_(s * (HX - 0.70), y, z), 12)
        for n, z in enumerate((3.9, 7.3)):
            rbox(g, (s * (HX - 1.5), 13.5, z), (3.0, 25.0, 0.34), 0.05, DER, n=1)
            g.box((s * (HX - 3.02), 13.5, z + 0.12), (0.05, 25.0, 0.06), LAT), g.box((s * (HX - 3.02), 13.5, z - 0.10), (0.05, 25.0, 0.06), KRAS)
            g.box((s * (HX - 3.0), 13.5, z + 1.06), (0.09, 25.0, 0.07), LAT)
            for i in range(64):
                g.tube([(s * (HX - 3.0), 1.2 + 0.39 * i, z + 0.17), (s * (HX - 3.0), 1.2 + 0.39 * i, z + 1.04)], 0.020, LAT, 5)
    # люстры: три кольца света одно над другим
    for y0, z0, m in ((11.5, 7.7, 1.0), (22.5, 8.3, 1.15)):
        for r, dz in ((3.7, 0.0), (2.5, 0.85), (1.3, 1.60)):
            r = r * m
            a = np.linspace(0, 2 * pi, 65)
            g.tube([(r * cos(b), y0 + r * sin(b), z0 + dz) for b in a], 0.075, LAMP, 8)
            g.tube([(r * cos(b), y0 + r * sin(b), z0 + dz + 0.13) for b in a], 0.055, LAT, 8)
            for i in range(int(16 * r)):
                b = 2 * pi * i / int(16 * r)
                g.lathe([(0, -0.34), (0.035, -0.22), (0.012, 0), (0, 0)], LAMP, T_(r * cos(b), y0 + r * sin(b), z0 + dz - 0.08), 6)
            for b in (0.4, 2.5, 4.6):
                g.tube([(r * cos(b), y0 + r * sin(b), z0 + dz), (0.2 * cos(b), y0 + 0.2 * sin(b), HZ)], 0.012, LAT, 4)
    _R["зал"] = g.done()
    pl = _R["pl"] = copy.copy(D0["pl"])
    pl.fog = np.array([96, 26, 30, 7.0, 80.0, 1.0, 1.0], "f8")
    pl.tn = np.array([1.0, 0.66, 0.62, 1.0, 0.5])
    return _R


def zal(X, t, E, t0=0.0, krasn=0.0):
    """krasn — сколько красного в зале: 0 обычный свет, 1 всё красное (после моргания)."""
    D = init()
    X.add(D["зал"])
    K.tolpa(X, t, np.asarray(E, "f8"), t0)
    p = ((t - t0) / K.BT) % 1.0
    X.light((0, HY - 5, 5.5), "ffb060", 18, 1.0), X.light((0, 12, 7.4), "ffd090", 11, 0.55)
    X.light((-9, 9, 6.5), "4c90ff", 10, 1.05 * (1 - 0.35 * p) * (1 - 0.8 * krasn)), X.light((9, 9, 6.5), "ff3c48", 11, 1.1 * (0.65 + 0.35 * p))
    if krasn:
        X.light((-6, 9, 7), "ff3040", 13, 1.2 * krasn)


def luchi(v, t, t0=0.0, sila=1.0):
    """Редкие лучи: синие слева, красные и тёплые справа."""
    w = cam(v)

    def pr(p):
        d = (np.asarray(p, "f8") - w.E) @ w.R.T
        return None if d[2] < 0.3 else (d[0] / d[2] * w.F + w.W / 2, w.H / 2 - d[1] / d[2] * w.F, d[2])

    def f(c, *_):
        for i, (x, y) in enumerate(((-10, 7), (-7, 15), (-11, 23), (10, 7), (7, 15), (11, 23))):
            col = "5c98ff" if x < 0 else ("ff4c48", "ffb060")[i % 2]
            a = 0.5 * sin(0.8 * t + 1.7 * i)
            A, B = pr((x, y, 10.2)), pr((x * 0.15 + 5 * a, y - 1.5, 1.4))
            if A is None or B is None:
                continue
            d = np.array([B[0] - A[0], B[1] - A[1]])
            n = np.array([-d[1], d[0]]) / max(1.0, float(np.hypot(*d)))
            r0, r1 = 0.12 / A[2] * w.F, 0.85 / B[2] * w.F
            P = [(A[0] - n[0] * r0, A[1] - n[1] * r0), (A[0] + n[0] * r0, A[1] + n[1] * r0), (B[0] + n[0] * r1, B[1] + n[1] * r1), (B[0] - n[0] * r1, B[1] - n[1] * r1)]
            sh = skia.GradientShader.MakeLinear([skia.Point(A[0], A[1]), skia.Point(B[0], B[1])], [C(col, 0.42 * sila), C(col, 0.13 * sila), C(col, 0.0)], [0, 0.55, 1])
            c.drawPath(poly(P), skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4.0)))

    return f
