"""Сцены 20–22 в новом виде: нос лежит на пакетах в баке → изнутри твоя рука закрывает крышку → на тебя едет плита →
мусоровоз, водитель крутит радио → телефон «112», щель сужается, стекло запотевает от дыхания."""
from obsch14 import *
import f26 as _f, bolnitsa11 as BO
from f26 import *
from f26 import _E
from f12 import _Q as DV

A2, T27, T28, T29, DUR = 1.90, 3.80, 6.42, 8.80, VR.DUR["s20"]
UD_ = 3.30  # крышка легла
for k_, x_ in dict(T27=T27, T28=T28, T29=T29, DUR=DUR, UDL=T29 + 2.45, TRES=T29 + 3.75, GAS=T29 + 5.35).items():
    setattr(_f, k_, x_)
_i0 = _f.init


def init():
    if "с20" in _E:
        return
    _i0(), BO.init()
    _E["с20"] = 1
    _E["кузов"].tn = np.array([0.58, 0.52, 0.74, 1.0, 0.5])
    g = Geo()
    g.face([(-0.70, -0.42, 0.50), (0.70, -0.42, 0.50), (0.70, 0.42, 0.50), (-0.70, 0.42, 0.50)], BAKT)
    _E["дно26"] = g.done()


MESH20 = ((-0.44, 0.02, 0.70, 0.27, 0, 20), (0.42, 0.00, 0.68, 0.27, 1, 80), (0.00, 0.17, 0.72, 0.28, 2, 150), (0.50, 0.24, 0.74, 0.22, 3, 220), (-0.50, 0.26, 0.74, 0.22, 1, 300), (0.00, -0.15, 0.62, 0.22, 3, 10))
NOS20 = np.array([-0.01, -0.02, 0.945])


def bak(X, ug, kac=0.0):
    M = R_("y", kac)
    X.add(_E["бак"], M).add(_E["дно26"], M).add(_E["крышка"], M @ T_(0, 0.50, 1.13) @ R_("x", -ug))
    for i, (x, y, z, r, m, a) in enumerate(MESH20):
        X.add(Mu.bag(i % 4, m), M @ T_(x, y, z) @ R_("z", a) @ S_(r))
    return X


def dvor(X, O_=None):
    for Q in (X,):
        Q.add(DV["стена"], T_(-1.9, -0.72, 0)), Q.add(DV["стена"], T_(5.6, -0.72, 0)), Q.add(DV["дверь"], T_(-2.36, 1.23, 0.02))
        for w in (("окно", 0.62, 2.55), ("окно0", -1.05, 2.55)):
            Q.add(_E[w[0]], T_(w[1], 1.26, w[2]))
        for y in (-1.6, -3.6):
            Q.add(DV["земля"], T_(0, y, 0.0005 * y))
    return X


def e1(t, nos=None, k=None):
    """Тот же бак, что в конце митинга: нос лежит на пакетах, сверху светит чужое окно."""
    init()
    k = io_(t, -0.4, A2 + 0.2) if k is None else k
    v = (np.array([0.05 - 0.05 * k, -1.62 + 0.42 * k, Z0 + 2.36 - 0.10 * k]), np.array([0.0, 0.03, Z0 + 0.90 + 0.02 * k]), 46.0 - 9.0 * k, -2.0 + 2.0 * k)
    pl = DV["двор"]
    U = T_(0, 0, Z0)
    D_, B_ = Kucha(), Kucha()
    dvor(D_), bak(B_, 104.0)
    N = NOS20 if nos is None else nos
    B_.add(BO._Q["нос"], T_(*N) @ S_(2.3))
    X, Y = Kucha(), Kucha()
    f05.perenos(X, D_, U), f05.perenos(Y, B_, U)
    for Q in (X, Y):
        Q.light((0.62, 0.55, Z0 + 2.45), "ffc468", 2.4, 1.35), Q.light((-1.6, -1.6, Z0 + 2.2), "7c9cff", 2.6, 0.70)
    Y.light((0.25, -0.75, Z0 + 1.75), "ffd8a8", 1.2, 0.75)
    kino.look(vin=0.46, con=0.18, sat=1.08, bloom=0.16)
    c_ = ((0, 0, Z0 + 0.9), 1.6)
    return [Far((pl, X, v, c_), soft=1.0, dim=1.0), Near((pl, Y, v, c_), line=0.005, key=603)]


def e2(t):
    """Сидишь в баке: крышка опускается, щель с чужими окнами сужается, последний свет уходит с красного носа."""
    init()
    n = t - A2
    z = in_(t, A2 + 0.50, UD_, 1.5)
    ug = mix(52.0, 1.5, z) + 2.5 * gorb(t, UD_, UD_ + 0.14)
    E = np.array([0.0, 0.20, Z0 + mix(1.06, 0.72, z) + 0.004 * sin(2.4 * t)])
    v = (E, np.array([0.0, -1.2, Z0 + mix(1.42, 1.10, z)]), 60.0, 1.5 - 1.5 * z)
    pl = DV["двор"]
    U = T_(0, 0, Z0)
    D_, B_ = Kucha(), Kucha()
    R0 = T_(0, -4.6, 0) @ R_("z", 180)  # дом напротив
    for x in (-1.9, 5.6, -5.6):
        D_.add(DV["стена"], R0 @ T_(x, -0.72, 0))
    for i, (x, zz) in enumerate(((0.75, 2.45), (-0.55, 2.45), (0.75, 4.1), (-0.55, 4.1), (2.0, 2.45), (-1.9, 4.1))):
        D_.add(_E["окно" if i in (0, 3, 4) else "окно0"], R0 @ T_(x, 1.26, zz))
    for y in (-1.6, -3.6):
        D_.add(DV["земля"], T_(0, y, 0.0005 * y))
    Mk = T_(0, 0.50, 1.13) @ R_("x", -ug)
    B_.add(_E["бак"]).add(_E["крышка"], Mk)
    for i, (x, y, r, m) in enumerate(((-0.50, -0.20, 0.25, 0), (0.52, -0.22, 0.25, 1), (0.02, -0.30, 0.21, 2))):
        B_.add(Mu.bag(i, m), T_(x, y, 0.74) @ R_("z", 70 * i) @ S_(r))
    B_.add(BO._Q["нос"], T_(0.02, -0.225, 0.965) @ S_(2.0))
    X, Y = Kucha(), Kucha()
    f05.perenos(X, D_, U), f05.perenos(Y, B_, U)
    sv = 1 - 0.85 * z
    for Q in (X, Y):
        Q.light((-0.6, -3.0, Z0 + 2.5), "ffc468", 3.4, 1.7 * sv), Q.light((0.1, -0.5, Z0 + 1.25), "8ca4ff", 1.0, 0.55 * sv)
    kino.look(vin=0.50, con=0.18, sat=1.08, bloom=0.16)
    c_ = ((0, -0.5, Z0 + 1.2), 1.5)
    return [Far((pl, X, v, c_), soft=3.0, dim=1.0), Near((pl, Y, v, c_), line=0.005, key=604)]


def e4(t):
    """Тихий двор: мусоровоз целиком, потом кабина ближе: водитель прибавляет радио и кивает."""
    n = t - T28
    L = _f.s28(t)
    q = io_(n, 0.55, 1.25)
    z = io_(n, 1.2, 2.3)
    x0, y0 = 1.2, 60.0
    O = lambda x, y, z_: np.array([x0 + x, y0 + y, z_])
    v = (vlerp(vlerp(O(-3.3, 7.4, 1.95), O(-0.72, 2.55, 2.20), q), O(-0.62, 2.25, 2.16), z), vlerp(O(-0.10, -1.2, 1.62), O(-0.30, -0.2, 2.02), q), mix(mix(50.0, 33.0, q), 29.0, z), 0.0)
    for l in L:
        if isinstance(l, go.Layer):
            l.r = (l.r[0], l.r[1], v, *l.r[3:])
    return [*L[:2], lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("1c1038", 0.17))]


def e5(t):
    """Телефон в руке между пакетами, плита рядом; с каждой репликой теснее. На «Дышите глубже» стекло запотевает от выдоха."""
    init()
    n = t - T29
    u = 0.32 * io_(n, 0.7, 1.3) + 0.30 * io_(n, 2.2, 2.9) + 0.22 * io_(n, 3.3, 3.8) + 0.16 * io_(n, 4.4, 5.4)
    P = mix(1.02, 0.56, u)
    dr = 0.0035 * (0.4 + u)
    sv = 1 - io_(t, _f.GAS - 0.35, _f.GAS + 0.3)
    E = np.array([dr * sin(41 * t), -0.200 + 0.05 * u, 1.055 + dr * sin(53 * t)])
    v = (E, np.array([0.02, 0.9, 0.985]), 57.0 - 5.0 * u, 2.0 * sin(1.7 * t) * (0.4 + u))
    pl = _E["кузов"]
    X, F_, R1 = Kucha(), Kucha(), Kucha()
    _f.kuzov26(X, t, P)
    Mt = T_(-0.045 + 0.008 * sin(1.3 * t), 0.245 - 0.045 * u, 1.040) @ R_("z", 7 + 2 * sin(1.1 * t)) @ R_("x", -10) @ R_("y", -7) @ S_(1.30)
    F_.add(_E["телефон"], Mt)
    m = pov(E, dz=-0.26, dy=-0.10, lean=4)
    B = lambda x, y, z: (Mt @ np.array([x, y, z, 1.0]))[:3]
    up, bk = un(Mt[:3, 2]), un(Mt[:3, 1])
    m.ruka(1, B(-0.020, 0.026, -0.105), [("open2", 0.55), ("relax", 0.45)], un(up + 0.25 * np.array([1.0, 0, 0])), un(bk + 0.10 * up), None, (-0.8, -0.2, -0.6))
    ud = io_(t, _f.UDL - 0.16, _f.UDL)
    if t > _f.UDL - 0.30:
        m.ruka(-1, np.array([0.245, P - 0.020 - 0.20 * (1 - ud), 1.050 - 0.10 * (1 - ud)]), [("press", 1.0)], un(np.array([-0.10, 0.10, 1.0])), un(np.array([0.0, -1.0, 0.10])), None, (0.85, -0.3, -0.35))
    m.v_scenu(R1)
    for Q in (X, F_, R1):
        Q.light(tuple(B(0, -0.16, 0.02)), "ff7c84", 0.60, 0.85 * (0.25 + 0.75 * sv)), Q.light((0.25, -0.1, 1.55), "a8b8ff", 0.95, 0.60 * (0.3 + 0.7 * sv))
    R1.light((0.0, P + 0.05, 1.95), "ffa080", 1.3, 0.9 * sv)
    kino.look(vin=0.46, con=0.18, sat=1.08, bloom=0.16)
    c_ = ((0, 0.7, 1.0), 1.2)
    ek = lambda c, w_, k_, *_: Sa.na_ekran(c, w_, k_, Mt, 0.0735, 0.1565, 390, 830, _f.ekran112(n))
    a = gorb(t, 12.75, 14.05)

    def par(c):
        if a > 0.01:
            c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=skia.GradientShader.MakeRadial(skia.Point(480, 800), 560, [C("e8dce8", 0.50 * a), C("d8c8dc", 0.30 * a), C("d8c8dc", 0.0)], [0, 0.45, 1])))

    q = v_sloy(pl, R1, v, c_, 623, L=(0.25, -0.55, 0.70))
    return [Near((pl, X, v, c_), line=0.004, key=621), q, Near((q.r[0], F_, v, c_, None, ek), line=0.0025, key=622), par]


s27 = _f.s27
for f_ in (e1, e2, e4, e5):
    f_.build = init
s27.build = init
SHOTS = [(e1, 0.0, None), (e2, A2, None), (s27, T27, None), (e4, T28, None), (e5, T29, None)]
TITLES = []


def top(c, t):
    k = io_(t, UD_ - 0.06, UD_ + 0.02) * (1 - 0.25 * gorb(t, UD_ + 0.02, UD_ + 0.12)) if t < T27 else 1 - io_(t, T27 + 0.16, T27 + 0.50)
    if k > 0.01 and t < T27 + 0.6:
        c.drawPaint(pt("04040c", 0.98 * k))
    if t > _f.GAS - 0.35:
        c.drawPaint(pt("04040c", 0.99 * io_(t, _f.GAS - 0.10, DUR - 0.06)))
