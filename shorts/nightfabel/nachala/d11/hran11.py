"""Хранилище банка: круглая дверь со штурвалом и ригелями, внутри золотой свет, полки и тележка с пачками евро.
Единица — метр. Стена с дверью при y = YW; перед ней стол с договором (верх при z = DZ)."""
from forma import *
import veshi7 as W7, veshi5 as V5, pero11, p01, r01, desk
from stol11 import LAT, CHER, STAL
from t01 import PW, PH, SY, cm

DZ, YW, R0, ZC = 0.90, 3.20, 1.12, 1.42
ST1 = mat2("c4cce4", "7c86ac", "2c3258", "10142c", "ffffff", "8c98c8", hard=0, hiw=0.9, line=0.35, ref=0.16)
ST2 = mat2("8c96b8", "525c84", "1c2244", "0c1024", "f4f8ff", "6874a8", hard=0, hiw=0.8, line=0.35, ref=0.10)
ST3 = mat2("5c6690", "343c64", "121732", "080b1c", "c8d4ff", "4c5890", hard=0, hiw=0.6, line=0.35)
ZOL = mat2("ffd68c", "cc9040", "5c3620", "28140f", "fff8d8", "b87848", hard=0, hiw=1.0, line=0.35, ref=0.22)
STENA = mat2("6c7aa8", "3e4878", "161b3c", "0a0d20", "dce4ff", "5464a0", hard=0, hiw=0.5, line=0.35)
VNUT = mat2("ffd8a0", "c88c50", "5c342c", "28161c", "fff4d0", "b07850", hard=0, hiw=0.4, line=0.3)
SLIT = mat2("ffd45c", "e09c24", "7c4418", "301608", "fff8c8", "d08c40", hard=0, hiw=1.0, line=0.4, ref=0.20)
SVET, GRNL, REDL = lum("fff0c0", 1.0), lum("70ffa8", 1.0), lum("ff4c5c", 1.0)
STOLT = mat2("8c5036", "5c3024", "241014", "10080a", "ffd0a0", "704030", hard=0, hiw=0.8, line=0.35, ref=0.10)
KOZHZ = mat2("3c6458", "244438", "0c1c20", "060e12", "b8e0d0", "2c5450", hard=0, hiw=0.4, line=0.3)
STENT = mat2("ffffff", "a4aed4", "464f84", "161b40", "ffffff", "8490c8", hard=0, tex=1, hiw=0.6, line=0.45)
POLT = mat2("ffffff", "9aa2c8", "3c4274", "12163a", "ffffff", "7c86c0", hard=0, tex=1, hiw=0.5, line=0.3, ref=0.16)
KORB = lum("ffffff", 0.45, tex=1)
_K = {}
SM = 0.01 / CM  # старые вещи в метры


def stal_(c, sd=0):
    """Шлифованная плита 10 × 10: штрихи, потёртости, тёмный край."""
    c.drawRect(skia.Rect.MakeWH(10, 10), pt(sh=lin(0, 0, 10, 10, [("8a96bc", "7f8bb4", "939fc4")[sd], ("6c78a4", "667099", "7480aa")[sd]])))
    q = rnd(70 + sd)
    for _ in range(900):
        y, x, l = q.uniform(0, 10), q.uniform(-2, 10), q.uniform(0.6, 5)
        c.drawLine(x, y, x + l, y, pt("ffffff" if q.random() < 0.5 else "39436e", q.uniform(0.04, 0.16), q.uniform(0.01, 0.05)))
    for _ in range(6):
        x, y, a = q.uniform(1, 9), q.uniform(1, 9), q.uniform(0, pi)
        l = q.uniform(0.4, 1.6)
        c.drawLine(x, y, x + l * cos(a), y + l * sin(a), pt("e4ecff", 0.35, 0.03))
    c.drawRect(skia.Rect.MakeWH(10, 10), pt("1c2348", 0.55, 0.5, blur=0.5))


def plita(c):
    """Плитка пола 10 × 10: тёмный камень."""
    c.drawRect(skia.Rect.MakeWH(10, 10), pt("353c5e"))
    q = rnd(5)
    for i in range(14):
        P = [(q.uniform(-1, 10), q.uniform(-1, 11))]
        for _ in range(7):
            P.append((P[-1][0] + q.uniform(0.3, 1.6), P[-1][1] + q.normal(0.1, 0.5)))
        c.drawPath(kit.curve(P), pt("6c78ac" if i % 2 else "232846", q.uniform(0.2, 0.6), q.uniform(0.02, 0.08)))
    c.drawRect(skia.Rect.MakeWH(10, 10), pt("12162c", 1, 0.16))


def vyveska(c):
    """Световой короб «ХРАНИЛИЩЕ», 60 × 13."""
    c.drawRect(skia.Rect.MakeWH(60, 13), pt("141a3c"))
    c.drawPath(rr(0.7, 0.7, 58.6, 11.6, 1.0), pt("ffcf7c", 1, 0.28))
    lab(c, "ХРАНИЛИЩЕ", 30, 5.4, 5.6 * min(1, 50 / lwid("ХРАНИЛИЩЕ", 5.6, BLACK())), BLACK(), pt("ffe6b0"))
    lab(c, "БАНК «МЕГАПОЛИС»", 30, 10.4, 1.7, BOLD(), pt("ffcf7c"))


def dver():
    """Дверь: ноль — середина, наружная сторона в −y, толщина 0,34 в +y. Возвращает диск, штурвал и ригели."""
    g = Geo()
    M = R_("x", 90)  # ось лепки вдоль −y
    g.lathe([(0, 0.06), (0.30, 0.06), (0.34, 0.045), (0.62, 0.045), (0.66, 0.07), (0.74, 0.07), (0.78, 0.045), (0.92, 0.045), (0.96, 0.02), (1.10, 0.02), (1.14, 0.0), (1.14, -0.05), (1.06, -0.07), (1.06, -0.15), (1.00, -0.17), (1.00, -0.25), (0.94, -0.27), (0.94, -0.34), (0, -0.34)], ST1, M, 96, 40)
    g.lathe([(0.655, 0.071), (0.70, 0.080), (0.745, 0.071)], ZOL, M, 96)
    for i in range(24):  # болты по кругу
        a = 2 * pi * i / 24
        g.lathe([(0.030, 0), (0.030, 0.014), (0.022, 0.024), (0, 0.026)], ST2, M @ T_(1.03 * cos(a), 1.03 * sin(a), 0.018), 16)
    for i in range(12):  # накладки
        a = 2 * pi * (i + 0.5) / 12
        rbox(g, (0.85, 0, 0.055), (0.12, 0.17, 0.030), 0.010, ST2, M @ R_("z", math.degrees(a)), n=2)
        for e in (-1, 1):
            g.lathe([(0.012, 0), (0.012, 0.006), (0, 0.010)], ZOL, M @ R_("z", math.degrees(a)) @ T_(0.85, 0.055 * e, 0.069), 10)
    # механизм с тыла: рёбра
    for i in range(12):
        a = 2 * pi * i / 12
        rbox(g, (0.55, 0, -0.355), (0.60, 0.055, 0.03), 0.01, ZOL, M @ R_("z", math.degrees(a)), n=1)
    g.lathe([(0.22, -0.34), (0.22, -0.40), (0.14, -0.42), (0, -0.42)], ZOL, M, 40)
    h = Geo()  # штурвал
    h.lathe([(0, 0.20), (0.07, 0.195), (0.10, 0.17), (0.10, 0.05)], ZOL, M, 40)
    a = np.linspace(0, 2 * pi, 73)
    h.tube([(0.40 * cos(b), -0.155, 0.40 * sin(b)) for b in a], 0.026, ZOL, 14)
    for i in range(5):
        b = 2 * pi * i / 5 + pi / 2
        c, s = cos(b), sin(b)
        h.tube([(0.07 * c, -0.135, 0.07 * s), (0.40 * c, -0.155, 0.40 * s), (0.56 * c, -0.165, 0.56 * s)], 0.019, ZOL, 12)
        h.lathe([(0, 0), (0.030, 0.008), (0.036, 0.05), (0.030, 0.10), (0, 0.115)], CHER, T_(0.545 * c, -0.165, 0.545 * s) @ R_("y", 90 - math.degrees(b)), 18)
    r = Geo()  # ригель вдоль +x
    r.lathe([(0.055, 0), (0.055, 0.20), (0.045, 0.225), (0, 0.23)], ZOL, R_("y", 90), 24)
    r.lathe([(0.070, 0.0), (0.070, 0.03)], ST2, R_("y", 90), 24)
    return g.done(), h.done(), r.done()


def stena(tx):
    g = Geo()
    n = 96
    a = np.arange(n + 1) / n * 2 * pi
    # стена с круглым проёмом
    K = lambda b: max(abs(cos(b)), abs(sin(b)))
    for i in range(n):
        for (r0, r1) in ((R0 + 0.16, 9.0),):
            P = [(r * cos(b), YW, ZC + r * sin(b)) for r, b in ((r0, a[i]), (r0, a[i + 1]), (r1, a[i + 1]), (r1, a[i]))]
            g.face(P, STENA)
    M = T_(0, YW, ZC) @ R_("x", 90)
    g.lathe([(R0 + 0.22, -0.02), (R0 + 0.22, 0.05), (R0 + 0.18, 0.09), (R0 + 0.10, 0.09), (R0 + 0.06, 0.06), (R0 + 0.02, 0.05), (R0 + 0.02, -0.06), (R0 - 0.06, -0.08), (R0 - 0.06, -0.16), (R0 - 0.12, -0.18), (R0 - 0.12, -0.42)], ST1, M, 96, 40)
    g.lathe([(R0 + 0.135, 0.091), (R0 + 0.150, 0.098), (R0 + 0.165, 0.091)], ZOL, M, 96)
    for i in range(32):
        b = 2 * pi * i / 32
        g.lathe([(0.020, 0), (0.020, 0.010), (0, 0.018)], ST2, M @ T_((R0 + 0.195) * cos(b), (R0 + 0.195) * sin(b), 0.055), 12)
    # плиты стены с заклёпками
    d = 0.66
    for i in range(-5, 6):
        for j in range(-1, 6):
            x, z = i * d, ZC + (j - 1) * d
            if math.hypot(max(0, abs(x) - d / 2), max(0, abs(z - ZC) - d / 2)) < R0 + 0.21 or z < 0.2:
                continue
            Q = T_(x, YW - 0.012, z) @ R_("x", 90)
            rbox(g, (0, 0, 0), (d - 0.03, d - 0.03, 0.036), 0.012, STENT, Q, n=2, uv=rect(tx, f"сталь{(i * 3 + j) % 3}"))
            for ex in (-1, 1):
                for ey in (-1, 1):
                    g.lathe([(0.017, 0), (0.012, 0.009), (0, 0.013)], ST2, Q @ T_(ex * 0.26, ey * 0.26, 0.018), 12)
    # короб с надписью и лампа над дверью
    rbox(g, (0, YW - 0.09, ZC + R0 + 0.52), (1.62, 0.14, 0.38), 0.03, ST3, n=2)
    g.face([(-0.77, YW - 0.162, ZC + R0 + 0.355), (0.77, YW - 0.162, ZC + R0 + 0.355), (0.77, YW - 0.162, ZC + R0 + 0.685), (-0.77, YW - 0.162, ZC + R0 + 0.685)], KORB, tx.full("вывеска"))
    for a in g.U:
        a[(a[:, 0] < 0)] = -1
    # петли справа
    for z in (ZC - 0.55, ZC + 0.55):
        g.lathe([(0.075, -0.20), (0.075, 0.20)], ST1, T_(R0 + 0.30, YW - 0.16, z), 24), g.lathe([(0.085, -0.03), (0.085, 0.03)], ZOL, T_(R0 + 0.30, YW - 0.16, z), 24)
        rbox(g, (R0 + 0.30, YW - 0.06, z), (0.30, 0.10, 0.30), 0.02, ST2, n=2)
    # внутри: пол, задняя стена, бока, лампы
    y1 = YW + 3.0
    quad(g, (-1.6, YW, 0.24), (1, 0, 0), (0, 1, 0), 3.2, 3.0, VNUT), quad(g, (-1.6, y1, 0.2), (1, 0, 0), (0, 0, 1), 3.2, 2.7, VNUT)
    quad(g, (1.6, YW, 0.2), (0, 1, 0), (0, 0, 1), 3.0, 2.7, VNUT, flip=True) if False else quad(g, (1.6, y1, 0.2), (0, -1, 0), (0, 0, 1), 3.0, 2.7, VNUT)
    quad(g, (-1.6, YW, 0.2), (0, 1, 0), (0, 0, 1), 3.0, 2.7, VNUT), quad(g, (-1.6, y1, 2.75), (1, 0, 0), (0, -1, 0), 3.2, 3.0, VNUT)
    for x in (-0.9, 0, 0.9):
        g.box((x, YW + 1.5, 2.72), (0.12, 2.4, 0.03), SVET)
    # пол зала: тёмные плиты
    for i in range(-5, 5):
        for j in range(-4, 4):
            g.face([(i * 0.9, YW - 0.9 * (j + 5), 0.004), ((i + 1) * 0.9, YW - 0.9 * (j + 5), 0.004), ((i + 1) * 0.9, YW - 0.9 * (j + 4), 0.004), (i * 0.9, YW - 0.9 * (j + 4), 0.004)], POLT, tx.full("плита"))
    return g.done()


def dengi(tx):
    """Полки и тележка с пачками, слитки."""
    g = Geo()
    X = []
    w = [W7.wad(tx, h, s, True) for h, s in ((0.62, 1), (0.62, 2), (0.62, 3))]
    L, B, H = W7.EW / 100, W7.EH / 100, 0.62 / CM / 100
    q = rnd(6)
    y1 = YW + 2.5
    KZ = 3.6  # кирпич из пачек
    for j in range(5):  # задние полки
        z = 0.34 + 0.46 * j
        g.box((0, y1, z - 0.02), (3.0, 0.40, 0.03), ST1)
        for i in range(17):
            n = int(q.integers(3, 7)) if q.random() > 0.06 else 1
            for k in range(0, n):
                X.append((w[(i + k) % 3], T_(-1.42 + i * 0.178 + q.normal(0, 0.003), y1 - 0.08 + q.normal(0, 0.006), z + k * H * KZ * 0.8) @ S_(SM, SM, SM * KZ * 0.8)))
    for sx in (-1, 1):
        g.box((sx * 1.5, y1, 1.4), (0.04, 0.42, 2.4), ST1)
    c = np.array([0.0, YW + 1.05])  # поддон с горой денег
    rbox(g, (c[0], c[1], 0.36), (1.62, 1.00, 0.08), 0.02, ST1, n=2)
    for lv in range(11):
        nx, ny = 9 - lv * 7 // 10, 10 - lv * 8 // 10
        for i in range(nx):
            for k in range(ny):
                if 0 < i < nx - 1 and 0 < k < ny - 1 and lv < 9:
                    continue
                if lv > 6 and q.random() < 0.18:
                    continue
                X.append((w[(i + k + lv) % 3], T_(c[0] + (i - (nx - 1) / 2) * (L + 0.008) + q.normal(0, 0.004), c[1] + (k - (ny - 1) / 2) * (B + 0.008) + q.normal(0, 0.004), 0.40 + lv * H * KZ) @ R_("z", q.normal(0, 2.0)) @ S_(SM, SM, SM * KZ)))
    for s, x0 in ((-1, -0.98), (1, 0.98)):  # слитки
        for lv in range(5):
            for i in range(5 - lv):
                for k in range(3):
                    M = T_(x0 + (i - (4 - lv) / 2) * 0.090, YW + 0.62 + k * 0.215, 0.40 + lv * 0.047)
                    a, b, h, e = 0.080, 0.200, 0.045, 0.011
                    P = [(-a / 2, -b / 2, 0), (a / 2, -b / 2, 0), (a / 2, b / 2, 0), (-a / 2, b / 2, 0)]
                    Q = [(-a / 2 + e, -b / 2 + e, h), (a / 2 - e, -b / 2 + e, h), (a / 2 - e, b / 2 - e, h), (-a / 2 + e, b / 2 - e, h)]
                    g.face(Q, SLIT, None, M)
                    for m in range(4):
                        g.face([P[m], P[(m + 1) % 4], Q[(m + 1) % 4], Q[m]], SLIT, None, M)
    return g.done(), X


def init():
    if "pl" in _K:
        return _K
    D = _K
    tx = Tex(4096, 8192)
    kv, kk = dict(W7._V), dict(V5._K)
    W7._V.clear()
    W7.money(tx)
    tx.add("page", PW, PH, p01.page, 130)
    x0, y0, w0, h0 = 6.6, SY - 2.9, 11.2, 4.2
    tx.add("near", w0, h0, lambda c: (c.translate(-x0, -y0), p01.page(c)), 330)
    tx.add("перо", pero11.NW, pero11.NH, pero11.peroart, 420)
    for i in range(3):
        tx.add(f"сталь{i}", 10, 10, lambda c, i=i: stal_(c, i), 40)
    tx.add("плита", 10, 10, plita, 40), tx.add("вывеска", 60, 13, vyveska, 16)
    D["дверь"], D["штурвал"], D["ригель"] = dver()
    D["стена"] = stena(tx)
    g, X = dengi(tx)
    D["внутри"], D["пачки"] = g, skleit(X)
    W7._V.clear(), W7._V.update(kv)
    w, h = PW * CM, PH * CM
    x, y, k, _, _ = tx.r["page"]
    D["page"] = r01.sheetgrid(p01.PAPR, w, h, 0.02, (x, PW * k, y, PH * k), nx=8)
    x, y, k, _, _ = tx.r["near"]
    D["near"] = r01.moved(r01.sheetgrid(p01.PAPR, w0 * CM, h0 * CM, 0.0215, (x, w0 * k, y, h0 * k), ny=24, nx=4), T_(*cm(x0 + w0 / 2, y0 + h0 / 2), 0))
    x, y = cm(8.0, SY - 0.10)
    P = desk.smooth([(a * 1.12 * CM + x + 0.16 * b * CM, b * 1.12 * CM + y) for a, b in p01.SIG], 16)
    d = np.gradient(P, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    W_ = 0.0046 + 0.0088 * np.clip(-d[:, 1] * 1.1 + 0.05, 0, 1) ** 0.8
    W_ = np.convolve(np.pad(W_, 7, "edge"), np.ones(15) / 15, "valid")
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    D["ink"] = P, W_
    D["at"] = lambda k: np.array([np.interp(k * s[-1], s, P[:, 0]), np.interp(k * s[-1], s, P[:, 1])])
    D["pen"] = r01.moved(pero11.pero(tx), S_(CM * p01.PENK))
    g = Geo()  # стол с кожаной вставкой
    rbox(g, (0, -0.05, DZ - 0.03), (1.9, 0.92, 0.06), 0.015, STOLT, n=3)
    rbox(g, (0, -0.05, DZ - 0.002), (0.86, 0.64, 0.006), 0.002, KOZHZ, n=2)
    for e, w in ((0.012, 0.004),):
        for a, b, c, d_ in ((-0.43 + e, 0.43 - e, -0.37 + e, -0.37 + e), (-0.43 + e, 0.43 - e, 0.27 - e, 0.27 - e), (-0.43 + e, -0.43 + e, -0.37 + e, 0.27 - e), (0.43 - e, 0.43 - e, -0.37 + e, 0.27 - e)):
            g.box(((a + b) / 2, (c + d_) / 2, DZ + 0.0014), (abs(b - a) + w, abs(d_ - c) + w, 0.0006), LAT)
    g.box((0, -0.05, DZ - 0.10), (1.8, 0.84, 0.09), STOLT)
    stack(g, 0.21, 0.297, DZ + 0.0012, 9, p01.PAPB, T_(0, 0, 0), seed=4, t=0.0004, jit=0.0012, group=3)
    D["стол"] = g.done()
    gt = np.full((64, 64, 3), 26, "u1")
    sk = grad([(0, "0a0c20"), (1, "181a38")])
    p = Place(tx.done(), gt, (-16.0, 16.0, 2.0), sk, (180.0, 90.0, 0.02), L=(-0.46, -0.62, 0.64), fog=(26, 24, 58, 30.0, 90.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-10.0, 10.0, 256 / 20.0, 1.0), wet=0.0, hgt=2.6, dark=0.40)
    p.tn = np.array([0.80, 0.78, 0.90, 1.0, 0.5])
    p.EV = p01.stolenv()
    D["pl"] = p
    return D


def dveri(X, ug, shturval, rig):
    """Дверь на петле: ug — на сколько градусов открыта к нам, shturval — поворот, rig — 1 ригели наружу, 0 спрятаны."""
    D = init()
    P = np.array([R0 + 0.30, YW - 0.16, ZC])
    M = T_(*P) @ R_("z", ug) @ T_(*(np.array([0, YW, ZC]) - P))
    X.add(D["дверь"], M).add(D["штурвал"], M @ R_("y", shturval))
    for i in range(10):
        a = 36 * i + 18
        X.add(D["ригель"], M @ T_(0, 0.21, 0) @ R_("y", a) @ T_(0.80 + 0.16 * rig, 0, 0))


def list_(X, k, w0=None):
    """Договор на столе, подпись написана на долю k."""
    D = init()
    Q = T_(0, 0, DZ + 0.0042) @ S_(SM)
    X.add(D["page"], Q).add(D["near"], Q)
    P_, W_ = D["ink"]
    if k > 0.004:
        X.add(ribbon(P_, W_ * 1.16, k, p01.INKE, 0.0222), Q).add(ribbon(P_, W_ * 0.80, k, p01.INK, 0.0232), Q)
        if w0 is not None and k - w0 > 0.003:
            X.add(ribbon(P_, W_, k, p01.INKW, 0.0242, w0), Q)
    return Q
