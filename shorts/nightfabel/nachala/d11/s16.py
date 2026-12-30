"""Сцены 16–17 в новом виде: «А Лёша где?» шаги и красная лампа → «Впал в кому» свет в коридоре гаснет, остаётся табло →
пачки ложатся на журнал дежурной, последняя с биркой → камера поднимается к рисунку клоуна → «Извините»."""
from obsch14 import *
import f20 as _f
from f20 import *
from f20 import _Q

T21, PAK, T22, DUR = 4.50, 7.40, 8.40, VR.DUR["s16"]
_f.STOP, _f.T21, _f.PAK, _f.T22, _f.UHOD, _f.DUR = 1.72, T21, PAK, T22, 8.45, DUR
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
    _Q["кор"].tn = np.array([0.62, 0.74, 0.92, 1.0, 0.5])
    _Q["пост"].tn = np.array([0.50, 0.50, 0.70, 1.0, 0.5])


def d1(t):
    L = _f.s20(t)
    k = io_(t, 2.95, 3.80)
    m = 0.10 + 0.72 * k + (0.10 * (sin(60 * t) > 0) if 2.95 < t < 3.25 else 0)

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
    k = io_(t, 8.75, 10.05)
    if k <= 0:
        return L
    v0 = next(l.r[2] for l in L if isinstance(l, go.Layer))
    q = io_(t, 9.9, DUR)
    v = (vlerp(v0[0], (0.085, -0.300 + 0.03 * q, 1.240), k), vlerp(v0[1], (0.045, 0.440, 1.055), k), mix(v0[2], 33.0 - 1.5 * q, k), v0[3] * (1 - k))
    for l in L:
        if isinstance(l, go.Layer):
            l.r = (l.r[0], l.r[1], v, *l.r[3:])
    tn = io_(t, T22 - 0.5, T22 + 0.5)
    return [l if isinstance(l, go.Layer) else (lambda c: _f.ten_med(c, v, tn, t)) for l in L]


d1.build = d2.build = init
SHOTS = [(d1, 0.0, None), (d2, T21, None)]
TITLES = []


def top(c, t):
    pass
