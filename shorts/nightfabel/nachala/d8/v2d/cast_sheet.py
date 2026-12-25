"""Картинка героев для Gemini: Вадим из зеркала (образец рисунка ChatGPT) и все герои тем же приёмом.

  python cast_sheet.py <кадр зеркала.jpg> <выход-по-пояс.jpg> <выход-лица.jpg>
"""

import os, sys
import cv2
import numpy as np
import heroes as Z
from figure import m, tr, pop
import body as BD
from PIL import Image, ImageDraw, ImageFont

FONT = os.path.normpath(os.path.join(Z.HERE, "../../../../../tools/tt_demo_fonts/Montserrat-700.ttf"))
FONT_R = os.path.normpath(os.path.join(Z.HERE, "../../../../../tools/tt_demo_fonts/Montserrat[wght].ttf"))
WARM, RIM = "ffb46a", "ff8a5a"


def night(w, h, seed=3):
    """Мокрая ночная улица в расфокусе: тёмный верх, тёплые и красные огни, редкий дождь."""
    rng = np.random.default_rng(seed)
    y = np.linspace(0, 1, h)[:, None, None]
    top, bot = np.array([14, 18, 30], float), np.array([34, 24, 26], float)
    img = (top * (1 - y) + bot * y) * np.ones((h, w, 3))
    glow = np.zeros((h, w, 3), np.float32)
    for _ in range(26):
        cx, cy = rng.uniform(0, w), rng.uniform(h * 0.05, h * 0.75)
        r = rng.uniform(14, 46)
        col = [(255, 176, 96), (255, 120, 80), (120, 170, 255), (255, 214, 150)][rng.integers(0, 4)]
        cv2.circle(glow, (int(cx), int(cy)), int(r), [c * rng.uniform(0.18, 0.45) for c in col], -1, cv2.LINE_AA)
    glow = cv2.GaussianBlur(glow, (0, 0), 9)
    img = np.clip(img + glow, 0, 255)
    for _ in range(90):
        x0, y0 = rng.uniform(0, w), rng.uniform(0, h)
        cv2.line(img, (int(x0), int(y0)), (int(x0 - 3), int(y0 + 26)), (150, 160, 180), 1, cv2.LINE_AA)
    img = cv2.GaussianBlur(img.astype(np.float32), (0, 0), 0.7)
    return np.clip(img, 0, 255).astype(np.uint8)


def cell(fn, w=600, h=860, x0=300, y0=215, k=0.94, bg=None, seed=3):
    m.begin(w, h)
    m.v.C.b[:, :, :3] = night(w, h, seed)
    tr(x0, y0, k)
    fn()
    pop()
    return cv2.cvtColor(m.v.C.b[:, :, :3], cv2.COLOR_RGB2BGR).copy()


import hand as HA
from figure import CLOTH, Lens, arm, v

CLOTH.setdefault("olive", dict(deep="1e2214", dark="353a24", base="50563a", lit="6c7350", hi="9aa27a", line="a6ad86"))
CLOTH.setdefault("pajama", dict(deep="2c4258", dark="40607a", base="5c7f99", lit="86a6bc", hi="b8cfdc", line="c9dbe5"))
YSK = dict(HA.SKIN, hi="ffe0c2", base="f3c6a6", mid="dca28a", shade="b6776c", deep="804a48")
LSK = dict(HA.SKIN, hi="ffe6cc", base="f4caae", mid="dcab94", shade="b98274", deep="85504a")


def hang(w, cl, sk, y=470, size=1.0, wave=0.0):
    ln = Lens(2100, 250)
    for s in (-1, 1):
        S0 = v(s * 158 * w, 146, 0)
        if wave and s > 0:
            arm(s, S0, v(s * 230 * w, 40, 120), ln, CLOTH[cl], "open", (0.1, -1, 0.1), (0.1, 0.2, 1), v(s * 1, 0.6, -0.2), sk,
                l1=205 * w ** 0.5, l2=186 * w ** 0.5, hand_size=size, wide=w)
        else:
            arm(s, S0, v(s * 186 * w, y, 40), ln, CLOTH[cl], "fist", (s * 0.05, 0.9, 0.42), (-s * 1.0, 0.0, 0.1), v(s * 0.75, 0.9, -0.75), sk,
                l1=205 * w ** 0.5, l2=186 * w ** 0.5, hand_size=size, wide=w)


def pockets(w, cl, sk):
    """Руки в карманах: рукав уходит в карман, кисть скрыта клапаном."""
    ln = Lens(2100, 250)
    for s in (-1, 1):
        S0 = v(s * 158 * w, 146, 0)
        arm(s, S0, v(s * 112 * w, 430, 120), ln, CLOTH[cl], "fist", (-s * 0.3, 0.9, 0.3), (-s * 1.0, 0.0, 0.1), v(s * 0.8, 0.5, -0.6), sk,
            hand_size=0.85, wide=w)
        x = s * 108 * w
        m.P(m.G(420, 540, "4c5236", "2c311c"), (x - 52, 424), (x + 52, 424), (x + 56, 540), (x - 56, 540))
        m.L("80262a18", 2.4, (x - 52, 426), (x + 52, 426))
        m.L("609aa27a", 1.2, (x - 50, 423), (x + 50, 423))


def yulia_bust(st):
    Z.yulia_back(st)
    Z.parka()
    pockets(0.88, "olive", YSK)
    tr(0, 0, 1.0, st.get("roll", 0))
    Z.head_yulia(st, WARM, RIM)
    pop()


def lesha_bust(st):
    # тело ребёнка меньше и короче, голова крупнее — детские пропорции
    tr(0, 22, 0.8)
    Z.pajama()
    hang(0.72, "pajama", LSK, y=400, size=0.9, wave=1.0)
    pop()
    tr(0, 0, 0.96, st.get("roll", 0))
    Z.head_lesha(st, WARM, RIM)
    pop()


def heroes_cells():
    Z.use_new_heads()
    return [
        ("Шеф", "банкир, 60+, грузный, лысина с седыми висками", cell(lambda: BD.sit_boss(0, dict(yaw=-0.14, smirk=0.55, gx=0.15, gy=-0.1), WARM, RIM))),
        ("Миша Вуду", "владелец клубов, лысый, щетина, белая рубашка", cell(lambda: BD.stand_misha(0, dict(yaw=0.22, smile=0.6, smirk=0.3, open=0.3, cock=0.6), WARM, "ff4f9a"))),
        ("Макс", "29, банкир, главный герой («ты»)", cell(lambda: BD.sit_max(0, dict(yaw=0.30, smirk=0.7, cock=0.4, gx=0.2), WARM, RIM))),
        ("Юля", "19, активистка, чёрные волосы, оливковая парка", cell(lambda: yulia_bust(dict(yaw=0.12, gx=-0.1)))),
        ("Лёша", "мальчик лет восьми, лысый после химии", cell(lambda: lesha_bust(dict(yaw=-0.1, smile=0.45, gx=0.1)), k=1.0, y0=250)),
    ]


def label(img, title, sub, w):
    pil = Image.fromarray(img[:, :, ::-1])
    d = ImageDraw.Draw(pil)
    f1 = ImageFont.truetype(FONT, 34)
    f2 = ImageFont.truetype(FONT, 20)
    d.text((24, 872), title, font=f1, fill=(255, 240, 214))
    d.text((24, 918), sub, font=f2, fill=(196, 206, 222))
    return np.array(pil)[:, :, ::-1]


def main(mirror, out_bust, out_heads):
    W = 1800
    tiles = []
    mv = cv2.imread(mirror)
    # окно зеркала из кадра «Drive2»: Вадим крупно
    crop = mv[230:1630, 0:1080]
    crop = cv2.resize(crop, (600, int(600 * crop.shape[0] / crop.shape[1])))
    pad = np.zeros((860, 600, 3), np.uint8)
    pad[:] = (64, 42, 28)
    yy = (860 - crop.shape[0]) // 2
    pad[max(0, yy):max(0, yy) + min(860, crop.shape[0])] = crop[:860]
    tiles.append(("Вадим · образец", "рисунок ChatGPT: бежит за машиной, в зеркале", pad))
    tiles += heroes_cells()
    H = 150 + 2 * 960
    sheet = np.zeros((H, W, 3), np.uint8)
    sheet[:] = (40, 30, 22)
    for i, (t, sub, im) in enumerate(tiles):
        r, c = divmod(i, 3)
        x, y = c * 600, 150 + r * 960
        lab = np.zeros((960, 600, 3), np.uint8)
        lab[:] = (40, 30, 22)
        lab[:860] = im
        lab = label(lab, t, sub, 600)
        sheet[y:y + 960, x:x + 600] = lab
    pil = Image.fromarray(sheet[:, :, ::-1])
    d = ImageDraw.Draw(pil)
    d.text((30, 34), "Герои «Духless» в рисунке Вадима из зеркала", font=ImageFont.truetype(FONT, 46), fill=(255, 236, 200))
    d.text((32, 98), "один приём ChatGPT на всех · лица пока условные — их сделает Gemini, я перенесу в код",
           font=ImageFont.truetype(FONT, 22), fill=(190, 200, 216))
    cv2.imwrite(out_bust, np.array(pil)[:, :, ::-1], [1, 92])

    # лица: 4 выражения у каждого
    Z.use_new_heads()
    names = [("vadim", "Вадим"), ("boss", "Шеф"), ("misha", "Миша"), ("max", "Макс"), ("yulia", "Юля"), ("lesha", "Лёша")]
    ex = [("спокойно", dict()), ("ухмылка", dict(yaw=0.4, smirk=0.8, cock=0.5, gx=0.4)),
          ("злость", dict(yaw=-0.35, angry=0.8, squint=0.3, gx=-0.3)), ("говорит", dict(yaw=0.18, open=0.6, sad=0.6, wide=0.4, up=0.4))]
    cw, ch = 400, 400
    W2, H2 = 140 + 4 * cw, 90 + len(names) * ch
    m.begin(W2, H2)
    m.v.C.b[:, :, :3] = night(W2, H2, 11)
    for r, (n, _) in enumerate(names):
        for i, (_, e) in enumerate(ex):
            e = dict(e, yaw=0 if n == "vadim" else e.get("yaw", 0))
            m.c.save()
            m.c.clipRect(m.skia.Rect.MakeXYWH(140 + i * cw + 6, 90 + r * ch + 4, cw - 12, ch - 8))
            tr(140 + i * cw + cw / 2, 90 + r * ch + 190, 1.3)
            if n == "yulia":
                Z.yulia_back(e)
            Z.HEADS2[n](e)
            pop()
            m.c.restore()
    img = cv2.cvtColor(m.v.C.b[:, :, :3], cv2.COLOR_RGB2BGR).copy()
    pil = Image.fromarray(img[:, :, ::-1])
    d = ImageDraw.Draw(pil)
    f = ImageFont.truetype(FONT, 26)
    for r, (_, t) in enumerate(names):
        d.text((16, 90 + r * ch + 170), t, font=f, fill=(255, 236, 200))
    for i, (t, _) in enumerate(ex):
        d.text((140 + i * cw + 130, 30), t, font=f, fill=(200, 210, 226))
    cv2.imwrite(out_heads, np.array(pil)[:, :, ::-1], [1, 92])


if __name__ == "__main__":
    main(*sys.argv[1:4])
