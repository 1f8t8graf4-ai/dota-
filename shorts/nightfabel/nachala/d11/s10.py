"""Сцены 10–13 в новом виде: Юля под вывеской больницы надевает нос на тебя → белая перчатка с дорогими часами тянется за сотней,
тени клоуна и ботинка, пинок, ладони в пол, нос катится к тапочкам → полотенце в гриме, Лёша в дверях → полотенце замерло →
Лёша отвечает спокойно, нос берут не сразу."""
from obsch14 import *
import bolnitsa14, bolnitsa11 as BO, f15 as _f, chasy12, rty14 as RT_, lesha11 as LE, lesha13, yulya11 as YU, yulya14 as YU14, kozha11 as Zh
from f15 import *
from f15 import _V
from forma import grid, rbox

DUR = VR.DUR["s10"]
T11, UDAR, TN, T12, TL, T13, TZ_ = 4.75, 7.62, 8.30, 10.20, 11.62, 15.80, 18.55
K15 = otrezki([(TN, _f.TB), (T12, 4.58)])
SL_L = VR.rot("s10", "r12b", "r12c", "r13c")
SK = mat2("f4fafc", "c4d4de", "6c8494", "2c3c4c", "ffffff", "9cb4c0", hard=0, hiw=0.9, line=0.35)
HROM = mat2("f0f6fc", "9cacbc", "3c4c60", "141c28", "ffffff", "b0c0d0", hard=0, hiw=1.0, line=0.35, ref=0.14)
VODA = mat2("e8b8c0", "c88c98", "6c5064", "302434", "ffffff", "d8a0ac", hard=0, hiw=1.0, line=0.10)
KRV, KBV, KZV = (mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.8, line=0.0) for a, b, d, e in (("f0606c", "d84454", "802c40", "401824"), ("88a8f0", "6488dc", "384c84", "1c2444"), ("fcdc90", "f0c464", "947040", "483420")))
PLT = [mat2(a, b, d, e, "c8d8e8", b, hard=0, hiw=0.35, line=0.10) for a, b, d, e in (("6c7c94", "54647c", "2c3850", "141c2c"), ("586880", "44546c", "243048", "101828"))]
POLO = mat2("fcf6ee", "e4dcd8", "9c94ac", "4c4860", "ffffff", "d0c8d0", hard=0, hiw=0.05, line=0.35)
MKR, MBL, MSN = (mat2(a, b, d, e, a, b, hard=0, hiw=0.05, line=0.0) for a, b, d, e in (("ec5058", "d43c48", "7c2438", "3c1420"), ("ffffff", "f4f0f4", "b4acc0", "54506c"), ("6c90ec", "4c70d0", "2c3c78", "141c40")))
_i0 = _f.init


def init():
    if "с10" in _V:
        return
    bolnitsa14.init(), _i0(), YU.init() if hasattr(YU, "init") else None
    _V["с10"] = 1
    _V["pl"].tn = np.array([0.74, 0.70, 0.78, 1.0, 0.5])
    g = Geo()  # раковина
    P = [(0.0, -0.150), (0.030, -0.150), (0.10, -0.138), (0.165, -0.085), (0.190, -0.012), (0.205, 0.0), (0.225, 0.0), (0.232, -0.014), (0.215, -0.090), (0.13, -0.175), (0.0, -0.19)]
    g.lathe(P, SK, T_(0, 0.22, 0.86) @ np.diag([1.18, 0.86, 1.0, 1.0]), 60, 60)
    g.lathe([(0, -0.126), (0.118, -0.126)], VODA, T_(0, 0.22, 0.86) @ np.diag([1.18, 0.86, 1.0, 1.0]), 60, 60)
    g.lathe([(0.0, 0.0), (0.030, 0.0), (0.030, 0.012), (0.018, 0.020), (0.016, 0.10), (0, 0.10)], HROM, T_(0, 0.425, 0.855), 28, 50)
    g.tube([(0, 0.425, 0.94), (0, 0.42, 1.00), (0, 0.37, 1.030), (0, 0.31, 1.015), (0, 0.300, 0.985)], 0.013, HROM, 20)
    for s in (-1, 1):
        g.lathe([(0, 0), (0.020, 0), (0.022, 0.030), (0.028, 0.034), (0.028, 0.050), (0, 0.054)], HROM, T_(s * 0.085, 0.425, 0.855), 24, 50)
    _V["раковина"] = g.done()
    g = Geo()  # пол туалета и коридора
    for i in range(-6, 7):
        for j in range(-8, 7):
            rbox(g, (i * 0.30 + 0.05, j * 0.30 + 0.62, -0.010), (0.294, 0.294, 0.03), 0.004, PLT[(i + j) % 2], n=1)
    _V["пол туалета"] = g.done()
    g = Geo()
    g.tube([(0, 0.300, 0.985), (0.001, 0.299, 0.90), (0.0, 0.300, 0.735)], 0.0055, mat2("f0f8ff", "c0d8e8", "7c98b0", "3c5068", "ffffff", "e0f0ff", hard=0, hiw=1.0, line=0.1), 14)
    _V["струя"] = g.done()


def zavitki(t):
    """Краска расходится по воде цветными полосами."""
    g = Geo()
    for i, m in enumerate((KRV, KBV, KZV, KRV)):
        a0 = 1.571 * i + 1.3 * t
        P = [(0.012 + 0.100 * u, a0 + 2.6 * u) for u in np.linspace(0, 1, 26)]
        for (r0, a), (r1, b) in zip(P, P[1:]):
            w0, w1 = 0.020 * sin(pi * r0 / 0.116) + 0.003, 0.020 * sin(pi * min(r1, 0.115) / 0.116) + 0.003
            q = [((r0 - w0 / 2) * cos(a), (r0 - w0 / 2) * sin(a)), ((r0 + w0 / 2) * cos(a), (r0 + w0 / 2) * sin(a)), ((r1 + w1 / 2) * cos(b), (r1 + w1 / 2) * sin(b)), ((r1 - w1 / 2) * cos(b), (r1 - w1 / 2) * sin(b))]
            g.face([(1.18 * x, 0.22 + 0.86 * y, 0.7355 + 0.0003 * i) for x, y in q], m)
    return g.done()


def polotence(A, B, t, dl=0.30, prog=0.045):
    """Полотенце между руками A и B: верх провис, низ складками; на нём следы красного, белого и синего грима."""
    A, B = np.asarray(A, "f8"), np.asarray(B, "f8")
    ax = un(B - A)
    nz = un(np.cross(ax, [0, 0, 1.0]))
    if nz[1] > 0:
        nz = -nz

    def P(u, v, d=0.0):
        s = np.sin(pi * u)
        x = A[None] if False else None
        base = [A[k] + (B[k] - A[k]) * u for k in range(3)]
        w = 0.012 * np.sin(5.5 * pi * u + 0.6) * (0.35 + v) + 0.010 * np.sin(2.2 * pi * u + 2.4 * v)
        down = prog * s + dl * v * (1 - 0.10 * np.cos(2 * pi * u))
        return base[0] + nz[0] * (w + d), base[1] + nz[1] * (w + d), base[2] - down

    g = Geo()
    grid(g, lambda u, v: P(u, v), 44, 26, POLO), grid(g, lambda u, v: P(u, v, -0.004), 44, 26, POLO, flip=True)
    for (cu, cv, ru, rv, m) in ((0.46, 0.40, 0.17, 0.10, MKR), (0.68, 0.24, 0.10, 0.09, MSN), (0.26, 0.24, 0.10, 0.10, MSN), (0.52, 0.17, 0.12, 0.045, MKR), (0.50, 0.66, 0.13, 0.06, MKR)):
        f = lambda r, a: P(cu + ru * r * np.cos(2 * pi * a) * (1 + 0.22 * np.sin(6 * pi * a + 9 * cu)), cv + rv * r * np.sin(2 * pi * a) * (1 + 0.25 * np.sin(8 * pi * a + 5 * cv)), 0.0022)
        grid(g, f, 6, 40, m), grid(g, f, 6, 40, m, flip=True)
    return g.done()


# ------------------------------------------------------------ 10: Юля
def k1(t):
    """Из красного — нос в её руке, за ней вывеска; к концу строки рука подносит нос к тебе."""
    init()
    a = io_(t, 0.10, 1.25)
    b = in_(t, 3.95, T11, 1.8)
    E = np.array([0.02, -0.72, 1.46])
    P = dict(look=-0.10, lookY=0.02, open=0.47 * (1 - 0.95 * min(1, gorb(t, 2.35, 2.52))), mouth="ulyb", by=-0.18, bi=-0.18, bo=0.06, browUp=0.0)
    m = Obem("yulya", np.array([0.02, 0.60, 1.40]), P, lean=1 + 3 * b, roll=-1.5, yaw=9 - 5 * a, nod=-1 + 2.0 * sin(1.3 * t), tilt=-4 - 3 * io_(t, 2.3, 3.0), k=0.94, L=(-0.70, -0.55, 0.46))
    m.ruka(1, np.array([0.225, 0.58, 0.82]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.7, -0.2))
    W = vlerp(np.array([-0.098, 0.300, 1.235]) + np.array([0, 0, 0.004 * sin(2 * t)]), np.array([-0.075, 0.150, 1.330]), io_(t, 3.80, 4.45))
    m.ruka(-1, W, [("open2", 0.70), ("relax", 0.30)], un(np.array([0.60, -0.68, 0.02 + 0.25 * b])), un(np.array([0.05, 0.50, -0.86])), None, (-0.55, 0.3, -0.8))
    X, N_ = Kucha(), Kucha()
    m.v_scenu(X), YU.pryadi(X, m, t), YU14.nadet(m, BO._Q["tx"], X)
    J = m.arms[1]["J"]
    c0 = J[[0, 3, 9, 6], :3].mean(0) + np.array([0.002, -0.012, 0.031])
    c1 = E + np.array([0.0, 0.085, -0.012])
    d0 = c0 - E
    v = (E, vlerp(E + d0 * (1.36 / d0[1]) + [0.018, 0, -0.095], (0.012, 1.0, 1.445), a), mix(15.0, 26.5, a), 0.0)
    (N_ if b > 0 else X).add(BO._Q["нос"], T_(*vlerp(c0, c1, b)))
    for Q in (X, N_):
        Q.light((0.75, 1.55, 2.0), "ffe6c0", 2.2, 1.2), Q.light((-0.85, 1.35, 1.9), "bfe4ff", 1.9, 0.6)
    H_ = Kucha()
    H_.add(BO._Q["вход"])
    kino.look(vin=0.26, con=0.16, sat=1.06, bloom=0.05)
    L = [Far((BO._Q["день"], H_, v, ((0, 2.6, 1.6), 5.0)), soft=1.6, dim=0.80), BO.sl(BO._Q["лицо день"], X, v, m, ("юля10", t), ((0, 0.6, 1.3), 0.6), key=801)]
    if b > 0:
        L.append(Near((BO._Q["лицо день"], N_, v, ((0, -0.4, 1.4), 0.6)), line=0.004, key=802))
    return L


# ------------------------------------------------------------ 11: сотня и пинок
def ten(c, v, t):
    """Тени на полу: клоун согнулся, сзади замахивается огромный ботинок."""
    w = cam(v)
    kk = c.getTotalMatrix().getScaleX()

    def pr(P):
        o = []
        for x, y in P:
            d = w.R @ (np.array([x, y, 0.004]) - w.E)
            z = max(d[2], 0.02)
            o.append((540 + 1080 * w.F / w.W * d[0] / z, 960 - 1080 * w.F / w.W * d[1] / z))
        return o

    def pyatno(P, a=0.62):
        c.drawPath(kit.poly(pr(P)), pt("1c0c34", a, blur=7))

    kr = lambda x, y, r, n=22: [(x + r * cos(2 * pi * i / n), y + r * sin(2 * pi * i / n)) for i in range(n)]
    s = 1.0
    n = max(0.0, t - UDAR)
    up = np.array([0.30 * io_(n, 0, 0.35), 0.55 * io_(n, 0, 0.35)])
    O = np.array([-0.12, 1.24]) + up  # таз клоуна
    SY = np.array([0.95, 1.75])
    q = lambda *P: [tuple(O + SY * np.array(p)) for p in P]
    p_ = skia.Path()
    for P in (q((-0.06, -0.02), (-0.10, -0.16), (-0.10, -0.33), (-0.19, -0.33), (-0.19, -0.37), (-0.02, -0.37), (-0.02, -0.18), (0.05, -0.16), (0.06, -0.33), (0.0, -0.33), (0.0, -0.37), (0.16, -0.37), (0.13, -0.16), (0.10, -0.02)),
              q((-0.11, 0.0), (-0.08, 0.10), (0.06, 0.13), (0.24, 0.06), (0.32, -0.05), (0.24, -0.12), (0.10, -0.08), (-0.04, -0.10)),
              q((0.24, -0.02), (0.27, -0.24), (0.29, -0.38), (0.35, -0.38), (0.33, -0.24), (0.33, 0.0)),
              q((0.26, -0.02), (0.31, -0.20), (0.35, -0.30), (0.39, -0.29), (0.35, -0.12), (0.33, 0.0))):
        p_.addPath(kit.poly(pr(P)))
    for x, y, r in ((0.40, -0.04, 0.075), (0.45, 0.02, 0.05), (0.36, 0.03, 0.05), (0.47, -0.07, 0.05), (0.40, -0.12, 0.05), (0.34, -0.09, 0.045), (0.51, -0.045, 0.022)):
        p_.addPath(kit.poly(pr([tuple(O + SY * np.array(k)) for k in kr(x, y, r)])))
    u = in_(t, 6.75, UDAR, 2.2)
    za = io_(t, 6.05, 6.70)
    if za > 0:  # ботинок: замах назад и удар
        B = vlerp(np.array([-0.86, 0.78]), np.array([-0.62, 0.84]), za) + np.array([0.35, 0.18]) * u - np.array([0.10, 0.02]) * gorb(t, 6.5, 7.2)
        a = rad_(mix(-24, 20, u))
        rot = lambda x, y: (B[0] + x * cos(a) - y * sin(a), B[1] + 0.22 + 1.6 * (x * sin(a) + y * cos(a)))
        p_.addPath(kit.poly(pr([rot(*p) for p in ((-0.13, 0.30), (-0.13, -0.10), (0.14, -0.10), (0.21, -0.07), (0.22, 0.0), (0.17, 0.045), (0.07, 0.055), (0.01, 0.12), (0.0, 0.30), (-0.02, 0.62), (-0.18, 0.62))])))
    p_.setFillType(skia.PathFillType.kWinding)
    c.save()
    c.drawPath(p_, pt("1c0c34", 0.60, blur=7))
    c.restore()


def ruki11(t, v, E):
    pl = _V["pl"]
    n = max(0.0, t - UDAR)
    old = Ob.MAT["maks"]
    Ob.MAT["maks"] = {k: (_f.PERCH if k in ("kist", "nogot") else (_f.KURT if k == "tkan" else (_f.SHTB if k == "rub" else x))) for k, x in old.items()}
    Q, Q2 = Kucha(), Kucha()
    try:
        m = pov(E, dz=-0.17, dy=-0.10, lean=26)
        if t < UDAR:
            u = io_(t, T11 + 0.35, 6.55)
            W1 = np.array([-0.075, 0.385, 0.088])
            W = vlerp(np.array([-0.21, 0.22, 0.34]), W1, u) + np.array([0.0025 * sin(9 * t), 0.012 * sin(3.1 * t) * u, 0.0025 * sin(7 * t)])
            m.ruka(1, W, [("open2", max(0.0, 0.75 * (1 - u)) + 0.10), ("relax", 0.25 * (1 - u) + 0.90 * u)], un(np.array([0.36, 0.66, -0.52])), un(np.array([-0.20, 0.45, 0.86])), None, (-0.8, -0.3, 0.25))
            Q.add(*chasy12.nadet(m, len(m.arms) - 1, 0.0))
        else:  # пинок: летишь вперёд, обе ладони в пол
            h = in_(n, 0.03, 0.24, 1.6)
            for sd in (1, -1):
                f = un(np.array([-sd * 0.16, 0.94, -0.10 + 0.0 * h]))
                P = np.array([-sd * 0.155, 0.80, 0.026])
                m.ruka(sd, vlerp(P + np.array([0, -0.16, 0.30]), P, h), [("ладонь14" if "ладонь14" in kist10.POZY else "press", 1.0)], f, un(np.array([0, 0.12, 1.0])), None, (-sd * 0.8, -0.2, 0.5))
                if sd == 1:
                    Q.add(*chasy12.nadet(m, len(m.arms) - 1, 0.0))
        m.v_scenu(Q)
    finally:
        Ob.MAT["maks"] = old
    return Q


def k2(t):
    init()
    pl = _V["pl"]
    n = max(0.0, t - UDAR)
    q = io_(t, T11, 6.3)
    tr = 0.016 * exp(-n * 8) * sin(n * 66) if n > 0 else 0.0
    fl = in_(n, 0.0, 0.24, 1.3)
    E = np.array([0.0, mix(-0.16, -0.05, q) + 0.36 * fl, mix(0.86, 0.60, q) - 0.18 * fl + tr])
    A = np.array([0.0, mix(0.55, 0.50, q) + 0.42 * fl, mix(0.0, 0.0, q) + 0.04 * fl + tr])
    v = (E, A, 52.0 + 8 * gorb(t, UDAR, UDAR + 0.3), mix(3.0, 0.0, q) - 5.0 * exp(-n * 5) * sin(n * 22) * (n > 0))
    X, Y = Kucha(), Kucha()
    X.add(_V["манеж"])
    if n > 0:
        zn = 0.05 + 0.34 * n * 1.2 - 1.9 * n * n + 0.0
        Y.add(BO._Q["нос"], T_(0.05 + 0.30 * n, 0.46 + 2.1 * n, max(0.044, 0.34 - 1.5 * n * n)) @ S_(1.76))
    s = 0.004 * sin(6 * t)
    Y.add(_V["сотня"], T_(0.045, 0.565 + 0.03 * n, 0.012 + 0.02 * fl) @ R_("z", -9 + 12 * n) @ S_(1.30))
    for Q in (Y,):
        Q.light((-0.4, -0.4, 1.3), "fff0d8", 1.8, 0.45)
    R = ruki11(t, v, E)
    R.light((-0.4, -0.3, 1.2), "fff0d8", 1.6, 0.35)
    c_ = ((0, 0.5, 0.2), 0.9)
    kino.look(vin=0.30, con=0.14, sat=1.08, bloom=0.10)
    L = [Far((pl, X, v, ((0, 1.0, 0.4), 1.6)), soft=0.6, dim=1.0), lambda c: ten(c, v, t), Near((pl, Y, v, c_), line=0.004, key=811), Near((pl, R, v, c_), line=0.004, key=812)]
    if t < UDAR + 0.02:
        L.append(lambda c: nos_blur(c, 540 + 6 * sin(2 * t), 1890, 150, 0.92, 24))
    return L


def k3(t):
    L = _f.s15b(K15(t))
    b = io_(t, TN + 0.30, 9.55)
    x = mix(-0.34, 0.42, b)
    E = np.array([x, mix(0.30, 0.62, b), 0.150])
    v = (E, E + np.array([mix(0.06, 0.13, b), 1.0, -0.235]), 39.0, 0.0)
    for l in L:
        l.r = (l.r[0], l.r[1], v, *l.r[3:])
    return L


# ------------------------------------------------------------ 12: полотенце
def ruki_pol(m, A, B):
    """Обе руки держат полотенце за верхние углы: кулак вокруг ткани."""
    for sd, P in ((1, A), (-1, B)):
        s = -1 if sd == 1 else 1
        f = un(np.array([-s * 0.30, 0.62, 0.34]))
        m.ruka(sd, np.asarray(P) - f * 0.082 + np.array([0, 0, 0.004]), [("kulak", 1.0)], f, un(np.array([s * 0.45, -0.25, 0.86])), None, (s * 0.8, -0.2, -0.6))


def k4(t):
    """Полотенце сползает с глаз: на нём твой смех — красный, белый, синий. В раковине цветная вода."""
    init()
    n = t - T12
    u = io_(n, 0.12, 0.80)
    pl = BO._Q["каф"]
    E = np.array([0.0, -0.23, 1.46])
    v = (E, np.array([0.0, mix(0.32, 0.22, u), mix(1.18, 0.90, u)]), 50.0, 1.2 * sin(1.1 * t))
    zam = 1 - io_(t, 11.20, 11.40)
    dx = 0.014 * sin(7.5 * t) * u * zam
    zz = mix(1.545, 1.185, u)
    yy = mix(-0.02, 0.06, u)
    A, B = np.array([-0.135 + dx, yy, zz + 0.010 * sin(7.5 * t) * zam]), np.array([0.135 + dx, yy, zz - 0.010 * sin(7.5 * t) * zam])
    X, Y, R = Kucha(), Kucha(), Kucha()
    X.add(BO._Q["дверь"], T_(-1.5 + 0.0, 0.0, 0) @ T_(1.7, -0.12, 0)).add(_V["пол туалета"])
    Y.add(_V["раковина"]), Y.add(_V["струя"]), Y.add(zavitki(t))
    R.add(polotence(A, B, t, 0.27))
    m = pov(E, dz=-0.24, dy=-0.10, lean=10)
    ruki_pol(m, A, B)
    m.v_scenu(R)
    for Q in (X, Y, R):
        Q.light((-0.6, -0.2, 1.9), "fff0dc", 2.0, 0.28), Q.light((0.7, 0.2, 1.6), "9cc8ff", 1.5, 0.45)
    kino.look(vin=0.36, con=0.16, sat=1.06, bloom=0.08)
    c_ = ((0, 0.2, 1.0), 0.8)
    return [Far((pl, X, v, ((0, 0.6, 1.2), 1.6)), soft=2.0, dim=0.85), Near((pl, Y, v, c_), line=0.004, key=821), v_sloy(pl, R, v, c_, 822, L=(-0.5, -0.5, 0.75))]


# ------------------------------------------------------------ Лёша
def lesha_(t, rot=True, ulyb=1.0, look=0.02, lookY=-0.06, nod=0.0, nos=True, ruk=1.0):
    o, f, zh = RT_.rech(t, SL_L)
    gov = min(1.0, o * 3 + zh)
    mg = max(gorb(t, 12.45, 12.62), gorb(t, 14.62, 14.78), gorb(t, 17.35, 17.52), gorb(t, 20.02, 20.20))
    P = dict(look=look, lookY=lookY, open=0.46 * (1 - 0.95 * min(1, mg)), mouth="ulyb" if gov < 0.12 and ulyb > 0.5 else "spok", talk=0.95 * o, wi=f + 0.55 * ulyb, szh=zh, by=-0.20 * ulyb - 0.02, bi=-0.16 + 0.12 * ulyb, bo=0.05, browUp=0.0)
    m = Obem("lesha", np.array([0.115, 0.40, 1.080 + 0.0015 * sin(2.1 * t)]), P, lean=2, roll=5, yaw=-5, nod=-3 + 1.6 * o + nod, tilt=5, k=0.90, L=(-0.70, -0.55, 0.46))
    m.ruka(-1, np.array([-0.055, 0.405, 0.700]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([-1.0, -0.2, 0.0])), None, (-0.4, 0.8, -0.2), r=(0.049, 0.043, 0.036))
    m.ruka(1, vlerp((0.215, 0.33, 0.74), (0.190, 0.165, 0.955), ruk), [("open2", 0.75), ("relax", 0.25)], un(np.array([-0.62, -0.66, -0.16])), un(np.array([-0.05, 0.50, -0.86])), None, (0.55, 0.3, -0.8), r=(0.049, 0.043, 0.036))
    X = Kucha()
    m.v_scenu(X), LE.maska(X, m)
    J = m.arms[1]["J"]
    c = J[[0, 3, 9, 6], :3].mean(0) + np.array([0.004, -0.012, 0.031])
    if nos:
        X.add(BO._Q["нос"], T_(*c))
    X.add(_V["пол туалета"])
    X.add(BO._Q["дверь"]).add(lesha13.shtany(), T_(0.078, 0.425, 0))
    for s in (-1, 1):
        X.add(_V["тапок", 3], T_(0.078 + s * 0.060, 0.405, 0.0) @ R_("z", s * 8) @ S_(1.18))
    X.light((0.62, 1.15, 1.75), "ffd09a", 1.0, 1.15), X.light((-0.55, -0.35, 1.55), "dff0ff", 0.9, 0.22)
    return X, m, c


def k5(t):
    """Дверь: тапочки, ладошка с носом, лицо. Говорит спокойно и всерьёз."""
    init()
    a = io_(t, TL + 0.10, 12.55)
    z = io_(t, 12.6, T13)
    E = vlerp(np.array([0.02, -1.02, 0.62]), np.array([0.02, -0.90 + 0.10 * z, 1.10]), a)
    v = (E, vlerp(np.array([0.075, 0.45, 0.30]), np.array([0.072, 0.45, 1.035 + 0.010 * z]), a), mix(33.0, 27.0, a), 0.0)
    X, m, c = lesha_(t)
    kino.look(vin=0.28, con=0.16, sat=1.06, bloom=0.05)
    return [BO.sl(BO._Q["лицо каф"], X, v, m, ("лёша10", t), ((0.1, 0.5, 0.8), 1.2), key=831)]


def k6(t):
    """«И ты, гений»: полотенце в руках замерло, Лёша ждёт в дверях."""
    init()
    n = t - T13
    st = io_(t, 16.62, 16.72)  # замер
    E = np.array([0.0, -1.30, 1.33])
    v = (E + np.array([0, 0.05 * io_(t, 16.7, TZ_), 0]), np.array([0.055, 0.40, 1.015]), 31.0, 0.6 * sin(0.9 * t))
    X, m, c = lesha_(t, look=0.0, lookY=-0.10)
    dx = 0.012 * sin(8.5 * t) * (1 - st)
    A, B = E + np.array([-0.125 + dx, 0.44, -0.205 + 0.012 * sin(8.5 * t) * (1 - st)]), E + np.array([0.125 + dx, 0.44, -0.205 - 0.012 * sin(8.5 * t) * (1 - st)])
    R = Kucha()
    R.add(polotence(A, B, t, 0.24))
    mm = pov(E, dz=-0.24, dy=-0.10, lean=8)
    ruki_pol(mm, A, B)
    mm.v_scenu(R)
    R.light((-0.6, -1.4, 1.9), "fff0dc", 1.6, 0.45), R.light((0.6, -0.4, 1.6), "ffd09a", 1.2, 0.5)
    kino.look(vin=0.30, con=0.16, sat=1.06, bloom=0.05)
    pl = BO._Q["каф"]
    return [BO.sl(BO._Q["лицо каф"], X, v, m, ("лёша10", t), ((0.1, 0.5, 0.8), 1.2), key=832), v_sloy(pl, R, v, (tuple(E + [0, 0.45, -0.3]), 0.5), 833, L=(-0.5, -0.5, 0.75))]


def k7(t):
    """Лицо Лёши близко: ответил ровно. Твоя рука берёт нос не сразу."""
    init()
    z = io_(t, TZ_, DUR)
    h = io_(t, 19.95, 20.42)
    un_ = io_(t, 20.48, DUR + 0.25)
    v = (np.array([0.03, -0.72 + 0.07 * z, 1.115]), np.array([0.088, 0.45, 1.072 - 0.014 * h]), 20.5, 0.0)
    X, m, c = lesha_(t, ulyb=0.25, look=0.02, lookY=0.02, nos=False)
    R = Kucha()
    c = c + np.array([-0.03, -0.12, 0.03]) * un_
    R.add(BO._Q["нос"], T_(*c))
    if h > 0:
        mm = pov(v[0], dz=-0.26, dy=-0.10, lean=8)
        f, b_ = un(np.array([-0.78, 0.50, 0.34])), un(np.array([-0.28, -0.76, 0.56]))
        W1 = c - f * 0.132 + b_ * 0.022 + np.array([0, -0.006, 0.006])
        mm.ruka(-1, vlerp(W1 + np.array([0.12, -0.20, -0.16]), W1, h), [("shchepot14", h), ("relax", 1 - h)] if h < 1 else [("shchepot14", 1.0)], f, b_, None, (0.8, -0.3, -0.5))
        mm.v_scenu(R)
    R.light((-0.5, -0.6, 1.6), "fff0dc", 1.2, 0.4), R.light((0.6, 0.4, 1.4), "ffd09a", 1.0, 0.4)
    kino.look(vin=0.32, con=0.16, sat=1.06, bloom=0.05)
    pl = BO._Q["каф"]
    return [BO.sl(BO._Q["лицо каф"], X, v, m, ("лёша10", t), ((0.1, 0.5, 0.8), 1.2), key=834), v_sloy(pl, R, v, (tuple(c), 0.4), 835, L=(-0.7, -0.55, 0.46))]


kist10.POZY.setdefault("shchepot14", dict(index=(-2, 44, 40, 14), middle=(0, 48, 44, 18), ring=(-1, 56, 50, 22), little=(-3, 62, 52, 24), thumb=(-2, 40, 4, 12, 10)))
for f_ in (k1, k2, k3, k4, k5, k6, k7):
    f_.build = init
SHOTS = [(k1, 0.0, None), (k2, T11, None), (k3, TN, None), (k4, T12, None), (k5, TL, None), (k6, T13, None), (k7, TZ_, None)]
TITLES = []


def top(c, t):
    if t < 0.45:  # красный из стоп-сигнала собирается в нос
        k = 1 - io_(t, 0.04, 0.42)
        r = 230 + 1500 * k
        c.drawCircle(540, 800, r, pt(sh=skia.GradientShader.MakeRadial(skia.Point(540, 800), r, [C("ff5040", 0.95 * k), C("d8201c", 0.95 * k), C("b01010", 0.0)], [0, 0.55, 1])))
    a = in_(t, T11 - 0.22, T11 - 0.03, 1.6) * (1 - io_(t, T11 + 0.02, T11 + 0.22))
    if a > 0.01:
        c.drawPaint(pt("c81c1c", 0.96 * a))
    if 0 <= t - UDAR < 0.10:
        c.drawPaint(pt("ffffff", 0.38 * (1 - (t - UDAR) / 0.10)))
