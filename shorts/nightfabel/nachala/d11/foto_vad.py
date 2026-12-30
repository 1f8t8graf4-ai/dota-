"""Снимок Вадима для портрета: тот же человек на светлом фоне, без зала. Один раз считается в foto_vadim.jpg."""
import s00
from s00 import *

DUR, TITLES = 3.0, []


def ul(v):
    """На снимке он улыбается."""
    st = s00.vadim0
    if getattr(st, "foto", 0):
        return

    def n(t):
        m = st(t)
        m.P.update(mouth="smile", bi=0.05, bo=0.05, by=0.05, open=0.62)
        return m

    n.foto = 1
    s00.vadim0 = n


def f(t):
    k = 151
    ul(True)
    L = s00.a1(1.6)
    kino.look(vin=0.0, con=0.0, sat=1.0, bloom=0.0)
    fon = lambda c, *_: c.drawRect(skia.Rect.MakeWH(1080, 1920), skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(540, 700), 1100, [C("e8e8f0"), C("9c9cac")], [0, 1])))
    return [fon] + [x for x in L if getattr(x, "key", None) == k]


f.build = s00.SHOTS[0][0].build
SHOTS = [(f, 0.0, None)]


def top(c, t):
    pass
