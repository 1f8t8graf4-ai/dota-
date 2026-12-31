"""Рука и вещь в одной глубине (31.12). Раньше рука ложилась своим слоем поверх сумки, и пальцы не могли оказаться за ручкой или за карточкой."""
import numpy as np
import obem11 as Ob, kozha11 as Zh, p17
from obsch14 import *
import salon11 as Sa


def zad_ruka(t, v, Y_, press, key, m=None, sv=1.0, y=0.0):
    """Как p17.zad_ (задний диван с вещами), но кисть m стоит в той же куче: вещь закрывает пальцы, пальцы закрывают вещь."""
    if m is None:
        return p17.zad_(t, v, Y_, press, key, sv=sv, y=y)
    D, X, CX = Sa.init(), Kucha(), p17.CX
    M = p17.mashina(y)
    X.add(D["спинка"], M).add(Sa.podushka(press), M)
    Y_(X, M)
    m.v_scenu(X)
    X.light((CX + 0.15, y - 0.62, 1.26), "ffd4a0", 2.6, 0.75 * sv), X.light((CX - 0.62, y - 1.0, 1.10), "7ca4ff", 1.6, 0.35), X.light((CX + 0.3, y - 1.9, 1.15), "ff5c50", 1.2, 0.22)
    q = Ob.holst(D["pl"])
    q.L = np.array(D["pl"].L, "f8")  # свет салона прежний
    Zh.vkl((), (), (Ob.MAT["maks"]["kist"], Ob.MAT["ty"]["kist"]))
    return Near((q, X, v, ((CX, y - 1.25, 0.7), 0.85)), line=0.0028, key=key)
