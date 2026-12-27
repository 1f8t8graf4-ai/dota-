"""Отражение в зеркале: своя сцена глазами зеркала, картинка перевёрнута слева направо и видна только внутри clip."""
import numpy as np, skia
import go

W = go.W


class Otraz(go.Layer):
    """r — сцена-кортеж; её камера смотрит назад и наводится на точку, перевёрнутую относительно середины кадра.
    over(c) рисует поверх сцены до переворота, clip — форма стекла в кадре."""

    def __init__(s, r, clip, over=None, **k):
        super().__init__(r, clip=clip, **k)
        s.per = [(W - x, y) for x, y in clip]
        s.over = over

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL, k, full):
        g4 = go.go4
        cm = g4.clipmask(s.per, 0, 0, W_, H_, k)
        im, _ = g4.one(s.r, W_, H_, jit, sj, MT, FL, s.key, s.S, full, s.line, k, cm=cm, lut=np.zeros(len(go.MATS) + 1, "u1"))
        im = im.copy()
        if s.over:
            g = im[..., 3].copy()
            im[..., 3] = 255
            sf = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
            c = sf.getCanvas()
            c.scale(k, k)
            s.over(c)
            sf.flushAndSubmit()
            im[..., 3] = g
        im = im[:, ::-1]
        cf = g4.clipmask(s.clip, 0, 0, W_, H_, k)
        w_ = cf > 0 if mk is None else (cf > 0) & (mk >= 2)
        a = cf[w_][:, None].astype("i4")
        comp[w_] = ((comp[w_].astype("i4") * (255 - a) + im[w_].astype("i4") * a) // 255).astype("u1")
