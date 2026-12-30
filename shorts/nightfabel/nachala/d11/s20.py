"""Сцены 20–22 в новом виде: нос лежит на пакетах в баке → изнутри твоя рука закрывает крышку → на тебя едет плита →
мусоровоз, водитель крутит радио → телефон «112», щель сужается, стекло запотевает от дыхания."""
from obsch14 import *
import f26 as _f, bolnitsa11 as BO
from f26 import *
from f26 import _E
from f12 import _Q as DV
import s20_kadry as K20

A2, T27, T28, T29, DUR = 2.15, 4.15, 7.00, 9.35, VR.DUR["s20"]
UD_ = 3.70  # крышка легла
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


TR, TV = 7.00, 7.95  # мусоровоз едет; кабина
TK2, TG, TS, TD = 11.18, 12.58, 14.80, 17.12  # «Помогите!»; «Где вы»; «Меня сдавливает»; «Дышите глубже»
AR = 1.22  # руки за край
GAS = 19.10


def e1(t, nos=None, k=None):
    return K20.kr1(t, A2, NOS20 if nos is None else nos)


def e2r(t):
    return K20.kr2(t, AR, A2, NOS20)


def e2(t):
    return K20.kr3(t, A2, UD_, T27)


def e3(t):
    return K20.pr1(t, T27, T28)


def e4(t):
    return K20.gm(t, TR, TV)


def e4v(t):
    return K20.kb(t, TV, T29)


def e5(t):
    return K20.nb(t, T29, (10.10, 10.36, 10.66))


def e6(t):
    return K20.kr(t, TK2, TG, (11.34, 11.86))


def e7(t):
    return K20.ge(t, TG, TS)


def e8(t):
    return K20.sd(t, TS, TD)


def e9(t):
    return K20.dg(t, TD, GAS, ((17.95, 19.0), (18.75, 19.6)))


for f_ in (e1, e2r, e2, e3, e4, e4v, e5, e6, e7, e8, e9):
    f_.build = init
SHOTS = [(e1, 0.0, None), (e2r, AR, None), (e2, A2, None), (e3, T27, None), (e4, TR, None), (e4v, TV, None), (e5, T29, None), (e6, TK2, None), (e7, TG, None), (e8, TS, None), (e9, TD, None)]
BYSTRO = [(1.2, 2.2, 4), (7.0, 7.95, 5), (11.1, 12.2, 4)]
TITLES = []


def top(c, t):
    k = io_(t, UD_ - 0.06, UD_ + 0.02) * (1 - 0.25 * gorb(t, UD_ + 0.02, UD_ + 0.12)) if t < T27 else 1 - io_(t, T27 + 0.16, T27 + 0.50)
    if k > 0.01 and t < T27 + 0.6:
        c.drawPaint(pt("04040c", 0.98 * k))
    if t > GAS - 0.35:
        c.drawPaint(pt("04040c", 0.99 * io_(t, GAS - 0.10, DUR - 0.06)))
