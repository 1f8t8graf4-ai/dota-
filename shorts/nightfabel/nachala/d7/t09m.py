"""Шеф человеком в середине ролика: находит пакет на твоём столе → знает про полигон и скидывает «на пенсию» → «Что ж ты подмахнул не глядя?»."""
from osnova import *
import t01, t08, t09
from t04m import *
from lepka import *
from t08 import LIFT, SNOW, packet
from t09 import DRW, PUSH, LOOK, CARDI, FLDM, STRW, MRK, MRKB, foldx, penart

_D = {}
A5, B5 = t08.T5, t08.T6
A9, B9_, C9 = t09.T5, t09.T6, t09.T7
PW, PH, SY = t01.PW, t01.PH, t01.SY


def signed(c):
    """Договор с красной подписью."""
    t01.page(c)
    P = kit.curve([(9.4 + 1.9 * a, SY - 0.6 - 1.9 * b) for a, b in t01.SIG])
    c.drawPath(P, pt("d8182c", 1, 0.34, cap=1))


def art9(tx):
    tx.add("foldx", 22, 30, foldx, 62), tx.add("penb", 28, 15, penart, 50), tx.add("signed", PW, PH, signed, 62)
    tx.add("mydesk", 20, 7, kab.plateart("ТВОЙ СТОЛ", 20), 40)


V5.EXTRA5.append(art9)
V5.Tex = lambda *a: Tex(6144, 14800)  # листу вещей нужно больше места
PAP9 = mat2("ffffff", "d8d0e0", "6c5c90", "1c1238", "ffffff", "a890c0", tex=1, hiw=0.1, line=0.7)
FLD9 = mat2("e8b45c", "b47c40", "543440", "20101f", "ffe8b0", "a87850", hiw=0.2)


def things():
    """Вещи в метрах: папка «ШЕФ ВСЁ ЗНАЕТ», коробка с удочкой, лист договора, табличка."""
    if _D:
        return _D
    tx = V5.atlas()
    g = Geo()  # папка стоя: лицо в −y, низ в нуле
    g.box((0, 0.006, 0.15), (0.226, 0.012, 0.306), FLD9, ch=0.002)
    quad(g, (-0.110, -0.0012, 0.001), (1, 0, 0), (0, 0, 1), 0.220, 0.300, FLDM, tx.full("foldx"))
    _D["fold"] = g.done()
    g = Geo()  # коробка
    a, b, h = 0.118, 0.080, 0.128
    quad(g, (-a, -b, 0), (1, 0, 0), (0, 0, 1), 2 * a, h, FLDM, tx.full("penb"))
    for o, x, l in (((a, -b, 0), (0, 1, 0), 2 * b), ((a, b, 0), (-1, 0, 0), 2 * a), ((-a, b, 0), (0, -1, 0), 2 * b)):
        quad(g, o, x, (0, 0, 1), l, h, CARDI)
        o2 = np.array(o) + np.array(x) * l
        quad(g, tuple(o2 - np.cross(x, (0, 0, 1)) * 0.002), tuple(-np.array(x)), (0, 0, 1), l, h, CARDI)
    quad(g, (a, -b + 0.002, 0), (-1, 0, 0), (0, 0, 1), 2 * a, h, CARDI)
    g.face([(-a, -b, 0.09), (a, -b, 0.09), (a, b, 0.09), (-a, b, 0.09)], CARDI)
    for s, an in ((-1, 34), (1, 26)):
        c_, s_ = 0.055 * cos(rad_(an)), 0.055 * sin(rad_(an))
        f = [(s * a, -b, h), (s * a, b, h), (s * (a + c_), b, h - s_), (s * (a + c_), -b, h - s_)]
        g.face(f, CARDI), g.face(f[::-1], CARDI)
    _D["box"] = g.done()
    g = Geo()
    g.lathe([(0.088, 0.004), (0.090, 0.0), (0.049, 0.006), (0.044, 0.021), (0.039, 0.043), (0.023, 0.053), (0, 0.055)], STRW, T_(0.02, -0.005, 0.112) @ R_("y", 9) @ R_("x", 10), 48)
    g.lathe([(0.0476, 0.008), (0.0465, 0.022)], MRK, T_(0.02, -0.005, 0.112) @ R_("y", 9) @ R_("x", 10), 48)
    g.tube([(-0.075, 0.02, 0.03), (-0.055, 0.02, 0.22), (-0.018, 0.02, 0.40)], 0.0035, STRW, 10)
    g.tube([(-0.075, 0.02, 0.03), (-0.068, 0.02, 0.10)], 0.0065, MRKB, 12)
    _D["cane"] = g.done()
    g = Geo()  # лист договора: лицо в −y, середина в нуле
    n = 14
    for i in range(n):  # лист чуть гнётся
        z0, z1 = -0.148 + 0.296 * i / n, -0.148 + 0.296 * (i + 1) / n
        f = lambda z: -0.30 * (z + 0.02) ** 2
        quad(g, (-0.105, f(z0), z0), (1, 0, 0), tuple(unit(np.array([0, f(z1) - f(z0), z1 - z0]))), 0.210, math.hypot(f(z1) - f(z0), z1 - z0), PAP9, _part(tx, i / n, (i + 1) / n))
        q = [(-0.105, f(z0) + 0.001, z0), (0.105, f(z0) + 0.001, z0), (0.105, f(z1) + 0.001, z1), (-0.105, f(z1) + 0.001, z1)]
        g.face(q[::-1], t08.SHT)
    _D["page"] = g.done()
    g = Geo()
    g.box((0, 0, 0), (0.30, 0.022, 0.106), V5.MAHS, ch=0.008)
    quad(g, (-0.142, -0.0125, -0.0495), (1, 0, 0), (0, 0, 1), 0.284, 0.099, V5.PLATE, tx.full("mydesk"))
    g.box((0, 0.0, -0.057), (0.33, 0.05, 0.012), V5.BRS, ch=0.004)
    _D["mine"] = g.done()
    return _D


def _part(tx, a, b):
    """Кусок рисунка листа по высоте: a, b — доли снизу."""
    x, y, k, w, h = tx.r["signed"]
    u = tx.full("signed")
    u = np.asarray(u, "f8")
    lo, hi = u[..., 1].max(), u[..., 1].min()  # низ листа — большее y
    o = u.copy()
    top_ = np.isclose(u[..., 1], hi)
    o[..., 1] = np.where(top_, lo + (hi - lo) * b, lo + (hi - lo) * a)
    return o


def boss(m, p, X, tx, M, **k):
    lep(X, tx, "shef", p, M, **k)


def desklight(X, k=1.0):
    X.light(L7(-0.55, -3.70, 1.60), "ffd8a8", 2.0, 0.30 * k), X.light(L7(1.2, -2.1, 1.7), "8f9cff", 1.6, 0.50)


SKY = lambda v: gorod7.okno(v, gorod7.moskva(2.0, False), 6.0, turn=12, zoom=0.72)


def s5a(t):
    """Шеф за твоим столом приподнимает папку за край: под ней пакетик."""
    pl = p5.inplace("t9ma", (-0.62, -0.68, 0.38))
    D, tx = things(), V5.atlas()
    X = Heap()
    cab(X, t)
    seat(X, T_(*L7(0, -2.34, 0)) @ R_("z", 176))
    M = T_(*L7(0, -2.52, 0)) @ R_("z", 180)
    X.add(D["mine"], T_(*L7(0.300, -3.20, 0.856)) @ R_("z", 12))
    k = Q_(back(t, *LIFT, 0.6), 40)
    an = 96 * k
    F0 = np.array([-0.085, -3.24, 0.796])  # левый край папки — петля
    X.add(V5.folderm(tx), T_(*L7(*F0)) @ R_("y", -an) @ T_(0.125, 0, 0) @ R_("z", 2))
    e = F0 + np.array([0.215 * cos(rad_(an)) - 0.02 * sin(rad_(an)), -0.06, 0.012 + 0.215 * sin(rad_(an))])
    n = t - SNOW
    j = 0.004 * exp(-n * 8) * abs(sin(n * 26)) if n > 0 else 0
    for g in packet():
        X.add(g, T_(*L7(0.060, -3.30, 0.796 + j)) @ R_("z", -10) @ S_(0.040))
    q = rnd(3)
    if k > 0.15:
        for _ in range(60):  # просыпалось
            a, r = q.uniform(0, 2 * pi), 0.085 + 0.07 * q.random() ** 2
            X.ball(t08.PWD, L7(0.06 + r * cos(a), -3.30 + r * sin(a), 0.797), 0.0008 + 0.0018 * q.random())
    m = kto("shef")
    w = io_(t, LIFT[1] - 0.25, LIFT[1] + 0.10)  # увидел: брови вверх, наклонился
    p = seated(m, z=0.52, foot=0.35, lean=13 + 5 * Q_(w, 20) + 0.4 * sin(t * 2), tw=-5)
    p.look(own(M, L7(0.05, -3.36, 0.80)), 0.80, roll=-3 + 3 * Q_(w, 12))
    grab(p, "L", own(M, L7(*e)), el=(-1, -0.35, -0.15), hand="pinch", dir_=(0.35, 0.90, -0.30), palm=(0.55, 0.05, -0.80))
    p.arm("R", own(M, L7(-0.29, -3.06, 0.850)), el=(1, -0.45, -0.1), hand="flat", dir_=(-0.30, 1, -0.12), palm=(0, 0.05, -1))
    boss(m, p, X, tx, M, up=Q_(w, 12), dn=0.25 - Q_(0.25 * w, 10), lid=0.30 - 0.30 * Q_(w, 12), op=Q_(0.25 * w, 8), glasses=True)
    desklight(X, 1 - 0.4 * io_(t, SNOW - 0.05, SNOW))
    if n > 0:
        X.light(L7(0.10, -3.63, 1.75), "fff0c0", 1.8, 1.5 if n > 0.10 or n < 0.05 else 0.4, tuple(unit(np.array([-0.04, 0.33, -0.95]))), 0.90)
    z = io_(t, LIFT[1] - 0.2, SNOW + 0.05)
    E = vlerp(L7(0.12, -4.32, 1.44), L7(0.06, -4.06, 1.60), z)
    A = vlerp(L7(0.02, -2.85, 0.98), L7(0.04, -3.02, 0.86), z)
    sh = shake(t, [(SNOW, 0.006, 5.0)])
    v = (np.asarray(E) + sh, np.asarray(A) + sh * 0.6, 38, mix(2.0, -0.5, z))
    return [SKY(v), Near((pl, X, v, (L7(0, -3.0, 1.0), 1.7)), line=0.010, key=321)]


def s5b(t):
    """Шеф ставит перед тобой папку «ШЕФ ВСЁ ЗНАЕТ», а локтем скидывает со стола коробку «НА ПЕНСИЮ»."""
    pl = p5.inplace("t9mb", (-0.62, -0.68, 0.38))
    D, tx = things(), V5.atlas()
    X = Heap()
    cab(X, t)
    seat(X, T_(*L7(0, -2.34, 0)) @ R_("z", 176))
    M = T_(*L7(0, -2.52, 0)) @ R_("z", 180)
    k = back(t, DRW[0], DRW[1], 1.0)
    P = T_(*vlerp(L7(0.17, -3.30, 0.80), L7(0.185, -3.42, 0.80), k)) @ R_("z", -9) @ R_("x", mix(84, 10, k))
    X.add(D["fold"], P)
    n = t - PUSH[0]
    f = in_(t, PUSH[0], PUSH[1] - 0.14, 1.5)  # едет к краю
    B = np.array([-0.215 - 0.24 * f, -3.33, 0.797])
    u = t - (PUSH[1] - 0.14)
    MB = T_(*L7(*B)) @ R_("z", 10 - 8 * f)
    if u > 0:
        MB = T_(*L7(B[0] - 1.15 * u, B[1], B[2] + 0.35 * u - 4.9 * u * u)) @ R_("z", 2) @ R_("y", -260 * u)
    X.add(D["box"], MB).add(D["cane"], MB)
    m = kto("shef")
    h = Q_(io_(t, at("не собирался") - 0.05, at("не собирался") + 0.2), 20)
    p = seated(m, z=0.52, foot=0.35, lean=9 + 3 * Q_(k, 20) + 0.4 * sin(t * 2), tw=6 * Q_(f, 20))
    p.look(own(M, L7(0.02, -4.4, 1.30)), 0.92, roll=-2 + 5 * h)
    grab(p, "L", (np.linalg.inv(M) @ P @ np.array([0.118, 0.0, 0.17, 1]))[:3], el=(-1, -0.4, -0.35), hand="pinch", dir_=(0.45, 0.85, 0.15), palm=(0.85, -0.35, -0.10))
    r = Q_(io_(t, at("и на пенсию") - 0.05, PUSH[0] - 0.02), 20)
    w = np.array([B[0] + mix(0.175, 0.150, r) if t < PUSH[1] else -0.40, -3.20, mix(0.850, 0.905, r)])
    p.arm("R", own(M, L7(*w)), el=(1, -0.55, -0.1), hand="flat", dir_=vlerp((-0.10, 1, -0.12), (0.10, 1, 0.02), r), palm=vlerp((0, 0.05, -1), (1, -0.05, -0.15), r))
    boss(m, p, X, tx, M, smile=Q_(0.65 * h, 10), up=Q_(0.6 * h, 10), dn=0.3 - Q_(0.3 * h, 10), lid=0.10 + 0.9 * (abs(t - A9 - 0.75) < 0.06), glasses=True)
    desklight(X)
    z = io_(t, at("и на пенсию") - 0.1, PUSH[0])
    E = vlerp(L7(0.12, -4.42, 1.30), L7(-0.03, -4.82, 1.33), z)
    A = vlerp(L7(0.07, -2.9, 1.03), L7(-0.02, -2.9, 1.02), z)
    sh = shake(t, [(DRW[1], 0.004, 6.0), (PUSH[1] + 0.25, 0.008, 5.0)])
    v = (np.asarray(E) + sh, np.asarray(A) + sh * 0.6, 39, mix(-2.0, 0.5, z))
    return [SKY(v), Near((pl, X, v, (L7(0, -3.0, 1.0), 1.7)), line=0.010, key=322)]


SAY = [at("«Что") + 0.06, at("ж ты") + 0.05, at("ты подмахнул") + 0.06, at("подмахнул") + 0.10, at("подмахнул") + 0.32, at("не глядя?") + 0.05, at("глядя?") + 0.08, at("глядя?") + 0.28]


def s6a(t):
    """Шеф показывает тебе твой же договор: подпись красная; на «не глядя» смотрит поверх очков."""
    pl = p5.inplace("t9mc", (-0.62, -0.68, 0.38))
    D, tx = things(), V5.atlas()
    X = Heap()
    cab(X, t)
    seat(X, T_(*L7(0, -2.34, 0)) @ R_("z", 176))
    M = T_(*L7(0, -2.52, 0)) @ R_("z", 180)
    k = back(t, B9_, B9_ + 0.26, 1.2)
    g = Q_(io_(t, LOOK - 0.15, LOOK + 0.12), 20)
    P = T_(*vlerp(L7(0.24, -3.20, 0.92), L7(0.145, -3.36, 1.090), k)) @ R_("z", -7) @ R_("x", mix(40, 8, k)) @ R_("y", mix(-20, 5, k) + 1.2 * sin(t * 5))
    X.add(D["page"], P)
    m = kto("shef")
    p = seated(m, z=0.52, foot=0.35, lean=12 + 5 * g + 0.4 * sin(t * 2), tw=4)
    p.look(own(M, vlerp(L7(0.10, -3.9, 1.12), L7(0.0, -4.4, 1.36), io_(t, B9_ + 0.05, B9_ + 0.35))), 0.92, roll=3 - 5 * g)
    grab(p, "L", (np.linalg.inv(M) @ P @ np.array([0.100, 0.0, -0.02, 1]))[:3], el=(-1, -0.4, -0.35), hand="pinch", dir_=(0.50, 0.80, 0.25), palm=(0.85, -0.40, -0.10))
    p.arm("R", own(M, L7(-0.20, -3.16, 0.850)), el=(1, -0.45, -0.1), hand="flat", dir_=(-0.20, 1, -0.14), palm=(0, 0.05, -1))
    op = max([sin(pi * cl((t - q + 0.07) / 0.19)) for q in SAY])
    boss(m, p, X, tx, M, op=Q_(0.50 * op, 8), up=Q_(0.8 * g, 10), dn=0.40 - Q_(0.40 * g, 10), lid=0.08, glasses=True)
    desklight(X, 1.2)
    X.light(L7(0.12, -3.95, 1.25), "ffe6c0", 0.9, 0.45)
    u = io_(t, B9_, LOOK + 0.1)
    E = vlerp(L7(0.10, -4.16, 1.27), L7(0.045, -4.02, 1.30), u)
    A = vlerp(L7(0.05, -2.9, 1.10), L7(0.035, -2.9, 1.12), u)
    sh = shake(t, [(B9_ + 0.22, 0.004, 6.0)])
    v = (np.asarray(E) + sh, np.asarray(A) + sh * 0.6, 38, mix(-2.0, 1.0, u))
    return [SKY(v), Near((pl, X, v, (L7(0, -3.0, 1.05), 1.6)), line=0.010, key=323)]


def s1c(t):
    """Кресла не будет: табличка на столе перевернулась обратно, «ТЫ?» → «ШЕФ»; шеф сидит, где сидел."""
    import t10

    pl = p5.inplace("t9md", (-0.62, -0.68, 0.38))
    tx = V5.atlas()
    X = Heap()
    cab(X, t)
    seat(X, T_(*L7(0, -2.34, 0)) @ R_("z", 176))
    M = T_(*L7(0, -2.52, 0)) @ R_("z", 180)
    q, h = plate7()
    a = t10.GO1 + 0.02
    f = 180 * (1 - back(t, a, a + 0.30, 1.6))
    P = T_(*L7(0.0, -3.52, 0.874)) @ R_("z", -3) @ S_(0.78)
    X.add(h, P).add(q, P @ R_("x", f))
    m = kto("shef")
    u = io_(t, t10.T0, t10.T2)
    g = Q_(io_(t, a, a + 0.35), 16)
    p = seated(m, z=0.52, foot=0.35, lean=3 - 5 * g + 0.4 * sin(t * 2), tw=-3)
    p.look(own(M, L7(0.0, -4.4, 1.32)), 0.92, roll=-3 + 2 * g)
    p.arm("R", own(M, L7(-0.22, -3.04, 0.850)), el=(1, -0.45, -0.1), hand="flat", dir_=(-0.55, 1, -0.12), palm=(0, 0.05, -1))
    p.arm("L", own(M, L7(0.22, -3.04, 0.850)), el=(-1, -0.45, -0.1), hand="flat", dir_=(0.55, 1, -0.12), palm=(0, 0.05, -1))
    boss(m, p, X, tx, M, smile=0.2 + Q_(0.6 * g, 10), up=Q_(0.4 * g, 10), dn=0.2, lid=0.12, glasses=True)
    desklight(X, 1.2)
    E, A = vlerp(L7(0.07, -4.44, 1.24), L7(0.02, -4.26, 1.26), u), vlerp(L7(0.02, -2.9, 0.80), L7(0.0, -2.9, 0.79), u)
    sh = shake(t, [(a + 0.22, 0.005, 6.0)])
    v = (np.asarray(E) + sh, np.asarray(A) + sh * 0.6, 38, mix(2.0, -0.5, u))
    return [SKY(v), Near((pl, X, v, (L7(0, -3.0, 1.0), 1.7)), line=0.010, key=324)]


for f_ in (s5a, s5b, s6a, s1c):
    f_.build = things
