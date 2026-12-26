"""Тот же клуб, только голый: бетонная коробка 26 × 39 × 11,5 м, мел на полу, леса, мешки, лампочки на проводах.
Метры; зритель входит со стороны −y, дальняя стена y = 33. Ключи с бирками «ВЛАДЕЛЕЦ КЛУБА № …» — на тросе через зал."""
from forma import *
import kit, gorod7, poligon11 as Z, shef11 as Q, melochi as Me, stol11 as S11
from stol11 import CHER, STAL, LAT
from wheels import grid as setka

HX, Y0, Y1, HZ = 13.0, -8.0, 33.0, 11.5
BETT = mat2("f4d8b4", "a89a9c", "5c5a80", "1c1a38", "ffffff", "8c88a8", tex=1, hard=0, hiw=0.1, line=0.25)
BETP = mat2("d8a880", "988a88", "545276", "1a1836", "ffffff", "8c84a4", tex=1, hard=0, hiw=0.35, line=0.2, ref=0.12)
BET = mat2("d8c4ac", "8c8290", "444060", "181630", "fff4e4", "7c7898", hard=0, hiw=0.15, line=0.4)
BETD = mat2("7c8098", "4c5274", "20244a", "0c1028", "ccd4f4", "505c8c", hard=0, hiw=0.1, line=0.35)
KIRP = mat2("ffffff", "b8a0a4", "503858", "1c1430", "ffffff", "9c84a4", tex=1, hard=0, hiw=0.1, line=0.25)
MEL = mat2("ffffff", "d0d4e8", "8088b0", "14183a", "ffffff", "a4acd0", tex=1, cut=1, hard=0, hiw=0, line=0)
ARM = mat2("c07850", "804c38", "38202c", "180c14", "ffc09c", "805048", hard=0, hiw=0.5, line=0.4)
LESA = mat2("f0b03c", "b87420", "4c2c20", "1c1018", "fff0a8", "a87840", hard=0, hiw=0.8, line=0.45)
DOSK = mat2("d0a478", "94684c", "3c2830", "1c1018", "ffe4b8", "987460", hard=0, hiw=0.2, line=0.45)
MESH = mat2("d8d4c8", "a49c9c", "4c4864", "1c1830", "ffffff", "9890a8", hard=0, hiw=0.1, line=0.45)
VEDR = mat2("5c9cd0", "346498", "142850", "0a1028", "d0ecff", "4878ac", hard=0, hiw=0.7, line=0.45)
PLEN = lum("8cb8f4", 0.42)
LAMP = lum("ffe0a0", 1.0)
KOLB = lum("fff4d0", 1.0)
TKAN = mat2("ffffff", "d8c8dc", "685484", "1c1038", "ffffff", "a890bc", tex=1, hard=0, hiw=0.05, line=0.2)
TKAO = mat2("6c5490", "44346c", "1c143c", "0c0820", "b8a0e0", "4c3c7c", hard=0, hiw=0.1, line=0.3)
TROS = mat2("c8d0e4", "8088a8", "2c3254", "0c1024", "ffffff", "7480a8", hard=0, hiw=1.0, line=0.4)
NK = 48
_K = {}


def kirpich(c):
    """Кирпичная заплата 5,4 × 3,6."""
    c.drawRect(skia.Rect.MakeWH(5.4, 3.6), pt("9c98a8"))
    q = rnd(6)
    for j in range(14):
        for i in range(-1, 11):
            x, y = i * 0.54 + (0.27 if j % 2 else 0), j * 0.26
            c.drawPath(rr(x + 0.02, y + 0.02, 0.49, 0.21, 0.02), pt(("b4705c", "a86450", "c07c60", "94584c")[int(q.integers(4))]))
            c.drawLine(x + 0.05, y + 0.05, x + 0.46, y + 0.05, pt("ffd0b0", 0.3, 0.02))
    for _ in range(500):
        c.drawPath(ell(q.uniform(0, 5.4), q.uniform(0, 3.6), q.uniform(0.01, 0.05), q.uniform(0.01, 0.03)), pt("4c2c38" if q.random() < 0.6 else "e8dce0", 0.5))


def razm(c):
    """Мел на полу, 26 × 41 м: контуры того, что здесь обещали. Верх листа — дальняя стена."""
    q = rnd(2)

    def L(P, w=0.13):
        for a, b in zip(P, P[1:]):
            n = max(2, int(np.hypot(b[0] - a[0], b[1] - a[1]) / 0.25))
            for i in range(n):
                u, v = i / n, (i + 1) / n
                if q.random() < 0.05:
                    continue
                f = lambda s: (a[0] + (b[0] - a[0]) * s + q.normal(0, 0.012), a[1] + (b[1] - a[1]) * s + q.normal(0, 0.012))
                p0, p1 = f(u), f(v)
                c.drawLine(*p0, *p1, pt("f4f4ff", q.uniform(0.75, 1.0), w))

    def T(s, x, y, h, w):
        fit = h * min(1.0, w / lwid(s, h, BLACK()))
        lab(c, s, x, y, fit, BLACK(), pt("f4f4ff", 0.95))

    Yp = lambda y: Y1 - y  # мир → лист
    box = lambda x0, x1, y0, y1: L([(x0 + HX, Yp(y0)), (x1 + HX, Yp(y0)), (x1 + HX, Yp(y1)), (x0 + HX, Yp(y1)), (x0 + HX, Yp(y0))])
    box(-7, 7, 25.5, 32), T("СЦЕНА", HX, Yp(28.7), 3.0, 11)
    box(-6.2, 6.2, 6.0, 22.5), T("ТАНЦПОЛ", HX, Yp(11.0), 3.4, 11.4)
    box(-12.2, -8.4, 5.0, 20.0), box(8.4, 12.2, 5.0, 20.0)
    for s, x in (("БАР", -10.3), ("ВИП", 10.3)):
        T(s, x + HX, Yp(9.0), 2.2, 3.3)
    for _ in range(1800):  # стёрто подошвами
        x, y, r = q.uniform(0, 26), q.uniform(0, 41), q.uniform(0.02, 0.10)
        c.drawPath(ell(x, y, r * 1.6, r), skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kClear))


def ekran(c):
    """Краской по дальней стене: здесь будет экран, 16 × 8."""
    q = rnd(4)
    d = pt("ff6a4c", 0.95, 0.16)
    d.setPathEffect(skia.DashPathEffect.Make([0.9, 0.35], 0))
    c.drawRect(skia.Rect.MakeXYWH(0.3, 0.3, 15.4, 7.4), d)
    lab(c, "ЗДЕСЬ БУДЕТ", 8, 2.8, 1.5, BLACK(), pt("ff6a4c", 0.95)), lab(c, "КЛУБ", 8, 5.4, 2.9, BLACK(), pt("ff6a4c", 0.95))
    for _ in range(26):
        x, y = q.uniform(1.4, 14.6), q.choice([3.4, 6.5])
        c.drawLine(x, y, x, y + q.uniform(0.2, 0.9), pt("ff6a4c", 0.8, 0.06))


def poster(c, w=12.0, h=11.0):
    """Полотно с клубом мечты: наш же большой зал, снизу крупно «СКОРО ОТКРЫТИЕ»."""
    import p06, p08

    a = p06.still("klub-plakat", p08.s1, 44.95, 0.8, 8, p06.f_("p08.py", "klub11.py"))
    im = skia.Image.fromarray(np.dstack([a, np.full(a.shape[:2], 255, "u1")]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType)
    k = w / a.shape[1]
    c.save(), c.clipRect(skia.Rect.MakeWH(w, h)), c.translate(0, -0.10 * a.shape[0] * k), c.scale(k, k)
    c.drawImage(im, 0, 0, skia.SamplingOptions(skia.CubicResampler.Mitchell())), c.restore()
    c.drawRect(skia.Rect.MakeXYWH(0, h - 4.8, w, 4.8), pt(sh=lin(0, h - 4.8, 0, h, [C("14082c", 0.0), C("14082c", 0.92), C("14082c", 0.95)], [0, 0.35, 1])))
    for s, y, hh, col in (("НОВЫЙ КЛУБ МИШИ", h - 3.35, 1.0, "ffffff"), ("СКОРО ОТКРЫТИЕ", h - 2.15, 1.15, "ff5cb4")):
        lab(c, s, w / 2, y, hh * min(1, (w - 3.4) / lwid(s, hh, BLACK())), BLACK(), pt(col))


def zal(tx):
    g = Geo()
    f = tx.full
    # левая стена с тремя проёмами, правая глухая
    P = lambda s, y0, y1, z0, z1, k: g.face([(s * HX, y, z) for y, z in (((y1, z0), (y0, z0), (y0, z1), (y1, z1)) if s < 0 else ((y0, z0), (y1, z0), (y1, z1), (y0, z1)))][::-1] if False else [(s * HX, y, z) for y, z in ((y0, z0), (y1, z0), (y1, z1), (y0, z1))][:: -s], BETT, _uv(tx, k, y0, y1, z0, z1)[:: -s])
    OK = [(1.5, 5.5), (12.0, 16.0), (22.5, 26.5)]
    y = Y0
    for a, b in OK:
        P(-1, y, a, 0, HZ, "б0"), P(-1, a, b, 0, 2.2, "б1"), P(-1, a, b, 7.6, HZ, "б1")
        for yy in (a, b):
            g.box((-HX - 0.35, yy, 4.9), (0.7, 0.06, 5.4), BET)
        g.box((-HX - 0.35, (a + b) / 2, 2.2), (0.8, b - a, 0.10), BET), g.box((-HX - 0.35, (a + b) / 2, 7.6), (0.8, b - a, 0.10), BET)
        for i in range(5):  # прутья
            g.tube([(-HX - 0.35, a + 0.6 + 0.7 * i, 2.2), (-HX - 0.35, a + 0.6 + 0.7 * i, 7.6)], 0.028, ARM, 6)
        y = b
    P(-1, y, Y1, 0, HZ, "б0")
    for i in range(4):
        a, b = Y0 + (Y1 - Y0) / 4 * i, Y0 + (Y1 - Y0) / 4 * (i + 1)
        P(1, a, b, 0, HZ, f"б{i % 2}")
    for i in range(3):  # дальняя стена, пол, потолок
        x0, x1 = -HX + 26 / 3 * i, -HX + 26 / 3 * (i + 1)
        g.face([(x0, Y1, 0), (x1, Y1, 0), (x1, Y1, HZ), (x0, Y1, HZ)], BETT, f(f"б{(i + 1) % 2}"))
        for j in range(5):
            a, b = Y0 + 8.2 * j, Y0 + 8.2 * (j + 1)
            g.face([(x0, a, 0.01), (x1, a, 0.01), (x1, b, 0.01), (x0, b, 0.01)], BETP, f("бп")), g.face([(x0, b, HZ), (x1, b, HZ), (x1, a, HZ), (x0, a, HZ)], BETT, f("б1"))
    # рёбра, балки, ярусы без перил
    for i in range(8):
        yy = Y0 + 1.6 + 5.4 * i
        for s in (-1, 1):
            g.box((s * (HX - 0.22), yy, HZ / 2), (0.46, 0.62, HZ), BET, ch=0.04)
        g.box((0, yy, HZ - 0.55), (2 * HX, 0.55, 1.1), BET, ch=0.04)
    q = rnd(9)
    for s in (-1, 1):
        for z in (4.1, 7.7):
            g.box((s * (HX - 1.55), 14.0, z), (3.1, 34.0, 0.32), BET, ch=0.03)
            for i in range(44):  # арматура торчит из края
                yy, l = -2.6 + 0.76 * i, q.uniform(0.25, 0.7)
                g.tube([(s * (HX - 3.05), yy, z + 0.05), (s * (HX - 3.05 - l), yy + q.normal(0, 0.06), z + 0.05 + q.normal(0.02, 0.10))], 0.016, ARM, 5)
        for i in range(7):
            g.box((s * (HX - 2.85), -2.0 + 5.4 * i, 5.7), (0.36, 0.36, 11.4), BET, ch=0.03)
    for x, yy, z, s in ((HX - 0.03, 6.9, 0.2, 1), (HX - 0.03, 17.6, 4.4, 1), (HX - 0.03, 12.2, 0.3, 1)):  # кирпичные заплаты справа
        g.face([(x, yy + 4.7, z), (x, yy, z), (x, yy, z + 3.4), (x, yy + 4.7, z + 3.4)][::1], KIRP, f("кирп"))
    for x in (-11.4, 7.6):
        g.face([(x, Y1 - 0.03, 0.1), (x + 4.4, Y1 - 0.03, 0.1), (x + 4.4, Y1 - 0.03, 3.2), (x, Y1 - 0.03, 3.2)], KIRP, f("кирп"))
    g.face([(-8, Y1 - 0.05, 1.6), (8, Y1 - 0.05, 1.6), (8, Y1 - 0.05, 9.6), (-8, Y1 - 0.05, 9.6)], MEL, f("экр"))
    g.face([(-HX, Y0, 0.025), (HX, Y0, 0.025), (HX, Y1, 0.025), (-HX, Y1, 0.025)], MEL, f("разм"))
    return g.done()


def _uv(tx, k, y0, y1, z0, z1):
    """Кусок бетонного листа 10 × 10 под стену."""
    x, y, _, w, h = tx.r[k] if len(tx.r[k]) == 5 else (*tx.r[k], 0)
    kk = tx.r[k][2]
    a = (y0 - Y0) % 10
    l = min(y1 - y0, 10 - a) if y1 - y0 <= 10 - a else y1 - y0
    f = min(1.0, 10 / max(a + (y1 - y0), 1e-6)) if a + (y1 - y0) > 10 else 1.0
    U = lambda u, v: (x + min(9.98, max(0.02, u * f)) * kk, y + min(9.98, max(0.02, (HZ - v) / HZ * 10)) * kk)
    return [U(a, z0), U(a + y1 - y0, z0), U(a + y1 - y0, z1), U(a, z1)]


def musor():
    """Леса, стремянка, мешки, вёдра, катушка, доски, прожектор на треноге."""
    g = Geo()
    q = rnd(5)
    for x0, y0, lev in ((8.0, 14.0, 4), (-9.6, 24.5, 3)):  # леса
        for x in (x0, x0 + 2.4):
            for y in (y0, y0 + 1.3, y0 + 2.6):
                g.tube([(x, y, 0), (x, y, 1.9 * lev + 0.9)], 0.045, LESA, 8)
        for k in range(1, lev + 1):
            z = 1.9 * k
            for i in range(4):
                g.box((x0 + 1.2, y0 + 0.33 + 0.64 * i, z), (2.7, 0.56, 0.06), DOSK, T_(0, 0, q.uniform(-0.01, 0.02)), ch=0.01)
            for x in (x0, x0 + 2.4):
                g.tube([(x, y0, z - 1.8), (x, y0 + 2.6, z - 0.1)], 0.03, LESA, 6)
            for y in (y0, y0 + 2.6):
                g.tube([(x0, y, z + 0.9), (x0 + 2.4, y, z + 0.9)], 0.035, LESA, 6), g.tube([(x0, y, z - 0.1), (x0 + 2.4, y, z - 0.1)], 0.035, LESA, 6)
    for s in (-1, 1):  # стремянка
        for x in (-0.32, 0.32):
            g.tube([(-3.7 + x * (1.0 + 0.25), 8.6 + s * 0.75, 0), (-3.7 + x * 0.8, 8.6 + s * 0.08, 2.9)], 0.040, DOSK, 8)
        for i in range(6):
            k = (i + 0.7) / 6.6
            g.box((-3.7, 8.6 + s * mix(0.75, 0.08, k), 2.9 * k), (0.66, 0.12, 0.045), DOSK, ch=0.008)
    for r in range(3):  # мешки с цементом
        for i in range(4 - r):
            M = T_(3.9 + 0.95 * i + 0.45 * r + q.normal(0, 0.04), 5.2 + q.normal(0, 0.05), 0.30 + 0.26 * r) @ R_("z", 90 + q.normal(0, 5))
            Me._bag(g, M @ S_(1.02))
    g.box((5.3, 5.2, 0.07), (4.1, 1.1, 0.14), DOSK, ch=0.01)
    for x, y, m in ((-5.6, 4.2, VEDR), (-5.0, 4.7, LESA), (6.9, 7.6, VEDR)):  # вёдра
        g.lathe([(0, 0.02), (0.15, 0.02), (0.20, 0.36), (0.215, 0.37), (0.20, 0.38), (0.18, 0.30), (0, 0.28)], m, T_(x, y, 0) @ S_(1.2), 24)
        g.tube([(x + 0.24 * cos(a), y, 0.44 - 0.20 * sin(a)) for a in np.linspace(0, pi, 11)], 0.010, STAL, 5)
    M = T_(-6.6, 7.2, 0.62) @ R_("z", 35) @ R_("y", 90)  # катушка кабеля
    g.lathe([(0, -0.42), (0.62, -0.42), (0.62, -0.34), (0.30, -0.34), (0.30, 0.34), (0.62, 0.34), (0.62, 0.42), (0, 0.42)], DOSK, M, 36, 50)
    for i in range(6):
        g.lathe([(0.30, -0.30 + 0.10 * i), (0.44, -0.30 + 0.10 * i), (0.44, -0.21 + 0.10 * i), (0.30, -0.21 + 0.10 * i)], CHER, M, 30)
    for i in range(9):  # доски и кирпичи россыпью
        g.box((0, 0, 0), (q.uniform(1.4, 3.2), 0.16, 0.05), DOSK, T_(q.uniform(1.5, 7.0), q.uniform(9.0, 12.5), 0.04 + 0.03 * (i % 3)) @ R_("z", q.uniform(-40, 40)), 0.008)
    for i in range(60):
        a = q.uniform(0, 6.3)
        r = 1.2 * q.random() ** 0.6
        g.box((0, 0, 0), (0.25, 0.12, 0.07), mat_k(i), T_(-8.6 + r * cos(a), 11.0 + r * sin(a), 0.05 + 0.40 * max(0, 1 - r)) @ R_("z", q.uniform(0, 180)) @ R_("x", q.uniform(-40, 40)), 0.01)
    # прожектор на треноге
    x, y = -4.6, 1.8
    for a in (90, 210, 330):
        g.tube([(x, y, 0.95), (x + 0.45 * cos(rad_(a)), y + 0.45 * sin(rad_(a)), 0.0)], 0.022, CHER, 8)
    g.tube([(x, y, 0.9), (x, y, 1.75)], 0.025, STAL, 10)
    M = T_(x, y, 1.90) @ R_("z", -28) @ R_("x", 8)
    rbox(g, (0, 0, 0), (0.42, 0.16, 0.30), 0.03, LESA, M, 2)
    g.box((0, 0.085, 0), (0.36, 0.01, 0.24), LAMP, M)
    return g.done()


def mat_k(i):
    if "кб" not in _K:
        _K["кб"] = [mat2(a, b, "482838", "1c1020", "ffd8c0", "84545c", hard=0, hiw=0.1, line=0.4) for a, b in (("c47c60", "8c4c40"), ("b46c54", "7c4038"), ("a89c9c", "746c7c"))]
    return _K["кб"][i % 3]


LAMPY = [(-3.4, 1.5, 5.4), (4.2, 5.8, 6.4), (-4.8, 12.0, 6.0), (3.6, 18.5, 6.8), (-2.4, 25.5, 6.2)]


SOL = unit(np.array([-0.84, -0.34, 0.42]))  # закат бьёт в проёмы левой стены


def luchi(v, k=1.0):
    """Закатные лучи из трёх проёмов: от стены до пола, полупрозрачные."""
    from ploskiy import cam

    w = cam(v)

    def pr(p):
        d = w.R @ (np.asarray(p, "f8") - w.E)
        return None if d[2] < 0.2 else (float(w.W / 2 + w.F * d[0] / d[2]), float(w.H / 2 - w.F * d[1] / d[2]))

    def f(c, *_):
        for a, b in ((1.5, 5.5), (12.0, 16.0), (22.5, 26.5)):
            A = [(-HX, y, z) for y, z in ((a, 2.2), (b, 2.2), (b, 7.6), (a, 7.6))]
            P, Q_ = [pr(p) for p in A], [pr(np.array(p) - SOL * (p[2] / SOL[2])) for p in A]
            if any(p is None for p in P + Q_):
                continue
            import cv2

            h = cv2.convexHull(np.array(P + Q_, "f4")).reshape(-1, 2)
            o, e = np.mean(P, 0), np.mean(Q_, 0)
            sh = skia.GradientShader.MakeLinear([skia.Point(*map(float, o)), skia.Point(*map(float, e))], [C("ffb468", 0.26 * k), C("ff9c60", 0.14 * k), C("ff8c5c", 0.03 * k)], [0, 0.5, 1])
            c.drawPath(poly([tuple(map(float, q)) for q in h]), skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7.0)))

    return f


def lampochki(X, t, on=1.0, tolk=0.0):
    """Голые лампочки на длинных проводах, чуть качаются."""
    g = Geo()
    for i, (x, y, z) in enumerate(LAMPY):
        a = 0.05 * sin(t * 1.5 + i * 1.9) + tolk * exp(-0.25 * i) * sin(t * 4.2 + i)
        p = np.array([x + (HZ - z) * sin(a), y, HZ - (HZ - z) * cos(a)])
        g.tube([(x, y, HZ), (x + (p[0] - x) * 0.5, y, (HZ + p[2]) / 2), tuple(p + [0, 0, 0.10])], 0.016, CHER, 6)
        M = T_(*p) @ R_("y", -math.degrees(a))
        g.lathe([(0.035, 0.12), (0.045, 0.10), (0.045, 0.02), (0.035, 0.0)], CHER, M, 14), g.lathe([(0.030, 0.0), (0.050, -0.05), (0.070, -0.11), (0.060, -0.165), (0.03, -0.19), (0, -0.195)], KOLB, M, 18)
        X.light(tuple(p + [0, 0, -0.15]), "ffd48c", 17.0, 0.75 * on)
    X.add(g.done())


def polotno(tx, t, REL, W=26.0, H=10.7, y=3.4):
    """Полотно от стены до стены. REL — когда рвётся левый край; потом верх срывается слева направо и всё падает."""
    nu, nv = 96, 54
    u, v = np.meshgrid(np.linspace(-0.5, 0.5, nu + 1), np.linspace(0, 1, nv + 1), indexing="ij")
    X_ = u * W
    tau = REL + 0.22 * (u + 0.5) + 0.02 * np.sin(u * 40)
    n = np.maximum(0.0, t - tau)
    top = H - 26.0 * n**1.9
    sag = 0.16 * (1 - np.cos(u * 2 * pi * 8)) * (n <= 0)
    s = v * H
    Zz = top - sag - s
    fl = np.maximum(0.0, 0.10 - Zz)
    Zp = np.where(Zz > 0.10, Zz, 0.10 + 0.34 * np.abs(np.sin(fl * 2.6 + u * 23)) * np.exp(-0.06 * fl) + 0.02 * fl)
    k = np.minimum(1, n / 0.12)
    fold = 0.10 * np.sin(X_ * 2.1 + 0.6 * np.sin(s * 0.7)) * (0.35 + v) + 0.05 * np.sin(X_ * 5.3 + s)
    wave = k * 0.75 * np.sin(s * 0.9 + n * 16 + u * 11) * np.minimum(1, s / 2.0 + 0.3)
    Yp = y + fold + wave * (Zz > 0.10) - np.where(Zz > 0.10, 0, 0.55 * np.abs(np.sin(fl * 1.7 + u * 31)) + 0.05 * fl)
    P = np.stack([X_ + 0.25 * k * np.sin(s * 0.8 + n * 9), Yp, Zp], -1)
    N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    N = np.where(N[..., 1:2] > 0, -N, N)
    g = Geo()
    a, b, w, h = rect(tx, "плакат")
    pw = 12.0
    i0, i1 = [int(round((0.5 + s_ * pw / 2 / W) * nu)) for s_ in (-1, 1)]
    setka(g, P[i0 : i1 + 1], N[i0 : i1 + 1], TKAN, np.stack([a + w * np.clip((X_[i0 : i1 + 1] + pw / 2) / pw, 0.001, 0.999), b + h * np.clip(v[i0 : i1 + 1], 0.001, 0.999)], -1))
    for j0, j1 in ((0, i0), (i1, nu)):
        q = P[j0 : j1 + 1]
        m = q.shape[0] * q.shape[1]
        I = np.arange(m).reshape(q.shape[:2])
        T = np.concatenate([np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:]], -1).reshape(-1, 3), np.stack([I[:-1, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 3)])
        g.add(q.reshape(-1, 3), T, TKAO, N[j0 : j1 + 1].reshape(-1, 3))
    return g.done()


# ------------------------------------------------------------ очередь ключей
KP, KD, KS = np.array([-0.30, -1.55, 1.93]), unit(np.array([0.50, 0.866, 0.0])), 0.215


def tros(X):
    g = Geo()
    for k in range(3):
        s = np.linspace(-2.2, 15.5, 220)
        P = KP + KD * s[:, None]
        a = s * 90 + k * 2 * pi / 3
        P = P + np.stack([-KD[1] * np.cos(a), KD[0] * np.cos(a), np.sin(a)], 1) * 0.0034
        g.tube([tuple(p) for p in P], 0.0042, TROS, 6)
    X.add(g.done())


def init():
    if "pl" in _K:
        return _K
    D = _K
    tx = D["tx"] = Tex(8192, 6144)
    tx.add("плакат", 12, 11, poster, 150)
    tx.add("б0", 10, 10, lambda c: Z.beton_(c, sd=11), 110), tx.add("б1", 10, 10, lambda c: Z.beton_(c, sd=12), 110), tx.add("бп", 10, 10, lambda c: Z.beton_(c, sd=13, pol=1), 120)
    tx.add("разм", 26, 41, razm, 58), tx.add("экр", 16, 8, ekran, 74), tx.add("кирп", 5.4, 3.6, kirpich, 130)
    for i in range(NK):
        n = NK - i
        tx.add(f"в{i}", 5.2, 8.0, Q.birkaT("ВЛАДЕЛЕЦ", f"№ {n}"), 150 if i < 7 else 60 if i < 16 else 22)
    D["зал"], D["мусор"] = zal(tx), musor()
    D["кл"], D["кц"] = Q.klyuch(), Q.kolco()
    for i in range(NK):
        D["в", i] = Q.birka(rect(tx, f"в{i}"))
    im, skp = gorod7.moskva(5.0, False)
    p = Place(tx.done(), np.full((64, 64, 3), 40, "u1"), (-40.0, 40.0, 0.8), im, np.array(skp, "f8"), L=tuple(SOL), fog=(104, 78, 104, 26.0, 110.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.0, hgt=14.0)
    p.tn = np.array([0.98, 0.92, 0.98, 1.0, 0.5])
    p.EV = S11.okruzhenie()
    D["pl"] = p
    return D
