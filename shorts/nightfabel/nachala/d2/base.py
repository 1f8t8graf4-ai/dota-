"""Общее для плоских начал: кисти из ../../podpis15m, время слов из ../tl.py, рывок камеры."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "..", "..", "podpis15m"), os.path.join(HERE, "..")):
    if _p not in sys.path:
        sys.path.append(_p)
import cv2, math
import numpy as np
from kit import *
import kit, lands, tl
from kit import _I

VIEW = skia.Rect.MakeWH(W, H)


def frames(k):
    """Слово -> кадр."""
    return {w: t * FPS for w, t in tl.cue(k).items()}


def path(K, f):
    """Плавно по точкам [(кадр, значения...)]: скорость не рвётся на стыках."""
    if f <= K[0][0]:
        return K[0][1:]
    if f >= K[-1][0]:
        return K[-1][1:]
    i = max(j for j in range(len(K)) if K[j][0] <= f)
    a, b = K[i], K[i + 1]
    h, u = b[0] - a[0], (f - a[0]) / (b[0] - a[0])

    def slope(j, q):
        if j <= 0 or j >= len(K) - 1:
            return 0.0
        l, m, n = K[j - 1], K[j], K[j + 1]
        x, y = (m[q] - l[q]) / (m[0] - l[0]), (n[q] - m[q]) / (n[0] - m[0])
        return 0.0 if x * y <= 0 else 2 * x * y / (x + y)

    r = []
    for q in range(1, len(a)):
        s, e = slope(i, q), slope(i + 1, q)
        r.append((2 * u**3 - 3 * u**2 + 1) * a[q] + (u**3 - 2 * u**2 + u) * h * s + (3 * u**2 - 2 * u**3) * b[q] + (u**3 - u**2) * h * e)
    return tuple(r)


def whip(c, f, a, b, A, B, dx=0, dy=1):
    """Рывок камеры между местами: A уезжает, B приезжает следом."""
    k = io_(f, a, b)
    for q, fn in ((-k, A), (1 - k, B)):
        if abs(q) < 0.999:
            with at(c, dx * W * q, dy * H * q):
                with clip(c, VIEW, False):
                    fn(c, f)


def outlined(c, s, x, y, size, col, ink="1a1036", w=26, f=None, depth=14):
    """Крупная буква или число с обводкой и толщиной."""
    f = f or RUBIK(900)
    for p, d in ((pt(ink, 1, w), depth), (pt(ink, 1, w), 0)):
        p.setStyle(skia.Paint.kStrokeAndFill_Style)
        text(c, s, x, y + d, size, f, p)
    text(c, s, x, y, size, f, col if isinstance(col, skia.Paint) else pt(col))


def blurred(key, fn, r=14, k=0.25):
    """Неподвижный размытый фон из сцены fn(c)."""
    if key not in _I:
        q = skia.Surface(int(W * k), int(H * k))
        q.getCanvas().scale(k, k)
        fn(q.getCanvas())
        a = cv2.GaussianBlur(q.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType), (0, 0), r * k)
        _I[key] = skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kBGRA_8888_ColorType, copy=True)
    return _I[key]


def cover(c, im, p=None):
    c.drawImageRect(im, skia.Rect.MakeWH(im.width(), im.height()), VIEW, SAMP, p)
