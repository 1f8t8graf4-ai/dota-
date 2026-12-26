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


# ------------------------------------------------------------ тень героя в карте теней черновика
import go
from go import go4
from baza import Heap


class XT(tuple):
    shade = None


class Kucha(Heap):
    """Heap, который несёт ещё и невидимое тело: оно только бросает тень на вещи сцены."""

    shade = None

    def done(s):
        r = XT(super().done())
        r.shade = s.shade
        return r


_go0, _dep0, _E = go4.r5.Shot.go, go4.r5.depth, [None, None]


def _dep1(X, Y, Q, T, Z):
    _dep0(X, Y, Q, T, Z)
    if _E[0] is not None:
        P, t, M = _E[0]
        if _E[1] is None or _E[1].shape != Z.shape:
            _E[1] = np.zeros_like(Z)
        go._depth(*go4.r5.sun(P, M), t, _E[1])
        np.maximum(Z, _E[1], out=Z)


def _go1(s, view, X, pl, MT, FL, centre, half, jit=(0, 0), sj=(0, 0), *a, **k):
    e = getattr(X, "shade", None)
    if e is None:
        _E[0] = None
    else:  # та же матрица солнца, что внутри Shot.go
        L = pl.L / np.linalg.norm(pl.L)
        q = np.cross(L, [0, 0, 1.0]); q /= np.linalg.norm(q)
        b = np.cross(q, L); z = s.S / (2 * half); M = np.zeros((5, 3))
        M[0], M[1], M[2] = q, b, L
        M[3] = z, s.S / 2 - z * (q @ centre) + sj[0], s.S / 2 - z * (b @ centre) + sj[1]
        _E[0] = np.asarray(e[0], "f8"), e[1], M
    try:
        return _go0(s, view, X, pl, MT, FL, centre, half, jit, sj, *a, **k)
    finally:
        _E[0] = None


if not getattr(go4.r5.Shot, "_ten", False):
    go4.r5.Shot._ten = True
    go4.r5.depth, go4.r5.Shot.go = _dep1, _go1


@functools.lru_cache(maxsize=16)
def telo(fn):
    try:
        a = np.load(fn)
        return a["V"].astype("f8"), a["T"].astype("i4")
    except FileNotFoundError:
        return None


def ten(klip, t, t0, P0, k=1.0):
    """Тело героя в момент t в координатах сцены: (точки, треугольники) для Kucha.shade; пишется на каждый второй кадр."""
    i = int((t - t0) * FPS_ / 2 + 0.5) * 2
    q = telo(os.path.join(SPR, klip, "ten%04d.npz" % i))
    return None if q is None else (q[0] * k + np.asarray(P0, "f8"), q[1])
