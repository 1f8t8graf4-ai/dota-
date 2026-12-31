"""Сцены 16–17 в новом виде: «А Лёша где?» шаги и красная лампа → «Впал в кому» свет в коридоре гаснет, остаётся табло →
пачки ложатся на журнал дежурной, последняя с биркой → камера поднимается к рисунку клоуна → «Извините»."""
from obsch14 import *
import f20 as _f
from f20 import *
from f20 import _Q

import s16_kadry as KC, s16n as N16

DUR = VR.DUR["s16"]
TSE, TKA, TSV, TMO, T21, PAK, T22 = 2.50, 3.52, 4.50, 5.46, 6.52, 9.22, 9.95  # карта; свет погас; тапочки; стол; последняя пачка; «и вместо шутки»
_f.STOP, _f.T21, _f.PAK, _f.T22, _f.UHOD, _f.DUR = 1.72, T21, PAK, T22, 9.95, DUR
_i0 = _f.init


class _Yar(dict):
    """На столе последняя пачка уже с биркой «ЛЁШЕ»."""

    def __getitem__(s, k):
        return dict.__getitem__(s, "бирка2" if k == "бирка" else k)




def init():
    if "с16" in _Q:
        return
    _i0()
    _Q["с16"] = 1
    KC.init_()
    _Q["столик"] = KC.sliv(_Q["столик"], KC.melochi())
    _Q["кор"].tn = np.array([0.62, 0.74, 0.92, 1.0, 0.5])
    _Q["пост"].tn = np.array([0.50, 0.50, 0.70, 1.0, 0.5])


def d1(t):
    init()
    st = _Q["коридор"]
    _Q["коридор"] = KC.koridor_s(t)
    try:
        L = _f.s20(t)
    finally:
        _Q["коридор"] = st
    # отражение в полу ложится поверх всего кадра: всё, что стоит на полу, рисуем ещё раз над ним
    X, U = Kucha(), T_(0, 0, _f.Z0)
    D_ = Kucha()
    D_.add(KC._K["стоит"]), _f.f05.perenos(X, D_, U)
    pl_, _, v_, c_ = L[0].r[:4]
    X.LT = list(L[0].r[1].LT)  # тот же свет, что у коридора
    L.insert(2, Near((pl_, X, v_, c_), line=0.0, key=504))
    k = io_(t, 4.72, 5.20)
    m = 0.10 + 0.72 * k + (0.10 * (sin(60 * t) > 0) if 4.60 < t < 4.95 else 0)

    def temno(c):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=skia.GradientShader.MakeRadial(skia.Point(540, 560), 1250, [C("030510", 0.0), C("030510", 0.55 * m), C("030510", min(1.0, 1.15 * m))], [0, 0.34, 1])))
        if k > 0:
            c.drawRect(skia.Rect.MakeWH(1080, 340), pt(sh=lin(0, 0, 0, 340, [C("030510", 0.94 * k), C("030510", 0.80 * k), C("030510", 0.0)], [0, 0.6, 1])))
            c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=skia.GradientShader.MakeRadial(skia.Point(540, 480), 900, [C("ff2c20", 0.22 * k), C("ff2c20", 0.0)], [0, 1]), mode="Plus"))

    return [*L, temno]


def s21(t):
    o = Sa.init
    D = _Yar(o())
    Sa.init = lambda: D
    try:
        return _f.s21(t)
    finally:
        Sa.init = o


def d2(t):
    """Стол дежурной. После последней пачки камера поднимается к рисунку: клоун с подписью «ЛЁША»."""
    L = s21(t)
    L[0].r = (*L[0].r[:4], None, lambda c, w_, k_, *_: KC.podpis_stola(c, w_, k_))
    k = io_(t, 10.15, 11.75)
    if k <= 0:
        return L
    v0 = next(l.r[2] for l in L if isinstance(l, go.Layer))
    q = io_(t, 11.6, DUR)
    v = (vlerp(v0[0], (0.085, -0.300 + 0.03 * q, 1.240), k), vlerp(v0[1], (0.045, 0.440, 1.055), k), mix(v0[2], 33.0 - 1.5 * q, k), v0[3] * (1 - k))
    for l in L:
        if isinstance(l, go.Layer):
            l.r = (l.r[0], l.r[1], v, *l.r[3:])
    tn = io_(t, T22 - 0.5, T22 + 0.5)
    return [l if isinstance(l, go.Layer) else (lambda c: _f.ten_med(c, v, tn, t)) for l in L]


def kk(t):
    init()
    return KC.kk(t, TKA)


def mo(t):
    init()
    return N16.mo(t, TMO, T21)


def se(t):
    init()
    return N16.sestra(t, TSE, TKA)


se.build = d1.build = d2.build = kk.build = mo.build = init
from krupno15 import krupno
SHOTS = [(d1, 0.0, None), (se, TSE, None), (kk, TKA, None), (d1, TSV, None), (mo, TMO, None), (d2, T21, None), (krupno(d2, 520, 1060, 0.52, -4, 0.08, 8.45), 8.45, None), (d2, 9.70, None), (krupno(d2, 543, 760, 0.52, 3, 0.05, 12.33), 12.33, None)]
BYSTRO = [(0, 1.8, 4), (6.5, 9.4, 5)]
TITLES = []


def top(c, t):
    pass
