"""Стол: договор, подпись, печать «УВОЛЕН», календарь недель, кредитный отдел."""
from lib import *

# ------------------------------------------------------------ краски
PAPER = mat2("fffaf0", "f6ecd8", "a596b8", "4d3a5c", "ffffff", "ffc8a0", tex=1, hiw=0.5)
SHEETS = mat2("f4ead6", "e2d6c4", "8d82a8", "4d3a5c", "ffffff", "ffc8a0")
INKR = lum("16245e")
STAMPR = lum("d8242f", tex=1, cut=1)
CUPM = mat2("ffffff", "eef0f6", "8f9cc4", "2c3760", "ffffff", "cfe0ff", hard=0, hiw=0.4)
COFFEE = mat2("6a3a26", "4e281c", "2a1418", "180a10", "c98a5a", "6a3a26", hard=0)
CALC = mat2("4b5578", "323b5c", "171c36", "0a0d20", "b9c8f0", "4a5fa0")
KEYM = mat2("e6ebf8", "c4cde6", "6e7ba6", "2a3358", "ffffff", "9fb4e4")
LCD = mat2("c9e8b0", "a5cf94", "5a8a78", "1c3a3a", "ffffff", "c9e8b0", tex=1)
FOLD = mat2("ff7a55", "e0483f", "861f3c", "460f25", "ffc8a0", "ff7a5a")
FOLD2 = mat2("4fc3b8", "2b978f", "135260", "0b2f3c", "c4fff2", "3fb0c0")
COALS = mat2("5a6180", "3b4160", "1a1e36", "0a0d1e", "aab4d6", "4d5b88", hard=0, hiw=0.35)
CHROME = mat2("eef4ff", "b7c6e2", "55689c", "1b2648", "ffffff", "8fb0ea", hard=0)

BLUE, BLUE2, LINE = "1f3f8f", "2a4fa8", "cfe0ff"


def plan(c, w, h, fine=1.0):
    """Чертёж посёлка: три участка с номерами. w×h своих единиц."""
    c.drawRect(skia.Rect.MakeWH(w, h), pt(BLUE))
    n = 26
    for i in range(n + 1):
        x = i * w / n
        c.drawLine(x, 0, x, h, pt("5f86d8", 0.40 if i % 2 else 0.62, w * 0.0011))
    m = int(round(n * h / w))
    for i in range(m + 1):
        y = i * h / m
        c.drawLine(0, y, w, y, pt("5f86d8", 0.40 if i % 2 else 0.62, w * 0.0011))


SIG = [(0.00, 0.10), (0.16, 0.55), (0.46, 1.42), (0.62, 1.70), (0.70, 1.45), (0.78, 0.70), (0.92, 0.05), (0.98, -0.12), (0.78, 0.30), (0.40, 0.62), (0.18, 0.60), (0.34, 0.46), (0.95, 0.50), (1.22, 0.74), (1.24, 0.30), (1.28, 0.08), (1.38, 0.36), (1.54, 0.42), (1.60, 0.72), (1.62, 0.14), (1.78, 0.18), (1.96, 0.62), (2.10, 0.66), (2.02, 0.20), (2.14, 0.10), (2.20, -0.45), (2.02, -0.62), (2.02, -0.30), (2.34, 0.16), (2.46, 0.56), (2.50, -0.10), (2.52, 0.40), (2.70, 0.62), (2.78, 0.34), (2.66, 0.10), (2.90, 0.16), (3.02, 0.44), (3.12, 0.16), (3.30, 0.42), (3.40, 0.14), (3.62, 0.36), (3.95, 0.30), (4.50, 0.62), (4.62, 0.78), (4.20, 0.60), (2.60, -0.10), (1.00, -0.50), (0.60, -0.62), (1.30, -0.58), (3.20, -0.34), (4.70, -0.12)]


def smooth(P, n=10):
    """Гладкая линия через точки."""
    P = np.array(P, "f8")
    Q = np.concatenate([[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]])
    out_ = []
    for i in range(len(P) - 1):
        a, b, c, d = Q[i : i + 4]
        for t in np.arange(n) / n:
            out_.append(0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t**3))
    return np.array(out_ + [P[-1]])


class Ink:
    """След пера на листе: лента вдоль линии, видна до доли k."""

    def __init__(s, P, w, m, z=0.0, k=1.0):
        s.P = smooth(P, 12) * k
        d = np.linalg.norm(np.diff(s.P, axis=0), axis=1)
        s.s = np.r_[0, np.cumsum(d)]
        t = np.gradient(s.P, axis=0)
        t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-9)
        nn = np.stack([-t[:, 1], t[:, 0]], 1)
        v = np.r_[d[:1], d]
        ww = w * (0.62 + 0.55 * np.clip(np.abs(t[:, 1]) * (t[:, 1] < 0), 0, 1)) * np.minimum(1, np.minimum(s.s / 0.12 + 0.3, (s.s[-1] - s.s) / 0.5 + 0.12))
        ww = np.convolve(np.pad(ww, 4, "edge"), np.ones(9) / 9, "valid")
        s.L, s.R_, s.z, s.m = s.P + nn * ww[:, None], s.P - nn * ww[:, None], z, m

    def at(s, k):
        a = k * s.s[-1]
        return np.array([np.interp(a, s.s, s.P[:, 0]), np.interp(a, s.s, s.P[:, 1])])

    def geo(s, k):
        a = k * s.s[-1]
        n = int(np.searchsorted(s.s, a))
        if n < 2:
            return None
        L, R = s.L[:n], s.R_[:n]
        V = np.concatenate([np.c_[L, np.full(n, s.z)], np.c_[R, np.full(n, s.z)]])
        i = np.arange(n - 1)
        T = np.concatenate([np.stack([i, i + 1, i + n], 1), np.stack([i + 1, i + n + 1, i + n], 1)])
        return dict(V=V, N=np.tile([0, 0, 1.0], (2 * n, 1)), U=np.full((2 * n, 2), -1.0), T=T, G=np.full(len(T), s.m), O=np.ones(len(T)))


# ------------------------------------------------------------ договор
PW, PH = 21.0, 29.7  # лист в сантиметрах; единица сцены — 3 см
U3 = 1 / 3.0


def contract(c):
    """Лист договора, сантиметры, начало слева сверху."""
    ink, red = "2a2f55", "c62834"
    f, fb, fs = kit.SERIF(), kit.SERIF(True), kit.SANS(True)
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt(sh=lin(0, 0, PW, PH, ["fffaf0", "f4e8d2"])))
    c.drawRect(skia.Rect.MakeXYWH(0.9, 0.9, PW - 1.8, PH - 1.8), pt("b7a98f", 0.55, 0.05))
    c.drawPath(poly([(1.7, 2.3), (2.5, 1.5), (3.3, 2.3), (2.5, 3.1)]), pt("24428c"))
    c.drawPath(poly([(2.15, 2.3), (2.5, 1.95), (2.85, 2.3), (2.5, 2.65)]), pt("fffaf0"))
    lab(c, "БАНК «МЕГАПОЛИС»", 3.75, 2.3, 0.56, fs, pt("24428c"), 0)
    lab(c, "КРЕДИТНЫЙ ДОГОВОР", PW / 2, 4.35, 1.08, fb, pt(ink))
    lab(c, "№ 24/12  ·  Москва, 2012 год", PW / 2, 5.85, 0.46, f, pt(ink, 0.8))
    x, y, w, h = PLAN
    with at(c, x, y):
        plan(c, w, h)
        for i, (a, b) in enumerate(((0.9, 5.2), (6.2, 11.0), (12.0, 16.3))):
            r = skia.Rect.MakeLTRB(a, 1.6, b, 8.0)
            c.drawRect(r, pt("0f2560", 0.45))
            c.drawRect(r, pt("ffffff", 1, 0.11))
            c.drawCircle((a + b) / 2, 4.8, 1.25, pt("ffffff", 1, 0.11))
            lab(c, str(i + 1), (a + b) / 2, 4.8, 1.15, BOLD(), pt("ffffff"))
        lab(c, "ПОСЁЛОК · ТРИ УЧАСТКА", w / 2, 0.82, 0.46, fs, pt("cfe0ff"), gap=0.06)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), pt("16245e", 1, 0.12))
    L = ["1. Банк даёт кредит на загородный посёлок.", "2. Сумма кредита:", "3. Начальник отдела проверил документы", "    и отвечает за решение своей подписью."]
    for i, s_ in enumerate(L):
        lab(c, s_, 1.9, 17.55 + i * 1.12, 0.54, f, pt(ink), 0)
    lab(c, "24 000 000 €", 9.2, 17.55 + 1.12, 0.70, kit.SANS(True), pt(ink), 0)
    c.drawRect(skia.Rect.MakeXYWH(9.1, 19.22, 6.1, 0.10), pt(red))
    lab(c, "Начальник", 1.9, 23.7, 0.54, f, pt(ink), 0)
    lab(c, "кредитного отдела", 1.9, 24.75, 0.54, f, pt(ink), 0)
    c.drawLine(8.9, 25.1, 19.3, 25.1, pt(ink, 1, 0.07))
    lab(c, "подпись", 14.1, 25.75, 0.36, f, pt(ink, 0.75))
    c.drawPath(poly([(8.05, 24.72), (8.65, 25.02), (8.05, 25.32)]), pt(red))
    lab(c, "М. П.", 2.6, 27.3, 0.5, f, pt(ink, 0.7))


PLAN = (1.9, 6.9, 17.2, 9.4)  # чертёж на листе: слева, сверху, ширина, высота


def stampart(c):
    """Оттиск «УВОЛЕН», 9.6 на 3.2 см. Прозрачное вырезано."""
    r = "d8242f"
    c.drawPath(rr(0.16, 0.16, 9.28, 2.88, 0.42), pt(r, 1, 0.26))
    c.drawPath(rr(0.52, 0.52, 8.56, 2.16, 0.22), pt(r, 1, 0.09))
    lab(c, "УВОЛЕН", 4.8, 1.60, 1.34, RUSSO(), pt(r))
    q = rnd(5)
    p = pt("000000", 1, mode="Clear")
    for _ in range(90):  # непропечатанные места
        x, y, s_ = q.uniform(0, 9.6), q.uniform(0, 3.2), q.uniform(0.02, 0.075)
        c.drawPath(ell(x, y, s_ * q.uniform(1, 2.4), s_), p)


def wood(n=3000, k=100.0):
    """Столешница: тёмно-синяя кожа с прошитым краем, тёплые блики от окна."""
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, k)
    w = n / k
    c.drawRect(skia.Rect.MakeWH(w, w), pt(sh=lin(0, 0, w, w, ["2c4688", "22366e", "1a2a58"])))
    q = rnd(17)
    for i in range(9):  # доски
        x = i * w / 8
        c.drawRect(skia.Rect.MakeXYWH(x, 0, w / 8 - 0.05, w), pt("3a5aa6" if i % 2 else "1a2c5e", 0.22))
        c.drawLine(x, 0, x, w, pt("0f1a3e", 0.9, 0.05))
        c.drawLine(x + 0.05, 0, x + 0.05, w, pt("6f92d8", 0.35, 0.025))
        for _ in range(9):
            y, L = q.uniform(0, w), q.uniform(2, 8)
            u = x + q.uniform(0.3, w / 8 - 0.3)
            c.drawPath(kit.curve([(u, y), (u + q.uniform(-0.15, 0.15), y + L / 2), (u, y + L)]), pt("6f92d8" if q.random() < 0.4 else "101c44", 0.35, q.uniform(0.02, 0.06)))
    for x0, d in ((3.0, 2.2), (6.2, 0.7), (18.0, 3.0), (22.4, 0.9)):  # свет из окна косыми полосами
        c.drawPath(poly([(x0, w), (x0 + d, w), (x0 + d + 9, 0), (x0 + 9, 0)]), pt("8fb4ff", 0.09))
    s.flushAndSubmit()
    return a[..., :3].copy()


def plainsky(a="0a1130", b="16245a", cc=None):
    s_ = np.zeros((360, 1440, 3), "u1")
    f = lambda h: np.array([int(h[i : i + 2], 16) for i in (0, 2, 4)], "f4")
    k = np.linspace(0, 1, 360)[:, None, None]
    s_[:] = f(a) * (1 - k) + f(b) * k
    return s_, (180.0, 90.0, 4.0)


def cup():
    g = Geo()
    g.lathe([(0, 0.02), (1.05, 0.02), (1.62, 0.16), (1.72, 0.24), (1.62, 0.24), (0.9, 0.12), (0, 0.10)], CUPM, None, 48)
    g.lathe([(0.55, 0.12), (0.62, 0.20), (0.95, 0.80), (1.06, 1.45), (1.06, 1.52), (0.98, 1.52), (0.96, 1.30)], CUPM, None, 48, 50)
    g.lathe([(0.965, 1.30), (0, 1.30)], COFFEE, None, 48)
    a = np.linspace(-1.25, 1.25, 18)
    g.tube(np.stack([1.02 + 0.62 * np.cos(a), 0 * a, 0.86 + 0.46 * np.sin(a)], 1), 0.115, CUPM, 10)
    g.tube([(-1.35, -0.5, 0.30), (-0.2, -1.28, 0.32), (0.55, -1.42, 0.32)], 0.05, CHROME, 8)
    return g.done()


def calc():
    g = Geo()
    g.box((0, 0, 0.20), (2.7, 4.3, 0.36), CALC, ch=0.10)
    g.box((0, 1.45, 0.40), (2.2, 0.80, 0.08), LCD, ch=0.03)
    for i in range(4):
        for j in range(4):
            g.box((-0.82 + i * 0.55, 0.62 - j * 0.62, 0.44), (0.42, 0.44, 0.14), FOLD if (i, j) == (3, 3) else KEYM if i < 3 else FOLD2, ch=0.04)
    return g.done()


def build(tx):
    """Рисунки стола."""
    tx.add("contract", PW, PH, contract, 82)
    tx.add("stamp", 9.6, 3.2, stampart, 90)


def props(tx):
    """Неподвижное на столе."""
    g = Geo()
    # пачка листов и договор сверху
    for i, (a, dx, dy) in enumerate(((3.2, 0.10, -0.08), (-2.0, -0.12, 0.05))):
        g.box((dx, dy, 0.03 + i * 0.03), (PW * U3, PH * U3, 0.03), SHEETS, R_("z", a))
    w, h = PW * U3, PH * U3
    g.box((0, 0, 0.095), (w, h, 0.03), SHEETS)
    g.face([(-w / 2, -h / 2, 0.113), (w / 2, -h / 2, 0.113), (w / 2, h / 2, 0.113), (-w / 2, h / 2, 0.113)], PAPER, tx.full("contract"))
    d = g.done()
    return d


PZ = 0.118  # верх листа
cm = lambda x, y: ((x - PW / 2) * U3, (PH / 2 - y) * U3)  # точка листа в сцене


# ------------------------------------------------------------ сцена 1: подпись
_D = {}


def init():
    if _D:
        return _D
    tx = Tex(4096, 4096)
    build(tx)
    gt = wood()
    sk, skp = plainsky("0a1130", "1a2c68")
    _D["pl"] = Place(tx.done(), gt, (-15.0, 15.0, 100.0), sk, skp, fog=(30, 48, 104, 16.0, 30.0, 1, 1), hgt=8.0)
    _D["paper"] = props(tx)
    _D["cup"], _D["calc"] = cup(), calc()
    x, y = cm(9.6, 24.7)
    _D["ink"] = Ink([(a * 0.70 + x, b * 0.62 + y) for a, b in SIG], 0.040, INKR, PZ + 0.004)
    g = Geo()
    w, h = 9.6 * U3, 3.2 * U3
    g.face([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], STAMPR, tx.full("stamp"))
    _D["print"] = g.done()
    _D["pen"], _D["fist"] = handgeo("pen", "pen"), handgeo("fist", "stamp")
    _D["PF"], _D["SF"] = pen_frame(), stamp_frame()
    return _D


STAMP_AT = (*cm(5.3, 22.0), 9.0)  # место оттиска и поворот


def sign(t, hit=0.33, s0=-0.55, s1=1.62, cam=None):
    """Рука подписывает, рядом бьёт печать. hit — удар, s0..s1 — когда идёт перо."""
    d = init()
    X = Heap()
    X.add(d["paper"])
    X.add(d["cup"], T_(-5.2, 3.2, 0) @ R_("z", 200))
    X.add(d["calc"], T_(5.9, 3.0, 0) @ R_("z", -14))
    k = key1(t, [(s0, 0.0), (0.35, 0.40), (1.05, 0.62), (s1, 1.0)])
    g = d["ink"].geo(k)
    if g:
        X.add(g)
    p = d["ink"].at(k)
    up = io_(t, s1 + 0.05, s1 + 0.55)
    q = in_(t, s1 + 0.05, s1 + 0.75, 2)
    wob = 1 - io_(t, s1 - 0.1, s1 + 0.1)
    H_ = T_(p[0] + 7.5 * q, p[1] - 4.0 * q, PZ + 0.02 + 0.9 * up + 2.5 * q) @ R_("z", 56 + 2.5 * sin(t * 9) * wob) @ S_(33.5) @ d["PF"]
    X.add(d["pen"], H_)
    # печать
    x, y, a = STAMP_AT
    n = t - hit
    if n < 0:
        z = 5.2 * (1 - in_(t, hit - 0.30, hit, 2.2))
    else:
        z = 6.5 * in_(t, hit + 0.26, hit + 0.75, 1.7)
    if n >= 0:
        X.add(d["print"], T_(x, y, PZ + 0.006) @ R_("z", a))
    if z < 6.4:
        s = 9.6 / 3 / 0.098
        X.add(d["fist"], T_(x - 0.35 * z, y + 0.55 * z, PZ + 0.01 + z) @ R_("z", a) @ S_(s) @ d["SF"], {SUIT: COALS})
    return X


PC = np.array([*cm(PLAN[0] + PLAN[2] / 2, PLAN[1] + PLAN[3] / 2), PZ])  # середина чертежа на листе
DIVE = (np.array([-15.0, -12.0, 27.0]), np.array([0.0, 0.0, 0.0]), 44.0)  # общая поза камеры: чертёж на листе = земля участков (в 6 раз крупнее)


def s1(t, T0=1.89, T1=3.17):
    """Подпись, печать «УВОЛЕН», взгляд ныряет в чертёж. T0 — «Смотри», T1 — уже участки."""
    d = init()
    X = sign(t, hit=0.40)
    e1, a1 = PC + DIVE[0] / 6, PC + DIVE[1] / 6
    k = snap(t, T0 - 0.05, T1 + 0.45)
    E = key(t, [(0, (-4.9, -9.9, 7.0)), (T0, (-4.4, -9.4, 7.3)), (T1 + 1, (-4.0, -9.1, 7.5))]) * (1 - k) + e1 * k
    a = key(t, [(0, (0.0, -2.6, 0.2)), (T0, (0.15, -2.35, 0.1))]) * (1 - k) + a1 * k
    sh = shake(t, [(0.40, 0.13, 3.6)])
    return d["pl"], X, (E + sh * 0.4, a + sh, 42.0 + 2.0 * k, 0.0), ((0, -1, 0), 13.0)
