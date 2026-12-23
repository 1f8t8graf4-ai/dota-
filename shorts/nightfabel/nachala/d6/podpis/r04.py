"""К8–К10: шеф уходит на пенсию и толкает последний кредит → посёлок вырастает → кресло разворачивается к тебе → диск подменили."""
from listy import *
from listy import _K
import r03

T8 = r03.T8
BLOW = at("на пенсию") + 0.10
FOL = at("последний кредит")
T8b = at("на посёлок") - 0.04
_u = [at("посёлок для"), at("для миллионеров"), at("миллионеров")]
p5.TV, p5.TC = T8b, at("Одобришь") - 0.08
p5.UP[:] = [_u[0] - 0.02, _u[0] + 0.13, _u[1] + 0.02, _u[1] + 0.16, _u[2] + 0.14, _u[2] + 0.27]
p5.GT = _u[2] + 0.52
T9 = p5.TC
T10 = at("Ради него") - 0.06
TSW = at("но диск подменили") - 0.05
T11 = at("вместо посёлка") - 0.05
BAL = [F_K(q, 0.9) for q in (("ff7a86", "e23c56", "7a1c48", "2c0a1c", "ffe0e0", "c84a6c"), ("ffe08a", "f2b13a", "9c5a2c", "3a1c18", "fffbe0", "ffb060"), ("8ab8ff", "4a80e4", "20408c", "0a1438", "e8f4ff", "5a90e0"))]
STRG = lum("dfe6ff", 0.0)
PLB = mat2("3a4270", "20264a", "0b0e22", "040510", "98a8e8", "3c4c88", hard=0, line=0.6, hiw=0.9)
TRAY = mat2("59628e", "363e66", "141a34", "070a1a", "c0ccf8", "54649c", hard=0, line=0.6, hiw=0.8)
DISCM = mat2("ffffff", "e6dcec", "8c80b4", "2a2048", "ffffff", "c0b4e0", hard=1, tex=1, line=0.6, hiw=0.7)
DISCE = mat2("f4f6ff", "b8c0e4", "5a6298", "1a2044", "ffffff", "a0b0e8", hard=0, line=0.6, hiw=1.0)
LEDG, LEDP = lum("6affb0", 0.9), lum("ff6ab0", 1.0)


def balloons(X, t, O, seed=5):
    if "bal" not in _K:
        L = []
        for m in BAL:
            g = Geo()
            g.lathe([(0, -0.19), (0.020, -0.175), (0.012, -0.165), (0.05, -0.14), (0.115, -0.05), (0.135, 0.04), (0.115, 0.12), (0.06, 0.168), (0, 0.18)], m, None, 28, 80)
            g.tube([(0, 0, -0.18), (0.012, 0, -0.45), (-0.008, 0, -0.75), (0, 0, -1.05)], 0.0022, STRG, 4)
            L.append(g.done())
        _K["bal"] = L
    for i, (x, y, z) in enumerate(((-0.86, -1.5, 2.02), (-0.66, -1.3, 2.28), (-1.02, -1.1, 2.40), (0.80, -1.4, 2.12), (0.98, -1.2, 2.40), (0.62, -1.1, 2.46))):
        s = sin(t * 1.3 + i * 1.7)
        X.add(_K["bal"][(i * 2 + i // 3) % 3], T_(*(O + [x + 0.03 * s, y, z + 0.02 * cos(t * 1.1 + i)])) @ R_("y", 6 * s))


# ------------------------------------------------------------ шеф, торт и папка
CK = (-0.17, -3.42, 0.791)
B8 = (0.03, -2.70)


def s8a(t):
    pl = p5.inplace("p8a", (-0.50, -0.50, 0.70))
    m = kto("shef")
    N_ = Heap()
    N_.add(kab.boss(True), T_(*O7)).add(kab.curtains(1.0, t), T_(*O7))
    N_.add(kab.chair(), T_(*L7(0.20, -1.75, 0.0)) @ R_("z", 196))
    balloons(N_, t, O7)
    n = t - BLOW
    C_ = T_(*L7(*CK)) @ R_("z", 4)
    N_.add(V5.cake(atlas()), C_)
    k = 1 - io_(t, BLOW + 0.08, BLOW + 0.26)
    V5.flames(N_, C_, t, k, 26 * io_(t, BLOW, BLOW + 0.12))
    c = L7(CK[0], CK[1], CK[2] + 0.32)
    N_.light(c, "ffb860", 1.05, 0.55 * k * (1 + 0.08 * sin(t * 17)))
    N_.light(L7(-0.51, -3.24, 1.03), "ffe6b0", 0.95, 0.75)
    N_.light(L7(0.1, -3.6, 2.6), "ffd6a4", 2.2, 0.35, (0, -0.1, -1), 0.70)
    N_.light(L7(1.5, -1.3, 2.2), "7fa4ff", 2.4, 0.60)
    # папка едет к нам
    q = key(t, [(FOL - 0.42, (0.66, -3.20)), (FOL + 0.02, (0.44, -3.34)), (FOL + 0.34, (0.17, -3.60)), (FOL + 0.62, (0.155, -3.655))])
    F_ = T_(*L7(q[0], q[1], 0.793)) @ R_("z", 14 * (1 - io_(t, FOL - 0.1, FOL + 0.45)) + 3)
    N_.add(V5.folderm(atlas()), F_)
    # шеф
    M = T_(*L7(B8[0], B8[1], 0)) @ R_("z", 180)
    a = Q_(io_(t, BLOW - 0.42, BLOW - 0.05) * (1 - io_(t, BLOW + 0.42, BLOW + 0.85)), 24)  # нагнулся к торту
    ih = io_(t, BLOW - 0.40, BLOW - 0.08) * (1 - io_(t, BLOW - 0.04, BLOW + 0.06))
    bl = io_(t, BLOW - 0.04, BLOW + 0.06) * (1 - io_(t, BLOW + 0.34, BLOW + 0.50))
    ps = Q_(io_(t, FOL - 0.62, FOL - 0.32), 16)  # рука легла на папку
    g_ = Q_(io_(t, FOL - 0.1, FOL + 0.42), 16)
    away = Q_(io_(t, FOL + 0.42, FOL + 0.75), 12)
    p = Poza(m)
    p.spine(12 + 20 * a + 15 * g_ - 8 * away, 0, 10 * g_)
    ck, me = own(M, L7(CK[0], CK[1] + 0.02, 1.04)), own(M, L7(0.02, -4.5, 1.26))
    tgt = me * (1 - a) + ck * a
    p.look(tgt, 0.92, roll=3 * sin(t * 1.6) + 4 * g_)
    h = own(M, L7(q[0] + 0.02, q[1] + 0.165, 0.862))
    h0 = own(M, L7(0.40, -3.02, 0.842))
    w = h0 * (1 - ps) + h * ps
    w = w * (1 - away) + own(M, L7(0.36, -3.06, 0.85)) * away
    p.arm("L", w, el=(-1, -0.35, 0.1), hand="flat" if ps > 0.3 and away < 0.5 else "relax", dir_=(0.12, 1, -0.16), palm=(0, 0.05, -1))
    p.arm("R", own(M, L7(-0.40, -3.02, 0.842)), el=(1, -0.35, 0.1), hand="relax", dir_=(-0.15, 1, -0.14), palm=(0, 0, -1))
    e = dict(smile=0.75 * (1 - max(ih, bl)) , purse=1.0 * bl, open=0.42 * ih + 0.10 * bl, browup=0.7 * ih + 0.3 * bl, squint=0.35 * (1 - ih), browL=0.7 * g_)
    if t > FOL - 0.5:
        e["open"] = talk(t, 0.30)["open"] * (1 - away)
    e = {k_: Q_(v, 12) for k_, v in e.items()}
    gz = (0, -10 * a)
    N_.add(m.mesh(atlas(), p, e, gz), M)
    onhead(m, hat_(), N_, M @ np.eye(4), ) if False else None
    A = np.eye(4)
    i = BONES["head"]
    A[:3, :3], A[:3, 3] = m.G[i], m.G[i] @ m.sk.h[i] + m.O[i]
    N_.add(hat_(), M @ A @ T_(-0.016, 0.006, 0.150) @ R_("y", -13) @ R_("x", -5))
    # камера
    d = io_(t, FOL + 0.18, T8b - 0.10)
    z = cl((t - T8b + 0.16) / 0.16) ** 2.2
    u = cl((t - T8) / (T8b - T8))
    E = vlerp(L7(mix(-0.26, -0.08, u), mix(-4.50, -4.36, u), mix(1.34, 1.38, u)), L7(0.13, -4.02, 1.36), d)
    at_ = vlerp(L7(-0.02, -3.1, mix(1.07, 1.05, u)), L7(0.15, -3.62, 0.80), d)
    E, at_ = vlerp(E, L7(0.155, -3.70, 0.90), z), vlerp(at_, L7(0.155, -3.655, 0.80), z)
    v = (E, at_, 43, 0.0)
    W_ = [(C_ @ np.array([*q_, 1.0]))[:3] for q_ in V5.WICK]
    return [p5.far(v, 5.0), Near((pl, N_, v, (L7(0, -3.0, 1.0), 2.0)), line=0.012, key=52), lambda c_: smoke(c_, v, W_, n - 0.10, t)]


# ------------------------------------------------------------ кресло твоё
TURN = (at("и моё") - 0.02, at("твоё") + 0.10)
FLIP = at("твоё") + 0.02
B9 = (-0.60, -1.98)


def s9(t):
    pl = p5.inplace("p9a", (-0.36, -0.53, 0.77))
    tx = atlas()
    m = kto("shef")
    u = cl((t - T9) / (T10 - T9))
    N_ = Heap()
    N_.add(kab.boss(True), T_(*O7)).add(kab.curtains(1.0, t), T_(*O7))
    balloons(N_, t, O7 + [0, 0.35, 0.12])
    r = -180 * io_(t, *TURN)
    if t > TURN[1]:
        r -= 5 * sin((t - TURN[1]) * 9) * exp(-(t - TURN[1]) * 4)
    C0 = np.array([0.10, -2.12])
    for d in V5.throne():
        N_.add(d, T_(*L7(C0[0], C0[1], 0.0)) @ R_("z", r - 6))
    f = 180 * back(t, FLIP - 0.08, FLIP + 0.18, 1.6)
    if "plq" not in _K:
        g = Geo()
        g.box((0, 0, 0), (0.42, 0.034, 0.150), V5.MAHS, ch=0.010)
        for s, n in ((-1, "chief"), (1, "you")):
            quad(g, (-0.200, -0.0185, -0.070), (1, 0, 0), (0, 0, 1), 0.40, 0.140, V5.PLATE, tx.full(n), np.eye(4) if s < 0 else R_("x", 180))
        h = Geo()
        for s in (-1, 1):
            h.lathe([(0, 0), (0.034, 0), (0.034, 0.008), (0.008, 0.016), (0.008, 0.112), (0, 0.114)], V5.BRS, T_(s * 0.236, 0, 0), 20)
            h.lathe([(0.013, -0.012), (0.013, 0.012)], V5.BRS, T_(s * 0.225, 0, 0.10) @ R_("y", 90), 14)
        _K["plq"], _K["plh"] = g.done(), h.done()
    P = T_(*L7(0.08, -3.30, 0.792)) @ R_("z", -3)
    N_.add(_K["plh"], P).add(_K["plq"], P @ T_(0, 0, 0.10) @ R_("x", f))
    # шеф тянет спинку на себя и показывает на кресло
    M = T_(*L7(B9[0], B9[1], 0)) @ R_("z", 196)
    a = rad_(r)
    b = L7(C0[0] + 0.40 * sin(a), C0[1] - 0.40 * cos(a), 1.405)
    b = np.array([min(b[0], O7[0] - 0.02), *b[1:]])
    p = Poza(m)
    j = Q_(io_(t, TURN[0] - 0.1, TURN[1]), 24)
    p.spine(6, 6 - 4 * j, -14 + 18 * j)
    p.look(own(M, L7(0.0, -4.4, 1.30)), 0.95, roll=-4 + 3 * sin(t * 2.0))
    p.arm("L", own(M, b), el=(-1, -0.4, 0.2), hand="hold", dir_=own(M, b + [0.25, -0.35, 0.0]) - own(M, b), palm=(0, 0.1, -1))
    o = Q_(io_(t, TURN[1] - 0.40, TURN[1] - 0.05), 16)  # вторая рука: «прошу»
    p.arm("R", vlerp((0.25, 0.10, 0.90), own(M, L7(-0.34, -2.52, 1.12)), o), el=(1, -0.6, -0.5), hand="flat" if o > 0.4 else "relax", dir_=vlerp((0, 0.3, -1), (-0.75, 0.7, 0.05), o), palm=vlerp((-1, 0, 0), (-0.1, 0.1, 1), o))
    e = talk(t, 0.40, 0.35)
    if t > at("твоё") + 0.30:
        e = dict(open=0, smile=0.8)
    e.update(browL=0.7, squint=0.2)
    N_.add(m.mesh(atlas(), p, e, (0, 0)), M)
    A = np.eye(4)
    i = BONES["head"]
    A[:3, :3], A[:3, 3] = m.G[i], m.G[i] @ m.sk.h[i] + m.O[i]
    N_.add(hat_(), M @ A @ T_(-0.016, 0.006, 0.150) @ R_("y", -13) @ R_("x", -5))
    k = io_(t, TURN[1] - 0.45, TURN[1])
    N_.light(L7(0.10, -2.75, 2.7), "ffe2a8", 2.6, 0.5 + 1.4 * k, (0.0, 0.22, -0.97), 0.72)
    N_.light(L7(-0.51, -3.24, 1.03), "ffe6b0", 0.95, 0.75)
    N_.light(L7(-1.7, -1.4, 2.2), "8fb0ff", 2.4, 0.60)
    z = io_(t, FLIP + 0.10, T10 + 0.10) ** 1.3
    E = vlerp(L7(mix(0.10, -0.02, u), -4.36, 1.26), L7(0.06, -3.98, 1.22), z)
    at_ = vlerp(L7(-0.13, -2.4, 1.05), L7(0.08, -2.5, 0.94), z)
    v = (E, at_, 45, 0.0)
    return [p5.far(v, 4.0), Near((pl, N_, v, (L7(0, -2.7, 1.0), 2.2)), line=0.014, key=53)]


# ------------------------------------------------------------ диск подменили
PY = np.array([0.0, -14.6, 0.98])  # проигрыватель на столике за залом


def player_():
    if "plyr" in _K:
        return _K["plyr"]
    tx = atlas()
    g = Geo()
    g.box((0, 0.17, 0.045), (0.46, 0.32, 0.090), PLB, ch=0.008)
    g.box((0, 0.006, 0.030), (0.150, 0.010, 0.026), TRAY)
    g.box((0.155, 0.006, 0.052), (0.085, 0.008, 0.030), mat2("101a3c", "0a1028", "04060f", "020308", "3a4a80", "101a3c", hard=0, line=0.5))
    for i in range(4):
        g.lathe([(0.0085, 0), (0.0085, 0.006), (0, 0.007)], DISCE, T_(-0.185 + 0.026 * i, 0.008, 0.045) @ R_("x", 90), 16)
    g.box((0, 0.20, -0.03), (1.6, 0.62, 0.05), V5.MAHS, ch=0.01)
    a = g.done()
    g = Geo()  # лоток: перед в нуле
    g.box((0, 0.080, 0.024), (0.146, 0.170, 0.010), TRAY, ch=0.003)
    g.box((0, -0.007, 0.028), (0.156, 0.008, 0.030), PLB, ch=0.003)
    g.lathe([(0.064, 0.0292), (0.062, 0.0298), (0, 0.0298)], PLB, T_(0, 0.076, 0), 40)
    b = g.done()
    D_ = []
    for i in (0, 1):
        g = Geo()
        n = 44
        x, y, k, w, h = tx.r[f"disc{i}"]
        an = np.linspace(0, 2 * pi, n, endpoint=False)
        g.face([(0.060 * cos(q), 0.060 * sin(q), 0.0009) for q in an], DISCM, [(x + (6 + 6 * cos(q)) * k, y + (6 - 6 * sin(q)) * k) for q in an])
        g.lathe([(0, -0.0004), (0.060, -0.0004), (0.060, 0.0008)], DISCE, None, n)
        D_.append(g.done())
    _K["plyr"] = a, b, D_
    return _K["plyr"]


def hand_():
    """Рука Юли в жёлтом рукаве держит диск за край: сетка, середина щепоти, поворот «диск плашмя, рука справа»."""
    if "h10" not in _K:
        m = kto("yulia")
        p = Poza(m)
        p.arm("R", (0.16, 0.44, 1.16), el=(0.6, -0.8, -0.5), hand="pinch", dir_=(-0.12, 1, 0.02), palm=(-0.15, 0, -1))
        g = m.mesh(atlas(), p)
        g = m.only(g, ONLY("R", 0.20), "диск")
        a, b = tip(m, "R", 1), (tip(m, "R", 2) + tip(m, "R", 3)) / 2
        d = unit(joint(m, "R", 2, 1) - m.G[BONES["wrist.R"]] @ m.sk.h[BONES["wrist.R"]] - m.O[BONES["wrist.R"]])
        n = unit(a - b)
        n = -n if n[2] < 0 else n
        n = unit(np.array([0, 0, 1.0]) * 0.6 + n * 0.4)
        F0 = frame(d, n)
        F1 = frame((-1, 0.10, 0), (0, 0, 1))
        A = np.eye(4)
        A[:3, :3] = F1 @ F0.T
        _K["h10"] = g, (a + b) / 2, A
    return _K["h10"]


def s10b(t):
    a, b, D_ = player_()
    g, mid, A = hand_()
    X = Heap()
    O = T_(*PY)
    X.add(a, O)
    P1, P2, P3 = TSW + 0.20, TSW + 0.62, TSW + 0.80  # показался, положен, рука ушла
    sl = 0.155 * (1 - io_(t, P2 + 0.14, P2 + 0.34))
    TR = O @ T_(0, -sl, 0)
    X.add(b, TR)
    dc = TR @ T_(0, 0.076, 0.0305)
    # старый диск вылетает к зрителю
    q = cl((t - TSW - 0.03) / 0.46)
    if q < 1:
        M = O @ T_(0.0, -0.155 + 0.076, 0.031) if q <= 0 else O @ T_(-0.02 - 0.22 * q**1.5, -0.08 - 0.20 * q, 0.031 + 0.20 * sin(pi * min(q * 0.62, 1.0))) @ R_("y", -26 * q) @ R_("x", 74 * min(1, q * 2.4)) @ R_("z", 200 * q * q)
        X.add(D_[0], M)
    # новый: рука показывает его и кладёт
    k = io_(t, TSW + 0.02, P1)
    lay = io_(t, P1 + 0.10, P2)
    if t < P2:
        tl = 66 * (1 - lay)
        c = vlerp(vlerp(PY + [0.36, -0.10, 0.20], PY + [0.035, -0.135, 0.165], k), (dc @ np.array([0, 0, 0.0, 1]))[:3], lay)
    else:
        tl, c = 0.0, (T_(*PY) @ T_(0, -0.155 + 0.076, 0.0305) @ np.array([0, 0, 0, 1.0]))[:3]
    H_ = T_(*c) @ R_("x", tl) @ T_(0.052, 0, 0) @ A @ T_(*(-mid))
    if t >= P2:
        w = io_(t, P2, P3 + 0.10)
        H_ = T_(0.42 * w, -0.05 * w, 0.10 * w) @ H_
        X.add(D_[1], dc)
    else:
        X.add(D_[1], T_(*c) @ R_("x", tl))
    X.add(g, H_)
    on = t > P2 + 0.34
    gl = Geo()
    gl.box((0.155, 0.0015, 0.052), (0.066 if not on else 0.076, 0.002, 0.012), LEDP if on else LEDG)
    X.add(gl.done(), O)
    X.light(PY + [0.1, -0.35, 0.55], "ffe2c0", 0.95, 1.15)
    X.light(PY + [0.155, -0.06, 0.05], "ff6ab0" if on else "6affb0", 0.28, 0.9)
    X.light(PY + [-0.4, 0.3, 0.5], "7fa0ff", 0.9, 0.8)
    u = cl((t - TSW) / (T11 - TSW))
    E = PY + [mix(-0.05, 0.03, u), mix(-0.60, -0.50, u), mix(0.285, 0.25, u)]
    v = (E, PY + [0.015, -0.02, mix(0.125, 0.115, u)], 43, 0.0)
    import r05

    return [Far(r05.hallr(t, v), soft=11.0, over=lambda c_: r05.screen(c_, v, t)), Near((p5.inplace("p10b", (-0.35, -0.55, 0.76)), X, v, (tuple(PY + [0, 0, 0.1]), 0.55)), line=0.010, key=54)]


s8a.build = lambda: (p5.build(), kto("shef"))
s8b = p5.s5b
s8b.build = s9.build = s8a.build


def _b10():
    import r05

    r05.build(), player_(), hand_()


s10b.build = _b10
SHOTS = [(s8a, T8, ("рывок", 0, 30, 0.12)), (s8b, T8b, None), (s9, T9, None), (s10b, TSW, None)]
DUR = T11
