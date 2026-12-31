"""Лицо Юли мягче (31.12, «почему она криповая»): без ломаных граней на лбу и щеке, взгляд живой, брови ровные. Подключать последним."""
import obsch14, bolnitsa14, figury15
import golovy10 as G10, yulya11 as YU, obem11 as Ob
from risunok import *

W = YU.W
_g16 = G10.GOL[W]
SILA16 = 0.42


def _golova(p, st, sv):
    P0, l0 = Pero.P, YU.lob

    def P(s, col, *z, a=1.0, blur=0.0, **k):
        if a < 0.5 and 0 < blur < 1.7:  # грань: тише и мягче
            a, blur = a * SILA16, 3.2 + 1.5 * blur
        return P0(s, col, *z, a=a, blur=blur, **k)

    Pero.P, YU.lob = P, lambda *q, **k: None
    st = {**st, "bi": st.get("bi", 0) + 0.42, "bo": st.get("bo", 0) - 0.04}  # брови домиком делали её жалкой
    try:
        return _g16(p, st, sv)
    finally:
        Pero.P, YU.lob = P0, l0


G10.GOL[W] = _golova
Ob.MAT[W]["volos"] = Ob.mat2("4a302a", "33221d", "221613", "120a0a", "a87c6a", "2c1d1a", hard=0, hiw=0.30, line=0.14, tex=1)  # тень в волосах коричневая, а не чёрная

# ------------------------------------------------------------ форма (31.12, «почему оно квадратное»): овал, узкая челюсть, скулы без углов, лоб дугой
import numpy as np, glaza13, figury15, lica14
from golovy10 import _kontur

OVAL = dict(tw=61.5, cw=62.5, jw=43.0, ch=13.0, jy=56, top=-104, by=95, sq=0.46, jr=0.35)
YU.YUL.update(OVAL)
Ob.KRUG[W] = 2.02
Ob.NOS[W] = 0.80
YU.LIN = ((-61, 2), (-70, -10, -74, -30), (-79, -58, -74, -88, -47, -108), (-26, -121.5, 0, -122), (26, -121.5, 47, -108), (74, -88, 79, -58, 74, -30), (70, -10, 61, 2),
          (57, -14), (54, -46, 31, -70), (17, -79, 1.5, -82), (-1.5, -82), (-17, -79, -31, -70), (-54, -46, -57, -14), (-61, 2))  # край волос кончается у уха: ниже он делал щёки квадратными
glaza13.Q[W].update(ex=28.0, ez=1.17, eo=1.22, lash=0.95, bw=0.37, bdy=-4.6, brow="4a3028")
YU.rot = lambda p, T, y, st, pal, *_a, **_k: lica14.rot_(p, T, 55 + 1.2 * st["mo"], st, {**SKIN[W], "lip": "b24c50", "lipL": "f0a08c"}, 0.72, 1.12)
_r16 = Ob._relef


def _relef16(x, y, J=0.0, who="shef"):
    z = _r16(x, y, J, who)
    if who == W:
        ax = np.abs(x)
        g = lambda a, b, sx, sy: np.exp(-(((ax - a) / sx) ** 2) - ((y - b) / sy) ** 2)
        z = z - 3.0 * g(52, 74, 17, 16) + 2.6 * g(43, 22, 16, 14) - 2.2 * g(46, 52, 15, 15)
    return z


Ob._relef = _relef16
_i16 = np.interp


class _Np:
    """Край волос у лица: пряди прикрывают щёки, лицо в них овальное."""

    def __getattr__(s, k):
        return getattr(np, k)

    @staticmethod
    def interp(x, a, b, *z, **k):
        if len(a) == 8 and a[0] == -112:
            b = [0.02, 0.03, 0.13, 0.46, 0.67, 0.71, 0.66, 0.60]
        return _i16(x, a, b, *z, **k)


figury15.np = _Np()
figury15.NIZV = -34.0
