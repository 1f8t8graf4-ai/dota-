"""Новый вид финала на все клубные сцены (1, 4–8). Сцены не переписаны: здесь подменены клуб, свет, краски людей и резкость фона.
Кадр смотреть через n00, n04, n05, n06: это те же u00, u04, u05, u06 плюс этот файл.

Что подменено: klub12 → klub13; пять ламп на людях → один главный свет и голубой край сзади; лиловый общий цвет → почти белый; соседи за спиной убраны."""
import copy
import numpy as np
from u06 import *
import u00, u01, u02, u03, u04, u05, u06
import go, kino, obem11 as Ob
from risunok import mixc
import lyudi13, kostyum13, klub13 as K13, zhizn12 as ZH
from u01 import _D, _F, _U, ST, RT, ZT, FL

MOD = (u02, u03, u04, u05, u06, u00)
SVET = np.array([-0.85, -0.33, 0.42])  # на Вадима и чужого мужика: слева от зрителя
SVET_TY = np.array([0.52, 0.62, 0.59])  # на тебя, камера с другой стороны стола
KOZHA = dict(vadim=("f8d2b6", "ecbc9e", "a06c68", "7c4444"), ty=("f6cfb0", "e8b898", "9c6864", "784040"), muzh=("f0c4a0", "daa882", "8c5c58", "643438"))
for w_, (a_, b_, c_, d_) in KOZHA.items():
    m_ = mixc(b_, c_, 0.65)
    Ob.MAT[w_]["kozha"] = Ob.mat2(a_, b_, c_, d_, "ffeedc", m_, hard=0, hiw=0.10, line=0.10, tex=1)
    Ob.MAT[w_]["kist"] = Ob.mat2(a_, b_, mixc(c_, b_, 0.18), d_, "ffeedc", m_, hard=0, hiw=0.0, line=0.8)
Ob.MAT["maks"]["kist"] = Ob.MAT["ty"]["kist"]
Ob.MAT["ty"]["tkan"] = Ob.mat2("3c4668", "28304e", "0e1326", "060913", "a8b6e0", "2a3458", hard=0, hiw=0.05, line=0.20, tex=1)
Ob.MAT["muzh"]["rub"] = Ob.mat2("f6f0e8", "e0d8d2", "8a8290", "3c3448", "ffffff", "a8a0ac", hard=0, hiw=0.06, line=0.14, tex=1)

# ------------------------------------------------------------ чужой мужик: нарисованные лацканы двоились с вылепленными, остаётся только форма
import muzh12 as MZ, kostyum10 as K10

MZ.SKIN["muzh"].update(strip=mixc(MZ.SKIN["muzh"]["strip"], MZ.SKIN["muzh"]["base"], 0.55))


def _odezhda(p, who, P, sv):
    if who != "muzh":
        return _od(p, who, P, sv)
    m, pal = K10.MK[who], MZ.SKIN[who]
    B, n, v = K10.siluet(m, P), m["n"], m["v"]
    p.P(MZ.TK["base"], B)
    p.P("f2ece6", (-n - 2.4, -9.0), (-n - 2.4, 3.0), (-n - 0.9, 12, -3.4, v - 5), (-0.4, v + 1.4), (3.4, v - 5, n + 0.9, 12, n + 2.4, 3.0), (n + 2.4, -9.0))
    p.P("c8c0c4", (-0.35, 12), (0.55, 12), (0.5, v + 1), (-0.3, v + 1), a=0.55)  # планка
    MZ._grud(p, m, pal), MZ._o_sh(p, m, pal, 7.6)
    return B


def _detali(s):
    D = _dt(s)
    if s.who == "muzh" and not s.tolko and not hasattr(s, "_m13"):
        D = [(V, N, np.full_like(u, -1.0) if i == 5 or i >= 7 else u, T, G) for i, (V, N, u, T, G) in enumerate(D)]
        s._d, s._m13 = D, 1
    return D


_od, _dt = K10.odezhda, Ob.Obem.detali
K10.odezhda, Ob.Obem.detali = _odezhda, _detali




def _svet(v):
    """Старый свет на лицо → новый; у вещей на столе свет сверху остаётся."""
    v = np.asarray(v, "f8")
    if abs(v[2] - 0.72) < 0.01:
        return v
    return SVET_TY if v[1] > 0 else SVET


_S = {}


def _mesto(p):
    """Место с тем же листом, у которого главный свет переставляется сам."""
    C_ = type(p)

    class Svet(C_):
        @property
        def L(s):
            return s.__dict__["_L"]

        @L.setter
        def L(s, v):
            s.__dict__["_L"] = _svet(v)

    q = copy.copy(p)
    v = q.__dict__.pop("L")
    q.__class__ = Svet
    q.L = v
    q.tn = np.array([1.0, 0.965, 0.955, 1.0, 0.5])
    return q


def zal13():
    """Помост со столиком: диван и тонкие латунные перила, танцпол за ними открыт."""
    if "зал" not in _S:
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


_init4, _init6 = u04.init4, u06.init6


def init4():
    if "вид13" in _S:
        return
    u01.init()
    if "пл" in _D and "_L" not in _D["пл"].__dict__:
        _D["пл"] = _mesto(_D["пл"])
    _init4()
    ZH.init(), K13.init()
    _F["зал"] = zal13()
    _S["вид13"] = 1


def init6():
    init4()
    _init6()


# ------------------------------------------------------------ лампы
LP = u02.LP


def lampy4(X, who="vadim"):
    X.light((LP[0], LP[1], ZT + 0.16), "ffb070", 0.60, 0.30)
    if who == "ty":  # сзади него другая сторона зала
        X.light((-0.75, -1.65, 5.75), "9cd8ff", 2.60, 3.0)
    else:
        X.light((0.95, 1.10, 5.70), "9cd8ff", 2.60, 3.2)
    return X


def lampy(X):
    """Вещи и руки на столе: свет сверху от главной лампы, немного тёплого от абажура."""
    X.light((LP[0], LP[1], ZT + 0.16), "ffb070", 0.80, 0.40), X.light((-0.30, -0.60, 5.75), "fff0e0", 1.70, 0.30)
    return X


def look(**k):
    if k.get("bloom") == 0.14:
        k.update(vin=0.24, con=0.18, sat=1.04, bloom=0.08)
    _look(**k)


_look, kino.look = kino.look, look


def daleko(r, soft=0.0, dim=1.0, over=None, **k):
    if r[0] is K13._R.get("pl"):
        soft, dim = min(soft, 3.5), 0.86
    return _Far(r, soft=soft, dim=dim, over=over, **k)


def blizko(r, *a, **k):
    """Тень считается по меньшему полю вокруг того, на кого смотрит камера: край тени ровный."""
    if len(r) > 3 and r[3] is not None and 1.1 < r[3][1] < 1.3 and "_L" in getattr(r[0], "__dict__", {}):
        A = np.asarray(r[2][1], "f8")
        r = (*r[:3], ((float(A[0]), float(np.clip(A[1], -0.9, 0.45)), 5.02), 0.90), *r[4:])
    return _Near(r, *a, **k)


def u_kamery(r, soft=0.0, *a, **k):
    return _Bliz(r, 1.4 if soft < 5 else 6.0, *a, **k)


_Far, _Near, _Bliz = u04.Far, u04.Near, u04.Bliz
ZH.sosedi = lambda X, t: X.add(ZH.init()["огонь"], T_(0, 0, -50))  # соседи закрывали танцпол
for m_ in MOD:
    m_.K2 = K13
    for n_, f_ in (("init4", init4), ("init6", init6), ("lampy4", lampy4), ("lampy", lampy), ("Far", daleko), ("Near", blizko), ("Bliz", u_kamery)):
        if hasattr(m_, n_):
            setattr(m_, n_, f_)
u05.u04.lampy4 = u06.u04.lampy4 = lampy4
_i0 = u00.init0


def _na_rule(t):
    """Кулаки на руле под тёплой лампой выгорали: на этот кадр лампы слабее."""
    from r4 import Heap as _H

    o = _H.light
    _H.light = lambda s, p, col, r_, k=1.0, *a, **q: o(s, p, col, r_, k * (0.42 if col == "ffd8a0" else 1.0), *a, **q)
    try:
        return _b3(t)
    finally:
        _H.light = o


_b3 = u00.b3
u00.SHOTS[:] = [(_na_rule, *s_[1:]) if s_[0] is _b3 else s_ for s_ in u00.SHOTS]


def init0():
    init4()
    _i0()
    if "салон13" not in _S:  # салон был лиловым и мутным: общий цвет ближе к белому, ночь остаётся за окном
        u00.Sa._K["pl"].tn = np.array([0.84, 0.78, 0.85, 1.0, 0.5])
        _S["салон13"] = 1


u00.init0 = init0
for m_ in MOD:
    for s_ in getattr(m_, "SHOTS", ()):
        s_[0].build = init0 if m_ is u00 else init6 if m_ is u06 else init4
