"""Герой из Blender внутри сцены черновика: кадры с прозрачным фоном лежат в папке SPR/<клип>, 60 в секунду, и ставятся слоем между залом и вещами."""
import functools, os
import numpy as np, cv2, skia

SPR = os.environ.get("SPR", "sprayty")
FPS_ = 60


@functools.lru_cache(maxsize=24)
def kartinka(fn):
    a = cv2.imread(fn, cv2.IMREAD_UNCHANGED)
    if a is None:
        return None
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType, copy=True)


def sprayt(klip, t, t0, dymka=None, a=1.0, svet=()):
    """Слой кадра: герой в момент t; dymka — (цвет, сила) воздуха места поверх героя; svet — [(цвет, сила, откуда (x, y), радиус)] — свет вывески и ламп, ложится только на героя."""
    im = kartinka(os.path.join(SPR, klip, "%04d.png" % int((t - t0) * FPS_ + 0.5)))

    def l(c):
        if im is None:
            return
        r = skia.Rect.MakeWH(1080, 1920); s = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
        c.drawImageRect(im, r, s, skia.Paint(AntiAlias=True, Alphaf=a))
        if dymka:
            h, k = dymka
            f = skia.ColorFilters.Blend(skia.Color4f(int(h[:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:], 16) / 255, 1).toColor(), skia.BlendMode.kSrcIn)
            c.drawImageRect(im, r, s, skia.Paint(AntiAlias=True, ColorFilter=f, Alphaf=k))
        for h, k, o, R in svet:
            if k > 0.003:
                q = lambda al: skia.Color4f(int(h[:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:], 16) / 255, al).toColor()
                c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kScreen))
                c.drawRect(r, skia.Paint(Shader=skia.GradientShader.MakeRadial(o, R, [q(k), q(k * 0.35), q(0)], [0, 0.55, 1])))
                c.drawImageRect(im, r, s, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstIn))
                c.restore()
    return l
