"""Настоящий мусор и железо для сцен 20–24 (30.12): картон с маркировкой, пицца, молоко, банки, бутылки, газета, кожура, шина, стул, мешки цемента;
плита пресса с рёбрами, болтами и цилиндрами; фасад дома с окнами. Один атлас рисунков на всё, свет у каждого места свой."""
from obsch14 import *
import musor as Mu, kit
from forma import grid, rbox
from osnova import skydome

m2 = mat2
KART = m2("dca46c", "b07844", "54301f", "26140f", "ffe0b0", "986038", hard=0, hiw=0.05, line=0.40, tex=1)
KARTK = m2("e8b880", "bc8850", "5c3824", "2c1812", "ffe8c0", "a06c40", hard=0, hiw=0.05, line=0.40)
RIS = m2("ffffff", "e0dce4", "78708c", "383048", "ffffff", "c0b8cc", hard=0, hiw=0.35, line=0.35, tex=1)
BUMG = m2("f4ece0", "d0c4bc", "786c7c", "3c3448", "ffffff", "b4a8ac", hard=0, hiw=0.05, line=0.30, tex=1)
STEKZ = m2("6cd098", "2c8c58", "0c3828", "041814", "f0fff4", "3ca878", hard=0, hiw=1.0, line=0.35, ref=0.3)
STEKK = m2("b87440", "7c4420", "341810", "160a08", "ffe4c0", "905430", hard=0, hiw=1.0, line=0.35, ref=0.3)
ZHEST = m2("e8eef8", "a8b4cc", "444e70", "161c34", "ffffff", "8898bc", hard=0, hiw=1.0, line=0.35, ref=0.2)
KOZHU = m2("ffdc50", "dca42c", "744820", "341c10", "fff4b0", "c08830", hard=0, hiw=0.3, line=0.35)
KOZHB = m2("fff4d0", "e4cc90", "8c7048", "44301c", "ffffff", "ccb078", hard=0, hiw=0.1, line=0.3)
REZIN = m2("50546c", "2c3044", "10121e", "05060c", "a0a8c8", "343a54", hard=0, hiw=0.35, line=0.40)
DEREV = m2("b88450", "8c5c34", "44281c", "1e120e", "ffd49c", "744828", hard=0, hiw=0.1, line=0.40)
PLKR = m2("f06050", "c43434", "5c141c", "280a0e", "ffd0c0", "9c2c30", hard=0, hiw=0.8, line=0.35)
PLSI = m2("5c94e8", "3060b8", "142c60", "08122c", "d0e4ff", "284c98", hard=0, hiw=0.8, line=0.35)
PLBE = m2("f4f4f8", "c4c8d8", "646c88", "2c3248", "ffffff", "a4acc4", hard=0, hiw=0.7, line=0.35)
STALN = m2("b4bccc", "7480a0", "2c3450", "0e1224", "f4f8ff", "5c6890", hard=0, hiw=0.8, line=0.45, ref=0.08)
STALT = m2("6c7490", "424a68", "1a1e34", "080a16", "c0c8e4", "383f5c", hard=0, hiw=0.6, line=0.45)
HROMS = m2("f8fcff", "a8b4cc", "343e5c", "0e1428", "ffffff", "8c9cc0", hard=0, hiw=1.0, line=0.35, ref=0.5)
ZHELTK = m2("f0b838", "c08420", "5c3418", "28140c", "ffeca8", "a06c20", hard=0, hiw=0.45, line=0.45)
PLITM = m2("ffffff", "c8bcb4", "5c5058", "201a28", "ffffff", "a49494", hard=0, hiw=0.45, line=0.35, tex=1)
BORTM = m2("ffffff", "a8acc0", "444a68", "161a30", "ffffff", "848cac", hard=0, hiw=0.35, line=0.35, tex=1)
FASM = m2("ffffff", "d0ccdc", "6c6888", "302c48", "ffffff", "a8a4c0", hard=0, hiw=0.05, line=0.0, tex=1)
FASL = lum("ffffff", 0.35, tex=1)
_H = {}


# ------------------------------------------------------------ рисунки
def potyok(c, w, h, q, n, col, k=1.0):
    """Ржавчина: пятно и потёк вниз."""
    for _ in range(n):
        x, y, r = q.uniform(0, w), q.uniform(0, h * 0.8), q.uniform(0.010, 0.050) * k
        c.drawPath(ell(x, y, r, r * q.uniform(0.5, 1.0)), pt(col[int(q.integers(len(col)))], q.uniform(0.35, 0.8), blur=0.004 * k))
        L = q.uniform(0.05, 0.40) * k
        c.drawPath(kit.poly([(x - r * 0.55, y), (x + r * 0.55, y), (x + r * 0.12, y + L), (x - r * 0.08, y + L * 0.9)]), pt(col[int(q.integers(len(col)))], q.uniform(0.2, 0.5), blur=0.004 * k))


def skol(c, x, y, r, q):
    """Скол краски: рваное пятно железа с тёмной кромкой."""
    P = [(x + r * q.uniform(0.55, 1.15) * cos(a), y + r * 0.8 * q.uniform(0.55, 1.15) * sin(a)) for a in np.linspace(0, 2 * pi, 11)[:-1]]
    p = kit.poly(P)
    c.drawPath(p, pt("5c2c18", 1, r * 0.35)), c.drawPath(p, pt("8c94a8")), c.drawPath(kit.poly([(a + r * 0.12, b + r * 0.12) for a, b in P]), pt("6c7488", 0.8))


def plita(c):
    """Лицо плиты 2,2 × 1,9 м: жёлтая краска, сбитая до железа, трафарет, полосы понизу, масло."""
    q = np.random.default_rng(6)
    c.drawRect(skia.Rect.MakeWH(2.2, 1.9), pt(sh=lin(0, 0, 0, 1.9, ["f0b430", "e0a024", "b87818"])))
    for _ in range(60):
        c.drawPath(ell(q.uniform(0, 2.2), q.uniform(0, 1.9), q.uniform(0.05, 0.25), q.uniform(0.03, 0.12)), pt(("8c5420", "f8cc60", "6c3c1c")[int(q.integers(3))], q.uniform(0.08, 0.22), blur=0.03))
    for i in range(-2, 13):  # полосы
        x = i * 0.24
        c.drawPath(kit.poly([(x, 1.9), (x + 0.12, 1.9), (x + 0.40, 1.60), (x + 0.28, 1.60)]), pt("201a24"))
    c.drawRect(skia.Rect.MakeXYWH(0, 1.592, 2.2, 0.012), pt("5c3818"))
    [lab(c, s_, 1.1, y_, 0.20 * w_ / lwid(s_, 0.20, BLACK()), BLACK(), pt("2c1c20", 0.88)) for s_, y_, w_ in (("ПРЕСС", 0.52, 1.30), ("НЕ СТОЯТЬ", 0.775, 0.66), ("ПОД ПЛИТОЙ", 0.900, 0.66))]
    c.drawPath(kit.poly([(1.1, 0.96), (1.36, 1.40), (0.84, 1.40)]), pt("2c1c20", 0.9)), c.drawPath(kit.poly([(1.1, 1.03), (1.30, 1.368), (0.90, 1.368)]), pt("f0b430"))
    c.drawPath(rr(1.083, 1.13, 0.034, 0.13, 0.012), pt("2c1c20")), c.drawCircle(1.1, 1.305, 0.022, pt("2c1c20"))
    for x in np.arange(0.62, 1.62, 0.085):  # трафарет рвётся
        c.drawRect(skia.Rect.MakeXYWH(x, 0.36, 0.006, 0.52), pt("e0a024", 0.55))
    for _ in range(46):
        kr = q.random() < 0.6
        skol(c, q.choice([q.uniform(0, 0.12), q.uniform(2.08, 2.2), q.uniform(0, 2.2)]) if kr else q.uniform(0, 2.2), q.uniform(1.30, 1.9) if kr else q.uniform(0, 1.9), q.uniform(0.012, 0.055), q)
    potyok(c, 2.2, 1.9, q, 46, ("7c3c18", "94481c", "5c2c18"))
    for _ in range(90):
        x, y, a, l = q.uniform(0, 2.2), q.uniform(0, 1.9), q.uniform(-0.35, 0.35) + (pi / 2 if q.random() < 0.75 else 0), q.uniform(0.04, 0.45)
        c.drawLine(x, y, x + l * cos(a), y + l * sin(a), pt("d8dce8" if q.random() < 0.55 else "4c2c18", q.uniform(0.3, 0.8), q.uniform(0.0025, 0.007)))
    for _ in range(9):  # грязь и что-то липкое
        x, y = q.uniform(0.1, 2.1), q.uniform(0.9, 1.7)
        c.drawPath(ell(x, y, 0.05, 0.035), pt("3c2c1c", 0.7, blur=0.006)), c.drawPath(kit.poly([(x - 0.03, y), (x + 0.03, y), (x + 0.004, y + q.uniform(0.1, 0.25))]), pt("3c2c1c", 0.6, blur=0.004))


def bort(c):
    """Стенка кузова 3 × 2 м: синеватое железо листами, швы, ржавчина, номер."""
    q = np.random.default_rng(9)
    c.drawRect(skia.Rect.MakeWH(3, 2), pt(sh=lin(0, 0, 0, 2, ["98a8c8", "7c8cb0", "5c6488"])))
    for x in np.arange(0, 3.01, 0.5):
        c.drawLine(x, 0, x, 2, pt("2c3450", 0.8, 0.008)), c.drawLine(x + 0.008, 0, x + 0.008, 2, pt("d4dcf4", 0.5, 0.004))
        for y in np.arange(0.06, 2, 0.12):
            c.drawCircle(x + 0.035, y, 0.010, pt("4c5878")), c.drawCircle(x + 0.032, y - 0.003, 0.005, pt("d8e0f4"))
    lab(c, "КГ-20", 1.55, 0.55, 0.30, BLACK(), pt("e4ecff", 0.65)), lab(c, "НЕ ВЛЕЗАЙ", 0.75, 1.0, 0.12, BLACK(), pt("ffd040", 0.8))
    potyok(c, 3, 2, q, 60, ("7c4024", "94502c", "4c3438"), 1.3)
    for _ in range(80):
        x, y, l = q.uniform(0, 3), q.uniform(0, 2), q.uniform(0.05, 0.7)
        c.drawLine(x, y, x + l, y + q.uniform(-0.03, 0.03), pt("e4ecff" if q.random() < 0.6 else "2c2c44", q.uniform(0.25, 0.7), q.uniform(0.002, 0.007)))


def karton(c):
    """Бок коробки 60 × 40 см: гофра, скотч, стрелки, надпись."""
    c.drawRect(skia.Rect.MakeWH(60, 40), pt("d09c60"))
    for x in np.arange(0, 60, 0.9):
        c.drawLine(x, 0, x, 40, pt("a87440", 0.28, 0.22))
    c.drawRect(skia.Rect.MakeXYWH(0, 17.6, 60, 5.0), pt("e8d0a0", 0.75)), c.drawRect(skia.Rect.MakeXYWH(0, 17.6, 60, 0.5), pt("fff4d8", 0.6))
    lab(c, "ХРУПКОЕ", 21, 8.2, 6.4, BLACK(), pt("8c2c24", 0.9)), lab(c, "НЕ КАНТОВАТЬ", 21, 13.6, 3.2, BLACK(), pt("4c2c20", 0.9))
    for x in (47, 54):
        c.drawPath(kit.poly([(x, 4), (x + 2.6, 8), (x + 1.0, 8), (x + 1.0, 14), (x - 1.0, 14), (x - 1.0, 8), (x - 2.6, 8)]), pt("4c2c20", 0.9))
    c.drawPath(rr(4, 26, 20, 10, 0.4), pt("f8f4ec")), [c.drawRect(skia.Rect.MakeXYWH(5.5 + 0.9 * i, 27.5, (0.3, 0.6, 0.45)[i % 3], 5), pt("201c24")) for i in range(18)], lab(c, "ул. Подольских, 7", 14, 34.4, 1.6, BOLD(), pt("302c38"))
    c.drawPath(ell(44, 31, 8, 4.5), pt("7c4c28", 0.45, blur=0.8)), c.drawPath(ell(30, 37, 12, 3), pt("6c4024", 0.4, blur=0.8))


def picca(c):
    """Коробка пиццы 33 × 33 сверху."""
    c.drawRect(skia.Rect.MakeWH(33, 33), pt("f4e8d4"))
    c.drawPath(rr(1.0, 1.0, 31, 31, 1), pt("d83828", 1, 0.9))
    c.drawCircle(16.5, 18, 9.8, pt("e8a848")), c.drawCircle(16.5, 18, 8.9, pt("f8d070"))
    for i in range(8):
        a = i * 2.4
        c.drawCircle(16.5 + 5.6 * cos(a) * (0.5 + 0.5 * (i % 2)), 18 + 5.6 * sin(a) * (0.5 + 0.5 * (i % 2)), 1.35, pt("d03c2c")), c.drawCircle(16.5 + 6.6 * cos(a + 1), 18 + 6.6 * sin(a + 1), 0.55, pt("4c9c3c"))
    for a in np.arange(0, pi, pi / 4):
        c.drawLine(16.5 - 9.6 * cos(a), 18 - 9.6 * sin(a), 16.5 + 9.6 * cos(a), 18 + 9.6 * sin(a), pt("c08030", 0.9, 0.22))
    lab(c, "ПИЦЦА", 16.5, 5.4, 5.0, BLACK(), pt("d83828")), lab(c, "24 часа", 16.5, 30.0, 2.0, BOLD(), pt("4c3028"))
    c.drawPath(ell(24, 26, 5, 3.5), pt("c89048", 0.45, blur=0.7))


def gazeta(c):
    """Лист газеты 30 × 42."""
    c.drawRect(skia.Rect.MakeWH(30, 42), pt("ece4d4"))
    lab(c, "ВЕЧЕРНИЙ ГОРОД", 15, 3.4, 2.9, BLACK(), pt("241c28")), c.drawLine(1.5, 5.6, 28.5, 5.6, pt("241c28", 1, 0.16)), lab(c, "ЛЕС ОТСТОЯЛИ", 15, 8.4, 3.0, BLACK(), pt("241c28"))
    c.drawRect(skia.Rect.MakeXYWH(1.6, 11, 17, 11), pt(sh=lin(0, 11, 0, 22, ["8c98a8", "5c6470"])))
    for i in range(7):
        c.drawPath(kit.poly([(3 + 2.3 * i, 12.5 + (i % 3)), (1.6 + 2.3 * i, 21.8), (4.4 + 2.3 * i, 21.8)]), pt("38404c"))
    for k, x in enumerate((1.6, 11, 20.4)):
        for j in range(26):
            y = (23.4 if k < 2 else 11.2) + 0.72 * j
            if y < 41:
                c.drawLine(x, y, x + (8.0 if j % 6 != 5 else 5.0), y, pt("5c5460", 0.8, 0.26))


def moloko(c):
    """Пакет молока 9,5 × 20."""
    c.drawRect(skia.Rect.MakeWH(9.5, 20), pt("f4f8ff")), c.drawRect(skia.Rect.MakeXYWH(0, 11, 9.5, 9), pt("2c6cd0"))
    c.drawPath(kit.curve([(-1, 11.6), (2, 10.2), (5, 11.8), (8, 10.4), (11, 11.4), (11, 13), (-1, 13)], True), pt("2c6cd0"))
    lab(c, "МОЛОКО", 4.75, 6.6, 1.9, BLACK(), pt("1c4c9c")), lab(c, "3,2 %", 4.75, 9.0, 1.5, BLACK(), pt("d83c38")), c.drawCircle(4.75, 15.6, 2.4, pt("f4f8ff")), lab(c, "1 л", 4.75, 15.6, 1.7, BLACK(), pt("1c4c9c"))


def banka(c):
    """Развёртка банки 20 × 12."""
    c.drawRect(skia.Rect.MakeWH(20, 12), pt(sh=lin(0, 0, 0, 12, ["e84038", "b01c28"])))
    for x in (5, 15):
        c.drawPath(rr(x - 4.2, 3.2, 8.4, 5.4, 1), pt("fff4e0")), lab(c, "ТОМАТЫ" if x < 9 else "0,5 л", x, 4.9, 1.8, BLACK(), pt("b01c28")), c.drawCircle(x, 7.2, 1.0, pt("e84038"))


def chipsy(c):
    """Пакет чипсов 18 × 26."""
    c.drawRect(skia.Rect.MakeWH(18, 26), pt(sh=lin(0, 0, 18, 26, ["f8c830", "e88c1c"])))
    c.drawPath(ell(9, 13, 7.6, 6.2), pt("d82c30")), lab(c, "ЧИПСЫ", 9, 12, 3.6, BLACK(), pt("ffffff")), lab(c, "с солью", 9, 15.4, 1.9, BOLD(), pt("ffe8a0"))
    for x, y in ((5, 22), (10, 21), (13.5, 22.6)):
        c.drawPath(ell(x, y, 2.4, 1.5), pt("ffe48c")), c.drawPath(ell(x, y, 2.4, 1.5), pt("b87820", 1, 0.2))


def tbo(c):
    """Лицо бака 1,5 × 0,95 м: трафарет, наклейки, ржавчина (фон прозрачный не нужен: краска та же)."""
    q = np.random.default_rng(4)
    c.drawRect(skia.Rect.MakeWH(1.5, 0.95), pt(sh=lin(0, 0, 0, 0.95, ["4cae72", "2c7c54"])))
    lab(c, "ТБО", 0.40, 0.34, 0.26, BLACK(), pt("f0f8f0", 0.85)), lab(c, "№ 14", 0.40, 0.56, 0.12, BLACK(), pt("f0f8f0", 0.8))
    c.save(), c.translate(0.895, 0.33), c.rotate(-4), c.scale(0.72, 0.9), c.drawPath(rr(-0.17, -0.12, 0.34, 0.24, 0.015), pt("ffd83c")), c.drawPath(rr(-0.158, -0.108, 0.316, 0.216, 0.012), pt("241c20", 1, 0.008))
    lab(c, "МАШИНЫ", 0, -0.045, 0.058, BLACK(), pt("241c20")), lab(c, "НЕ СТАВИТЬ", 0, 0.035, 0.047, BLACK(), pt("c42c2c")), c.restore()
    c.save(), c.translate(1.185, 0.52), c.rotate(5), c.drawPath(rr(-0.10, -0.13, 0.20, 0.26, 0.004), pt("f4f0e8")), lab(c, "ПРОПАЛ", 0, -0.09, 0.040, BLACK(), pt("c42c2c")), lab(c, "КОТ", 0, -0.045, 0.045, BLACK(), pt("241c20"))
    c.drawPath(ell(0, 0.045, 0.045, 0.040), pt("e08c3c")), [c.drawPath(kit.poly([(s * 0.040, 0.02), (s * 0.034, -0.012), (s * 0.010, 0.010)]), pt("e08c3c")) for s in (-1, 1)], [c.drawCircle(s * 0.016, 0.04, 0.006, pt("1c1818")) for s in (-1, 1)], c.restore()
    potyok(c, 1.5, 0.95, q, 26, ("7c4420", "5c3418"), 0.8)
    for _ in range(14):
        skol(c, q.uniform(0, 1.5), q.uniform(0.5, 0.95), q.uniform(0.008, 0.028), q)
    for _ in range(26):
        x, y, l = q.uniform(0, 1.4), q.uniform(0, 0.95), q.uniform(0.03, 0.25)
        c.drawLine(x, y, x + l, y + q.uniform(-0.04, 0.04), pt("c4f0d0" if q.random() < 0.6 else "14402c", 0.6, 0.0035))


def fasad(c):
    """Дом напротив 14 × 12 м ночью: кирпич, балконы, водосток, окна со шторами, где-то горит свет."""
    q = np.random.default_rng(12)
    c.drawRect(skia.Rect.MakeWH(14, 12), pt("6c5470"))
    for j in range(100):
        for i in range(57):
            c.drawRect(skia.Rect.MakeXYWH(i * 0.25 - 0.125 * (j % 2), j * 0.12, 0.235, 0.106), pt(("8c6474", "7c5868", "946c74", "745468")[int(q.integers(4))], 0.85))
    for j in range(4):  # пояса между этажами
        c.drawRect(skia.Rect.MakeXYWH(0, 2.86 + 3 * j, 14, 0.16), pt("b8a8b8")), c.drawRect(skia.Rect.MakeXYWH(0, 3.02 + 3 * j, 14, 0.10), pt("382c48", 0.55))
    svet_ = {(1, 0), (4, 1), (2, 2), (5, 2), (0, 3), (3, 3)}
    for j in range(4):
        for i in range(6):
            x, y = 0.75 + 2.25 * i, 0.70 + 3.0 * j
            g_ = (i, j) in svet_
            c.drawPath(rr(x - 0.16, y - 0.16, 1.62, 2.02, 0.02), pt("c8b8c4")), c.drawRect(skia.Rect.MakeXYWH(x - 0.24, y + 1.80, 1.78, 0.12), pt("dccfd8"))
            c.save(), c.clipRect(skia.Rect.MakeXYWH(x, y, 1.30, 1.70))
            c.drawRect(skia.Rect.MakeXYWH(x, y, 1.30, 1.70), pt(sh=lin(0, y, 0, y + 1.7, ["ffe8a0", "ffc458"] if g_ else ["2c3460", "181c3c"])))
            if g_:
                for s in (0, 1):  # шторы
                    x0 = x if s == 0 else x + 1.30
                    d = 1 if s == 0 else -1
                    c.drawPath(kit.poly([(x0, y), (x0 + d * 0.42, y), (x0 + d * 0.30, y + 0.9), (x0 + d * 0.36, y + 1.7), (x0, y + 1.7)]), pt(("e88c50", "d86c80", "c8a050")[(i + j) % 3], 0.92))
                    for k in range(3):
                        c.drawLine(x0 + d * (0.10 + 0.11 * k), y, x0 + d * (0.07 + 0.09 * k), y + 1.7, pt("8c4c38", 0.45, 0.025))
                c.drawLine(x + 0.65, y, x + 0.65, y + 0.32, pt("5c3828", 1, 0.02)), c.drawPath(kit.poly([(x + 0.50, y + 0.46), (x + 0.80, y + 0.46), (x + 0.71, y + 0.30), (x + 0.59, y + 0.30)]), pt("fff8dc"))
                if (i + j) % 2:
                    c.drawPath(ell(x + 0.66, y + 1.08, 0.13, 0.16), pt("4c2c34")), c.drawPath(ell(x + 0.66, y + 1.62, 0.30, 0.40), pt("4c2c34"))
                else:  # цветок
                    c.drawPath(rr(x + 0.52, y + 1.44, 0.24, 0.26, 0.03), pt("a8502c")), [c.drawPath(ell(x + 0.64 + 0.11 * k, y + 1.30 - 0.05 * (k % 2), 0.05, 0.17), pt("3c7c44")) for k in (-1, 0, 1)]
            else:
                c.drawPath(kit.poly([(x + 0.2, y), (x + 0.7, y), (x + 0.1, y + 1.7), (x - 0.4, y + 1.7)]), pt("8c9cdc", 0.16))
            c.restore()
            for xx in (x, x + 0.44, x + 1.30):
                c.drawLine(xx, y, xx, y + 1.70, pt("e8e0ec", 1, 0.07))
            for yy in (y, y + 0.48, y + 1.70):
                c.drawLine(x, yy, x + 1.30, yy, pt("e8e0ec", 1, 0.07))
            if i in (2, 5):  # балкон с хламом
                c.drawRect(skia.Rect.MakeXYWH(x - 0.35, y + 1.05, 2.0, 0.95), pt("4c5478")), c.drawRect(skia.Rect.MakeXYWH(x - 0.35, y + 1.05, 2.0, 0.08), pt("a0a8c8"))
                for k in range(9):
                    c.drawLine(x - 0.3 + 0.235 * k, y + 1.1, x - 0.3 + 0.235 * k, y + 2.0, pt("8088ac", 0.8, 0.025))
                c.drawRect(skia.Rect.MakeXYWH(x + 0.1, y + 0.72, 0.5, 0.33), pt("8c7050")), c.drawPath(rr(x + 0.9, y + 0.62, 0.14, 0.45, 0.05), pt("b04048"))
            elif i == 3:  # кондиционер
                c.drawPath(rr(x + 1.42, y + 1.1, 0.62, 0.48, 0.05), pt("d0d0dc")), c.drawCircle(x + 1.66, y + 1.34, 0.18, pt("7c8098")), [c.drawLine(x + 1.66 - 0.16 * cos(a), y + 1.34 - 0.16 * sin(a), x + 1.66 + 0.16 * cos(a), y + 1.34 + 0.16 * sin(a), pt("d0d0dc", 1, 0.02)) for a in (0.3, 1.35, 2.4)]
    for x in (0.28, 13.7):
        c.drawLine(x, 0, x, 12, pt("8c94a8", 1, 0.16)), c.drawLine(x - 0.04, 0, x - 0.04, 12, pt("d0d8e8", 0.7, 0.03))
        for y in np.arange(0.5, 12, 1.5):
            c.drawRect(skia.Rect.MakeXYWH(x - 0.12, y, 0.24, 0.07), pt("5c6478"))
    p = [(x, 2.9 + 0.35 * sin(x * 0.7) ** 2) for x in np.arange(0, 14.1, 0.5)]
    c.drawPath(put_(p), pt("1c1828", 0.8, 0.035))
    c.drawRect(skia.Rect.MakeWH(14, 12), pt("141038", 0.42))
    for (i, j) in svet_:
        x, y = 0.75 + 2.25 * i, 0.70 + 3.0 * j
        c.drawRect(skia.Rect.MakeXYWH(x, y, 1.30, 1.70), skia.Paint(AntiAlias=True, Color=skia.Color(255, 200, 100, 90), BlendMode=skia.BlendMode.kPlus)), c.drawCircle(x + 0.65, y + 0.85, 1.5, pt("ffb858", 0.16, blur=0.5))


def pribory(c):
    """Щиток грузовика 60 × 22 см: два круглых прибора, лампы, часы."""
    c.drawRect(skia.Rect.MakeWH(60, 22), pt("0c0e14"))
    for x, m, s, u in ((13, "120", "км/ч", 0.36), (47, "30", "об/мин", 0.52)):
        c.drawCircle(x, 11, 9.6, pt("2c3240")), c.drawCircle(x, 11, 9.0, pt("08090e")), c.drawCircle(x, 11, 9.0, pt("9cc4ff", 0.8, 0.22))
        for i in range(25):
            a = rad_(135 + 270 * i / 24)
            r1 = 7.0 if i % 4 == 0 else 7.8
            c.drawLine(x + r1 * cos(a), 11 + r1 * sin(a), x + 8.6 * cos(a), 11 + 8.6 * sin(a), pt("ffffff" if i < 20 else "ff5040", 1, 0.34 if i % 4 == 0 else 0.18))
            if i % 4 == 0:
                lab(c, str(int(int(m) * i / 24)), x + 5.6 * cos(a), 11 + 5.6 * sin(a), 1.5, BOLD(), pt("e8f0ff"))
        a = rad_(135 + 270 * u)
        c.drawLine(x - 1.4 * cos(a), 11 - 1.4 * sin(a), x + 7.4 * cos(a), 11 + 7.4 * sin(a), pt("ff5a30", 1, 0.55)), c.drawCircle(x, 11, 1.3, pt("30343c")), lab(c, s, x, 15.4, 1.3, BOLD(), pt("a8b8d4"))
    c.drawPath(rr(24, 4, 12, 7, 0.8), pt("0c2418")), lab(c, "05:42", 30, 7.4, 3.6, BLACK(), pt("5cffa0"))
    for i, q_ in enumerate(("40d860", "ffb020", "ff4030", "4890ff", "ffb020", "40d860")):
        c.drawPath(rr(24.2 + 2.0 * i, 14, 1.6, 1.6, 0.3), pt(q_, 1.0 if i in (0, 3) else 0.35))


def foto(c):
    """Снимок на козырьке 9 × 12: дочка с рисунком солнца."""
    c.drawRect(skia.Rect.MakeWH(9, 12), pt("fffaf0")), c.drawRect(skia.Rect.MakeXYWH(0.6, 0.6, 7.8, 8.8), pt("8cd0f0")), c.drawCircle(6.8, 2.4, 1.1, pt("ffe050")), c.drawRect(skia.Rect.MakeXYWH(0.6, 7.4, 7.8, 2.0), pt("6cc060"))
    c.drawPath(ell(4.2, 5.2, 1.5, 1.7), pt("8c5030")), c.drawPath(ell(4.2, 5.4, 1.2, 1.35), pt("ffd4b0")), c.drawPath(ell(4.2, 8.4, 1.7, 1.9), pt("f06c90")), [c.drawCircle(4.2 + s * 0.45, 5.3, 0.14, pt("2c1c1c")) for s in (-1, 1)], lab(c, "папе", 4.5, 10.7, 1.6, BOLD(), pt("3c4c9c"))


def magnitola(c):
    c.drawRect(skia.Rect.MakeWH(22, 8), pt("14161e")), c.drawPath(rr(5, 1.2, 12, 5.6, 0.5), pt("0a1c30"))
    for x in (2.5, 19.5):
        c.drawCircle(x, 4, 1.7, pt("3c4250")), c.drawCircle(x, 4, 1.7, pt("a8b4c8", 1, 0.16)), c.drawLine(x, 4, x + 0.9, 3.0, pt("ffffff", 1, 0.2))


def grunt(c):
    """Земля свалки 4 × 4 м: утоптанная грязь, следы гусениц, крошка мусора."""
    q = np.random.default_rng(31)
    c.drawRect(skia.Rect.MakeWH(4, 4), pt("7c6054"))
    for _ in range(260):
        x, y, r = q.uniform(0, 4), q.uniform(0, 4), q.uniform(0.03, 0.30)
        for dx in (-4, 0, 4):
            for dy in (-4, 0, 4):
                if -0.4 < x + dx < 4.4 and -0.4 < y + dy < 4.4:
                    c.drawPath(ell(x + dx, y + dy, r, r * 0.6), pt(("5c4440", "94786a", "4c3838", "a08470")[_ % 4], 0.30, blur=0.02))
    for x0 in (0.9, 2.5):
        for y in np.arange(0, 4, 0.16):
            c.drawPath(kit.poly([(x0, y), (x0 + 0.42, y + 0.05), (x0 + 0.42, y + 0.11), (x0, y + 0.06)]), pt("3c2c2c", 0.55))
    for _ in range(420):
        x, y, a, s = q.uniform(0.03, 3.97), q.uniform(0.03, 3.97), q.uniform(0, 360), q.uniform(0.008, 0.035)
        c.save(), c.translate(x, y), c.rotate(a), c.drawRect(skia.Rect.MakeXYWH(-s, -s * 0.6, 2 * s, 1.2 * s), pt(("f0ece4", "d84840", "4884d0", "e8c050", "58a870", "c8a478", "28242c", "a8b4c4")[_ % 8], 0.92)), c.drawLine(-s, s * 0.6, s, s * 0.6, pt("2c2024", 0.6, 0.006)), c.restore()


def gorod(c):
    """Борт мусоровоза 4,6 × 1,2 м."""
    c.drawRect(skia.Rect.MakeWH(4.6, 1.2), pt("f4f0ec")), c.drawRect(skia.Rect.MakeXYWH(0, 0.92, 4.6, 0.28), pt("3c9c5c")), c.drawRect(skia.Rect.MakeXYWH(0, 0.88, 4.6, 0.03), pt("f0b430"))
    lab(c, "ЧИСТЫЙ ГОРОД", 2.62, 0.40, 0.42, BLACK(), pt("2c7c4c")), lab(c, "вывозим всё", 2.62, 0.72, 0.20, BOLD(), pt("4c4450")), lab(c, "8 (495) 112-00-20", 2.62, 1.065, 0.15, BLACK(), pt("f4fff4"))
    c.drawPath(kit.curve([(0.18, 0.62), (0.28, 0.26), (0.62, 0.14), (0.64, 0.46), (0.44, 0.70)], True), pt("4cb068")), c.drawPath(put_([(0.14, 0.78), (0.30, 0.56), (0.56, 0.24)]), pt("2c7c4c", 1, 0.022))
    potyok(c, 4.6, 1.2, np.random.default_rng(3), 26, ("7c5038", "54483c"))
    c.drawRect(skia.Rect.MakeWH(4.6, 1.2), pt(sh=lin(0, 0.6, 0, 1.2, [C("4c3c34", 0.0), C("4c3c34", 0.55)])))


def hlam_t(c):
    """Сплошной мусор 5 × 5 м сверху: мешки, коробки, бутылки, тряпьё — слоями, с тенями. Края сходятся зеркально."""
    q = np.random.default_rng(77)
    c.drawRect(skia.Rect.MakeWH(5, 5), pt("5c4844"))
    KR = ("e8e0d8", "c89868", "3c5cb0", "2c7c58", "c84840", "e8b840", "7c6c8c", "a8b8c8", "4c4454", "e0885c", "6cb0c8", "d8c8b0")
    for sl, (n, a, b) in enumerate(((420, 0.10, 0.34), (620, 0.05, 0.20), (900, 0.02, 0.09))):
        for _ in range(n):
            x, y, r, kr, g_ = q.uniform(0, 5), q.uniform(0, 5), q.uniform(a, b), KR[int(q.integers(len(KR)))], q.uniform(0, 360)
            tip = int(q.integers(5))
            c.save(), c.translate(x, y)
            T__ = pt("1c1420", 0.55, blur=0.16 * r)
            if tip == 0:  # мешок
                P = [(r * q.uniform(0.75, 1.1) * cos(w), r * 0.8 * q.uniform(0.75, 1.1) * sin(w)) for w in np.linspace(0, 2 * pi, 10)[:-1]]
                kr = ("2c3464", "3c58b4", "2c705c", "3c3450", "20202c")[int(q.integers(5))]
                c.save(), c.translate(0.12 * r, 0.2 * r), c.drawPath(kit.curve(P, True), T__), c.restore()
                c.drawPath(kit.curve(P, True), pt(kr)), c.drawPath(kit.curve([(0.6 * u - 0.1 * r, 0.55 * w - 0.18 * r) for u, w in P], True), pt("ffffff", 0.18, blur=0.10 * r))
                for w in np.linspace(0, 2 * pi, 7)[:-1]:
                    c.drawLine(0, 0, 0.6 * r * cos(w), 0.5 * r * sin(w), pt("0c0c1c", 0.35, 0.03 * r))
            else:
                c.save(), c.translate(0.10 * r, 0.16 * r), c.rotate(g_), c.drawRect(skia.Rect.MakeXYWH(-r, -0.6 * r, 2 * r, 1.2 * r), T__), c.restore()
                c.rotate(g_)
                if tip == 1:
                    c.drawRect(skia.Rect.MakeXYWH(-r, -0.6 * r, 2 * r, 1.2 * r), pt("c89458")), c.drawRect(skia.Rect.MakeXYWH(-r, -0.1 * r, 2 * r, 0.2 * r), pt("e8cc98")), c.drawRect(skia.Rect.MakeXYWH(-r, 0.35 * r, 2 * r, 0.25 * r), pt("7c5030", 0.5))
                elif tip == 2:
                    c.drawPath(rr(-r, -0.28 * r, 1.5 * r, 0.56 * r, 0.2 * r), pt(kr)), c.drawPath(rr(0.4 * r, -0.12 * r, 0.6 * r, 0.24 * r, 0.08 * r), pt(kr)), c.drawRect(skia.Rect.MakeXYWH(-0.7 * r, -0.28 * r, 0.6 * r, 0.56 * r), pt("f4f0e8", 0.85)), c.drawLine(-0.9 * r, -0.16 * r, 0.4 * r, -0.16 * r, pt("ffffff", 0.6, 0.06 * r))
                else:
                    P = [(-r, -0.6 * r), (0.9 * r, -0.7 * r), (r, 0.5 * r), (0.1 * r, 0.65 * r), (-0.9 * r, 0.55 * r)]
                    c.drawPath(kit.poly(P), pt(kr)), c.drawPath(kit.poly([(-0.2 * r, -0.65 * r), (0.9 * r, -0.7 * r), (r, 0.5 * r)]), pt("ffffff", 0.20)), c.drawLine(-r, 0.1 * r, 0.9 * r, -0.05 * r, pt("1c1420", 0.4, 0.05 * r))
            c.restore()


def schit(c):
    """Щит 10 × 5: тот же посёлок, что обещали; краска облезла."""
    q = np.random.default_rng(3)
    c.drawRect(skia.Rect.MakeWH(10, 5), pt(sh=lin(0, 0, 0, 5, ["ffe070", "f0a83c"]))), c.drawRect(skia.Rect.MakeXYWH(0.16, 0.16, 9.68, 4.68), pt("2c2048", 1, 0.10))
    for s, y, h, kr in (("ЗДЕСЬ БУДЕТ", 0.95, 0.86, "2c2048"), ("ПОСЁЛОК", 2.28, 1.50, "2c2048"), ("ДЛЯ МИЛЛИОНЕРОВ", 3.92, 1.0, "c42848")):
        lab(c, s, 5, y, h * min(1, 9.0 / lwid(s, h, BLACK())), BLACK(), pt(kr))
    potyok(c, 10, 5, q, 40, ("7c4c30", "5c4440"), 3.0)
    for _ in range(16):
        x, y, r = q.uniform(0, 10), q.uniform(0, 5), q.uniform(0.1, 0.45)
        c.drawPath(kit.poly([(x + r * q.uniform(0.5, 1.2) * cos(w), y + 0.6 * r * q.uniform(0.5, 1.2) * sin(w)) for w in np.linspace(0, 2 * pi, 9)[:-1]]), pt("d8ccc4"))


def doroga(c):
    """Дорога 6 × 12: старый асфальт, трещины, лужи, грязь у краёв."""
    q = np.random.default_rng(32)
    c.drawRect(skia.Rect.MakeWH(6, 12), pt("746c80"))
    for _ in range(6000):
        c.drawCircle(q.uniform(0, 6), q.uniform(0, 12), q.uniform(0.006, 0.022), pt(("a8a0b4", "4c4658", "8c8498")[int(q.integers(3))], 0.55))
    for _ in range(9):
        x, y = q.uniform(0.6, 5.4), q.uniform(0, 12)
        P = [(x, y)]
        for _ in range(9):
            P.append((P[-1][0] + q.uniform(-0.25, 0.25), P[-1][1] + q.uniform(0.05, 0.3)))
        c.drawPath(put_(P), pt("2c2638", 0.9, 0.022))
    for x, y, a, b in ((1.6, 2.6, 0.55, 1.0), (4.5, 7.4, 0.62, 1.15), (2.2, 10.0, 0.4, 0.5), (4.9, 3.1, 0.3, 0.45)):  # лужи: рваный край, мокрая кайма, внутри небо с облаком
        f = q.uniform(0, 6, 4)
        kr = lambda z: put_([(x + a * z * (1 + 0.16 * sin(3 * u + f[0]) + 0.10 * sin(5 * u + f[1]) + 0.05 * sin(9 * u + f[2])) * cos(u), y + b * z * (1 + 0.14 * sin(2 * u + f[3]) + 0.09 * sin(6 * u + f[0])) * sin(u)) for u in np.linspace(0, 2 * pi, 70)[:-1]])
        for z, k, al in ((1.22, "3c3450", 0.45), (1.08, "2c2440", 0.7)):
            r_ = kr(z)
            r_.close(), c.drawPath(r_, pt(k, al, blur=0.05))
        r_ = kr(1.0)
        r_.close()
        c.save(), c.clipPath(r_, True), c.drawRect(skia.Rect.MakeLTRB(x - 2 * a, y - 2 * b, x + 2 * a, y + 2 * b), pt(sh=lin(x, y - b, x, y + b, ["6c4ca4", "b87cb8", "f0a8a0", "ffd8b0"])))
        for i in range(5):
            c.drawPath(ell(x + a * q.uniform(-0.7, 0.7), y + b * q.uniform(-0.8, 0.8), a * q.uniform(0.3, 0.7), b * 0.06), pt("ffe8d8", 0.7, blur=0.02))
        c.restore(), c.drawPath(r_, pt("ffeedd", 0.55, 0.014))
    for y in (1.2, 7.2):
        c.drawPath(rr(2.93, y, 0.14, 3.2, 0.03), pt("f8ece0", 0.9)), [c.drawPath(ell(2.93 + 0.14 * q.random(), y + 3.2 * q.random(), 0.03, 0.06), pt("746c80")) for _ in range(12)]
    for s in (0, 1):
        for _ in range(200):
            x = abs(q.normal(0, 0.28))
            c.drawCircle(6 - x if s else x, q.uniform(0, 12), q.uniform(0.03, 0.16), pt(("6c5450", "84685c", "4c3c40")[int(q.integers(3))], 0.6, blur=0.02))


def moskva(c):
    """Москва на горизонте 170 × 46 м рисунка: Сити, Останкино, высотка, Кремль, дома с окнами — в утренней дымке."""
    q = np.random.default_rng(5)
    H = 46
    def okna(x, w, h, kr="ffdc9c", sh=0.42, dx=0.9, dy=1.15):
        for a in np.arange(x + 0.5, x + w - 0.6, dx):
            for b in np.arange(1.0, h - 0.8, dy):
                if q.random() < sh:
                    c.drawRect(skia.Rect.MakeXYWH(a, H - b - 0.5, 0.42, 0.55), pt(kr if q.random() < 0.8 else "b8d0ff", q.uniform(0.35, 0.95)))
    def dom(x, w, h, kr):
        c.drawRect(skia.Rect.MakeXYWH(x, H - h, w, h), pt(sh=lin(0, H - h, 0, H, [C(kr), C("d89498")]))), c.drawRect(skia.Rect.MakeXYWH(x + w * 0.72, H - h, w * 0.28, h), pt("3c2c60", 0.25))
    for i in range(60):  # дальние
        w, h = q.uniform(2.5, 6), q.uniform(3, 9)
        dom(2.9 * i - 3, w, h, "b8889c")
    x = 22  # Сити
    for w, h, t_ in ((5.0, 27, 0), (4.4, 33, 1), (4.0, 24, 2), (5.2, 36, 3), (4.4, 29, 4), (3.8, 21, 0)):
        k = ("6c5c94", "7c6494", "5c5490", "745c90", "845c88")[t_]
        if t_ == 1:  # Эволюция: закручена
            P = [(x + 1.1 * sin(0.14 * z), H - z) for z in np.linspace(0, h, 20)] + [(x + w + 1.1 * sin(0.14 * z + 0.9), H - z) for z in np.linspace(h, 0, 20)]
            c.drawPath(kit.poly(P), pt(sh=lin(0, H - h, 0, H, [C(k), C("d08c98")])))
            for z in np.arange(1, h, 0.9):
                c.drawLine(x + 1.1 * sin(0.14 * z), H - z, x + w + 1.1 * sin(0.14 * z + 0.9), H - z, pt("ffc8a8", 0.40, 0.16))
        elif t_ == 3:  # острая
            c.drawPath(kit.poly([(x, H), (x, H - h * 0.86), (x + w * 0.35, H - h), (x + w, H - h * 0.70), (x + w, H)]), pt(sh=lin(0, H - h, 0, H, [C(k), C("d08c98")])))
            for z in np.arange(1, h * 0.7, 1.0):
                c.drawLine(x + 0.2, H - z, x + w - 0.2, H - z, pt("ffc8a8", 0.35, 0.14))
            c.drawLine(x + w * 0.35, H - h, x + w * 0.35, H - h - 4, pt(k, 1, 0.22))
        else:
            dom(x, w, h, k)
            for a in np.arange(x + 0.5, x + w, 0.7):
                c.drawLine(a, H - h + 0.4, a, H, pt("ffd0b0", 0.28, 0.12))
        okna(x, w, h * 0.68, sh=0.30)
        c.drawCircle(x + w / 2, H - h - 0.2, 0.30, pt("ff4c4c"))
        x += w + 1.1
    for z0, z1, w0, w1 in ((0, 9, 3.4, 1.5), (9, 25, 1.5, 0.9), (25, 27.5, 2.3, 2.3), (27.5, 34, 0.7, 0.5), (34, 43, 0.35, 0.12)):  # Останкино
        c.drawPath(kit.poly([(66 - w0 / 2, H - z0), (66 + w0 / 2, H - z0), (66 + w1 / 2, H - z1), (66 - w1 / 2, H - z1)]), pt("745c8c"))
    [c.drawLine(64.9, H - z, 67.1, H - z, pt("ffd0a0", 0.9, 0.22)) for z in (25.8, 26.8)], c.drawCircle(66, H - 43, 0.35, pt("ff4848"))
    for w, a, b in ((17, 0, 9), (10.5, 9, 14), (6, 14, 20), (3, 20, 24)):  # высотка
        dom(86 - w / 2, w, b, "8c6890")
        okna(86 - w / 2, w, b, dx=0.8, dy=1.0)
    c.drawPath(kit.poly([(84.9, H - 24), (87.1, H - 24), (86, H - 35)]), pt("8c6890")), c.drawPath(kit.poly([(86 + (0.95 if k % 2 == 0 else 0.4) * sin(k * pi / 5), H - 35.6 - (0.95 if k % 2 == 0 else 0.4) * cos(k * pi / 5)) for k in range(10)]), pt("ff5048"))
    for sx in (-7, 7):
        dom(86 + sx - 1.2, 2.4, 12.5, "8c6890"), c.drawPath(kit.poly([(86 + sx - 1.2, H - 12.5), (86 + sx + 1.2, H - 12.5), (86 + sx, H - 16)]), pt("8c6890"))
    c.drawRect(skia.Rect.MakeXYWH(103, H - 5.2, 24, 5.2), pt("b85c60")), [c.drawRect(skia.Rect.MakeXYWH(103 + 1.2 * i, H - 6.0, 0.7, 0.9), pt("b85c60")) for i in range(20)]  # Кремль
    for x0, h in ((106, 14), (117, 17.5), (125, 12)):
        c.drawRect(skia.Rect.MakeXYWH(x0 - 1.5, H - h * 0.62, 3, h * 0.62), pt("a84c58")), c.drawRect(skia.Rect.MakeXYWH(x0 - 1.1, H - h * 0.74, 2.2, h * 0.13), pt("c06468")), c.drawPath(kit.poly([(x0 - 1.1, H - h * 0.74), (x0 + 1.1, H - h * 0.74), (x0, H - h)]), pt("4c7c74")), c.drawCircle(x0, H - h - 0.3, 0.42, pt("ff4848"))
        if h > 17:
            c.drawCircle(x0, H - h * 0.55, 0.95, pt("2c2838")), c.drawCircle(x0, H - h * 0.55, 0.95, pt("ffd878", 1, 0.16))
    for x0, r in ((111, 1.5), (113.4, 1.0)):
        c.drawRect(skia.Rect.MakeXYWH(x0 - r * 0.8, H - 8.4, 1.6 * r, 3.4), pt("e8d4cc")), c.drawPath(ell(x0, H - 9.4, r, r * 1.1), pt("f0b850")), c.drawLine(x0, H - 10.4, x0, H - 12.2, pt("f0b850", 1, 0.16))
    for i in range(30):  # ближние дома
        w, h = q.uniform(4, 8), q.uniform(3.0, 8.5)
        x0 = 5.9 * i - 4 + q.uniform(-1, 1)
        if 100 < x0 < 126:
            h *= 0.45
        dom(x0, w, h, ("9c7090", "ac7888", "8c6488")[i % 3]), okna(x0, w, h, sh=0.5)
    for x0 in (14, 58, 97, 140, 158):  # трубы с паром
        c.drawRect(skia.Rect.MakeXYWH(x0, H - 13, 1.0, 13), pt("9c6c84")), [c.drawRect(skia.Rect.MakeXYWH(x0, H - 13 + 2.4 * k, 1.0, 1.0), pt("d85c5c", 0.9)) for k in range(3)]
        for k in range(7):
            c.drawPath(ell(x0 + 0.6 + 1.5 * k, H - 14 - 1.1 * k, 1.0 + 0.55 * k, 0.8 + 0.35 * k), pt("ffe4dc", 0.55 - 0.06 * k, blur=0.5))
    c.drawRect(skia.Rect.MakeXYWH(0, H - 16, 170, 16), pt(sh=lin(0, H - 16, 0, H, [C("ffb8a0", 0.0), C("ffc0a4", 0.80)])))


ATLAS = [("хлам", 5, 5, hlam_t, 290), ("щит", 10, 5, schit, 120), ("дорога", 6, 12, doroga, 120), ("москва", 170, 46, moskva, 14), ("город", 4.6, 1.2, gorod, 230), ("плита", 2.2, 1.9, plita, 640), ("борт", 3, 2, bort, 330), ("картон", 60, 40, karton, 10), ("пицца", 33, 33, picca, 13), ("газета", 30, 42, gazeta, 13), ("молоко", 9.5, 20, moloko, 22), ("банка", 20, 12, banka, 20),
         ("чипсы", 18, 26, chipsy, 16), ("тбо", 1.5, 0.95, tbo, 640), ("фасад", 14, 12, fasad, 110), ("приборы", 60, 22, pribory, 14), ("фото", 9, 12, foto, 22), ("магнитола", 22, 8, magnitola, 20), ("грунт", 4, 4, grunt, 190)]


def atlas():
    if "tx" not in _H:
        tx = Tex(4096, 6144)
        for nm, w, h, fn, k in ATLAS:
            tx.add(nm, w, h, fn, k)
        _H["tx"], _H["png"] = tx, tx.done()
    return _H["tx"]


def mesto(imya, L=(0.06, -0.52, 0.85), tn=(0.80, 0.78, 0.94), fog=(24, 24, 56, 8.0, 60.0, 1, 1), dark=0.42, nebo=((0, "080a20"), (0.6, "141838"), (1, "2c2450")), hor="1c1838"):
    if ("pl", imya) not in _H:
        atlas()
        sk, sp = skydome(list(nebo), None, None, horizon=hor)
        pl = Place(_H["png"], np.full((8, 8, 3), (34, 38, 62), "u1"), (-5, 5, 1.0), sk, sp, L=L, fog=fog, dark=dark)
        pl.tn = np.array([*tn, 1.0, 0.5])
        _H["pl", imya] = pl
    return _H["pl", imya]


def list_(g, nm, w, h, mat, M, two=True, z=0.0):
    """Плоский рисунок в плоскости xy матрицы M, верх рисунка к +y."""
    P = [(-w / 2, -h / 2, z), (w / 2, -h / 2, z), (w / 2, h / 2, z), (-w / 2, h / 2, z)]
    Q = [tuple((M @ np.array([*p, 1.0]))[:3]) for p in P]
    g.face(Q, mat, _H["tx"].full(nm))
    if two:
        g.face([tuple((M @ np.array([p[0], p[1], p[2] - 0.0012, 1.0]))[:3]) for p in P[::-1]], KARTK if mat == KART else BUMG if mat == BUMG else ZHEST)


# ------------------------------------------------------------ вещи: низ около нуля, размер настоящий
def _korobka(g):
    tx = _H["tx"]
    a, b, h = 0.30, 0.20, 0.40
    for s, P in enumerate(([(-a, -b), (a, -b)], [(a, -b), (a, b)], [(a, b), (-a, b)], [(-a, b), (-a, -b)])):
        (x0, y0), (x1, y1) = P
        g.face([(x0, y0, 0), (x1, y1, 0), (x1, y1, h), (x0, y0, h)], KART, tx.full("картон") if s % 2 == 0 else tx.uv("картон", (0, 40), (40, 40), (40, 0), (0, 0)))
        g.face([(x1 * 0.99, y1 * 0.99, 0), (x0 * 0.99, y0 * 0.99, 0), (x0 * 0.99, y0 * 0.99, h), (x1 * 0.99, y1 * 0.99, h)], KARTK)
        nx, ny = (0, -1), (1, 0)
        d = [(0, -1), (1, 0), (0, 1), (-1, 0)][s]
        l, dz = 0.17, (0.05, -0.06, 0.09, -0.02)[s]
        A = [(x0, y0, h), (x1, y1, h), (x1 * 0.97 + d[0] * l, y1 * 0.97 + d[1] * l, h + dz), (x0 * 0.97 + d[0] * l, y0 * 0.97 + d[1] * l, h + dz)]
        g.face(A, KARTK), g.face(A[::-1], KARTK)
    g.face([(-a, -b, 0.004), (a, -b, 0.004), (a, b, 0.004), (-a, b, 0.004)], KARTK)


def _picca(g):
    rbox(g, (0, 0, 0.018), (0.33, 0.33, 0.034), 0.004, KARTK, n=1)
    list_(g, "пицца", 0.328, 0.328, RIS, T_(0, 0, 0.0362), two=False)
    M = T_(0, 0.165, 0.036) @ R_("x", 62) @ T_(0, 0.165, 0)
    list_(g, "пицца", 0.33, 0.33, RIS, M @ R_("y", 180), two=False), rbox(g, (0, 0, 0.002), (0.33, 0.33, 0.003), 0.001, KARTK, M, n=1)


def _butylka(g, m=STEKZ):
    g.lathe([(0, 0.004), (0.026, 0.0), (0.033, 0.004), (0.034, 0.02), (0.034, 0.150), (0.030, 0.178), (0.016, 0.212), (0.0135, 0.230), (0.0135, 0.262), (0.0158, 0.264), (0.0158, 0.274), (0.0125, 0.276), (0.011, 0.262)], m, T_(0, 0, 0.034) @ R_("y", 90) @ T_(0, 0, -0.13), 30, 50)
    g.lathe([(0.0346, 0.050), (0.0346, 0.130)], PLBE, T_(0, 0, 0.034) @ R_("y", 90) @ T_(0, 0, -0.13), 30, 50)


def _banka(g, otkr=True):
    tx = _H["tx"]
    x, y, k, w, h = tx.r["банка"]
    M = T_(0, 0, 0.0)
    grid(g, lambda u, v: (0.037 * np.cos(2 * pi * u), 0.037 * np.sin(2 * pi * u), 0.105 * (1 - v) + 0.002), 40, 4, RIS, (x, y, w * k, h * k), M, cu=True, flip=True)
    g.lathe([(0.037, 0.0), (0.0385, 0.002), (0.037, 0.004)], ZHEST, M, 40, 50), g.lathe([(0.037, 0.105), (0.0388, 0.108), (0.0370, 0.111), (0.0345, 0.108), (0.0335, 0.030), (0, 0.030)], ZHEST, M, 40, 50)
    if otkr:
        Mk = M @ T_(0.033, 0, 0.109) @ R_("y", -70) @ T_(-0.034, 0, 0)
        g.lathe([(0.034, 0.0), (0.030, 0.0012), (0.024, 0.0004), (0.018, 0.0014), (0, 0.0010)], ZHEST, Mk, 36, 50), g.lathe([(0, -0.0012), (0.034, -0.0010)], ZHEST, Mk, 36, 50)


def _kozhura(g):
    for i, a in enumerate((20, 118, 205, 300)):
        ca, sa = cos(rad_(a)), sin(rad_(a))
        def F(u, v, ca=ca, sa=sa, i=i):
            r = 0.002 + 0.135 * v
            z = 0.045 * np.sin(pi * np.clip(1 - v * 1.05, 0, 1)) ** 1.0 + 0.004 + 0.012 * np.sin(5 * v + i)
            w = 0.022 * np.sin(pi * np.clip(0.12 + 0.86 * v, 0, 1)) ** 0.8 * (2 * u - 1)
            return ca * r - sa * w, sa * r + ca * w, z + 0.006 * (1 - (2 * u - 1) ** 2)
        grid(g, F, 8, 16, KOZHU), grid(g, F, 8, 16, KOZHB, flip=True)
    g.tube([(0, 0, 0.004), (0.004, 0, 0.030), (0.010, 0.004, 0.052)], 0.0065, KOZHU, 10)


def _gazeta(g, seed=1):
    q = np.random.default_rng(seed)
    x, y, k, w, h = _H["tx"].r["газета"]
    a = q.uniform(0, 6, 4)
    def F(u, v):
        X, Y = 0.60 * (u - 0.5), 0.42 * (0.5 - v)
        return X, Y, 0.018 + 0.016 * np.sin(9 * X + a[0]) + 0.014 * np.sin(14 * Y + a[1] + 5 * X) + 0.10 * np.clip(np.abs(X) - 0.18, 0, 1) * (1 + np.sin(a[2] + 9 * Y))
    grid(g, F, 26, 20, BUMG, (x, y, w * k, h * k)), grid(g, F, 26, 20, BUMG, (x, y, w * k, h * k), flip=True)


def _chipsy(g):
    x, y, k, w, h = _H["tx"].r["чипсы"]
    def F(s):
        return lambda u, v: (0.18 * (u - 0.5) * (1 - 0.05 * np.sin(pi * v)), 0.26 * (0.5 - v), 0.030 + s * 0.026 * np.sin(pi * v) ** 0.5 * np.sin(pi * u) ** 0.5 + 0.003 * np.sin(23 * u + 9 * v) * s)
    grid(g, F(1), 20, 22, RIS, (x, y, w * k, h * k)), grid(g, F(-1), 20, 22, RIS, (x, y, w * k, h * k), flip=True)


def _moloko(g):
    tx = _H["tx"]
    a = 0.0475
    for s in range(4):
        M = R_("z", 90 * s)
        P = [(-a, -a, 0), (a, -a, 0), (a, -a, 0.195), (-a, -a, 0.195)]
        g.face([tuple((M @ np.array([*p, 1.0]))[:3]) for p in P], RIS, tx.full("молоко"))
    for s in (1, -1):
        g.face([(-a * s, -a * s, 0.195), (a * s, -a * s, 0.195), (a * s, 0, 0.235), (-a * s, 0, 0.235)], PLBE)
    g.box((0, 0, 0.247), (2 * a, 0.004, 0.026), PLBE)


def _shina(g):
    for z0 in (0.0,):
        g.lathe([(0.19, 0.03), (0.21, 0.004), (0.29, 0.0), (0.315, 0.03), (0.318, 0.10), (0.315, 0.17), (0.29, 0.20), (0.21, 0.196), (0.19, 0.17), (0.20, 0.10), (0.19, 0.03)], REZIN, None, 48, 40)
        for i in range(40):
            a = 2 * pi * i / 40
            rbox(g, (0.317, 0, 0.10), (0.012, 0.030, 0.17), 0.003, REZIN, R_("z", 360 * i / 40) @ R_("x", 0), n=1)


def _stul(g):
    rbox(g, (0, 0, 0.45), (0.42, 0.42, 0.035), 0.012, DEREV, n=2)
    for x in (-0.18, 0.18):
        for y in (-0.18, 0.18):
            if (x, y) != (0.18, -0.18):
                g.tube([(x, y, 0.45), (x * 1.08, y * 1.08, 0.0)], 0.018, DEREV, 10)
        g.tube([(x, 0.19, 0.45), (x, 0.24, 0.92)], 0.018, DEREV, 10)
    for z in (0.62, 0.75, 0.88):
        rbox(g, (0, 0.215 + (z - 0.62) * 0.11, z), (0.38, 0.018, 0.055), 0.006, DEREV, n=1)


def _vedro(g, m=PLKR):
    g.lathe([(0, 0.004), (0.095, 0.0), (0.10, 0.008), (0.135, 0.255), (0.142, 0.262), (0.142, 0.272), (0.131, 0.270), (0.096, 0.016), (0, 0.014)], m, None, 40, 50)
    g.tube([(0.137 * cos(a), 0.0 - 0.10 * sin(a), 0.262 + 0.08 * sin(a)) for a in np.linspace(0, pi, 14)], 0.0035, ZHEST, 8)


def _plbut(g):
    g.lathe([(0, 0.002), (0.030, 0.0), (0.041, 0.010), (0.043, 0.06), (0.039, 0.075), (0.043, 0.09), (0.043, 0.20), (0.036, 0.24), (0.015, 0.285), (0.0135, 0.300)], m2("c0e4f8", "7cb8d8", "2c5c80", "122c44", "ffffff", "5c98bc", hard=0, hiw=1.0, line=0.35, ref=0.2), T_(0, 0, 0.043) @ R_("y", 90) @ T_(0, 0, -0.15), 30, 50)
    g.lathe([(0.0150, 0.298), (0.0155, 0.316), (0.0140, 0.319), (0, 0.319)], PLSI, T_(0, 0, 0.043) @ R_("y", 90) @ T_(0, 0, -0.15), 20, 50), g.lathe([(0.0440, 0.10), (0.0440, 0.17)], PLSI, T_(0, 0, 0.043) @ R_("y", 90) @ T_(0, 0, -0.15), 30, 50)


def _doska(g):
    for i in range(3):
        rbox(g, (0, 0.115 * (i - 1), 0.06), (0.95, 0.095, 0.020), 0.004, DEREV, n=1)
    for x in (-0.38, 0, 0.38):
        rbox(g, (x, 0, 0.025), (0.09, 0.36, 0.05), 0.005, DEREV, n=1)


def _holod(g):
    """Старый холодильник: дверь приоткрыта, вмятина, наклейки."""
    rbox(g, (0, 0, 0.72), (0.58, 0.56, 1.42), 0.035, PLBE, n=3)
    M = T_(-0.28, -0.285, 0.0) @ R_("z", -24)
    rbox(g, (0.28, -0.025, 0.95), (0.56, 0.05, 0.94), 0.022, PLBE, M, n=3), rbox(g, (0.28, -0.025, 0.24), (0.56, 0.05, 0.42), 0.022, PLBE, M, n=3), g.tube([(0.50, -0.055, 0.80), (0.50, -0.085, 0.82), (0.50, -0.085, 1.08), (0.50, -0.055, 1.10)], 0.011, HROMS, 8, M)
    for x, z, m in ((0.15, 1.25, PLKR), (0.24, 1.18, PLSI), (0.12, 1.10, KOZHU)):
        rbox(g, (x, -0.053, z), (0.055, 0.004, 0.045), 0.002, m, M @ T_(0, 0, 0), n=1)
    for x, z in ((0.4, 0.1), (0.1, 0.15)):
        rbox(g, (x, -0.053, z), (0.10, 0.003, 0.05), 0.001, KORR, M, n=1)


KORR = m2("a8683c", "7c4424", "3c1c14", "1c0e0a", "ffd0a0", "64341c", hard=0, hiw=0.05, line=0.2)


def _telik(g):
    rbox(g, (0, 0, 0.24), (0.62, 0.42, 0.48), 0.04, DEREV, n=3), rbox(g, (-0.06, -0.205, 0.25), (0.44, 0.03, 0.38), 0.05, REZIN, n=4)
    grid(g, lambda u, v: (-0.06 + 0.38 * (u - 0.5), -0.222 - 0.022 * np.sin(pi * u) * np.sin(pi * v), 0.25 + 0.31 * (v - 0.5)), 14, 12, STEKZ2)
    for z in (0.36, 0.27):
        g.lathe([(0.026, 0), (0.024, 0.022), (0, 0.023)], ZHEST, T_(0.235, -0.21, z) @ R_("x", 90), 20, 50)
    for s_ in (-1, 1):
        g.tube([(0.0, 0.05, 0.48), (s_ * 0.22, 0.05, 0.86)], 0.004, HROMS, 6)


STEKZ2 = m2("5c6c84", "2c3850", "0c1424", "04060c", "ffffff", "3c4c68", hard=0, hiw=1.0, line=0.35, ref=0.35)


def _stir(g):
    rbox(g, (0, 0, 0.42), (0.60, 0.55, 0.84), 0.03, PLBE, n=3), rbox(g, (0, -0.278, 0.76), (0.56, 0.01, 0.10), 0.004, ZHEST, n=1)
    g.lathe([(0.19, 0), (0.195, 0.02), (0.165, 0.035), (0.150, 0.02), (0.145, -0.02), (0, -0.05)], ZHEST, T_(0, -0.275, 0.40) @ R_("x", 90), 44, 50), g.lathe([(0.143, 0.008), (0.08, 0.030), (0, 0.036)], STEKZ2, T_(0, -0.275, 0.40) @ R_("x", 90), 40, 60)
    for x in (0.10, 0.18):
        g.lathe([(0.026, 0), (0.024, 0.022), (0, 0.023)], REZIN, T_(x, -0.283, 0.76) @ R_("x", 90), 20, 50)


def _kreslo(g):
    M_ = m2("9c5c8c", "6c3464", "30142c", "180a18", "ffc8f0", "582c54", hard=0, hiw=0.1, line=0.4)
    rbox(g, (0, 0, 0.30), (0.62, 0.62, 0.24), 0.07, M_, n=5), rbox(g, (0, 0.27, 0.66), (0.62, 0.16, 0.66), 0.07, M_, n=5)
    for s_ in (-1, 1):
        rbox(g, (s_ * 0.34, 0, 0.42), (0.14, 0.62, 0.42), 0.06, M_, n=5), g.tube([(s_ * 0.24, -0.24, 0.18), (s_ * 0.26, -0.26, 0.0)], 0.022, DEREV, 10)
    g.tube([(0.10, -0.05, 0.42), (0.13, -0.06, 0.52), (0.20, -0.04, 0.50), (0.22, -0.07, 0.42)], 0.007, ZHEST, 8)


def _koleso(g):
    """Детский велосипед без колеса."""
    for x in (-0.30, 0.34):
        g.lathe([(0.200 + 0.014 * cos(b), 0.014 * sin(b)) for b in np.linspace(0, 2 * pi, 9)], REZIN, T_(x, 0, 0.215) @ R_("x", 90), 40, 50)
        for i in range(10):
            a = pi * i / 5
            g.tube([(x, 0, 0.215), (x + 0.19 * cos(a), 0, 0.215 + 0.19 * sin(a))], 0.0016, HROMS, 4)
        if x > 0:
            break
    for P in ([(-0.30, 0, 0.215), (-0.02, 0, 0.24), (0.24, 0, 0.55), (-0.10, 0, 0.52), (-0.02, 0, 0.24)], [(-0.30, 0, 0.215), (-0.10, 0, 0.52), (-0.13, 0, 0.62)], [(0.34, 0, 0.215), (0.22, 0, 0.66), (0.14, 0, 0.72)]):
        g.tube(P, 0.014, PLKR, 10)
    rbox(g, (-0.13, 0, 0.63), (0.20, 0.10, 0.045), 0.02, REZIN, n=3), g.tube([(0.14, -0.20, 0.72), (0.22, 0, 0.67), (0.14, 0.20, 0.72)], 0.010, HROMS, 8)


DEL = {"холодильник": _holod, "телик": _telik, "стиралка": _stir, "кресло": _kreslo, "велик": _koleso, "коробка": _korobka, "пицца": _picca, "бутылка": _butylka, "бутылкак": lambda g: _butylka(g, STEKK), "банка": _banka, "кожура": _kozhura, "газета": _gazeta, "чипсы": _chipsy, "молоко": _moloko, "шина": _shina, "стул": _stul, "ведро": _vedro, "ведрос": lambda g: _vedro(g, PLSI), "вода": _plbut, "поддон": _doska}


def vesh(nm):
    if ("в", nm) not in _H:
        atlas()
        g = Geo()
        DEL[nm](g)
        _H["в", nm] = g.done()
    return _H["в", nm]


# ------------------------------------------------------------ пресс
WP, HP = 1.08, 1.86


def plita_zh():
    """Плита: лист, две балки, рёбра, болты, скребок с зубьями, ролики, лампа в решётке. Лицо в y = 0, смотрит в −y."""
    if "плита" in _H:
        return _H["плита"]
    tx, g = atlas(), Geo()
    quad(g, (-WP, 0.0, 0.05), (1, 0, 0), (0, 0, 1), 2 * WP, HP, PLITM, tx.full("плита"))
    g.box((0, 0.10, 0.05 + HP / 2), (2 * WP, 0.18, HP), STALT)
    for z, h, d in ((HP + 0.00, 0.17, 0.15), (0.135, 0.15, 0.10)):
        rbox(g, (0, -d / 2 + 0.02, z), (2 * WP + 0.02, d, h), 0.014, ZHELTK, n=2)
        rbox(g, (0, -d + 0.012, z), (2 * WP, 0.016, h + 0.05), 0.006, STALN, n=1)
        for x in np.linspace(-0.98, 0.98, 11):
            g.lathe([(0.026, 0), (0.026, 0.006), (0.0, 0.006)], STALN, T_(x, -d + 0.004, z) @ R_("x", 90), 18, 50)
            g.lathe([(0.017, 0.005), (0.017, 0.018), (0.014, 0.021), (0, 0.021)], STALT, T_(x, -d + 0.004, z) @ R_("x", 90), 6, 30)
    for x in (-0.80, 0.80):  # рёбра-швеллеры по бокам от надписи
        rbox(g, (x, -0.030, 1.0), (0.10, 0.075, 1.60), 0.012, ZHELTK, n=2)
        g.tube([(x - 0.056, -0.004, 0.22), (x - 0.056, -0.004, 1.76)], 0.007, STALT, 8), g.tube([(x + 0.056, -0.004, 0.22), (x + 0.056, -0.004, 1.76)], 0.007, STALT, 8)
        for z in np.linspace(0.32, 1.70, 8):
            g.lathe([(0.018, 0), (0.018, 0.012), (0.014, 0.015), (0, 0.015)], STALN, T_(x, -0.066, z) @ R_("x", 90), 6, 30)
    for i in range(22):  # зубья скребка
        x = -1.03 + 2.06 * i / 21
        rbox(g, (x, -0.085, 0.030), (0.052, 0.050, 0.075), 0.006, STALN, n=1)
    for s in (-1, 1):  # гидроцилиндры
        x = s * 0.965
        g.lathe([(0.070, 0.0), (0.078, 0.010), (0.078, 0.60), (0.070, 0.615), (0.046, 0.625), (0.046, 0.66)], STALT, T_(x, -0.155, 1.12), 32, 50)
        g.lathe([(0.034, -0.86), (0.034, 0.02)], HROMS, T_(x, -0.155, 1.12), 28, 50)
        for z in (1.16, 1.68):
            g.lathe([(0.086, -0.022), (0.088, 0), (0.086, 0.022)], STALN, T_(x, -0.155, z), 32, 50)
        rbox(g, (x, -0.13, 0.23), (0.13, 0.12, 0.11), 0.018, ZHELTK, n=2), g.lathe([(0.030, -0.075), (0.030, 0.075), (0, 0.078)], HROMS, T_(x, -0.155, 0.24) @ R_("y", 90), 20, 50)
        g.tube([(x - s * 0.05, -0.20, 1.22), (x - s * 0.14, -0.23, 1.10), (x - s * 0.16, -0.20, 0.86), (x - s * 0.20, -0.09, 0.66), (x - s * 0.165, -0.05, 0.50)], 0.015, REZIN, 12)
        g.tube([(x - s * 0.05, -0.20, 1.62), (x - s * 0.16, -0.24, 1.66), (x - s * 0.20, -0.16, 1.86)], 0.013, REZIN, 12)
    # рабочая лампа в решётке на верхней балке
    for x in (-0.50, 0.50):
        g.lathe([(0.060, 0), (0.064, 0.03), (0.056, 0.05)], STALT, T_(x, -0.13, HP + 0.005) @ R_("x", 90), 28, 50)
        g.lathe([(0.050, 0.036), (0.040, 0.056), (0, 0.066)], LAMPR, T_(x, -0.13, HP + 0.005) @ R_("x", 90), 28, 60)
        for a in (0, 60, 120):
            g.tube([tuple((T_(x, -0.13, HP + 0.005) @ R_("x", 90) @ R_("z", a) @ np.array([0.058 * cos(b), 0, 0.045 + 0.030 * sin(b), 1.0]))[:3]) for b in np.linspace(0, pi, 9)], 0.0035, STALN, 6)
    # прилипло: пакет, обрывок ленты
    list_(g, "чипсы", 0.17, 0.245, RIS, T_(0.40, -0.012, 0.42) @ R_("x", 90) @ R_("z", 24), two=False)
    _H["плита"] = g.done()
    return _H["плита"]


LAMPR = lum("ffb060", 1.0)
W2_, H2_ = 1.12, 2.12


def kuzov_zh():
    """Нутро кузова: листы с заклёпками, рёбра, пол с жёлобом, балки сверху."""
    if "нутро" in _H:
        return _H["нутро"]
    tx, g = atlas(), Geo()
    for j in range(2):
        y = -0.8 + 3 * j
        g.face([(-W2_, y, 0.03), (-W2_, y + 3, 0.03), (-W2_, y + 3, 2.03), (-W2_, y, 2.03)], BORTM, tx.full("борт")), g.face([(W2_, y + 3, 0.03), (W2_, y, 0.03), (W2_, y, 2.03), (W2_, y + 3, 2.03)], BORTM, tx.full("борт"))
    g.box((0, 2.2, 0.015), (2 * W2_, 6.0, 0.03), STALT)
    for i in range(16):
        rbox(g, (0, -0.5 + 0.34 * i, 0.036), (2 * W2_, 0.05, 0.018), 0.006, STALN, n=1)
    g.box((0, -0.2, H2_ + 0.03), (2 * W2_, 1.0, 0.12), REZIN)
    for i in range(7):
        rbox(g, (0, 0.75 + 0.62 * i, H2_ + 0.02), (2 * W2_, 0.09, 0.10), 0.012, STALT, n=1)
    for i in range(8):
        for s in (-1, 1):
            rbox(g, (s * (W2_ - 0.04), 0.35 + 0.62 * i, 1.03), (0.09, 0.12, 2.02), 0.015, STALN, n=1)
            for z in (0.25, 0.75, 1.25, 1.75):
                g.lathe([(0.016, 0), (0.016, 0.010), (0, 0.012)], STALT, T_(s * (W2_ - 0.086), 0.35 + 0.62 * i, z) @ R_("y", -90 * s), 6, 30)
    for s in (-1, 1):  # направляющие плиты
        rbox(g, (s * (W2_ - 0.03), 2.2, 1.90), (0.08, 6.0, 0.07), 0.012, STALT, n=1)
    _H["нутро"] = g.done()
    return _H["нутро"]


# вещи между мешками: имя, x, y, z, повороты, размер
KUCHA20 = (("коробка", -0.42, 0.62, 0.20, (0, 24, 18), 0.80), ("пицца", 0.36, 0.52, 0.52, (14, -18, 30), 1.0), ("бутылка", -0.14, 0.40, 0.56, (0, 12, 40), 1.0), ("молоко", 0.18, 0.66, 0.46, (24, 60, 10), 1.0),
           ("банка", 0.10, 0.36, 0.52, (70, 0, 40), 1.0), ("кожура", 0.28, 0.42, 0.62, (0, 0, 30), 1.0), ("газета", -0.36, 0.40, 0.58, (12, -10, 60), 0.8), ("чипсы", 0.52, 0.38, 0.52, (30, -20, -30), 1.0), ("вода", -0.52, 0.36, 0.62, (0, 20, 70), 1.0), ("бутылкак", 0.44, 0.30, 0.44, (0, -10, -50), 1.0))


def _po(a):
    return R_("z", a[2]) @ R_("y", a[1]) @ R_("x", a[0])


def nutro(X, B, t, P, rassvet, meshki):
    """X — железо и вещи (свой атлас), B — мешки и небо. Плита в y = P давит всё, что перед ней."""
    X.add(kuzov_zh()).add(plita_zh(), T_(0, P, 0.0))
    B.add(rassvet)
    for i, (x, y, z, r, m) in enumerate(meshki):
        zad = 0.40 if abs(x) > 0.5 else 0.62
        lim, s = P - 0.13, 1.0
        if y + 0.95 * r > lim:
            y = lim - 0.95 * r
            if y - 0.95 * r < zad - 0.35:
                s = max(0.35, (lim - (zad - 0.35)) / (1.9 * r))
                y = lim - 0.95 * r * s
        B.add(Mu.bag(i, m), T_(x, y, z + 0.10 * (1 - s)) @ np.diag([1 + 0.18 * (1 - s), s, 1 + 0.25 * (1 - s), 1.0]) @ R_("z", 47 * i) @ S_(r))
    for i, (nm, x, y, z, a, k) in enumerate(KUCHA20):
        lim = P - 0.30
        d = max(0.0, y + 0.55 - lim) if P < 1.6 else 0.0
        X.add(vesh(nm), T_(x * (1 + 0.10 * d), y - 0.35 * d, z + 0.16 * d + 0.004 * sin(23 * t + i) * (P < 1.4)) @ _po(a) @ S_(k))


def rossyp(X, spis, U=None):
    """Разложить вещи: [(имя, x, y, z, (rx, ry, rz), размер)]."""
    for nm, x, y, z, a, k in spis:
        M = T_(x, y, z) @ _po(a) @ S_(k)
        X.add(vesh(nm), M if U is None else U @ M)
