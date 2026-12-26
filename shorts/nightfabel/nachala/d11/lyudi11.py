"""Плоские люди в слое d11: верная глубина при наклонённой камере и руки от первого лица."""
from osnova import *
from lyudi9 import *
import ploskiy as P_
from ploskiy import Chel, cam
from ruki10 import Ruka10, TKAN
from risunok import SKIN

SKIN.setdefault("maks", SKIN["vadim"])
TKAN.setdefault("maks", dict(hi="4d5f92", base="2f3f6a", mid="222f54", shade="17213f", deep="0b1126", edge="93a8e0", sh=("ffffff", "dbe2f2", "8f9bbc")))


def sloy11(m, key, v, **k):
    """Как m.sloy, но край стола режет человека по настоящей глубине его плоскости, даже если камера смотрит сверху."""
    b = m.sloy(key, v, **k)
    w = cam(v)

    def l(c):
        z_ = c.getBaseLayerSize()
        a = z_.width() / P_.W
        y, x = np.mgrid[: z_.height(), : z_.width()]
        D = np.stack([(x / a - w.W / 2) / w.F, (w.H / 2 - y / a) / w.F, np.ones_like(x, "f8")], -1) @ w.R
        q = D @ m.f
        z = np.where(np.abs(q) > 1e-3, ((m.neck - w.E) @ m.f) / np.where(np.abs(q) > 1e-3, q, 1), 1e9)
        z0 = m.z
        m.z = np.where(z > 0, z, 1e9)
        try:
            b(c)
        finally:
            m.z = z0

    return l


class Ruki(Chel):
    """Только руки, вид из глаз. R — список готовых Ruka10."""

    def __init__(s, v, neck, R, k=1.0, svet=None):
        super().__init__(v, "vadim", neck, {}, (), k=k, svet=svet)
        s.arms = [(r, None, 1) for r in R]
        s._kk = None

    def _kartinki(s, k):
        if getattr(s, "_kk", None) != k:
            s._kk, s._im = k, []
            w, h = int(round(P_.W * k)), int(round(P_.H * k))
            for R, _, z in s.arms:
                a = np.zeros((h, w, 4), "u1")
                sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
                c = sf.getCanvas()
                c.scale(k, k)
                R.draw(c)
                if s.svet:
                    s.svet(c, s, "ruka")
                sf.flushAndSubmit()
                s._im.append(("ruka", z, skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), R, None))
        return s._im


def svet_pov(teplo="ffcf9a", holod="6f7cff"):
    """Свет на руках от первого лица: сверху холодное окно, снизу тень."""
    h = lambda s, a: skia.Color4f(int(s[:2], 16) / 255, int(s[2:4], 16) / 255, int(s[4:], 16) / 255, a).toColor()

    def f(c, m, nm=""):
        r = skia.Rect.MakeWH(W, H)
        c.drawRect(r, skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([skia.Point(0, 900), skia.Point(0, 1920)], [h(holod, 0.10), h("0c1028", 0.45)], [0, 1])))
        c.drawRect(r, skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(1080, 0)], [h(teplo, 0.16), h(teplo, 0.0)], [0, 1])))

    return f
