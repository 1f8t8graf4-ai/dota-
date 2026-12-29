"""Финал, кадры 26–29. «Ну, на помойке так на помойке. Ты засыпаешь в мусорном баке.» «А просыпаешься оттого, что на тебя едет стена.» «Это мусоровоз. Водитель тебя не слышит.»
«Помогите!» — «Где вы находитесь?» — «Меня сдавливает со всех сторон!» — «Дышите глубже».
Из бака торчат ноги, съезжают внутрь, крышка ложится на носок, единственное окно гаснет → темно, на тебя едет железная плита → снаружи тихий двор, водитель кивает радио → телефон 112 между пакетами, ладонь в железо, полоска света гаснет."""
from f20 import *
from f20 import _Q as B20
import f02, f12, f20, cv2, gruz11 as Gr, nogi11 as N11, musor as Mu
from f12 import ZHEL, ZHELT, BRUK, Z0
from f12 import _Q as DV

NYR, HLOP, OKN, T27, T28, T29, DUR = 1.35, 2.30, 3.15, 4.10, 7.20, 9.60, 15.20  # ноги поехали вниз; крышка; окно гаснет; плита; снаружи; телефон
_E = {}
BAK = mat2("5cb878", "2c7c58", "123c40", "061c22", "d8ffe0", "3c9470", hard=0, hiw=0.7, line=0.5)
BAKT = mat2("3c8c64", "1e5c4c", "0c2c34", "04141a", "a8f0c8", "2c7060", hard=0, hiw=0.6, line=0.45)
REZ = mat2("3c4058", "20243a", "0c0e1c", "04050c", "8c98c8", "2c3454", hard=0, hiw=0.4, line=0.4)
OKNO_, OKNO0 = lum("ffd478", 1.0), mat2("38406c", "20284c", "0c1028", "060818", "8c9cd8", "2c3460", hard=0, hiw=0.8, line=0.2)
RAMA = mat2("d8d0d8", "a098b0", "4c4868", "1c1a30", "ffffff", "8c88a8", hard=0, hiw=0.2, line=0.35)
STENK = mat2("a8b0c8", "68708c", "2c3250", "0c1024", "f0f4ff", "5c6890", hard=0, hiw=0.7, line=0.35, tex=1)
PLITA = mat2("f0ece4", "b0a8a4", "504a5c", "181626", "ffffff", "8c8494", hard=0, hiw=0.8, line=0.35, tex=1)
STAL_ = mat2("c8d0e4", "8490ac", "343c5c", "0e1228", "ffffff", "6c7ca8", hard=0, hiw=1.0, line=0.35)
ZARYA = lum("ffb088", 1.0)
KORP = mat2("3c3e50", "20222e", "0c0d16", "040408", "a8b0d0", "303448", hard=0, hiw=0.9, line=0.3)
CLOCH = [mat2(a, b, d, "181428", "ffffff", e, hard=0, hiw=0.2, line=0.2) for a, b, d, e in (("fff4e4", "d8c8c0", "78687c", "c0b0b8"), ("ffd45c", "d89c34", "70442c", "c08838"), ("ff8c7c", "c84c58", "581c38", "a84858"))]


# ------------------------------------------------------------ рисунки
def plita(c):
    """Лицо плиты 2,2 × 2,0: стёртая жёлтая краска, полосы понизу, царапины до металла."""
    c.drawRect(skia.Rect.MakeWH(2.2, 2.0), pt(sh=lin(0, 0, 0, 2.0, ["e8b040", "c88828"])))
    q = rnd(6)
    for i in range(-2, 10):
        x = i * 0.30
        c.drawPath(kit.poly([(x, 2.0), (x + 0.15, 2.0), (x + 0.45, 1.70), (x + 0.30, 1.70)]), pt("1c1826"))
    c.drawRect(skia.Rect.MakeXYWH(0, 1.685, 2.2, 0.02), pt("5c3c20"))
    for _ in range(34):
        x, y, r = q.uniform(0, 2.2), q.uniform(0, 2.0), q.uniform(0.02, 0.12)
        c.drawPath(ell(x, y, r, r * q.uniform(0.3, 0.9)), pt("8c5a30", q.uniform(0.15, 0.45), blur=0.012))
    for _ in range(60):
        x, y, a, l = q.uniform(0, 2.2), q.uniform(0, 2.0), q.uniform(-0.5, 0.5) + (pi / 2 if q.uniform(0, 1) < 0.7 else 0), q.uniform(0.05, 0.5)
        c.drawLine(x, y, x + l * cos(a), y + l * sin(a), pt("e8ecf4" if q.uniform(0, 1) < 0.6 else "4c3020", q.uniform(0.35, 0.8), q.uniform(0.003, 0.010)))
    P = [(0.62, 0.42), (0.86, 0.70), (0.98, 0.78), (1.24, 1.06), (1.34, 1.10), (1.62, 1.42)]  # та самая длинная царапина
    c.drawPath(put_(P), pt("5c3820", 1, 0.022)), c.drawPath(put_(P), pt("f4f6ff", 1, 0.011)), c.drawPath(put_([(a + 0.035, b - 0.012) for a, b in P]), pt("f4f6ff", 0.8, 0.005))


def stenka(c):
    """Стенка кузова 3 × 2: синеватое железо, ржавые потёки."""
    c.drawRect(skia.Rect.MakeWH(3, 2), pt(sh=lin(0, 0, 0, 2, ["8c98bc", "6c7498"])))
    q = rnd(9)
    for _ in range(26):
        x, w, h = q.uniform(0, 3), q.uniform(0.01, 0.07), q.uniform(0.2, 1.4)
        c.drawRect(skia.Rect.MakeXYWH(x, q.uniform(0, 0.8), w, h), pt("8c5038", q.uniform(0.15, 0.5), blur=0.012))
    for _ in range(40):
        x, y, l = q.uniform(0, 3), q.uniform(0, 2), q.uniform(0.1, 0.7)
        c.drawLine(x, y, x + l, y + q.uniform(-0.05, 0.05), pt("d8e0f4", q.uniform(0.2, 0.6), 0.006))


def init():
    if "готово" in _E:
        return
    f12.init(), f20.init(), Sa.init()
    # бак: ноль — на земле посередине, лицом к −y
    g = Geo()
    w0, w1, d0, d1, h = 0.70, 0.84, 0.40, 0.50, 1.12
    A = [(-w0, -d0, 0.16), (w0, -d0, 0.16), (w0, d0, 0.16), (-w0, d0, 0.16)]
    B = [(-w1, -d1, h), (w1, -d1, h), (w1, d1, h), (-w1, d1, h)]
    for i in range(4):
        j = (i + 1) % 4
        g.face([A[i], A[j], B[j], B[i]], BAK)
        a_, b_ = [np.array(q) * [0.955, 0.93, 1.0] for q in (A[i], A[j])], [np.array(q) * [0.965, 0.945, 1.0] for q in (B[i], B[j])]
        g.face([tuple(b_[0]), tuple(b_[1]), tuple(a_[1]), tuple(a_[0])], BAKT)
    g.face([A[3], A[2], A[1], A[0]], BAKT), g.face([tuple(np.array(p) + [0, 0, 0.02]) for p in A], REZ)
    for i in range(-2, 3):  # рёбра на лице
        x = i * 0.29
        g.tube([(x * 0.86, -d0 - 0.012, 0.22), (x, -d1 - 0.012, h - 0.10)], 0.028, BAK, 12)
    for a, b in (((-w1, -d1), (w1, -d1)), ((w1, -d1), (w1, d1)), ((w1, d1), (-w1, d1)), ((-w1, d1), (-w1, -d1))):
        g.tube([(*a, h), (*b, h)], 0.034, BAK, 14)
    for s in (-1, 1):
        rbox(g, (s * (w1 + 0.05), 0, 0.92), (0.10, 0.34, 0.05), 0.012, BAKT, n=2)
        for y in (-0.30, 0.30):
            g.lathe([(0.0, -0.028), (0.075, -0.026), (0.088, -0.014), (0.088, 0.014), (0.075, 0.026), (0, 0.028)], REZ, T_(s * 0.56, y, 0.088) @ R_("y", 90), 26)
            rbox(g, (s * 0.56, y, 0.155), (0.11, 0.09, 0.05), 0.01, STAL_, n=1)
    _E["бак"] = g.done()
    g = Geo()  # крышка: ноль — петля сзади, лежит к −y
    n = 15
    x_, y_ = np.linspace(-w1 - 0.03, w1 + 0.03, 25), np.linspace(0.0, -2 * d1 - 0.05, n)
    Zf = lambda u, v: ((u - 0.5) * 2 * (w1 + 0.03), -v * (2 * d1 + 0.05), 0.045 + 0.075 * (np.sin(pi * np.clip(v, 0, 1)) ** 0.6) * (np.sin(pi * np.clip(u, 0, 1)) ** 0.25))
    grid(g, Zf, 30, 16, BAK, None, flip=False), grid(g, lambda u, v: (Zf(u, v)[0], Zf(u, v)[1], Zf(u, v)[2] - 0.02), 30, 16, BAKT, None, flip=True)
    g.tube([(-w1 - 0.03, 0, 0.04), (-w1 - 0.03, -2 * d1 - 0.05, 0.04), (w1 + 0.03, -2 * d1 - 0.05, 0.04), (w1 + 0.03, 0, 0.04), (-w1 - 0.03, 0, 0.04)], 0.024, BAK, 12)
    for s in (-1, 1):
        g.tube([(s * 0.45, -2 * d1 - 0.07, 0.045), (s * 0.45, -2 * d1 - 0.13, 0.045), (s * 0.25, -2 * d1 - 0.13, 0.045), (s * 0.25, -2 * d1 - 0.07, 0.045)], 0.013, STAL_, 10)
    _E["крышка"] = g.done()
    # окно
    for k, m in (("окно", OKNO_), ("окно0", OKNO0)):
        g = Geo()
        g.box((0, 0, 0), (0.74, 0.03, 0.96), m)
        for x in (-0.385, 0.0, 0.385):
            g.box((x, -0.03, 0), (0.05, 0.05, 1.03), RAMA)
        for z in (-0.50, 0.20, 0.50):
            g.box((0, -0.03, z), (0.80, 0.05, 0.05), RAMA)
        g.box((0, -0.08, -0.55), (0.92, 0.16, 0.05), RAMA)
        _E[k] = g.done()
    # кузов изнутри
    tx = Tex(2048, 1536)
    tx.add("плита", 2.2, 2.0, plita, 560), tx.add("стенка", 3, 2, stenka, 230)
    sk, sp = skydome([(0, "141028"), (1, "20183c")], None, None, horizon="20183c")
    pl = Place(tx.done(), np.full((8, 8, 3), (18, 18, 34), "u1"), (-5, 5, 1.0), sk, sp, L=(0.15, 0.55, 0.62), fog=(60, 40, 70, 9.0, 60.0, 1, 1), dark=0.44)
    pl.tn = np.array([0.66, 0.60, 0.80, 1.0, 0.5])
    _E["кузов"] = pl
    W2, H2 = 1.12, 2.12
    g = Geo()
    for j in range(2):
        y = -0.8 + 3 * j
        g.face([(-W2, y, 0.03), (-W2, y + 3, 0.03), (-W2, y + 3, 2.03), (-W2, y, 2.03)], STENK, tx.full("стенка"))
        g.face([(W2, y + 3, 0.03), (W2, y, 0.03), (W2, y, 2.03), (W2, y + 3, 2.03)], STENK, tx.full("стенка"))
    g.box((0, 2.2, 0.015), (2 * W2, 6.0, 0.03), STAL_), g.box((0, -0.2, H2 + 0.03), (2 * W2, 1.0, 0.12), REZ), [rbox(g, (0, 0.75 + 0.62 * i, H2 + 0.02), (2 * W2, 0.09, 0.10), 0.012, REZ, n=1) for i in range(7)]
    for i in range(8):
        for s in (-1, 1):
            rbox(g, (s * (W2 - 0.04), 0.35 + 0.62 * i, 1.03), (0.09, 0.12, 2.02), 0.015, STAL_, n=1)
    _E["стены"] = g.done()
    g = Geo()
    for j in range(8):  # небо в горловине кузова: розовое у края, выше сиреневое
        y, m = 0.2 + 0.7 * j, lum(cmix("b070a8", "ffb090", j / 7), 1.0)
        g.face([(-1.2, y, 2.32), (1.2, y, 2.32), (1.2, y + 0.7, 2.32), (-1.2, y + 0.7, 2.32)], m), g.face([(-1.2, y + 0.7, 2.32), (1.2, y + 0.7, 2.32), (1.2, y, 2.32), (-1.2, y, 2.32)], m)
    _E["рассвет"] = g.done()
    g = Geo()  # плита: лицо в y = 0 смотрит на нас
    quad(g, (-1.08, 0.0, 0.05), (1, 0, 0), (0, 0, 1), 2.16, 1.78, PLITA, tx.full("плита"))
    g.box((0, 0.15, 0.94), (2.16, 0.28, 1.78), STAL_)
    for x in (-1.06, 1.06):
        rbox(g, (x, -0.02, 0.94), (0.08, 0.07, 1.80), 0.012, STAL_, n=1)
    rbox(g, (0, -0.02, 1.80), (2.16, 0.08, 0.08), 0.012, STAL_, n=1)
    for x in np.linspace(-0.95, 0.95, 9):
        g.lathe([(0.024, 0), (0.020, 0.014), (0, 0.020)], STAL_, T_(x, -0.062, 1.80) @ R_("x", 90), 14)
    _E["плита"] = g.done()
    for i in range(3):
        g = Geo()
        g.box((0, 0, 0), (0.09, 0.002, 0.065), CLOCH[i])
        _E["клок", i] = g.done()
    # телефон с кнопкой 112
    g = Geo()
    rbox(g, (0, 0, 0), (0.078, 0.0085, 0.162), 0.004, KORP, n=3)
    _E["телефон"] = g.done()
    _E["готово"] = 1


# ------------------------------------------------------------ 26: бак
def nogi26(X, t):
    """Вниз головой: торчат две ноги, болтают, съезжают внутрь; носок остаётся на борту."""
    u = in_(t, NYR, HLOP - 0.20, 1.7)
    g = Geo()
    for i, s in enumerate((-1, 1)):
        k = sin(6.2 * t + i * pi) * (1 - 0.6 * u)
        kon = np.array([0.30, -0.46, 1.165])  # куда ляжет правый носок
        hip = np.array([s * 0.10 - 0.03, 0.06, 1.02 - 0.95 * u])
        Kn = hip + np.array([s * 0.05, -0.05 - 0.10 * abs(k) - 0.10 * u, 0.44 - 0.05 * abs(k)])
        An = Kn + np.array([s * 0.05, 0.16 * k + 0.02, 0.41 - 0.05 * abs(k)])
        M = T_(*An) @ R_("z", s * 14) @ R_("x", 26 * k - 8) @ R_("y", 180) @ T_(0, -0.036, -0.074)
        if i == 1:  # эта цепляется носком за борт
            q = io_(t, NYR + 0.45, HLOP - 0.12)
            M2 = T_(*kon) @ R_("z", 12) @ R_("x", 14) @ T_(0, 0.15, 0)
            if q > 0.55:
                M = M2
                An = (M2 @ np.array([0, 0.036, 0.074, 1]))[:3]
                Kn, hip = An + [-0.05, 0.22, -0.16], An + [-0.10, 0.44, -0.42]
            else:
                M = T_(0, 0, 0.0) @ M
        X.add(DV["ботинок"], M)
        N11.shtanina(g, [tuple(hip), tuple(mix(hip, Kn, 0.5)), tuple(Kn - [0, 0, 0.05]), tuple(Kn + [0, 0, 0.05]), tuple((Kn + An) / 2), tuple(An)], BRUK, seed=9 + i)
    X.add(g.done())


def s26(t):
    init()
    q = io_(t, 0.0, T27)
    ud = gorb(t, HLOP, HLOP + 0.10) - 0.6 * gorb(t, HLOP + 0.09, HLOP + 0.22)
    kac = 0.9 * sin(6.2 * t) * (1 - io_(t, NYR + 0.5, HLOP))
    v = (np.array([0.10 - 0.05 * q, -3.05 + 0.32 * q, Z0 + 1.42 - 0.02 * ud]), np.array([0.06, 0.2, Z0 + 0.72 - 0.02 * ud]), 45.0 - 1.0 * q, 0.0)
    ug = mix(104.0, 8.0, in_(t, HLOP - 0.42, HLOP, 2.4)) + 5.0 * gorb(t, HLOP, HLOP + 0.16)
    gor = t < OKN
    pl = DV["двор"]
    D_, O_ = Kucha(), Kucha()
    for Q in (D_, O_):
        Q.add(DV["стена"], T_(-1.9, -0.72, 0)), Q.add(DV["стена"], T_(5.6, -0.72, 0)), Q.add(DV["дверь"], T_(-2.36, 1.23, 0.02))
        for w in (("окно" if gor else "окно0", 0.62, 2.55), ("окно0", -1.05, 2.55)):
            Q.add(_E[w[0]], T_(w[1], 1.26, w[2]))
    D_.add(DV["земля"], T_(0, -1.6, 0)), D_.add(DV["земля"], T_(0, -3.6, 0.001))
    B_ = Kucha()
    Mb = T_(0, 0, 0) @ R_("y", kac * 0.5 + 0.6 * ud)
    B_.add(_E["бак"], Mb).add(_E["крышка"], Mb @ T_(0, 0.50, 1.13) @ R_("x", -ug))
    if t < HLOP + 9:
        nogi26(B_, t)
    B_.add(Mu.bag(1, 0), T_(-1.28, 0.10, 0.26) @ R_("z", 40) @ S_(0.40)).add(Mu.bag(2, 2), T_(1.32, 0.12, 0.22) @ R_("z", 200) @ S_(0.34)).add(Mu.bag(3, 1), T_(-1.36, -0.55, 0.17) @ R_("z", 10) @ S_(0.27))
    X, Y, Z = Kucha(), Kucha(), Kucha()
    U = T_(0, 0, Z0)
    f05.perenos(X, D_, U), f05.perenos(Y, B_, U)
    f05.perenos(Z, O_, U @ np.diag([1.0, 1.0, -1.0, 1.0])), f05.perenos(Z, B_, U @ np.diag([1.0, 1.0, -1.0, 1.0]))
    for Q, zn in ((X, 1), (Y, 1), (Z, -1)):
        if gor:
            Q.light((0.62, 0.75, Z0 + zn * 2.45), "ffc468", 2.4, 1.7), Q.light((0.55, -0.6, Z0 + zn * 2.3), "ffc468", 1.9, 0.75)
        Q.light((-1.6, -1.6, Z0 + zn * 2.2), "7c9cff", 2.6, 0.75 + (0.0 if gor else 0.10))
    w = cam(v)
    ob = []
    for u in np.linspace(0, 2 * pi, 70, endpoint=False):
        r = 1 + 0.10 * sin(3 * u + 1) + 0.05 * sin(5 * u)
        d = w.R @ (np.array([0.16 + 0.70 * r * cos(u), -1.18 + 0.30 * r * sin(u), Z0]) - w.E)
        ob.append((w.W / 2 + w.F * d[0] / max(d[2], 0.05), w.H / 2 - w.F * d[1] / max(d[2], 0.05)))
    kino.look(vin=0.42, con=0.18, sat=1.10, bloom=0.26)
    c_ = ((0, 0, Z0 + 1.0), 1.9)
    return [Far((pl, X, v, c_), soft=0.0, dim=1.0), f01.Stol((pl, Z, v, ((0, 0, Z0 - 1.0), 1.9)), ob, 0.72, line=0, key=602), Near((pl, Y, v, c_), line=0.005, key=603)]


# ------------------------------------------------------------ 27 и 29: кузов изнутри
MESH = ((-0.80, 1.30, 0.32, 0.46, 0), (0.82, 1.15, 0.30, 0.44, 1), (0.02, 1.55, 0.18, 0.40, 2), (-0.86, 1.95, 0.36, 0.44, 3), (0.86, 1.85, 0.36, 0.44, 0), (-0.80, 0.72, 0.22, 0.34, 2), (0.80, 0.66, 0.20, 0.33, 3), (-0.78, 1.50, 0.98, 0.33, 1), (0.84, 1.40, 0.96, 0.33, 2))


def kuzov26(X, t, P, rvan=None):
    """Стены, плита в y = P, пакеты, которые она поджимает."""
    X.add(_E["стены"]).add(_E["рассвет"]).add(_E["плита"], T_(0, P, 0.0))
    for i, (x, y, z, r, m) in enumerate(MESH):
        zad = 0.40 if abs(x) > 0.5 else 0.62
        lim = P - 0.04
        s = 1.0
        if y + 0.95 * r > lim:
            y = lim - 0.95 * r
            if y - 0.95 * r < zad - 0.35:
                s = max(0.35, (lim - (zad - 0.35)) / (1.9 * r))
                y = lim - 0.95 * r * s
        X.add(Mu.bag(i, m), T_(x, y, z + 0.10 * (1 - s)) @ np.diag([1 + 0.18 * (1 - s), s, 1 + 0.25 * (1 - s), 1.0]) @ R_("z", 47 * i) @ S_(r))
    X.light((0.0, P + 0.25, 2.02), "ffa080", 1.7, 2.2), X.light((0.0, P - 0.60, 1.92), "ffa488", 1.6, 1.25), X.light((-0.9, 0.2, 1.7), "7c98ff", 1.6, 0.55)


def s27(t):
    """Темно; открываешь глаза: на тебя едет плита."""
    init()
    n = t - T27
    u = cl((n - 0.10) / (T28 - T27 - 0.10))
    P = mix(3.10, 0.78, 0.30 * u + 0.70 * u ** 2.0)
    dr = 0.004 * (0.4 + u)
    E = np.array([0.02 + dr * sin(41 * t), 0.0 - 0.10 * u, 1.02 + dr * sin(53 * t)])
    v = (E, np.array([0.01, 1.5, 0.985 - 0.02 * u]), 56.0 - 4.0 * u, 1.2 * sin(2.1 * t))
    X = Kucha()
    kuzov26(X, t, P)
    X.light((0.0, P - 0.9, 1.2), "ffd0b0", 1.5, 0.55 + 0.30 * u)
    n2 = n - (T28 - T27 - 0.36)
    if n2 > 0:  # пакет лопнул, полетели клочки
        q = rnd(17)
        for i in range(34):
            a, b, c0 = q.uniform(0, 2 * pi), q.uniform(0.6, 2.6), q.uniform(-0.6, 0.9)
            p = np.array([0.55, P - 0.25, 0.62]) + np.array([-abs(cos(a)) * b * 0.8, -0.5 * b * 0.4, sin(a) * b * 0.55 + 0.4]) * n2 + [0, 0, -1.6 * n2 * n2]
            X.add(_E["клок", i % 3], T_(*p) @ R_("z", 360 * a + 400 * n2) @ R_("x", 300 * b * n2) @ S_(0.7 + 0.5 * abs(c0)))
    kino.look(vin=0.50, con=0.20, sat=1.10, bloom=0.22)
    return [Near((_E["кузов"], X, v, ((0, 1.4, 1.0), 1.7)), line=0.004, key=611)]


def ekran112(n):
    """Экран вызова 112; tr — трещины."""

    def f(c):
        w, h = 390, 830
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["d8243c", "7c1434", "2c0c24"])))
        [lab(c, a, x, 250, 150, BOLD(), pt("ffffff")) for a, x in (("1", 90), ("1", 175), ("2", 285))]
        lab(c, "СПАСАТЕЛИ", 195, 390, 48 * min(1, 320 / lwid("СПАСАТЕЛИ", 48, BLACK())), BLACK(), pt("ffd8d8"))
        lab(c, f"0:{3 + int(n):02d}", 195, 470, 46, BOLD(), pt("ffb8c0"))
        for i in range(3):
            c.drawCircle(105 + 90 * i, 600, 30, pt("ffffff", 0.16))
        c.drawCircle(195, 716, 50, pt("f04048")), c.drawPath(rr(163, 706, 64, 20, 9), pt("ffffff"))
        if n > TRES - T29:
            q = rnd(5)
            for i in range(9):
                a = i * 0.70 + q.uniform(-0.2, 0.2)
                P = [(265, 330)]
                for _ in range(5):
                    a += q.uniform(-0.35, 0.35)
                    P.append((P[-1][0] + 105 * cos(a), P[-1][1] + 105 * sin(a)))
                c.drawPath(put_(P), pt("12060e", 0.9, 7)), c.drawPath(put_(P), pt("ffffff", 0.9, 3))
            c.drawCircle(265, 330, 26, pt("ffffff", 0.7))

    return Sa.telefon(f)


UDL, TRES, GAS = T29 + 2.45, T29 + 3.55, T29 + 5.0  # ладонь в железо; треснул экран; свет гаснет


def s29(t):
    """Между пакетами телефон, плита рядом; с каждой репликой теснее."""
    init()
    n = t - T29
    u = 0.32 * io_(n, 0.9, 1.5) + 0.30 * io_(n, 2.3, 2.9) + 0.25 * io_(n, 3.4, 3.9) + 0.13 * io_(n, 4.5, 5.4)
    P = mix(1.02, 0.56, u)
    dr = 0.0035 * (0.4 + u)
    gas = io_(t, GAS - 0.35, GAS + 0.42)
    E = np.array([dr * sin(41 * t), -0.200 + 0.05 * u, 1.055 + dr * sin(53 * t)])
    v = (E, np.array([0.02, 0.9, 0.975]), 57.0 - 5.0 * u, 2.0 * sin(1.7 * t) * (0.4 + u))
    pl = _E["кузов"]
    X = Kucha()
    kuzov26(X, t, P)
    Mt = T_(-0.055 + 0.01 * sin(1.3 * t), 0.250 - 0.045 * u, 1.050) @ R_("z", 9 + 2 * sin(1.1 * t)) @ R_("x", 7) @ R_("y", -8)
    F_ = Kucha()
    F_.add(_E["телефон"], Mt @ S_(1.35))
    ruki = Kucha()
    m = Obem("vadim", E + np.array([0.0, -0.10, -0.24]), dict(open=0.5), fwd=(0, 1, 0), lean=4)
    m.tolko = True
    # левая держит телефон, правая бьёт ладонью в плиту
    Pt = (Mt @ np.array([-0.050, 0.030, -0.070, 1]))[:3]
    m.ruka(1, Pt + np.array([-0.030, -0.050, -0.060]), [("стакан0", 1.0)], un(np.array([0.35, 0.40, 0.85])), un(np.array([-0.55, -0.75, 0.25])), None, (-0.85, -0.2, -0.35))
    ud = io_(t, UDL - 0.16, UDL)
    if t > UDL - 0.30:
        W = np.array([0.225, P - 0.020 - 0.20 * (1 - ud), 1.060 - 0.10 * (1 - ud)]) + np.array([0, 0.0, -0.006 * io_(t, UDL, DUR)])
        m.ruka(-1, W, [("press", 1.0)], un(np.array([-0.10, 0.10, 1.0])), un(np.array([0.0, -1.0, 0.10])), None, (0.85, -0.3, -0.35))
    m.v_scenu(ruki)
    sv = 1 - gas
    for Q in (X, F_, ruki):
        Q.light(tuple((Mt @ np.array([0, -0.16, 0.02, 1]))[:3]), "ff5c6c", 0.62, 1.15 * (0.25 + 0.75 * sv)), Q.light((0.25, -0.1, 1.55), "a8b8ff", 0.95, 0.50 * (0.3 + 0.7 * sv))
    ruki.light((0.0, P + 0.05, 1.95), "ffa080", 1.3, 0.9 * sv)
    kino.look(vin=0.46, con=0.18, sat=1.10, bloom=0.20)
    Zh.vkl((), (), (Ob.MAT["maks"]["kist"],))
    pk = Ob.holst(pl)
    pk.L = np.array([0.25, -0.55, 0.70])
    c_ = ((0, 0.7, 1.0), 1.2)
    ek = lambda c, w_, k_, *_: Sa.na_ekran(c, w_, k_, Mt @ S_(1.35), 0.0735, 0.1565, 390, 830, ekran112(n))
    return [Near((pl, X, v, c_), line=0.004, key=621), Near((pk, F_, v, c_, None, ek), line=0.0025, key=622), Near((pk, ruki, v, c_), line=0.005, key=623)]


# ------------------------------------------------------------ 28: снаружи
MUZ = [lum(c, 0.9) for c in ("ff5c8c", "ffc040", "58e0a0", "58b8ff")]
SIL = mat2("3c3454", "241e38", "100c1c", "06040c", "a898c8", "302848", hard=0, hiw=0.3, line=0.35)
KEP = mat2("ff9c40", "d8641c", "702c1c", "28100c", "ffe0a8", "b85c24", hard=0, hiw=0.4, line=0.35)
KOZHA = mat2("e8a888", "b87058", "5c3034", "281418", "ffdcc0", "a06450", hard=0, hiw=0.3, line=0.3)


VK = mat2("f8c4a4", "dc9880", "8c5868", "44283c", "fff0dc", "c88074", hard=0, hiw=0.25, line=0.30)
VKEP = mat2("5cd0c4", "2c9c9c", "18505c", "0c2830", "d8fff8", "2c8890", hard=0, hiw=0.25, line=0.35)
VZHIL = mat2("ffa848", "f07c20", "8c3c1c", "441c14", "ffe8c0", "d86c20", hard=0, hiw=0.2, line=0.35)
VSV = mat2("5c70b0", "384a88", "1c2450", "0c1028", "b8c8f8", "384a80", hard=0, hiw=0.1, line=0.30)
VUS = mat2("f4eef4", "ccc4d4", "7c7090", "3c3450", "ffffff", "b0a8c0", hard=0, hiw=0.2, line=0.35)
VNA = mat2("4c4868", "2c2844", "141024", "08060e", "c8c0f0", "2c2848", hard=0, hiw=0.8, line=0.30)
VSH = lum("f4f0ff", 0.25)


def voditel(X, M, t):
    """Человек за стеклом: плечи в оранжевом жилете, кепка надвинута на глаза, усы, большие наушники; кивает и барабанит по рулю."""
    k = 0.5 - 0.5 * cos(2 * pi * 2.1 * t)
    x0, z0 = -0.50, 2.215 - 0.020 * k
    a0 = rad_(4.0 * sin(2 * pi * 1.05 * t))  # голова качается с боку на бок
    g = Geo()

    def ob(cx, cz, rx, rz, ry, m, d, lo=-1.0, hi=1.0, gol=True):
        """Гладкая форма на лобовом: эллипсоид, прижатый к стеклу; lo…hi — какая часть по высоте."""
        if gol:
            dx, dz = cx - x0, cz - (z0 - 0.09)
            cx, cz = x0 + dx * cos(a0) + dz * sin(a0), z0 - 0.09 + dz * cos(a0) - dx * sin(a0)
        y0_ = float(Gr.lico(cx, cz)) + 0.42 * d + 0.012
        ry = 0.42 * ry
        f0, f1 = math.asin(lo), math.asin(hi)
        fz = lambda v: f0 + (f1 - f0) * v
        grid(g, lambda u, v: (cx + rx * np.cos(fz(v)) * np.cos(2 * pi * u), y0_ + ry * np.cos(fz(v)) * np.sin(2 * pi * u), cz + rz * np.sin(fz(v))), 36, 18, m, None, flip=False)

    # туловище и жилет
    ob(x0, 1.865, 0.255, 0.215, 0.050, VSV, 0.010, lo=-0.10, gol=False)
    ob(x0, 1.850, 0.205, 0.205, 0.066, VZHIL, 0.016, lo=-0.03, gol=False)
    ob(x0, 2.052, 0.052, 0.075, 0.050, VK, 0.034, gol=False)
    for s_ in (-1, 1):
        xs = [x0 + s_ * q for q in (0.085, 0.100, 0.108)]
        zs = [2.030, 1.95, 1.84]
        g.tube([(x, float(Gr.lico(x, z_)) + 0.046, z_) for x, z_ in zip(xs, zs)], 0.010, VSH, 8)
    # голова
    ob(x0, z0 - 0.010, 0.088, 0.118, 0.075, VK, 0.040)
    ob(x0, z0 + 0.020, 0.100, 0.105, 0.080, VKEP, 0.042, lo=0.18)  # кепка
    ob(x0, z0 + 0.034, 0.112, 0.017, 0.070, VKEP, 0.088)  # козырёк закрывает глаза
    ob(x0, z0 - 0.012, 0.021, 0.024, 0.030, VK, 0.112)
    for s_ in (-1, 1):
        ob(x0 + s_ * 0.026, z0 - 0.046 + 0.004 * k, 0.034, 0.016, 0.024, VUS, 0.108)
        ob(x0 + s_ * 0.100, z0 + 0.002, 0.026, 0.046, 0.050, VNA, 0.056)
    ob(x0, z0 - 0.078, 0.020, 0.005 + 0.007 * k, 0.020, VSV, 0.100)
    P = []
    for a in np.linspace(0.02 * pi, 0.98 * pi, 28):  # дужка наушников поверх кепки
        dx, dz = 0.108 * cos(a), 0.128 * sin(a) + 0.095
        x, z_ = x0 + dx * cos(a0) + dz * sin(a0), z0 - 0.09 + dz * cos(a0) - dx * sin(a0)
        P.append((x, float(Gr.lico(x, z_)) + 0.046, z_))
    g.tube(P, 0.011, VNA, 12)
    # руки на руле
    p = gorb(t % 0.476, 0.0, 0.24)
    for s_, h in ((-1, 0.030 * p), (1, 0.0)):
        P = N11.put_([(x0 + s_ * 0.205, 1.985), (x0 + s_ * 0.262, 1.915), (x0 + s_ * 0.245, 1.888), (x0 + s_ * 0.180, 1.940 + h)], 8)
        g.tube([(x, float(Gr.lico(x, z_)) + 0.024, z_) for x, z_ in P], 0.034, VSV, 16)
        ob(x0 + s_ * 0.165, 1.960 + h, 0.038, 0.032, 0.036, VK, 0.115, gol=False)
    g.tube([(x0 + 0.215 * cos(a), float(Gr.lico(x0, 1.90)) + 0.062, 1.800 + 0.150 * sin(a)) for a in np.linspace(0.10 * pi, 0.90 * pi, 28)], 0.014, VNA, 10)
    for i in range(9):  # магнитола мигает
        h = 0.020 + 0.075 * abs(sin(2.1 * pi * t * (1 + 0.13 * i) + i * 1.7))
        x = 0.16 + 0.050 * i
        g.box((x, float(Gr.lico(x, 1.92)) + 0.026, 1.875 + h / 2), (0.034, 0.004, h), MUZ[i % 4])
    X.add(g.done(), M)


def s28(t):
    """Тихий двор на рассвете: мусоровоз целиком, потом кабина — водитель кивает радио. Из кузова глухие удары."""
    init()
    f02.init()
    n = t - T28
    q = io_(n, 0.45, 1.25)
    ud = sum(gorb(n, a, a + 0.14) for a in (0.40, 0.66, 1.42, 1.68, 2.10))
    x0, y0 = 1.2, 60.0
    O = lambda x, y, z_: np.array([x0 + x, y0 + y, z_])
    v = (vlerp(O(-3.3, 7.4, 1.95), O(-1.05, 2.75, 2.24), q), vlerp(O(-0.10, -1.2, 1.62), O(-0.30, -0.2, 1.84), q), mix(50.0, 41.0, q), 0.0)
    X, pl, ov = f02.ulica_u(t, y0, v, True)
    Y = Heap()
    M = T_(x0, y0, 0.018 * ud) @ R_("y", 0.45 * ud)
    Gr.gruz(Y, M, t), voditel(Y, M, t)
    Y.light(tuple(O(-2.5, 4.0, 3.4)), "ffd0a0", 6.0, 0.55), Y.light(tuple(O(0.4, 1.2, 1.9)), "ff80b0", 1.6, 0.35)
    kino.look(vin=0.30, con=0.12, sat=1.06, bloom=0.22)
    c_ = (tuple(O(0, -1.5, 1.6)), 4.0)
    w = cam(v)

    def noty(c, *_):
        """Песня из кабины: ноты вылетают из магнитолы и плывут вверх."""
        for i in range(7):
            u = (n - 0.34 * i) / 1.25
            if not 0 < u < 1:
                continue
            p = O(0.30 + 0.16 * sin(5 * u + 1.7 * i) + 0.10 * i % 0.4, 0.45 + 0.25 * u, 2.02 + 0.85 * u)
            d = w.R @ (p - w.E)
            if d[2] < 0.2:
                continue
            m = 1080 * w.F / w.W / d[2]
            a = min(1, 6 * u, 3.2 * (1 - u))
            c.save(), c.translate(540 + m * d[0], 960 - m * d[1]), c.scale(m * 0.0020, m * 0.0020), c.rotate(16 * sin(6 * u + i))
            for dx, col, k in ((4, "1c1038", 0.55), (0, ("ffe060", "ff8cc0", "8ce8ff")[i % 3], 1.0)):
                P = pt(col, a * k)
                c.drawPath(ell(-16 + dx, 34 + dx, 21, 15), P), c.drawPath(ell(40 + dx, 24 + dx, 21, 15), P)
                c.drawRect(skia.Rect.MakeXYWH(-2 + dx, -44 + dx, 8, 78), P), c.drawRect(skia.Rect.MakeXYWH(54 + dx, -54 + dx, 8, 78), P)
                c.drawPath(kit.poly([(-2 + dx, -46 + dx), (62 + dx, -58 + dx), (62 + dx, -36 + dx), (-2 + dx, -24 + dx)]), P)
            c.restore()

    return [Far((pl, X, v, ((x0, y0 - 20, 3), 26.0)), soft=2.2, over=ov), Near((pl, Y, v, c_), line=0.007, key=631), noty]


s26.build = s27.build = s28.build = s29.build = init
SHOTS = [(s26, 0.0, None), (s27, T27, None), (s28, T28, None), (s29, T29, None)]
TITLES = []


def top(c, t):
    if T27 - 0.10 < t < T27 + 0.42:  # темно, потом веки
        k = 1 - io_(t, T27 + 0.10, T27 + 0.42)
        c.drawPaint(pt("04040c", k if t >= T27 else io_(t, T27 - 0.10, T27)))
    if t > GAS - 0.35:
        c.drawPaint(pt("04040c", 0.97 * io_(t, GAS + 0.02, DUR - 0.06)))
