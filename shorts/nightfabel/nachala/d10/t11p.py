"""Вадим в боковом зеркале: бежит за машиной, машет «постой», отстаёт, встаёт и опускает руку — рисунком вместо чёрного силуэта.
Остальное — ../d7/t11.py без правок; на пропуске в луже теперь его лицо, как в ../d9/t06p.py.
"""
import inspect, math
import numpy as np
import skia
import ploskiy  # люди — отсюда
import t06p
import t11 as q
from osnova import *
from lyudi9 import kadr, rech, slogi
import mixkit as MX
from beg10 import Begun, Zerk

q.t06.badge = t06p.badge
T4, STOP, T5 = q.T4, q.STOP, q.T5
SHAG = 1.55  # полных циклов бега в секунду
POSTOJ = slogi((T4 + 0.10, 2, 0.42), (T4 + 0.95, 2, 0.46), (T4 + 1.75, 2, 0.40))
_F = {}


def rel(t):
    """Сколько до него, м: сначала совсем рядом, лицо видно, потом отстаёт."""
    n = t - T4
    return 2.25 + 0.62 * n + 0.86 * n * n


def pricel(r):
    """Куда смотрит зеркало: вблизи — в лицо, вдали — в середину фигуры."""
    k = cl((r - 2.2) / 2.6)
    return mix(1.40, 0.94, k * k * (3 - 2 * k))


def chel(t, ppm, d):
    """Рисунок на этот кадр: картинка, точка земли под ним и сколько точек в метре. Рисуется один раз на кадр."""
    k = (round(t * 60), round(ppm, 1))
    if k not in _F:
        while len(_F) > 6:
            _F.pop(next(iter(_F)))
        n = t - T4
        b = io_(t, STOP - 0.05, STOP + 0.42)
        ph = 0.62 + SHAG * (min(t, STOP - 0.05) - T4) + SHAG * 0.18 * b
        op = io_(t, STOP + 0.18, STOP + 0.80)
        mah = sin(2 * pi * 1.55 * n + 0.4) * (1 - io_(t, STOP - 0.1, STOP + 0.2))
        r = rech(t, POSTOJ, 0.10)
        P = dict(talk=1.5 * r, mouth="sad", open=0.62 - 0.12 * b, bi=-0.55, bo=0.35, by=-0.15 - 0.2 * r, furrow=0.5, nod=0.5 * r + 1.3 * op, tilt=0.035 * sin(2 * pi * ph) * (1 - b) + 0.03 * op, look=0.05)
        w, h = int(2.3 * ppm), int(2.75 * ppm)
        v = Zerk(max(d, 1.2), ppm, w, h)
        a = np.zeros((h, w, 4), "u1")
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
        c = sf.getCanvas()
        Begun(v, ph, b=b, mah=mah, op=op, P=P, naklon=2.0 * sin(pi * ph) * (1 - b), vdoh=sin(t * 9) * b).draw(c)
        y0, y1 = h / 2 - 0.85 * ppm, h / 2 + 1.15 * ppm  # ночь: сверху чуть, к ногам темнее; дальше — синее
        dl = cl((d - 2.5) / 9.0)
        c.drawRect(skia.Rect.MakeWH(w, h), skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [skia.Color4f(0.10, 0.16, 0.42, 0.10 + 0.22 * dl).toColor(), skia.Color4f(0.04, 0.06, 0.22, 0.46 + 0.12 * dl).toColor()])))
        sf.flushAndSubmit()
        _F[k] = skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), (w / 2, h / 2 + 1.15 * ppm)
    return _F[k]


def vadim(c, kk, vm_, t, r_, x_):
    """Поставить рисунок в отражение: место, размер и наклон — от камеры зеркала, под ногами — тень и отражение в мокром асфальте."""
    X_, Y_, _ = MX.p2(vm_, kk, np.array([[x_, -r_, 0.0], [x_, -r_, 1.65]]))
    A, B = np.array([X_[0], Y_[0]], "f8"), np.array([X_[1], Y_[1]], "f8")
    m = np.linalg.norm(B - A) / 1.65  # точек кадра (1080) в метре
    tq = kadr(t)
    im, (ox, oy) = chel(tq, max(60.0, min(1400.0, _ppm(tq, m) * kk)), r_)
    ppm = im.height() / 2.75
    c.save()
    c.translate(*map(float, A)), c.rotate(math.degrees(math.atan2(B[0] - A[0], A[1] - B[1])))
    k = float(m / ppm)
    c.save()  # отражение в мокрой дороге
    c.scale(k, -k)
    c.drawImage(im, -ox, -oy, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=0.26, ImageFilter=skia.ImageFilters.Blur(0.012 * ppm, 0.045 * ppm)))
    c.restore()
    c.drawOval(skia.Rect.MakeLTRB(-0.30 * m, -0.035 * m, 0.30 * m, 0.045 * m), pt("050818", 0.50, blur=max(0.03 * m, 1)))
    c.scale(k, k)
    c.drawImage(im, -ox, -oy, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), None)
    c.restore()


def _ppm(tq, m):
    return _F.setdefault(("m", round(tq * 60)), m)


_src = inspect.getsource(q.s4)
_a, _b = _src.index('    m = kto("vadim")'), _src.index("    clip = list(zip(gx.tolist(), gy.tolist()))")
_src = _src[:_a] + _src[_b:]
for _x, _y in ((", In((r11.plV(), P_, vm, ((XM + z4.VX, -r_, 1.0), 1.7)), clip, S=1024, line=0.012, key=416)", ""),
               ("        MX.rain(c, vm_, kk, t, v=(0, 9, 0), n=300, seed=4, near=0.6, a=0.45)\n", "        vadim(c, kk, vm_, t, r_, XM + z4.VX)\n        MX.rain(c, vm_, kk, t, v=(0, 9, 0), n=300, seed=4, near=0.6, a=0.45)\n"),
               ("0.94 - 1.15", "pricel(r_) - 1.15")):
    assert _src.count(_x) == 1, _x
    _src = _src.replace(_x, _y)
_ns = dict(q.__dict__, vadim=vadim, rel=rel, pricel=pricel)
exec(compile(_src, "t11p.s4", "exec"), _ns)
s4 = _ns["s4"]
SHOTS = [({q.s4: s4}.get(f, f), a, e) for f, a, e in q.SHOTS]
DUR, TITLES, top = q.DUR, q.TITLES, q.top
