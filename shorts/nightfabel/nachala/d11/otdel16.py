"""Отдел полиции крупно (31.12, «предметы шакальные, один полигонный стол»): дубовый стол с сукном, красный дисковый телефон, протокол с почерком,
печать и подушечка, стальные наручники с зубцами, папки «Дело», фуражка, кружка с чаем и сушки. Решётка: обе её руки на прутьях, предплечья видны."""
from obsch14 import *
import otdel23 as OT, hvat15 as H15, kozha11 as Zh, kit
from forma import grid, rbox
from osnova import skydome
from lepka16 import ell_, kap_, smin, smax, shum, setka

_P = {}
m2 = mat2
ZS = 0.7835
DUB = m2("ffffff", "d0b8b0", "6c5060", "2c1c28", "fff0d8", "b89890", tex=1, hard=0, hiw=0.35, line=0.0, ref=0.06)
LIST = m2("ffffff", "d4cede", "7c7890", "3c3850", "ffffff", "b8b0c4", tex=1, hard=0, hiw=0.04, line=0.35)
DUBT = m2("8c5834", "64381f", "2c1614", "140a0c", "ffd0a0", "54301c", hard=0, hiw=0.45, line=0.5)
LAT = m2("e8bc64", "a87c30", "4c3214", "20140a", "fff4c8", "80581c", hard=0, hiw=1.0, line=0.4, ref=0.35)
STAL = m2("dce4f0", "8c98b0", "2c3448", "0c1018", "ffffff", "6c7890", hard=0, hiw=1.0, line=0.4, ref=0.5)
TMN = m2("20242f", "141722", "080a10", "030408", "8c98b8", "181c28", hard=0, hiw=0.6, line=0.3)
KRF = m2("f0483c", "b8242c", "500c1c", "20060e", "ffd8c8", "7c1424", hard=0, hiw=0.95, line=0.4, ref=0.10)
SLK = m2("f8f0e0", "d0c4b4", "6c6470", "2c2834", "ffffff", "a89c98", hard=0, hiw=0.5, line=0.35)
EMAL = m2("fcfcff", "d0d4e4", "6c7490", "28304a", "ffffff", "a8b0c8", hard=0, hiw=0.85, line=0.4)
SINE = m2("3458b0", "243c80", "101c40", "080e20", "a8c4ff", "1c3068", hard=0, hiw=0.7, line=0.3)
CHAY = m2("b85c20", "7c3410", "34140a", "180804", "ffd898", "5c2408", hard=0, hiw=1.0, line=0.2, ref=0.15)
SUSH = m2("f0b868", "c88438", "64381c", "2c180c", "ffeec0", "a06428", hard=0, hiw=0.55, line=0.4)
SUKN = m2("3c4c84", "28345c", "10162c", "080a16", "8ca0d8", "1c2648", hard=0, hiw=0.10, line=0.4)
KOZHN = m2("2c1c28", "1c1018", "0c060c", "040204", "b898a8", "180c14", hard=0, hiw=0.7, line=0.4)
PODU = m2("4c3ca0", "30246c", "140e30", "080618", "9c90e8", "241a54", hard=0, hiw=0.25, line=0.3)
NIT = m2("f4ecdc", "ccc0b0", "6c6470", "2c2834", "ffffff", "a89c90", hard=0, hiw=0.1, line=0.3)
PALV = m2("f0c0a0", "d09878", "7c5048", "34201c", "ffe8d8", "a87058", hard=0, hiw=0.2, line=0.4)

# почерк: буквы штрихами в клетке 1 × 1
B_ = {
    "Ю": (0.95, [[(0.05, 0.02), (0.03, 1)], [(0.04, 0.5), (0.34, 0.47)], [(0.62, 0.0), (0.36, 0.25), (0.35, 0.72), (0.60, 1.0), (0.88, 0.75), (0.90, 0.28), (0.62, 0.0)]]),
    "Л": (0.72, [[(0.0, 1.0), (0.16, 0.8), (0.30, 0.02), (0.62, 0.0), (0.64, 1.0)]]),
    "Я": (0.70, [[(0.60, 1.0), (0.58, 0.02), (0.20, 0.06), (0.10, 0.28), (0.24, 0.50), (0.58, 0.50)], [(0.34, 0.50), (0.02, 1.0)]]),
    "М": (0.92, [[(0.0, 1.0), (0.10, 0.02), (0.42, 0.70), (0.76, 0.0), (0.84, 1.0)]]),
    "И": (0.74, [[(0.06, 0.0), (0.04, 1.0), (0.62, 0.05), (0.62, 1.0)]]),
    "Т": (0.74, [[(0.0, 0.05), (0.72, 0.0)], [(0.36, 0.03), (0.34, 1.0)]]),
    "Н": (0.72, [[(0.06, 0.0), (0.04, 1.0)], [(0.05, 0.52), (0.62, 0.46)], [(0.62, 0.0), (0.62, 1.0)]]),
    "Г": (0.60, [[(0.05, 1.0), (0.07, 0.03), (0.58, 0.0)]]),
    "З": (0.62, [[(0.04, 0.14), (0.28, 0.0), (0.52, 0.18), (0.24, 0.46), (0.56, 0.70), (0.30, 1.0), (0.0, 0.86)]]),
    "А": (0.78, [[(0.0, 1.0), (0.36, 0.0), (0.70, 1.0)], [(0.14, 0.64), (0.60, 0.60)]]),
    "Е": (0.60, [[(0.56, 0.0), (0.06, 0.04), (0.04, 1.0), (0.56, 0.96)], [(0.05, 0.5), (0.46, 0.48)]]),
    "С": (0.64, [[(0.58, 0.14), (0.30, 0.0), (0.03, 0.42), (0.22, 0.98), (0.58, 0.86)]]),
    " ": (0.45, []),
}


def pocherk(c, s, x, y, h, kr, tol, seed=0):
    q = np.random.default_rng(seed)
    for b in s:
        w, sh = B_[b]
        dy, k = q.normal(0, 0.035) * h, 1 + q.normal(0, 0.05)
        for P in sh:
            pts = [(x + (px + 0.14 * (1 - py) + q.normal(0, 0.012)) * h * 0.86, y + dy + (py + q.normal(0, 0.012)) * h * k) for px, py in P]
            p = skia.Path()
            p.moveTo(*pts[0])
            if len(pts) < 3:
                p.lineTo(*pts[1])
            else:
                for a, b_ in zip(pts[1:-1], pts[2:]):
                    m_ = ((a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2) if b_ is not pts[-1] else b_
                    p.quadTo(*a, *m_) if len(P) > 5 else p.lineTo(*a)
                p.lineTo(*pts[-1])
            for tl, a_ in ((tol, 0.92), (tol * 0.55, 0.5)):
                g = pt(kr, a_, tl)
                g.setStrokeCap(skia.Paint.kRound_Cap), g.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawPath(p, g)
        x += (w + 0.20) * h * 0.86
    return x


def protokol(c):
    """Настоящий бланк: шапка, номер, строки, подписи полей мелко, ответы от руки, печать, подпись, сгибы."""
    c.drawRect(skia.Rect.MakeWH(21, 29.7), pt("f8f2e4"))
    q = np.random.default_rng(12)
    for _ in range(520):  # волокна бумаги
        x, y, a = q.uniform(0, 21), q.uniform(0, 29.7), q.uniform(0, pi)
        c.drawLine(x, y, x + 0.35 * cos(a), y + 0.35 * sin(a), pt("a89c88" if q.random() < 0.6 else "ffffff", 0.30, 0.03))
    c.drawRect(skia.Rect.MakeWH(21, 29.7), pt(sh=lin(0, 0, 21, 29.7, [C("ffffff", 0.35), C("d8c8a8", 0.30)])))
    lev = lambda s, x, y, k, f, p: lab(c, s, x + lwid(s, k, f) / 2, y, k, f, p)
    lev("УВД, отдел № 12", 1.7, 1.45, 0.72, BOLD(), pt("4c5068")), lev("форма 7", 16.6, 1.45, 0.62, BOLD(), pt("7c8098"))
    lab(c, "ПРОТОКОЛ", 10.5, 3.6, 2.25, BLACK(), pt("1c2038")), lab(c, "о задержании   № 451", 10.5, 5.35, 0.98, BOLD(), pt("343a54"))
    c.drawLine(1.6, 6.3, 19.4, 6.3, pt("343a54", 1, 0.10)), c.drawLine(1.6, 6.48, 19.4, 6.48, pt("343a54", 1, 0.04))
    for i, (a, b, kr, h) in enumerate((("Гражданка", "ЮЛЯ", "20349c", 1.75), ("Где взяли", "МИТИНГ", "20349c", 1.65), ("За что", "ЗА ЛЕС", "20349c", 1.65))):
        y = 9.4 + 3.15 * i
        lev(a, 1.7, y - 0.25, 0.78, BOLD(), pt("4c5068")), c.drawLine(9.0, y + 0.40, 19.4, y + 0.40, pt("6c7490", 0.9, 0.06)), lab(c, "(вписать разборчиво)", 13.7, y + 0.86, 0.46, BOLD(), pt("8c90a4"))
        pocherk(c, b, 9.6, y - h + 0.15, h, kr, 0.24, i + 2)
    for j in range(6):  # печатный мелкий текст
        y, x = 18.6 + 0.88 * j, 1.7
        while x < (19.0 if j < 5 else 9.0):
            w = q.uniform(0.5, 2.1)
            c.drawPath(rr(x, y - 0.17, min(w, 19.3 - x), 0.30, 0.10), pt("4c5068", 0.62)), c.drawLine(x, y + 0.02, min(x + w, 19.3), y + 0.02, pt("f8f2e4", 0.55, 0.06))
            x += w + 0.30
    lev("Подпись", 1.7, 26.2, 0.86, BOLD(), pt("4c5068")), c.drawLine(4.9, 26.6, 11.4, 26.6, pt("6c7490", 0.9, 0.06))
    p = skia.Path()
    p.moveTo(5.3, 26.3), p.cubicTo(6.0, 23.4, 6.8, 23.8, 6.1, 26.5), p.cubicTo(7.0, 24.6, 7.5, 25.2, 7.4, 26.3), p.cubicTo(8.2, 24.7, 8.6, 25.4, 8.5, 26.2), p.cubicTo(9.2, 25.2, 9.8, 26.6, 11.6, 25.0)
    c.drawPath(p, pt("20349c", 0.95, 0.17))
    c.save(), c.translate(15.6, 25.3), c.rotate(-13)  # печать: оттиск неровный
    PE = "3c44b8"
    c.drawCircle(0, 0, 2.75, pt(PE, 0.78, 0.26)), c.drawCircle(0, 0, 2.32, pt(PE, 0.70, 0.08)), c.drawCircle(0, 0, 1.52, pt(PE, 0.70, 0.08))
    for i, b in enumerate("ОТДЕЛ ПОЛИЦИИ № 12 • "):
        c.save(), c.rotate(360 * i / 21), lab(c, b, 0, -1.90, 0.60, BLACK(), pt(PE, 0.82)), c.restore()
    lab(c, "12", 0, 0.0, 1.65, BLACK(), pt(PE, 0.82))
    for _ in range(60):
        a, r = q.uniform(0, 2 * pi), q.uniform(0, 2.9)
        c.drawCircle(r * cos(a), r * sin(a), q.uniform(0.03, 0.11), pt("f8f2e4", 0.75))
    c.restore()
    for x0, y0, x1, y1 in ((0, 14.85, 21, 14.85), (10.5, 0, 10.5, 29.7)):  # сгибы
        c.drawLine(x0, y0, x1, y1, pt("8c8478", 0.45, 0.10)), c.drawLine(x0 + 0.1, y0 + 0.12, x1 + 0.1, y1 + 0.12, pt("ffffff", 0.75, 0.10))
    c.drawCircle(17.0, 9.5, 1.9, pt("b07838", 0.30, 0.22)), c.drawCircle(17.15, 9.6, 1.75, pt("b07838", 0.14, 0.12))  # след кружки


def dub(c):
    """Крышка стола 170 × 72: шпон, годовые кольца, царапины, круг от кружки, потёртый край."""
    q = np.random.default_rng(5)
    c.drawRect(skia.Rect.MakeWH(170, 72), pt(sh=lin(0, 0, 0, 72, ["a86c40", "8c5430", "a0643a"])))
    for j in range(4):
        c.drawRect(skia.Rect.MakeXYWH(0, 18 * j, 170, 18), pt(("7c4424", "b87c4c", "84502c", "c08450")[j], 0.28))
    for _ in range(620):
        y, x, l = q.uniform(0, 72), q.uniform(-10, 165), q.uniform(6, 60)
        f, a = q.uniform(0, 6), q.uniform(0.1, 0.9)
        p = put_([(x + l * u, y + a * sin(f + 2.2 * u) + 2.4 * exp(-(((x + l * u - 60) / 16) ** 2)) * sin(y * 0.28)) for u in np.linspace(0, 1, 9)])
        c.drawPath(p, pt(("4c2814", "d89c64", "381c10")[int(q.integers(3))], q.uniform(0.12, 0.45), q.uniform(0.05, 0.32)))
    for x, y in ((38, 51), (118, 14)):
        for i in range(6):
            c.drawPath(ell(x, y, 5.4 - 0.85 * i, 2.4 - 0.36 * i), pt("3c1c0c", 0.40, 0.22))
    for j in range(1, 4):
        c.drawLine(0, 18 * j, 170, 18 * j, pt("2c140c", 0.8, 0.14)), c.drawLine(0, 18 * j + 0.2, 170, 18 * j + 0.2, pt("e0b080", 0.4, 0.10))
    for _ in range(46):
        x, y, a, l = q.uniform(0, 170), q.uniform(0, 72), q.uniform(-0.8, 0.8), q.uniform(2, 14)
        c.drawLine(x, y, x + l * cos(a), y + l * sin(a), pt("e8c498" if q.random() < 0.7 else "2c140c", 0.45, 0.07))
    for x, y in ((128, 40), (131, 43)):
        c.drawCircle(x, y, 4.2, pt("e8c8a0", 0.38, 0.4))
    c.drawRect(skia.Rect.MakeWH(170, 72), pt(sh=lin(0, 66, 0, 72, [C("000000", 0.0), C("2c140c", 0.45)])))


def sukno(c):
    """Зелёное сукно 62 × 44 в кожаной рамке, строчка по краю."""
    q = np.random.default_rng(8)
    c.drawRect(skia.Rect.MakeWH(62, 44), pt("1c5c4c"))
    for _ in range(2600):
        x, y, a = q.uniform(0, 62), q.uniform(0, 44), q.uniform(0, pi)
        c.drawLine(x, y, x + 0.5 * cos(a), y + 0.5 * sin(a), pt(("0c3c34", "3c8c74", "28705c")[int(q.integers(3))], 0.55, 0.09))
    for P in ([(0, 0), (62, 0), (62, 2.2), (0, 2.2)], [(0, 41.8), (62, 41.8), (62, 44), (0, 44)], [(0, 0), (2.2, 0), (2.2, 44), (0, 44)], [(59.8, 0), (62, 0), (62, 44), (59.8, 44)], [(0, 0), (9, 0), (0, 9)], [(62, 0), (53, 0), (62, 9)], [(0, 44), (9, 44), (0, 35)], [(62, 44), (53, 44), (62, 35)]):
        c.drawPath(kit.poly(P), pt("54281c"))
    for x0, y0, x1, y1 in ((1.8, 1.8, 60.2, 1.8), (1.8, 42.2, 60.2, 42.2), (1.8, 1.8, 1.8, 42.2), (60.2, 1.8, 60.2, 42.2), (1.2, 8.4, 8.4, 1.2), (60.8, 8.4, 53.6, 1.2), (1.2, 35.6, 8.4, 42.8), (60.8, 35.6, 53.6, 42.8)):
        n = int(math.hypot(x1 - x0, y1 - y0) / 0.7)
        for i in range(n):
            u, w = i / n, (i + 0.6) / n
            c.drawLine(mix(x0, x1, u), mix(y0, y1, u), mix(x0, x1, w), mix(y0, y1, w), pt("e8b878", 0.9, 0.14))


def papka(c):
    """Обложка «Дело» 23 × 32: картон с крапом, тряпичный корешок."""
    q = np.random.default_rng(3)
    c.drawRect(skia.Rect.MakeWH(23, 32), pt("d8b080"))
    for _ in range(900):
        c.drawCircle(q.uniform(0, 23), q.uniform(0, 32), q.uniform(0.03, 0.10), pt("7c5434" if q.random() < 0.6 else "f8dcb0", 0.5))
    c.drawRect(skia.Rect.MakeWH(2.2, 32), pt("6c3428")), c.drawLine(2.2, 0, 2.2, 32, pt("3c1814", 0.8, 0.12))
    lab(c, "ДЕЛО", 12.6, 9.0, 4.2, BLACK(), pt("2c2028"))
    lab(c, "№", 8.2, 14.0, 2.0, BLACK(), pt("2c2028")), c.drawLine(10.0, 14.9, 18.5, 14.9, pt("2c2028", 1, 0.10))
    pocherk(c, "ЛЕС", 10.6, 12.0, 2.6, "20349c", 0.32, 4)
    for i, s in enumerate(("Начато", "Окончено")):
        lab(c, s, 6.4, 21 + 2.4 * i, 1.0, BOLD(), pt("4c3838")), c.drawLine(9.2, 21.4 + 2.4 * i, 20.5, 21.4 + 2.4 * i, pt("4c3838", 0.9, 0.08))


def disk(c):
    """Диск телефона 11 × 11: цифры по кругу."""
    c.drawRect(skia.Rect.MakeWH(11, 11), pt("fbf4e4"))
    c.drawCircle(5.5, 5.5, 5.3, pt("f4ead4")), c.drawCircle(5.5, 5.5, 5.25, pt("8c7c70", 0.8, 0.10))
    for i in range(10):
        a = UG(i)
        x, y = 5.5 + 3.75 * cos(a), 5.5 - 3.75 * sin(a)
        lab(c, str((i + 1) % 10), x, y, 1.35, BLACK(), pt("1c1c28"))
    c.drawCircle(5.5, 5.5, 2.35, pt("fffdf4")), c.drawCircle(5.5, 5.5, 2.35, pt("c83038", 1, 0.16))
    lab(c, "02", 5.5, 5.55, 2.1, BLACK(), pt("c02430"))


UG = lambda i: rad_(62 + 30 * i)


def init():
    if "готово" in _P:
        return
    OT.init()
    tx = Tex(4096, 7168)
    for nm, w, h, fn, k in (("протокол", 21, 29.7, protokol, 62), ("дуб", 170, 72, dub, 23), ("сукно", 62, 44, sukno, 26), ("папка", 23, 32, papka, 34), ("диск", 11, 11, disk, 60)):
        tx.add(nm, w, h, fn, k)
    sk, sp = skydome([(0, "1c2438"), (1, "2c3448")], None, None, horizon="2c3448")
    pl = Place(tx.done(), np.full((8, 8, 3), (60, 66, 84), "u1"), (-5, 5, 1.0), sk, sp, L=(-0.55, -0.35, 0.76), fog=(40, 50, 76, 9.0, 40.0, 1, 1), dark=0.50)
    pl.tn = np.array([0.90, 0.88, 0.98, 1.0, 0.5])
    _P["pl"], F = pl, tx.full
    g = Geo()  # стол: крышка, кромка, царга, два ящика с латунными ручками, тумба
    g.face([(-1.40, 1.39, 0.7830), (0.30, 1.39, 0.7830), (0.30, 2.11, 0.7830), (-1.40, 2.11, 0.7830)], DUB, F("дуб"))
    rbox(g, (-0.55, 1.75, 0.760), (1.712, 0.732, 0.044), 0.014, DUBT, n=5), rbox(g, (-0.55, 1.75, 0.728), (1.66, 0.68, 0.020), 0.006, DUBT, n=2)
    rbox(g, (-0.55, 1.445, 0.40), (1.60, 0.03, 0.64), 0.006, DUBT, n=2)
    for x in (-1.02, -0.55, -0.08):
        rbox(g, (x, 1.427, 0.655), (0.42, 0.022, 0.115), 0.008, DUBT, n=3), rbox(g, (x, 1.415, 0.655), (0.37, 0.008, 0.075), 0.004, DUBT, n=2)
        g.tube([(x - 0.055 * cos(a), 1.410 - 0.028 * sin(a) ** 0.6, 0.662 - 0.020 * sin(a) ** 0.6) for a in np.linspace(0, pi, 25)], 0.0048, LAT, 12)
        for s in (-1, 1):
            g.lathe([(0, 0.005), (0.008, 0.004), (0.011, 0.0)], LAT, T_(x + s * 0.055, 1.410, 0.662) @ R_("x", 90), 18, 50)
    M = T_(-0.56, 1.625, 0.7836) @ R_("z", 1.5)
    g.face([tuple((M @ np.array([x, y, 0.0042, 1]))[:3]) for x, y in ((-0.31, -0.22), (0.31, -0.22), (0.31, 0.22), (-0.31, 0.22))], LIST, F("сукно"))
    rbox(g, (0, 0, 0.0019), (0.622, 0.442, 0.0038), 0.001, KOZHN, M, n=1)
    M = T_(-0.600, 1.610, 0.7885) @ R_("z", -8)  # протокол: край листа приподнят
    n = 12
    zl = lambda x, y: 0.0010 + 0.016 * max(0.0, (x + y * 0.5 - 0.105)) ** 1.0 + 0.0012 * sin(18 * y)
    for i in range(n):
        for j in range(n):
            P = []
            for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)):
                x, y = -0.105 + 0.21 * a / n, -0.1485 + 0.297 * b / n
                P.append(tuple((M @ np.array([x, y, zl(x, y), 1]))[:3]))
            g.face(P, LIST, tx.uv("протокол", *[(21 * a / n, 29.7 * (1 - b / n)) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]))
    g.face([tuple((M @ R_("z", 5) @ np.array([x, y, -0.0008, 1]))[:3]) for x, y in ((-0.105, -0.1485), (0.105, -0.1485), (0.105, 0.1485), (-0.105, 0.1485))], SLK)
    P_ = M @ T_(0.078, -0.045, 0.0085) @ R_("z", 24)  # ручка: корпус, наконечник, зажим
    tr = lambda a, b, r, k: g.tube([tuple((P_ @ np.array([0, y, 0, 1]))[:3]) for y in (a, b)], r, k, 16)
    tr(-0.070, 0.040, 0.0046, SINE), tr(0.040, 0.044, 0.0050, LAT), tr(0.044, 0.060, 0.0044, SINE), tr(-0.078, -0.070, 0.0034, LAT), tr(-0.084, -0.078, 0.0014, LAT)
    rbox(g, (0, 0.034, 0.0052), (0.0026, 0.036, 0.0014), 0.0006, LAT, P_, n=1)
    for i, (dx, a) in enumerate(((0.0, 4), (0.012, -5), (-0.004, 10))):  # папки
        M = T_(-0.86 + dx, 1.955, 0.7836 + 0.0145 * i) @ R_("z", a)
        rbox(g, (0, 0, 0.0070), (0.226, 0.312, 0.0100), 0.002, SLK, M, n=1), rbox(g, (0, 0, 0.0133), (0.236, 0.322, 0.0016), 0.0006, PALV, M, n=1), rbox(g, (0, 0, 0.0008), (0.236, 0.322, 0.0016), 0.0006, PALV, M, n=1), rbox(g, (-0.118, 0, 0.0070), (0.004, 0.322, 0.0140), 0.001, DUBT, M, n=1)
        for k in range(4):
            rbox(g, (0.001 * k, 0.0006 * k, 0.0035 + 0.0022 * k), (0.228, 0.313, 0.0004), 0.0, NIT, M, n=1)
        if i == 2:
            g.face([tuple((M @ np.array([x, y, 0.0143, 1]))[:3]) for x, y in ((-0.118, -0.161), (0.118, -0.161), (0.118, 0.161), (-0.118, 0.161))], LIST, F("папка"))
            g.tube([tuple((M @ np.array([0.118 - 0.02 * u + 0.012 * sin(5 * u), -0.02 - 0.075 * u, 0.0150, 1]))[:3]) for u in np.linspace(0, 1, 14)], 0.0013, NIT, 8)
    _P["стол"] = g.done()
    _P["мелочь"] = melochi()
    _P["телефон"] = telefon(lambda P: tx.uv("диск", *P))
    _P["наручники"] = naruchniki()
    _P["фуражка"] = furazhka()
    _P["готово"] = 1


def melochi():
    g = Geo()
    M = T_(-0.350, 1.490, ZS) @ R_("z", -6)  # подушечка: жестяная коробка открыта
    rbox(g, (0, 0, 0.007), (0.098, 0.066, 0.014), 0.004, STAL, M, n=3), rbox(g, (0, 0, 0.0135), (0.084, 0.054, 0.004), 0.002, PODU, M, n=2)
    Mk = M @ T_(0, 0.036, 0.013) @ R_("x", 68)
    rbox(g, (0, 0.033, 0), (0.098, 0.066, 0.004), 0.002, SINE, Mk, n=2)
    M = T_(-0.405, 1.590, ZS + 0.004) @ R_("z", 10)  # печать: точёная ручка, латунное кольцо, резина
    g.lathe([(0, 0.0), (0.0215, 0.0), (0.0215, 0.004)], PODU, M, 36, 50), g.lathe([(0.0215, 0.004), (0.0225, 0.005), (0.0225, 0.013), (0.0210, 0.015)], LAT, M, 36, 50)
    g.lathe([(0.0210, 0.015), (0.0190, 0.020), (0.0110, 0.027), (0.0090, 0.040), (0.0098, 0.050), (0.0150, 0.060), (0.0172, 0.070), (0.0150, 0.080), (0.0080, 0.0865), (0, 0.0880)], DUBT, M, 40, 50)
    M = T_(-0.150, 1.700, ZS)  # эмалированная кружка, чай, пакетик
    g.lathe([(0, 0.002), (0.036, 0.0), (0.0405, 0.003), (0.0415, 0.008), (0.0415, 0.080)], EMAL, M, 56, 50), g.lathe([(0.0415, 0.080), (0.0428, 0.0835), (0.0415, 0.087), (0.0392, 0.0855), (0.0388, 0.078)], SINE, M, 56, 50)
    g.lathe([(0.0388, 0.078), (0.0386, 0.066)], EMAL, M, 56, 50), g.lathe([(0, 0.0675), (0.0386, 0.0672)], CHAY, M, 48)
    g.tube([tuple((M @ np.array([-0.0415 - 0.028 * sin(a), 0, 0.044 + 0.026 * cos(a), 1]))[:3]) for a in np.linspace(0.05, pi - 0.05, 18)], 0.0046, SINE, 14)
    g.tube([tuple((M @ np.array(p_ + (1,)))[:3]) for p_ in ((0.012, -0.020, 0.068), (0.018, -0.0385, 0.0885), (0.0195, -0.0445, 0.080), (0.021, -0.0450, 0.052))], 0.0006, NIT, 6)
    rbox(g, (0.0212, -0.0462, 0.045), (0.018, 0.0012, 0.018), 0.0004, KRF, M, n=1)
    for x, y, a, z in ((-0.290, 1.905, 0, 0), (-0.262, 1.868, 0, 0), (-0.284, 1.880, 24, 0.010)):  # сушки
        g.lathe([(0.0185 + 0.0078 * cos(b), 0.0070 * sin(b)) for b in np.linspace(0, 2 * pi, 17)], SUSH, T_(x, y, ZS + 0.007 + z) @ R_("x", a), 40, 50)
    return g.done()


def telefon(uv):
    """Красный дисковый аппарат: литой корпус с талией, рычаги, диск с отверстиями, упор."""
    M = T_(-0.350, 1.835, ZS) @ R_("z", -14)

    def korp(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]
        u = np.clip(z / 0.105, 0, 1)
        s = 1 - 0.40 * u ** 0.75
        a, b = 0.112 * s, 0.116 * (1 - 0.46 * u ** 0.80)
        q_ = np.stack([np.abs(x) - a + 0.030 * s, np.abs(y - 0.030 * u) - b + 0.030 * s], -1)
        d = np.linalg.norm(np.maximum(q_, 0), axis=-1) + np.minimum(q_.max(-1), 0) - 0.030 * s
        d = smax(d * 0.86, np.maximum(z - 0.105, 0.004 - z), 0.014)
        for sx in (-1, 1):  # опоры под трубку: столбик с выемкой
            e = np.abs(p - np.array([sx * 0.062, 0.030, 0.112], "f4")) - np.array([0.014, 0.036, 0.022], "f4")
            e = np.linalg.norm(np.maximum(e, 0), axis=-1) + np.minimum(e.max(-1), 0) - 0.007
            e = smax(e, -kap_(p, (-0.2, 0.030, 0.150), (0.2, 0.030, 0.150), 0.0235), 0.006)
            d = smin(d, e, 0.012)
        rb = np.maximum(np.abs(z - 0.008) - 0.005, np.maximum(np.abs(x) - 0.116, np.abs(y) - 0.120))
        return smin(d, smax(rb, np.linalg.norm(np.stack([np.maximum(np.abs(x) - 0.090, 0), np.maximum(np.abs(y) - 0.094, 0)], -1), axis=-1) - 0.026, 0.002), 0.004)

    X = Kucha()
    X.add(setka(korp, ((-0.125, -0.125, -0.002), (0.125, 0.125, 0.15)), 0.0024, lambda V, _: np.full(len(V), KRF), "tel16k2"), M)
    Md = M @ T_(0, -0.0640, 0.0735) @ R_("x", 41)
    wh = lambda p: smax(np.maximum(np.linalg.norm(p[..., :2], axis=-1) - 0.0520, np.abs(p[..., 2]) - 0.0024), -np.minimum.reduce([np.linalg.norm(p[..., :2] - np.array([0.0375 * cos(UG(i)), 0.0375 * sin(UG(i))], "f4"), axis=-1) - 0.0083 for i in range(10)] + [np.linalg.norm(p[..., :2], axis=-1) - 0.0225]), 0.0012)
    X.add(setka(wh, ((-0.055, -0.055, -0.004), (0.055, 0.055, 0.004)), 0.0008, lambda V, _: np.full(len(V), SLK), "tel16d"), Md @ T_(0, 0, 0.0085))
    g = Geo()
    g.lathe([(0.0555, 0.0030), (0.0585, 0.0010), (0.0590, -0.012)], STAL, Md, 64, 50)
    g.lathe([(0.0580, -0.030), (0.0580, 0.0010)], KRF, Md, 64, 50)
    for i in range(48):
        a0, a1 = 2 * pi * i / 48, 2 * pi * (i + 1) / 48
        q_ = [(0, 0), (0.0555 * cos(a0), 0.0555 * sin(a0)), (0.0555 * cos(a1), 0.0555 * sin(a1))]
        g.face([tuple((Md @ np.array([x, y, 0.0040, 1]))[:3]) for x, y in q_], LIST, uv([(5.5 + 100 * x, 5.5 - 100 * y) for x, y in q_]))
    a = rad_(30)
    g.tube([tuple((Md @ np.array([r * cos(a), r * sin(a), z, 1]))[:3]) for r, z in ((0.057, 0.004), (0.056, 0.0150), (0.044, 0.0155), (0.032, 0.0140))], 0.0022, STAL, 12)
    for sx in (-1, 1):  # рычаги
        g.lathe([(0, 0.010), (0.0062, 0.009), (0.0068, 0.0)], TMN, M @ T_(sx * 0.036, 0.030, 0.103), 20, 50)
    for sx in (-1, 1):
        for sy in (-1, 1):
            g.lathe([(0.012, 0.0), (0.012, 0.004)], TMN, M @ T_(sx * 0.09, sy * 0.09, 0.0), 16)
    X.add(g.done())
    _P["вилка"] = (M @ np.array([-0.112, 0.055, 0.016, 1]))[:3]
    return X


def naruchniki():
    """Наручники: двойная щека, дужка с зубцами, замок с шильдиком и скважиной, цепь."""
    CN = ((-0.066, 0.0, 14), (0.066, 0.006, 201))

    def brs(p, c):
        a = rad_(c[2])
        x, y = p[..., 0] - c[0], p[..., 1] - c[1]
        x, y = cos(a) * x + sin(a) * y, -sin(a) * x + cos(a) * y
        z = p[..., 2]
        r, f = np.sqrt((x / 1.06) ** 2 + y * y), np.arctan2(y, x)
        zub = 0.0012 * (np.abs(((f * 26 / pi) % 1.0) - 0.5) * 2 - 0.5) * (f > 0.2) * (f < 1.9)
        dug = smax(np.abs(r - 0.0335) - 0.0036 - zub, np.abs(z) - 0.0024, 0.001)
        sch = smax(smax(np.abs(r - 0.0345) - 0.0046, np.abs(np.abs(z) - 0.0048) - 0.0016, 0.001), y - 0.002, 0.002)
        b = np.stack([np.abs(x + 0.0375) - 0.0085, np.abs(y + 0.004) - 0.0165, np.abs(z) - 0.0058], -1)
        zam = np.linalg.norm(np.maximum(b, 0), axis=-1) + np.minimum(b.max(-1), 0) - 0.0022
        zam = smax(zam, -np.maximum(np.minimum(np.hypot(x + 0.0385, y + 0.010) - 0.0026, np.maximum(np.abs(x + 0.0385) - 0.0011, np.abs(y + 0.005) - 0.005)), 0.0045 - z), 0.0004)
        zk = np.minimum(np.maximum(np.hypot(x - 0.0355, y - 0.001) - 0.0044, np.abs(z) - 0.0080), np.maximum(np.hypot(x + 0.0375, y - 0.0085) - 0.0024, np.abs(z) - 0.0086))
        return np.minimum(np.minimum(dug, sch), np.minimum(zam, zk))

    def fn(p):
        d = np.minimum(brs(p, CN[0]), brs(p, CN[1]))
        for i, x0 in enumerate((-0.0165, -0.0055, 0.0055, 0.0165)):
            q_ = p - np.array([x0, 0.002 + 0.002 * sin(2.0 * i), 0.0], "f4")
            u, w = (q_[..., 1], q_[..., 2]) if i % 2 else (q_[..., 2], q_[..., 1])
            x_ = np.maximum(np.abs(q_[..., 0]) - 0.0042, 0)
            d = np.minimum(d, np.sqrt((np.sqrt(x_ ** 2 + u ** 2) - 0.0040) ** 2 + w ** 2) - 0.00135)
        return d

    X = Kucha()
    X.add(setka(fn, ((-0.112, -0.045, -0.0105), (0.112, 0.048, 0.0105)), 0.0007, lambda V, _: np.full(len(V), STAL), "naruch3"), T_(-0.565, 1.425, ZS + 0.0085) @ R_("z", 9))
    return X


def furazhka():
    """Фуражка: тулья с кантом, околыш, лаковый козырёк, витой шнур, кокарда-звезда."""
    M = T_(-0.640, 1.950, ZS) @ R_("z", 12)

    def tul(p):
        x, y, z = p[..., 0], p[..., 1] / 1.13, p[..., 2]
        r = np.hypot(x, y)
        ok = smax(np.abs(r - 0.088) - 0.0045, np.abs(z - 0.026) - 0.026, 0.002)
        zz = z - 0.10 * np.maximum(0, -p[..., 1]) * 0.9
        ver = ell_(np.stack([x, y, zz - 0.062], -1), (0, 0, 0), (0.138, 0.138, 0.034)) + 0.0022 * np.cos(6 * np.arctan2(y, x)) * np.clip((r - 0.03) / 0.08, 0, 1)
        kon = smax(r - 0.090 - 0.62 * np.clip(zz - 0.045, 0, 1), np.abs(zz - 0.050) - 0.012, 0.004)
        return np.minimum(ok, smin(ver, kon, 0.012))

    def kr(V, _):
        r = np.hypot(V[:, 0], V[:, 1] / 1.13)
        zz = V[:, 2] - 0.09 * np.maximum(0, -V[:, 1])
        k = np.where((V[:, 2] < 0.052) & (r < 0.097), KRF, SUKN)
        return k

    X = Kucha()
    X.add(setka(tul, ((-0.145, -0.165, -0.002), (0.145, 0.165, 0.125)), 0.0030, kr, "furazh4"), M)

    def koz(p):
        x, y, z = p[..., 0], p[..., 1] / 1.13, p[..., 2]
        r, f = np.hypot(x, y), np.arctan2(-y, np.abs(x) + 1e-6)
        k = np.clip(np.sin(np.maximum(f, 0)), 0, 1)
        z0 = 0.008 - 0.35 * np.maximum(r - 0.088, 0) + 0.10 * x * x / 0.088
        return smax(smax(np.abs(z - z0) - 0.0017, r - 0.090 - 0.052 * k ** 0.7, 0.002), np.maximum(0.086 - r, y - 0.002), 0.002)

    X.add(setka(koz, ((-0.12, -0.18, -0.03), (0.12, 0.01, 0.03)), 0.0018, lambda V, _: np.full(len(V), KOZHN), "kozyr3"), M)
    g = Geo()
    A = np.linspace(pi * 1.06, pi * 1.94, 90)
    g.tube([tuple((M @ np.array([0.1375 * cos(a), 1.13 * 0.1375 * sin(a), 0.0625 + 0.09 * max(0.0, -1.13 * 0.1375 * sin(a)), 1]))[:3]) for a in np.linspace(0, 2 * pi, 97)], 0.0026, KRF, 10)  # кант
    for f0 in (0, pi):  # витой шнур
        g.tube([tuple((M @ np.array([(0.0955 + 0.0016 * cos(26 * a + f0)) * cos(a), 1.13 * (0.0955 + 0.0016 * cos(26 * a + f0)) * sin(a), 0.0145 + 0.0018 * sin(26 * a + f0), 1]))[:3]) for a in A], 0.0021, LAT, 8)
    for s in (-1, 1):
        g.lathe([(0, 0.006), (0.0050, 0.0045), (0.0062, 0.0)], LAT, M @ T_(s * 0.0935, -0.020, 0.0145) @ R_("y", s * 90), 20, 50)
    Mz = M @ T_(0, -0.1050, 0.031) @ R_("x", 84)
    g.lathe([(0, 0.0030), (0.0135, 0.0024), (0.0165, 0.0)], LAT, Mz @ np.diag([0.86, 1.15, 1, 1]), 30, 50)
    for i in range(5):
        a, w = pi / 2 + i * 2 * pi / 5, pi / 5
        for s in (-1, 1):
            g.face([tuple((Mz @ np.array([*p_, 1]))[:3]) for p_ in ((0, 0, 0.0066), (0.0045 * cos(a + s * w), 0.0045 * sin(a + s * w), 0.0036), (0.0112 * cos(a), 0.0112 * sin(a), 0.0034))][:: s], KRF)
    X.add(g.done())
    return X


def na_stol(X, t):
    for k in ("стол", "мелочь"):
        X.add(_P[k])
    for k in ("телефон", "наручники", "фуражка"):
        Z = _P[k]
        for V_, N_, U_, T__, G_ in zip(Z.V, Z.N, Z.U, Z.T, Z.G):
            X.add(dict(V=V_, N=N_, U=U_, T=T__ - T__.min(), G=G_))


def stol(t, T0, T1):
    """«Это Юля»: стол дежурного крупно; трубку сняли, шнур дрожит."""
    init()
    n = t - T0
    k = io_(n, 0, T1 - T0)
    X = Kucha()
    na_stol(X, t)
    A = _P["вилка"]
    X.add(OT.shnur(A, A + np.array([-0.20, -0.10, 0.52 + 0.006 * sin(9 * t)]), 34, 0.0080, 0.05, KRF))
    X.light((-1.00, 1.55, 1.35), "ffdca0", 1.0, 0.9), X.light((-0.20, 1.35, 1.40), "fff0dc", 1.0, 0.55), X.light((-0.05, 2.05, 1.10), "6c8cff", 0.8, 0.5)
    v = (np.array([-0.520 + 0.030 * k, 1.090 + 0.045 * k, 1.300 - 0.040 * k]), np.array([-0.540 + 0.020 * k, 1.670, 0.800]), 41.0 - 2.5 * k, 2.0 - 2.0 * k)
    kino.look(vin=0.34, con=0.16, sat=1.08, bloom=0.10)
    Z = Kucha()
    OT.komnata(Z, t, bez=("решётка", "стол", "фуражка", "аппарат", "наручники", "мелочи"))
    return [Far((OT._O["pl"], Z, v, ((-0.5, 2.6, 1.0), 1.2)), soft=7.0, dim=0.8), Near((_P["pl"], X, v, ((-0.55, 1.68, 0.85), 0.62)), line=0.0018, key=931)]
