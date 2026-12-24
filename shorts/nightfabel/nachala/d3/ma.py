"""Микс «Подпись»: стол, земля и танк объёмные, руки, бумаги и люди рисованные. Поле, ферма и часть — один пролёт прямо в сцену с танком."""
from mixkit import *
import tl, pole, stol, tank, otdel
from stol import cm, PZ, CARD

KEY, HOLD = "p", 0.55
Q = tl.cue("p")
TX_ = {}

# ------------------------------------------------------------ время
T2 = 2.96  # сквозь лупу влетели на первый участок
T3 = 5.90  # сцена с танком
T4 = 11.24  # темнота под танком
T5 = Q["а"] - 0.06  # в банке зажёгся свет
T6 = Q["и"] - 0.12
T7 = Q["тебе2"] - 0.10
TANK = tank.Tank([(T3, 90), (8.15, 142), (8.35, 147), (9.15, 160), (9.37, 165), (9.87, 176), (10.37, 186), (T4, 206)])


# ------------------------------------------------------------ 2. поле, ферма, ворота
P2 = [
    (T2, (-13.4, -54.0, 1.75), (-12.2, -39, 1.6), 58),
    (3.78, (-12.9, -48.8, 1.68), (-10.9, -34.5, 1.8), 58),
    (4.45, (-9.3, -39.4, 2.1), (-4.9, -25, 2.5), 58),
    (5.10, (-6.5, -31.4, 2.4), (-5.3, -16, 3.0), 55),
    (T3, (-4.2, -15.7, 2.75), (-3.9, 0, 3.25), 47),
]


def s2(t):
    X = Heap()
    d = pole.world(X, t, gate=io_(t, 4.0, 4.9), trac=-38.8 - 1.0 * (t - T2))
    l = tank.still(X, 90 - (T3 - t) * 23, max(0.0, T3 - t) * 26)
    E, a = key(t, [(p[0], p[1]) for p in P2]), key(t, [(p[0], p[2]) for p in P2])
    k = io_(t, 5.0, T3)
    return d["pl"], X, (E, a, key1(t, [(p[0], p[3]) for p in P2]), 0), (vlerp((E[0], E[1] + 13, 0), (-2.5, -1.5, 0), k), mix(24.0, 14.0, k)), l


# ------------------------------------------------------------ 1. подпись и печать
def cards():
    """Картинки участков на договоре — кадры самого пролёта. Первая совпадает с его началом точка в точку."""
    p = os.path.join(os.environ.get("CARDS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "__pycache__")), "cards.npz")
    if os.path.exists(p):
        z = np.load(p)
        return [z[f"c{i}"] for i in range(3)]
    C_ = [paint(t, s2, k, 10)[..., ::-1].copy() for t, k in ((T2, 1.0), (4.36, 0.5), (4.98, 0.5))]
    np.savez(p, c0=C_[0], c1=C_[1], c2=C_[2])
    return C_


HIT = Q["уволят"] + 0.10
LAMP = T_(-5.4, 6.4, 0) @ R_("z", -26)


def room(X, d, on=1.0):
    X.add(d["window"]).add(d["city0"]).add(d["lamp"], LAMP)
    if on > 0:
        X.add(d["bulb"], LAMP).add(d["glow"], LAMP)
        X.light((-4.7, 4.9, 4.4), "ffd68c", 52.0, 1.75 * on, (0.42, -0.72, -0.60), 0.0)
        X.light((-4.7, 5.1, 4.4), "ffdca8", 9.0, 0.7 * on)


INK = [(0.0, 0.10), (0.42, 0.52), (1.05, 0.72), (Q["подпись"] + 0.42, 1.0)]  # сколько росписи готово
STX = 0.10  # куда вбок уходит печать
GLASS = 1.75  # во сколько раз увеличивает лупа
T_IN, T_DIVE = Q["смотри"] - 0.22, Q["внимательно"] + 0.16


def s1(t):
    d = stol.init(cards())
    X = Heap()
    room(X, d)
    X.light((-1.5, -3.0, 8.0), "ffeab8", 15.0, 0.62)
    X.add(d["paper"])
    k = key1(t, INK)
    g = d["ink"].geo(k)
    if g:
        X.add(g)
    x, y = cm(14.1, 22.7)
    n = t - HIT
    z = 7.5 * (1 - in_(t, HIT - 0.24, HIT, 2.0)) if n < 0 else 9.0 * in_(t, HIT + 0.22, HIT + 0.62, 1.7)
    if n >= 0:
        X.add(d["print"], T_(x, y, PZ + 0.006) @ R_("z", 9))
    if z < 8.8 and t > HIT - 0.3:
        X.add(d["stamp"], T_(x + STX * z, y + 0.42 * z, PZ + 0.01 + z) @ R_("z", 9) @ R_("x", -2.2 * z))
    if 0 <= n < 0.5:  # брызги краски
        q = rnd(8)
        for i in range(46):
            a, v, r = q.uniform(0, 2 * pi), q.uniform(3, 13), q.uniform(0.02, 0.075)
            p = np.array([x + 1.9 * cos(a) + v * n * cos(a), y + 0.8 * sin(a) + v * n * sin(a), PZ + 0.1 + q.uniform(3, 9) * n - 22 * n * n])
            if p[2] > PZ:
                X.ball(stol.DROP, p, r * (1 - n))
    # камера: роспись, печать, потом взгляд сквозь лупу падает в первую карточку
    c0, r0 = stol.card_at(0)
    e1 = c0 + np.array([0, -0.02, r0 / math.tan(rad_(25.0))])
    u = snap(t, T_DIVE - 0.10, T2)
    E = key(t, [(0, (-1.5, -8.3, 4.0)), (HIT, (-1.2, -8.0, 4.4)), (T_IN, (-0.9, -8.0, 4.9)), (T_DIVE, (-1.3, -6.6, 5.6)), (T2, (-1.5, -5.4, 5.6))])
    a = key(t, [(0, (0.05, -2.5, 0.35)), (HIT, (0.30, -2.35, 0.30)), (T_IN, (0.25, -1.9, 0.25)), (T_DIVE, (-1.05, 0.7, 0.1)), (T2, (-1.8, 1.2, 0.1))])
    E, a = E * (1 - u) + e1 * u, a * (1 - u) + c0 * u
    s = shake(t, [(HIT, 0.11, 3.6)]) * (1 - u)
    E, a = E + s * 0.4, a + s
    if t > T_IN:
        i, b = 1 - (1 - cl((t - T_IN) / 0.42)) ** 3, io_(t, T_DIVE, T_DIVE + 0.36)
        h = (E[2] - 1.35) / (E[2] - PZ)
        C = vlerp((6.6, -5.6, 3.0), E + (c0 + np.array([0.0, 0.10, 0.0]) - E) * h, i)  # ровно на луче от глаза к карточке
        C = C * (1 - b) + np.array([E[0], E[1] - 0.05, E[2] + 0.35]) * b
        if C[2] < E[2] + 0.2:
            stol.lens(X, E, C, mix(GLASS, 1.0, io_(t, T_DIVE + 0.02, T_DIVE + 0.30)), mix(26, 0, i))

    def over(c, view, z_):
        q = d["ink"].at(k)
        if t < 1.95:
            x_, y_, dd = p2(view, z_, (q[0], q[1], PZ))
            out_ = in_(t, 1.60, 1.95, 1.8)
            j = 3 * sin(t * 33) * (t < 1.55)
            kit.hand(c, "pen", float(x_) + 900 * out_, float(y_) + 260 * out_, 0.0088 * view.F / z_ / float(dd), -4 + j + 14 * out_, shadow=(30, 40, 20, 0.40))

    return stol.mood(0.0, 1.22), X, (E, a, 50, 0.0), ((0, 1, 0), 17.0), None, over


# ------------------------------------------------------------ 4. три секунды и несколько недель
CM_ = T_(0.55, 4.7, 2.5) @ R_("z", -5) @ R_("x", -7)
FM_ = T_(0.35, -2.9, 0) @ R_("z", -5)
TICK = [(T4 + 0.10, "03"), (Q["секунды"] + 0.16, "02"), (Q["секунды"] + 0.48, "01"), (Q["секунды"] + 0.80, "00")]
W0 = Q["было"] - 0.10  # начали сменяться дни
WL = (T6 - 0.10 - W0) / 3
WEEK = [(W0 + WL * (i + 0.72), f"0{i + 1}") for i in range(3)]


def days(t):
    """Сколько дня, сколько заката, где солнце."""
    c = (t - W0) / WL
    if c <= 0 or c >= 3:
        return 0.0, 0.0, 0.0, 0.0
    f = c % 1.0
    a = cl((f - 0.10) / 0.62) * pi
    u = max(0.0, sin(a)) ** 0.55 if 0 < a < pi else 0.0
    k = max(0.0, 1 - abs(f - 0.66) / 0.12) + max(0.0, 1 - abs(f - 0.12) / 0.07)
    return u, 0.85 * min(1.0, k), a, f


def web(c, view, z_, k):
    """Паутина от лампы к папке: нити вырастают по очереди."""
    if k <= 0:
        return
    M = FM_
    P = lambda x, y, z: (M @ np.array([x, y, z, 1.0]))[:3]
    o = P(-4.02, 5.05, 0.62)  # угол папки
    top = np.array([-3.5, 4.9, 4.15])  # край лампы
    ends = [P(1.4, 5.02, 0.62), P(-0.4, 3.2, 0.62), P(-1.9, 1.5, 0.62), P(-3.2, 0.4, 0.62), P(-4.0, -0.6, 0.62)]
    ends = [top, (top * 0.45 + ends[0] * 0.55) + np.array([0, 0, 0.35])] + ends
    line = lambda A, a, w: c.drawPath(kit.curve(A) if len(A) > 2 else poly(A, False), pt("eef2ff", a, w))
    Z = lambda p: tuple(float(v) for v in p2(view, z_, p)[:2])
    n = len(ends)
    for i, e in enumerate(ends):
        q = cl(k * n * 1.0 - i * 0.8)
        if q > 0:
            line([Z(o), Z(o + (e - o) * q)], 0.80, 2.6)
    for j in range(5):
        r = 0.20 + 0.17 * j
        q = cl(k * 7 - 1.6 - j)
        for i in range(n - 1):
            if q * (n - 1) > i:
                A, B = o + (ends[i] - o) * r, o + (ends[i + 1] - o) * r
                m = (A + B) / 2 * 0.90 + o * 0.10
                line([Z(A), Z(m), Z(B)], 0.70, 2.0)


def s4(t):
    d = stol.init(cards())
    X = Heap()
    on = 0.0 if t < T5 or T5 + 0.07 < t < T5 + 0.12 else 1.0
    u, dusk, a_, f_ = days(t)
    X.add(d["window"])
    X.add(d["city1" if u > 0.45 else "city0"])
    if u > 0.05:  # солнце идёт по окну
        X.add(d["disc"], T_(-15 * cos(a_), 28.5, 3.0 + 15 * sin(a_)) @ S_(2.1), None if dusk < 0.4 else {stol.SUN: stol.SUNR})
    X.add(d["lamp"], LAMP)
    la = on * (1 - 0.85 * u)
    if la > 0.2:
        X.add(d["bulb"], LAMP).add(d["glow"], LAMP)
        X.light((-4.7, 4.9, 4.4), "ffd68c", 52.0, 1.7 * la, (0.42, -0.72, -0.60), 0.0)
        X.light((-4.7, 5.1, 4.4), "ffdca8", 9.0, 0.7 * la)
        X.light((0.5, -5.0, 9.0), "ffe2b0", 17.0, 0.55 * la)
    # счётчик
    X.add(d["clock"], CM_)
    s = next((v for a, v in reversed(TICK) if t >= a), None)
    wk = next((v for a, v in reversed(WEEK) if t >= a), None)
    if t > T5 + 0.30:
        s = wk or "00"
    if s and not (T5 - 0.16 < t < T5 - 0.08 or T5 - 0.02 < t < T5 + 0.05):
        hot = any(0 <= t - a < 0.07 for a, _ in TICK + WEEK)
        for i, ch in enumerate(s):
            X.add(d["dighot" if hot else "dig"][ch], CM_ @ T_(-0.95 + 1.9 * i, -0.9, 0.42))
        X.add(d["СЕКУНДЫ" if t < T5 + 0.30 else "НЕДЕЛИ"], CM_)
        X.light((0.4, 2.2, 2.6), "ff4a34", 8.5, 1.5 if t < T5 else 0.7 * (1 - 0.6 * u))
    # нетронутая папка
    if t > TICK[1][0]:
        X.add(d["folder"], FM_).add(d["stick"], FM_ @ T_(1.75, 0.55, 0.60) @ R_("z", -9))
    k = snap(t, TICK[1][0] - 0.25, T5 + 0.55)
    j = io_(t, T5 + 0.4, T6)
    E = vlerp((0.42, -1.2, 2.9), (0.05, -11.4, 7.8), k) + np.array([0.5 * j, 1.0 * j, -0.5 * j])
    E = E + np.array([0, -0.55, 0.05]) * cl((t - T4) / 1.4) * (1 - k)
    a = vlerp((0.50, 4.0, 2.45), (0.10, 0.6, 1.35), k)
    s_ = shake(t, [(TICK[0][0], 0.02, 5.0), (TICK[3][0], 0.03, 5.0)]) * (1 - k)
    dark = mix(0.20, 1.22, on) if t < W0 else 1.22 - 0.2 * u
    L = (-0.5, 0.62, 0.62) if u <= 0.02 else (-0.75 * cos(a_), 0.62, 0.34 + 0.40 * sin(a_))
    w = io_(t, W0 + 0.35 * WL, T6 - 0.12)

    def over(c, view, z_):
        web(c, view, z_, w)

    return stol.mood(u, dark, dusk, L), X, (E + s_, a + s_, mix(46, 50, k), 0.0), ((0, 1, 0), 17.0), None, over


# ------------------------------------------------------------ 5. целый отдел
def s5(t):
    X = Heap()
    w = lambda r: t > Q["кредитный"] + 0.02 + (otdel.ROWS - 1 - r) * 0.092
    E = key(t, [(T6 - 0.05, (0.0, 17.6, 2.35)), (Q["кредитный"] + 0.05, (0.0, 14.0, 2.75)), (Q["отдел"] + 0.12, (0.0, 4.6, 3.45)), (T7 - 0.02, (0.0, -3.9, 3.70))])
    d = otdel.hall(X, t, w, E[1] - 0.2)
    X.add(d["win"], T_(0, -2.4, 0))
    p = key1(t, [(T6, -2.5), (Q["кредитный"], -5.0), (Q["отдел"], -11.0), (T7, -11.5)])
    a = E + np.array([0.0, cos(rad_(p)), sin(rad_(p))]) * 10
    return d["pl"], X, (E, a, 60, 0.0), ((0, E[1] + 8.5, 0), 14.0)


# ------------------------------------------------------------ 6. твоя башня
def s6(t):
    X = Heap()
    d = town(X)
    B = towers
    B.tower(X, d["tx"], pop(t, Q["двадцать"] - 0.06, 0.32), pop(t, Q["девять"] - 0.06, 0.32), pop(t, Q["девять"] + 0.42, 0.36), pop(t, Q["девять"] + 0.66, 0.3))
    night.flow(X, t, seed=9, n=24, eye=(0, -400))
    E = key(t, [(T7 - 0.05, (B.BX + 1.2, B.BY - 3.2, 92.0)), (T7 + 0.22, (B.BX + 0.4, B.BY - 13, 88.0)), (Q["двадцать"], (B.BX - 3, B.BY - 34, 78.0)), (Q["девять"] + 0.35, (B.BX - 8, B.BY - 54, 66.0)), (Q["конец"], (B.BX - 13, B.BY - 68, 57.0))])
    a = key(t, [(T7 - 0.05, (B.BX + 1.2, B.BY, 91.6)), (T7 + 0.22, (B.BX + 0.4, B.BY, 87.0)), (Q["двадцать"], (B.BX, B.BY, 72.0)), (Q["девять"] + 0.35, (B.BX, B.BY, 80.0)), (Q["конец"], (B.BX, B.BY, 86.0))])

    def over(c, view, z):
        rain(c, view, z, t, v=(0, -24 * (1 - io_(t, T7, 19.6)), -8), n=420, seed=1, near=1.2)

    return d["pl"], X, (E, a, 60, key1(t, [(T7, 0), (Q["девять"], 3), (Q["конец"], 2)])), ((B.BX, B.BY, 80), 120.0), None, over


SHOTS = [(s1, 0.0, ""), (s2, T2, ""), (TANK, T3, ""), (s4, T4, ""), (s5, T6, ("рывок", 0, -62, 0.13)), (s6, T7, ("нырок", 0.14))]
