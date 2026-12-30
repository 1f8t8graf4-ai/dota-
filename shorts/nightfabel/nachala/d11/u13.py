"""Проба нового вида финала: Вадим в клубе klub13, один главный свет. Камера и поза из u00.a1.
t: 0…1.5 — свет и клуб; +10 — только новый свет, клуб прежний."""
from u00 import *
from u00 import _U, _D, _F
import u00, u04, copy, klub12, klub13 as K13
import lyudi13, kostyum13

SVET = (-0.85, -0.33, 0.42)  # слева от зрителя, сбоку и сверху: дальняя щека уходит в тень
KOZHA = Ob.mat2("f8d2b6", "ecbc9e", "a06c68", "7c4444", "ffeedc", "b88078", hard=0, hiw=0.10, line=0.10, tex=1)  # тень холоднее и темнее света вдвое
_S = {}
import os

if os.environ.get("G14"):
    import grafika14  # краски кожи оттуда
else:
    Ob.MAT["vadim"]["kozha"] = KOZHA
    Ob.MAT["vadim"]["kist"] = Ob.mat2("f8d2b6", "ebbb9c", "b07c70", "7c4444", "ffeedc", "c08878", hard=0, hiw=0.0, line=0.8)


def zal13():
    """Диван и перила помоста: перила тонкие, танцпол за ними открыт."""
    if "зал" not in _S:
        import u02

        g = Geo()
        g.box((0, -0.5, FL - 0.05), (9, 5.0, 0.10), K13.POLV)
        rbox(g, (0.0, 0.76, FL + 0.21), (3.4, 0.70, 0.42), 0.06, u02.DIV, n=4)
        for i in range(-9, 10):
            rbox(g, (0.185 * i + 0.05, 1.10, FL + 0.62), (0.183, 0.18, 0.66), 0.070, u02.DIV, n=5)
        g.tube([(-4.5, 1.62, 5.20), (4.5, 1.62, 5.20)], 0.016, K13.LAT, 12)
        for x in np.arange(-4.4, 4.5, 1.1):
            g.tube([(x, 1.62, FL), (x, 1.62, 5.20)], 0.014, K13.LAT, 10)
        _S["зал"] = g.done()
    return _S["зал"]


def svet13(X, who):
    """На человеке один главный свет (Place.L). Лампы: узкий голубой край справа сзади и чуть тёплого от стола."""
    X.light((LP[0], LP[1], ZT + 0.16), "ffb070", 0.60, 0.30)
    X.light((0.95, 1.10, 5.70), "ff6048" if os.environ.get("G14") else "9cd8ff", 2.60, 1.3 if os.environ.get("G14") else 3.2)
    return X


def mesto13(t, v, m, novy=True):
    pl = Ob.holst(_D["пл"])
    pl.L, tn = np.array(SVET), pl.tn
    pl.tn = np.array([1.0, 0.965, 0.955, 1.0, 0.5])
    Ob.holst_kadr(("у13", m.who, math.floor(t * 30 + 1e-6)), m)
    ko = Ob.MAT[m.who]
    Zh.vkl((ko["kozha"],), [(*q[:4], 0.10 * q[4]) for q in Zh.pyatna(m)[:6]], (ko["kist"],))
    X = Kucha()
    X.add(_U["стол"]).add(_U["лампа"], T_(LP[0], LP[1], ZT)).add(zal13())
    m.v_scenu(X), svet13(X, m.who)
    kino.look(vin=0.22, con=0.18, sat=1.04, bloom=0.08)
    c_, H_ = ((0.05, 0.25, 5.05), 0.80), Heap()
    Kl = K13 if novy else klub12
    Kl.init()
    Kl.zal(H_, t, v[0])
    return [Far((Kl._R["pl"], H_, v, ((0, 12, 4), 16.0)), soft=3.5, dim=0.86, over=(lambda f: lambda c: f(c))(Kl.luchi(v, t))), Near((pl, X, v, c_), line=0.006, key=251)], pl, c_


def a1(t):
    novy, t = t < 10, t % 10
    rezhim(0, True)
    init0()
    tq = tq_(t)
    m = odin(("у13в", tq), lambda: vadim0(tq))
    k, q = io_(t, -0.3, O2), 1 - (1 - cl((t - O2) / 0.62)) ** 3.0
    d = io_(t, O2 + 0.3, B1 + 0.6)
    E = vlerp((0.000, -0.960 + 0.050 * k, 5.385), (0.130 - 0.010 * d, -1.900 + 0.060 * d, 5.800 - 0.010 * d), q)
    A = vlerp((0.052, 0.500, 5.262 + 0.012 * k), (0.110, 0.450, 5.018), q)
    v = (E, A, mix(20.5 - 1.8 * k, 18.8 - 0.4 * d, q), mix(-0.8, 0.0, q) + 2.2 * sin(pi * q))
    L, pl, c_ = mesto13(tq, v, m, novy)
    M = kach0(tq)
    L.append(Stakan(v, M, t, (pl, pered(m, M[:3, 3], cam(v).E), v, c_), napitok(tq), line=0, key=253))
    return L


a1.build = init0
SHOTS, DUR, TITLES = [(a1, 0.0, None)], 20.0, []
top = lambda c, t: None
fn = lambda t: None
fn.build = init0
