"""Срез земли: наверху поле, ферма и воинская часть, под всеми тремя — один бетонный склад химических снарядов.
Единица — метр. Срез стоит в плоскости y = 0, зритель со стороны −y. Верх земли z = HS, потолок склада HC, пол HF."""
from forma import *
import mir, tankr, traktor, korova11 as korova, melochi as Me, t02
from stol11 import CHER, STAL

HS, HC, HF = 36.0, 25.6, 16.0
X0, X1 = -14.4, 14.4  # проём склада
XP = (-9.4, 0.0, 9.4)  # середины участков
SREZ = mat2("ffffff", "d8d0dc", "8c86a8", "2c2848", "ffffff", "b0a8c0", tex=1, hard=0, hiw=0, line=0.25)
BETT = mat2("ffffff", "a8b0c4", "4c547c", "14183a", "ffffff", "7c88b4", tex=1, hard=0, hiw=0.15, line=0.35)
BETP = mat2("f4f0e4", "98a0b4", "40486c", "14183a", "ffffff", "7c88b4", tex=1, hard=0, hiw=0.35, line=0.25, ref=0.10)
BET = mat2("a8aebc", "747c98", "343a60", "12162e", "eef2ff", "6c78a4", hard=0, hiw=0.2, line=0.4)
KOR = [mat2(a, b, d, "0c1410", e, f, hard=0, hiw=0.8, line=0.5) for a, b, d, e, f in (("8c9c6c", "58684c", "20302c", "e4f0b8", "607858"), ("788c74", "4c6050", "1c2c30", "d0e8c8", "547064"), ("9c9464", "6c6448", "2c2c2c", "f0e4b0", "787458"))]
MED = mat2("f0a468", "b46c3c", "50281c", "201010", "ffe4c0", "b87850", hard=0, hiw=1.0, line=0.35)
ZHEL = mat2("ffd848", "e0a01c", "704820", "281810", "fff4b0", "c89038", hard=0, hiw=0.8, line=0.45)
KRAS = mat2("f04c40", "b42430", "501428", "200c18", "ffc4b0", "c04848", hard=0, hiw=0.8, line=0.45)
BOCH = [mat2(a, b, d, "0c0c18", e, f, hard=0, hiw=0.9, line=0.5, tex=1) for a, b, d, e, f in (("ffffff", "c0b49c", "504858", "ffffff", "a89888"),)]
TRUB = mat2("b0a89c", "786c74", "302c48", "100e20", "f0e8e0", "7c7490", hard=0, hiw=0.7, line=0.45)
RZHA = mat2("b4744c", "7c4838", "38202c", "180c14", "f0b890", "7c5048", hard=0, hiw=0.5, line=0.45)
KLEI = lum("ffffff", 0.0, tex=1, cut=1)
VYV = mat2("ffffff", "d0c8c0", "605870", "10101c", "ffffff", "a8a0a8", tex=1, hard=0, hiw=0.4, line=0.5)
LAMPA = lum("f4ffd0", 1.0)
KAPS = lum("9cf048", 0.30)
KAPB = lum("f4ffd0", 0.55)
KAPL = mat2("a8f04c", "58b830", "1c5c2c", "0a2416", "f8ffd8", "a0f048", hard=0, emit=0.26, hiw=1.0, line=0.3)
DERN = mat2("b0a468", "7c7050", "3c3440", "1c1824", "f0e4a8", "88805c", hard=0, hiw=0, line=0)
DERD = mat2("7c7850", "545040", "282838", "14141f", "c8c088", "605c48", hard=0, hiw=0, line=0)
KORN = mat2("6c5c5c", "443c48", "201a28", "100c18", "a89898", "584c58", hard=0, hiw=0.2, line=0.3)
KAMN = [mat2(a, b, d, "181428", e, f, hard=0, hiw=0.3, line=0.35) for a, b, d, e, f in (("a49cac", "746c88", "3c385c", "e0dcf0", "807898"), ("b8a48c", "887468", "443848", "f0e0c8", "94807c"), ("8c94a8", "5c6484", "2c3054", "ccd8f0", "68749c"))]
_K = {}


def cherep(c, x, y, r, col="15131c", fon="ffd23c"):
    """Череп и кости: знак яда. r — половина ширины."""
    c.save(), c.translate(x, y), c.scale(r, r)
    for s in (-1, 1):  # кости
        c.save(), c.translate(0, 0.62), c.rotate(27 * s)
        c.drawPath(rr(-1.05, -0.11, 2.1, 0.22, 0.10), pt(col))
        for e in (-1, 1):
            c.drawCircle(e * 1.05, -0.13, 0.16, pt(col)), c.drawCircle(e * 1.05, 0.13, 0.16, pt(col))
        c.restore()
    c.drawPath(ell(0, -0.28, 0.78, 0.72), pt(fon)), c.drawPath(rr(-0.48, 0.05, 0.96, 0.58, 0.16), pt(fon))
    c.drawPath(ell(0, -0.28, 0.68, 0.62), pt(col)), c.drawPath(rr(-0.38, 0.05, 0.76, 0.48, 0.14), pt(col))
    for s in (-1, 1):
        c.drawPath(ell(s * 0.27, -0.20, 0.19, 0.20), pt(fon))
        c.drawLine(s * 0.13, 0.30, s * 0.13, 0.53, pt(fon, 1, 0.055))
    c.drawPath(poly([(0, -0.02), (0.10, 0.17), (-0.10, 0.17)]), pt(fon))
    c.restore()


def treug(c, x, y, r):
    """Жёлтый треугольник с черепом."""
    P = [(x, y - r), (x + r * 0.98, y + r * 0.72), (x - r * 0.98, y + r * 0.72)]
    c.drawPath(poly(P), pt("15131c", 1, r * 0.34)), c.drawPath(poly(P), pt("ffd23c")), c.drawPath(poly(P), pt("15131c", 1, r * 0.075))
    cherep(c, x, y + r * 0.18, r * 0.40)


def beton_(c, w=10, h=10, sd=1, pol=0):
    """Бетон 10 × 10: опалубка, дырки от стяжек, потёки, трещины."""
    q = rnd(80 + sd)
    c.drawRect(skia.Rect.MakeWH(w, h), pt("8c92a4" if not pol else "7c8498"))
    for i in range(5):
        for j in range(4):
            c.drawRect(skia.Rect.MakeXYWH(i * 2, j * 2.5, 2, 2.5), pt(("ffffff", "202848")[int(q.integers(2))], q.uniform(0.0, 0.10)))
    for _ in range(1500):
        x, y, r = q.uniform(0, w), q.uniform(0, h), q.uniform(0.01, 0.05)
        c.drawPath(ell(x, y, r * 1.4, r), pt("2c3458" if q.random() < 0.6 else "d8dcec", q.uniform(0.15, 0.5)))
    for i in range(6):
        c.drawLine(i * 2, 0, i * 2, h, pt("333a5c", 0.7, 0.05)), c.drawLine(i * 2 + 0.05, 0, i * 2 + 0.05, h, pt("ccd4ea", 0.35, 0.03))
    for j in range(5):
        c.drawLine(0, j * 2.5, w, j * 2.5, pt("333a5c", 0.7, 0.05)), c.drawLine(0, j * 2.5 + 0.05, w, j * 2.5 + 0.05, pt("ccd4ea", 0.35, 0.03))
    if not pol:
        for i in range(5):
            for j in range(4):
                for a in (0.45, 1.55):
                    for b in (0.6, 1.9):
                        c.drawCircle(i * 2 + a, j * 2.5 + b, 0.085, pt("262c4c", 0.9)), c.drawCircle(i * 2 + a, j * 2.5 + b + 0.02, 0.05, pt("10142c", 0.9))
        for _ in range(16):  # потёки
            x, y, l = q.uniform(0.2, 9.8), q.choice([0, 2.5, 5, 7.5]), q.uniform(0.8, 2.3)
            c.drawRect(skia.Rect.MakeXYWH(x, y, q.uniform(0.05, 0.22), l), pt(sh=lin(0, y, 0, y + l, [C("4c3c34", 0.55), C("4c3c34", 0.0)]), blur=0.02))
    else:
        for _ in range(9):  # лужи и пятна
            x, y, r = q.uniform(0, w), q.uniform(0, h), q.uniform(0.4, 1.3)
            c.drawPath(ell(x, y, r * 1.5, r * 0.8), pt("3c4468", 0.5, blur=0.10))
    for _ in range(7):
        P = [(q.uniform(0, w), q.uniform(0, h))]
        d = q.uniform(0, 6.3)
        for _ in range(9):
            d += q.normal(0, 0.45)
            P.append((P[-1][0] + 0.32 * cos(d), P[-1][1] + 0.32 * sin(d)))
        c.drawPath(kit.curve(P), pt("222848", 0.8, 0.028))


TX0, TZ1, TW_, TH_ = -18.0, HS + 0.5, 36.0, HS + 0.5  # рисунок среза: левый край, верх, размеры


def razrez(c):
    """Рисунок среза 36 × 36,5 м: слои, камни, корни, трубы, бетонная коробка склада."""
    q = rnd(21)
    c.translate(-TX0, TZ1), c.scale(1, -1)
    lay = [(HS + 0.4, "4a4438"), (HS - 0.55, "33282c"), (HS - 1.9, "463230"), (HS - 4.2, "544834"), (HS - 6.1, "3a3236"), (HS - 8.2, "343248"), (HF - 2.4, "2c2a44"), (HF - 7.0, "24243c")]

    def kr(z, s, a=0.35):  # неровная граница слоя
        return [(x, z + a * sin(x * 0.55 + s) + 0.5 * a * sin(x * 1.7 + 2 * s) + 0.18 * a * sin(x * 5.3 + s)) for x in np.linspace(TX0, TX0 + TW_, 90)]

    for i, (z, col) in enumerate(lay):
        P = kr(z, i * 1.7, 0.05 if i == 0 else 0.34)
        c.drawPath(poly([*P, (TX0 + TW_, -1), (TX0, -1)]), pt(col))
        c.drawPath(kit.curve([(x, y - 0.10) for x, y in P]), pt("ffffff", 0.16, 0.12)), c.drawPath(kit.curve(P), pt("1c1430", 0.45, 0.10))
    for i, (z, col) in enumerate(lay):  # прожилки и крап по слоям
        z1 = lay[i + 1][0] if i + 1 < len(lay) else 0
        n = int(60 * max(0.3, z - z1))
        for _ in range(n):
            x, y, l = q.uniform(TX0, TX0 + TW_), q.uniform(z1 + 0.2, max(z1 + 0.25, z - 0.3)), q.uniform(0.4, 2.6)
            c.drawPath(kit.curve([(x, y), (x + l / 3, y + q.normal(0, 0.07)), (x + 2 * l / 3, y + q.normal(0, 0.07)), (x + l, y)]), pt("1c1430" if q.random() < 0.6 else "ffe8d0", q.uniform(0.08, 0.25), q.uniform(0.02, 0.08)))
        for _ in range(int(150 * max(0.4, z - z1))):
            x, y, r = q.uniform(TX0, TX0 + TW_), q.uniform(z1, z), q.uniform(0.015, 0.07)
            c.drawPath(ell(x, y, r * 1.5, r), pt("180f28" if q.random() < 0.55 else "ffe0c0", q.uniform(0.2, 0.6)))
    for _ in range(330):  # камни
        x, z = q.uniform(TX0, TX0 + TW_), q.uniform(0.5, HS - 1.2)
        r = 0.07 + 0.42 * q.random() ** 3 * (1.5 if z < HS - 7 else 0.8)
        a = np.linspace(0, 2 * pi, 9)[:-1] + q.uniform(0, 1)
        K = [(x + r * 1.35 * cos(b) * q.uniform(0.85, 1.1), z + r * sin(b) * q.uniform(0.85, 1.1)) for b in a]
        col = ("8c84a0", "a8907c", "746c8c")[int(q.integers(3))]
        c.drawPath(kit.curve(K + K[:1]), pt("180f28", 0.5, 0.07)), c.drawPath(kit.curve(K + K[:1]), pt(col))
        c.drawPath(kit.curve([(p[0] * 0.55 + x * 0.45 - r * 0.2, p[1] * 0.5 + z * 0.5 + r * 0.28) for p in K[:4]]), pt("ffffff", 0.35, r * 0.18))
    for _ in range(46):  # выжженные пятна и пузыри отравы
        x, z, r = q.uniform(TX0, TX0 + TW_), q.uniform(HC + 2.4, HS - 0.8), q.uniform(0.35, 1.5)
        c.drawPath(ell(x, z, r * 1.5, r), pt("0c0a14", 0.42, blur=0.35 * r))
    for _ in range(60):
        x, z, r = q.uniform(TX0, TX0 + TW_), q.uniform(HC + 2.4, HS - 1.4), q.uniform(0.05, 0.22)
        c.drawPath(ell(x, z, r * 1.4, r), pt("4c8c28", 0.8)), c.drawPath(ell(x - r * 0.3, z + r * 0.3, r * 0.5, r * 0.3), pt("d0ff90", 0.8))
    for _ in range(9):  # кости
        x, z, l = q.uniform(-16, 16), q.uniform(HC + 3.0, HS - 1.6), q.uniform(0.7, 1.3)
        c.save(), c.translate(x, z), c.rotate(q.uniform(0, 180))
        for col, d in (("120c18", 0.07), ("cfc6b0", 0.0)):
            c.drawPath(rr(-l / 2, -0.09 - d, l, 0.18 + 2 * d, 0.06), pt(col))
            for e in (-1, 1):
                c.drawCircle(e * l / 2, -0.11, 0.14 + d, pt(col)), c.drawCircle(e * l / 2, 0.11, 0.14 + d, pt(col))
        c.restore()
    # бетонная коробка вокруг проёма
    a, b, z0, z1 = X0 - 1.0, X1 + 1.0, HF - 1.3, HC + 2.3
    c.drawRect(skia.Rect.MakeLTRB(a - 0.25, z0 - 0.25, b + 0.25, z1 + 0.25), pt("140f24", 0.75))
    c.drawRect(skia.Rect.MakeLTRB(a, z0, b, z1), pt("7c8298"))
    for _ in range(5200):
        x, y, r = q.uniform(a, b), q.uniform(z0, z1), q.uniform(0.015, 0.075)
        if X0 < x < X1 and HF < y < HC:
            continue
        c.drawPath(ell(x, y, r * 1.3, r), pt(("40486c", "b8bcd0", "5c6484")[int(q.integers(3))], q.uniform(0.3, 0.9)))
    for x in np.arange(a + 0.3, b, 0.55):  # арматура торчит точками
        for y in (HC + 0.35, z1 - 0.30, HF - 0.35, z0 + 0.28):
            c.drawCircle(x, y, 0.085, pt("2a1c24")), c.drawCircle(x, y, 0.055, pt("a4603c"))
    for s, x in ((-1, a), (1, b)):
        c.drawRect(skia.Rect.MakeXYWH(x - 0.05, z0, 0.10, z1 - z0), pt("201a34", 0.9))
    c.drawRect(skia.Rect.MakeXYWH(a, z1 - 0.05, b - a, 0.10), pt("201a34", 0.9))


def balka(c):
    """Надпись по бетонной балке над проёмом, 28,8 × 1,9 м."""
    c.drawRect(skia.Rect.MakeWH(28.8, 1.9), pt("1b1a26"))
    q = rnd(3)
    for x in np.arange(-2, 30, 1.0):  # жёлто-чёрная кромка
        for y in (0, 1.66):
            c.drawPath(poly([(x, y + 0.24), (x + 0.5, y + 0.24), (x + 0.74, y), (x + 0.24, y)]), pt("ffcf30"))
    s = "ПОЛИГОН ХИМИЧЕСКОГО ОРУЖИЯ"
    h = min(0.92, 0.92 * 23.2 / lwid(s, 0.92, BLACK()))
    lab(c, s, 14.4, 0.95, h, BLACK(), pt("ffd84a"))
    for x in (1.35, 27.45):
        cherep(c, x, 0.86, 0.52, "ffd84a", "1b1a26")
    for _ in range(420):
        x, y, r = q.uniform(0, 28.8), q.uniform(0, 1.9), q.uniform(0.01, 0.06)
        c.drawPath(ell(x, y, r * 2, r), pt("1b1a26", q.uniform(0.4, 0.9)))


def tabl(c):
    """Щит на задней стене, 9 × 5."""
    c.drawRect(skia.Rect.MakeWH(9, 5), pt("ffcf30")), c.drawRect(skia.Rect.MakeXYWH(0.22, 0.22, 8.56, 4.56), pt("15131c", 1, 0.14))
    treug(c, 1.95, 2.55, 1.35)
    for i, (s, h) in enumerate((("ОПАСНО", 0.80), ("ХИМИЧЕСКОЕ", 0.56), ("ОРУЖИЕ", 0.80))):
        lab(c, s, 6.05, 1.10 + 1.38 * i, h * min(1, 4.9 / lwid(s, h, BLACK())), BLACK(), pt("15131c"))


def yarlyk(c):
    """Наклейка снаряда: череп и ХИМ, 3 × 4."""
    c.drawPath(rr(0.1, 0.1, 2.8, 3.8, 0.3), pt("ffd23c")), c.drawPath(rr(0.25, 0.25, 2.5, 3.5, 0.2), pt("15131c", 1, 0.10))
    cherep(c, 1.5, 1.45, 0.72)
    lab(c, "ХИМ", 1.5, 3.10, 0.72, BLACK(), pt("15131c"))


def bochka_(c, col, d):
    """Бок бочки развёрткой 24 × 11,5: два обруча, потёки, наклейка спереди."""
    c.drawRect(skia.Rect.MakeWH(24, 11.5), pt(col))
    q = rnd(int(col, 16) % 97)
    for _ in range(60):
        x, l = q.uniform(0, 24), q.uniform(1, 6)
        c.drawRect(skia.Rect.MakeXYWH(x, 0, q.uniform(0.05, 0.35), l), pt(sh=lin(0, 0, 0, l, [C(d, 0.6), C(d, 0.0)])))
    for _ in range(240):
        c.drawPath(ell(q.uniform(0, 24), q.uniform(0, 11.5), q.uniform(0.05, 0.32), q.uniform(0.04, 0.16)), pt(d, q.uniform(0.2, 0.7)))
    for x in (0, 12):
        c.save(), c.translate(x + 6, 5.9), c.scale(1.15, 1.15), c.translate(-1.5, -2.0), yarlyk(c), c.restore()
    for _ in range(34):  # ржавчина: снизу, у обручей и пятнами поверх краски и наклейки
        x, y = q.uniform(0, 24), float(q.choice([0.3, 3.9, 7.7, 11.2])) + q.normal(0, 0.35)
        P = [(x + q.uniform(0.5, 2.0) * cos(a) * q.uniform(0.6, 1.1), y + q.uniform(0.25, 0.85) * sin(a) * q.uniform(0.6, 1.1)) for a in np.linspace(0, 2 * pi, 12)[:-1]]
        c.drawPath(kit.curve(P + P[:1]), pt("3c1c14", 0.80)), c.save(), c.translate(x, y), c.scale(0.78, 0.74), c.translate(-x, -y), c.drawPath(kit.curve(P + P[:1]), pt("7c3c1c", 0.85)), c.restore()
        for _ in range(10):
            c.drawPath(ell(x + q.normal(0, 0.8), y + q.normal(0, 0.35), q.uniform(0.03, 0.12), q.uniform(0.03, 0.09)), pt("c4743c" if q.random() < 0.5 else "241010", 0.8))
    for _ in range(46):
        x, y, l = q.uniform(0, 24), float(q.choice([0.0, 3.7, 7.6])), q.uniform(0.8, 3.4)
        c.drawRect(skia.Rect.MakeXYWH(x, y, q.uniform(0.05, 0.28), l), pt(sh=lin(0, y, 0, y + l, [C("4c2414", 0.85), C("4c2414", 0.0)])))
    for x in q.uniform(0, 24, 5):  # отрава подтекает из-под крышки
        l, w = q.uniform(3.0, 8.5), q.uniform(0.16, 0.30)
        c.drawPath(rr(x - w * 1.35, -0.5, w * 2.7, l + 0.62, w), pt("183810", 0.85)), c.drawPath(rr(x - w, -0.5, 2 * w, l + 0.5, w), pt("7ce438")), c.drawPath(ell(x, l - w, w * 1.45, w * 1.7), pt("7ce438"))
        c.drawPath(rr(x - w * 0.55, 0.2, w * 0.4, l * 0.7, w * 0.2), pt("e8ffb0", 0.9))


def snaryad(tx, m):
    """Снаряд стоит на торце: 1,55 м, медный поясок, жёлтая и красная полосы, наклейка с черепом."""
    g = Geo()
    g.lathe([(0, 0), (0.17, 0), (0.195, 0.03), (0.195, 0.11)], m, None, 28)
    g.lathe([(0.205, 0.11), (0.210, 0.13), (0.210, 0.18), (0.205, 0.20)], MED, None, 28)
    g.lathe([(0.200, 0.20), (0.202, 0.80)], m, None, 28)
    g.lathe([(0.203, 0.80), (0.203, 0.88)], ZHEL, None, 28), g.lathe([(0.2025, 0.88), (0.200, 0.93)], KRAS, None, 28)
    z = np.linspace(0, 1, 10)
    g.lathe([(0.200 - 0.135 * a ** 1.9, 0.93 + 0.46 * a) for a in z], m, None, 28)
    g.lathe([(0.066, 1.39), (0.070, 1.41), (0.060, 1.47), (0.040, 1.53), (0.014, 1.56), (0, 1.56)], MED, None, 20)
    r = 0.2045
    grid(g, lambda u, v: (r * np.sin((u - 0.5) * 1.15), -r * np.cos((u - 0.5) * 1.15), 0.70 - 0.33 * v), 8, 1, KLEI, rect(tx, "ярлык"), None, True)
    return g.done()


def bochka(tx, k):
    g = Geo()
    x, y, w, h = rect(tx, f"бочка{k}")
    Z = np.array([0, 0.03, 0.36, 0.385, 0.41, 0.74, 0.765, 0.79, 1.12, 1.15])
    Rr = np.array([0.375, 0.385, 0.385, 0.405, 0.385, 0.385, 0.405, 0.385, 0.385, 0.375])
    n = 36
    a = np.linspace(0, 2 * pi, n + 1)
    P = np.stack([np.sin(a)[:, None] * Rr, -np.cos(a)[:, None] * Rr, np.tile(Z, (n + 1, 1))], -1)
    N = np.stack([np.sin(a)[:, None] * np.ones(10), -np.cos(a)[:, None] * np.ones(10), np.zeros((n + 1, 10))], -1)
    U = np.stack([x + w * ((a / (2 * pi) + 0.25) % 1.0)[:, None] * np.ones(10), y + h * (1 - Z / 1.15) * np.ones((n + 1, 1))], -1)
    U[-1, :, 0] = U[-2, :, 0] + (U[1, :, 0] - U[0, :, 0])
    from wheels import grid as setka

    # шов развёртки: где доля перескакивает через единицу, рисунок просто берётся с краю
    for i in range(n):
        if U[i + 1, 0, 0] < U[i, 0, 0]:
            U[i + 1 :, :, 0] += 0
    for i in range(n):
        q = U[i : i + 2].copy()
        if q[1, 0, 0] < q[0, 0, 0]:
            q[1, :, 0] = x + w * 0.999
        setka(g, P[i : i + 2], N[i : i + 2], BOCH[0], q)
    g.lathe([(0.375, 1.15), (0.355, 1.16), (0.345, 1.13), (0, 1.13)], KOR[1] if k else ZHEL, None, 36)
    g.lathe([(0.05, 1.13), (0.05, 1.165), (0, 1.17)], STAL, T_(0.18, 0.05, 0), 14), g.lathe([(0.03, 1.13), (0.03, 1.155), (0, 1.16)], STAL, T_(-0.20, -0.05, 0), 12)
    return g.done()


def cisterna(tx):
    """Лежачая цистерна на опорах, вдоль x, длина 7."""
    g = Geo()
    M = T_(0, 0, 1.95) @ R_("y", 90)
    g.lathe([(0, -3.6), (0.6, -3.52), (1.1, -3.25), (1.32, -2.85), (1.35, -2.6), (1.35, 2.6), (1.32, 2.85), (1.1, 3.25), (0.6, 3.52), (0, 3.6)], KOR[1], M, 52)
    for x in (-2.55, -0.85, 0.85, 2.55):
        g.lathe([(1.36, x - 0.09), (1.385, x - 0.06), (1.385, x + 0.06), (1.36, x + 0.09)], TRUB, M, 52)
    g.lathe([(1.362, -0.35), (1.362, 0.35)], ZHEL, M, 52)
    for x in (-2.0, 2.0):
        g.box((x, 0, 0.45), (0.5, 2.1, 0.9), BET, ch=0.03)
    g.lathe([(0.36, 1.30), (0.36, 1.52), (0.42, 1.54), (0.42, 1.62), (0, 1.66)], TRUB, T_(-0.9, 0, 1.95), 28)
    g.tube([(0.9, 0, 3.2), (0.9, 0, 3.9), (0.9, 0.6, 4.3), (0.9, 6.0, 4.3)], 0.11, RZHA, 14)
    quad(g, (-1.0, -1.42, 1.32), (1, 0, 0), (0, 0, 1), 2.0, 1.4, KLEI, tx.full("треуг"))
    return g.done()


def zemlya_(tx):
    """Срез с объёмом, дёрн, корни, камни, бетонный ящик и сам зал."""
    g = Geo()
    x, y, k, w, h = tx.r["срез"]
    U = lambda a, b: (x + (np.clip(a, TX0 + 0.05, TX0 + TW_ - 0.05) - TX0) * k, y + (TZ1 - b) * k)
    q = rnd(8)

    def stenka(a0, a1, z0, z1):  # кусок среза с буграми
        nu, nv = max(2, int((a1 - a0) / 0.45)), max(2, int((z1 - z0) / 0.45))
        A, Z = np.meshgrid(np.linspace(a0, a1, nu + 1), np.linspace(z0, z1, nv + 1), indexing="ij")
        B = 0.16 * np.sin(A * 1.3 + 2 * np.sin(Z * 0.9)) + 0.11 * np.sin(A * 3.1 + Z * 2.3) + 0.07 * np.sin(Z * 4.7 - A)
        P = np.stack([A, -0.10 + 0.6 * B, Z], -1)
        n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
        n /= np.linalg.norm(n, axis=-1, keepdims=True)
        n[n[..., 1] > 0] *= -1
        from wheels import grid as setka

        u, v = U(A, Z)
        setka(g, P, n, SREZ, np.stack([u, v], -1))

    a, b, z0, z1 = X0 - 1.0, X1 + 1.0, HF - 1.3, HC + 2.3
    stenka(-40, a, 0, HS - 0.25), stenka(b, 40, 0, HS - 0.25), stenka(a, b, z1, HS - 0.25), stenka(a, b, 0, z0)
    # бетонная рама проёма: лицо по рисунку и толщина
    for (p0, p1, r0, r1) in ((a, b, HC, z1), (a, b, z0, HF), (a, X0, HF, HC), (X1, b, HF, HC)):
        P = [(p0, -0.35, r0), (p1, -0.35, r0), (p1, -0.35, r1), (p0, -0.35, r1)]
        g.face(P, SREZ, [tuple(map(float, U(px, pz))) for px, _, pz in P])
    g.box(((a + b) / 2, 0.0, z1 - 0.02), (b - a, 0.9, 0.05), BET), g.box(((a + b) / 2, 0.0, z0), (b - a, 0.9, 0.05), BET)
    for s in (-1, 1):
        g.box((s * (X1 + 1.0), 0, (z0 + z1) / 2), (0.05, 0.9, z1 - z0), BET)
    quad(g, (-14.4, -0.44, HC + 0.20), (1, 0, 0), (0, 0, 1), 28.8, 1.9, VYV, tx.full("балка"))
    # зал: пол, потолок, задняя и боковые стены
    D_ = 20.0
    f = tx.full
    for i in range(3):
        for j in range(2):
            xx, yy = X0 + 9.6 * i, 10 * j
            g.face([(xx, yy - (0.4 if j == 0 else 0), HF), (xx + 9.6, yy - (0.4 if j == 0 else 0), HF), (xx + 9.6, yy + 10, HF), (xx, yy + 10, HF)], BETP, f("пол"))
            g.face([(xx, yy + 10, HC), (xx + 9.6, yy + 10, HC), (xx + 9.6, yy, HC), (xx, yy, HC)], BETT, f("бетон1"))
        g.face([(xx, D_, HF), (xx + 9.6, D_, HF), (xx + 9.6, D_, HC), (xx, D_, HC)], BETT, f("бетон0"))
    for s in (-1, 1):
        for j in range(2):
            P = [(s * X1, 10 * j, HF), (s * X1, 10 * j + 10, HF), (s * X1, 10 * j + 10, HC), (s * X1, 10 * j, HC)]
            g.face(P if s < 0 else P[::-1], BETT, f("бетон0"))
    for sx in (-4.8, 4.8):  # колонны и балки
        for yy in (1.6, 7.2, 12.8):
            g.box((sx, yy, (HF + HC) / 2), (0.95, 0.95, HC - HF), BET, ch=0.05)
            for i in range(5):
                g.box((sx, yy, HF + 0.16 + 0.32 * i), (0.97, 0.97, 0.17), ZHEL if i % 2 == 0 else CHER, ch=0.05)
        g.box((sx, 8.0, HC - 0.45), (0.8, 16.5, 0.9), BET, ch=0.05)
    for yy in (1.6, 7.2, 12.8):
        g.box((0, yy, HC - 0.30), (28.6, 0.6, 0.6), BET, ch=0.05)
    for i, (xx, zz, r) in enumerate(((-13.4, HC - 1.4, 0.24), (-13.4, HC - 2.1, 0.16), (13.5, HC - 1.2, 0.26))):
        g.tube([(xx, 0.3, zz), (xx, 19.5, zz)], r, (RZHA, TRUB, TRUB)[i], 18)
        for yy in (3, 8, 13):
            g.lathe([(r + 0.05, -0.10), (r + 0.09, -0.08), (r + 0.09, 0.08), (r + 0.05, 0.10)], TRUB, T_(xx, yy, zz) @ R_("x", 90), 18)
    # три вентиляционные шахты: от потолка склада к каждому участку
    for i, xx in enumerate((-12.6, 3.4, 12.6)):
        g.tube([(xx, -0.45, z1 + 0.02), (xx, -0.45, HS + 0.55)], 0.30, RZHA, 22)
        for zz in np.arange(z1 + 0.7, HS - 0.2, 1.9):
            g.lathe([(0.32, -0.13), (0.38, -0.11), (0.38, 0.11), (0.32, 0.13)], TRUB, T_(xx, -0.45, zz), 22)
        g.lathe([(0.30, 0.45), (0.56, 0.50), (0.60, 0.58), (0.30, 0.80), (0, 0.86)], RZHA, T_(xx, -0.45, HS + 0.12), 24)
    for _ in range(75):  # камни торчат из среза
        xx, zz = q.uniform(-20, 20), q.uniform(2, HS - 1.4)
        if a - 0.4 < xx < b + 0.4 and z0 - 0.4 < zz < z1 + 0.4:
            continue
        r = 0.12 + 0.55 * q.random() ** 2.6
        th = np.linspace(-pi / 2, pi / 2, 6)
        g.lathe([(max(0, r * cos(e) * (1 + 0.12 * sin(5 * e + xx))), r * 0.72 * sin(e)) for e in th], KAMN[int(q.integers(3))], T_(xx, -0.12, zz) @ R_("y", q.uniform(-40, 40)) @ S_(1.25, 0.8, 1), 11)
    for _ in range(70):  # корни висят из-под дёрна
        xx, l = q.uniform(-18, 18), q.uniform(0.6, 2.7)
        P = [(xx, -0.22, HS - 0.3)]
        d = q.normal(0, 0.35)
        for i in range(5):
            d += q.normal(0, 0.35)
            P.append((P[-1][0] + l / 5 * sin(d), -0.24 - 0.05 * q.random(), P[-1][2] - l / 5 * cos(d)))
        g.tube(P, q.uniform(0.018, 0.055), KORN, 6)
    # верх: плиты участков и дёрн
    quad(g, (-14.1, -0.3, HS), (1, 0, 0), (0, 1, 0), 9.4, 24, mir.SOILT, tx.full("pashnya"))
    quad(g, (4.7, -0.3, HS), (1, 0, 0), (0, 1, 0), 9.4, 24, BETP, tx.full("пол"))
    for x0_, x1_ in ((-60, -14.1), (-4.7, 4.7), (14.1, 60)):
        quad(g, (x0_, -0.3, HS - 0.02), (1, 0, 0), (0, 1, 0), x1_ - x0_, 90, DERD)
    quad(g, (-14.1, 23.7, HS - 0.03), (1, 0, 0), (0, 1, 0), 28.2, 66, DERD)
    for i in range(16):  # гребни пашни у среза
        xx = -13.8 + 0.6 * i
        F_ = [(xx + 0.30 * s, -0.42 - 0.02 * abs(s), HS - 0.08 + 0.20 * (1 - s * s)) for s in np.linspace(-1, 1, 7)]
        g.loft(F_, [(p[0] + 0.6, 24.0, p[2]) for p in F_], mir.SOILT) if hasattr(g, "loft") else None
    for i in range(9000):  # трава: у среза гуще
        near = i % 3 > 0
        xx, yy = q.uniform(-22, 22), q.uniform(-0.45, 0.6) if near else q.uniform(0, 16)
        if -14.1 < xx < -4.7 or 4.7 < xx < 14.1:
            if not near or q.random() < 0.75:
                continue
        hh, bb = q.uniform(0.18, 0.55), q.uniform(-0.12, 0.12)
        g.face([(xx - 0.03, yy, HS - 0.05), (xx + 0.03, yy, HS - 0.05), (xx + bb, yy - 0.05, HS + hh)], DERN if q.random() < 0.6 else DERD)
    return g.done()


def zabor(g):
    """Колючая проволока вокруг части и жерди фермы — граница участков видна сбоку."""
    for i in range(7):
        x = 4.9 + 1.5 * i
        g.box((x, 11.0, HS + 1.1), (0.10, 0.10, 2.2), STAL)
        g.tube([(x, 11.0, HS + 2.2), (x, 10.6, HS + 2.55)], 0.04, STAL, 6)
    for z in (0.5, 1.1, 1.7, 2.2, 2.5):
        g.tube([(4.9 + 9.0 * u, 11.0 - (0.35 if z > 2.3 else 0), HS + z - 0.05 * sin(u * 6 * pi) ** 2) for u in np.linspace(0, 1, 25)], 0.018, STAL, 5)
    for i in range(6):
        x = -4.4 + 1.76 * i
        g.box((x, 9.0, HS + 0.8), (0.20, 0.18, 1.6), t02.TRIMW, ch=0.03)
        if i < 5:
            for z in (0.5, 1.0, 1.4):
                g.box((x + 0.88, 8.88, HS + z), (1.8, 0.06, 0.16), t02.TRIMW, ch=0.012)
    return g


def vesh(tx):
    """Рисунки для листа."""
    tx.add("срез", TW_, TH_, razrez, 66)
    tx.add("бетон0", 10, 10, lambda c: beton_(c, sd=1), 90), tx.add("бетон1", 10, 10, lambda c: beton_(c, sd=2), 60)
    tx.add("пол", 10, 10, lambda c: beton_(c, sd=3, pol=1), 90)
    tx.add("балка", 28.8, 1.9, balka, 120), tx.add("щит", 9, 5, tabl, 110)
    tx.add("ярлык", 3, 4, yarlyk, 70), tx.add("треуг", 4, 2.8, lambda c: treug(c, 2, 1.55, 1.15), 90)
    for i, (a, b) in enumerate((("c4942c", "5c3018"), ("4c6c70", "2c2428"), ("8c4430", "341818"))):
        tx.add(f"бочка{i}", 24, 11.5, lambda c, a=a, b=b: bochka_(c, a, b), 32)


def init():
    if "pl" in _K:
        return _K
    D = _K
    plus = mir.atlas_plus
    mir.atlas_plus = lambda f, n=4096: plus(lambda tx: (f(tx), vesh(tx), _K.__setitem__("tx", tx)), n + 7200)
    M = mir.init()
    mir.atlas_plus = plus
    tx = _K["tx"]
    D["mir"] = M
    D["земля"] = zemlya_(tx)
    D["забор"] = zabor(Geo()).done()
    sn = [snaryad(tx, m) for m in KOR]
    bo = [bochka(tx, k) for k in range(3)]
    D["бочка"], D["снаряд"] = bo, sn
    q = rnd(14)
    L = [[], [], []]  # вещи по пролётам
    for i in range(9):  # левый пролёт: строй снарядов
        for j in range(9):
            L[0].append((sn[(i * 2 + j) % 3], T_(-13.3 + 0.92 * i, 1.6 + 1.25 * j, HF + 0.16) @ R_("z", q.uniform(-14, 14)) @ S_(1.35)))
    for i in range(9):
        for j in range(9):
            L[2].append((sn[(i + j) % 3], T_(5.95 + 0.92 * i, 1.6 + 1.25 * j, HF + 0.16) @ R_("z", q.uniform(-14, 14)) @ S_(1.35)))
    for s in (-1, 1):  # средний пролёт: бочки штабелем, между ними проход
        for i in range(3):
            for j in range(9):
                for lv in range(3 if j > 0 else 2):
                    if lv == 2 and q.random() < 0.35:
                        continue
                    L[1].append((bo[int(q.integers(3))], T_(s * (1.75 + 0.92 * i) + q.normal(0, 0.03), 1.8 + 1.15 * j + q.normal(0, 0.04), HF + 0.16 + 1.20 * lv) @ R_("z", q.uniform(-35, 35)) @ S_(1.04)))
    g = Geo()
    for a, b in ((-13.3 + 0.92 * 4, 8.6), (5.95 + 0.92 * 4, 8.6)):  # поддоны
        for j in range(9):
            for d in (-0.25, 0.25):
                g.box((a, 1.6 + 1.25 * j + d, HF + 0.10), (b, 0.30, 0.10), KORN)
    for s in (-1, 1):
        for j in range(9):
            g.box((s * 2.67, 1.8 + 1.15 * j, HF + 0.10), (2.9, 0.9, 0.10), KORN)
    for x in (-9.6, 0, 9.6):  # лампы под потолком
        for y in (3.4, 9.2, 15.2):
            g.box((x, y, HC - 0.95), (3.4, 0.42, 0.10), CHER), g.box((x, y, HC - 1.02), (3.2, 0.28, 0.06), LAMPA)
            for e in (-1.3, 1.3):
                g.tube([(x + e, y, HC - 0.9), (x + e, y, HC)], 0.025, CHER, 6)
    D["зал"] = g.done()
    g = Geo()
    g.box((0, 0, 0), (6.6, 0.12, 3.7), CHER, ch=0.02)
    quad(g, (-3.2, -0.07, -1.78), (1, 0, 0), (0, 0, 1), 6.4, 3.56, VYV, tx.full("щит"))
    D["щит"] = g.done()
    D["цист"] = cisterna(tx)
    D["пролёты"] = [skleit(a) for a in L]
    q = rnd(17)
    K = []
    for x, z in ((-10.6, 33.0), (-7.4, 30.2), (-3.4, 32.4), (-0.6, 29.6), (1.6, 33.4), (5.6, 30.8), (8.2, 33.2), (10.6, 29.8), (-15.6, 31.0), (15.8, 32.2)):
        K.append((bo[int(q.integers(3))], T_(x, 0.02, z) @ R_("y", q.uniform(-125, 125)) @ R_("x", q.uniform(-16, 16)) @ R_("z", q.uniform(-20, 20)) @ S_(1.75) @ T_(0, 0, -0.57)))
    D["клад"] = skleit(K)
    g = Geo()
    for x, y, r in ((0.55, 3.4, 0.55), (-0.75, 5.2, 0.42), (0.35, 7.6, 0.75), (-0.5, 11.0, 0.6), (3.9, 0.7, 0.5), (-4.1, 0.5, 0.45)):
        a = np.linspace(0, 2 * pi, 49)[:-1]
        e = r * (1 + 0.13 * np.sin(2 * a + x) + 0.09 * np.sin(3 * a + y) + 0.06 * np.sin(5 * a))
        g.face([(x + 1.25 * k * cos(b), y + 0.85 * k * sin(b), HF + 0.012) for b, k in zip(a, e)], KAPL)
    D["лужи"] = g.done()
    p = Place.__new__(Place)
    p.__dict__.update(M["pls"][1].__dict__)
    p.SK = mir.nebo(2.0)  # над полигоном ночь
    p.L = unit(np.array([-0.50, -0.42, 0.76]))
    p.fog = np.asarray(M["pls"][1].fog).copy()
    p.fog[3] = 46.0  # до склада и участков дымка не доходит, она только вдали
    p.hgt = 60.0
    D["pl"] = p
    return D


def zhily():
    """Трещины с отравой: растут от склада вверх, к траве. [(линия, длины, откуда начинать, толщина)]"""
    if "жилы" in _K:
        return _K["жилы"]
    q = rnd(44)
    out = []

    def vetka(p, d, s0, w, top, gl):
        P, S = [p], [0.0]
        while P[-1][1] < top and len(P) < 40:
            d = 0.70 * d + q.normal(0, 0.46)
            l = q.uniform(0.28, 0.62)
            P.append((P[-1][0] + l * sin(d), P[-1][1] + l * max(0.15, cos(d))))
            S.append(S[-1] + l)
            if gl < 2 and len(P) > 2 and q.random() < (0.22, 0.10)[gl]:
                vetka(P[-1], d + q.choice([-1, 1]) * q.uniform(0.7, 1.2), s0 + S[-1], w * 0.62, P[-1][1] + q.uniform(0.8, 2.6), gl + 1)
        out.append((np.array(P), np.array(S), s0, w))

    for x in (-12.2, -6.4, -0.6, 5.0, 11.4):  # пять трещин на весь склад, не частокол
        vetka((x + q.uniform(-0.5, 0.5), HC + 2.15), q.normal(0, 0.2), 0.0, q.uniform(0.10, 0.17), HS - 0.15, 0)
    _K["жилы"] = out
    return out


def _para():
    """Череп из пара: путь с дырами глаз, носа и зубов; размер 1 — половина ширины."""
    if "пар" not in _K:
        U = skia.Op(ell(0, -0.26, 0.74, 0.68), rr(-0.44, 0.08, 0.88, 0.56, 0.20), skia.PathOp.kUnion_PathOp)
        for s in (-1, 1):
            U = skia.Op(U, ell(s * 0.30, -0.16, 0.21, 0.24), skia.PathOp.kDifference_PathOp)
        U = skia.Op(U, poly([(0, 0.02), (0.11, 0.24), (-0.11, 0.24)]), skia.PathOp.kDifference_PathOp)
        for x in (-0.20, 0.0, 0.20):
            U = skia.Op(U, rr(x - 0.030, 0.40, 0.060, 0.26, 0.02), skia.PathOp.kDifference_PathOp)
        _K["пар"] = U
    return _K["пар"]


def cherep_par(c, x, y, r, a, u, f=0.0):
    """Клуб зелёного пара с черепом внутри. a — сила, u — возраст 0…1, f — своя фаза."""
    if a <= 0.01 or r < 1.5:
        return
    q = rnd(int(f * 97) % 997)
    c.save(), c.translate(x, y), c.rotate(9 * sin(f * 7 + 5 * u)), c.scale(r, r)
    for i in range(7):  # клубы вокруг и хвост вниз
        b = q.uniform(0, 2 * pi)
        k = q.uniform(0.55, 1.0) * (1 + 0.5 * u)
        X_, Y_ = 0.75 * cos(b) * (1 + 0.4 * u), 0.25 + 0.95 * abs(sin(b)) * (1.0 + 0.7 * u) - 0.25
        c.drawPath(ell(X_, Y_, k * 0.78, k * 0.62), pt("58c83c", 0.26 * a, blur=0.22))
    c.drawPath(ell(0, 0, 0.95 + 0.25 * u, 0.98 + 0.2 * u), pt("2c7c34", 0.62 * a, blur=0.16))
    bl = 0.028 + 0.10 * u ** 2
    c.drawPath(_para(), pt("b8ff70", 0.92 * a, blur=bl))
    c.drawPath(ell(-0.20, -0.52, 0.34, 0.20), pt("f4ffd8", 0.50 * a, blur=0.09))
    c.restore()


def rozhd(t, shag, zhizn, sdvig=0.0):
    """Кто из пара сейчас в воздухе: [(номер, возраст 0…1)]."""
    k1 = int(np.floor((t - sdvig) / shag))
    return [(k, (t - sdvig - k * shag) / zhizn) for k in range(k1 - int(zhizn / shag) - 1, k1 + 1) if 0 <= (t - sdvig - k * shag) / zhizn < 1]


def naverhu(X, t):
    """Трактор, корова и всё, что стоит на участках; танк — отдельной сеткой (tank)."""
    D = init()
    M = D["mir"]
    X.add(D["забор"])
    traktor.put(X, M["f"], T_(XP[0] - 0.6, 3.4, HS + 0.10) @ R_("z", 188) @ S_(1.32), 200 * t, 0.7, t, 0.0)
    cs = 1.75
    B = T_(XP[1] + 1.4, 3.0, HS) @ R_("z", 180) @ S_(cs)
    H = T_(XP[1] + 1.4, 3.0, HS) @ R_("z", 180) @ S_(cs) @ T_(0, 0, 0) @ R_("y", 6 + 4 * sin(t * 1.6))
    if "ph" not in D:  # где голова у спокойной коровы: шея начинается из тела
        D["ph"] = np.array([0.0, 0.0, 1.62])
    H = B @ T_(*D["ph"]) @ R_("y", 8 + 5 * sin(t * 1.6)) @ T_(0, 0, 0)
    korova.put(X, M["g"]["cow"], H, t, B, 3 + 3 * sin(t * 5))
    g = D.get("таблички")
    if g is None:
        g = Geo()
        for i in range(3):
            Me.tablo(g, D["tx"], i + 1, T_((-11.6, -3.7, 5.6)[i], 0.35, HS) @ S_(1.12))
        D["таблички"] = g = g.done()
    X.add(g)


def tank(t, v):
    """Танк и вышка из сцены с танком, переставленные на третий участок; остальная часть остаётся там."""
    r = tankr.scene(87.0, house=(T_(0, 0, -900), T_(0, 0, -900), 0.0), view=v, smoke=False)
    P = r[1]
    V, N, T, G, U = P.X
    V, N = V.copy(), N.copy()
    x, y, z = V.T
    a = (abs(y) < 2.3) & (x > -8.5) & (x < 5.2) & (z > -1) & (z < 6)
    b = (x > 2.6) & (x < 8.8) & (y > 3.6) & (y < 9.4) & (z > -1)
    for ok, M in ((a, T_(XP[2] - 0.2, 4.4, HS) @ R_("z", 50) @ S_(0.98)), (b, T_(XP[2] + 2.6, 13.5, HS) @ S_(1.0) @ T_(-5.7, -6.5, 0))):
        V[ok] = V[ok] @ M[:3, :3].T + M[:3, 3]
        q = N[ok] @ M[:3, :3].T
        N[ok] = q / np.maximum(np.linalg.norm(q, axis=1, keepdims=True), 1e-9)
    T = np.asarray(T)
    k = a[T].all(1) | b[T].all(1)
    G = np.asarray(G)
    P.X = V, N, T[k], G[k] if len(G) == len(T) else G, U
    P.B, P.K = [], []
    return P


def luzha(X, n):
    """Зелёная лужа из бочки: растёт, доходит до края пола и стекает по бетону. n — секунд с падения."""
    if n <= 0:
        return
    k = 1 - exp(-n * 3.2)
    g = Geo()
    a = np.linspace(0, 2 * pi, 97)[:-1]
    r = (0.35 + 0.95 * k) * (1 + 0.10 * np.sin(2 * a + 1) + 0.07 * np.sin(3 * a + 2) + 0.05 * np.sin(5 * a))
    P = [(-0.15 + 1.35 * q * cos(b), max(-0.40, 0.10 + 0.72 * q * sin(b)), HF + 0.02) for b, q in zip(a, r)]
    g.face(P, KAPL)
    e = r * (0.80 + 0.05 * np.sin(4 * a))  # гладь светлее края, на ней отблеск лампы: лужа жидкая, а не вырезанная
    g.face([(-0.17 + 1.35 * v * cos(b), max(-0.31, 0.13 + 0.72 * v * sin(b)), HF + 0.024) for b, v in zip(a, e)], KAPS)
    for x, y, u, w in ((-0.62, 0.42, 0.34, 0.045), (0.30, 0.50, 0.20, 0.030), (0.62, 0.06, 0.12, 0.022), (-0.95, 0.08, 0.09, 0.020)):
        g.face([(x * k + u * k * cos(b), y * k + w * k * sin(b) + 0.03 * sin(2 * b), HF + 0.030) for b in np.linspace(0, 2 * pi, 25)[:-1]], KAPB)
    q = rnd(6)
    for i in range(9):  # струйки по торцу
        x = -1.15 + 0.27 * i + q.uniform(-0.06, 0.06)
        l = q.uniform(0.35, 1.15) * cl((n - 0.12 - 0.05 * abs(i - 4)) / 0.55)
        if l > 0.02:
            w = q.uniform(0.035, 0.07)
            g.tube([(x, -0.34, HF + 0.025), (x, -0.43, HF + 0.0), (x, -0.45, HF - l * 0.5), (x, -0.45, HF - l)], w, KAPL, 10)
            g.lathe([(0, -1.35 * w), (w * 0.9, -0.7 * w), (1.15 * w, 0), (0.7 * w, 1.2 * w)], KAPL, T_(x, -0.45, HF - l), 12)
    X.add(g.done())
    X.light((-0.1, -0.5, HF + 0.55), "8cff48", 3.4, 1.5 * k)
