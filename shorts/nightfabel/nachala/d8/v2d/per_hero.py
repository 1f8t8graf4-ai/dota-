"""По картинке на героя для Gemini: слева по пояс, справа лицо в 4 выражениях; отдельно Вадим из зеркала.

  python per_hero.py <кадр зеркала.jpg> <папка>
"""

import os, sys
import cv2
import numpy as np
import cast_sheet as CS
import heroes as Z
import body as BD
from figure import m, tr, pop
from PIL import Image, ImageDraw, ImageFont

EX = [("спокойно", dict()), ("ухмылка", dict(yaw=0.4, smirk=0.8, cock=0.5, gx=0.4)),
      ("злость", dict(yaw=-0.35, angry=0.8, squint=0.3, gx=-0.3)), ("говорит", dict(yaw=0.18, open=0.6, sad=0.6, wide=0.4, up=0.4))]


def faces(n, seed):
    """Четыре выражения 2 × 2 на ночном фоне, 600 × 860."""
    w, h = 600, 860
    m.begin(w, h)
    m.v.C.b[:, :, :3] = CS.night(w, h, seed)
    for i, (_, e) in enumerate(EX):
        cx, cy = 150 + (i % 2) * 300, 50 + (i // 2) * 420
        m.c.save()
        m.c.clipRect(m.skia.Rect.MakeXYWH(cx - 146, cy, 292, 400))
        tr(cx, cy + 190, 1.18)
        if n == "yulia":
            Z.yulia_back(e)
        Z.HEADS2[n](e)
        pop()
        m.c.restore()
    img = cv2.cvtColor(m.v.C.b[:, :, :3], cv2.COLOR_RGB2BGR).copy()
    pil = Image.fromarray(img[:, :, ::-1])
    d = ImageDraw.Draw(pil)
    f = ImageFont.truetype(CS.FONT, 20)
    for i, (t, _) in enumerate(EX):
        cx, cy = 150 + (i % 2) * 300, 50 + (i // 2) * 420
        d.text((cx - d.textlength(t, font=f) / 2, cy - 30), t, font=f, fill=(210, 218, 232))
    return np.array(pil)[:, :, ::-1]


def sheet(title, sub, bust, face_img):
    W, H = 1200, 1000
    out = np.zeros((H, W, 3), np.uint8)
    out[:] = (40, 30, 22)
    out[140:1000, 0:600] = bust
    out[140:1000, 600:1200] = face_img
    pil = Image.fromarray(out[:, :, ::-1])
    d = ImageDraw.Draw(pil)
    d.text((30, 30), title, font=ImageFont.truetype(CS.FONT, 44), fill=(255, 236, 200))
    d.text((32, 90), sub, font=ImageFont.truetype(CS.FONT, 22), fill=(190, 200, 216))
    return np.array(pil)[:, :, ::-1]


def main(mirror, outdir):
    os.makedirs(outdir, exist_ok=True)
    Z.use_new_heads()
    W_, R_ = CS.WARM, CS.RIM
    heroes = [
        ("shef", "Шеф", "банкир, 60+, грузный, лысина с седыми висками, второй подбородок",
         lambda: BD.sit_boss(0, dict(yaw=-0.14, smirk=0.55, gx=0.15, gy=-0.1), W_, R_), {}),
        ("misha", "Миша Вуду", "около 40, владелец клубов, лысый, щетина, тяжёлые веки",
         lambda: BD.stand_misha(0, dict(yaw=0.22, smile=0.6, smirk=0.3, open=0.3, cock=0.6), W_, "ff4f9a"), {}),
        ("max", "Макс", "29, банкир, главный герой («ты»), тёмные волосы",
         lambda: BD.sit_max(0, dict(yaw=0.30, smirk=0.7, cock=0.4, gx=0.2), W_, R_), {}),
        ("yulia", "Юля", "19, активистка, прямые чёрные волосы, оливковая парка с мехом",
         lambda: CS.yulia_bust(dict(yaw=0.12, gx=-0.1)), {}),
        ("lesha", "Лёша", "мальчик лет восьми, лысый после химии, бледный",
         lambda: CS.lesha_bust(dict(yaw=-0.1, smile=0.45, gx=0.1)), dict(k=1.0, y0=250)),
    ]
    key = {"shef": "boss"}
    for i, (fn, title, sub, draw, kw) in enumerate(heroes):
        bust = CS.cell(draw, seed=3 + i, **kw)
        img = sheet(title, sub, bust, faces(key.get(fn, fn), 20 + i))
        cv2.imwrite(os.path.join(outdir, f"{fn}.jpg"), img, [1, 92])
        print(fn)
    mv = cv2.imread(mirror)
    crop = mv[230:1630, 0:1080]
    crop = cv2.resize(crop, (1200, int(1200 * crop.shape[0] / crop.shape[1])))
    out = np.zeros((140 + crop.shape[0], 1200, 3), np.uint8)
    out[:] = (40, 30, 22)
    out[140:] = crop
    pil = Image.fromarray(out[:, :, ::-1])
    d = ImageDraw.Draw(pil)
    d.text((30, 30), "Вадим · образец рисунка", font=ImageFont.truetype(CS.FONT, 44), fill=(255, 236, 200))
    d.text((32, 90), "ChatGPT: бежит за машиной, мы видим его в зеркале", font=ImageFont.truetype(CS.FONT, 22), fill=(190, 200, 216))
    cv2.imwrite(os.path.join(outdir, "vadim-obrazec.jpg"), np.array(pil)[:, :, ::-1], [1, 92])
    print("vadim")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
