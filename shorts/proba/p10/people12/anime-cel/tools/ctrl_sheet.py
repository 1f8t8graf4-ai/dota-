# Контрольный лист для Андрея и Gemini: сверху шея/голова крупно в 3 кадрах шага, снизу кисти крупно.
# Кадры сначала:  node render.mjs --stills=0.3,1.0,2.3 --out=out/ctrl
# Потом:          python3 tools/ctrl_sheet.py out/ctrl out/ctrl.jpg
# Рамки подобраны под шаг v8.4 (Макс в центре, 1080×1920). Сдвинул фигуру — поправь HEAD и HANDS.
import sys, os
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
nm = lambda t: os.path.join(src, 't' + t.replace('.', '_') + ('0' if len(t.split('.')[-1]) == 1 else '') + '.png')
HEAD = [('0.3', (470, 410, 770, 710)), ('1.0', (470, 410, 770, 710)), ('2.3', (470, 410, 770, 710))]
HANDS = [('1.0', (372, 1170)), ('1.0', (737, 1232)), ('0.3', (576, 1218))]   # центр кисти, вырез R*2
def get(t):
    p = nm(t)
    if not os.path.exists(p): p = os.path.join(src, 't%s.png' % t.replace('.', '_'))
    return Image.open(p).convert('RGB')
Z = 700; R = 105
W = Image.new('RGB', (Z * 3, Z * 2 + 40), (14, 14, 18)); d = ImageDraw.Draw(W)
for i, (t, box) in enumerate(HEAD):
    W.paste(get(t).crop(box).resize((Z, Z), Image.LANCZOS), (i * Z, 20)); d.text((i * Z + 8, 2), 'шея ' + t, fill=(255, 220, 120))
for i, (t, (cx, cy)) in enumerate(HANDS):
    W.paste(get(t).crop((cx - R, cy - R, cx + R, cy + R)).resize((Z, Z), Image.LANCZOS), (i * Z, Z + 40)); d.text((i * Z + 8, Z + 22), 'кисть ' + t, fill=(255, 220, 120))
W.save(out, quality=88); print(out, W.size)
