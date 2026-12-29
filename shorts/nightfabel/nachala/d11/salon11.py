"""Салон купе, слой d11: панель с руками часовщика — кожа, строчка, хром; задний диван в стёжку ромбом; сумка с деньгами, которая его проминает.
Метры, машина в нуле: x вправо, вперёд +y, водитель слева, глаз водителя около (−0.36, −0.30, 1.17)."""
from forma import *
import yaz
import json, os
import cv2
import stol11 as S11
import sumka as SU, dengi as DG
import mixkit as MX

_K = {}
KOGN = mat2("ffffff", "e0b4a4", "54344c", "1c0c14", "ffe6c4", "9c5a50", hard=0, tex=1, hiw=0.55, line=0.22)
KOGT = mat2("ffffff", "d8aca4", "4c3048", "14080e", "ffd8b0", "744048", hard=0, tex=1, hiw=0.50, line=0.30)
SIDK = mat2("ffffff", "bcb4d0", "4c4668", "0c0a18", "dfe0ff", "4c4870", hard=0, tex=1, hiw=0.42, line=0.10)  # кожа дивана: тёмная, спокойная
SIDT = mat2("565066", "3a3650", "181628", "08060e", "b4b0dc", "343050", hard=0, hiw=0.45, line=0.22)  # кант и бока дивана
TEMN = mat2("ffffff", "b8b8d8", "484870", "060610", "b8bce8", "34386c", hard=0, tex=1, hiw=0.55, line=0.28)
PLAS = mat2("3c3e58", "20223a", "0a0a18", "040408", "a8b0e0", "2c305c", hard=0, hiw=0.55, line=0.35, ref=0.05)
ROYAL = mat2("2c2c44", "14142a", "060610", "030306", "ffffff", "2c3468", hard=0, hiw=1.0, line=0.30, ref=0.22)
HROM = mat2("f0f4ff", "a4b0d4", "3c4674", "10142c", "ffffff", "8c9cd8", hard=0, hiw=1.0, line=0.35, ref=0.30)
NIT = mat2("ffdca8", "d8a478", "704c50", "2c1820", "fff4dc", "b08070", hard=0, hiw=0.2, line=0)
POTOL = mat2("ffffff", "b8b8d8", "484870", "0c0c1c", "d8d4f0", "4c4c7c", hard=0, tex=1, hiw=0.0, line=0.25)
KOVER = mat2("ffffff", "b0b0d0", "404068", "08080f", "a8a8d0", "34365c", hard=0, tex=1, hiw=0.0, line=0.10)
REMEN = mat2("ffffff", "b8b8d8", "4c4c74", "06070f", "b4bce8", "383e6c", hard=0, tex=1, hiw=0.25, line=0.35)
KNOPR = mat2("ff7058", "d83c34", "641420", "24080e", "ffd8c8", "b84040", hard=0, hiw=0.7, line=0.4)
KAPOT = mat2("4c64c8", "26388c", "0c1440", "04081c", "e0e8ff", "3c54b8", hard=0, hiw=1.0, line=0.35, ref=0.30)
YARL = mat2("ffffff", "c8b4cc", "5c4870", "1c1028", "ffe8c8", "8c78a8", hard=0, tex=1, hiw=0.55, line=0.35)  # ярлык на сумке
YARK = mat2("5c2c64", "381844", "1c0a28", "0c0414", "e8b4d8", "6c5088", hard=0, hiw=0.7, line=0.5)
BIRK = mat2("ffffff", "e8dcd4", "80708c", "2c2440", "ffffff", "b4a4b4", hard=0, tex=1, hiw=0.1, line=0.35)
LINIA = lum("ffb868", 0.75)
EKRS = lum("ffffff", 0.50, tex=1)
BW, BH = 1.24, 0.62  # спинка дивана
CW, CD = 1.24, 0.56  # подушка: ширина и длина по обивке
SX, SY = -0.06, -1.235  # где стоит сумка


# ------------------------------------------------------------ рисунки
def zerno(w, h, shag, seed, lo=0.80, big=0.10):
    """Зерно кожи: бугорки между тонкими складками."""
    q = np.random.default_rng(seed)
    a = np.full((h, w), 255, "u1")
    k = int(w * h / shag**2)
    a[q.integers(0, h, k), q.integers(0, w, k)] = 0
    d = cv2.distanceTransform(a, cv2.DIST_L2, 5) / (0.95 * shag)
    b = cv2.GaussianBlur(np.clip(1 - d, 0, 1).astype("f4"), (0, 0), 0.8) ** 0.6
    return np.clip(lo + (1 - lo) * b + big * (scr(w, h, seed, 160, 4) - 0.5) * 2, 0, 1)


KC = dict(д="453f4e", к="b9683e", т="80462f", ч="4a4a68", п="7c7896", о="3e3c56", р="44486a", б="ffffff")  # коньяк, тёмный коньяк, чёрная кожа, потолок, ковёр, ремень


def kart(a, w, h, col="ffffff"):
    """Массив 0…1 → рисунок w × h цвета col."""
    a = np.asarray(a, "f4")
    a = np.dstack([a] * 3) if a.ndim == 2 else a
    a = np.clip(a * [int(col[i : i + 2], 16) for i in (0, 2, 4)], 0, 255).astype("u1")
    im = skia.Image.fromarray(np.dstack([a, np.full(a.shape[:2], 255, "u1")]).copy(), colorType=skia.kRGBA_8888_ColorType)
    return lambda c: c.drawImageRect(im, skia.Rect.MakeWH(w, h), skia.SamplingOptions(skia.FilterMode.kLinear))


def romb(w, h, nx, ny, k, seed):
    """Стёганая обивка: зерно, тёмный шов ромбом, по бокам шва светлые стежки."""
    fon = kart(zerno(int(w * k), int(h * k), 9, seed), w, h, KC["к"])

    def f(c):
        fon(c)
        dx, dy = w / nx, h / ny
        c.save(), c.clipRect(skia.Rect.MakeWH(w, h))
        n = nx + ny + 2
        for s in (-1, 1):
            for i in range(-n, n):
                # x/dx + s·y/dy = i, отсчёт от середины
                A = [(w / 2 + (i - s * v / dy) * dx, h / 2 + v) for v in (-h / 2 - 0.05, h / 2 + 0.05)]
                for q, al, b, col in ((0.020, 0.30, 0.006, "2c1018"), (0.005, 0.75, 0.0, "1c0a10")):
                    c.drawLine(*A[0], *A[1], pt(col, al, q, blur=b) if b else pt(col, al, q))
                L = math.hypot(dx, dy)
                nrm = (dy / L, s * dx / L)
                for e in (-1, 1):
                    p = pt("fff0d0", 0.85, 0.0022)
                    p.setPathEffect(skia.DashPathEffect.Make([0.0075, 0.0045], 0))
                    o = 0.0058 * e
                    c.drawLine(A[0][0] + nrm[0] * o, A[0][1] + nrm[1] * o, A[1][0] + nrm[0] * o, A[1][1] + nrm[1] * o, p)
        c.restore()

    return f


def tkan(w, h, k, seed, amp=0.35, col="ffffff"):
    q = np.random.default_rng(seed)
    a = q.random((int(h * k), int(w * k))).astype("f4")
    return kart(1 - amp * cv2.GaussianBlur(a, (0, 0), 0.7), w, h, col)


def lentar(c):
    """Ремень 0,5 × 0,05: ёлочка и кромка."""
    c.drawRect(skia.Rect.MakeWH(0.5, 0.05), pt(KC["р"]))
    for i in range(200):
        x = i * 0.0025
        c.drawLine(x, 0, x + 0.012, 0.025, pt("1c2038", 0.65, 0.0008)), c.drawLine(x + 0.012, 0.025, x, 0.05, pt("1c2038", 0.65, 0.0008))
    for y in (0.003, 0.047):
        c.drawLine(0, y, 0.5, y, pt("8c94c0", 0.9, 0.0022))


def birka(c, komu="ВАДИМУ"):
    """Бирка 30 × 15."""
    w, h = 30, 15
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fff8ea"))
    c.drawPath(rr(0.9, 0.9, w - 1.8, h - 1.8, 0.8), pt("d8303c", 1, 0.55)), c.drawPath(rr(1.7, 1.7, w - 3.4, h - 3.4, 0.5), pt("d8303c", 0.7, 0.16))
    lab(c, komu, w / 2, 5.4, 5.0 * min(1, 22 / lwid(komu, 5.0, BLACK())), BLACK(), pt("1b1838"))
    lab(c, "300 000 $", w / 2, 10.7, 3.7 * min(1, 21 / lwid("300 000 $", 3.7, BLACK())), BLACK(), pt("1e8048"))


def vudu(c):
    """Нашивка хозяина 300 × 88: чёрная кожа, крупно жёлтым «ВУДУ»."""
    w, h = 300, 88
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, w, h, ["241030", "180a22", "0e0616"], [0, 0.5, 1])))
    c.drawPath(rr(5, 5, w - 10, h - 10, 7), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.0, Color=skia.ColorSetRGB(255, 200, 80), PathEffect=skia.DashPathEffect.Make([7, 4], 0)))
    s = 88.0 * min(1, 262 / lwid("ВУДУ", 88.0, BLACK()))
    lab(c, "ВУДУ", w / 2, h / 2 + 0.6, s, BLACK(), pt("ffd22e"))


def dinam(c):
    """Решётка динамика 1 × 1."""
    c.drawRect(skia.Rect.MakeWH(1, 1), pt(KC["ч"]))
    for i in range(34):
        for j in range(34):
            x, y = (i + 0.5 + 0.5 * (j % 2)) / 34, (j + 0.5) / 34
            c.drawCircle(x, y, 0.0085, pt("08080f"))


def klimat(c):
    """Экран посередине панели 0,24 × 0,13: радио и климат."""
    w, h = 24, 13
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, w, h, ["141c44", "0a0e24"])))
    c.drawPath(rr(0.8, 0.8, 10.4, 11.4, 0.9), pt("22306c", 0.8)), c.drawPath(rr(12.0, 0.8, 11.2, 5.3, 0.9), pt("22306c", 0.8)), c.drawPath(rr(12.0, 6.9, 11.2, 5.3, 0.9), pt("22306c", 0.8))
    c.save(), c.clipPath(rr(2.2, 2.0, 7.6, 5.6, 0.5), doAntiAlias=True)  # карта с маршрутом
    c.drawRect(skia.Rect.MakeXYWH(2.2, 2.0, 7.6, 5.6), pt("1a2c5c"))
    c.drawPath(kit.curve([(1.8, 6.2), (3.6, 5.4), (4.6, 6.4), (6.4, 6.0), (8.0, 6.9), (10.2, 6.3)]), pt("3c74c8", 1, 0.9))
    for a, b in (((2.0, 3.4), (10.0, 4.6)), ((3.2, 1.8), (4.2, 8.0)), ((6.0, 1.8), (6.4, 8.0)), ((8.4, 1.8), (8.0, 8.0)), ((2.0, 5.0), (10.0, 2.6))):
        c.drawLine(*a, *b, pt("7c90c8", 0.75, 0.16))
    c.drawPath(kit.curve([(3.7, 7.4), (3.62, 5.0), (3.9, 4.0), (6.1, 3.7), (8.2, 2.9)]), pt("ffc83c", 1, 0.36, cap=1))
    c.drawPath(ell(8.2, 2.9, 0.46, 0.46), pt("ff4c4c")), c.drawPath(ell(8.2, 2.9, 0.17, 0.17), pt("ffffff"))
    c.drawPath(poly([(3.7, 6.5), (4.2, 7.5), (3.7, 7.2), (3.2, 7.5)]), pt("ffffff"))
    c.restore()
    c.drawPath(rr(2.2, 8.7, 7.6, 0.4, 0.2), pt("ffffff", 0.35)), c.drawPath(rr(2.2, 8.7, 3.2, 0.4, 0.2), pt("ffc478"))
    lab(c, "21°", 17.6, 3.5, 2.6, BLACK(), pt("ffffff")), lab(c, "ДОЖДЬ", 17.6, 9.6, 1.5, BLACK(), pt("a8c4ff"))


def zerkalo(c):
    """Что видно в салонном зеркале 26 × 7: мокрая ночная улица за задним стеклом, вся не в резкости, и тёмный верх дивана."""
    w, h = 26, 7
    q = rnd(3)
    c.drawRect(skia.Rect.MakeWH(w, h), pt("0a0e22"))
    c.save(), c.clipPath(poly([(2.6, 0.5), (23.4, 0.5), (25.2, 5.3), (0.8, 5.3)]), doAntiAlias=True)
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(0.24, 0.24)))
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, 3.4, ["0e1846", "223476", "46508e"])))
    for x0, x1, y0, y1, d in ((0, 7.2, -0.6, 2.0, "16204e"), (26, 18.8, -0.4, 2.1, "1a2050"), (6.6, 10.4, 1.0, 2.3, "202c62"), (19.4, 15.6, 0.8, 2.3, "222a60")):  # улица сходится к середине
        c.drawPath(poly([(x0, y0), (x1, y1), (x1, 3.5), (x0, 5.4)]), pt(d))
        for _ in range(26):
            u, v = q.random(), q.random()
            x, a, b = mix(x0, x1, u), mix(y0, y1, u), mix(5.0, 3.4, u)
            k = mix(1.0, 0.45, u)
            c.drawPath(ell(x, mix(a + 0.35, b - 0.3, v), 0.17 * k, 0.12 * k), pt(("ffd890", "ffc070", "a8c8ff")[int(q.integers(3))], 0.30 + 0.45 * q.random()))
    c.drawPath(poly([(0, 5.6), (11.6, 3.3), (14.4, 3.3), (26, 5.6)]), pt(sh=lin(0, 3.3, 0, 5.4, ["4a5590", "1c2450"])))  # мокрый асфальт
    for x, y, r, col in ((3.2, 4.3, 0.42, "ffb468"), (6.4, 3.7, 0.30, "ffc888"), (9.2, 3.35, 0.20, "ffd8a0"), (22.6, 4.2, 0.40, "8cb8ff"), (19.6, 3.65, 0.28, "ffc888"), (16.9, 3.3, 0.18, "ff8c78")):  # фонари и вывески пятнами, под ними отсвет в лужах
        c.drawPath(ell(x, y - 1.0, r, r), pt(col, 0.62)), c.drawPath(ell(x, y + 0.75, r * 0.55, r * 1.9), pt(col, 0.26))
    for x, y, r in ((11.7, 3.75, 0.27), (12.9, 3.75, 0.27)):  # далёкая машина
        c.drawCircle(x, y, r * 2.6, pt("ffe0a8", 0.30, blur=0.5)), c.drawPath(ell(x, y, r, r * 0.8), pt("fff4d4")), c.drawPath(ell(x, y + 0.85, r * 0.6, r * 2.2), pt("ffe0a8", 0.34))
    c.restore()
    for i in range(40):  # капли на заднем стекле
        x, y, r = q.uniform(2.5, 23.5), q.uniform(0.7, 5.0), q.uniform(0.03, 0.09)
        c.drawPath(ell(x, y, r, r * 1.2), pt("dce8ff", 0.34))
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(0, 5.1, w, 1.9), pt(sh=lin(0, 5.1, 0, 7, ["2a2438", "120f1c"])))  # верх заднего дивана
    for x in (5.4, 20.6):
        c.drawPath(rr(x - 2.3, 3.8, 4.6, 3.0, 1.2), pt(sh=lin(0, 3.8, 0, 6.6, ["3a3048", "1a1626"])))
    c.drawPath(poly([(0, 0), (3.4, 0), (0.6, 7), (0, 7)]), pt("ffffff", 0.05))


VAL = 0.0775  # ширина валика, м


def valik(x, a=0.013):
    """Валики вдоль дивана: высота в точке x."""
    return a * np.abs(np.sin(pi * (np.asarray(x) / VAL + 0.5))) ** 0.55


def rebra(w, h, k, seed, poyas=None):
    """Кожа с прямыми валиками: зерно, тень в канавке, редкая тихая строчка. poyas — где поперечный шов (от верха, м)."""
    fon = kart(zerno(int(w * k), int(h * k), 8, seed, 0.86, 0.07), w, h, KC["д"])

    def f(c):
        fon(c)
        c.save(), c.clipRect(skia.Rect.MakeWH(w, h))
        n = int(w / VAL / 2) + 2
        for i in range(-n, n):
            x = w / 2 + (i + 0.5) * VAL
            c.drawLine(x, 0, x, h, pt("100c18", 0.34, 0.016, blur=0.006)), c.drawLine(x, 0, x, h, pt("08060e", 0.75, 0.0032))
            p = pt("b89c94", 0.42, 0.0017)
            p.setPathEffect(skia.DashPathEffect.Make([0.0065, 0.0050], 0))
            c.drawLine(x + 0.0072, 0, x + 0.0072, h, p)
        if poyas is not None:
            c.drawRect(skia.Rect.MakeWH(w, poyas), pt("%02x%02x%02x" % tuple(int(int(KC["д"][j : j + 2], 16) * 0.96) for j in (0, 2, 4)), 0.96))
            c.drawLine(0, poyas, w, poyas, pt("100c18", 0.40, 0.020, blur=0.007)), c.drawLine(0, poyas, w, poyas, pt("08060e", 0.8, 0.0036))
            p = pt("b89c94", 0.45, 0.0017)
            p.setPathEffect(skia.DashPathEffect.Make([0.0065, 0.0050], 0))
            c.drawLine(0, poyas - 0.0085, w, poyas - 0.0085, p)
        c.restore()

    return f


def draw(tx):
    tx.add("спина", BW, BH, rebra(BW, BH, 1050, 3, 0.115), 1050), tx.add("сид", CW, CD, rebra(CW, CD, 1050, 4), 1050)
    z = zerno(1100, 770, 9, 5)
    tx.add("кож", 1.0, 0.7, kart(z, 1.0, 0.7, KC["к"]), 1100), tx.add("кот", 1.0, 0.7, kart(z, 1.0, 0.7, KC["т"]), 1100)
    tx.add("тём", 1.6, 0.6, kart(zerno(1760, 660, 7, 6, 0.70), 1.6, 0.6, KC["ч"]), 1100)
    for q in KC:
        tx.add("пятно" + q, 1, 1, (lambda q: lambda c: c.drawRect(skia.Rect.MakeWH(1, 1), pt(KC[q])))(q), 40)
    tx.add("пот", 1, 1, tkan(1, 1, 700, 7, 0.22, KC["п"]), 700), tx.add("ков", 1, 1, tkan(1, 1, 500, 8, 0.75, KC["о"]), 500)
    tx.add("рем", 0.5, 0.05, lentar, 2600), tx.add("дин", 1, 1, dinam, 700)
    tx.add("бирка", 30, 15, birka, 30), tx.add("вуду", 300, 88, vudu, 4.6), tx.add("клим", 24, 13, klimat, 26), tx.add("зерк", 26, 7, zerkalo, 36), tx.add("бирка2", 30, 15, lambda c: birka(c, "ТВОИ"), 30)


# ------------------------------------------------------------ общее
class Sbor(list):
    """Собирает вещи списком, чтобы склеить."""

    def add(s, g, M=None, *a):
        s.append((g, np.eye(4) if M is None else M))
        return s


def gotovo(g, tx):
    """Точкам без рисунка — ровное пятно цвета своей краски."""
    KR = {SIDK: "д", KOGN: "к", KOGT: "т", TEMN: "ч", POTOL: "п", KOVER: "о", REMEN: "р"}
    for a, m in zip(g.U, g.G):
        q = a[:, 0] < 0
        if q.any() and len(m):
            a[q] = tx.uv("пятно" + KR.get(int(m[0]), "б"), (0.5, 0.5))[0]
    return g.done()


def profil(P, n):
    """Плавный путь через точки, n отсчётов по длине."""
    from scipy.interpolate import CubicSpline, PchipInterpolator

    P = np.asarray(P, "f8")
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    f = PchipInterpolator(s / s[-1], P)
    return lambda v: f(v)


def strochka(g, P, w=0.0026, shag=0.0115, d=0.0078, m=NIT):
    """Ряд стежков вдоль ломаной P: маленькие выпуклые палочки."""
    P = np.asarray(P, "f8")
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    for a in np.arange(shag / 2, s[-1] - d, shag):
        A, B = [np.array([np.interp(q, s, P[:, j]) for j in range(3)]) for q in (a, a + d)]
        g.tube([tuple(A), tuple((A + B) / 2 + [0, 0, 0.0004]), tuple(B)], w / 2, m, 4)


# ------------------------------------------------------------ перёд
def obvod(x):
    """Изгиб панели: к бокам ближе к сидящим."""
    return -0.075 * (np.asarray(x) / 0.78) ** 2


def pered():
    D = _K
    if "перёд" in D:
        return D["перёд"]
    tx = D["tx"]
    g = Geo()
    # верх панели и мягкая губа
    top = profil([(1.02, 0.925), (0.84, 0.950), (0.66, 0.952), (0.52, 0.945), (0.455, 0.925), (0.436, 0.895), (0.448, 0.868)], 0)

    def f(u, v):
        x, q = (u - 0.5) * 1.60, top(v)
        return x, q[..., 0] + obvod(x), q[..., 1] - 0.012 * (x / 0.8) ** 2

    grid(g, f, 60, 34, TEMN, rect(tx, "тём"), flip=True)
    xs = np.linspace(-0.78, 0.78, 60)
    for v in (0.835, 0.862):
        strochka(g, [(x, top(v)[0] + obvod(x) - 0.0004, top(v)[1] - 0.012 * (x / 0.8) ** 2 + 0.0012) for x in xs])
    # лакированная полоса с воздуховодами и тонким светом
    for z0, z1, m, dy in ((0.785, 0.868, ROYAL, 0.462), (0.7795, 0.7835, LINIA, 0.4495), (0.868, 0.872, HROM, 0.452)):
        for i in range(40):
            a, b = -0.78 + 1.56 * i / 40, -0.78 + 1.56 * (i + 1) / 40
            g.face([(a, dy + obvod(a), z0), (b, dy + obvod(b), z0), (b, dy + obvod(b), z1), (a, dy + obvod(a), z1)], m)
    for x in (-0.68, 0.02, 0.17, 0.66):
        M = T_(x, 0.452 + float(obvod(x)), 0.826) @ R_("z", -11 * x)
        rbox(g, (0, 0, 0), (0.128, 0.020, 0.062), 0.010, HROM, M), rbox(g, (0, -0.005, 0), (0.114, 0.020, 0.050), 0.008, PLAS, M)
        for i in range(5):
            g.box((0, -0.018, -0.018 + 0.009 * i), (0.106, 0.010, 0.0022), HROM if i % 2 == 0 else PLAS, M @ T_(0, 0, 0))
        g.box((0.018, -0.026, 0.0), (0.010, 0.008, 0.013), HROM, M, ch=0.002)
    # нижняя подушка в коньячной коже
    low = profil([(0.450, 0.778), (0.424, 0.762), (0.415, 0.715), (0.430, 0.655), (0.475, 0.600), (0.56, 0.56)], 0)

    def f2(u, v):
        x, q = (u - 0.5) * 1.58, low(v)
        return x, q[..., 0] + obvod(x), q[..., 1]

    grid(g, f2, 60, 26, KOGN, rect(tx, "кож"), flip=True)
    for v in (0.20, 0.27):
        strochka(g, [(x, low(v)[0] + obvod(x) - 0.0014, low(v)[1]) for x in xs])
    # экран посередине
    M = T_(0.225, 0.470, 1.005) @ R_("z", 10) @ R_("x", -8)
    rbox(g, (0, 0, 0), (0.270, 0.016, 0.150), 0.007, PLAS, M), rbox(g, (0, 0.05, -0.07), (0.12, 0.10, 0.05), 0.012, PLAS, M)
    quad(g, (-0.125, -0.0088, -0.0675), (1, 0, 0), (0, 0, 1), 0.250, 0.135, EKRS, tx.full("клим"), M)
    # колпак над приборами
    cx = -0.36
    se_ = lambda a, p: np.sign(a) * np.abs(a) ** p

    def kol(r0, z0, y0, y1, m, fl):
        def h(u, v):
            a = pi * u
            return cx + r0 * se_(np.cos(a), 0.55), y0 + (y1 - y0) * v, 0.842 + z0 * se_(np.sin(a), 0.62)

        grid(g, h, 40, 6, m, rect(tx, "тём"), flip=fl)

    kol(0.202, 0.178, 0.318, 0.62, TEMN, False), kol(0.186, 0.160, 0.322, 0.46, PLAS, True)
    a = np.linspace(0, pi, 41)
    g.tube([(cx + 0.194 * se_(cos(q), 0.55), 0.320, 0.842 + 0.169 * se_(sin(q), 0.62)) for q in a], 0.0105, TEMN, 12)
    strochka(g, [(cx + 0.2005 * se_(cos(q), 0.55), 0.334, 0.842 + 0.1775 * se_(sin(q), 0.62)) for q in a])
    g.face([(cx + x, 0.405 + 0.204 * (z - 0.836), z) for x, z in ((-0.180, 0.836), (0.180, 0.836), (0.180, 0.905), (0.152, 0.962), (0.100, 0.990), (-0.100, 0.990), (-0.152, 0.962), (-0.180, 0.905))], PLAS)  # углы не торчат из колпака
    # стойки, потолок, козырьки, рамка стекла
    for s in (-1, 1):
        P = np.array([(s * 0.785, 1.00, 0.93), (s * 0.735, 0.66, 1.115), (s * 0.655, 0.28, 1.292), (s * 0.60, 0.0, 1.335)])
        st = profil(P, 0)
        q = st(np.linspace(0, 1, 24))
        g.tube([tuple(p) for p in q], 0.040, POTOL, 14)
        rbox(g, (s * 0.345, 0.205, 1.300), (0.40, 0.165, 0.022), 0.010, POTOL, None), g.tube([(s * 0.16, 0.275, 1.303), (s * 0.54, 0.275, 1.300)], 0.0065, HROM, 10)

    def pot(u, v):
        x, y = (u - 0.5) * 1.34, 0.315 - 1.75 * v
        return x, y, 1.338 + 0.012 * np.cos(np.clip(x / 0.67, -1, 1) * pi / 2) - 0.030 * np.clip((y - 0.18) / 0.135, 0, 1) ** 2

    grid(g, pot, 20, 40, POTOL, rect(tx, "пот"))
    g.tube([(-0.66, 0.315, 1.300), (-0.33, 0.345, 1.310), (0, 0.355, 1.313), (0.33, 0.345, 1.310), (0.66, 0.315, 1.300)], 0.019, POTOL, 12)
    rbox(g, (0, 0.17, 1.318), (0.15, 0.20, 0.030), 0.012, PLAS)
    for s in (-1, 1):
        rbox(g, (s * 0.040, 0.15, 1.302), (0.050, 0.075, 0.008), 0.004, SVET_)
    # салонное зеркало на ножке
    M = T_(0.0, 0.335, 1.222) @ R_("z", 13) @ R_("x", 6)
    g.tube([(0, 0.35, 1.305), (0, 0.36, 1.262), (0, 0.352, 1.228)], 0.010, PLAS, 10)
    rbox(g, (0, 0.008, 0), (0.262, 0.030, 0.074), 0.014, ROYAL, M)
    quad(g, (-0.121, -0.0085, -0.029), (1, 0, 0), (0, 0, 1), 0.242, 0.058, EKRS, tx.full("зерк"), M)
    # двери: верх с кожей, динамик у стойки
    for s in (-1, 1):
        def dv(u, v):
            y, z = 0.95 - 1.75 * u, 0.955 - 0.42 * v
            return s * (0.800 - 0.028 * np.sin(np.clip(v * 3, 0, 1) * pi / 2) - 0.016 * np.exp(-(((v - 0.52) / 0.14) ** 2))), y, z

        grid(g, dv, 40, 20, KOGT, rect(tx, "кот"), flip=s > 0)
        rbox(g, (s * 0.800, 0.10, 0.960), (0.070, 1.70, 0.026), 0.012, TEMN)
        rbox(g, (s * 0.752, 0.16, 0.868), (0.018, 0.115, 0.020), 0.008, HROM)
    # тоннель и ниша для ног — чтобы под панелью не было пустоты
    rbox(g, (0.03, 0.10, 0.45), (0.27, 1.1, 0.24), 0.04, TEMN), g.face([(-0.8, 0.9, 0.16), (0.8, 0.9, 0.16), (0.8, -1.2, 0.16), (-0.8, -1.2, 0.16)][::-1], KOVER, None)
    g.face([(-0.8, 0.62, 0.16), (0.8, 0.62, 0.16), (0.8, 0.62, 0.95), (-0.8, 0.62, 0.95)], PLAS)
    puf = lambda V, N: V + np.stack([0 * V[..., 0], 0 * V[..., 0], 0.022 * np.clip(N[..., 2], 0, 1) * np.cos(np.clip(V[..., 0] / 0.26, -1, 1) * pi / 2)], -1)
    rbox(g, (0.44, -0.17, 0.455), (0.36, 0.56, 0.16), 0.055, KOGN, n=5, warp=puf, uv=rect(tx, "сид"))  # пассажирское кресло
    for s in (-1, 1):
        rbox(g, (0.44 + s * 0.212, -0.18, 0.475), (0.095, 0.56, 0.20), 0.045, KOGT, n=5)
    # держатель: присоска, ножка, рамка
    M = D["телM"]
    g.lathe([(0.036, 0.0), (0.036, 0.007), (0.026, 0.016), (0.014, 0.022), (0, 0.024)], PLAS, T_(-0.035, 0.520, 0.948), 28)
    pz = (M @ np.array([0, 0.014, -0.012, 1.0]))[:3]
    g.tube([(-0.035, 0.520, 0.968), (-0.035, 0.512, 0.995), tuple((np.array([-0.035, 0.505, 1.01]) + pz) / 2), tuple(pz)], 0.0095, PLAS, 14)
    g.lathe([(0, -0.016), (0.012, -0.012), (0.017, 0), (0.012, 0.012), (0, 0.016)], HROM, T_(*(pz + [0, 0.012, 0])), 20)
    rbox(g, (0, 0.0105, 0), (0.068, 0.010, 0.110), 0.005, PLAS, M)
    for s in (-1, 1):
        rbox(g, (s * 0.0445, 0.001, -0.012), (0.010, 0.022, 0.056), 0.004, PLAS, M), rbox(g, (s * 0.038, -0.0085, -0.012), (0.012, 0.004, 0.050), 0.0018, PLAS, M)
        rbox(g, (s * 0.018, 0.0, -0.0845), (0.016, 0.022, 0.009), 0.0035, PLAS, M), rbox(g, (s * 0.018, -0.0085, -0.0790), (0.016, 0.004, 0.014), 0.0018, PLAS, M)
    rbox(g, (0, 0, 0), (0.0785, 0.0085, 0.162), 0.0040, ROYAL, M)
    D["перёд"] = gotovo(g, tx)
    # капот за стеклом
    g = Geo()

    def ka(u, v):
        x, y = (u - 0.5) * 1.62, 1.06 + 1.15 * v
        return x, y, 0.905 - 0.10 * v**1.8 - 0.07 * (x / 0.81) ** 4 + 0.016 * np.exp(-(((np.abs(x) - 0.52) / 0.09) ** 2)) * (1 - v)

    grid(g, ka, 44, 24, KAPOT, flip=False)
    D["капот"] = gotovo(g, tx)
    return D["перёд"]


SVET_ = lum("ffe8c0", 0.10)


def rul():
    """Руль в своих осях: плоскость xy, водитель со стороны +z."""
    D = _K
    if "руль" in D:
        return D["руль"]
    tx = D["tx"]
    g = Geo()
    n = 72
    R = 0.186

    def ob(u, v):
        a, b = 2 * pi * u, 2 * pi * v
        q = 0.0165 * (1 + 0.10 * np.exp(-(((np.abs(np.cos(a)) - 0.94) / 0.05) ** 2)))
        r = R + q * np.cos(b)
        return r * np.cos(a), r * np.sin(a) - 0.010 * np.clip(-np.sin(a) - 0.8, 0, 1) * 0, q * np.sin(b)

    grid(g, ob, 96, 16, TEMN, rect(tx, "тём"), cu=True, cv=True)
    strochka(g, [((R - 0.0166) * cos(a), (R - 0.0166) * sin(a), 0.0015) for a in np.linspace(0, 2 * pi, 181)], 0.0022, 0.0095, 0.006)
    for a, w in ((180, 0.046), (0, 0.046), (252, 0.028), (288, 0.028)):
        d = np.array([cos(rad_(a)), sin(rad_(a)), 0])
        M = R_("z", a)
        grid(g, lambda u, v: (0.050 + 0.128 * u, (v - 0.5) * w * (1 - 0.35 * np.sin(pi * u)), -0.016 + 0.016 * u + 0.005 * np.sin(pi * v)), 14, 6, HROM if w < 0.04 else PLAS, None, M)
        if w > 0.04:
            for i in range(3):
                rbox(g, (0.092 + 0.021 * i, 0, 0.001 + 0.0026 * i), (0.017, 0.021, 0.006), 0.0028, ROYAL, M)
    rbox(g, (0, -0.008, -0.010), (0.150, 0.118, 0.052), 0.024, TEMN, n=6, warp=lambda V, N: V + np.stack([0 * V[..., 0], 0 * V[..., 0], 0.010 * np.clip(N[..., 2], 0, 1) * np.cos(np.clip(V[..., 0] / 0.09, -1, 1) * pi / 2)], -1))
    a = np.linspace(0, 2 * pi, 41)
    g.tube([(0.021 * cos(q), -0.006 + 0.021 * sin(q), 0.0262) for q in a], 0.0022, HROM, 8)
    g.face([(0.0 + 0.016 * cos(q), -0.006 + 0.012 * sin(q), 0.0268) for q in (pi / 2, pi * 7 / 6, pi * 11 / 6)], HROM)
    D["руль"] = gotovo(g, tx)
    return D["руль"]


RULM = T_(-0.36, 0.215, 0.862) @ R_("x", 62)


def dvornik():
    """Щётка: ось в нуле, лежит вдоль +x в плоскости стекла."""
    D = _K
    if "дворник" not in D:
        g = Geo()
        g.tube([(0, 0, 0.012), (0.12, 0, 0.022), (0.30, 0, 0.018)], 0.0052, PLAS, 8)
        g.box((0.33, 0, 0.012), (0.56, 0.011, 0.008), PLAS, ch=0.002), g.box((0.33, 0, 0.004), (0.55, 0.003, 0.010), REMEN)
        g.lathe([(0.014, 0), (0.014, 0.018), (0, 0.022)], HROM, None, 16)
        D["дворник"] = gotovo(g, D["tx"])
    return D["дворник"]


def dvorniki(X, a):
    """a — угол щёток, 4…96°."""
    s = unit(np.array([0, -0.70, 0.375]))
    n = np.cross(np.array([1.0, 0, 0]), s)
    for x in (-0.50, 0.10):
        M = np.eye(4)
        M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = (1, 0, 0), s, n, (x, 1.005, 0.945)
        X.add(dvornik(), M @ R_("z", a))


# ------------------------------------------------------------ зад
def spinka():
    D = _K
    if "спинка" in D:
        return D["спинка"]
    tx = D["tx"]
    g = Geo()
    up, no = np.array([0, -0.335, 0.942]), np.array([0, 0.942, 0.335])

    def f(u, v):
        x = (u - 0.5) * BW
        s = (v - 0.5) * BH
        d = 0.075 * (1 - np.abs(2 * v - 1) ** 7) * (1 - 0.55 * np.abs(2 * u - 1) ** 14)
        niz = np.clip((1 - v) * BH / 0.03 - 0.115 / 0.03, 0, 1)  # под поперечным швом — валики, над ним гладко
        d = d - 0.010 + valik(x) * niz * np.clip(6 * v, 0, 1) + 0.010 * (1 - niz) - 0.009 * np.exp(-((((1 - v) * BH - 0.115) / 0.007) ** 2))
        d = d - 0.016 * (np.exp(-(((np.abs(x) - 0.205) / 0.007) ** 2)))
        return x, -1.420 + (v * BH) * up[1] + d * no[1], 0.455 + (v * BH) * up[2] + d * no[2]

    grid(g, f, 290, 130, SIDK, rect(tx, "спина"), flip=True)
    B = T_(0, -1.420, 0.455) @ R_("x", 19.6)
    g.box((0, -0.045, BH / 2), (BW + 0.02, 0.09, BH + 0.01), SIDT, B, ch=0.02)
    for x in (-0.205, 0.205):  # кант между местами
        g.tube([(B @ np.array([x, 0.062 * (1 - abs(2 * v - 1) ** 7) + 0.004, v * BH, 1.0]))[:3] for v in np.linspace(0.02, 0.98, 30)], 0.0050, SIDT, 8)
    g.tube([(B @ np.array([x, 0.012, BH + 0.012, 1.0]))[:3] for x in np.linspace(-BW / 2, BW / 2, 20)], 0.024, SIDT, 14)
    for s in (-1, 1):  # подголовники
        for e in (-1, 1):
            g.tube([(B @ np.array([s * 0.40 + e * 0.055, -0.03, BH - 0.02, 1.0]))[:3], (B @ np.array([s * 0.40 + e * 0.055, -0.03, BH + 0.10, 1.0]))[:3]], 0.0062, HROM, 10)
        rbox(g, (s * 0.40, -0.02, BH + 0.150), (0.265, 0.105, 0.165), 0.045, SIDK, B, n=6, warp=lambda V, N: V + np.stack([0 * V[..., 0], 0.012 * np.clip(N[..., 1], 0, 1) * np.cos(np.clip((V[..., 0]) / 0.14, -1, 1) * pi / 2), 0 * V[..., 0]], -1))
    # полка, боковины, стойки, крыша у стекла
    rbox(g, (0, -1.845, 0.985), (1.26, 0.36, 0.050), 0.016, TEMN)
    for s in (-1, 1):
        g.face([(s * 0.40 - 0.10, -1.80, 1.0112), (s * 0.40 + 0.10, -1.80, 1.0112), (s * 0.40 + 0.10, -1.93, 1.0112), (s * 0.40 - 0.10, -1.93, 1.0112)][::-1], TEMN, tx.uv("дин", (0, 0), (1, 0), (1, 0.65), (0, 0.65)))

        def bok(u, v):
            y, z = -0.50 - 1.30 * u, 0.955 - 0.80 * v
            return s * (0.700 - 0.05 * np.sin(np.clip(v * 4, 0, 1) * pi / 2) + 0.035 * np.exp(-(((v - 0.42) / 0.10) ** 2))), y, z

        grid(g, bok, 40, 26, KOGT, rect(tx, "кот"), flip=s > 0)
        strochka(g, [(s * 0.656, y, 0.905) for y in np.linspace(-0.55, -1.6, 40)])
        rbox(g, (s * 0.705, -1.10, 0.960), (0.085, 1.25, 0.030), 0.013, TEMN)
        P = [(s * 0.700, -1.33, 0.965), (s * 0.640, -1.99, 0.990), (s * 0.505, -1.450, 1.300), (s * 0.600, -1.02, 1.310)]
        g.face(P if s > 0 else P[::-1], POTOL, tx.uv("пот", (0, 1), (1, 1), (1, 0), (0, 0)) if s > 0 else tx.uv("пот", (0, 0), (1, 0), (1, 1), (0, 1)))
        g.tube([(s * 0.632, -1.985, 1.000), (s * 0.565, -1.70, 1.160), (s * 0.500, -1.450, 1.296)], 0.017, PLAS, 12)
        g.tube([(s * 0.700, -1.33, 0.965), (s * 0.655, -1.16, 1.15), (s * 0.600, -1.02, 1.310)], 0.020, PLAS, 12)
        g.lathe([(0.019, 0), (0.019, 0.012), (0, 0.016)], PLAS, T_(s * 0.605, -1.36, 1.115) @ R_("y", -90 * s), 18)
    g.tube([(x, -1.450 + 0.03 * (x / 0.5) ** 2, 1.303) for x in np.linspace(-0.51, 0.51, 16)], 0.020, POTOL, 12)
    g.tube([(x, -1.990 + 0.03 * (x / 0.62) ** 2, 1.004) for x in np.linspace(-0.63, 0.63, 16)], 0.013, PLAS, 10)
    g.face([(-0.8, 0.0, 0.16), (0.8, 0.0, 0.16), (0.8, -1.0, 0.16), (-0.8, -1.0, 0.16)][::-1], KOVER, tx.uv("ков", (0, 0), (1, 0), (1, 0.62), (0, 0.62))[::-1])
    g.face([(-0.62, -0.945, 0.16), (0.62, -0.945, 0.16), (0.62, -0.945, 0.40), (-0.62, -0.945, 0.40)][::-1], SIDT)
    # замки ремней из щели
    for x, a in ((SX - 0.392, 6), (SX + 0.398, -8)):
        zamok(g, T_(x, -1.375, 0.485) @ R_("y", a) @ R_("x", -38))
    D["спинка"] = gotovo(g, tx)
    return D["спинка"]


def zamok(g, M):
    """Замок ремня: чёрный корпус, красная кнопка."""
    rbox(g, (0, 0, 0.022), (0.044, 0.024, 0.074), 0.007, PLAS, M), rbox(g, (0, 0.0105, 0.040), (0.030, 0.006, 0.020), 0.0028, KNOPR, M)
    g.box((0, 0, 0.0595), (0.026, 0.006, 0.002), ROYAL, M)


SID = [(-0.930, 0.330), (-0.915, 0.405), (-0.932, 0.470), (-0.985, 0.503), (-1.10, 0.502), (-1.28, 0.480), (-1.47, 0.452)]


def sid_z(y):
    P = np.array(SID)[::-1]
    return np.interp(y, P[:, 0], P[:, 1])


def podushka(press=0.0):
    """Подушка дивана; press 0…1,3 — насколько её продавила сумка."""
    D = _K
    k = round(press * 40)
    if ("под", k) not in D:
        tx = D["tx"]
        pr = profil(SID, 0)
        g = Geo()

        def f(u, v):
            x, q = (u - 0.5) * CW, pr(v)
            y, z = q[..., 0], q[..., 1]
            t = (valik(x) - 0.010) * np.clip((1 - np.abs(2 * u - 1)) * 14, 0, 1)
            z = z + t * np.clip(v * 7, 0.2, 1) + 0.014 * np.clip(v * 5, 0, 1) - 0.014 * np.exp(-(((np.abs(x) - 0.205) / 0.007) ** 2))
            z = z - 0.05 * np.abs(2 * u - 1) ** 24
            r = np.sqrt(((x - SX) / 0.318) ** 2 + ((y - SB) / 0.180) ** 2)
            a = np.arctan2(y - SB, x - SX)
            z = z - k / 40 * (0.034 * np.exp(-(np.clip(r - 0.75, 0, 9) / 0.42) ** 2) - 0.0042 * np.sin(13 * a) * np.exp(-(((r - 1.32) / 0.22) ** 2)))
            return x, y, z

        grid(g, f, 290, 120, SIDK, rect(tx, "сид"), flip=True)
        for x in (-0.205, 0.205):
            q = [f(np.array(x / CW + 0.5), np.array(v)) for v in np.linspace(0.04, 0.96, 26)]
            g.tube([(float(a), float(b), float(c) + 0.008) for a, b, c in q], 0.0050, SIDT, 8)
        D["под", k] = gotovo(g, tx)
        for z in [z for z in D if isinstance(z, tuple) and z[0] == "под"][:-14]:
            D.pop(z)
    return D["под", k]


# ------------------------------------------------------------ сумка, бирка, ремень
KP = 1.12  # во сколько раз пачка крупнее настоящей: сумка тоже больше
VP = DG.BH * KP * 1.10  # толщина пачки вместе с пухлыми краями
VR = 0.197  # верх кучи по краям: чуть выше края сумки
NIZ = 3  # столько ровных слоёв спрятано под кучей


class Kucha_:
    """Куча: карта высот внутри сумки. Каждая пачка ложится на то, что под ней: наклон по опоре, ни во что не входит."""

    def __init__(s, z0):
        s.x, s.y = np.arange(-0.250, 0.2501, 0.004), np.arange(-0.124, 0.1241, 0.004)
        s.h = np.full((len(s.x), len(s.y)), z0)

    def _pod(s, x, y, rz, a, b):
        X_, Y_ = np.meshgrid(s.x, s.y, indexing="ij")
        c_, s_ = cos(rad_(rz)), sin(rad_(rz))
        u, w = (X_ - x) * c_ + (Y_ - y) * s_, -(X_ - x) * s_ + (Y_ - y) * c_
        return (np.abs(u) <= a) & (np.abs(w) <= b), X_, Y_

    def proba(s, x, y, rz, a, b, mak=0.40):
        """→ (высота середины, наклоны, маска) или None, если пачка вылезает за борт."""
        c_, s_ = cos(rad_(rz)), sin(rad_(rz))
        for i in (-1, 1):
            for j in (-1, 1):
                px, py = x + i * a * c_ - j * b * s_, y + i * a * s_ + j * b * c_
                if (abs(px) / 0.238) ** 3.2 + (abs(py) / 0.112) ** 3.2 > 1:
                    return None
        m, X_, Y_ = s._pod(x, y, rz, a, b)
        A = np.c_[X_[m] - x, Y_[m] - y, np.ones(m.sum())]
        k, *_ = np.linalg.lstsq(A, s.h[m], rcond=None)
        n = math.hypot(k[0], k[1])
        if n > mak:
            k[:2] *= mak / n
        z = float(np.percentile(s.h[m] - A[:, :2] @ k[:2], 93))  # пачка мягкая: уголком чуть вминается
        return z, k[:2], m, A

    def polozhi(s, x, y, rz, a, b, t, zazor=0.0004, uklon=None):
        """uklon — задать наклон самой: опирается на кучу дальним краем и смотрит на зрителя."""
        r = s.proba(x, y, rz, a, b)
        z, k, m, A = r
        if uklon is not None:
            k = np.asarray(uklon, float)
            z = float(np.percentile(s.h[m] - A[:, :2] @ k, 96))
        up = un(np.array([-k[0], -k[1], 1.0]))
        e = np.array([cos(rad_(rz)), sin(rad_(rz)), 0.0])
        ax = un(e - up * float(e @ up))
        M = np.eye(4)
        M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = ax, np.cross(up, ax), up, (x, y, z + zazor)
        s.h[m] = np.maximum(s.h[m], z + A[:, :2] @ k + t / up[2] + zazor)
        return M


def ryady():
    """Деньги свалены в сумку: снизу слои держат форму, сверху пачки кучей, каждая под своим углом и на опоре. → [(место, вид)]"""
    q = rnd(23)
    L = []
    z0 = VR - 0.020 - VP * 2.1
    for sl in range(NIZ):
        for i in range(5):
            x = (i - 2) * (2 * DG.BB * KP + 0.0014) + q.uniform(-0.0006, 0.0006)
            L.append((T_(x, q.uniform(-0.0022, 0.0022), z0 - VP * (sl + 1)) @ R_("z", 90 + q.uniform(-0.8, 0.8)) @ S_(KP), i + sl))
    K = Kucha_(z0)
    a, b = DG.BA * KP, DG.BB * KP
    for i in range(17):
        l = None
        for _ in range(90):  # из многих мест берём самое низкое: ямы заполняются первыми, к середине куча выше
            x, y, rz = q.uniform(-0.17, 0.17), q.uniform(-0.075, 0.075), q.uniform(0, 180)
            r = K.proba(x, y, rz, a, b)
            if r is None:
                continue
            n = r[0] + 0.012 * (x / 0.17) ** 2 + 0.012 * (y / 0.075) ** 2 + q.uniform(0, 0.012)
            if l is None or n < l[0]:
                l = (n, x, y, rz)
        if l:
            L.append((K.polozhi(*l[1:], a, b, VP) @ R_("z", 180 * int(q.integers(2))) @ S_(KP), i))
    _K["верх"] = K.polozhi(-0.016, -0.034, 9, a, b, VP, uklon=(0.05, 0.62)) @ S_(KP)  # последняя легла сверху лицом к тебе: она и подскакивает
    _K["бирка_м"] = T_(0.004, -0.1610, 0.2335) @ R_("y", -2) @ R_("x", 77) @ S_(0.86)  # висит на передней ручке, лицом к тебе
    return L


def sumka_(tx):
    """Сумка раскрыта, деньги горой — склеены, чтобы не зависеть от чужих кэшей."""
    k1, k2 = dict(DG._B), dict(SU._G)
    DG._B.clear(), SU._G.clear()
    ru = SU.RUCHKI  # передняя ручка стоит дугой и не закрывает нашивку
    SU.RUCHKI = ((-1, [(-0.182, -0.137, 0.070), (-0.184, -0.139, 0.120), (-0.168, -0.143, 0.190), (-0.110, -0.147, 0.262), (0.0, -0.150, 0.288), (0.110, -0.147, 0.262), (0.168, -0.143, 0.190), (0.184, -0.139, 0.120), (0.182, -0.137, 0.070)]), ru[1])
    _K["сумка"] = SU.bag(tx, 0.44)
    SU.RUCHKI = ru
    L = Sbor()
    for m, i in ryady():
        L.add(DG.bundle(tx, i % 3), m)
    _K["деньги"] = skleit(L)
    _K["пачка"] = [DG.bundle(tx, v) for v in range(3)]
    DG._B.clear(), DG._B.update(k1), SU._G.clear(), SU._G.update(k2)
    w, h = 0.205, 0.1025
    for nm in ("бирка", "бирка2"):
        g = Geo()
        g.box((0, 0, 0), (w, h, 0.0014), BIRK), g.face([(-w / 2, -h / 2, 0.0009), (w / 2, -h / 2, 0.0009), (w / 2, h / 2, 0.0009), (-w / 2, h / 2, 0.0009)], BIRK, tx.full(nm))
        for e in (-1, 1):  # петли на ручку
            g.tube([(e * 0.030, h / 2 - 0.006, 0.0022), (e * 0.030, h / 2 + 0.010, 0.0030), (e * 0.030, h / 2 + 0.016, -0.010), (e * 0.030, h / 2 + 0.006, -0.0215), (e * 0.030, h / 2 - 0.006, -0.0022)], 0.0013, REMEN, 6)
        _K[nm] = gotovo(g, tx)
    g = Geo()  # нашивка хозяина во весь перёд сумки: лежит по коже, со всеми её складками
    from scipy.interpolate import griddata

    U_, V_ = np.meshgrid(np.linspace(pi + 0.05, 2 * pi - 0.05, 260), np.linspace(0.0, 1.0, 90), indexing="ij")
    P = SU.wall(U_, V_, 0.44).reshape(-1, 3)
    q = VU
    xs, zs = np.meshgrid(np.linspace(q[0], q[1], 61), np.linspace(q[2], q[3], 21), indexing="ij")
    ys = griddata(P[:, [0, 2]], P[:, 1], (xs, zs), method="linear")
    ys = cv2.GaussianBlur(ys, (0, 0), 1.6)

    def f(u, v, d=0.0042):
        i, j = np.clip(u, 0, 1) * 60, np.clip(v, 0, 1) * 20
        return q[0] + (q[1] - q[0]) * u, cv2.remap(ys.astype("f4"), np.asarray(j, "f4").reshape(-1, 1), np.asarray(i, "f4").reshape(-1, 1), cv2.INTER_LINEAR).reshape(np.shape(u)) - d, q[2] + (q[3] - q[2]) * v

    grid(g, lambda u, v: f(u, 1 - v), 60, 20, YARL, rect(tx, "вуду"), flip=True)
    kr = [(u, 0.0) for u in np.linspace(0, 1, 40)] + [(1.0, v) for v in np.linspace(0, 1, 14)] + [(u, 1.0) for u in np.linspace(1, 0, 40)] + [(0.0, v) for v in np.linspace(1, 0, 14)]
    g.tube([tuple(float(np.ravel(a)[0]) for a in f(np.array([u]), np.array([v]), 0.0030)) for u, v in kr], 0.0021, YARK, 8)
    _K["ярлык"] = gotovo(g, tx)


VU = (-0.150, 0.150, 0.034, 0.122)  # нашивка: по длине сумки и по высоте


def sumka(X, M, birka=True, skok=0.0, pach=None, sq=1.0):
    """Сумка с деньгами: M — место дна; skok — насколько подпрыгнули пачки; pach — где верхняя пачка, пока летит (иначе лежит на куче)."""
    D = init()
    M = M @ S_(2 - sq, 2 - sq, sq) if sq != 1 else M
    X.add(D["сумка"], M), X.add(D["деньги"], M @ T_(0, 0, skok))
    if birka is not False:
        X.add(D["бирка"], M @ T_(0, 0, skok) @ D["бирка_м"] @ (birka if isinstance(birka, np.ndarray) else np.eye(4)))  # висит на ручке; матрица — пока её вешают
    X.add(D["ярлык"], M)
    X.add(D["пачка"][1], M @ T_(0, 0, skok) @ D["верх"] if pach is None else pach)


KS = 1.22  # сумка больше прежней: дорожная, 62 см, занимает половину дивана
SB = SY + 0.032  # середина сумки: спинка дивана её не режет


def mesto(z=0.0, a=183, dx=0.0):
    """Сумка на диване: дно на подушке, лицом к водителю."""
    return T_(SX + dx, SB, 0.502 + z) @ R_("x", 5.5) @ R_("z", a) @ S_(KS)


def remen(k, tug=1.0):
    """Ремень поперёк сумки, в её осях: протянут на долю k, tug — натянут. Возвращает (вещь, место язычка)."""
    tx = _K["tx"]
    n = 90
    u = np.linspace(pi - 0.30, 2 * pi + 0.30, n)
    P = []
    for z, o in ((0.126, 0.022), (0.162, 0.020)):  # гладкий обвод чуть шире сумки
        P.append(np.stack([(SU.A0 + 0.010) * SU.se(np.cos(u), 0.42), (SU.B0 + o) * SU.se(np.sin(u), 0.42), np.full(n, z)], -1))
    P = np.stack(P, 1)
    no = np.stack([np.cos(u) * 0.6, np.sin(u), 0 * u], -1)
    no /= np.linalg.norm(no, axis=1, keepdims=True)
    na = np.clip((0.205 - np.abs(P[:, 0, 0])) / 0.085, 0, 1)
    na = 0.0088 * na * na * (3 - 2 * na)  # натянутый ремень лежит на пряжках, а не проходит под ними
    P = P + no[:, None] * (0.004 + na[:, None, None] + 0.022 * (1 - tug) * np.sin(np.linspace(0, pi, n))[:, None, None])
    A, B = np.array([-0.324, 0.140, -0.006]), np.array([0.324, 0.140, -0.006])
    kr = lambda a, b, m: np.stack([a + (b - a) * i / m for i in range(m)])
    w = np.array([0, 0, 0.022])
    P = np.concatenate([np.stack([kr(A - w * 0, P[0, 0], 10), kr(A + 2 * w, P[0, 1], 10)], 1), P, np.stack([kr(P[-1, 0], B, 10), kr(P[-1, 1], B + 2 * w, 10)], 1)])
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P.mean(1), axis=0), axis=1))]
    e = max(4, int(np.searchsorted(s, k * s[-1])))
    P, s = P[:e], s[:e]
    from wheels import grid as setka

    d = np.gradient(P, axis=0)
    c_ = P[:, 1:] - P[:, :1]
    N = np.cross(d, np.broadcast_to(c_, d.shape))
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    mid = P.mean(1)
    if (N[:, 0, :2] * mid[:, :2]).sum() < 0:
        N = -N
    x, y, w_, h_ = rect(tx, "рем")
    x = x + w_ * (1 - np.abs((s / 0.5) % 2.0 - 1))  # туда и обратно: без шва на повторе рисунка
    U = np.stack([np.stack([x, np.full(len(s), y)], -1), np.stack([x, np.full(len(s), y + h_)], -1)], 1)
    g = Geo()
    setka(g, P, N, REMEN, U), setka(g, P - N * 0.0016, -N, REMEN, U)
    # язычок: стальная пластина на конце
    X_ = un(P[-1].mean(0) - P[-3].mean(0))
    Z_ = un(np.cross(X_, un(P[-1, 1] - P[-1, 0])))
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = X_, np.cross(Z_, X_), Z_, P[-1].mean(0)
    rbox(g, (0.010, 0, 0), (0.026, 0.056, 0.010), 0.004, PLAS, M), rbox(g, (0.036, 0, 0), (0.036, 0.025, 0.0032), 0.0014, HROM, M)
    return gotovo(g, tx)


TELM = T_(-0.035, 0.452, 1.082) @ R_("z", 15) @ R_("x", -9)


def init():
    if "pl" in _K:
        return _K
    D = _K
    tx = D["tx"] = Tex(6144, 5632)
    draw(tx), SU.drawings(tx)
    D["телM"] = TELM
    pered(), rul(), spinka(), podushka(0), sumka_(tx), dvornik()
    im = np.zeros((64, 128, 3), "u1")
    im[:] = (60, 40, 30)
    import gorod7

    im, skp = gorod7.moskva(5.0, False)
    p = Place(tx.done(), np.full((64, 64, 3), 40, "u1"), (-40.0, 40.0, 0.8), im, np.array(skp, "f8"), L=(0.30, 0.62, 0.72), fog=(40, 46, 96, 30.0, 110.0, 0.5, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0), hgt=60.0, dark=0.62, bias=0.003, far=300.0)
    p.tn = np.array([0.72, 0.62, 0.78, 1.0, 0.5])
    p.EV = S11.okruzhenie()
    D["pl"] = p
    return D


# ------------------------------------------------------------ живые экраны
def na_ekran(c, view, k, M, w, h, W_, H_, fn, y=-0.0046):
    """Рисунок W_ × H_ на прямоугольнике w × h в плоскости xz матрицы M."""
    P = [(M @ np.array([a * w / 2, y, b * h / 2, 1.0]))[:3] for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    MX.pic(c, view, k, P, W_, H_, fn)


def telefon(fn):
    """Обёртка экрана телефона 390 × 830: стекло, скругление, блик."""

    def f(c):
        w, h = 390, 830
        c.save(), c.clipPath(rr(0, 0, w, h, 46), doAntiAlias=True)
        fn(c)
        c.drawPath(poly([(0, 0), (150, 0), (-120, h), (-200, h)]), pt("ffffff", 0.07))
        c.restore()
        c.drawPath(rr(150, 16, 90, 24, 12), pt("05060c"))

    return f


def zvonok(kto, n):
    """Экран вызова: кому, который раз."""

    def f(c):
        w, h = 390, 830
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["3c2c84", "1c1a54", "0c0c28"])))
        c.drawPath(ell(195, 270, 104, 104), pt("ffffff", 0.10)), c.drawPath(ell(195, 270, 84, 84), pt(sh=lin(120, 180, 270, 360, ["ff5cb4", "7c4cff"])))
        lab(c, kto[0], 195, 272, 92, BLACK(), pt("ffffff"))
        lab(c, kto, 195, 440, 76 * min(1, 330 / lwid(kto, 76, BLACK())), BLACK(), pt("ffffff"))
        s = {"": f"{n}-й звонок", "en": f"{n}{'rd' if n == 3 else 'th'} call", "de": f"{n}. Anruf"}[yaz.YAZ]
        lab(c, s, 195, 520, 40 * min(1, 330 / lwid(s, 40, BLACK())), BLACK(), pt("ffb0c8"))
        c.drawPath(ell(195, 696, 62, 62), pt("f0384c")), c.save(), c.translate(195, 700), c.rotate(135)
        c.drawPath(rr(-34, -10, 68, 20, 9), pt("ffffff")), c.drawPath(rr(-34, -10, 20, 34, 7), pt("ffffff")), c.drawPath(rr(14, -10, 20, 34, 7), pt("ffffff")), c.restore()

    return telefon(f)


def karta(s, mm, komu="ВАДИМ"):
    """Навигатор: s — пройдено, mm — подпись времени."""

    def f(c):
        w, h = 390, 830
        c.drawPaint(pt("16224c"))
        c.save(), c.translate(195, 590), c.scale(1.0, 0.92), c.rotate(-8), c.translate(0, s)
        for i in range(-14, 6):
            for j in range(-3, 4):
                c.drawPath(rr(j * 150 - 66, i * 170 - 74 - 200, 128, 144, 12), pt(("22336c", "2a3c7c", "1e2c60")[(i * 2 + j) % 3]))
                if (i * 3 + j) % 5 == 0:
                    c.drawPath(rr(j * 150 - 52, i * 170 - 260, 100, 116, 12), pt("1e4c50"))
        P = [(0, 90), (0, -285), (150, -285), (150, -795), (-150, -795), (-150, -2100)]
        a = skia.Path()
        a.moveTo(*P[0])
        [a.lineTo(*q) for q in P[1:]]
        for q in (("0a1130", 0.7, 44), ("2c8cff", 1, 32), ("9cd4ff", 1, 9)):
            c.drawPath(a, pt(*q, cap=1))
        c.restore()
        c.drawPath(ell(195, 594, 56, 56), pt("5cb0ff", 0.25)), c.drawPath(poly([(195, 540), (235, 634), (195, 612), (155, 634)]), pt("ffffff"))
        c.drawPath(rr(18, 58, w - 36, 214, 34), pt("0a1030", 0.95)), c.drawPath(ell(82, 165, 46, 46), pt("ffb23c")), lab(c, komu[0], 82, 167, 56, BLACK(), pt("ffffff"))
        lab(c, komu, 252, 132, 62 * min(1, 218 / lwid(komu, 62, BLACK())), BLACK(), pt("ffffff")), lab(c, mm, 252, 212, 46 * min(1, 210 / lwid(mm, 46, BLACK())), BLACK(), pt("6cf0a0"))

    return telefon(f)


def pribor(c, v=0.0, ob=0.0, per="D", chas="", al=1.0):
    """Приборы 380 × 165: тахометр, скорость, между ними передача и часы."""
    w, h = 380, 165
    c.drawPath(rr(0, 0, w, h, 26), pt("070a18"))
    for cx, mx, st, val, red, name in ((98, 8, 1, ob, 6.4, "×1000"), (282, 260, 20, v, 200, "км/ч")):
        cy, R = 84, 68
        c.drawCircle(cx, cy, R + 5, pt(sh=lin(cx - R, cy - R, cx + R, cy + R, ["f4f8ff", "5c6898", "c8d4f8"]), w=3.0)), c.drawCircle(cx, cy, R, pt(sh=rad(cx, cy, R, ["141c44", "0a0e24"])))
        an = lambda q: rad_(140 + 260 * q / mx)
        n = int(mx / st)
        for i in range(n + 1):
            q = i * st
            a = an(q)
            col = "ff5c4c" if q >= red else "ffffff"
            big = (i % 2 == 0) or n < 10
            c.drawLine(cx + (R - 4) * cos(a), cy + (R - 4) * sin(a), cx + (R - (13 if big else 9)) * cos(a), cy + (R - (13 if big else 9)) * sin(a), pt(col, 1, 2.4 if big else 1.3))
            if big:
                lab(c, str(int(q)), cx + (R - 23) * cos(a), cy + (R - 23) * sin(a), 9.4 if mx > 100 else 13, BLACK(), pt(col))
        c.drawArc(skia.Rect.MakeLTRB(cx - R + 2, cy - R + 2, cx + R - 2, cy + R - 2), 140 + 260 * red / mx, 260 * (1 - red / mx), False, pt("ff3c34", 0.9, 3))
        a = an(val)
        d, e = np.array([cos(a), sin(a)]), np.array([-sin(a), cos(a)])
        o = np.array([cx, cy])
        c.drawPath(poly([tuple(o + e * 4 - d * 14), tuple(o + d * (R - 12) + e * 0.8), tuple(o + d * (R - 12) - e * 0.8), tuple(o - e * 4 - d * 14)]), pt("ff5040", 0.45, blur=5))
        c.drawPath(poly([tuple(o + e * 3 - d * 14), tuple(o + d * (R - 12) + e * 0.7), tuple(o + d * (R - 12) - e * 0.7), tuple(o - e * 3 - d * 14)]), pt("ff6450"))
        c.drawCircle(cx, cy, 10, pt(sh=lin(cx - 8, cy - 8, cx + 8, cy + 8, ["e8ecff", "4c5480"])))
        lab(c, name, cx, cy + 36, 8.5, BLACK(), pt("a8b8f0"))
    for i, z in enumerate("PRND"):
        on = z == per
        if on:
            c.drawPath(rr(181, 24 + 21 * i, 18, 20, 5), pt("ffc83c", 0.95))
        lab(c, z, 190, 34.5 + 21 * i, 14, BLACK(), pt("1a1430" if on else "7484c0"))
    if chas:
        lab(c, chas, 190, 128, 13.5, BLACK(), pt("9cd8ff"))
