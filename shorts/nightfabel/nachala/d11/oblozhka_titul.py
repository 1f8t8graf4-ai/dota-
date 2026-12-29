"""python tit.py ru|en|de вход.png выход.png — заголовок и плашка поверх кадра"""
import sys, cv2, numpy as np
from lib import *
T = dict(ru=("УВОЛЕН ЗА", "ПОДПИСЬ", "ЧАСТЬ 1"), en=("FIRED FOR A", "SIGNATURE", "PART 1"), de=("GEFEUERT FÜR EINE", "UNTERSCHRIFT", "TEIL 1"))[sys.argv[1]]
im = cv2.imread(sys.argv[2]); h, w = im.shape[:2]
im = cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_LANCZOS4) if w != 1080 else im
a = np.ascontiguousarray(np.dstack([im, np.full(im.shape[:2], 255, "u1")]))
sf = skia.Surface(a, colorType=skia.kBGRA_8888_ColorType); c = sf.getCanvas()
c.drawRect(skia.Rect.MakeWH(1080, 760), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 760)], [skia.Color(8, 6, 34, 120), skia.Color(8, 6, 34, 110), skia.Color(8, 6, 34, 0)], [0, .62, 1])))
F = lambda z: kit.font(BLACK(), z)
def line(s, y, hmax, wmax, col):
    f = F(100); k = abs(f.getMetrics().fCapHeight) / 100
    z = min(hmax / k, wmax / f.measureText(s) * 100); f = F(z); f.setHinting(skia.FontHinting.kNone); f.setSubpixel(True)
    x, H = 540 - f.measureText(s) / 2, z * k
    b = skia.TextBlob.MakeFromString(s, f)
    c.drawTextBlob(b, x, y + H + 7, skia.Paint(AntiAlias=True, Color=skia.Color(6, 4, 24, 190), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=20, StrokeJoin=skia.Paint.kRound_Join, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)))
    c.drawTextBlob(b, x, y + H, skia.Paint(AntiAlias=True, Color=skia.Color(14, 10, 40), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=18, StrokeJoin=skia.Paint.kRound_Join))
    c.drawTextBlob(b, x, y + H, skia.Paint(AntiAlias=True, Color=col))
    return y + H
Y = skia.Color(255, 208, 48)
y = line(T[0], 278, 92, 930, skia.ColorWHITE)
y = line(T[1], y + 40, 124, 930, Y)
f = F(46); q = f.measureText(T[2]); y += 46; x0 = 540 - 930 / 2 + 6
c.drawRoundRect(skia.Rect.MakeXYWH(x0, y, q + 56, 66), 16, 16, skia.Paint(AntiAlias=True, Color=Y))
c.drawString(T[2], x0 + 28, y + 49, f, skia.Paint(AntiAlias=True, Color=skia.Color(24, 16, 44)))
sf.flushAndSubmit()
cv2.imwrite(sys.argv[3], a[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 95])
