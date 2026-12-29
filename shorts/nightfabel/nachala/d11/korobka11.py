"""Коробка шефа: он собрался на пенсию. На картоне крупно «НА ПЕНСИЮ», внутри заявление, удочка с поплавком и соломенная шляпа. Метры, начало — середина дна."""
from forma import *
import kab11 as K, shef11 as Sh

W_, D_, H_ = 0.285, 0.215, 0.165
KART = mat2("dcae7c", "b58356", "6a4534", "2c1a1c", "ffe6bc", "a87c58", hard=0, hiw=0.06, line=0.45)
KARV = mat2("a8784e", "7c5238", "3c2624", "1a1014", "d8a878", "74503c", hard=0, hiw=0.0, line=0.35)
SKOT = mat2("ecd09c", "c8a066", "7c5838", "3a2420", "fff8dc", "c0a070", hard=0, hiw=0.7, line=0.2)
FARF = mat2("ffffff", "dfe2f0", "8c90b4", "343858", "ffffff", "aab0d0", hard=0, hiw=0.8, line=0.4)
KRASN = mat2("ec5450", "b02c38", "50141f", "260a10", "ffc8b8", "a03038", hard=0, hiw=0.7, line=0.3)
RAMA = mat2("d89c58", "a06434", "4c2820", "20100e", "ffe4a8", "8c5838", hard=0, hiw=0.7, line=0.4)
LISTB = mat2("ffffff", "ece4da", "a498a8", "3c3450", "ffffff", "ccc0c4", tex=1, hard=0, hiw=0.0, line=0.25)
LISTZ = mat2("ffffff", "eee6dc", "b0a4b0", "3c3450", "ffffff", "ccc0c4", tex=1, hard=0, hiw=0.0, line=0.25)  # лист заявления: тонкий, тени сам на себя не роняет
LISTI = mat2("e8dccc", "c4b4ac", "6c6074", "2c2438", "ffffff", "a89ca0", hard=0, hiw=0.0, line=0.2)
SOLOM = mat2("f6dc98", "d4aa5c", "8a6038", "3c2820", "fff6d4", "c89c5c", hard=0, hiw=0.15, line=0.5)
PROBK = mat2("d8a070", "a87048", "5c3428", "2c181a", "ffd8a8", "a06c4c", hard=0, hiw=0.1, line=0.3)
UDIL = mat2("e8b84c", "b07c2c", "5c3820", "2c1a14", "fff0b0", "a87c38", hard=0, hiw=0.8, line=0.3)
un_ = lambda v: v / np.linalg.norm(v)
_K = {}


def ugol(c):
    """Загиб правого верхнего угла: одинаковый на листе в коробке и в уничтожителе."""
    P = Sh.PW
    c.drawPath(poly([(P - 2.6, 0), (P, 2.6), (P, 0)]), pt("d8ccc0"))
    c.drawPath(poly([(P - 2.6, 0), (P - 2.5, 2.5), (P, 2.6)]), pt("ffffff")), c.drawPath(poly([(P - 2.6, 0), (P - 2.5, 2.5), (P, 2.6)]), pt(sh=lin(P - 2.6, 2.6, P - 0.6, 0.6, [C("8c7c94", 0.55), C("ffffff", 0.0)])))
    c.drawLine(P - 2.6, 0, P, 2.6, pt("8c7c94", 0.9, 0.07))


def foto(c):
    """Снимок в рамке: озеро, поплавок и лодка."""
    c.drawRect(skia.Rect.MakeWH(12, 15), pt(sh=lin(0, 0, 0, 8, ["7cc4f0", "fce4b8"])))
    c.drawCircle(8.8, 4.6, 1.3, pt("fff4c8"))
    c.drawPath(poly([(0, 8), (3, 4.6), (5.4, 7.2), (8, 5.2), (12, 8.2)]), pt("5c8c78"))
    c.drawRect(skia.Rect.MakeXYWH(0, 7.8, 12, 7.2), pt(sh=lin(0, 7.8, 0, 15, ["6cb4d8", "2c5c94"])))
    c.drawPath(poly([(2.2, 10.4), (8.6, 10.4), (7.6, 12.0), (3.2, 12.0)]), pt("a85c34"))
    c.drawCircle(5.0, 8.2, 0.85, pt("f0b890")), c.drawPath(rr(4.0, 9.0, 2.0, 1.8, 0.5), pt("2c3c70")), c.drawPath(rr(4.0, 7.2, 2.0, 0.55, 0.2), pt("f4e0a0"))
    c.drawLine(5.8, 9.6, 10.6, 6.6, pt("3c2420", 1, 0.16)), c.drawLine(10.6, 6.6, 10.6, 11.0, pt("ffffff", 0.9, 0.06)), c.drawCircle(10.6, 11.0, 0.28, pt("e83c3c"))


def metka(c):
    """Наклейка во весь бок: 26 × 11,5, буквы маркером."""
    c.drawPath(rr(0, 0, 26, 11.5, 0.5), pt("fffaf0")), c.drawPath(rr(0.45, 0.45, 25.1, 10.6, 0.35), pt("c02c3c", 1, 0.34))
    for s_, y, h in (("НА", 3.3, 3.5), ("ПЕНСИЮ", 7.75, 5.2)):
        lab(c, s_, 13, y, h * min(1, 23.4 / lwid(s_, h, BLACK())), BLACK(), pt("c81f34"))


def risunki(tx):
    """Положить рисунки на лист комнаты."""
    tx.add("kor_list", 21, 29.7, lambda c: (Sh.zayav(c), ugol(c)), 40)
    tx.add("kor_foto", 12, 15, foto, 30)
    tx.add("kor_metka", 26, 11.5, metka, 34)


import go

go.NOSH |= {LISTZ, LISTI}


def korobka(tx):
    if id(tx) in _K:
        return _K[id(tx)]
    g = Geo()
    w, d, h, s = W_ / 2, D_ / 2, H_, 0.0045
    for M, a, b in ((T_(0, -d, 0), w, 0), (T_(0, d, 0) @ R_("z", 180), w, 0), (T_(-w, 0, 0) @ R_("z", -90), d, 1), (T_(w, 0, 0) @ R_("z", 90), d, 1)):
        g.box((0, s / 2, h / 2), (2 * a, s, h), KART, M)
        g.box((0, s + 0.0006, h / 2), (2 * a - 2 * s, 0.0008, h - 0.002), KARV, M)
        # клапан отогнут наружу и вниз
        if a == w and M[1, 3] < 0:
            continue  # передний заправлен внутрь: наклейка видна целиком
        L, u = (0.085, 62 if b else 50)
        g.box((0, 0, -L / 2), (2 * a - 0.006, 0.0038, L), KART, M @ T_(0, -0.002, h) @ R_("x", -(90 - u)))
    g.box((0, 0, 0.003), (2 * w - 0.004, 2 * d - 0.004, 0.004), KARV)
    g.box((0, 0, 0.055), (2 * w - 0.014, 2 * d - 0.014, 0.003), KARV)  # внутри бумаги почти доверху
    # шляпа: лежит на правом краю коробки, тульей кверху
    M = T_(0.098, 0.050, 0.176) @ R_("y", 13) @ R_("x", 15)
    g.lathe([(0.104, 0.000), (0.106, 0.003), (0.102, 0.006), (0.070, 0.001), (0.058, 0.002)], SOLOM, M, 48)
    g.lathe([(0.058, 0.000), (0.061, 0.004), (0.060, 0.020)], KRASN, M, 48)
    g.lathe([(0.0595, 0.020), (0.056, 0.048), (0.046, 0.060), (0.030, 0.057), (0, 0.050)], SOLOM, M, 48)
    # удочка: стоит в дальнем углу, на конце леска с поплавком
    A, d_ = np.array([0.112, 0.082, 0.058]), un_(np.array([0.10, 0.10, 0.985]))
    P = [tuple(A + d_ * L_ + np.array([0.055, 0, 0]) * (L_ / 0.80) ** 3) for L_ in np.linspace(0, 0.80, 22)]
    for i, (p, q) in enumerate(zip(P[:-1], P[1:])):
        g.tube([p, q], (0.0085 if i < 7 else 0.0052 - 0.00022 * (i - 7)), PROBK if i < 7 else UDIL, 10)
    for i in (9, 13, 17, 21):  # кольца
        x, y, z = P[min(i, 21)]
        g.tube([(x + 0.008 * cos(a), y - 0.009 + 0.008 * sin(a), z) for a in np.linspace(0, 2 * pi, 13)], 0.0012, SKOT, 6)
    x, y, z = P[8]
    g.lathe([(0, -0.012), (0.024, -0.012), (0.026, -0.008), (0.018, -0.006), (0.018, 0.006), (0.026, 0.008), (0.024, 0.012), (0, 0.012)], KRASN, T_(x - 0.004, y - 0.030, z) @ R_("y", 90), 28)
    x, y, z = P[-1]
    g.tube([(x, y - 0.012, z), (x + 0.004, y - 0.020, z - 0.17), (x + 0.002, y - 0.022, z - 0.345)], 0.0009, LISTB, 5)
    Mp = T_(x + 0.002, y - 0.022, z - 0.40)
    g.lathe([(0, 0.055), (0.003, 0.054), (0.003, 0.034), (0.013, 0.022), (0.0165, 0.006)], KRASN, Mp, 22), g.lathe([(0.0165, 0.006), (0.012, -0.012), (0.003, -0.022), (0.0025, -0.040), (0, -0.041)], FARF, Mp, 22)
    # заявление стоит у передней стенки, верхняя половина выше борта
    Ml = T_(-0.046, -d + 0.014, 0.058) @ R_("x", -7)
    q = lambda x, z, y=0.0: tuple((Ml @ np.array([x, y, z, 1.0]))[:3])
    n = 10
    for i in range(n):  # лист чуть выгнут
        z0, z1 = 0.255 * i / n, 0.255 * (i + 1) / n
        b = lambda z: 0.006 * (z / 0.255) ** 2
        P = [q(-0.0902, z0, b(z0)), q(0.0902, z0, b(z0)), q(0.0902, z1, b(z1)), q(-0.0902, z1, b(z1))]
        x_, y_, w1, h1 = rect(tx, "kor_list")
        uv = [(x_, y_ + h1 * (1 - i / n)), (x_ + w1, y_ + h1 * (1 - i / n)), (x_ + w1, y_ + h1 * (1 - (i + 1) / n)), (x_, y_ + h1 * (1 - (i + 1) / n))]
        g.face(P, LISTZ, uv), g.face([(a_, b_ + 0.0012, c_) for a_, b_, c_ in P[::-1]], LISTI)
    # ярлык на картоне
    g.face([(-0.130, -d - 0.0012, 0.026), (0.130, -d - 0.0012, 0.026), (0.130, -d - 0.0012, 0.141), (-0.130, -d - 0.0012, 0.141)], LISTB, tx.full("kor_metka"))
    _K[id(tx)] = g.done()
    return _K[id(tx)]


def postavit(X, D, M):
    X.add(korobka(D["tx"]), M)
