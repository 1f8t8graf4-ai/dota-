"""Отдел полиции для сцены 23 (30.12): стол дежурного с телефоном на шнуре, протокол, фуражка, наручники; решётка, скамья, плакат с митинга. Метры, пол z = 0."""
from obsch14 import *
import kit
from forma import grid, rbox
from osnova import skydome
from hvat14 import Hvat, palka

_O = {}
m2 = mat2
RIS_ = m2("ffffff", "c8c8d8", "54586c", "1c2030", "ffffff", "a8acc0", tex=1, hard=0, hiw=0.1, line=0.3)
STEN = m2("d8d4c0", "a09c9c", "4c4c60", "1c2030", "fff8e0", "84828c", hard=0, hiw=0.05, line=0.0)
STEN2 = m2("4c8c84", "306464", "14343c", "08181e", "a0d8c8", "245054", hard=0, hiw=0.25, line=0.2)
DERV = m2("b87c4c", "84502c", "40241c", "1c1010", "ffd8a0", "643c28", hard=0, hiw=0.35, line=0.5)
MET = m2("7c8ca8", "4c5874", "1c2438", "0a0e1a", "f0f8ff", "3c4864", hard=0, hiw=0.9, line=0.55, ref=0.12)
HROM = m2("f4f8ff", "a0acc4", "30384c", "10141e", "ffffff", "8490a8", hard=0, hiw=1.0, line=0.4, ref=0.4)
CHER = m2("343c54", "1c2238", "0a0e1c", "04060c", "b8c8f0", "242c44", hard=0, hiw=0.9, line=0.5)
SIN = m2("3c5490", "24345c", "10182c", "080c18", "a0b8f0", "1c2848", hard=0, hiw=0.15, line=0.5)
KRAS = m2("e84c48", "a82830", "4c1020", "200810", "ffc0b0", "7c1c28", hard=0, hiw=0.6, line=0.4)
ZOL = m2("ffd868", "c89030", "644018", "2c1c0c", "fff8d0", "9c6c24", hard=0, hiw=1.0, line=0.4, ref=0.3)
BELB = m2("f8f8fc", "c0c4d8", "5c6480", "20283c", "ffffff", "a4a8c0", hard=0, hiw=0.4, line=0.4)
LAMP = lum("f0f8ff", 0.9)
MIG = [lum("4c7cff", 1.0), lum("ff4c50", 1.0)]


def protokol(c):
    """Протокол А4, 21 × 29,7."""
    c.drawRect(skia.Rect.MakeWH(21, 29.7), pt("fbf8f0"))
    lab(c, "ПРОТОКОЛ", 10.5, 2.6, 1.9, BLACK(), pt("20243c")), lab(c, "о задержании", 10.5, 4.5, 1.05, BOLD(), pt("4c5470"))
    lev = lambda s, x, y, k, f, p: lab(c, s, x + lwid(s, k, f) / 2, y, k, f, p)
    for i, (a, b, kr) in enumerate((("Кто", "ЮЛЯ", "1c2c8c"), ("Где", "митинг", "1c2c8c"), ("За что", "за лес", "c8242c"))):
        y = 7.6 + 3.1 * i
        lev(a, 1.6, y, 1.15, BOLD(), pt("5c6480")), lev(b, 7.0, y - 0.1, 2.3 * min(1, 11.5 / lwid(b, 2.3, BLACK())), BLACK(), pt(kr)), c.drawLine(6.4, y + 1.25, 19.6, y + 1.25, pt("9ca8c0", 1, 0.09))
    q = np.random.default_rng(3)
    for j in range(5):
        y, x = 17.4 + 1.5 * j, 1.6
        P = [(x, y)]
        while x < (19.2 if j < 4 else 11):
            x += 0.18
            P.append((x, y - 0.34 * abs(sin(3.1 * x + j)) * (0.4 + 0.6 * q.random())))
        c.drawPath(put_(P), pt("2c3c8c", 0.9, 0.15))
    c.save(), c.translate(15.2, 26.0), c.rotate(-14)
    c.drawCircle(0, 0, 2.7, pt("3448b8", 0.75, 0.28)), c.drawCircle(0, 0, 1.9, pt("3448b8", 0.75, 0.12)), lab(c, "ОТДЕЛ", 0, -0.35, 0.95, BLACK(), pt("3448b8", 0.8)), lab(c, "№ 12", 0, 0.75, 0.95, BLACK(), pt("3448b8", 0.8)), c.restore()


def plakat(c):
    """Тот самый плакат с митинга, 90 × 60: помят, угол оторван."""
    c.drawRect(skia.Rect.MakeWH(90, 60), pt("f4ecdc")), c.drawRect(skia.Rect.MakeWH(90, 60), pt(sh=lin(0, 0, 90, 60, [C("ffffff", 0.3), C("a89c94", 0.45)])))
    lab(c, "ЛЕС —", 45, 19, 25, BLACK(), pt("28304c")), lab(c, "ЛЮДЯМ", 44, 44, 25 * min(1, 74 / lwid("ЛЮДЯМ", 25, BLACK())), BLACK(), pt("d0202c"))
    for x, y, k in ((10, 14, 1.0), (80, 15, 0.8)):
        for j in range(3):
            c.drawPath(kit.poly([(x - 6 * k + j * 1.4 * k, y + 2 - j * 4 * k + 4), (x + 6 * k - j * 1.4 * k, y + 2 - j * 4 * k + 4), (x, y - 5 - j * 4 * k + 4)]), pt("2c9c5c"))
    for P in (((0, 22), (38, 26), (90, 18)), ((30, 0), (34, 30), (26, 60)), ((64, 0), (60, 26), (70, 60))):
        c.drawPath(put_(P), pt("8c7c78", 0.55, 0.5)), c.drawPath(put_([(x + 0.6, y + 0.5) for x, y in P]), pt("ffffff", 0.8, 0.4))
    c.drawPath(ell(66, 50, 9, 4), pt("5c4c48", 0.30, blur=1.2))
    for i in range(6):
        c.drawPath(ell(62 + 2.4 * i, 49 + 1.2 * (i % 2), 0.9, 2.2), pt("4c3c38", 0.45))  # след подошвы


def vyveska(c):
    c.drawPath(rr(0, 0, 120, 26, 3), pt(sh=lin(0, 0, 0, 26, ["2c50a8", "18306c"]))), c.drawPath(rr(1.4, 1.4, 117.2, 23.2, 2.2), pt("ffffff", 0.9, 0.7))
    lab(c, "ДЕЖУРНАЯ ЧАСТЬ", 60, 13.4, 12.4 * min(1, 108 / lwid("ДЕЖУРНАЯ ЧАСТЬ", 12.4, BLACK())), BLACK(), pt("ffffff"))


def stend(c):
    """Стенд 80 × 100: «Их разыскивают», тёмные силуэты."""
    c.drawRect(skia.Rect.MakeWH(80, 100), pt("e8e4d8")), c.drawRect(skia.Rect.MakeWH(80, 17), pt("c83038")), lab(c, "РАЗЫСКИВАЮТСЯ", 40, 9, 9 * min(1, 72 / lwid("РАЗЫСКИВАЮТСЯ", 9, BLACK())), BLACK(), pt("ffffff"))
    for i in range(3):
        for j in range(2):
            x, y = 6 + 24 * i, 22 + 38 * j
            c.drawRect(skia.Rect.MakeXYWH(x, y, 20, 26), pt("b8bccc")), c.save(), c.clipRect(skia.Rect.MakeXYWH(x, y, 20, 26))
            c.drawPath(ell(x + 10, y + 11, 5 + 0.6 * i, 6.4), pt("4c5068")), c.drawPath(ell(x + 10, y + 27, 10, 9), pt("4c5068")), lab(c, "?", x + 10, y + 12, 9, BLACK(), pt("ffffff", 0.75)), c.restore()
            c.drawLine(x, y + 29, x + 20, y + 29, pt("8c90a4", 1, 1.2)), c.drawLine(x, y + 32, x + 14, y + 32, pt("8c90a4", 1, 1.2))


def pol(c):
    """Пол 2 × 2 м: крупный линолеум в шашку, потёртый."""
    q = np.random.default_rng(9)
    for i in range(5):
        for j in range(5):
            c.drawRect(skia.Rect.MakeXYWH(0.4 * i, 0.4 * j, 0.4, 0.4), pt("7c8090" if (i + j) % 2 else "b0aca8"))
    for _ in range(260):
        c.drawCircle(q.uniform(0, 2), q.uniform(0, 2), q.uniform(0.004, 0.012), pt("4c4c5c", 0.5))
    for _ in range(18):
        x, y = q.uniform(0, 2), q.uniform(0, 2)
        c.drawLine(x, y, x + q.uniform(-0.3, 0.3), y + q.uniform(-0.1, 0.1), pt("e8e4e0", 0.4, 0.006))


def chasy(c):
    c.drawRect(skia.Rect.MakeWH(40, 40), pt("202430")), c.drawCircle(20, 20, 19.5, pt("f8f4ec"))
    for i in range(12):
        a = i * pi / 6
        c.drawLine(20 + 15 * sin(a), 20 - 15 * cos(a), 20 + 17.5 * sin(a), 20 - 17.5 * cos(a), pt("202430", 1, 1.6 if i % 3 == 0 else 0.8))
    for a, l, w in ((2 * pi * 6.2 / 12, 9, 1.8), (2 * pi * 12 / 60, 14, 1.2)):
        c.drawLine(20 - 2 * sin(a), 20 + 2 * cos(a), 20 + l * sin(a), 20 - l * cos(a), pt("202430", 1, w))


def init():
    if "готово" in _O:
        return
    tx = Tex(3072, 3072)
    for nm, w, h, fn, k in (("протокол", 21, 29.7, protokol, 44), ("плакат", 90, 60, plakat, 11), ("вывеска", 120, 26, vyveska, 9), ("стенд", 80, 100, stend, 8), ("пол", 2, 2, pol, 420), ("часы", 40, 40, chasy, 9)):
        tx.add(nm, w, h, fn, k)
    _O["tx"] = tx
    sk, sp = skydome([(0, "1c2438"), (1, "2c3448")], None, None, horizon="2c3448")
    pl = Place(tx.done(), np.full((8, 8, 3), (60, 66, 84), "u1"), (-5, 5, 1.0), sk, sp, L=(-0.24, -0.90, 0.36), fog=(40, 50, 76, 9.0, 40.0, 1, 1), dark=0.56)  # свет идёт с открытой стороны: потолок его не загораживает
    pl.tn = np.array([0.92, 0.94, 1.02, 1.0, 0.5])
    _O["pl"] = pl
    F = tx.full
    g = Geo()  # комната
    for i in range(-2, 2):
        for j in range(-1, 2):
            quad(g, (2 * i, 2 * j, 0.01), (1, 0, 0), (0, 1, 0), 2, 2, RIS_, F("пол"))
    quad(g, (-2.6, 3.0, 0), (1, 0, 0), (0, 0, 1), 5.2, 1.15, STEN2), quad(g, (-2.6, 3.0, 1.15), (1, 0, 0), (0, 0, 1), 5.2, 1.7, STEN), rbox(g, (0, 2.985, 1.15), (5.2, 0.02, 0.035), 0.005, STEN, n=1)
    quad(g, (-2.6, -1.5, 0), (0, 1, 0), (0, 0, 1), 4.5, 1.15, STEN2), quad(g, (-2.6, -1.5, 1.15), (0, 1, 0), (0, 0, 1), 4.5, 1.7, STEN)
    g.face([(-2.6, 3.0, 2.85), (2.6, 3.0, 2.85), (2.6, -1.5, 2.85), (-2.6, -1.5, 2.85)], STEN)
    for x in (-1.0, 1.0):
        rbox(g, (x, 1.7, 2.82), (0.30, 1.25, 0.05), 0.01, BELB, n=2), rbox(g, (x, 1.7, 2.79), (0.22, 1.18, 0.02), 0.005, LAMP, n=1)
    quad(g, (-1.25, 2.97, 1.92), (1, 0, 0), (0, 0, 1), 1.2, 0.26, RIS_, F("вывеска")), quad(g, (0.35, 2.97, 1.18), (1, 0, 0), (0, 0, 1), 0.8, 1.0, RIS_, F("стенд"))
    g.lathe([(0, 0.0), (0.18, 0.0), (0.195, 0.015), (0.20, 0.035), (0.185, 0.035), (0.182, 0.02)], MET, T_(-0.05, 2.975, 2.42) @ R_("x", 90), 40, 50), quad(g, (-0.23, 2.945, 2.24), (1, 0, 0), (0, 0, 1), 0.36, 0.36, RIS_, F("часы"))
    # окно с мигалкой за стеклом
    rbox(g, (1.75, 2.98, 1.95), (0.80, 0.05, 1.0), 0.01, DERV, n=1), rbox(g, (1.75, 2.95, 1.95), (0.68, 0.02, 0.88), 0.005, CHER, n=1)
    _O["комната"] = g.done()
    g = Geo()  # стол
    rbox(g, (-0.55, 1.75, 0.76), (1.70, 0.72, 0.045), 0.012, DERV, n=3), rbox(g, (-0.55, 1.42, 0.40), (1.62, 0.03, 0.68), 0.008, DERV, n=2)
    for x in (-1.36, 0.26):
        rbox(g, (x, 1.75, 0.37), (0.05, 0.66, 0.74), 0.008, DERV, n=2)
    quad(g, (0, 0, 0), (1, 0, 0), (0, 1, 0), 0.001, 0.001, DERV)
    M = T_(-0.62, 1.60, 0.7835) @ R_("z", -7)
    g.face([tuple((M @ np.array([x, y, 0, 1]))[:3]) for x, y in ((-0.105, -0.1485), (0.105, -0.1485), (0.105, 0.1485), (-0.105, 0.1485))], RIS_, F("протокол"))
    for k_ in range(3):
        rbox(g, (0, 0, -0.0008 - 0.0006 * k_), (0.21, 0.297, 0.0005), 0.0, BELB, M @ R_("z", 2 * k_ + 1), n=1)
    P_ = M @ T_(0.062, 0.02, 0.0045) @ R_("z", 28)  # ручка
    g.tube([tuple((P_ @ np.array([0, y, 0, 1]))[:3]) for y in (-0.07, 0.058)], 0.0042, SIN, 12), g.tube([tuple((P_ @ np.array([0, y, 0, 1]))[:3]) for y in (0.058, 0.070)], 0.0028, ZOL, 12)
    _O["стол"] = g.done()
    g = Geo()  # фуражка: тулья, околыш, козырёк, кокарда
    M = T_(-0.93, 1.72, 0.785) @ R_("z", 22)
    g.lathe([(0.088, 0.0), (0.092, 0.004), (0.092, 0.042), (0.094, 0.046)], KRAS, M @ np.diag([1, 1.16, 1, 1]), 60)
    g.lathe([(0.094, 0.046), (0.128, 0.072), (0.136, 0.084), (0.128, 0.094), (0.07, 0.102), (0, 0.100)], SIN, M @ np.diag([1, 1.12, 1, 1]) @ R_("x", -5), 60)
    g.lathe([(0.134, 0.081), (0.1375, 0.084), (0.134, 0.087)], KRAS, M @ np.diag([1, 1.12, 1, 1]) @ R_("x", -5), 60)
    grid(g, lambda u, v: ((0.092 + 0.052 * v * np.sin(pi * u) ** 0.6) * np.cos(pi + pi * u), (0.105 + 0.060 * v * np.sin(pi * u) ** 0.6) * np.sin(pi + pi * u), 0.010 - 0.022 * v * np.sin(pi * u)), 40, 8, CHER, M=M) if False else None
    for fl in (False, True):
        g2 = lambda u, v: ((0.092 + 0.050 * v * np.sin(pi * u) ** 0.6) * np.cos(pi + pi * u), 1.14 * (0.092 + 0.056 * v * np.sin(pi * u) ** 0.6) * np.sin(pi + pi * u), 0.014 - 0.012 * v * np.sin(pi * u) - (0.001 if fl else 0))
        def vM(u, v, g2=g2):
            x, y, z = g2(u, v)
            Q = np.stack([x, y, z, np.ones_like(x)], -1) @ M.T
            return Q[..., 0], Q[..., 1], Q[..., 2]
        grid(g, vM, 40, 8, CHER, flip=fl)
    g.lathe([(0, 0.006), (0.010, 0.005), (0.014, 0.0)], ZOL, M @ T_(0, -0.108, 0.026) @ R_("x", 90) @ np.diag([0.8, 1.1, 1, 1]), 24, 50)
    g.tube([tuple((M @ np.array([0.093 * cos(a), 1.16 * 0.093 * sin(a), 0.010 + 0.004, 1]))[:3]) for a in np.linspace(pi * 1.08, pi * 1.92, 20)], 0.0032, ZOL, 8)
    _O["фуражка"] = g.done()
    g = Geo()  # телефон со шнуром: корпус, диск, рычаги
    M = T_(-0.23, 1.80, 0.783) @ R_("z", 12)
    q = [(-0.10, -0.095), (0.10, -0.095), (0.10, 0.095), (-0.10, 0.095)]
    rbox(g, (0, 0, 0.028), (0.21, 0.20, 0.055), 0.018, KRAS, M, n=4), rbox(g, (0, 0.03, 0.066), (0.17, 0.12, 0.045), 0.020, KRAS, M, n=4)
    Md = M @ T_(0, -0.030, 0.075) @ R_("x", 24)
    g.lathe([(0, 0.012), (0.022, 0.012), (0.024, 0.008), (0.050, 0.008), (0.053, 0.004), (0.053, -0.006)], BELB, Md, 44, 50)
    for i in range(10):
        a = 0.9 + i * 2 * pi / 12
        g.lathe([(0, 0.0095), (0.0066, 0.0095), (0.0072, 0.0082)], CHER, Md @ T_(0.037 * cos(a), 0.037 * sin(a), 0), 16, 50)
    for x in (-0.066, 0.066):
        for y in (0.012, 0.072):
            g.tube([tuple((M @ np.array([x, y, z, 1]))[:3]) for z in (0.08, 0.112)], 0.006, CHER, 10)
    _O["аппарат"] = g.done()
    g = Geo()  # наручники
    M = T_(-0.36, 1.53, 0.789) @ R_("z", 30)
    for x, a in ((-0.052, 0), (0.052, 40)):
        Mk = M @ T_(x, 0, 0) @ R_("z", a)
        g.lathe([(0.032 + 0.0035 * cos(b), 0.0055 * sin(b)) for b in np.linspace(0, 2 * pi, 11)], HROM, Mk, 48, 50), rbox(g, (0, 0.036, 0), (0.030, 0.020, 0.012), 0.004, HROM, Mk, n=3)
    for i in range(3):
        g.lathe([(0.0070 + 0.0016 * cos(b), 0.0016 * sin(b)) for b in np.linspace(0, 2 * pi, 7)], HROM, M @ T_(-0.012 + 0.012 * i, 0, 0.001) @ R_("x", 70 * (i % 2)), 18, 50)
    _O["наручники"] = g.done()
    g = Geo()  # кружка, печать, лампа
    M = T_(0.02, 1.62, 0.783)
    g.lathe([(0, 0.002), (0.036, 0.0), (0.040, 0.004), (0.041, 0.085), (0.038, 0.088), (0.036, 0.080), (0.035, 0.066), (0, 0.066)], BELB, M, 44), g.tube([tuple((M @ np.array([0.040 + 0.026 * sin(a), 0, 0.046 - 0.028 * cos(a), 1]))[:3]) for a in np.linspace(0.1, pi - 0.1, 14)], 0.005, BELB, 10)
    g.lathe([(0, 0.067), (0.0352, 0.067)], KOFE, M, 40)
    M = T_(-0.44, 1.86, 0.783)
    g.lathe([(0, 0.0), (0.020, 0.0), (0.021, 0.012), (0.009, 0.018), (0.008, 0.040), (0.014, 0.052), (0.012, 0.066), (0, 0.070)], DERV, M, 28)
    M = T_(-1.18, 1.98, 0.783)
    g.lathe([(0, 0), (0.085, 0.0), (0.088, 0.012), (0.02, 0.022), (0, 0.022)], CHER, M, 40), g.tube([tuple((M @ np.array([*p, 1]))[:3]) for p in ((0, 0, 0.02), (-0.03, 0, 0.20), (0.02, -0.02, 0.38), (0.11, -0.06, 0.42))], 0.007, HROM, 10)
    Ml = M @ T_(0.14, -0.08, 0.40) @ R_("y", -28) @ R_("x", 14)
    for fl in (False, True):
        g.lathe([(0.085, -0.055), (0.060, 0.0), (0.028, 0.035), (0.0, 0.040)][:: -1 if fl else 1], STEN2, Ml, 36, 50)
    g.lathe([(0, -0.045), (0.024, -0.03), (0.026, -0.01), (0.012, 0.01)], LAMP, Ml, 20)
    _O["мелочи"] = g.done()
    g = Geo()  # решётка
    PR = [-1.17 + 0.13 * i for i in range(19)]
    for x in PR:
        g.tube([(x, 0.40, 0.02), (x, 0.40, 2.8)], 0.0105, MET, 16)
    for z in (0.25, 1.02, 1.78, 2.55):
        rbox(g, (0, 0.40, z), (2.6, 0.012, 0.045), 0.003, MET, n=2)
    for x in PR:
        for z in (1.02, 1.78):
            g.lathe([(0.013, -0.028), (0.0175, -0.022), (0.0175, 0.022), (0.013, 0.028)], MET, T_(x, 0.40, z), 16)
    rbox(g, (0.52, 0.385, 1.22), (0.10, 0.05, 0.17), 0.008, MET, n=2), g.lathe([(0.0, 0.004), (0.010, 0.004), (0.012, 0.0)], CHER, T_(0.52, 0.359, 1.24) @ R_("x", 90), 18, 50)
    _O["решётка"] = g.done()
    g = Geo()
    M = T_(0.72, 2.90, 0.03) @ R_("x", -9) @ R_("y", 7)
    quad(g, (0, 0, 0), (1, 0, 0), (0, 0, 1), 0.001, 0.001, DERV)
    g.face([tuple((M @ np.array([x, -0.02, z, 1]))[:3]) for x, z in ((-0.45, 0.42), (0.45, 0.42), (0.45, 1.02), (-0.45, 1.02))], RIS_, F("плакат"))
    rbox(g, (0, 0.0, 0.62), (0.035, 0.02, 1.24), 0.003, DERV, M, n=1), rbox(g, (0, -0.012, 0.72), (0.92, 0.012, 0.62), 0.002, BELB, M, n=1)
    rbox(g, (1.45, 2.65, 0.44), (1.3, 0.34, 0.045), 0.01, DERV, n=2)
    for x in (0.95, 1.95):
        rbox(g, (x, 2.65, 0.21), (0.05, 0.28, 0.42), 0.005, MET, n=1)
    _O["плакат"] = g.done()
    _O["готово"] = 1


KOFE = m2("8c5430", "5c3420", "2c1810", "140a08", "ffd8a8", "4c2c1c", hard=0, hiw=0.9, line=0.2)


def komnata(X, t, bez=()):
    X.add(_O["комната"])
    for k in ("стол", "фуражка", "аппарат", "наручники", "мелочи", "плакат", "решётка"):
        if k not in bez:
            X.add(_O[k])
    s = 0.5 + 0.5 * sin(2 * pi * 1.25 * t)
    X.light((-1.0, 1.7, 2.6), "e8f2ff", 2.6, 0.75), X.light((0.9, 1.4, 2.5), "e8f2ff", 2.4, 0.55), X.light((1.6, 2.2, 1.9), "4c7cff" if s > 0.5 else "ff4c50", 2.2, 0.4 + 1.4 * abs(s - 0.5))


def shnur(A, B, n=26, r=0.0085, prov=0.05, m=None):
    """Витой шнур от A к B, провис."""
    A, B = np.asarray(A, "f8"), np.asarray(B, "f8")
    L = []
    k = n * 12
    d = un(B - A)
    x = un(np.cross(d, [0, 0, 1]) + 1e-6)
    z = np.cross(x, d)
    for i in range(k + 1):
        u = i / k
        a = 2 * pi * n * u
        L.append(tuple(A + (B - A) * u + np.array([0, 0, -prov * 4 * u * (1 - u)]) + r * (cos(a) * x + sin(a) * z)))
    g = Geo()
    g.tube(L, 0.0022, m or KRAS, 6)
    return g.done()


def _chashka():
    """Плавный профиль чашки: плоское дно со скруглением, выпуклый верх."""
    P = np.array([(0, -0.026), (0.012, -0.026), (0.0225, -0.0255), (0.0268, -0.0232), (0.0285, -0.018), (0.0283, -0.011), (0.0262, -0.002), (0.0218, 0.006), (0.0152, 0.012), (0.0075, 0.0152), (0, 0.016)])
    t = np.arange(len(P))
    u = np.linspace(0, len(P) - 1, 41)
    out = []
    for q in u:  # сплайн Катмулла — Рома
        i = min(int(q), len(P) - 2)
        f = q - i
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        out.append(0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
    out[0][0] = out[-1][0] = 0.0
    return [(max(0.0, float(x)), float(y)) for x, y in out]


def trubka_(g=None):
    """Трубка стационарного телефона: вдоль x, чашки к −z."""
    if "тр" not in _O:
        g = Geo()
        g.tube([(x, 0, 0.0245 * (1 - (abs(x) / 0.088) ** 2.4)) for x in np.linspace(-0.085, 0.085, 25)], 0.0118, KRAS, 24)
        for s in (-1, 1):
            g.lathe(_chashka(), KRAS, T_(s * 0.088, 0, -0.004), 36, 50)
            for i in range(6):
                g.lathe([(0, -0.0265), (0.0022, -0.0262)], CHER, T_(s * 0.088 + 0.011 * cos(i * pi / 3), 0.011 * sin(i * pi / 3), -0.004), 8)
        _O["тр"] = g.done()
    return _O["тр"]
