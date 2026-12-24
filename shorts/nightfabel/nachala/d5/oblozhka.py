"""Обложка из чистого кадра: python oblozhka.py кадр.png выход.jpg y "СТРОКА|ЖЁЛТАЯ *СТРОКА*" [модуль время — если нужен свет из модуля].
Слова между звёздочками жёлтые. Важное держится в середине: сетка профиля обрезает верх и низ."""
import importlib, os, sys

MY = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [MY, os.path.join(MY, "..", "d4"), os.path.join(MY, "..", "d3"), os.path.join(MY, "..")]
from lib import *

sys.path.insert(0, MY)
import go

im = cv2.imread(sys.argv[1])
if len(sys.argv) > 5:
    im = np.clip(importlib.import_module(sys.argv[5]).svet(im.astype("f4") / 255, float(sys.argv[6])) * 255 + 0.5, 0, 255).astype("u1")
im = np.ascontiguousarray(np.dstack([im, np.full((H, W), 255, "u1")]))
sf = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
c = sf.getCanvas()
y0 = float(sys.argv[3])
R = [[w for w in r.split()] for r in sys.argv[4].split("|")]
fit = []
for r in R:
    s = " ".join(r).replace("*", "")
    z = 190
    while kit.font(kit.RUBIK(860), z).measureText(s) > 930 and z > 60:
        z -= 1
    fit.append(min(z, 158))
h = sum(fit) * 1.08
c.drawRect(skia.Rect.MakeLTRB(0, y0 - h * 0.95, W, y0 + h * 1.25), pt(sh=lin(0, y0 - h * 0.95, 0, y0 + h * 1.25, [skia.ColorSetARGB(0, 8, 10, 30), skia.ColorSetARGB(200, 8, 10, 30), skia.ColorSetARGB(200, 8, 10, 30), skia.ColorSetARGB(0, 8, 10, 30)], [0, 0.32, 0.74, 1])))
y = y0 - h / 2
for r, z in zip(R, fit):
    fn = kit.font(kit.RUBIK(860), z)
    gap, y_ = z * 0.27, y + z * 0.90
    tot = sum(fn.measureText(w.replace("*", "")) for w in r) + gap * (len(r) - 1)
    for ps in range(3):
        x = W / 2 - tot / 2
        for w in r:
            s = w.replace("*", "")
            b = skia.TextBlob.MakeFromString(s, fn)
            if ps == 0:
                p = pt("05070f", 0.75, blur=16)
                p.setStyle(skia.Paint.kStrokeAndFill_Style), p.setStrokeWidth(22)
                c.drawTextBlob(b, x, y_ + 8, p)
            elif ps == 1:
                p = pt("0a0e1f")
                p.setStyle(skia.Paint.kStrokeAndFill_Style), p.setStrokeWidth(z * 0.17), p.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawTextBlob(b, x, y_, p)
            else:
                c.drawTextBlob(b, x, y_, pt("ffd93b" if "*" in w else "ffffff"))
            x += fn.measureText(s) + gap
    y += z * 1.08
sf.flushAndSubmit()
cv2.imwrite(sys.argv[2], im[..., :3], [1, 95])
