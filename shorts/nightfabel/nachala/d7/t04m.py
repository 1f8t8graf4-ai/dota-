"""18–30 с заново: торт на деле → башня «29» и полмиллиона → шеф за столом просит последний кредит → посёлок у него под носом → кресло твоё."""
from osnova import *
import t04
from t04 import *
from lyudi7 import *
from lepka import art7, headH, hinge8, lep, spec8
import gorod7

r03.Heap  # башня и город прежней минуты
T2 = at("Тебе двадцать") - 0.06
t04.T2 = T2
t04.LIT = (LAND + 0.34, LAND + 0.50)
WARM7 = {t04.WAL7: kab.WALLK, t04.FLR7: kab.FLOORK, t04.FLR7B: kab.MAHS}


def cab(X, t):
    """Кабинет шефа в тёплом дереве."""
    X.add(kab.boss(True), T_(*O7)).add(t04.room(), T_(*O7), WARM7).add(kab.curtains(1.0, t), T_(*O7))


# ------------------------------------------------------------ шеф снимает очки и двигает к тебе папку
OFF3 = (at("уходит") - 0.04, at("на пенсию") + 0.22)  # очки с носа
DN3 = (OFF3[1] - 0.12, at("и просит") + 0.04)  # очки легли на стол
SLID = (at("просит последний") - 0.02, at("последний кредит") + 0.36)
T4 = at("на посёлок") - 0.10
SH = (0.0, -2.52)
G3 = L7(0.15, -3.06, 0.822)  # где лежат очки


def pose3(t, M, fp):
    """Поза шефа: левая рука с очками, правая на папке."""
    m = kto("shef")
    g = io_(t, *SLID)
    a, d = io_(t, *OFF3), io_(t, *DN3)
    br = 0.5 * sin(t * 1.9)
    p = seated(m, z=0.52, foot=0.35, lean=4 + 5 * Q_(d, 20) + 6 * Q_(g, 40) + br, tw=8 - 8 * Q_(d, 20))
    w = io_(t, T3 - 0.1, T3 + 0.55)
    p.look(own(M, vlerp(L7(-0.55, -3.6, 0.95), L7(0.02, -4.4, 1.27), w)), 0.92, roll=-3 + 4 * Q_(a, 20) - 2 * Q_(g, 20))
    p.arm("R", own(M, L7(fp[0] - 0.015, fp[1] + 0.150, 0.858)), el=(1, -0.45, -0.1), hand="flat", dir_=(-0.20, 1, -0.16), palm=(0, 0.05, -1))
    h = (headH(p) @ np.array([*hinge8("L"), 1]))[:3]
    c = vlerp(h, h + [-0.02, 0.115, -0.085], a)
    c = vlerp(c, own(M, G3), d)
    c = c + np.array([-0.01, 0.05, 0.0]) * sin(pi * d)
    grab(p, "L", c, el=(-1, -0.25, -0.75), hand="pinch", dir_=vlerp((0.42, -0.15, 0.90), (0.55, 0.82, -0.10), d), palm=vlerp((0.85, -0.30, -0.42), (0.35, 0.10, -0.93), d))
    return p


def s3(t):
    pl = p5.inplace("t4m", (-0.62, -0.68, 0.38))
    X = Heap()
    cab(X, t)
    tx = V5.atlas()
    seat(X, T_(*L7(SH[0], -2.34, 0)) @ R_("z", 176))
    M = T_(*L7(SH[0], SH[1], 0)) @ R_("z", 180)
    q, h = plate7()
    P = T_(*L7(0.20, -3.40, 0.846)) @ R_("z", 8) @ S_(0.48)
    X.add(h, P).add(q, P)
    g = io_(t, *SLID)
    fp = vlerp((-0.155, -3.12), (-0.015, -3.56), g)
    X.add(V5.folderm(tx), T_(*L7(fp[0], fp[1], 0.794)) @ R_("z", mix(9, -1, g)))
    if "rel3" not in t04._D:  # как очки лежат в пальцах
        p0 = pose3(OFF3[0], M, (-0.155, -3.12))
        t04._D["rel3"] = np.linalg.inv(pre(p0, "wrist.L")) @ headH(p0)
    p = pose3(t, M, fp)
    G = headH(p) if t < OFF3[0] else pre(p, "wrist.L") @ t04._D["rel3"]
    bl = 0.80 * (abs(t - OFF3[1] - 0.05) < 0.07)
    lep(X, tx, "shef", p, M, up=Q_(0.5 * g, 10), dn=0.35 - Q_(0.35 * g, 10), lid=1.1 * bl)
    X.add(spec8(), M @ G)
    X.light(L7(-0.50, -3.60, 1.55), "ffd8a8", 1.9, 0.18)
    X.light(L7(1.2, -2.1, 1.7), "8f9cff", 1.6, 0.50)
    u = io_(t, OFF3[1] - 0.35, SLID[0] + 0.1)
    n = io_(t, T3, OFF3[1])
    z = io_(t, SLID[0] + 0.42, T4 + 0.06)
    E = vlerp(L7(mix(0.16, 0.12, n), mix(-3.66, -3.62, n), 1.33), L7(0.03, -4.02, 1.25), u)
    A = vlerp(L7(0.02, -2.6, mix(1.20, 1.21, n)), L7(0.0, -2.75, 1.08), u)
    E, A = vlerp(E, L7(-0.015, -3.74, 1.30), z), vlerp(A, L7(-0.015, -3.54, 0.80), z)
    v = (np.asarray(E), np.asarray(A), 38, mix(1.5, 0.0, u))
    return [gorod7.okno(v, gorod7.moskva(2.0, False), 6.0, turn=12, zoom=0.72), Near((pl, X, v, (L7(0, -2.9, 1.0), 1.7)), line=0.010, key=91)]


# ------------------------------------------------------------ посёлок вырастает из папки, шеф смотрит на него сверху
t04.SLM = -9.0
t04.T4 = T4
t04.OPEN = (at("на посёлок") - 0.02, at("на посёлок") + 0.36)


class TexL(Tex):
    """Лист посёлка, куда добавлено лицо шефа: он сидит за тем же столом."""

    def __init__(s, w, h):
        super().__init__(w, h + 2600)

    def done(s):
        kto("shef").tex(s)
        art7(s)
        t04._D["txs"] = s
        return super().done()


def init4m():
    if "bk" not in t04._D:
        V5.atlas()
        T0_ = t04.Tex
        t04.Tex = TexL
        try:
            t04.init4()
        finally:
            t04.Tex = T0_


def s4(t):
    init4m()
    pl, X, (E, A, f, r), mid, _ = t04.s4(t)
    u = io_(t, t04.OPEN[0], GATE)
    k = 33.3
    m = kto("shef")
    M = T_(0.6, 39.0, -0.793 * k) @ R_("z", 180) @ S_(k)
    p = seated(
        m, z=0.52, foot=0.35, lean=15,
        L=dict(w=(-0.27, 0.50, 0.845), el=(-1, -0.4, -0.2), hand="relax", dir_=(0.7, 1, -0.08), palm=(0, 0, -1)),
        R=dict(w=(0.27, 0.50, 0.845), el=(1, -0.4, -0.2), hand="relax", dir_=(-0.7, 1, -0.08), palm=(0, 0, -1)),
    )
    p.look((0.0, 0.95, mix(0.82, 0.98, u)), 0.8, roll=2)
    lep(X, t04._D["txs"], "shef", p, M, smile=0.2 + Q_(0.6 * u, 8), dn=0.1, lid=0.12)
    X.light((-10.0, 14.0, 20.0), "ffdcb4", 46.0, 1.15)
    return pl, X, (E, A, f, r), ((0, 10.0, 4.0), 24.0), None


s4.build = init4m


# ------------------------------------------------------------ «и моё кресло — твоё»
TURN9 = (at("и моё") - 0.02, at("твоё». Ради") + 0.10)  # кресло повернулось к тебе
FLIP = at("твоё». Ради") + 0.04  # табличка ШЕФ → ТЫ?
B9 = (-0.30, -1.96)
CSET = np.array([0.13, -2.14])


def s5(t):
    """Шеф стоит у кресла: поворачивает его к тебе за спинку и показывает — садись."""
    pl = p5.inplace("t4n", (-0.42, -0.82, 0.38))
    X = Heap()
    cab(X, t)
    tx = V5.atlas()
    u = cl((t - T5) / (DUR - T5))
    r = -180 * io_(t, *TURN9)
    if t > TURN9[1]:
        r -= 5 * sin((t - TURN9[1]) * 9) * exp(-(t - TURN9[1]) * 4)
    seat(X, T_(*L7(CSET[0], CSET[1], 0.0)) @ R_("z", r - 6))
    f = 180 * back(t, FLIP - 0.08, FLIP + 0.18, 1.6)
    q, h = plate7()
    P = T_(*L7(0.05, -3.50, 0.868)) @ R_("z", -3) @ S_(0.68)
    X.add(h, P).add(q, P @ R_("x", f))
    m = kto("shef")
    M = T_(*L7(B9[0], B9[1], 0)) @ R_("z", 172)
    a = rad_(r)
    b = np.array(L7(CSET[0] - 0.13 + 0.10 * sin(a), CSET[1] + 0.02 - 0.13 * cos(a), 1.30))
    p = Poza(m)
    j = Q_(io_(t, TURN9[0] - 0.1, TURN9[1]), 24)
    p.spine(3, 3 - 3 * j, -6 + 10 * j)
    p.look(own(M, vlerp(L7(CSET[0], CSET[1], 1.1), L7(0.0, -4.4, 1.34), io_(t, T5 + 0.05, T5 + 0.5))), 0.9, roll=-2)
    p.arm("L", own(M, b), el=(-1, -0.5, -0.1), hand="relax", dir_=(-0.75, 0.62, -0.15), palm=(0, -0.05, -1))
    o = Q_(io_(t, TURN9[1] - 0.45, TURN9[1] - 0.05), 16)
    p.arm("R", vlerp((0.27, 0.10, 0.88), own(M, L7(-0.36, -2.50, 1.10)), o), el=(1, -0.6, -0.5), hand="flat" if o > 0.4 else "relax", dir_=vlerp((0, 0.3, -1), (-0.62, 0.78, 0.05), o), palm=vlerp((-1, 0, 0), (-0.25, 0.1, 1), o))
    lep(X, tx, "shef", p, M, smile=Q_(0.55 * o, 10), up=Q_(0.5 * o, 10), dn=0.3 - Q_(0.3 * o, 10), legs=True)
    k = io_(t, TURN9[1] - 0.45, TURN9[1])
    X.light(L7(0.10, -2.75, 2.7), "ffe2a8", 2.6, 0.15 + 0.7 * k, (0.0, 0.22, -0.97), 0.72)
    X.light(L7(1.7, -1.6, 2.0), "7f8cff", 2.4, 0.55)
    z = io_(t, FLIP - 0.35, FLIP + 0.10)
    E = vlerp(L7(mix(0.10, 0.02, u), -4.16, 1.36), L7(0.04, -4.12, 1.30), z)
    A = vlerp(L7(-0.04, -2.4, 1.16), L7(0.02, -2.5, 1.09), z)
    v = (E, A, 40, mix(1.5, 0.0, u))
    return [gorod7.okno(v, gorod7.moskva(2.0, False), 6.0, turn=12, zoom=0.72), Near((pl, X, v, (L7(0, -2.7, 1.0), 2.2)), line=0.011, key=93)]


def s2(t):
    return r03.s7(t)


SHOTS = [(t04.s1, T0, None), (s2, T2, ("нырок", 0.12)), (s3, T3, None), (s4, T4, None), (s5, T5, ("рывок", 0, -30, 0.11))]
TITLES = []


def top(c, t):
    pass
