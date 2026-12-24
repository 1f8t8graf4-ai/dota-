"""Новые вещи «Подписи»: общий лист рисунков, торт шефа, папка, виллы, ворота посёлка. Метры."""
import kab
from kab import *
from kab import _K
import veschi, zem, city
import dengi as D
from figura import limb

INKD = "1b2350"
CREAM = mat2("fff8f0", "f0dcdc", "8c7ab0", "3a2a58", "ffffff", "c0a0d0", hard=0, line=0.6, hiw=0.5)
CREAMP = mat2("ff9ab0", "e8607c", "7c2c5c", "35123a", "ffe0e4", "c05a88", hard=0, line=0.6, hiw=0.8)
CHOC = mat2("8a4a3a", "5a2c2c", "28122a", "120814", "ffc0a0", "6a3850", hard=0, line=0.6, hiw=0.9)
CHERRY = mat2("ff4a50", "c01c38", "4c0c2a", "1c0414", "ffd8d0", "90284a", hard=0, line=0.6, hiw=1.0)
CANDLE = [mat2(a, b, c, "1c1030", "ffffff", b, hard=0, line=0.6, hiw=0.7) for a, b, c in (("7ad0ff", "3c8ce0", "20407c"), ("ffd86a", "f0a030", "8a4a30"), ("ff8aa8", "e8486c", "7a2450"))]
SILV = mat2("eef2ff", "a4b0d8", "48548c", "1a2044", "ffffff", "90a4e0", hard=0, line=0.6, hiw=1.0, ref=0.25)
FLAME, FLAMEO = lum("fff2b0", 1.0), lum("ffa238", 0.9)
RIBB = mat2("ffffff", "ffffff", "c896b0", "2c1a40", "ffffff", "e0b0c8", hard=0, tex=1, cut=1, line=0.6, hiw=0.1)
FCOVB = mat2("ffffff", "f4e4e0", "8a5878", "28081a", "ffffff", "c08898", hard=1, tex=1, line=0.7, hiw=0.2)
# виллы
VW = mat2("fff6ec", "c8c0e0", "4c4f90", "181a40", "ffffff", "8c9ae4", line=0.7, hiw=0.8)
VD = mat2("c07a50", "845040", "38243e", "160e1e", "ffd0a0", "745078", line=0.6, hiw=0.5)
VS = mat2("6474a8", "3e4a80", "1a2148", "0a0e24", "c0d0ff", "4a60a4", line=0.6, hiw=0.6)
VG = lum("ffffff", 0.42, tex=1)
VP, VPL = lum("46dcf4", 0.55), lum("c8fbff", 0.7)
THUJA = mat2("4c9c78", "24625a", "0f2c3c", "06141e", "c0ffd0", "2c7a7c", hard=0, line=0.5, hiw=0.4)
LAND = mat2("ffffff", "c8c4e4", "6468a8", "1a1c44", "ffffff", "9aa4e8", hard=1, tex=1, line=0.4, hiw=0)
GOLDL, GOLDSD = lum("ffd676", 0.75), mat2("e0a040", "a06428", "4c2a20", "201014", "ffeab0", "c08038", hard=0, line=0.6, hiw=0.9)
HEDGE = mat2("3c8468", "1e5450", "0c2634", "05101a", "a0f0c0", "246a6c", hard=1, line=0.5, hiw=0.3)

for _k in ("кредит",):
    veschi.FCOV[_k], veschi.FSID[_k] = FCOVB, veschi.FSID["дело"]  # без FOLDS: по нему dog.init собирает папки стола

EXTRA5 = []  # другие файлы дописывают сюда свои рисунки: f(tx)


def ribart(c):
    w, h = 40, 16
    c.drawPath(kit.poly([(0, 0.4), (w, 0.4), (w - 2.2, h / 2), (w, h - 0.4), (0, h - 0.4), (2.2, h / 2)]), pt(sh=lin(0, 0, 0, h, ["ff5a6c", "d02848"])))
    for y in (1.5, h - 1.5):
        c.drawLine(1.6 if y < 8 else 1.6, y, w - 1.6, y, pt("ffe6a0", 0.9, 0.35))
    lab(c, "С ПЕНСИЕЙ,", w / 2, 5.4, 3.35, BLACK(), pt("ffffff"))
    lab(c, "ШЕФ!", w / 2, 10.9, 3.9, BLACK(), pt("ffe89a"))


def lastcov(c):
    """Обложка последнего кредита: крупно, чтобы прочитать за секунду."""
    w, h = 24.6, 31
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, w, h, ["f4584a", "c02c3c"])))
    q = rnd(5)
    for _ in range(260):
        x, y = q.uniform(0, w), q.uniform(0, h)
        c.drawLine(x, y, x + q.uniform(0.2, 0.9), y, pt("8c1c34", 0.30, 0.05))
    c.drawPath(rr(0.7, 0.7, w - 1.4, h - 1.4, 0.5), pt("ffc0a8", 0.7, 0.14))
    c.drawPath(rr(1.5, 3.0, w - 3.9, 16.4, 0.7), pt("5a1028", 0.45, blur=0.3))
    c.drawPath(rr(1.5, 2.6, w - 3.9, 16.4, 0.7), pt("fff7e6"))
    m = (1.5 + w - 2.4) / 2
    for s_, y, z, f in (("ПОСЛЕДНИЙ", 5.6, 2.5, "1b2350"), ("КРЕДИТ", 10.2, 3.8, "c8203a"), ("24 000 000 €", 15.4, 2.6, "1b2350")):
        lab(c, s_, m, y, z * min(1, (w - 5.6) / lwid(s_, z, BLACK())), BLACK(), pt(f))
    c.drawPath(ell(m, 24.6, 3.1, 3.1), pt("fff7e6", 0.9, 0.35))
    c.drawPath(poly([(m - 1.7, 24.6), (m, 22.9), (m + 1.7, 24.6), (m, 26.3)]), pt("fff7e6", 0.95))


def winart(n, up):
    """Окно виллы: комната с лампой, шторами и переплётом."""

    def f(c):
        w, h = 60, 28
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["ffdf8e", "ffb648" if up else "ffc25a", "f08c3a"], [0, 0.6, 1])))
        q = rnd(n * 7 + 3)
        for i in range(4):
            x = w * (i + 0.5) / 4
            c.drawPath(ell(x, 7, 9, 6), pt("fff4c8", 0.55, blur=2.5))
            c.drawLine(x, 0, x, 5.5, pt("7a3c30", 0.8, 0.35))
            c.drawPath(kit.poly([(x - 1.9, 7.6), (x - 0.9, 5.2), (x + 0.9, 5.2), (x + 1.9, 7.6)]), pt("fff8dc"))
        c.drawPath(rr(6, 19.5, 17, 7, 1.6), pt("a8503c", 0.85)), c.drawPath(rr(7, 16.5, 15, 6, 1.6), pt("c0623f", 0.85))
        c.drawPath(rr(38, 21, 14, 1.4, 0.4), pt("7a3c30", 0.85)), c.drawRect(skia.Rect.MakeXYWH(44.4, 22, 1.2, 6), pt("7a3c30", 0.85))
        c.drawPath(ell(30, 17, 1.7, 1.9), pt("6a2c34", 0.8)), c.drawPath(rr(27.7, 18.6, 4.6, 10, 1.6), pt("6a2c34", 0.8))
        for s in (0, 1):
            c.drawPath(kit.poly([(s * w, 0), (s * w + (5.5 if not s else -5.5), 0), (s * w + (3.6 if not s else -3.6), h), (s * w, h)]), pt("ffecc0", 0.75))
        for i in range(5):
            c.drawRect(skia.Rect.MakeXYWH(w * i / 4 - 0.35, 0, 0.7, h), pt("2a2248"))
        c.drawRect(skia.Rect.MakeXYWH(0, 0, w, 0.7), pt("2a2248")), c.drawRect(skia.Rect.MakeXYWH(0, h - 0.7, w, 0.7), pt("2a2248"))

    return f


LW, LH = 64.0, 78.0  # участок под посёлок, м
LF = 40.0  # луг и дорога перед воротами


def landart(c):
    """Земля сверху: поле, ферма, бетон части и дорога посередине. y вниз — к нам."""
    bands = ((52, 78, "d8a548", "c08a38"), (26, 52, "5aa860", "46905a"), (0, 26, "56689c", "485a8c"))
    q = rnd(4)
    for i, (a, b, m, d) in enumerate(bands):
        c.drawRect(skia.Rect.MakeLTRB(0, a, LW, b), pt(m))
        if i == 0:
            for j in range(33):
                c.drawRect(skia.Rect.MakeXYWH(j * 2, a, 1, b - a), pt(d))
        elif i == 1:
            for j in range(900):
                x, y = q.uniform(0, LW), q.uniform(a, b)
                c.drawLine(x, y, x + 0.12, y - 0.5, pt(d if j % 2 else "7cc878", 0.8, 0.14))
        else:
            for j in range(9):
                c.drawLine(j * 8, a, j * 8, b, pt(d, 1, 0.25)), c.drawLine(0, a + j * 6.5, LW, a + j * 6.5, pt(d, 1, 0.25))
        for s in (0, 1):
            x = 16.5 + 31 * s
            c.drawPath(ell(x, (a + b) / 2, 5.6, 5.6), pt("ffffff", 0.92)), c.drawPath(ell(x, (a + b) / 2, 4.9, 4.9), pt("e2303f"))
            lab(c, str(i + 1), x, (a + b) / 2, 5.0, BLACK(), pt("ffffff"))
        c.drawRect(skia.Rect.MakeLTRB(0, a - 0.35, LW, a + 0.35), pt("ffffff", 0.9))
    c.drawRect(skia.Rect.MakeLTRB(0, LH, LW, LH + LF), pt("2c7a5c"))
    for j in range(1500):
        x, y = q.uniform(0, LW), q.uniform(LH, LH + LF)
        c.drawLine(x, y, x + 0.10, y - 0.45, pt("1f5e50" if j % 2 else "46a070", 0.8, 0.13))
    c.drawRect(skia.Rect.MakeLTRB(LW / 2 - 4.4, 0, LW / 2 + 4.4, LH + LF), pt("c9cdea"))
    c.drawRect(skia.Rect.MakeLTRB(LW / 2 - 3.6, 0, LW / 2 + 3.6, LH + LF), pt("39427a"))
    for j in range(30):
        c.drawRect(skia.Rect.MakeXYWH(LW / 2 - 0.12, j * 4 + 0.8, 0.24, 2.0), pt("ffffff", 0.95))


def atlas():
    if "big" not in _K:
        tx = fill(Tex(6144, 18432))
        tx.add("ribbon", 40, 16, ribart, 28)
        tx.add("you", 20, 7, plateart("ТЫ?", 20), 30)
        for i in range(3):
            tx.add(f"win{i}", 60, 28, winart(i, i % 2), 9)
        tx.add("land", LW, LH + LF, landart, 20)
        tx.add("cov_кредит", 24.6, 31, lastcov, 40)
        D.drawings(tx, 0.55)
        for f in EXTRA5:
            f(tx)
        _K["big"] = _K["tx"], _K["a"] = tx, tx.done()
    return _K["tx"]


# ------------------------------------------------------------ торт
def ribbon(g, tx, name, R, half, z0, z1, m, M=None, n=24, wave=0.0):
    """Лента с рисунком дугой вокруг оси z, лицом в −y."""
    x, y, s, w, h = tx.r[name]
    a = np.linspace(-half, half, n + 1)
    A, V = np.meshgrid(a, np.linspace(0, 1, 5), indexing="ij")
    r = R + wave * np.sin(A * 7)
    P = np.stack([r * np.sin(A), -r * np.cos(A), z0 + (z1 - z0) * V + 0 * A], -1)
    N = np.stack([np.sin(A), -np.cos(A), 0 * A], -1)
    uv = np.stack([x + (A + half) / (2 * half) * w * s, y + (1 - V) * h * s], -1)
    wheels.grid(g, P, N, m, uv, M)


def cake(tx):
    if "cake" in _K:
        return _K["cake"]
    g = Geo()
    g.lathe([(0, 0), (0.185, 0), (0.200, 0.006), (0.200, 0.010), (0.18, 0.011), (0, 0.011)], SILV, None, 56)
    q = rnd(3)
    for R, z0, h, m, drip in ((0.150, 0.011, 0.088, CREAM, CHOC), (0.104, 0.099, 0.074, CREAMP, CREAM)):
        g.lathe([(0, z0), (R, z0), (R + 0.002, z0 + 0.006), (R + 0.002, z0 + h - 0.014), (R - 0.004, z0 + h - 0.004), (R - 0.014, z0 + h), (0, z0 + h)], m, None, 64)
        n = int(R * 190)  # подтёки глазури
        a = np.linspace(0, 2 * pi, n * 10, endpoint=False)
        L_ = np.interp(a, np.linspace(0, 2 * pi, n + 1), np.append(q.uniform(0.016, 0.050, n), 0.03)) * (0.35 + 0.65 * np.abs(np.sin(a * n / 2)) ** 0.7)
        A, V = np.meshgrid(np.append(a, 2 * pi), np.linspace(0, 1, 9), indexing="ij")
        l_ = np.append(L_, L_[0])[:, None]
        r = R + 0.0055 - 0.004 * np.clip((V - 0.8) / 0.2, 0, 1) ** 2
        P = np.stack([r * np.cos(A), r * np.sin(A), z0 + h + 0.003 - V * l_], -1)
        wheels.grid(g, P, np.stack([np.cos(A), np.sin(A), 0.25 - V], -1), drip)
        g.lathe([(R + 0.0055, z0 + h + 0.003), (R - 0.004, z0 + h + 0.0075), (0, z0 + h + 0.0065)], drip, None, 64)
        k = int(R * 88)
        for i in range(k):  # розочки крема по низу и по верху
            t = 2 * pi * i / k
            for rr_, zz, s in ((R + 0.004, z0, 1.0), (R - 0.018, z0 + h + 0.006, 1.0)):
                S = T_(rr_ * cos(t), rr_ * sin(t), zz) @ S_(s)
                g.lathe([(0.0135, 0), (0.0145, 0.005), (0.0105, 0.0105), (0.0085, 0.013), (0.0050, 0.018), (0, 0.022)], CREAM if m == CREAMP or zz > z0 else CREAMP, S, 10)
                if zz > z0 and i % 2 == 0:
                    g.lathe([(0, -0.008), (0.006, -0.0055), (0.0085, 0), (0.006, 0.0055), (0, 0.008)], CHERRY, S @ T_(0, 0, 0.026), 12)
    for i in range(5):
        t = pi / 2 + (i - 2) * 0.62
        M = T_(0.062 * cos(t), 0.062 * sin(t) - 0.012, 0.176)
        g.lathe([(0, 0), (0.0056, 0), (0.0056, 0.090), (0, 0.092)], CANDLE[i % 3], M, 12)
        g.tube([(0, 0, 0.090), (0.0008, 0, 0.099)], 0.0009, CHOC, 5, M)
    for s in (-1, 1):  # палочки ленты
        a = s * 0.70
        g.tube([(0.139 * sin(a), -0.139 * cos(a), 0.095), (0.139 * sin(a), -0.139 * cos(a), 0.222)], 0.0026, BRS, 8)
    ribbon(g, tx, "ribbon", 0.142, 0.80, 0.120, 0.212, RIBB, wave=0.0025)
    _K["cake"] = g.done()
    return _K["cake"]


WICK = [(0.062 * cos(pi / 2 + (i - 2) * 0.62), 0.062 * sin(pi / 2 + (i - 2) * 0.62) - 0.012, 0.276) for i in range(5)]


def flames(X, M, t, k=1.0, lean=0.0):
    """Огоньки свечей; k → 0 — задуло."""
    if k <= 0.02:
        return
    g = Geo()
    for i, p in enumerate(WICK):
        a = lean + 5 * sin(t * 13 + i * 1.9) + 4 * sin(t * 23 + i)
        s = k * (1 + 0.10 * sin(t * 19 + i * 2.3))
        S = T_(*p) @ R_("y", a) @ S_(s * 1.25)
        g.lathe([(0, 0), (0.0058, 0.006), (0.0062, 0.012), (0.0034, 0.024), (0, 0.036)], FLAMEO, S, 14, 80)
        g.lathe([(0, 0.002), (0.0036, 0.007), (0.0036, 0.012), (0, 0.022)], FLAME, S @ T_(0, -0.0035, 0), 12, 80)
    X.add(g.done(), M)


def folderm(tx, k="кредит"):
    """Папка с делом в метрах: 25 × 31 см."""
    if ("fold", k) not in _K:
        d = veschi.folder5(tx, k, 0.80, False, 3)
        _K[("fold", k)] = dict(d, V=d["V"] * 0.03)
    return _K[("fold", k)]


# ------------------------------------------------------------ виллы
def cone(g, x, y, h, r, m=THUJA):
    g.lathe([(0.0, 0.0), (r * 0.8, 0.12 * h), (r, 0.28 * h), (r * 0.82, 0.55 * h), (r * 0.42, 0.84 * h), (0, h)], m, T_(x, y, 0), 12, 70)


def fir(g, x, y, h, r, m):
    """Ель: три юбки одна над другой."""
    P = []
    for i in range(3):
        a, b = 0.12 + 0.27 * i, 0.12 + 0.27 * i + 0.36
        k = 1 - 0.27 * i
        P += [(r * k, h * a), (r * k * 0.34, h * min(b, 1.0) - 0.02 * h)]
    P[-1] = (0, h)
    g.lathe([(0, h * 0.16), *P], m, T_(x, y, 0), 8, 30)


def villa(tx, v):
    """Белая вилла с бассейном, фасад в −y; v — вид."""
    if ("villa", v) in _K:
        return _K[("villa", v)]
    g = Geo()
    s = 1 if v % 2 else -1
    B = lambda c, d, m, ch=0.03: g.box((c[0] * s, c[1], c[2]), d, m, ch=ch)
    W_ = lambda x, y, z, w, h, n: quad(g, (x * s - w / 2, y, z), (1, 0, 0), (0, 0, 1), w, h, VG, tx.full(f"win{n % 3}"))
    B((0, 0, 0.14), (15.0, 13.0, 0.28), VS)
    B((0.0, -0.1, 0.32), (14.4, 12.4, 0.10), VW)
    B((-0.4, 1.8, 1.95), (10.2, 7.0, 3.1), VW)
    B((-0.5, 1.5, 3.62), (11.6, 8.6, 0.30), VW)
    B((1.7, 1.6, 5.10), (7.6, 6.6, 2.7), VD if v % 3 else VW)
    B((1.7, 1.2, 6.60), (9.0, 8.4, 0.28), VW)
    if v % 3 == 2:
        B((3.0, 2.2, 7.9), (4.0, 4.2, 2.3), VW), B((3.0, 1.9, 9.15), (5.0, 5.4, 0.24), VW)
        W_(3.0, 0.08, 7.0, 3.4, 1.8, v)
    W_(-1.5, -1.72, 0.55, 7.0, 2.7, v), W_(3.6, -1.72, 0.55, 1.5, 2.5, v + 1)
    W_(1.7, -1.72, 4.05, 6.6, 2.1, v + 1)
    for x in (-5.6, 4.9):  # стойки навеса
        B((x, -2.4, 1.95), (0.22, 0.22, 3.2), VW, 0)
    B((1.7, -2.35, 4.25), (7.4, 0.06, 0.9), VS, 0)  # перила
    B((-1.8, -4.35, 0.42), (7.6, 2.9, 0.14), VW)
    quad(g, (-1.8 * s - 3.45, -5.45, 0.505), (1, 0, 0), (0, 1, 0), 6.9, 2.2, VP)
    for i in range(6):
        x = -1.8 * s - 2.9 + i * 1.12
        quad(g, (x, -5.1 + 0.55 * (i % 3), 0.515), (1, 0.12, 0), (0, 1, 0), 0.8, 0.09, VPL)
    for i, x in enumerate((-6.6, -5.9, 3.4, 5.6, 6.6)):
        cone(g, x * s, -5.4 + 0.5 * (i % 2), 3.2 + 0.9 * (i % 3), 0.75)
    for x in (-7.2, 7.2):
        B((x, 0, 0.75), (0.45, 12.6, 0.9), HEDGE, 0.05)
    B((3.0, -6.15, 0.75), (7.2, 0.45, 0.9), HEDGE, 0.05)
    _K[("villa", v)] = g.done()
    return _K[("villa", v)]


def gate(tx):
    """Ворота: две белые башенки и золотая надпись в две строки. Низ в нуле, лицом в −y."""
    if "gate" in _K:
        return _K["gate"]
    g = Geo()
    for s in (-1, 1):
        g.box((s * 8.6, 0, 3.1), (1.7, 1.7, 6.2), VW, ch=0.08)
        g.box((s * 8.6, 0, 6.25), (2.2, 2.2, 0.35), VW, ch=0.06)
        for i in range(3):
            g.box((s * 8.6, -0.88, 1.2 + i * 1.8), (1.0, 0.06, 1.0), VS)
    g.box((0, 0.25, 8.9), (21.4, 0.7, 5.0), VS, ch=0.10)
    g.box((0, 0.20, 6.40), (22.0, 0.9, 0.28), GOLDSD, ch=0.05), g.box((0, 0.20, 11.45), (22.0, 0.9, 0.28), GOLDSD, ch=0.05)
    text3("ПОСЁЛОК", BLACK(), 1.80, 0.38, GOLDL, GOLDSD, 0.02, T_(0, -0.45, 9.05), g)
    text3("ДЛЯ МИЛЛИОНЕРОВ", BLACK(), 1.24, 0.34, GOLDL, GOLDSD, 0.0, T_(0, -0.45, 7.10), g)
    _K["gate"] = g.done()
    return _K["gate"]


def land(tx):
    if "land" not in _K:
        g = Geo()
        n, L_ = 38, LH + LF
        for j in range(n):  # полосами, чтобы даль считалась ровно
            a, b = j / n, (j + 1) / n
            quad(g, (-LW / 2, -13 - LF + L_ * a, 0.03), (1, 0, 0), (0, 1, 0), LW, L_ / n, LAND, tx.uv("land", (0, L_ * (1 - a)), (LW, L_ * (1 - a)), (LW, L_ * (1 - b)), (0, L_ * (1 - b))))
        q = rnd(12)
        for i in range(520):  # лес вокруг
            s = -1 if i % 2 else 1
            x, y = s * (LW / 2 + q.uniform(0.5, 46)), q.uniform(-52, 96)
            if i % 6 == 0:
                x, y = q.uniform(-76, 76), LH - 13 + q.uniform(2, 34)
            if i % 9 == 1:  # ёлки по краям луга
                x, y = s * q.uniform(15, 31), q.uniform(-50, -19)
            h = q.uniform(5, 11)
            fir(g, x, y, h, h * q.uniform(0.21, 0.27), FIRS[i % 2])
        _K["land"] = g.done()
    return _K["land"]


FIRS = [mat2("3a72b0", "24508e", "0f2450", "081430", "8cc0f4", "2c5ca4", hard=0, line=0.4, hiw=0.3), mat2("346aa4", "1f4680", "0d1f48", "07112a", "80b4ec", "28549a", hard=0, line=0.4, hiw=0.3)]


# ------------------------------------------------------------ кресло лицом к нам
def throne():
    """Кресло шефа с простёжкой и сзади, и спереди: теперь его видно со всех сторон."""
    if "throne" in _K:
        return _K["throne"]
    d = kab.chair()
    tx = atlas()
    g = Geo()

    def front(U, V):
        x = (U - 0.5) * 2
        w = 0.345 * np.sqrt(np.clip(1 - np.clip((V - 0.82) / 0.18, 0, 1) ** 2 * 0.25, 0, 1))
        z = 0.63 + 0.70 * V - 0.03 * np.abs(x) ** 3 * np.clip((V - 0.6) / 0.4, 0, 1)
        return np.stack([x * w, -0.176 - 0.115 * V + 0.034 * np.cos(np.clip(x, -1, 1) * pi / 2) ** 0.8 * (0.5 + 0.5 * np.sin(np.clip(V, 0, 1) * pi) ** 0.5), z], -1)

    g.o = 92
    cloth(g, front, 40, 34, LEA, tx, "quilt", k=760.0)
    u = np.linspace(0, 1, 40)
    e = lambda a, b: front(np.full_like(u, a) if np.isscalar(a) else a, np.full_like(u, b) if np.isscalar(b) else b)
    R_c = np.concatenate([e(0.0, u), e(u, 1.0), e(1.0, u[::-1])])
    g.o = 93
    g.tube([tuple(p) for p in R_c[::3]], 0.017, LEAS, 10)
    s_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(R_c, axis=0), axis=1))])
    for a in np.arange(0.03, s_[-1], 0.045):
        p = R_c[min(np.searchsorted(s_, a), len(R_c) - 1)]
        c = np.array([0, p[1], 0.98]) - p
        p = p + c / np.linalg.norm(c) * 0.030 + [0, 0.012, 0]
        g.lathe([(0.0080, -0.002), (0.0070, 0.004), (0, 0.007)], BRS, T_(*p) @ R_("x", -90), 8)
    _K["throne"] = [d, g.done()]
    return _K["throne"]
