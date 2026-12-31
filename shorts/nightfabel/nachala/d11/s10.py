"""Сцены 10–13 в новом виде: Юля под вывеской больницы надевает нос на тебя → белая перчатка с дорогими часами тянется за сотней,
тени клоуна и ботинка, пинок, ладони в пол, нос катится к тапочкам → полотенце в гриме, Лёша в дверях → полотенце замерло →
Лёша отвечает спокойно, нос берут не сразу."""
from obsch14 import *
import bolnitsa14, bolnitsa11 as BO, f15 as _f, chasy12, rty14 as RT_, lesha11 as LE, lesha13, yulya11 as YU, yulya14 as YU14, kozha11 as Zh
from f15 import *
from f15 import _V
from forma import grid, rbox

import sys, s10n as N16, f26 as F26, s10_kadry as KD, s10r as R10
from hvat14 import Hvat, korob
from stol_kadry14 import karta

DUR = VR.DUR["s10"]
TBAB, TBEY, TPES, TCHAT, TVYV, TNOS = 1.52, 3.36, 4.35, 5.30, 6.64, 7.60  # деньги отодвинула; бейдж; переписка; вывеска; нос тебе
T11, UDAR, TN, T12, TL, TLAD, T13, T13B, TBR, TZ_ = 9.64, 12.90, 13.55, 15.48, 17.12, 20.42, 22.78, 24.42, 25.92, 27.02
K15 = karta([(TN, _f.TB), (T12, 4.58)])
K1 = karta([(TNOS, 1.95), (8.69, 3.62), (T11, 4.75)])
K2 = karta([(T11, 4.75), (11.55, 6.45), (UDAR, 7.62), (TN, 8.30)])
K4 = karta([(T13, 10.72), (23.90, 11.20), (24.10, 11.40), (T13B, 11.62)])
T11_, UDAR_, T12_ = 4.75, 7.62, 10.20
SL_L = VR.rot("s10", 19.2, 22.6) + VR.rot("s10", 27.0)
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
    import vhod17
    vhod17.init()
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
    g = Geo()  # створка двери: филёнки, ручка с накладкой, стальной отбойник, табличка
    rbox(g, (-0.435, 0, 1.09), (0.86, 0.042, 2.12), 0.006, BO.DVER, n=2)
    for z, h_ in ((1.62, 0.78), (0.72, 0.62)):
        rbox(g, (-0.435, -0.020, z), (0.62, 0.010, h_), 0.004, PLT[0], n=2), rbox(g, (-0.435, -0.025, z), (0.56, 0.008, h_ - 0.06), 0.003, BO.DVER, n=2)
    rbox(g, (-0.435, -0.024, 0.16), (0.80, 0.004, 0.24), 0.002, HROM, n=1)
    for s in (-1, 1):
        rbox(g, (-0.80, s * 0.024, 1.03), (0.044, 0.006, 0.22), 0.003, HROM, n=2)
        g.tube([(-0.80, s * 0.024, 1.07), (-0.80, s * 0.062, 1.07), (-0.775, s * 0.070, 1.07), (-0.69, s * 0.070, 1.07)], 0.0085, HROM, 16)
    _V["створка"] = g.done()
    for i, (A_, B_) in enumerate(((("ffffff", "ece8ec", "a09cb0", "54506c"), ("f07070", "d84c54", "7c2438", "3c1420")), (("fff0a0", "f8d050", "a87828", "5c3810"), ("7cb0f0", "4c84d8", "28447c", "142244")))):
        g = Geo()
        ma, mb = (mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.05, line=0.15) for a, b, d, e in (A_, B_))
        for q in range(9):
            z0, z1 = 0.030 + 0.016 * q, 0.030 + 0.016 * (q + 1)
            rr_ = lambda z: 0.0270 + 0.0035 * abs((z - 0.08) / 0.06) + 0.0012 * sin(90 * z)
            g.lathe([(rr_(z0), z0), (rr_((z0 + z1) / 2) + 0.0010, (z0 + z1) / 2), (rr_(z1), z1)], (ma, mb)[q % 2], None, 28, 40)
        _V["носок", i] = g.done()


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
def k1_(t):
    """Из красного — нос в её руке, за ней вывеска; к концу строки рука подносит нос к тебе."""
    init()
    a = io_(t, 0.10, 1.25)
    b = in_(t, 3.95, T11_, 1.8)
    E = np.array([0.02, -0.72, 1.46])
    P = dict(look=-0.10, lookY=0.02, open=0.47 * (1 - 0.95 * min(1, gorb(t, 2.35, 2.52))), mouth="ulyb", by=-0.18, bi=-0.18, bo=0.06, browUp=0.0)
    m = Obem("yulya", np.array([0.02, 0.60, 1.40]), P, lean=1 + 3 * b, roll=-1.5, yaw=9 - 5 * a + 3.0 * sin(1.9 * t), nod=-1 + 2.6 * sin(2.6 * t), tilt=-4 - 5 * io_(t, 2.3, 3.0) + 1.5 * sin(1.5 * t), k=0.94, L=(-0.70, -0.55, 0.46))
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


def ka(t):
    init()
    return KD.ka(t)


def kb(t):
    init()
    return N16.kruzhka(t, TBAB, TBEY, KB2)


def kv(t):
    init()
    return KD.kv(t, TBEY, TPES)


def kg(t):
    init()
    return KD.kg(t, TCHAT)


def k1(t):
    """Сверху вниз: вывеска «ДЕТСКАЯ БОЛЬНИЦА» → под ней Юля с красным носом → надевает его тебе."""
    L = k1_(K1(max(t, TNOS)))
    u = io_(t, TVYV + 0.12, TNOS + 0.20)
    if t < TNOS + 0.25:
        f = L[0]
        v = L[0].r[2]
        E, A, fo, ro = v
        d = A - E
        L0 = np.linalg.norm(d)
        A2 = E + L0 * np.array([0.0, cos(rad_(18.5)), sin(rad_(18.5))])
        v = (E, vlerp(A2, A, u), mix(17.5, fo, u), ro)
        for l in L:
            l.r = (l.r[0], l.r[1], v, *l.r[3:])
        f.soft = 1.6 * u
    return L


# ------------------------------------------------------------ 11: сотня и пинок
def ten(c, v, t):
    """Тени на полу: клоун согнулся за сотней (штаны пузырём, парик, огромные башмаки), сзади замахивается ботинок. И плотная тень под самой купюрой и рукой."""
    w = cam(v)
    kk = c.getTotalMatrix().getScaleX()

    def pr(P):
        o = []
        for x, y in P:
            d = w.R @ (np.array([x, y, 0.004]) - w.E)
            z = max(d[2], 0.02)
            o.append((540 + 1080 * w.F / w.W * d[0] / z, 960 - 1080 * w.F / w.W * d[1] / z))
        return o

    n = max(0.0, t - UDAR_)
    up = np.array([0.30 * io_(n, 0, 0.35), 0.55 * io_(n, 0, 0.35)])
    O = np.array([-0.17, 0.80 + 0.012 * sin(5.5 * t) * (n == 0)]) + up
    SY = np.array([1.18, 1.52])
    T_l = lambda x, y: tuple(O + SY * np.array([x, y]))
    p_ = []

    def pl(P, r=0.0):
        p_.append(kit.poly(pr(P)))

    def krug_(x, y, rx, ry=None, a=0.0, m=26):
        ry = rx if ry is None else ry
        pl([T_l(x + rx * cos(q) * cos(a) - ry * sin(q) * sin(a), y + rx * cos(q) * sin(a) + ry * sin(q) * cos(a)) for q in np.linspace(0, 2 * pi, m, endpoint=False)])

    def truba(P, r0, r1):
        P = np.array(P, "f8")
        s_ = np.linspace(0, 1, 14)
        C_ = np.stack([np.interp(s_, np.linspace(0, 1, len(P)), P[:, k]) for k in (0, 1)], 1)
        for q in range(2):
            C_[1:-1] = (C_[:-2] + 2 * C_[1:-1] + C_[2:]) / 4
        for (x, y), q in zip(C_, s_):
            krug_(x, y, mix(r0, r1, q))
        d = np.gradient(C_, axis=0)
        d /= np.linalg.norm(d, axis=1, keepdims=True)
        nn = np.stack([-d[:, 1], d[:, 0]], 1) * (r0 + (r1 - r0) * s_)[:, None]
        pl([T_l(*q) for q in np.concatenate([C_ + nn, (C_ - nn)[::-1]])])

    nog = 1 - 0.6 * io_(n, 0, 0.3)
    for x in (-0.10, 0.07):  # ноги пузырём и башмаки
        truba([(x * 0.5 - 0.02, 0.42), (x * 1.25 - 0.01, 0.42 - 0.20 * nog), (x, 0.42 - 0.36 * nog)], 0.092, 0.040)
        krug_(x + 0.055, 0.42 - 0.400 * nog, 0.105, 0.032), krug_(x + 0.125, 0.42 - 0.392 * nog, 0.040, 0.040)
    krug_(-0.045, 0.475, 0.128, 0.112)  # зад
    truba([(-0.03, 0.51), (0.12, 0.535), (0.25, 0.47)], 0.098, 0.078)
    krug_(0.365, 0.385, 0.062, 0.072)  # голова вниз, парик
    for q, r in ((0.2, 0.046), (1.0, 0.050), (1.8, 0.052), (2.6, 0.050), (3.4, 0.046), (4.2, 0.040)):
        krug_(0.352 + 0.074 * cos(q), 0.405 + 0.072 * sin(q), r)
    krug_(0.425, 0.335, 0.021)  # нос
    truba([(0.26, 0.43), (0.285, 0.28), (0.275, 0.12)], 0.034, 0.020), krug_(0.275, 0.085, 0.030, 0.036)
    truba([(0.22, 0.42), (0.20, 0.27), (0.235, 0.16)], 0.032, 0.022)
    u = in_(t, 6.75, UDAR_, 2.2)
    za = io_(t, 6.05, 6.70)
    if za > 0:  # ботинок: замах назад и удар
        B = vlerp(np.array([-0.86, 0.80]), np.array([-0.60, 0.42]), za) + np.array([0.315, 0.05]) * u - np.array([0.12, 0.02]) * gorb(t, 6.5, 7.2)
        a = rad_(mix(-30, 24, u))
        M_ = lambda x, y: (B[0] + x * cos(a) - y * sin(a), B[1] + x * sin(a) + y * cos(a))
        for P, r0, r1 in (([(-0.09, 0.02), (0.06, 0.0), (0.15, 0.012)], 0.052, 0.050), ([(-0.09, 0.03), (-0.12, 0.22), (-0.20, 0.50)], 0.050, 0.085)):
            truba([M_(*q) for q in P], r0, r1)
        pl([T_l(*M_(*q)) for q in ((-0.14, -0.035), (-0.14, -0.060), (-0.055, -0.060), (-0.050, -0.045), (0.18, -0.052), (0.20, -0.030))])
    for col, al, bl in (("241038", 0.30, 13.0), ("1c0c34", 0.56, 3.0)):  # сперва всё пятно целиком, потом прозрачность: внутри нет швов
        q_ = skia.Paint(Alphaf=al)
        q_.setImageFilter(skia.ImageFilters.Blur(bl * kk, bl * kk))
        c.saveLayer(None, q_)
        for x in p_:
            c.drawPath(x, pt(col))
        c.restore()
    if True:  # купюра лежит: узкая тёмная щель по краю и мягкая тень справа
        a = rad_(-9)
        a += rad_(12 * n)
        bx, by = 0.045, 0.565 + 0.03 * n
        R_a = lambda x, y, dx=0.0, dy=0.0: (bx + dx + x * cos(a) - y * sin(a), by + dy + x * sin(a) + y * cos(a))
        for g_, al, bl, dx, dy in ((0.012, 0.42, 9, 0.016, -0.012), (0.004, 0.70, 2.4, 0.004, -0.004)):
            c.drawPath(kit.poly(pr([R_a(e * (0.1014 + g_), f_ * (0.0430 + g_), dx, dy) for e, f_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))])), pt("1c0c1c", al, blur=bl))
        k = io_(t, T11_ + 0.9, 6.55) * (n < 0.05)  # тень под перчаткой: чем ниже рука, тем темнее и уже
        if k > 0.02:
            c.drawPath(kit.poly(pr([(-0.055 + (0.060 + 0.03 * (1 - k)) * cos(q), 0.505 + 0.012 * sin(3.1 * t) + (0.075 + 0.03 * (1 - k)) * sin(q)) for q in np.linspace(0, 2 * pi, 24, endpoint=False)])), pt("1c0c1c", 0.55 * k, blur=mix(22, 9, k)))


GOR = [mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.05, line=0.25) for a, b, d, e in (("fff0a0", "fcd040", "a87020", "5c3810"), ("ff9088", "ec4c4c", "8c2434", "4c1020"), ("ffffff", "f0ecf0", "a09cb8", "54506c"))]
RYUSH = mat2("fff4b0", "fcd650", "b07c28", "5c3810", "ffffff", "e8b838", hard=0, hiw=0.05, line=0.35)


def naryad(a):
    """Рукав клоуна: крупный горох по ткани и жёлтая рюша на запястье."""
    g = Geo()
    P = np.asarray(a["ruk"], "f8")
    n, m = P.shape[:2]
    d1, d2 = np.gradient(P, axis=0), np.gradient(P, axis=1)
    N = np.cross(d1, d2)
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    C_ = P.mean(1, keepdims=True)
    N *= np.sign(((P - C_) * N).sum(-1, keepdims=True))
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C_[:, 0], axis=0), axis=1))]
    r = 0
    for z in np.arange(s[-1] - 0.055, 0.02, -0.062):
        i = int(np.argmin(np.abs(s - z)))
        for q in range(4):
            j = int((q + 0.5 * (r % 2)) * m / 4) % m
            M = np.eye(4)
            z_ = N[i, j]
            x_ = un(d1[i, j] - z_ * (d1[i, j] @ z_))
            M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x_, np.cross(z_, x_), z_, P[i, j] - z_ * 0.0012
            g.lathe([(0, 0.0034), (0.0090, 0.0028), (0.0135, 0.0008), (0.0140, -0.0010)], GOR[(r + q) % 3], M, 24, 50)
        r += 1
    f = un(a["W"] - a["E"])
    u = un(a["R"][:, 2] - f * (a["R"][:, 2] @ f))
    w = np.cross(f, u)
    c0 = P[-1].mean(0)
    R0 = np.linalg.norm(P[-1] - c0, axis=1).mean()
    for k in range(2):
        def F(p, v, k=k):
            A = 2 * pi * p
            vol = np.sin(11 * A + 1.3 * k) * v
            r_ = R0 * (0.92 + 0.62 * v - 0.12 * k) + 0.0040 * vol
            z = -0.004 + 0.010 * k + 0.016 * v ** 1.4 + 0.0075 * vol
            Q = c0 + f * z[..., None] + (r_ * np.cos(A))[..., None] * u + (r_ * np.sin(A))[..., None] * w
            return Q[..., 0], Q[..., 1], Q[..., 2]

        grid(g, F, 132, 5, RYUSH, cu=True), grid(g, F, 132, 5, RYUSH, cu=True, flip=True)
    return g.done()


def nad_polom(m, a, zmin=0.0035):
    """Кисть не уходит в пол: насколько самая низкая точка ниже пола, настолько поднять запястье."""
    return max(0.0, zmin - float(a["V"][:, 2].min()))


def ruki11(t, v, E, n=0.0):
    old = Ob.MAT["maks"]
    Ob.MAT["maks"] = {k: (_f.PERCH if k in ("kist", "nogot") else (_f.KURT if k == "tkan" else (_f.SHTB if k == "rub" else x))) for k, x in old.items()}
    Q = Kucha()
    try:
        u = io_(t, T11_ + 0.30, 6.45)
        W = vlerp(np.array([-0.215, 0.33, 0.34]), np.array([-0.092, 0.452, 0.090]), u) + np.array([0.0025 * sin(9 * t), 0.010 * sin(3.1 * t) * u, 0.0025 * sin(7 * t)])
        p = 1 - (1 - cl(n / 0.20)) ** 2.0  # от пинка обе ладони шлёпают по полу
        W0 = W
        for _ in range(3):
            m = pov(E, dz=-0.17 + 0.11 * p, dy=-0.06, lean=30)
            if n > 0:
                W = vlerp(W0, np.array([-0.165, 0.830, 0.036]), p)
                m.ruka(-1, vlerp(np.array([0.26, 0.42, 0.20]), np.array([0.190, 0.800, 0.036]), p), [("lezh", 0.99), ("open2", 0.01)], un(np.array([-0.62, 0.80, -0.05])), un(np.array([0.05, 0.08, 1.0])), None, (0.9, -0.2, 0.25))
            a = m.ruka(1, W, [("open2", (max(0.0, 0.75 * (1 - u)) + 0.10) * (1 - p) + 0.01), ("lezh", p), ("relax", 0.25 * (1 - u) + 0.90 * u * (1 - p) + 0.02)], un(vlerp(np.array([0.42, 0.72, -0.34]), np.array([0.62, 0.80, -0.05]), p)), un(vlerp(np.array([-0.20, 0.38, 0.90]), np.array([-0.05, 0.08, 1.0]), p)), None, (-0.8, -0.3, 0.25))
            d = nad_polom(m, m.arms[-1])
            if d <= 0:
                break
            W = W + np.array([0, 0, d + 0.0005])
        Q.add(*chasy12.nadet(m, len(m.arms) - 1, 0.0))
        m.v_scenu(Q)
        for a in m.arms:
            Q.add(naryad(a))
    finally:
        Ob.MAT["maks"] = old
    return Q


def k2_(t):
    """Глазами клоуна: нагибаешься за сотней — опускается вся голова, перчатка почти на купюре."""
    init()
    if t > UDAR_:
        return R10.pinok(t, t - UDAR_, sys.modules[__name__])
    pl = _V["pl"]
    q = io_(t, T11_, 6.35)
    E = np.array([0.02 * (1 - q), mix(-0.14, 0.10, q), mix(0.92, 0.47, q) + 0.004 * sin(3 * t)])
    A = np.array([0.0, mix(0.62, 0.545, q), 0.0])
    v = (E, A, mix(50.0, 46.0, q), mix(3.0, -1.0, q))
    X, Y = Kucha(), Kucha()
    X.add(_V["манеж"])
    Y.add(_V["сотня"], T_(0.030, 0.600, 0.0050) @ R_("z", -9) @ S_(1.0))
    Y.light((-0.4, -0.4, 1.3), "fff0d8", 1.8, 0.45)
    R = ruki11(t, v, E)
    R.light((-0.4, -0.3, 1.2), "fff0d8", 1.6, 0.35)
    c_ = ((0, 0.5, 0.2), 0.9)
    kino.look(vin=0.30, con=0.14, sat=1.08, bloom=0.10)
    te = lambda c: N16.pyatno(c, v, (-0.02 + 0.03 * q, 0.55 + 0.03 * q, 0.004), 0.075, 0.055, 0.42 * q, 20)
    L = [Far((pl, X, v, ((0, 1.0, 0.4), 1.6)), soft=0.6, dim=1.0), te, Near((pl, Y, v, c_), line=0.004, key=811), Near((pl, R, v, c_), line=0.004, key=812)]
    if q < 0.9:
        L.append(lambda c: nos_blur(c, 540 + 6 * sin(2 * t), 1890, 150, 0.92 * (1 - q), 24))
    return L


def kp(t):
    """Пинок со стороны: клоун нагнулся, огромный ботинок."""
    init()
    return _f.s15a(KP(t))


KP = karta([(12.10, 1.52), (UDAR, _f.PINOK), (TN, _f.PINOK + 0.62)])


def k2(t):
    return k2_(K2(t))


def k3(t):
    init()
    return N16.sharik(t, TN, T12)


# ------------------------------------------------------------ 12: полотенце
def ruki_pol(m, A, B):
    """Обе руки держат полотенце за верхние углы: кулак вокруг ткани."""
    for sd, P in ((1, A), (-1, B)):
        s = -1 if sd == 1 else 1
        f = un(np.array([-s * 0.30, 0.62, 0.34]))
        m.ruka(sd, np.asarray(P) - f * 0.082 + np.array([0, 0, 0.004]), [("kulak", 1.0)], f, un(np.array([s * 0.45, -0.25, 0.86])), None, (s * 0.8, -0.2, -0.6))


def k4_(t):
    """Полотенце сползает с глаз: на нём твой смех — красный, белый, синий. В раковине цветная вода."""
    init()
    n = t - T12_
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
    Y.add(_V["раковина"]), Y.add(_V["струя"]), Y.add(N16.razvody(), T_(0, 0.22, 0.7352) @ np.diag([1.18, 0.86, 1.0, 1.0]) @ R_("z", 60 * t))
    R.add(N16.polotence16(A, B, t, 0.27))
    m = pov(E, dz=-0.24, dy=-0.10, lean=10)
    N16.ruki_polotence(m, A, B)
    m.v_scenu(R)
    for Q in (X, Y, R):
        Q.light((-0.6, -0.2, 1.9), "fff0dc", 2.0, 0.28), Q.light((0.7, 0.2, 1.6), "9cc8ff", 1.5, 0.45)
    kino.look(vin=0.36, con=0.16, sat=1.06, bloom=0.08)
    c_ = ((0, 0.2, 1.0), 0.8)
    return [Far((pl, X, v, ((0, 0.6, 1.2), 1.6)), soft=2.0, dim=0.85), Near((pl, Y, v, c_), line=0.004, key=821), v_sloy(pl, R, v, c_, 822, L=(-0.5, -0.5, 0.75))]


def k4(t):
    return k4_(K4(t))


def ki(t):
    init()
    return N16.mytyo(t, T12, 16.36, TL, sys.modules[__name__])


def kl(t):
    init()
    return R10.polka(t, TLAD, KL2) if t < KL2 else kl2(t)


def kl2(t):
    """«…много зарабатывать»: Лёша говорит, тот же ракурс, что и в ответе, чуть сбоку."""
    z = io_(t, KL2, T13)
    v = (np.array([-0.16 + 0.04 * z, -0.70 + 0.05 * z, 1.135]), np.array([0.092, 0.45, 1.062]), 21.0, 1.0 - 1.0 * z)
    X, m, c = lesha_(t, ulyb=0.75, look=-0.10, lookY=0.0, dv=0.8)
    X.add(R10.st(), T_(0.300, 0.64, 0) @ R_("z", -6) @ S_(0.80))
    kino.look(vin=0.32, con=0.16, sat=1.06, bloom=0.05)
    return [BO.sl(BO._Q["лицо каф"], X, v, m, ("лёша10", t), ((0.1, 0.5, 0.8), 1.2), key=835)]


def kn(t):
    init()
    return R10.kapel(t, TBR, TZ_)


# ------------------------------------------------------------ Лёша
def lesha_(t, rot=True, ulyb=1.0, look=0.02, lookY=-0.06, nod=0.0, nos=True, ruk=1.0, dv=0):
    o, f, zh = RT_.rech(t, SL_L)
    gov = min(1.0, o * 3 + zh)
    mg = max(gorb(t, 18.78, 18.95), gorb(t, 20.05, 20.20), gorb(t, 25.05, 25.22), gorb(t, 27.45, 27.64))
    P = dict(look=look, lookY=lookY, open=0.46 * (1 - 0.95 * min(1, mg)), mouth="ulyb" if gov < 0.12 and ulyb > 0.5 else "spok", talk=0.95 * o, wi=f + 0.55 * ulyb, szh=zh, by=-0.20 * ulyb - 0.02, bi=-0.16 + 0.12 * ulyb, bo=0.05, browUp=0.0)
    m = Obem("lesha", np.array([0.115, 0.40, 1.080 + 0.0015 * sin(2.1 * t)]), P, lean=2 + dv * 1.5 * sin(1.7 * t), roll=5, yaw=-5 + 4.0 * dv * sin(2.3 * t), nod=-3 + nod + 1.2 * dv * sin(3.1 * t), tilt=5 + dv * 3.5 * sin(1.35 * t + 0.6), k=0.90, L=(-0.70, -0.55, 0.46))
    m.ruka(-1, np.array([-0.055, 0.405, 0.700]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([-1.0, -0.2, 0.0])), None, (-0.4, 0.8, -0.2), r=(0.049, 0.043, 0.036))
    # ладонь вверх, пальцы чуть обняли нос: он лежит в ней, а не висит на пальцах
    f_, up = un(np.array([-0.74, -0.66, 0.10])), un(np.array([-0.05, -0.30, 0.95]))
    m.ruka(1, vlerp((0.215, 0.33, 0.74), (0.196, 0.170, 0.950), ruk), [("gnezdo14", 1.0)], f_, -up, None, (0.55, 0.3, -0.8), r=(0.049, 0.043, 0.036))
    X = Kucha()
    m.v_scenu(X), LE.maska(X, m)
    J = m.arms[1]["J"]
    up = un(up - f_ * (up @ f_))
    c = J[[0, 3, 9, 6], :3].mean(0) + f_ * 0.010 + up * 0.0355
    X.light(tuple(c + np.array([-0.16, -0.34, 0.10])), "ffe6cc", 0.42, 0.85)  # рука того же тона, что лицо
    if nos:
        c = N16.dar(X, J[[0, 3, 9, 6], :3].mean(0) + f_ * 0.010 + up * 0.0125, f_, up, sin(2.2 * t))
    X.add(_V["пол туалета"])
    X.add(BO._Q["дверь"]).add(lesha13.shtany(), T_(0.078, 0.425, 0))
    for s in (-1, 1):
        X.add(tapki14.tapok(s), T_(0.078 + s * 0.060, 0.405, 0.0) @ R_("z", s * 8) @ S_(1.12)), X.add(_V["носок", int(s > 0)], T_(0.078 + s * 0.053, 0.425, 0.0))
    X.light((0.62, 1.15, 1.75), "ffd09a", 1.0, 1.15), X.light((-0.55, -0.35, 1.55), "dff0ff", 0.9, 0.22)
    return X, m, c


def k5(t):
    """Дверь: тапочки, ладошка с носом, лицо. Говорит спокойно и всерьёз."""
    init()
    a = io_(t, TL + 0.50, 18.55)
    z = io_(t, 18.6, TLAD)
    otk = 1 - (1 - cl((t - TL + 0.08) / 0.55)) ** 2.2
    E = vlerp(np.array([0.02, -1.02, 0.62]), np.array([0.02, -0.80 + 0.10 * z, 1.115]), a)
    v = (E, vlerp(np.array([0.075, 0.45, 0.30]), np.array([0.095, 0.45, 1.052 + 0.006 * z]), a), mix(33.0, 21.5, a), 0.0)
    X, m, c = lesha_(t, look=0.02 + 0.10 * gorb(t, 18.95, 19.45), lookY=-0.06 + 0.10 * gorb(t, 18.95, 19.45), dv=1)
    X.add(R10.st(), T_(0.300, 0.64, 0) @ R_("z", -6) @ S_(0.80))
    X.add(_V["створка"], T_(0.835, 0.70, 0) @ R_("z", -mix(4, 82, otk)))
    kino.look(vin=0.28, con=0.16, sat=1.06, bloom=0.05)
    return [BO.sl(BO._Q["лицо каф"], X, v, m, ("лёша10", t), ((0.1, 0.5, 0.8), 1.2), key=831)]


def k6(t):
    """«И ты, гений»: полотенце в руках замерло, Лёша ждёт в дверях."""
    init()
    n = t - T13B
    st = io_(t, 24.42, 24.50)  # замер
    E = np.array([0.0, -1.30, 1.33])
    v = (E + np.array([0, 0.06 * io_(t, T13B, TBR), 0]), np.array([0.060, 0.40, 1.040]), 26.5, 0.6 * sin(0.9 * t))
    X, m, c = lesha_(t, look=0.0, lookY=-0.10)
    X.add(R10.st(), T_(0.300, 0.64, 0) @ R_("z", -6) @ S_(0.80))
    dx = 0.012 * sin(8.5 * t) * (1 - st)
    A, B = E + np.array([-0.110 + dx, 0.44, -0.185 + 0.012 * sin(8.5 * t) * (1 - st)]), E + np.array([0.110 + dx, 0.44, -0.185 - 0.012 * sin(8.5 * t) * (1 - st)])
    R = Kucha()
    R.add(N16.polotence16(A, B, t, 0.24))
    mm = pov(E, dz=-0.24, dy=-0.10, lean=8)
    N16.ruki_polotence(mm, A, B)
    mm.v_scenu(R)
    R.light((-0.6, -1.4, 1.9), "fff0dc", 1.6, 0.45), R.light((0.6, -0.4, 1.6), "ffd09a", 1.2, 0.5)
    kino.look(vin=0.30, con=0.16, sat=1.06, bloom=0.05)
    pl = BO._Q["каф"]
    return [BO.sl(BO._Q["лицо каф"], X, v, m, ("лёша10", t), ((0.1, 0.5, 0.8), 1.2), key=832), v_sloy(pl, R, v, (tuple(E + [0, 0.45, -0.3]), 0.5), 833, L=(-0.5, -0.5, 0.75))]


def k7(t):
    """Лицо Лёши близко: ответил ровно, без жалости к себе. В конце чуть улыбнулся тебе."""
    init()
    z = io_(t, TZ_, DUR)
    v = (np.array([0.03, -0.70 + 0.07 * z, 1.115]), np.array([0.088, 0.45, 1.068]), 19.5, 0.0)
    X, m, c = lesha_(t, ulyb=0.25 + 0.55 * io_(t, 28.0, DUR), look=0.02, lookY=0.02, nos=True, dv=0.6)
    X.add(R10.st(), T_(0.300, 0.64, 0) @ R_("z", -6) @ S_(0.80))
    kino.look(vin=0.34, con=0.16, sat=1.06, bloom=0.05)
    return [BO.sl(BO._Q["лицо каф"], X, v, m, ("лёша10", t), ((0.1, 0.5, 0.8), 1.2), key=834)]


import tapki14, lico16
kist10.POZY.setdefault("gnezdo14", dict(index=(5, 20, 26, 16), middle=(0, 22, 28, 18), ring=(-5, 26, 30, 20), little=(-10, 32, 32, 22), thumb=(6, 14, 6, 22, 20)))
kist10.POZY.setdefault("shchepot14", dict(index=(-2, 44, 40, 14), middle=(0, 48, 44, 18), ring=(-1, 56, 50, 22), little=(-3, 62, 52, 24), thumb=(-2, 40, 4, 12, 10)))
def kpes(t):
    init()
    return N16.priyut(t, TPES, TCHAT + 0.15)


def kvh(t):
    init()
    N16.init_nogi()
    return N16.vhod(t, TVYV, K12)


def krek(t):
    init()
    return N16.rekvizit(t, K12, T11, lambda c: N16.fon_igrovoy(c, t))


for f_ in (kpes, kvh, krek, kp, ka, kb, kv, kg, k1, k2, k3, ki, k4, k5, kl, k6, kn, k7):
    f_.build = init
from krupno15 import krupno
KA2, KB2, KV2, K12, K22, K52, KL2 = 0.90, 2.42, 4.34, 8.62, 11.25, 19.30, 21.46  # склейки внутри долгих кадров: каждая на своё слово
SHOTS = [(ka, 0.0, None), (kb, TBAB, None), (kv, TBEY, None), (kpes, TPES, None), (kg, TCHAT, None), (kvh, TVYV, None), (krek, K12, None),
         (k2, T11, None), (krupno(k2, 560, 1010, 0.58, -4, 0.05, K22), K22, None), (k2, 12.10, None), (k3, TN, None), (ki, T12, None), (k5, TL, None), (krupno(k5, 640, 830, 0.58, 2, 0.04, K52), K52, None),
         (kl, TLAD, None), (k4, T13, None), (k6, T13B, None), (kn, TBR, None), (k7, TZ_, None)]
BYSTRO = [(12.86, 13.24, 11), (0, 0.8, 4), (1.5, 2.3, 4), (6.6, 8.3, 4), (12.6, 14.8, 5), (15.4, 17.7, 4)]
TITLES = []


def top(c, t):
    if 0 <= t - UDAR < 0.10:
        c.drawPaint(pt("ffffff", 0.30 * (1 - (t - UDAR) / 0.10)))
