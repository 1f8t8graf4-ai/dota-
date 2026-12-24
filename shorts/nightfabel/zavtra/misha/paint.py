"""Отрисовка: области кадра (кожа, волосы, рубашка…) плоскими цветами,
тень от формы и падающая тень, контровой свет, блики. Всё векторное."""

import numpy as np
import skia
from rig import unit, col4, mix, hexc


class Light:
    """Свет сцены. key — направление на ключевой свет, rim — на контровой (в мире)."""

    def __init__(self, key, key_col, amb_col, rim=None, rim_col=(1, 0.9, 0.7), rim_k=0.0, spec=0.0):
        self.key = unit(key)
        self.key_col = np.asarray(key_col, float)
        self.amb_col = np.asarray(amb_col, float)
        self.rim = None if rim is None else unit(rim)
        self.rim_col = np.asarray(rim_col, float)
        self.rim_k = rim_k
        self.spec = spec


def paint(c, color, a=1.0, shader=None):
    p = skia.Paint(AntiAlias=True)
    if shader is not None:
        p.setShader(shader)
        p.setAlphaf(a)
    else:
        p.setColor4f(col4(color, a))
    return p


def lin(x0, y0, x1, y1, cols):
    return skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [skia.Color4f(*np.clip(cc, 0, 1)[:3], 1).toColor() for cc in cols])


def material(alb, light, tint=(1, 1, 1)):
    alb = np.asarray(alb, float)[:3]
    lit = alb * light.key_col
    sh = alb * light.amb_col * np.asarray(tint)
    return lit, sh


def shade_region(c, fr, mask, alb, light, tint=(1.0, 0.86, 0.84), grad=0.07, deep=0.0,
                 spec=None, rim=True, sigma=0.9, dilate=True):
    """Залить область: свет, тень формы и падающая тень, глубокая тень, блик, контровой свет."""
    import cv2

    if not mask.any():
        return None
    m = mask.astype(np.uint8)
    if dilate:
        m = cv2.dilate(m, np.ones((3, 3), np.uint8))
    region = fr.path(m.astype(bool), sigma)
    lit, sh = material(alb, light, tint)
    b = region.getBounds()
    # мягкий градиент по свету: ближе к источнику чуть светлее
    L = light.key
    dx, dy = -L[0], -L[1]
    ln = max(1e-6, (dx * dx + dy * dy) ** 0.5)
    dx, dy = dx / ln, dy / ln
    cx, cy = b.centerX(), b.centerY()
    r = max(b.width(), b.height()) / 2
    shader = lin(cx - dx * r, cy - dy * r, cx + dx * r, cy + dy * r, [lit * (1 + grad), lit * (1 - grad)])
    c.drawPath(region, paint(c, lit, shader=shader))
    c.save()
    c.clipPath(region, doAntiAlias=True)
    shadow = mask & ~fr.lit()
    shadow = fr.islands(shadow, 40) & mask
    if shadow.any():
        c.drawPath(fr.path(shadow, sigma), paint(c, sh))
    if deep > 0:
        d2 = mask & (fr.ndl < -0.45)
        if d2.any():
            c.drawPath(fr.path(d2, sigma * 1.6), paint(c, sh * (1 - deep), 0.8))
    if spec is not None:
        H = unit(light.key + fr.V.mean((0, 1)))
        nh = np.einsum("hwk,k->hw", fr.N, H)
        s2 = mask & fr.lit() & (nh > spec[0])
        if s2.any():
            c.drawPath(fr.path(s2, sigma * 1.8), paint(c, mix(lit, [1, 1, 1], spec[1]), spec[2]))
    if rim and light.rim is not None and light.rim_k > 0:
        nr = np.einsum("hwk,k->hw", fr.N, light.rim)
        nv = np.einsum("hwk,hwk->hw", fr.N, fr.V)
        rr = mask & (nr > 0.3) & (nv < 0.26)
        if rr.any():
            c.drawPath(fr.path(rr, sigma * 0.8), paint(c, mix(lit, light.rim_col, 0.6), light.rim_k))
    c.restore()
    return region
