"""Обложка: та же сцена, что первая в ролике, — лист с оттиском, печать стоит рядом, перо на подписи, за столом ночной город."""
import p01
from p01 import *
P0 = p01

def s1(t):
    D = p01.init()
    X = Heap()
    X.light((-3.6, 3.0, 5.6), "ffcf90", 21.0, 0.85, (0.46, -0.44, -0.72), 0.45)
    X.add(D["pile"])
    P_, W_ = D["ink"]
    for g in [D["page"], D["back"], D["near"], ribbon(P_, W_ * 1.16, 1.0, INKE, Z1 + 0.0022), ribbon(P_, W_ * 0.80, 1.0, INK, Z1 + 0.0032), D["print"], kapli()]:
        X.add(g)
    # печать стоит на листе сразу за оттиском, чуть повёрнута
    X.add(D["stamp"], T_(PC[0] + 0.55, PC[1] + 2.55, Z1 + 0.012) @ R_("z", -9))
    a = D["at"](1.0)
    d = np.array([0.80, -0.30, 0.46])
    X.add(D["pen"], T_(a[0], a[1], Z1 + 0.006) @ face_to(d, (-0.10, -1.0, 0.75), 24))
    m = np.array([PC[0] - 0.02, PC[1] + 0.95, 0.25])
    import os
    y, h, up, f = [float(q) for q in os.environ.get("KAM", "-7.4,6.0,0.9,41").split(",")]
    E, A = m + np.array([0.10, y, h]), m + np.array([0, up, 0.35])
    kino.look(vin=0.42, con=0.22, warm=0.02)
    return D["pl"], X, (E, A, f, -2.0), ((0, 0, 0), 11.0), None

s1.build = p01.init
SHOTS = [(s1, 0.0, None)]
DUR = p01.DUR
TITLES = p01.TITLES
