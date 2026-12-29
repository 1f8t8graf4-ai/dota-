"""«Шеф всё знал и на пенсию не собирался»: дело «Полигон» с его рукой «Всё знаю» и заявление в шредере."""
from forma import *
import kino, shef11 as Q, kab11 as K
from go import Near
from naber11 import kab as gorod
from kab11 import DZ

T0 = at("Шеф всё") - 0.05
PEN = at("и на пенсию")
NES = at("не собирался")
DUR = at("ж ты подмахнул") - 0.22
OP = (T0 - 0.02, T0 + 0.34)  # крышка дела откидывается
VH = (PEN - 0.06, PEN + 0.26)  # лист опускается в щель
SH = np.array([0.03, -0.70, DZ])


def s1(t):
    D = Q.init()
    X = Heap()
    K.set_(X, krs=False, bez=("бювар", "чашка", "папки"))
    M = T_(-0.005, -1.16, DZ + 0.001) @ R_("z", -3)
    X.add(D["дело"], M)
    a = mix(28, 176, io_(t, *OP)) + 3 * exp(-max(0, t - OP[1]) * 9) * sin(max(0, t - OP[1]) * 34)
    X.add(D["крышка"], M @ T_(-0.1175, 0, D["zд"] + 0.0015) @ R_("y", -a))
    B_ = T_(*SH)
    L = 0.232 * cl((t - VH[1] - 0.10) / (DUR - VH[1] - 0.05)) ** 1.05
    vib = 0.0006 * sin(t * 170) if L > 0 else 0
    X.add(D["шредер"], B_ @ T_(vib, 0, 0))
    k = in_(t, *VH, 1.6)
    X.add(Q.lapsha(D["stx"], L, t), B_ @ T_(vib, 0.10 * (1 - k), 0.62 * (1 - k)) @ R_("x", -20 * (1 - k)) @ R_("z", 10 * (1 - k)))
    X.add(D["табличка"], T_(-0.300, -0.86, DZ) @ R_("z", 12))
    X.light((SH[0], SH[1] - 0.03, DZ + 0.16), "dfe8ff", 0.30, 1.5)
    X.light((0.25, -1.75, DZ + 0.75), "ffe0b8", 1.6, 0.75)
    b = io_(t, PEN + 0.10, NES + 0.05)
    E = vlerp((0.035, -1.98, 1.86), (0.072, -1.80, 1.44), b)
    A = vlerp((-0.015, -1.055, 0.84), (0.082, -0.76, 0.965), b)  # табличка сперва видна целиком, потом уходит вся
    kino.look(vin=0.30, con=0.16, sat=1.06, bloom=0.14)
    h = (t - T0) / (DUR - T0) - 0.5  # камера всё время едет: сначала вдоль дела, потом к шредеру
    E = np.asarray(E) + np.array([-0.11, 0.13, -0.10]) * h
    A = np.asarray(A) + np.array([-0.020, 0.030, -0.012]) * h
    v = (E, A, mix(29.5, 28, b), 1.5 * (1 - b) - 2.4 * h)
    return [gorod(v, t), Near((D["pl"], X, v, ((0, -0.95, 0.8), 2.6)), line=0.006, key=131)]


s1.build = Q.init
SHOTS = [(s1, T0, None)]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None
