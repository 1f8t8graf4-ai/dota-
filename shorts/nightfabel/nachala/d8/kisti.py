"""Кисти тем же приёмом, что лица: форма — из объёмной кисти «Драйва 2» (правильная анатомия, 11 поз),
а раскраска плоская — три тона кожи с резкими границами (свет, середина, тень), тонкие линии между пальцами,
тёплая кромка света. Подменяет figure.put_hand.
"""
from math import hypot

import cv2
import numpy as np
import skia

import kit  # noqa: F401
import figure
import hand
from kit import m

ss = hand.ss
rgb = hand.rgb


def cel_sprite(pose, side, R, px, skin=hand.SKIN, light=(-0.55, 0.62, 0.56), rim=(0.85, 0.15, -0.3), rim_k=0.45):
    """Как hand.sprite, но плоскости света крупные и с резкой границей — как на лицах."""
    px = min(px, 1500)
    s_ = 3 if px < 500 else 2
    w = int(np.ceil(px * 0.50 / 8)) * 8
    a = hand._maps(pose, side, tuple(np.round(np.asarray(R).ravel(), 3)), float(px * s_), w * s_)
    ys, xs = np.where(a[:, :, 3] > -8)
    g0 = 12 * s_
    y0, y1 = max(0, ys.min() - g0) // s_ * s_, min(w * s_, (ys.max() + g0) // s_ * s_)
    x0, x1 = max(0, xs.min() - g0) // s_ * s_, min(w * s_, (xs.max() + g0) // s_ * s_)
    a = a[y0:y1, x0:x1]
    N, z = a[:, :, :3], a[:, :, 3]
    msk = (z > -8).astype("f4")
    k = s_ * px / 700
    # нормали сильно сглажены: на кисти остаются 2–3 больших плоскости, как на лице
    Nb = cv2.GaussianBlur(N, (0, 0), 8.0 * k + 0.1)
    Nb /= np.linalg.norm(Nb, axis=2, keepdims=True) + 1e-6
    L = np.array(light, "f4") / np.linalg.norm(light)
    d = Nb @ L
    c = {q: rgb(v) for q, v in skin.items()}
    t = lambda x: x[:, :, None]
    col = c["shade"] + (c["mid"] - c["shade"]) * t(ss(0.02, 0.06, d))
    col += (c["base"] - col) * t(ss(0.30, 0.34, d))
    col += (c["hi"] - col) * t(ss(0.80, 0.84, d))
    r = np.array(rim, "f4") / np.linalg.norm(rim)
    e = ss(0.62, 0.70, 1 - Nb[:, :, 2]) * ss(0.35, 0.45, Nb @ r)
    col += (c["rim"] - col) * t(e * rim_k)
    # тонкие линии: перепад глубины между пальцами и вогнутые складки
    zz = np.where(msk > 0, z, -0.2).astype("f4")
    rad = max(1, int(round(1.6 * k)))
    near = cv2.dilate(zz, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rad + 1, 2 * rad + 1)))
    edge = ss(0.0030, 0.0050, near - zz) * msk
    Ns = cv2.GaussianBlur(N, (0, 0), 2.0 * k)
    div = (cv2.Sobel(Ns[:, :, 0], cv2.CV_32F, 1, 0) - cv2.Sobel(Ns[:, :, 1], cv2.CV_32F, 0, 1)) * k
    er = cv2.erode(msk, np.ones((3, 3), np.uint8), iterations=max(1, int(3 * k)))
    fold = ss(0.30, 0.55, -div) * er
    col += (c["deep"] - col) * t(np.clip(edge * 0.85 + fold * 0.45, 0, 0.9))
    out = np.dstack([col * t(msk), msk * 255])
    out = cv2.resize(out, (out.shape[1] // s_, out.shape[0] // s_), interpolation=cv2.INTER_AREA)
    return np.clip(out, 0, 255).astype(np.uint8).copy(), (x0 // s_ - w / 2, y0 // s_ - w / 2), px


def put_hand(pose, side, at, k, y, palm, skin=hand.SKIN, size=1.0, rim_k=0.5):
    mt = m.c.getTotalMatrix()
    sc = hypot(mt.getScaleX(), mt.getSkewY())
    px = figure.U * k * size
    s, (x, y0), q = cel_sprite(pose, side, hand.basis(y, palm), max(24, round(px * sc / 4) * 4), skin)
    q = px / q
    img = skia.Image.fromarray(s, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    m.c.drawImageRect(img, skia.Rect.MakeXYWH(at[0] + x * q, at[1] + y0 * q, s.shape[1] * q, s.shape[0] * q), skia.SamplingOptions(skia.FilterMode.kLinear))


figure.put_hand = put_hand
