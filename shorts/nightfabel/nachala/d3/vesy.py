"""Весы в ночном кабинете: коромысло, две чаши на цепях, круглая шкала. Единицы как у стола; 1 — около 12 см. Лист, сумка и «жизнь» кладутся на чаши."""
from lib import *
import bag, stol, wheels
from towers import sign3

ARM, HB, RP, HP = 4.55, 13.2, 2.75, 3.2  # плечо, высота коромысла, радиус чаши, где чаша в покое
ZD, RD = 8.6, 2.35  # середина и радиус шкалы
YB = 5.0  # где стоят весы
BR = mat2("ffe08c", "dda33e", "7a4a2c", "2c1a20", "fffbe0", "e8a850", hard=0, hiw=1.0)
BRD = mat2("d8a048", "9c6a30", "4c2c28", "1c1018", "ffe8a8", "b07838", hard=0, hiw=0.8)
WD = mat2("8a4a34", "5e2e2c", "2c1424", "14080f", "ffc09a", "84404a", hiw=0.7)
FACEC = mat2("ffffff", "f0e8dc", "8a7ea8", "3a2f5c", "ffffff", "ffd8a0", tex=1, line=0.3, hiw=0)
REDN = lum("ff3b30", 0.25)
CHN = mat2("ffd878", "c88f38", "6a4230", "2c1a20", "fffbe0", "d89a48", line=0.4, hiw=0.6)
TWR = lum("ffffff", 0.30, tex=1)
TWS = mat2("6a86d0", "42589c", "1c2856", "0a1030", "c8d8ff", "5a78c0", hiw=0.6)
LEAT = mat2("6a4a62", "46304e", "1c1230", "0c0818", "ffd8b0", "7a5470", hard=0, hiw=1.0)
STUD = mat2("ffe08c", "dda33e", "7a4a2c", "2c1a20", "fffbe0", "e8a850", hiw=0.9)
PAPS = mat2("fff8ea", "f4e8d4", "9a8cb4", "4d3a5c", "ffffff", "ffc8a0", tex=1, hiw=0.4)
BILLM = mat2("e4f4cc", "bcd8a4", "5c8a80", "2c4c50", "ffffff", "9cc8a8", tex=1, hiw=0.4)
VEL = mat2("8a2c50", "5e1c3e", "2a0c28", "140618", "f090a8", "8a3454", hiw=0.5)
PLQ = mat2("b8303c", "8a1f34", "3c1230", "1c0818", "ffb8a0", "c04450", hiw=0.7)
KB = 8.0  # во сколько раз сумка больше своих метров
WS, HS = 3.3, 4.66  # лист


def dial(c):
    """Шкала 0…10 кг, круг радиусом 100."""
    c.translate(100, 100)
    c.drawCircle(0, 0, 99, pt("2a2348"))
    c.drawCircle(0, 0, 97, pt(sh=lin(-60, -90, 60, 90, ["fffdf2", "f4e6cc"])))
    P = skia.Path()
    P.addArc(skia.Rect.MakeLTRB(-88, -88, 88, 88), 150, 240)
    c.drawPath(P, pt("d8443c", 1, 9, cap=False))
    for i in range(51):
        a = rad_(-120 + 240 * i / 50)
        big = i % 5 == 0
        r0, r1 = 80, 66 if big else 73
        c.drawLine(r0 * sin(a), -r0 * cos(a), r1 * sin(a), -r1 * cos(a), pt("2a2348", 1, 3.0 if big else 1.3, cap=False))
    for v in range(0, 11, 2):
        a = rad_(-120 + 24 * v)
        lab(c, str(v), 51 * sin(a), -51 * cos(a), 13.5, BLACK(), pt("2a2348"))
    lab(c, "КГ", 0, 44, 15, BLACK(), pt("d8443c"))


def mini(c):
    """Окна маленькой башни 26 на 92."""
    c.drawRect(skia.Rect.MakeWH(26, 92), pt("1c2c66"))
    q = rnd(12)
    for i in range(6):
        for j in range(23):
            c.drawRect(skia.Rect.MakeXYWH(0.9 + i * 4.2, 1.0 + j * 3.95, 3.2, 2.7), pt(("ffd98a", "ffc65c", "8fc4ff", "2c4488", "34509a", "fff0c0")[q.integers(0, 6)]))


def drawings(tx):
    tx.add("dial", 200, 200, dial, 3.4)
    tx.add("mini", 26, 92, mini, 9.0)
    bag.drawings(tx)
    wheels.drawings(tx)
    tx.add("goldg", 4, 40, lambda c: c.drawRect(skia.Rect.MakeLTRB(-1, -1, 5, 41), pt(sh=lin(0, 0, 0, 40, ["fffbe6", "ffe79a", "ffc850", "ff9e38"], [0, 0.35, 0.7, 1]))), 12)


_V = {}


def init(cards):
    d = stol.init(cards, drawings)
    if _V:
        return d
    tx = d["tx"]
    V = _V
    g = Geo()  # подставка и колонна
    g.box((0, YB, 0.32), (6.6, 3.6, 0.64), WD, ch=0.16)
    g.box((0, YB, 0.72), (5.6, 2.9, 0.18), BRD, ch=0.06)
    C = T_(0, YB, 0)
    g.lathe([(1.15, 0.80), (1.05, 1.05), (0.62, 1.35), (0.50, 1.9), (0.42, 2.6), (0.60, 2.75), (0.60, 2.95), (0.36, 3.15), (0.32, 5.6), (0.44, 5.9), (0.44, 6.2)], BR, C, 28)
    g.lathe([(0.34, 10.8), (0.30, 12.3), (0.46, 12.5), (0.46, 12.7), (0.28, 12.85), (0.22, 13.5), (0.42, 13.8), (0.36, 14.2), (0.12, 14.5), (0.05, 15.1), (0, 15.15)], BR, C, 24)
    D_ = T_(0, YB, ZD) @ R_("x", 90)  # барабан шкалы: ось к зрителю
    g.lathe([(RD * 0.98, -0.5), (RD + 0.18, -0.42), (RD + 0.24, 0.0), (RD + 0.24, 0.42), (RD + 0.12, 0.60), (RD * 0.985, 0.60), (RD * 0.985, 0.50)], BR, D_, 56)
    g.lathe([(0, -0.5), (RD, -0.5)], BRD, D_, 40)
    V["stand"] = g.done()
    g = Geo()
    a = np.arange(56) / 56 * 2 * pi
    g.face([(RD * cos(t), YB - 0.52, ZD + RD * sin(t)) for t in a], FACEC, tx.uv("dial", *[(100 + 100 * cos(t), 100 - 100 * sin(t)) for t in a]))
    V["face"] = g.done()
    g = Geo()  # своё окно, шире прежнего
    W2, TOP, WY = 15.6, 27.0, stol.WY
    for s in (-1, 1):
        g.box((s * (W2 + 12), WY + 0.4, 25), (24, 0.8, 60), stol.WALLB)
        P = [(s * (W2 - 0.4 - 0.62 * i), WY - 0.9 - 0.55 * (i % 2)) for i in range(7)]  # шторы
        for (xa, ya), (xb, yb) in zip(P, P[1:]):
            q = [(xa, ya, 0.2), (xb, yb, 0.2), (xb, yb, TOP + 1.5), (xa, ya, TOP + 1.5)]
            g.face(q if s < 0 else q[::-1], VEL)
    g.box((0, WY + 0.4, TOP + 16), (2 * W2, 0.8, 32), stol.WALLB)
    g.box((0, WY + 0.2, 0.25), (2 * W2 + 0.6, 1.3, 0.5), stol.FRAME)
    for i in range(6):
        g.box((-W2 + i * 2 * W2 / 5, WY, TOP / 2), (0.30, 0.5, TOP), stol.FRAME)
    for z in (9.8, TOP):
        g.box((0, WY, z), (2 * W2, 0.42, 0.30), stol.FRAME)
    V["window"] = g.done()
    # горка пачек поверх сумки
    q = rnd(21)
    L = []
    for i in range(30):
        r, a_ = q.uniform(0, 1) ** 0.6, q.uniform(0, 2 * pi)
        L.append((bag.bundle(tx), T_(0.17 * r * cos(a_), 0.065 * r * sin(a_), 0.150 + 0.118 * (1 - r**1.6) * q.uniform(0.55, 1.0)) @ R_("z", q.uniform(-50, 50)) @ R_("x", q.uniform(-26, 26)) @ R_("y", q.uniform(-18, 18))))
    V["pile"] = [inst(L[:k]) for k in range(1, 31)]
    g = Geo()  # стрелка вверх из нуля
    g.prism([(-0.10, -0.42), (0.10, -0.42), (0.035, 1.86), (-0.035, 1.86)], -0.05, 0.05, REDN)
    g.lathe([(0.28, -0.08), (0.28, 0.08), (0.16, 0.16), (0, 0.18)], BRD, R_("x", 90), 20)
    V["needle"] = g.done()
    g = Geo()  # коромысло: ось в нуле
    n = 14
    X = np.linspace(-ARM, ARM, n + 1)
    H = lambda x: 0.10 + 0.34 * (1 - abs(x) / ARM) ** 0.8
    Z = lambda x: 0.16 * (x / ARM) ** 2
    for x0, x1 in zip(X, X[1:]):
        R = lambda x: [(x, -0.16, Z(x) - H(x)), (x, 0.16, Z(x) - H(x)), (x, 0.16, Z(x) + H(x)), (x, -0.16, Z(x) + H(x))]
        g.loft(R(x0), R(x1), BR)
    for s in (-1, 1):
        g.lathe([(0, -0.30), (0.26, -0.22), (0.34, 0), (0.26, 0.22), (0, 0.30)], BRD, T_(s * ARM, 0, Z(ARM)) @ R_("x", 90), 18)
    g.lathe([(0, -0.34), (0.52, -0.30), (0.52, 0.30), (0, 0.34)], BRD, R_("x", 90), 24)
    V["beam"] = g.done()
    g = Geo()  # чаша: середина дна в нуле
    g.lathe([(0, -0.34), (1.2, -0.30), (2.2, -0.12), (RP, 0.22), (RP + 0.09, 0.26), (RP + 0.03, 0.33), (RP - 0.10, 0.27), (2.1, -0.02), (1.2, -0.06), (0, -0.06)], BR, None, 48)
    V["pan"] = g.done()
    # лист договора: слегка выгнут
    V["sheet"] = tx.full("paper")
    # жизнь
    g = Geo()
    w, h, b = 1.30, 4.6, 1.1
    F_ = tx.full("mini")
    for P in ([(-w / 2, -b / 2, 0), (w / 2, -b / 2, 0), (w / 2, -b / 2, h), (-w / 2, -b / 2, h)], [(w / 2, -b / 2, 0), (w / 2, b / 2, 0), (w / 2, b / 2, h), (w / 2, -b / 2, h)], [(-w / 2, b / 2, 0), (-w / 2, -b / 2, 0), (-w / 2, -b / 2, h), (-w / 2, b / 2, h)]):
        g.face(P, TWR, F_)
    for x in (-w / 2, w / 2):
        g.box((x, -b / 2, h / 2), (0.10, 0.10, h), TWS)
    g.box((0, 0, 0.10), (w + 0.4, b + 0.4, 0.20), TWS)
    g.box((0, 0, h + 0.08), (w + 0.16, b + 0.16, 0.18), TWS)
    g.lathe([(0.10, h), (0.04, h + 1.0), (0, h + 1.05)], TWS, None, 8)
    V["tower"] = g.done()
    V["tname"] = sign3(tx, "МЕГАПОЛИС", 0.20, 0.06, None, 0.0)
    g = Geo()  # кресло шефа
    g.box((0, 0, 0.52), (0.92, 0.86, 0.26), LEAT, ch=0.10)
    g.box((0, 0.42, 1.22), (0.94, 0.24, 1.36), LEAT, R_("x", 0), ch=0.10)
    for s in (-1, 1):
        g.box((s * 0.52, 0.05, 0.78), (0.18, 0.86, 0.22), LEAT, ch=0.07)
        g.box((s * 0.46, 0.28, 1.50), (0.14, 0.42, 0.66), LEAT, ch=0.05)
    for i in range(3):
        for j in range(3):
            g.lathe([(0.045, 0), (0.03, 0.03), (0, 0.035)], STUD, T_(-0.24 + 0.24 * i, 0.295, 0.92 + 0.30 * j) @ R_("x", 90), 8)
    g.lathe([(0.07, 0.10), (0.07, 0.42)], STUD, None, 10)
    for i in range(5):
        t = i * 2 * pi / 5
        g.tube([(0.0, 0, 0.13), (0.44 * cos(t), 0.44 * sin(t), 0.05)], 0.05, STUD)
    V["chair"] = g.done()
    g = Geo()  # табличка под шкалой
    g.box((0, 0.20, 0.0), (1.0, 0.16, 1.0), PLQ, ch=0.0)
    V["plq"] = g.done()
    g = Geo()
    g.box((0, 0.24, 0.0), (1.0, 0.16, 1.0), BRD, ch=0.0)
    V["plqe"] = g.done()
    return d


def room(X, on=1.0):
    """Кабинет ночью: город за окном, тёплый свет спереди."""
    X.add(_V["window"]).add(stol._D["city0"])
    if on > 0:
        X.light((-7.5, -7.0, 15.0), "ffe2ac", 62.0, 1.55 * on)
        X.light((8.0, -3.0, 9.0), "ffb878", 30.0, 0.75 * on)


def swing(t, t0, a, b, tau=0.25, w=16.0):
    """Качнулось и успокоилось."""
    if t < t0:
        return a
    u = t - t0
    return b + (a - b) * math.exp(-u / tau) * cos(u * w)


def pan(side, th, z=0.0):
    """Где стоит чаша: side −1/1, th — наклон коромысла в градусах (плюс — левая вниз)."""
    s, c = sin(rad_(th)), cos(rad_(th))
    return T_(side * ARM * c, YB, HP + side * ARM * s + z)


def draw(X, th, kg):
    """Весы: th — наклон, kg — стрелка."""
    V = _V
    X.add(V["stand"]).add(V["face"])
    X.add(V["needle"], T_(0, YB - 0.62, ZD) @ R_("y", -120 + 24 * kg))
    B_ = T_(0, YB, HB) @ R_("y", -th)
    X.add(V["beam"], B_)
    g = Geo()
    for s in (-1, 1):
        M = pan(s, th)
        X.add(V["pan"], M)
        top = np.array([M[0, 3], YB, HB + s * ARM * sin(rad_(th)) + 0.05])
        for a in (90, 212, 328):
            e = M[:3, 3] + np.array([RP * cos(rad_(a)), RP * sin(rad_(a)), 0.28])
            g.tube([top, top + (e - top) * 0.5, e], 0.055, CHN, 5)
    X.add(g.done())


def sack(X, M, n=36, zip_=1.0, top=30):
    """Сумка на чаше: n пачек внутри, top — горкой сверху."""
    d = stol._D
    Q = M @ T_(0, 0, -0.04) @ S_(KB)
    X.add(bag.shell(zip_), Q)
    if n > 0:
        X.add(bag.cash(d["tx"], n), Q)
    if top > 0:
        X.add(_V["pile"][top - 1], Q)


def tag(X, sg, h, k):
    """Вес крупно на красной табличке, которая висит на колонне."""
    M = T_(0, YB - 1.35, 4.35) @ R_("x", -8) @ S_(max(0.02, k))
    w = sg["w"]
    X.add(sg, M @ T_(0, -0.05, -h / 2)).add(_V["plq"], M @ S_(w + 0.8, 1, h + 0.62)).add(_V["plqe"], M @ S_(w + 1.0, 1, h + 0.82))


def leaf(X, M, bend=0.0, twist=0.0):
    """Лист договора, середина в нуле; bend — выгиб."""
    d, F_ = stol._D, _V["sheet"]
    n = 10
    u = np.linspace(-0.5, 0.5, n + 1)
    v = np.linspace(-0.5, 0.5, n + 1)
    U, Y = np.meshgrid(u, v)
    Z = bend * (1 - 4 * U * U) + twist * U * Y * 4 + 0.10 * bend * np.sin(Y * 7)
    P = np.stack([U * WS, Y * HS, Z], -1).reshape(-1, 3)
    (x0, y0), (x1, _), _, (_, y1) = F_
    uv = np.stack([x0 + (U.ravel() + 0.5) * (x1 - x0), y0 + (Y.ravel() + 0.5) * (y1 - y0)], 1)
    i, j = np.meshgrid(np.arange(n), np.arange(n))
    a = (j * (n + 1) + i).ravel()
    T = np.concatenate([np.stack([a, a + 1, a + n + 2], 1), np.stack([a, a + n + 2, a + n + 1], 1)]).astype("i4")
    N = bag.nrm(P, T)
    m = len(P)
    B_ = dict(V=np.concatenate([P, P - N * 0.012]), N=np.concatenate([N, -N]), U=np.concatenate([uv, np.full((m, 2), -1.0)]), T=np.concatenate([T, T[:, ::-1] + m]), G=np.concatenate([np.full(len(T), PAPS), np.full(len(T), stol.SHEET)]), O=np.ones(2 * len(T)))
    X.add(B_, M)


def bill(X, M, bend=0.0):
    """Одна купюра 1.25 на 0.53, с двух сторон."""
    F_ = stol._D["tx"].full("note")
    n = 8
    g = Geo()
    (x0, y0), (x1, _), _, (_, y1) = F_
    for i in range(n):
        a, b = i / n, (i + 1) / n
        z = lambda u: bend * sin(u * 2 * pi) * 0.12 + bend * 0.10 * cos(u * pi)
        P = [(-0.625 + 1.25 * a, -0.265, z(a)), (-0.625 + 1.25 * b, -0.265, z(b)), (-0.625 + 1.25 * b, 0.265, z(b)), (-0.625 + 1.25 * a, 0.265, z(a))]
        U = [(x0 + (x1 - x0) * a, y0), (x0 + (x1 - x0) * b, y0), (x0 + (x1 - x0) * b, y1), (x0 + (x1 - x0) * a, y1)]
        g.face(P, BILLM, U)
        g.face([tuple(np.array(p) - [0, 0, 0.008]) for p in P[::-1]], BILLM, U[::-1])
    X.add(g.done(), M)


def life(X, M, j=0.0, roll=0.0):
    """Вся жизнь: башня, машина, кресло. j — подпрыгнули."""
    V, d = _V, stol._D
    X.add(V["tower"], M @ T_(-0.95, 0.75, 0.06 + 0.7 * j) @ R_("y", -5 * j))
    X.add(V["tname"], M @ T_(-0.95, 0.75, 4.86 + 0.7 * j) @ R_("y", -5 * j))
    wheels.car(d["tx"], X, "coupe", M @ T_(-0.10, -1.30, 0.10 + 1.7 * j) @ R_("y", 9 * j) @ R_("z", 74) @ S_(0.60), roll)
    X.add(V["chair"], M @ T_(1.02, 0.70, 0.08 + 1.3 * j) @ R_("z", 20) @ R_("x", -10 * j) @ S_(1.62))
