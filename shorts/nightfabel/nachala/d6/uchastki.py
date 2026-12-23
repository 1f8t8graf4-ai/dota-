"""Три участка рядом: поле, ферма, полигон. На каждое слово домик встаёт на свой: трактор буксует и брызгает грязью, корова облизывает стену, танк наводит ствол и давит домик под счёт 3-2-1.

Слова — uchastki.txt; время слов по расчёту: python vremya.py uchastki.txt slova.json. Кадр: python ../d5/go.py кадр uchastki 4.0 f.png 0.4
"""
from baza import *
import n1, pole, tankr, zem
from base import DUST

NX = 0.0
D1, D2, D3 = at("поле,") + 0.10, at("ферма") + 0.10, at("танковый") + 0.12  # домик коснулся земли
QU = at("На каком")
T3, T2, T1 = at("Три, два, один"), at("два, один"), SL[find("два, один")[1]][1]
OUT = at("Правильно") + 0.28  # под танком темно
UP = (at("дом?") + 0.02, T3 + 0.12)  # верхние полосы уезжают, камера облетает домик
B1, B2, BX1, BX2, FULL = n1.B1, n1.B2, n1.BX1, n1.BX2, n1.FULL
C1 = ((1.35, -3.1, 1.34), (0.55, 8, 1.02), 50)
C2 = ((0.0, -4.6, 1.06), (0.25, 8, 1.70), 50)
C3 = ((-4.25, -15.2, 2.45), (-3.85, 0, 4.50), 52.3)
R = tankr.R
HX, HY = R.HX, R.HY
G1, G2 = (3.05, 8.1, 0.0), (1.78, 3.05, 0.0)
K1, K2 = 0.80 * 0.93, 0.80 * 0.80  # размер домика на участках
MUD = mat2("8a5a3c", "64402c", "3a2224", "1c1016", "d8a070", "7a4c38", hard=0, hiw=0.8, line=0.5)
MUDD = mat2("5c3c2c", "452c24", "2a1a1e", "140c12", "b88a68", "5a3a30", hard=0, hiw=0.9, line=0.5)
TNG = mat2("ff9aa0", "ec6c7c", "a03c58", "5a1c34", "ffd8d8", "ff8a90", hard=0, hiw=0.8, line=0.6)
TYRE = pole.TRD
_D = {}


def tractor2():
    """Прежний трактор, но колёса отдельно: кузов, заднее колесо, переднее колесо (ось вдоль x, середина в нуле)."""
    g = Geo()
    TRR, TRD, SKYB, WARM, HEAD = pole.TRR, pole.TRD, pole.SKYB, pole.WARM, pole.HEAD
    g.box((0, -1.05, 1.30), (0.92, 2.0, 0.78), TRR, ch=0.10)
    g.box((0, -1.05, 1.10), (0.95, 1.7, 0.10), pole.SKYB, ch=0.02)
    for i in range(5):  # решётка капота сбоку
        for s in (-1, 1):
            g.box((s * 0.465, -1.55 + i * 0.16, 1.34), (0.02, 0.09, 0.34), TRD)
    g.box((0, -2.08, 1.22), (0.70, 0.08, 0.60), TRD)
    for i in range(4):
        g.box((0, -2.13, 1.02 + i * 0.13), (0.62, 0.04, 0.05), SKYB)
    g.box((0, 0.65, 1.05), (1.25, 1.5, 0.34), TRD)
    g.box((0, 0.62, 2.12), (1.36, 1.36, 1.44), WARM)
    for a in (-1, 1):
        for b in (-1, 1):
            g.box((a * 0.68, 0.62 + b * 0.68, 2.12), (0.12, 0.12, 1.50), TRR)
        g.box((a * 0.69, 0.62, 1.52), (0.08, 1.36, 0.34), TRR)
        g.box((a * 0.69, 0.30, 2.30), (0.05, 0.05, 1.2), TRR)
    g.box((0, -0.07, 1.52), (1.36, 0.08, 0.34), TRR)
    g.box((0, 0.62, 2.92), (1.62, 1.66, 0.16), TRR, ch=0.05)
    # водитель: кепка, голова, плечи — тенью на боковых стёклах
    for s in (-1, 1):
        for P in ([(0.28, 1.70), (0.98, 1.70), (0.92, 2.04), (0.74, 2.16), (0.50, 2.16), (0.32, 2.04)], [(0.62 + 0.15 * cos(t), 2.33 + 0.19 * sin(t)) for t in np.arange(14) / 14 * 2 * pi], [(0.26, 2.41), (0.78, 2.41), (0.76, 2.52), (0.70, 2.58), (0.50, 2.58), (0.46, 2.46), (0.26, 2.45)], [(-0.02, 1.98), (0.40, 1.86), (0.40, 1.94), (-0.02, 2.06)]):
            g.face([(s * 0.685, a, b) for a, b in P], TRD)
    g.lathe([(0.06, 1.6), (0.06, 2.6), (0.08, 2.6), (0.08, 2.72), (0.04, 2.72)], SKYB, T_(0.32, -1.3, 0), 10)
    for s in (-1, 1):
        g.box((s * 0.86, 0.85, 2.03), (0.52, 1.7, 0.08), TRR, ch=0.03)
        g.box((s * 0.86, 1.68, 1.86), (0.52, 0.08, 0.38), TRR, ch=0.03)
        g.box((s * 0.86, 0.02, 1.86), (0.52, 0.08, 0.38), TRR, ch=0.03)
        g.lathe([(0, 0), (0.15, 0.0), (0.15, 0.06), (0, 0.06)], HEAD, T_(s * 0.24, -2.14, 1.44) @ R_("x", 90), 14)
        g.box((s * 0.5, 0.0, 2.98), (0.22, 0.14, 0.14), HEAD)
    W_ = []
    for r, w in ((0.95, 0.46), (0.55, 0.32)):
        q = Geo()
        M = R_("y", 90)
        q.lathe([(r * 0.60, -w / 2 + 0.05), (r * 0.94, -w / 2), (r * 0.985, -w / 2 + 0.06), (r * 0.985, w / 2 - 0.06), (r * 0.94, w / 2), (r * 0.60, w / 2 - 0.05)], TYRE, M, 30)
        for s in (-1, 1):
            q.lathe([(r * 0.62, s * (w / 2 - 0.05)), (r * 0.56, s * (w / 2 - 0.02)), (r * 0.50, s * (w / 2 - 0.09)), (0.14, s * (w / 2 - 0.12)), (0.11, s * (w / 2 + 0.02)), (0, s * (w / 2 + 0.02))], pole.YEL, M, 24)
            for i in range(5):  # дырки в диске: видно, что колесо крутится
                a = i * 2 * pi / 5
                q.lathe([(r * 0.105, 0), (0, 0.004)], TRD, M @ T_(r * 0.34 * cos(a), r * 0.34 * sin(a), s * (w / 2 - 0.086)) @ (np.eye(4) if s > 0 else R_("x", 180)), 12)
        n = 16 if r > 0.8 else 12
        for i in range(n):
            t = i * 2 * pi / n
            for s in (-1, 1):
                q.box((0, 0, 0), (0.10, 0.10, w * 0.56), TYRE, M @ R_("z", math.degrees(t) + s * 4) @ T_(r + 0.005, 0, s * w * 0.23) @ R_("x", s * 24))
        W_.append(q.done())
    return g.done(), W_[0], W_[1]


def cutout(g, x0, x1, y0, y1):
    """Скошенное место: убрать всё, что растёт в прямоугольнике."""
    c = g["V"][g["T"]].mean(1)
    ok = ~((c[:, 0] > x0) & (c[:, 0] < x1) & (c[:, 1] > y0) & (c[:, 1] < y1))
    return dict(g, T=g["T"][ok], G=g["G"][ok])


def init():
    if _D:
        return _D
    n1.build() if hasattr(n1, "build") else None
    d = zem.field()
    _D["tr"] = tractor2()
    cl_ = (2.0, 6.2, -2.0, 10.4)
    _D["rows"] = cutout(d["rows"], *cl_)
    _D["ears"] = [cutout(e, *cl_) for e in d["ears"]]
    g = Geo()  # стерня
    q = rnd(6)
    for _ in range(900):
        x, y = q.uniform(2.2, 6.1), q.uniform(-1.0, 10.3)
        g.face([(x - 0.012, y, 0), (x + 0.012, y, 0), (x + q.uniform(-0.03, 0.03), y, q.uniform(0.05, 0.14))], zem.W1)
    a = np.arange(26) / 26 * 2 * pi  # раскисшая колея
    for x, y, rx, ry, m in ((0.15, 9.2, 1.5, 0.62, MUDD), (-1.3, 8.2, 0.9, 0.34, MUDD), (0.7, 9.0, 0.8, 0.30, MUD)):
        g.face([(x + rx * cos(t) * (1 + 0.10 * sin(3 * t)), y + ry * sin(t) * (1 + 0.12 * cos(4 * t)), 0.012 if m == MUDD else 0.018) for t in a], m)
    _D["mud"] = g.done()
    zem.farm()
    _D["house"] = tankr.init()["P"]["house"]
    return _D


def fallz(t, t0, h=5.0):
    """Домик падает сверху: высота и сжатие от удара."""
    if t < t0:
        return h * (1 - in_(t, t0 - 0.30, t0, 2.0)), 0.0
    return 0.10 * abs(sin((t - t0) * 17)) * exp(-(t - t0) * 9), 0.9 * spring(t, t0, 34, 9)


def house(X, t, t0, p, k, yaw, sw=0.0, h=5.0):
    if t < t0 - 0.30:
        return None
    z, sq = fallz(t, t0, h)
    M = T_(p[0], p[1], p[2] + z) @ R_("z", yaw) @ R_("y", sw) @ S_(k) @ S_(1 + 0.10 * sq, 1 + 0.10 * sq, 1 - 0.13 * sq)
    X.add(_D["house"], M)
    return M


TRM = T_(-0.75, 8.75, 0.0) @ R_("z", -62) @ S_(1.08)


def w1(t):
    d, z = init(), zem.field()
    X = Heap()
    X.add(z["fix"]).add(_D["rows"], None, zem.WDAY).add(_D["mud"])
    for e in _D["ears"]:
        X.add(e, None, zem.WDAY, V=pole.wave(e, t))
    body, big, small = _D["tr"]
    go_ = io_(t, D1 - 0.25, D1 + 0.10)  # газ
    j = 0.35 + 0.65 * go_
    M = TRM @ T_(0, 0.05 * sin(t * 9) * go_, 0.02 + 0.022 * j * sin(t * 47)) @ R_("y", 0.9 * j * sin(t * 31)) @ R_("x", -1.6 * go_ + 0.6 * j * sin(t * 23))
    X.add(body, M)
    a = -(200 * t + 1150 * max(0.0, t - D1 + 0.12) * go_)
    for s in (-1, 1):
        X.add(big, M @ T_(s * 0.86, 0.85, 0.95 - 0.10 * go_) @ R_("x", a))
        X.add(small, M @ T_(s * 0.66, -1.55, 0.55) @ R_("x", a * 0.12))
    # дым из трубы
    for i in range(7):
        u = (t * 1.7 + i / 7) % 1.0
        p = (M @ np.array([0.32, -1.3, 2.78, 1]))[:3]
        X.ball(z_smoke, p + np.array([0.35 * u + 0.1 * sin(i * 2.1), 0.1 * u, 0.95 * u]), (0.07 + 0.17 * u) * (1 - u) ** 0.5 * (0.6 + 0.4 * go_))
    sw = 1.6 * sin(t * 21) * io_(t, D1 + 0.2, D1 + 0.4) * (1 - 0.5 * io_(t, D2, D2 + 0.4))
    H = house(X, t, D1, G1, K1, -14, sw)
    if D1 - 0.05 < t < D1 + 0.8:
        n1.poof(X, G1, t, D1, zem.STRAW, 0.95, 16, 3)
    # грязь из-под задних колёс: дугой в домик
    q = rnd(21)
    for i in range(150):
        t0 = D1 + 0.02 + i * 0.022 + q.uniform(0, 0.02)
        s = 1 if i % 2 else -1
        u = t - t0
        v = np.array([q.uniform(4.0, 6.6), q.uniform(-1.9, 0.6), q.uniform(3.4, 6.2)])
        c = (M @ np.array([s * 0.86, 1.55, 0.35, 1]))[:3]
        r = q.uniform(0.035, 0.105)
        # до стены домика летит, дальше прилипает
        tw = (G1[0] - 1.30 * K1 / 0.8 - c[0] + q.uniform(-0.1, 0.9)) / v[0]
        if u <= 0:
            continue
        p = c + v * u + np.array([0, 0, -4.9 * u * u])
        if u < tw and p[2] > 0.02:
            X.ball(MUD if i % 3 else MUDD, p, r * min(1, u / 0.05))
    if H is not None:  # пятна на стене и крыше
        for i in range(46):
            t0 = D1 + 0.34 + i * 0.036 + q.uniform(0, 0.03)
            k = back(t, t0, t0 + 0.10, 2.2) if t > t0 else 0
            side = i % 3 == 0
            y, zz = q.uniform(-1.25, 1.25), q.uniform(0.35, 2.3)
            r = q.uniform(0.10, 0.30)
            p = np.array([-1.50 + 0.55 * r, y, zz, 1]) if not side else np.array([q.uniform(-1.4, 0.3), -1.36 + 0.55 * r, zz, 1])
            if k > 0:
                p = (H @ p)[:3]
                X.ball(MUD if i % 4 else MUDD, p, r * k * K1)
                if i % 5 == 0:
                    X.ball(MUD, p - np.array([0, 0, 0.16 * k + 0.05 * min(1.5, max(0, t - t0))]), r * k * K1 * 0.55)
    near = [(0.18 + 0.075 * i + 0.03 * sin(i * 5.1), -1.10 + 0.05 * sin(i * 3.3), 0.20, 0.80 + 0.12 * sin(i * 2.7), -10 + 7 * sin(i * 1.7), 50 * i) for i in range(8)] + [(2.02 + 0.08 * i, -1.05 + 0.05 * sin(i * 4.3), 0.20, 0.72 + 0.10 * sin(i * 3.1), 6 + 7 * sin(i * 2.3), 70 * i) for i in range(4)]
    for i, (x, y_, zz, s, a_, r) in enumerate(near):
        w = 5.0 * sin(t * 2.6 - x * 0.9 + y_ * 0.7) + 2.2 * sin(t * 5.1 + i)
        X.add(z["ear"], T_(x, y_, zz) @ R_("y", a_ + w) @ R_("x", 0.4 * w) @ R_("z", r) @ S_(s))
    sh = shake(t, [(D1, 0.035, 3.5)])
    return z["pl"], X, (np.array(C1[0]) + sh, np.array(C1[1]) + sh * 2, C1[2]), ((1.6, 6.0, 0), 11.0), None, None


z_smoke = n1.SMOKE if hasattr(n1, "SMOKE") else DUST


def tongue(u, L=0.34):
    """Язык: лента из пасти, u — изгиб вверх −1…1."""
    g = Geo()
    n = 9
    P, W_ = [], []
    for i in range(n):
        s = i / (n - 1)
        P.append(np.array([-L * s, 0, -0.10 * s * (1 - s) + 0.20 * u * s * s]))
        W_.append(0.052 * (1 - 0.25 * s) if s < 0.85 else 0.034)
    for i in range(n - 1):
        a, b, wa, wb = P[i], P[i + 1], W_[i], W_[i + 1]
        for dz, sg in ((0.016, 1), (-0.004, -1)):
            f = [(a[0], -wa, a[2] + dz), (a[0], wa, a[2] + dz), (b[0], wb, b[2] + dz), (b[0], -wb, b[2] + dz)]
            g.face(f if sg < 0 else f[::-1], TNG)
        for s in (-1, 1):
            f = [(a[0], s * wa, a[2] - 0.004), (b[0], s * wb, b[2] - 0.004), (b[0], s * wb, b[2] + 0.016), (a[0], s * wa, a[2] + 0.016)]
            g.face(f if s > 0 else f[::-1], TNG)
    return g.done()


def w2(t):
    d, z = init(), zem.farm()
    X = Heap()
    X.add(z["fix"]).add(z["farm"], zem.FARM)
    lick0 = D2 + 0.30
    ph = (t - lick0) * 2 * pi * 1.45  # один «лизь» ≈ 0,7 с
    on = io_(t, D2 + 0.02, lick0)
    up = -cos(ph) if t > lick0 else -1.0
    sw = 1.5 * on * max(0.0, sin(ph)) * (t > lick0)
    house(X, t, D2, G2, K2, 12, sw)
    if D2 - 0.05 < t < D2 + 0.8:
        n1.poof(X, G2, t, D2, DUST, 0.75, 14, 5)
    # корова слева от домика, вся на своём участке
    x = -1.62 + 0.24 * on
    M = T_(x, 3.72, 0) @ R_("z", 176 + 2 * sin(t * 1.3)) @ S_(1.06)
    X.add(z["cow"], M @ T_(0, 0, 0.008 * sin(t * 2.2)))
    nod = 16 * (1 - on) + on * (6 - 13 * up)
    H = M @ T_(-1.02, 0, 1.42) @ R_("z", (-26 + 6 * sin(t * 1.1)) * (1 - on) + 4 * on) @ R_("y", -nod * -1)
    X.add(z["head"], H)
    op = 0.10 * on
    J = H @ T_(0, 0.018 * sin(t * 9) * (1 - on), -0.010 - 0.016 * (0.5 + 0.5 * sin(t * 9 + 1.2)) * (1 - on) - 0.055 * on)
    X.add(z["jaw"], J)
    if on > 0.05:
        X.add(tongue(0.9 * sin(ph - 0.6) if t > lick0 else -0.4, 0.30 * on + 0.02), H @ T_(-0.66, 0, -0.285) @ R_("y", 14 - 16 * up))
    # вторая корова вдалеке
    M = T_(-3.9, 7.6, 0) @ R_("z", 20) @ S_(1.0)
    X.add(z["cow"], M)
    H = M @ T_(-1.02, 0, 1.42) @ R_("z", 8 * sin(t)) @ R_("y", 34)
    X.add(z["head"], H).add(z["jaw"], H)
    sh = shake(t, [(D2, 0.03, 3.5)])
    return z["pl"], X, (np.array(C2[0]) + sh, np.array(C2[1]) + sh * 2, C2[2]), ((0.3, 4, 0), 10.0), None, None


FRK = [(0.0, 160.0), (T3 - 0.10, 160.0), (T3 + 0.05, 166.5), (T2 + 0.02, 172.0), (T1 + 0.02, 177.2), (T1 + (OUT - T1) * 0.55, 188.0), (OUT, 206.0)]


def dust(t0, x, y, c, w, t, seed):
    """Клубы кольцом: t0 — секунда удара."""
    B, K = [], []
    q = rnd(seed)
    for i in range(c):
        a, r0, u, z = q.uniform(0, 6.283), q.uniform(0.16, 0.44), q.uniform(11, 21), q.uniform(0.02, 0.10)
        f = (t - t0) * 30 - q.uniform(0, 1.2)
        if f <= 0:
            continue
        k = 1 - exp(-f / 3.6)
        B.append((x + cos(a) * (1.1 + w * k), y + sin(a) * (1.1 + w * k), 0.12 + z * f, r0 * (0.4 + R.out(f, 0, 5)) * (1 - R.io_(f, u * 0.4, u)) * (1.35 if c > 25 else 1), x + 0.6 * cos(a) * (1.1 + w * k), y + 0.6 * sin(a) * (1.1 + w * k), 0.42))
        K.append(R.DUST if hasattr(R, "DUST") else DUST)
    return B, K


def w3(t):
    init()
    f = key1(t, FRK)
    q = tankr.init()
    # башня: смотрит в сторону, на «танковый полигон» наводится на домик
    aim = io_(t, D3 + 0.12, D3 + 0.72)
    th = -34 * (1 - aim) + 9 * aim * (1 - io_(f, 160, 173)) + 1.6 * spring(t, D3 + 0.72, 30, 9)
    el = 6.0 * (1 - aim) - 3.0 * aim * (1 - io_(f, 160, 170))
    z, sq = fallz(t, D3, 9.0)
    if t < D3 - 0.30:
        z = -90.0
    cr = io_(f, 176, 180.5)
    p = np.array([HX, HY, z])
    HM = T_(*p) @ R_("z", -50) @ S_(0.80) @ S_((1 + 0.22 * cr) * (1 + 0.1 * sq), (1 + 0.22 * cr) * (1 + 0.1 * sq), (1 - 0.87 * cr) * (1 - 0.13 * sq))
    keep = R.aim3, R.house_m, R.hand_m, R.tank_m
    tm = R.tank_m(f) if f > 160.01 else (T_(0, 0, 0.018 * sin(t * 80) * io_(t, D3 - 0.4, D3)) , 0.0)
    R.aim3, R.house_m, R.hand_m, R.tank_m = (lambda _: (th, el, 0.0)), (lambda _: (HM, (HX, HY, max(z, 0.0)), 0.0)), (lambda _: (T_(0, 0, -90), 0.0)), (lambda _: tm)
    try:
        V, N, mz, dr, lamp, so = R.pose(max(f, 160.0))
    finally:
        R.aim3, R.house_m, R.hand_m, R.tank_m = keep
    B, K = [], []
    for a in ((D3, HX, HY, 26, 2.0, 31), (key_inv(177.0), HX + 1.0, HY, 32, 2.6, 33)):
        if a[0] - 0.02 < t < a[0] + 0.9:
            b, k = dust(*a[:5], t, a[5])
            B, K = B + b, K + k
    pl = Place.__new__(Place)
    pl.__dict__.update(q["pl"].__dict__)
    pl.soot = np.zeros(4)
    v = tankr.cam(max(f, 166.0))
    u = 1 - io_(t, UP[0], UP[1] + 0.10)
    if u > 0:
        # облёт вокруг домика, а не сквозь него
        a0, a1 = np.array(C3[0]), np.array(v[0])
        c = np.array([HX, HY, 0])
        ang0, ang1 = math.atan2(*(a0 - c)[[1, 0]]), math.atan2(*(a1 - c)[[1, 0]])
        ang1 = ang1 - 2 * pi if ang1 - ang0 > pi else ang1 + 2 * pi if ang1 - ang0 < -pi else ang1
        r0, r1 = np.hypot(*(a0 - c)[:2]), np.hypot(*(a1 - c)[:2])
        g, r = mix(ang1, ang0, u), mix(r1, r0, u)
        E = np.array([c[0] + r * cos(g), c[1] + r * sin(g), mix(a1[2], a0[2], u)])
        v = (E, vlerp(v[1], C3[1], u), mix(v[2], C3[2], u), v[3] * (1 - u))
    sh = shake(t, [(D3, 0.05, 3.5), (T1, 0.10, 5.0)])
    v = (np.asarray(v[0]) + sh * 0.4, np.asarray(v[1]) + sh, *v[2:])
    ex = [(n1.belly(), tm[0])] if f > 184 else []

    def over(c, view_, k_):
        if f > 197:
            c.drawRect(skia.Rect.MakeWH(4000, 4000), pt("070d26", io_(f, 197, 206) * 0.97))

    return pl, tankr.Pile(V, N, q["S"], B, K, ex), v, ((-5.0, -0.5, 0), 14.0), lamp, over


def key_inv(f):
    """Секунда, когда прежний счёт дошёл до кадра f."""
    g = np.linspace(T3 - 0.1, OUT, 200)
    return float(np.interp(f, [key1(x, FRK) for x in g], g))


def rise(t):
    return 1130 * io_(t, *UP) ** 1.15


def strips(t):
    dy = rise(t)
    s = dy / H
    L = []
    if dy < 575:
        L.append(Layer(w1(t), (0, BX1[1] - s, 1, BX1[3] - s), [(-20, -400), (1100, -400), (1100, B1[1] - dy), (-20, B1[0] - dy)], (), key=1))
    if dy < 1110:
        L.append(Layer(w2(t), (0, BX2[1] - s, 1, BX2[3] - s), [(-20, B1[0] - dy), (1100, B1[1] - dy), (1100, B2[1] - dy), (-20, B2[0] - dy)], (), key=2))
    L.append(Layer(w3(t), FULL, [(-20, B2[0] - dy), (1100, B2[1] - dy), (1100, 1950), (-20, 1950)] if dy < 1110 else None, (), S=2048, key=3))

    def line(c):
        for b in (B1, B2):
            y0, y1 = b[0] - dy, b[1] - dy
            c.drawPath(poly([(-20, y0 - 9), (1100, y1 - 9), (1100, y1 + 9), (-20, y0 + 9)]), pt("ffffff"))

    if dy < 1110:
        L.append(line)
    return L


strips.build = init


def still():
    """Первый кадр участков картинкой."""
    f = os.path.join(os.environ.get("KESH", "/tmp"), f"uchastki-{NX:.3f}-{int(os.path.getmtime(__file__))}.npy")
    if not os.path.exists(f):
        init()
        im = go.paint(NX, strips, 1.0, 9).astype("u1")[..., ::-1]
        np.save(f, np.ascontiguousarray(im))
    return np.load(f)


WRD = (D1 - 0.06, D2 - 0.06, D3 - 0.06)
QP = (at("каком"), at("нельзя"), at("ставить"))


def top(c, t):
    if not NX <= t < OUT:
        return
    dy = rise(t)
    for i, (y, a) in enumerate(((150, WRD[0]), (648, WRD[1]), (1282, WRD[2]))):
        k = back(t, NX + 0.06 + 0.10 * i, NX + 0.30 + 0.10 * i, 1.9)
        k *= 1 + 0.20 * max(0.0, 1 - abs(t - QP[i] - 0.12) / 0.20) + 0.16 * max(0.0, 1 - abs(t - a - 0.12) / 0.16)
        if y - dy < -90 or k < 0.02:
            continue
        o = 1 - io_(t, UP[0], UP[0] + 0.25) if i == 2 else 1.0
        n1.badge(c, i + 1, 94, y - (dy if i < 2 else 0), k * o)
        z = back(t, a, a + 0.22, 1.7) * o
        if z > 0.02:
            s = ("ПОЛЕ", "ФЕРМА", "ПОЛИГОН")[i]
            c.save()
            c.translate(176 - 30 * (1 - z), y - (dy if i < 2 else 0))
            c.scale(z, z)
            w = lwid(s, 40, BLACK()) + 56
            c.drawPath(rr(0, -39, w, 78, 20), pt("0d1220", 0.45, blur=7))
            c.drawPath(rr(0, -42, w, 78, 20), pt("ffffff"))
            lab(c, s, 28, -3, 40, BLACK(), pt("1b2350"), 0)
            c.restore()
    TK = (T3, T2, T1)
    for i, a in enumerate(TK):  # 3 · 2 · 1
        e = TK[i + 1] if i < 2 else to("два, один") + 0.10
        if a - 0.03 <= t < e - 0.03:
            u = cl((t - a) / (e - a))
            k = 1.0 + 0.55 * (1 - cl((t - a + 0.03) / 0.14)) ** 2
            c.save()
            c.translate(540, 332)
            c.scale(k, k)
            c.drawPath(ell(0, 0, 168, 168), pt("0d1220", 0.55))
            c.drawPath(ell(0, 0, 150, 150), pt("ffffff", 0.28, 20))
            c.drawPath(n1.arc(0, 0, 150, -90, 360 * (1 - u)), pt("ff3b45", 1, 20, cap=1))
            n1.num(c, str(3 - i), 176)
            c.restore()


SHOTS = [(strips, NX, None)]
DUR = OUT
if __name__ == "__main__":
    pass
