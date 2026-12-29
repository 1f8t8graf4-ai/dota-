"""Макет Москвы в бюро: кольца, река, стены Кремля, высотки, Сити, три тысячи домов; на пустую площадку сверху встаёт новый клуб.
Единица — метр. Плита 1,64 × 1,64, её верх z = ZM; север — от камеры (+y)."""
from forma import *
import yaz
import stol11 as S11, gorod7

ZT = 0.78  # верх стола
ZM = ZT + 0.062  # верх плиты
H2 = 0.82
SITE = np.array([-0.004, -0.196])
KOLCA = (0.135, 0.262, 0.450, 0.745)
RADI = [math.radians(a) for a in (8, 38, 66, 93, 121, 152, 181, 207, 236, 292, 318, 343)]
REKA = [(-0.90, 0.42), (-0.74, 0.30), (-0.64, 0.34), (-0.59, 0.22), (-0.66, 0.10), (-0.55, 0.035), (-0.45, 0.10), (-0.372, 0.035), (-0.390, -0.09), (-0.305, -0.15), (-0.290, -0.27), (-0.205, -0.290), (-0.140, -0.195), (-0.085, -0.100), (0.0, -0.072), (0.078, -0.086), (0.118, -0.155), (0.100, -0.250), (0.150, -0.335), (0.26, -0.335), (0.335, -0.275), (0.42, -0.34), (0.40, -0.46), (0.50, -0.53), (0.62, -0.50), (0.72, -0.62), (0.92, -0.72)]
PARKI = [(-0.165, -0.262, 0.030, 0.045), (0.56, 0.17, 0.12, 0.10), (0.28, 0.42, 0.09, 0.07), (0.52, 0.52, 0.13, 0.12), (-0.03, 0.47, 0.055, 0.050), (0.27, -0.50, 0.06, 0.05), (-0.17, -0.64, 0.10, 0.09), (-0.53, -0.07, 0.08, 0.035), (-0.68, 0.24, 0.035, 0.05), (0.60, -0.13, 0.07, 0.06), (-0.50, 0.55, 0.11, 0.08), (-0.55, -0.42, 0.09, 0.07), (0.04, 0.66, 0.08, 0.05)]
DOM = mat2("fffaf0", "e6d4c4", "8078a4", "3a3260", "ffffff", "b0a4c8", hard=0, tex=1, hiw=0.25, line=0.35)
OSN = mat2("ffffff", "c2c8e4", "565c94", "22264c", "ffffff", "9aa4d8", hard=0, tex=1, hiw=0.2, line=0)
VODM = mat2("7cc4ff", "3a78d8", "17306c", "0a1638", "ffffff", "64a4ff", hard=0, hiw=1.0, line=0.25, ref=0.55)
RAMA = mat2("a8684c", "704030", "2c1820", "140a10", "ffd8b0", "7c4c40", hard=0, hiw=0.9, line=0.4, ref=0.12)
KRAS = mat2("f0644c", "bc3834", "5c1c30", "2a0c18", "ffc0a0", "a84848", hard=0, hiw=0.4, line=0.4)
ZELK = mat2("58c08c", "2c8464", "123c44", "081c24", "d0ffe0", "3c8c78", hard=0, hiw=0.7, line=0.35)
ZOLK = mat2("ffe08c", "e0a838", "74421c", "301a10", "fffbe0", "d89c50", hard=0, hiw=1.0, line=0.35, ref=0.2)
BELK = mat2("ffffff", "e8e4ee", "8c88b4", "3c3a60", "ffffff", "b8b4d8", hard=0, hiw=0.5, line=0.35)
ZHEL = mat2("fff0c0", "ecc878", "8c6458", "3c2834", "ffffff", "c8a080", hard=0, hiw=0.4, line=0.35)
STEKG = mat2("8cc8ff", "4478c8", "183066", "0a1636", "ffffff", "5c94e8", hard=0, hiw=1.0, line=0.35, ref=0.40)
STEKT = mat2("ffb070", "c86c44", "5c2c34", "28141c", "fff0d0", "b87060", hard=0, hiw=1.0, line=0.35, ref=0.30)
LISM = [mat2(a, b, c, d, e, b, hard=0, hiw=0.15, line=0) for a, b, c, d, e in (("8cc08c", "4c8c70", "1f4456", "102838", "d8f8b8"), ("6ca880", "38745f", "17384c", "0c2030", "b8e8a8"), ("a4d094", "649c74", "2a5058", "14303c", "ecffc4"))]
KLUBM = mat2("4c4078", "261c48", "0c0820", "04030c", "e0d0ff", "5c4ca0", hard=0, hiw=1.0, line=0.35, ref=0.34)
NEOR, NEOG, OGNI = lum("ff5cc0", 1.0), lum("62e8ff", 1.0), lum("ffd070", 1.0)
OKNA = lum("ffffff", 0.95, tex=1, cut=1)
OGT = [lum(c, 1.0) for c in ("ffd070", "ffe2a0", "ffb850", "fff4d8", "ffc860", "a8e0ff", "ffd888")]
FARA, STOP = lum("fff8e0", 1.0), lum("ff5c4c", 1.0)
KIRP = mat2("ffffff", "a89cbc", "3c3460", "161230", "ffd8c0", "7c6ca0", hard=0, tex=1, hiw=0.2, line=0.3)
LISTM = mat2("ffffff", "e4e0ea", "8078a4", "38305c", "ffffff", "b4acd0", hard=0, tex=1, hiw=0.1, line=0.4)
STOLM = mat2("ffffff", "b8a4a4", "4c3c58", "1c1428", "ffe0c0", "8c7480", hard=0, tex=1, hiw=0.7, line=0.3, ref=0.10)
POLM = mat2("d8c8d8", "8c7490", "38284c", "160f24", "ffd8c0", "6c5478", hard=0, tex=1, hiw=0.5, line=0.25, ref=0.12)
FER = mat2("40466c", "242844", "0c0e20", "05060e", "c8d0ff", "444c80", hard=0, hiw=0.9, line=0.35, ref=0.1)
_K = {}
FN, RN = 8, 8  # сколько рисунков фасадов и крыш


def gladko(P, n=10):
    from scipy.interpolate import PchipInterpolator, CubicSpline

    P = np.asarray(P, "f8")
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    return CubicSpline(s, P)(np.linspace(0, s[-1], (len(P) - 1) * n + 1))


RP = gladko(REKA, 14)
RD = (RP[:, None], )


def dreki(x, y):
    p = np.stack([np.asarray(x, "f8").ravel(), np.asarray(y, "f8").ravel()], 1)
    return np.sqrt(((p[:, None] - RP[None]) ** 2).sum(-1)).min(1).reshape(np.shape(x))


# ------------------------------------------------------------ рисунки
TINT = ("fff0d8", "f0dcc4", "f8e4d8", "e4d0c0", "e8dcd8", "f4d8b8", "d8ccd4", "ffe8c0")


def fasad(j):
    """Фасад: 24 окна на 16 этажей; единица — окно."""
    def f(c):
        q = rnd(20 + j)
        c.drawRect(skia.Rect.MakeWH(24, 16), pt(TINT[j]))
        for y in range(16):
            c.drawLine(0, y, 24, y, pt("a08c98", 0.35, 0.07))
            for x in range(24):
                w, h = ((0.46, 0.58), (0.40, 0.64), (0.62, 0.46), (0.34, 0.66), (0.80, 0.44), (0.44, 0.56), (0.50, 0.50), (0.38, 0.70))[j]
                r = skia.Rect.MakeXYWH(x + 0.5 - w / 2, y + 0.24, w, h)
                c.drawRect(r, pt(("6c7098", "7c80a8", "5c6088")[int(q.integers(0, 3))]))
                c.drawRect(skia.Rect.MakeXYWH(x + 0.5 - w / 2, y + 0.24, w, 0.10), pt("3c3c60", 0.7))
                if j in (1, 5) and x % 4 == 1:
                    c.drawRect(skia.Rect.MakeXYWH(x + 0.2, y + 0.80, 0.6, 0.14), pt("fffaf0"))
        if j in (0, 3, 7):  # пилястры
            for x in range(0, 25, 3):
                c.drawRect(skia.Rect.MakeXYWH(x - 0.08, 0, 0.16, 16), pt("fffaf0", 0.75))

    return f


def okna(j):
    """Горящие окна того же фасада, вырезка."""
    def f(c):
        q = rnd(60 + j)
        for y in range(16):
            for x in range(24):
                if q.random() < 0.46:
                    w, h = ((0.46, 0.58), (0.40, 0.64), (0.62, 0.46), (0.34, 0.66), (0.80, 0.44), (0.44, 0.56), (0.50, 0.50), (0.38, 0.70))[j]
                    c.drawRect(skia.Rect.MakeXYWH(x + 0.5 - w / 2 - 0.06, y + 0.18, w + 0.12, h + 0.12), pt(("ffd878", "ffe8a8", "ffc058", "a8e4ff")[int(q.integers(0, 16)) % 13 % 4 if q.random() < 0.5 else 0]))

    return f


def krysha(j):
    """Крыша 10 × 10: парапет, надстройки, люки, трубы."""
    def f(c):
        q = rnd(90 + j)
        b = ("e8dccc", "dccfc8", "c87c60", "d4c8d0", "b4acc4", "f0e4d0", "b86850", "ccd0e0")[j]
        c.drawRect(skia.Rect.MakeWH(10, 10), pt(b))
        c.drawRect(skia.Rect.MakeWH(10, 10), pt("fffaf0", 1, 1.5))
        c.drawRect(skia.Rect.MakeXYWH(0.75, 0.75, 8.5, 8.5), pt("6c648c", 0.6, 0.25))
        if j in (2, 6):  # скатная
            c.drawLine(0.8, 5, 9.2, 5, pt("6c2c34", 0.9, 0.45))
            for i in range(14):
                c.drawLine(0.9 + 0.62 * i, 0.9, 0.9 + 0.62 * i, 9.1, pt("6c2c34", 0.30, 0.12))
        else:
            for _ in range(int(q.integers(3, 6))):
                x, y, w, h = q.uniform(1.4, 7), q.uniform(1.4, 7), q.uniform(0.7, 1.8), q.uniform(0.6, 1.4)
                c.drawRect(skia.Rect.MakeXYWH(x + 0.22, y + 0.22, w, h), pt("544c74", 0.6)), c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), pt("fffaf0"))

    return f


def krivo(c, s, r, a0, h, col, shag=1.0):
    """Надпись по дуге радиуса r (см), середина под углом a0; читается с юга."""
    s = yaz.T(s)
    fn = skia.Font(BLACK(), 100)
    k = h / abs(fn.getMetrics().fCapHeight)
    W_ = [w * k * shag for w in fn.getWidths(fn.textToGlyphs(s))]
    x = -sum(W_) / 2
    e = 1 if sin(a0) < 0 else -1  # на южной дуге буквы стоят к центру макушкой, на северной — подошвой
    for ch, w in zip(s, W_):
        a = a0 + e * (x + w / 2) / r
        c.save()
        c.translate(100 * H2 + r * cos(a), 100 * H2 - r * sin(a))
        c.rotate(-math.degrees(a) - 90 * e)
        lab(c, ch, 0, 0, h, BLACK(), pt(col))
        c.restore()
        x += w


def osnova_(c):
    """Плита сверху, 164 × 164 см: кварталы, улицы, парки, подписи колец."""
    S = 100.0
    q = rnd(4)
    X = lambda x: (x + H2) * S
    Y = lambda y: (H2 - y) * S
    c.drawRect(skia.Rect.MakeWH(164, 164), pt("5c659c"))
    c.drawPath(ell(82, 82, 77.5, 79), pt("6a74ac"))
    # кварталы кусками колец
    R_ = [0.055] + list(np.arange(0.085, 0.80, 0.0325))
    for i in range(len(R_) - 1):
        r0, r1 = R_[i], R_[i + 1]
        n = max(8, int(2 * pi * r0 / 0.062))
        for k in range(n):
            a0, a1 = 2 * pi * k / n + 0.35 * (i % 3), 2 * pi * (k + 0.93) / n + 0.35 * (i % 3)
            A = np.linspace(a0, a1, 5)
            P = [(X((r0 + 0.002) * cos(a)), Y((r0 + 0.002) * sin(a))) for a in A] + [(X((r1 - 0.002) * cos(a)), Y((r1 - 0.002) * sin(a))) for a in A[::-1]]
            c.drawPath(poly(P), pt(("7c86ba", "8690c4", "727cb0", "8c94c4", "6e7aae", "7a8a9c")[int(q.integers(0, 6))]))
    for x, y, a, b in PARKI:
        L = [(X(x) + a * S * cos(u) * (1 + 0.16 * sin(3 * u + 9 * x)), Y(y) + b * S * sin(u) * (1 + 0.14 * cos(4 * u + 7 * y))) for u in np.linspace(0, 2 * pi, 26)[:-1]]
        c.drawPath(kit.curve(L, True), pt("3c7c74")), c.drawPath(kit.curve(L, True), pt("a0d8a4", 0.6, 0.35))
        for i in range(3):
            c.drawPath(kit.curve([(X(x + a * q.uniform(-0.9, 0.9)), Y(y + b * q.uniform(-0.9, 0.9))) for _ in range(3)]), pt("c8dcb0", 0.7, 0.35))
    d = lambda P, w, col, al=1: c.drawPath(kit.curve([(X(x), Y(y)) for x, y in P]), pt(col, al, w, cap=1))
    for a in RADI:  # проспекты
        P = [(r * cos(a + 0.10 * sin(r * 6 + a)), r * sin(a + 0.10 * sin(r * 6 + a))) for r in np.linspace(0.075, 1.2, 16)]
        d(P, 1.35, "39427a"), d(P, 1.10, "c4ccec"), d(P, 0.10, "7480b8")
    for k, r in enumerate(KOLCA):
        P = koltso(k)
        w = (1.3, 1.9, 1.7, 2.3)[k]
        d(P, w + 0.45, "39427a"), d(P, w, "dce2fa"), d(P, 0.12, "7480b8")
    d(RP, 4.1, "39427a"), d(RP, 3.5, "e8ecff"), d(RP, 2.7, "2c58ac")
    c.drawRect(skia.Rect.MakeXYWH(X(SITE[0]) - 8.4, Y(SITE[1]) - 6.0, 16.8, 12.0), pt("39427a"))
    c.drawRect(skia.Rect.MakeXYWH(X(SITE[0]) - 8.0, Y(SITE[1]) - 5.6, 16.0, 11.2), pt("a8b0d8"))
    for i in range(17):  # плитка площади
        c.drawLine(X(SITE[0]) - 8 + i, Y(SITE[1]) - 5.6, X(SITE[0]) - 8 + i, Y(SITE[1]) + 5.6, pt("7c86b8", 0.8, 0.07))
    for i in range(12):
        c.drawLine(X(SITE[0]) - 8, Y(SITE[1]) - 5.6 + i, X(SITE[0]) + 8, Y(SITE[1]) - 5.6 + i, pt("7c86b8", 0.8, 0.07))
    for s, r, a0 in (("САДОВОЕ КОЛЬЦО", 28.6, -pi / 2 - 0.95), ("САДОВОЕ КОЛЬЦО", 28.6, pi / 2), ("ТРЕТЬЕ КОЛЬЦО", 47.2, -pi / 2 + 0.42), ("МКАД", 73.0, -pi / 2 + 0.25), ("МКАД", 73.0, -pi / 2 - 0.55)):
        krivo(c, s, r, a0, 1.35, "24305e", 1.12)


def koltso(k):
    r = KOLCA[k]
    a = np.linspace(-0.35, pi + 0.35, 60) if k == 0 else np.linspace(-pi / 2, 1.5 * pi, 121)
    s = 1.0 if k < 3 else (1.0 + 0.045 * np.abs(np.sin(a)) ** 2)
    w = 1 + 0.012 * np.sin(5 * a + k) * (k > 0)
    return np.stack([r * w * np.cos(a) * (0.97 if k == 3 else 1), r * w * s * np.sin(a)], 1)


def kirpich(c):
    """Кирпичная стена 400 × 280 см."""
    q = rnd(3)
    c.drawRect(skia.Rect.MakeWH(400, 280), pt("4c3c58"))
    for j in range(32):
        for i in range(-1, 16):
            x = i * 26 + (13 if j % 2 else 0)
            b = ("a8604c", "b46c54", "94503f", "a0584c", "8c4c48", "bc785c")[int(q.integers(0, 6))]
            c.drawPath(rr(x + 0.6, j * 8.75 + 0.6, 24.6, 7.4, 0.7), pt(b))
            c.drawPath(rr(x + 0.6, j * 8.75 + 0.6, 24.6, 1.2, 0.6), pt("ffd0b0", 0.22))
            for _ in range(3):
                c.drawPath(ell(x + q.uniform(2, 24), j * 8.75 + q.uniform(2, 7), q.uniform(0.2, 1.0), q.uniform(0.2, 0.5)), pt("5c3038", q.uniform(0.2, 0.5)))


def plan(c, v=0):
    """Лист проекта 84 × 60: план зала, фасад или разрез клуба."""
    c.drawRect(skia.Rect.MakeWH(84, 60), pt("f8f4ea" if v != 1 else "24488c"))
    k, k2 = ("2c3c78", "c0304c") if v != 1 else ("e8f0ff", "ffd45c")
    c.drawRect(skia.Rect.MakeXYWH(2, 2, 80, 56), pt(k, 1, 0.35))
    c.drawRect(skia.Rect.MakeXYWH(56, 46, 26, 12), pt(k, 1, 0.25))
    lab(c, "НОВЫЙ КЛУБ", 69, 49.4, 2.5, BLACK(), pt(k2)), lab(c, ("План зала", "Фасад", "Разрез")[v], 69, 54.2, 1.7, BOLD(), pt(k))
    if v == 0:
        c.drawRect(skia.Rect.MakeXYWH(8, 8, 44, 40), pt(k, 1, 0.9))
        c.drawRect(skia.Rect.MakeXYWH(10, 9.5, 40, 6), pt(k2, 0.35)), lab(c, "СЦЕНА", 30, 12.6, 2.4, BOLD(), pt(k2))
        for i in range(5):
            for j in range(4):
                c.drawPath(ell(16 + 7 * i, 23 + 6 * j, 1.5, 1.5), pt(k, 0.9, 0.3))
        c.drawPath(rr(44, 20, 4, 24, 1), pt(k2, 1, 0.5))
        for y in (5.5, 52):
            c.drawLine(8, y, 52, y, pt(k, 0.8, 0.2))
        lab(c, "44,0", 30, 53.8, 1.7, BOLD(), pt(k))
        for i in range(7):
            c.drawLine(58, 9 + 4.6 * i, 58 + (22, 17, 20, 13, 19, 21, 15)[i], 9 + 4.6 * i, pt(k, 0.7, 0.5))
    elif v == 1:
        c.drawRect(skia.Rect.MakeXYWH(12, 14, 58, 26), pt(k, 1, 0.6)), c.drawLine(4, 40, 80, 40, pt(k, 1, 0.5))
        lab(c, "НОВЫЙ КЛУБ", 41, 22, 5.2, BLACK(), pt(k2))
        for i in range(9):
            c.drawRect(skia.Rect.MakeXYWH(15 + 6 * i, 29, 4, 11), pt(k, 0.9, 0.3))
        for i in range(14):
            c.drawLine(6 + 5.5 * i, 6, 2 + 5.5 * i, 12, pt(k, 0.25, 0.2))
    else:
        c.drawPath(poly([(8, 44), (8, 18), (30, 8), (52, 18), (52, 44)]), pt(k, 1, 0.7))
        for i in range(4):
            c.drawLine(8, 24 + 5 * i, 14 + 3 * i, 24 + 5 * i, pt(k, 1, 0.5)), c.drawLine(52, 24 + 5 * i, 46 - 3 * i, 24 + 5 * i, pt(k, 1, 0.5))
        c.drawPath(ell(30, 20, 3, 3), pt(k2, 1, 0.5))
        for i in range(9):
            c.drawLine(30, 23, 14 + 4 * i, 44, pt(k2, 0.4, 0.3))


def doska_(c):
    """Крышка стола 24 × 24: тёмные доски вдоль."""
    q = rnd(8)
    c.drawRect(skia.Rect.MakeWH(24, 24), pt("7c5548"))
    for j in range(6):
        c.drawRect(skia.Rect.MakeXYWH(0, 4 * j, 24, 4), pt(("7c5548", "865c4c", "745044", "80584a", "6e4c42", "88604e")[j]))
        for _ in range(60):
            x, y, l = q.uniform(-3, 24), 4 * j + q.uniform(0.1, 3.9), q.uniform(1, 8)
            c.drawPath(kit.curve([(x, y), (x + l / 2, y + q.normal(0, 0.10)), (x + l, y + q.normal(0, 0.06))]), pt("3c2430" if q.random() < 0.7 else "c89878", q.uniform(0.10, 0.35), q.uniform(0.03, 0.10)))
        c.drawLine(0, 4 * j, 24, 4 * j, pt("2c1824", 0.9, 0.10))


# ------------------------------------------------------------ дома одной сеткой
def doma(tx):
    """Все дома: углы, ширина, глубина, высота, поворот, рисунок. Возвращает геометрию и огни окон по поясам от площадки."""
    q = rnd(17)
    H = []

    def ok(x, y, r):
        if abs(x) > H2 - 0.02 or abs(y) > H2 - 0.02 or dreki(np.array([x]), np.array([y]))[0] < 0.021 + r * 0.8:
            return False
        if x * x + y * y < (0.092 + r) ** 2 or abs(x - SITE[0]) < 0.092 + r and abs(y - SITE[1]) < 0.068 + r:
            return False
        for (a, b, w) in ((-0.332, -0.005, 0.058), (-0.248, -0.222, 0.044), (-0.300, -0.375, 0.050), (0.062, 0.545, 0.030), (0.098, -0.020, 0.040)):
            if math.hypot(x - a, y - b) < w + r:
                return False
        for a, b, w, h in PARKI:
            if ((x - a) / (w + r)) ** 2 + ((y - b) / (h + r)) ** 2 < 1:
                return False
        g_ = math.hypot(x, y)
        a = math.atan2(y, x)
        for k, R0 in enumerate(KOLCA):
            if k == 0 and y < -0.03:
                continue
            if abs(g_ - R0 * (1 if k < 3 else 1 + 0.045 * sin(a) ** 2)) < 0.010 + 0.004 * (k > 0) + r * 0.75:
                return False
        for b in RADI:
            u = b + 0.10 * sin(g_ * 6 + b)
            if cos(a - u) > 0 and abs(g_ * sin(a - u)) < 0.007 + r * 0.75:
                return False
        return True

    r = 0.080
    i = 0
    while r < 1.12:
        st = 0.024 + 0.012 * min(1, r / 0.6)
        n = int(2 * pi * r / (0.030 + 0.012 * min(1, r / 0.6)))
        for k in range(n):
            a = 2 * pi * (k + 0.5 * (i % 2)) / n + q.normal(0, 0.03 / (n * 0.05 + 1))
            x, y = r * cos(a) + q.normal(0, 0.0012), r * sin(a) + q.normal(0, 0.0012)
            far = min(1.0, r / 0.55)
            w, d = q.uniform(0.017, 0.026) + 0.006 * far, q.uniform(0.009, 0.014)
            h = q.uniform(0.010, 0.019) if q.random() > 0.10 else q.uniform(0.020, 0.034)
            if far > 0.75:
                h = q.choice([0.014, 0.018, 0.026, 0.034, 0.042], p=[0.25, 0.25, 0.22, 0.18, 0.10]) * q.uniform(0.9, 1.1)
                if h > 0.030:
                    w, d = q.uniform(0.012, 0.018), q.uniform(0.010, 0.013)
            g_ = math.degrees(a) + 90 + q.normal(0, 1.5) + (90 if q.random() < 0.22 else 0)
            if ok(x, y, max(w, d) / 2):
                H.append((x, y, w, d, h, g_, int(q.integers(0, FN)), int(q.integers(0, RN)), q.random()))
                if q.random() < 0.38 and w > 0.018:  # дом буквой «Г»
                    b = math.radians(g_)
                    s = q.choice([-1, 1])
                    x2, y2 = x + s * (w / 2 - d * 0.4) * cos(b) - 0.010 * sin(b), y + s * (w / 2 - d * 0.4) * sin(b) + 0.010 * cos(b)
                    if ok(x2, y2, 0.008):
                        H.append((x2, y2, d * 0.8, 0.018, h * 0.92, g_, H[-1][6], H[-1][7], q.random()))
        r += st * 0.93
        i += 1
    H = np.array(H)
    n = len(H)
    _K["огоньки"] = [(a, b, h + 0.001, math.hypot(a - SITE[0], b - SITE[1]), i % 7) for i, (a, b, _, _, h) in enumerate(H[:, :5]) if q.random() < 0.55]
    x, y, w, d, h, ang = H[:, :6].T
    f, rf, sd = H[:, 6].astype(int), H[:, 7].astype(int), H[:, 8]
    ca, sa = np.cos(np.radians(ang)), np.sin(np.radians(ang))
    OW, OH = 0.00235, 0.00265  # шаг окна и этажа
    V, N, U, G = [], [], [], []
    OV, OU, ON, OB = [], [], [], []
    FR = np.array([tx.r[f"ф{j}"] for j in range(FN)])  # x, y, k, w, h
    OR = np.array([tx.r[f"о{j}"] for j in range(FN)])
    KR = np.array([tx.r[f"к{j}"] for j in range(RN)])
    sx, sy = w / 2, d / 2
    for (nx, ny) in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        L = w if ny else d
        t0, t1 = (-ny, nx), None  # вдоль стены, если смотреть снаружи слева направо
        c0 = np.stack([nx * sx, ny * sy], 1)
        half = L / 2
        P = []
        for s, z in ((-1, 0), (1, 0), (1, 1), (-1, 1)):
            lx, ly = c0[:, 0] + s * half * t0[0], c0[:, 1] + s * half * t0[1]
            P.append(np.stack([x + lx * ca - ly * sa, y + lx * sa + ly * ca, z * h], 1))
        P = np.stack(P, 1)
        Nn = np.stack([nx * ca - ny * sa, nx * sa + ny * ca, 0 * ca], 1)
        nw = np.maximum(1, np.round(L / OW))
        nh = np.maximum(1, np.round(h / OH))
        u0 = np.floor(sd * (24 - np.minimum(nw, 23)))
        for R_, store in ((FR, 0), (OR, 1)):
            r_ = R_[f]
            ux0, ux1 = r_[:, 0] + u0 * r_[:, 2], r_[:, 0] + (u0 + np.minimum(nw, 24)) * r_[:, 2]
            v1 = r_[:, 1] + 16 * r_[:, 2]
            v0 = v1 - np.minimum(nh, 16) * r_[:, 2]
            uv = np.stack([np.stack([ux0, v1], 1), np.stack([ux1, v1], 1), np.stack([ux1, v0], 1), np.stack([ux0, v0], 1)], 1)
            if store == 0:
                V.append(P), N.append(np.repeat(Nn[:, None], 4, 1)), U.append(uv), G.append(np.arange(n))
            else:
                m = Nn[:, 1] < 0.35
                OV.append((P + Nn[:, None] * 0.00025)[m]), OU.append(uv[m]), ON.append(np.repeat(Nn[:, None], 4, 1)[m]), OB.append(np.hypot(x - SITE[0], y - SITE[1])[m])
    P = np.stack([np.stack([x + a * sx * ca - b * sy * sa, y + a * sx * sa + b * sy * ca, h], 1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 1)
    r_ = KR[rf]
    e = r_[:, 2] * 10
    uv = np.stack([np.stack([r_[:, 0] + a * e, r_[:, 1] + b * e], 1) for a, b in ((0, 1), (1, 1), (1, 0), (0, 0))], 1)
    V.append(P), N.append(np.tile([0, 0, 1.0], (n, 4, 1))), U.append(uv), G.append(np.arange(n))

    def mesh(V, N, U, m):
        V, N, U = (np.concatenate(a).reshape(-1, k) for a, k in ((V, 3), (N, 3), (U, 2)))
        i = np.arange(len(V) // 4)[:, None] * 4
        g = Geo()
        g.add(V, np.concatenate([i + [0, 1, 2], i + [0, 2, 3]], 1).reshape(-1, 3), m, N, U)
        return g.done()

    O = []
    B = np.concatenate(OB)
    OV, ON, OU = np.concatenate(OV), np.concatenate(ON), np.concatenate(OU)
    for i in range(9):
        m = (B >= 0.11 * i) & (B < 0.11 * (i + 1) if i < 8 else B < 99)
        if m.any():
            O.append((0.11 * i, mesh([OV[m]], [ON[m]], [OU[m]], OKNA)))
    return mesh(V, N, U, DOM), O, n


# ------------------------------------------------------------ приметы города
def kupol(g, p, r, m, M=None):
    g.lathe([(r * 0.62, 0), (r * 0.95, r * 0.45), (r, r * 0.80), (r * 0.80, r * 1.35), (r * 0.34, r * 1.95), (r * 0.08, r * 2.4), (0, r * 2.9)], m, (np.eye(4) if M is None else M) @ T_(*p), 18, 60)


def kreml():
    g = Geo()
    C_ = [(-0.066, -0.036), (-0.004, -0.044), (0.056, -0.040), (0.060, 0.004), (0.032, 0.040), (0.004, 0.072), (-0.032, 0.040)]
    n = len(C_)
    for i in range(n):  # стена с зубцами
        a, b = np.array(C_[i]), np.array(C_[(i + 1) % n])
        l = float(np.hypot(*(b - a)))
        M = T_(*((a + b) / 2), 0) @ R_("z", math.degrees(math.atan2(*(b - a)[::-1])))
        g.box((0, 0, 0.0065), (l, 0.0042, 0.013), KRAS, M)
        k = int(l / 0.0040)
        for j in range(k):
            g.box((-l / 2 + (j + 0.5) * l / k, 0, 0.0144), (0.0022, 0.0042, 0.0030), KRAS, M)
        for s, tl in (((0.0, 1.0), (0.5, 0.75)) if l > 0.035 else ((0.0, 1.0),)):
            p = a + (b - a) * s
            basn(g, p, tl if i != 2 or s else 1.35, math.degrees(math.atan2(*(b - a)[::-1])), star=s == 0.0)
    basn(g, (0.0605, -0.006), 1.75, 90, star=True, chasy=True)
    # дворец, Сенат, соборы, Иван Великий
    g.box((-0.028, -0.024, 0.0095), (0.044, 0.013, 0.019), ZHEL, None, ch=0.0008), g.box((-0.028, -0.024, 0.0205), (0.046, 0.015, 0.003), ZELK, None, ch=0.001)
    g.prism([(-0.050, -0.031), (-0.006, -0.031), (-0.006, -0.017), (-0.050, -0.017)], 0.019, 0.022, ZELK) if False else None
    g.box((0.034, 0.006, 0.009), (0.026, 0.026, 0.018), ZHEL, R_("z", 12), ch=0.0008), g.box((0.034, 0.006, 0.0195), (0.028, 0.028, 0.003), ZELK, R_("z", 12), ch=0.001)
    g.lathe([(0.0062, 0.018), (0.0062, 0.026), (0, 0.032)], ZELK, R_("z", 12) @ T_(0.034, 0.006, 0), 20)
    for x, y, s in ((0.004, -0.016, 1.0), (0.013, 0.004, 0.85)):
        g.box((x, y, 0.009 * s), (0.013 * s, 0.013 * s, 0.018 * s), BELK, None, ch=0.0006)
        for a, b, k in ((0, 0, 1.25), (-0.38, -0.38, 0.8), (0.38, -0.38, 0.8), (-0.38, 0.38, 0.8), (0.38, 0.38, 0.8)):
            g.lathe([(0.0022 * k * s, 0.018 * s), (0.0022 * k * s, 0.0225 * s)], BELK, T_(x + a * 0.011 * s, y + b * 0.011 * s, 0), 12)
            kupol(g, (x + a * 0.011 * s, y + b * 0.011 * s, 0.0225 * s), 0.0031 * k * s, ZOLK)
    g.lathe([(0.0052, 0), (0.0052, 0.030), (0.0042, 0.031), (0.0042, 0.044), (0.0034, 0.045), (0.0034, 0.050)], BELK, T_(0.022, -0.020, 0), 20)
    kupol(g, (0.022, -0.020, 0.050), 0.0044, ZOLK)
    # собор на площади: восемь пёстрых глав вокруг шатра
    x0, y0 = 0.083, -0.040
    g.lathe([(0.0125, 0), (0.0125, 0.008), (0.010, 0.010)], KRAS, T_(x0, y0, 0), 8, 10)
    P = [mat2(a, b, c, "28182c", "ffffff", b, hard=0, hiw=0.8, line=0.35) for a, b, c in (("6ce0a0", "2c9c70", "124444"), ("ffd060", "dc8c2c", "6c3424"), ("70a8ff", "3060c8", "162860"), ("ff7c6c", "c83c44", "581c34"))]
    for i in range(8):
        a, k = 2 * pi * i / 8, (1.0 if i % 2 else 0.72)
        p = (x0 + 0.0105 * cos(a), y0 + 0.0105 * sin(a))
        g.lathe([(0.0030 * k, 0), (0.0030 * k, 0.020 * k), (0.0024 * k, 0.021 * k)], KRAS if i % 2 else BELK, T_(*p, 0), 12)
        kupol(g, (*p, 0.0205 * k), 0.0040 * k, P[i % 4])
    g.lathe([(0.0042, 0), (0.0042, 0.024), (0.0012, 0.040)], KRAS, T_(x0, y0, 0), 12, 40), kupol(g, (x0, y0, 0.039), 0.0021, ZOLK)
    g.box((0.098, 0.004, 0.0075), (0.016, 0.052, 0.015), ZHEL, None, ch=0.0008), g.box((0.098, 0.004, 0.0162), (0.012, 0.050, 0.003), STEKG, None, ch=0.0012)
    return g.done()


def basn(g, p, k, a, star=False, chasy=False):
    """Башня стены: два яруса, зелёный шатёр, звезда."""
    M = T_(*p, 0) @ R_("z", a)
    s = 0.0088 * min(k, 1.35)
    z = 0.019 * k
    g.box((0, 0, z / 2), (s, s, z), KRAS, M)
    for i in range(4):
        for e in (-1, 1):
            c, d = ((e, -1), (e, 1), (-1, e), (1, e))[i]
            g.box((c * s * 0.42, d * s * 0.42, z + 0.0012), (s * 0.2, s * 0.2, 0.0024), KRAS, M)
    g.box((0, 0, z + 0.0035 * k), (s * 0.66, s * 0.66, 0.0075 * k), KRAS, M)
    if chasy:
        for e in (0, 90, 180, 270):
            g.lathe([(0.0026, 0), (0, 0.0002)], BELK, M @ T_(0, 0, z + 0.0035 * k) @ R_("z", e) @ T_(0, -s * 0.34, 0) @ R_("x", 90), 20)
            g.lathe([(0.0030, 0), (0.0030, 0.0003), (0.0025, 0.0004)], ZOLK, M @ T_(0, 0, z + 0.0035 * k) @ R_("z", e) @ T_(0, -s * 0.34, 0) @ R_("x", 90), 20)
    z2 = z + 0.0072 * k
    g.lathe([(s * 0.50, z2), (s * 0.20, z2 + 0.0085 * k), (s * 0.05, z2 + 0.0165 * k)], ZELK, M @ R_("z", 45), 4, 10)
    if star:
        g.lathe([(0, z2 + 0.0150 * k), (0.0016 * k, z2 + 0.0180 * k), (0, z2 + 0.0210 * k)], lum("ff4c5c", 0.9), M, 5, 10)


def vysotka(g, x, y, k=1.0, a=0.0, m=None):
    """Сталинская высотка: ярусы, угловые башенки, шпиль."""
    M = T_(x, y, 0) @ R_("z", a) @ S_(k)
    m = m or ZHEL
    for w, z0, z1 in ((0.040, 0, 0.014), (0.026, 0.014, 0.030), (0.017, 0.030, 0.050), (0.010, 0.050, 0.060)):
        g.box((0, 0, (z0 + z1) / 2), (w, w * 0.62, z1 - z0), m, M, ch=0.0005)
        for ex in (-1, 1):
            for ey in (-1, 1):
                g.lathe([(0.0016, z1 - 0.004), (0.0016, z1 + 0.002), (0, z1 + 0.0055)], BELK, M @ T_(ex * w * 0.44, ey * w * 0.27, 0), 8)
        for i in range(int(w / 0.0036)):
            g.box((-w / 2 + 0.0018 + 0.0036 * i, -w * 0.31 - 0.0002, (z0 + z1) / 2), (0.0011, 0.0007, (z1 - z0) * 0.84), mat2("8c88b0", "605c88", "2c2a50", "141230", "ffffff", "706c9c", hard=0, line=0), M)
    g.lathe([(0.0042, 0.060), (0.0026, 0.068), (0.0009, 0.073), (0.0007, 0.090), (0, 0.092)], ZOLK, M, 12)


def siti():
    """Сити: семь стеклянных башен, одна витая."""
    g = Geo()
    x0, y0 = -0.332, -0.005
    for x, y, w, h, m in ((-0.026, 0.012, 0.0155, 0.128, STEKT), (-0.008, 0.026, 0.0135, 0.108, STEKG), (0.028, -0.004, 0.0145, 0.098, STEKG), (-0.024, -0.022, 0.0150, 0.090, STEKG), (0.022, 0.026, 0.0140, 0.082, STEKT)):
        for i in range(3):
            k = 1 - 0.14 * i
            z0, z1 = h * (0, 0.62, 0.86)[i], h * (0.62, 0.86, 1.0)[i]
            g.box((x0 + x, y0 + y, (z0 + z1) / 2), (w * k, w * k, z1 - z0), m, None, ch=0.0007)
        for j in range(int(h / 0.0078)):
            z = 0.0078 * (j + 0.7)
            k = 1.0 if z < h * 0.62 else 0.86 if z < h * 0.86 else 0.72
            g.box((x0 + x, y0 + y, z), (w * k + 0.0003, w * k + 0.0003, 0.0010), CHERG)
    n = 30  # витая
    for i in range(n):
        g.box((0, 0, 0.0018 + 0.0036 * i), (0.0135, 0.0135, 0.0030), STEKG if i % 6 else STEKT, T_(x0 + 0.004, y0 - 0.014, 0) @ R_("z", 5.2 * i) @ S_(1 - 0.006 * i, 1 - 0.006 * i, 1))
    a = np.linspace(-1.1, 1.1, 14)  # «парус»
    P = [(x0 + 0.040 + 0.010 * cos(b) - 0.006, y0 + 0.012 + 0.016 * sin(b)) for b in a]
    P += [(x - 0.007, y) for x, y in P[::-1]]
    g.prism(P, 0, 0.074, STEKG)
    return g.done()


CHERG = mat2("38406c", "20264a", "0a0d22", "04050e", "a8b8f0", "384078", hard=0, hiw=0.6, line=0)


def primety():
    g = Geo()
    for x, y, k, a, m in ((-0.300, -0.380, 1.55, 30, None), (0.150, -0.075, 1.0, -30, None), (-0.185, 0.075, 0.95, 15, None), (0.172, 0.150, 0.85, 40, None), (-0.168, -0.040, 0.95, -10, None), (0.140, 0.205, 0.75, 20, None)):
        vysotka(g, x, y, k, a, m)
    for sx in (-1, 1):  # крылья университета
        g.box((sx * 0.044, 0.004, 0.012), (0.034, 0.016, 0.024), ZHEL, T_(-0.300, -0.380, 0) @ R_("z", 30), ch=0.0006)
    # Лужники: чаша
    M = T_(-0.248, -0.222, 0) @ S_(1.12, 0.92, 1)
    g.lathe([(0.033, 0), (0.034, 0.012), (0.031, 0.0165), (0.018, 0.0135), (0.0175, 0.0128), (0.022, 0.006), (0.017, 0.0022), (0, 0.0020)], BELK, M, 60, 40)
    g.lathe([(0.0125, 0.0024), (0, 0.0026)], ZELK, M, 32)
    for i in range(30):
        b = 2 * pi * i / 30
        g.tube([(0.0342 * cos(b), 0.0342 * sin(b), 0.001), (0.0342 * cos(b), 0.0342 * sin(b), 0.0125)], 0.0005, ZHEL, 5, M)
    # телебашня
    g.lathe([(0.0088, 0), (0.0058, 0.010), (0.0034, 0.036), (0.0026, 0.092), (0.0054, 0.095), (0.0056, 0.101), (0.0048, 0.107), (0.0022, 0.110), (0.0016, 0.128), (0.0010, 0.130), (0.0008, 0.165), (0, 0.168)], BELK, T_(0.062, 0.545, 0) @ S_(1.12), 20)
    # мосты
    for i in (190, 214, 236, 262, 300):
        i = min(i, len(RP) - 3)
        p, d = RP[i], RP[i + 1] - RP[i - 1]
        M = T_(*p, 0) @ R_("z", math.degrees(math.atan2(d[1], d[0])) + 90)
        g.box((0, 0, 0.0052), (0.044, 0.0075, 0.0016), BELK, M)
        for s in (-1, 1):
            g.tube([(-0.020, s * 0.0036, 0.005), (-0.010, s * 0.0036, 0.0105), (0, s * 0.0036, 0.0122), (0.010, s * 0.0036, 0.0105), (0.020, s * 0.0036, 0.005)], 0.0007, STEKG, 6, M)
    return g.done()


def listva():
    """Деревья: шарики губки в парках и вдоль бульваров — (краска, точка, радиус)."""
    q = rnd(33)
    L = []
    for x, y, a, b in PARKI:
        for _ in range(int(9000 * a * b)):
            u, r = q.uniform(0, 2 * pi), math.sqrt(q.random()) * 0.92
            p = (x + a * r * cos(u), y + b * r * sin(u))
            if max(abs(p[0]), abs(p[1])) < H2 - 0.01 and dreki(np.array([p[0]]), np.array([p[1]]))[0] > 0.022:
                s = q.uniform(0.0042, 0.0074)
                L.append((LISM[int(q.integers(0, 3))], (*p, s * 0.8), s))
    for a in np.linspace(-0.3, pi + 0.3, 64):  # бульвары
        for e in (-0.0085, 0.0085):
            L.append((LISM[int(q.integers(0, 3))], ((KOLCA[0] + e) * cos(a), (KOLCA[0] + e) * sin(a), 0.0030), 0.0036))
    for s in (-1, 1):  # площадь перед клубом
        for i in range(7):
            L.append((LISM[i % 3], (SITE[0] + s * 0.074, SITE[1] - 0.045 + 0.015 * i, 0.0052), 0.0062))
    return L


def klub():
    """Новый клуб: чёрный куб с неоновыми рёбрами и вывеской. Ноль — середина низа; 0,120 × 0,084 × 0,084."""
    g = Geo()
    w, d, h = 0.120, 0.084, 0.080
    rbox(g, (0, 0, 0.003), (w + 0.012, d + 0.012, 0.006), 0.001, FER, n=1)
    rbox(g, (0, 0, h / 2 + 0.004), (w, d, h), 0.0022, KLUBM, n=2)
    for i in range(9):  # вертикальные рёбра фасада
        x = -w / 2 + 0.010 + i * (w - 0.020) / 8
        g.box((x, -d / 2 - 0.0008, 0.018), (0.0014, 0.0022, 0.026), FER)
    g.box((0, -d / 2 - 0.0012, 0.0135), (0.030, 0.0026, 0.019), FER), g.box((0, -d / 2 - 0.0026, 0.0125), (0.024, 0.0008, 0.015), lum("ffd890", 1.0))
    g.box((0, -d / 2 - 0.0032, 0.0125), (0.0008, 0.0006, 0.015), FER)
    rbox(g, (0, -d / 2 - 0.010, 0.0245), (0.040, 0.020, 0.0020), 0.0005, FER, n=1)
    g.box((0, 0.012, h + 0.009), (0.050, 0.030, 0.010), FER, None, ch=0.001)
    for x in (-0.034, 0.036):
        g.lathe([(0.007, h + 0.004), (0.007, h + 0.012), (0.005, h + 0.0135), (0, h + 0.0135)], FER, T_(x, 0.014, 0), 20)
    n = Geo()  # неон: рёбра и вывеска
    r = 0.0011
    X, Y, Z0, Z1 = w / 2 + 0.0006, d / 2 + 0.0006, 0.007, h + 0.0045
    for a, b in (((-X, -Y, Z1), (X, -Y, Z1)), ((X, -Y, Z1), (X, Y, Z1)), ((X, Y, Z1), (-X, Y, Z1)), ((-X, Y, Z1), (-X, -Y, Z1)), ((-X, -Y, Z0), (-X, -Y, Z1)), ((X, -Y, Z0), (X, -Y, Z1)), ((X, Y, Z0), (X, Y, Z1))):
        n.tube([a, tuple((np.array(a) + b) / 2), b], r, NEOR, 8)
    n.box((0, -d / 2 - 0.0206, 0.0245), (0.040, 0.0008, 0.0012), NEOG)
    text3("НОВЫЙ", BLACK(), 0.0185, 0.0026, NEOR, NEOR, 0.03, T_(0, -d / 2 - 0.0036, 0.0600), n)
    text3("КЛУБ", BLACK(), 0.0185, 0.0026, NEOR, NEOR, 0.03, T_(0, -d / 2 - 0.0036, 0.0345), n)
    f = Geo()  # тот же неон погашен
    text3("НОВЫЙ", BLACK(), 0.0185, 0.0026, FER, FER, 0.03, T_(0, -d / 2 - 0.0036, 0.0600), f)
    text3("КЛУБ", BLACK(), 0.0185, 0.0026, FER, FER, 0.03, T_(0, -d / 2 - 0.0036, 0.0345), f)
    return g.done(), n.done(), f.done()


def bukvy():
    """«МОСКВА» большими буквами на краю стола: каждая буква отдельно, погашенная и горящая."""
    fn = skia.Font(BLACK(), 100)
    s = yaz.T("МОСКВА")
    k = 0.150 / abs(fn.getMetrics().fCapHeight)
    W_ = [w * k for w in fn.getWidths(fn.textToGlyphs(s))]
    tr = 0.018
    x = -(sum(W_) + tr * (len(s) - 1)) / 2
    L = []
    for ch, w in zip(s, W_):
        M = T_(x + w / 2, 0, 0)
        L.append((text3(ch, BLACK(), 0.150, 0.040, FER, FER, 0, M).done(), text3(ch, BLACK(), 0.150, 0.040, lum("ffe2a0", 1.0), ZOLK, 0, M).done(), x + w / 2))
        x += w + tr
    return L


def komnata(tx):
    """Стол, стена с листами, лампа, тубус с чертежами, чашка, линейка, нож."""
    g = Geo()
    rbox(g, (0, 0.02, ZT - 0.028), (2.36, 2.36, 0.056), 0.012, STOLM, n=2, uv=rect(tx, "доска"))
    KY = -1.06  # перед комода
    rbox(g, (0, 0.0, (ZT - 0.056 + 0.09) / 2), (2.16, 2.12, ZT - 0.056 - 0.09), 0.010, RAMA, n=1)
    g.box((0, 0.02, 0.045), (2.04, 2.0, 0.09), FER)
    zs = np.linspace(0.105, ZT - 0.066, 5)
    for j in range(4):
        for i in (-1, 1):
            x, z, w_, h_ = i * 0.535, (zs[j] + zs[j + 1]) / 2, 1.045, zs[1] - zs[0] - 0.014
            x_, y_, u_, v_ = rect(tx, "доска")
            rbox(g, (0, 0, 0), (w_, h_, 0.022), 0.006, STOLM, T_(x, KY - 0.006, z) @ R_("x", 90), n=2, uv=(x_, y_ + v_ * (0.17 * (j % 3) + 0.02), u_, v_ * 0.14))
            rbox(g, (x, KY - 0.021, z + 0.022), (0.150, 0.006, 0.040), 0.002, ZOLK, n=1)
            g.box((x, KY - 0.0246, z + 0.022), (0.130, 0.0012, 0.026), BELK)
            for k in range(3):
                g.box((x - 0.010 * k, KY - 0.0256, z + 0.030 - 0.008 * k), (0.090 - 0.022 * k, 0.0008, 0.0026), FER)
            g.tube([(x - 0.055, KY - 0.018, z - 0.030), (x - 0.050, KY - 0.036, z - 0.040), (x, KY - 0.040, z - 0.043), (x + 0.050, KY - 0.036, z - 0.040), (x + 0.055, KY - 0.018, z - 0.030)], 0.0055, ZOLK, 10)
    x, y, w, h = rect(tx, "доска")  # пол
    for i in range(-2, 2):
        for k in range(-3, 2):
            g.face([(1.5 * i, 1.5 * k, 0.006), (1.5 * i + 1.5, 1.5 * k, 0.006), (1.5 * i + 1.5, 1.5 * k + 1.5, 0.006), (1.5 * i, 1.5 * k + 1.5, 0.006)], POLM, [(x, y + h), (x, y), (x + w, y), (x + w, y + h)] if (i + k) % 2 else [(x + w, y), (x + w, y + h), (x, y + h), (x, y)])
    # рама и плита
    rbox(g, (0, 0, ZT + 0.029), (2 * H2 + 0.05, 2 * H2 + 0.05, 0.058), 0.006, RAMA, n=2)
    x, y, w, h = rect(tx, "основа")
    g.face([(-H2, -H2, ZM), (H2, -H2, ZM), (H2, H2, ZM), (-H2, H2, ZM)], OSN, [(x, y + h), (x + w, y + h), (x + w, y), (x, y)])
    # стена
    x, y, w, h = rect(tx, "кирпич")
    g.face([(-2.0, 1.95, 0.55), (2.0, 1.95, 0.55), (2.0, 1.95, 3.35), (-2.0, 1.95, 3.35)], KIRP, [(x, y + h), (x + w, y + h), (x + w, y), (x, y)])
    for nm, px, pz, k, a in (("план0", -0.62, 1.72, 0.0100, -1.5), ("план1", 0.42, 1.82, 0.0098, 1.2), ("план2", 0.38, 1.20, 0.0080, -1.0), ("план1", -0.68, 1.12, 0.0070, 2.0)):
        M = T_(px, 1.93, pz) @ R_("y", a)
        x, y, w, h = rect(tx, nm)
        a_, b_ = 42 * k, 30 * k
        g.face([(-a_, 0, -b_), (a_, 0, -b_), (a_, 0, b_), (-a_, 0, b_)], LISTM, [(x, y + h), (x + w, y + h), (x + w, y), (x, y)], M)
        for sx in (-1, 1):
            g.lathe([(0.010, 0), (0.012, 0.006), (0.006, 0.012), (0, 0.013)], KRAS, M @ T_(sx * (a_ - 0.02), 0, b_ - 0.02) @ R_("x", 90), 14)
    # лампа на длинной ноге
    B = np.array([-1.02, 0.98, ZT])
    g.lathe([(0.09, 0), (0.09, 0.014), (0.02, 0.024), (0, 0.024)], FER, T_(*B), 40)
    A1, A2 = B + [0.06, -0.06, 0.62], B + [0.42, -0.34, 0.94]
    g.tube([tuple(B + [0, 0, 0.02]), tuple((B + A1) / 2), tuple(A1)], 0.010, FER, 12), g.tube([tuple(A1), tuple((A1 + A2) / 2), tuple(A2)], 0.010, FER, 12)
    g.lathe([(0.018, -0.018), (0.018, 0.018)], ZOLK, T_(*A1) @ R_("x", 90), 18)
    Q = T_(*A2) @ R_("z", 40) @ R_("y", 24)
    g.lathe([(0.020, 0.03), (0.030, 0.01), (0.105, -0.115), (0.108, -0.120), (0.100, -0.116), (0.026, 0.004)], KRAS, Q, 48, 40)
    g.lathe([(0.0, -0.100), (0.040, -0.098), (0.030, -0.050)], lum("fff0c0", 1.0), Q, 28)
    # тубус с рулонами
    c = np.array([0.99, 1.00, ZT])
    g.lathe([(0.085, 0), (0.088, 0.30), (0.082, 0.302), (0.080, 0.02), (0, 0.02)], FER, T_(*c), 40)
    q = rnd(2)
    for i in range(7):
        a, r = 2 * pi * i / 7, 0.045
        M = T_(*(c + [r * cos(a), r * sin(a), 0.03])) @ R_("x", q.uniform(-7, 7)) @ R_("y", q.uniform(-7, 7))
        l = q.uniform(0.52, 0.74)
        g.lathe([(0.020, 0), (0.020, l), (0.016, l), (0.015, l - 0.05), (0, l - 0.05)], (BELK, LISM[0], BELK, STEKG)[i % 4], M, 22)
    for i, (x, y, a, l, r) in enumerate(((0.35, 1.03, 8, 0.70, 0.022), (0.30, 1.09, 3, 0.62, 0.020), (-0.42, 1.04, -5, 0.55, 0.020))):
        g.lathe([(r * 0.7, -l / 2 + 0.03), (r * 0.72, -l / 2), (r, -l / 2), (r, l / 2), (r * 0.72, l / 2), (r * 0.7, l / 2 - 0.03)], BELK, T_(x, y, ZT + r) @ R_("z", a) @ R_("y", 90), 28)
        g.lathe([(r + 0.0012, -0.012), (r + 0.0012, 0.012)], KRAS, T_(x, y, ZT + r) @ R_("z", a) @ R_("y", 90), 28)
    # спереди: линейка, нож, обрезки
    rbox(g, (0.62, -1.02, ZT + 0.002), (0.42, 0.038, 0.004), 0.001, ZOLK, R_("z", 0), n=1)
    for i in range(41):
        g.box((0.42 + 0.01 * i, -1.008, ZT + 0.0043), (0.0008, 0.012 if i % 5 else 0.018, 0.0004), FER)
    rbox(g, (-0.66, -1.04, ZT + 0.007), (0.15, 0.022, 0.014), 0.005, KRAS, T_(-0.66, -1.04, 0) @ R_("z", 24) @ T_(0.66, 1.04, 0), n=2)
    for i in range(9):
        a = q.uniform(0, 180)
        M = T_(q.choice([-1, 1]) * q.uniform(0.55, 1.0), -1.0 + q.uniform(-0.05, 0.05), ZT + 0.0015 + 0.0006 * i) @ R_("z", a)
        g.box((0, 0, 0), (q.uniform(0.02, 0.05), q.uniform(0.008, 0.02), 0.002), BELK, M)
    return g.done()


def init():
    if "pl" in _K:
        return _K
    D = _K
    tx = Tex(4096, 8192)
    tx.add("основа", 164, 164, osnova_, 22)
    for j in range(FN):
        tx.add(f"ф{j}", 24, 16, fasad(j), 14), tx.add(f"о{j}", 24, 16, okna(j), 14)
    for j in range(RN):
        tx.add(f"к{j}", 10, 10, krysha(j), 12)
    tx.add("кирпич", 400, 280, kirpich, 3.4)
    for v in range(3):
        tx.add(f"план{v}", 84, 60, lambda c, v=v: plan(c, v), 8)
    tx.add("доска", 24, 24, doska_, 42)
    D["tx"] = tx
    D["дома"], D["окна"], D["число"] = doma(tx)
    D["кремль"], D["сити"], D["приметы"] = kreml(), siti(), primety()
    D["комната"], D["буквы"], D["клуб"] = komnata(tx), bukvy(), klub()
    D["листва"] = listva()
    n = len(RP)
    d = np.gradient(RP, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    e = np.stack([-d[:, 1], d[:, 0]], 1) * 0.0135
    V = np.zeros((2 * n, 3))
    V[0::2, :2], V[1::2, :2], V[:, 2] = RP - e, RP + e, 0.0012
    V[:, :2] = np.clip(V[:, :2], -H2 + 0.001, H2 - 0.001)
    i = np.arange(n - 1) * 2
    q = np.sin(np.arange(2 * n) * 0.9) * 0.05
    N = _n(np.stack([q, np.cos(np.arange(2 * n) * 1.7) * 0.05, np.ones(2 * n)], 1))
    g = Geo()
    g.add(V, np.concatenate([np.stack([i, i + 2, i + 3], 1), np.stack([i, i + 3, i + 1], 1)]), VODM, N)
    D["река"] = g.done()
    # дороги светом: кольца в обе стороны от площадки и проспекты от центра
    D["пути"] = []
    for k in range(4):
        P = koltso(k)
        if k == 0:
            h = len(P) // 2
            D["пути"] += [(P[:h + 1], 0.0036, 0.30), (P[::-1][:h + 1], 0.0036, 0.30)]
        else:
            h = len(P) // 2
            t0 = abs(KOLCA[k] - 0.2) * 0.75
            D["пути"] += [(P[: h + 1], 0.0050 + 0.0012 * (k == 3), t0), (P[::-1][: h + 1], 0.0050 + 0.0012 * (k == 3), t0)]
    for a in RADI:
        P = np.array([(r * cos(a + 0.10 * sin(r * 6 + a)), r * sin(a + 0.10 * sin(r * 6 + a))) for r in np.linspace(0.10, 1.2, 60)])
        P = P[(np.abs(P) < H2 - 0.004).all(1)]
        D["пути"].append((P, 0.0030, 0.12))
    im, skp = gorod7.moskva(2.0, False)
    p = Place(tx.done(), np.full((64, 64, 3), 26, "u1"), (-16.0, 16.0, 2.0), im, np.array(skp, "f8"), L=(-0.62, -0.30, 0.72), fog=(30, 24, 66, 30.0, 90.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-10.0, 10.0, 256 / 20.0, 1.0), wet=0.0, hgt=3.0, dark=0.4)
    p.tn = np.array([0.92, 0.84, 0.94, 1.0, 0.5])
    p.EV = S11.okruzhenie()
    D["pl"] = p
    return D


_n = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)
MM = T_(0, 0, ZM)


def gorod(X, t, V=None, klb=None, neon=False, bukv=None, tr=None):
    """Собрать макет. V — когда пошла волна огней; klb — место куба или None; bukv — когда зажигаются буквы; tr — когда макет вздрогнул."""
    D = init()
    X.add(D["комната"]).add(D["река"], MM)
    n = t - tr if tr is not None else -1
    j = 0.0035 * abs(sin(n * 34)) * exp(-n * 13) if n > 0 else 0.0
    for nm in ("дома", "кремль", "сити", "приметы"):
        X.add(D[nm], MM @ T_(0, 0, j if nm == "дома" else 0.6 * j))
    for m, p, r in D["листва"]:
        X.ball(m, (p[0], p[1], p[2] + ZM), r)
    if V is not None and t > V:
        for P, w, d in D["пути"]:
            k = io_(t, V + d, V + d + 0.42)
            if k > 0.02:
                X.add(ribbon(P, np.full(len(P), w), k, OGNI, 0.0022), MM)
        for r, g in D["окна"]:
            if t > V + 0.05 + 0.42 * r:
                X.add(g, MM)
        for x, y, z, r, i in D["огоньки"]:  # огни города сверху
            e = t - V - 0.06 - 0.42 * r
            if e > 0:
                X.ball(OGT[i], (x, y, z + ZM), 0.0027 * min(1.0, e * 8) * (1.35 if i == 3 else 1.0))
        q = rnd(6)
        for i in range(170):  # машины по кольцам
            k, s, u0, v = 1 + i % 3, 1 if i % 2 else -1, q.random(), q.uniform(0.020, 0.034)
            P = _K.setdefault(("к", k), koltso(k))
            u = ((u0 + s * v * (t - V) / KOLCA[k]) % 1.0) * (len(P) - 1)
            a, f = int(u), u % 1
            p = P[a] * (1 - f) + P[min(a + 1, len(P) - 1)] * f
            c = p * (1 + 0.0045 * s / KOLCA[k])
            if t > V + 0.4 * abs(KOLCA[k] - 0.2) + 0.4:
                X.ball(FARA if s > 0 else STOP, (c[0], c[1], ZM + 0.0045), 0.0024)
    if klb is not None:
        a, b, c = D["клуб"]
        X.add(a, klb).add(b if neon else c, klb)
        if neon:
            p = (klb @ np.array([0, -0.10, 0.06, 1]))[:3]
            X.light(tuple(p), "ff5cc0", 0.30, 1.1), X.light(tuple(p + [0, 0.12, 0.10]), "ff70d0", 0.34, 0.8)
    for i, (a, b, x) in enumerate(D["буквы"]):
        on = bukv is not None and t > bukv + 0.055 * i
        X.add(b if on else a, T_(0, -1.00, ZT))
        if on:
            X.light((x, -1.10, ZT + 0.10), "ffc870", 0.30, 0.8)
    w = io_(t, V, V + 0.5) if V is not None else 0.0
    X.light((-0.72, 0.42, ZT + 0.95), "ffd49a", 1.9, 1.35 - 0.75 * w, (0.45, -0.38, -0.80), 0.20)
    X.light((0.9, -0.9, ZT + 0.9), "7c8cff", 1.8, 0.45), X.light((0.2, 1.4, ZT + 0.8), "ffb080", 1.6, 0.7)
    X.light((0, -1.7, 0.75), "ffb890", 1.5, 0.5)
    if klb is None and tr is not None:  # куда встанет клуб: мигающая разметка
        g = Geo()
        a, b = 0.064, 0.046
        P = [(-a, -b), (a, -b), (a, b), (-a, b)]
        for i in range(4):
            p, q_ = np.array(P[i]), np.array(P[(i + 1) % 4])
            m = 11 if i % 2 == 0 else 8
            for k in range(m):
                c = p + (q_ - p) * (k + 0.5) / m
                L = np.abs(q_ - p) / m * 0.55 + 0.0022
                g.box((SITE[0] + c[0], SITE[1] + c[1], 0.0016), (L[0], L[1], 0.0010), NEOR)
        if int(t * 7) % 5 or tr - t < 0.3:
            X.add(g.done(), MM)
    p = Place.__new__(Place)
    p.__dict__.update(D["pl"].__dict__)
    p.tn = D["pl"].tn * np.array([1 - 0.26 * w, 1 - 0.26 * w, 1 - 0.18 * w, 1, 1])
    _K["pl_"] = p
    return D
