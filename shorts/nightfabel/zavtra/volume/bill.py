"""Бутафорская купюра 100 $ и банковская лента — рисуются кодом (numpy + PIL).

Как у настоящих денег издалека: вся площадь в тонкой гравировке, гильоше по краю,
гравированный портрет в овале, печати, номера, крупная «100» в углу.
Это реквизит: вместо надписи страны — FOR MOTION PICTURE USE ONLY, в номере — PROP.
Портрет условный, собран из эллипсов и штриховки.

python3 bill.py tex/bill100.jpg tex/band10k.jpg
"""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1560, 660
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def lines(coord, spacing, dark, aa=1.0):
    """Гравировка: линии вдоль уровней coord, толщина растёт с dark (0..1)."""
    f = np.mod(coord / spacing, 1.0)
    d = np.abs(f - 0.5) * 2.0                     # 0 — середина линии
    return np.clip((dark - d) * spacing / (2.0 * aa) + 0.5, 0.0, 1.0)


def over(a, b):
    return 1.0 - (1.0 - a) * (1.0 - b)


def text_mask(txt, font, xy, anchor="la", size=(W, H), rot=0):
    im = Image.new("L", size, 0)
    ImageDraw.Draw(im).text(xy, txt, font=font, fill=255, anchor=anchor)
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, center=xy)
    return np.asarray(im, np.float32) / 255.0


def engraved(mask, spacing=3.6, angle=35, dark=0.62):
    """Буквы и цифры как гравюра: контур сплошной, внутри штриховка."""
    m8 = Image.fromarray((mask * 255).astype(np.uint8))
    edge = np.asarray(m8.filter(ImageFilter.MaxFilter(5)), np.float32) / 255.0
    inner = np.asarray(m8.filter(ImageFilter.MinFilter(5)), np.float32) / 255.0
    a = math.radians(angle)
    hatch = lines(XX * math.cos(a) + YY * math.sin(a), spacing, dark)
    return np.clip((edge - inner) + inner * hatch, 0, 1)


def ellipse_field(cx, cy, rx, ry):
    return np.sqrt(((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2)


def bill(out):
    rnd = random.Random(100)
    rng = np.random.default_rng(100)
    # бумага: кремово-зелёная, пятна, волокна
    paper = np.empty((H, W, 3), np.float32)
    paper[:] = (224, 227, 210)
    blot = np.asarray(Image.fromarray((rng.random((H // 30, W // 30)) * 255).astype(np.uint8))
                      .resize((W, H), Image.BICUBIC), np.float32) / 255.0
    paper *= (0.965 + 0.05 * blot)[..., None]
    paper += rng.normal(0, 3.0, (H, W, 1)).astype(np.float32)
    img = Image.fromarray(np.clip(paper, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    for _ in range(260):                          # красные и синие волокна
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        a, l = rnd.uniform(0, math.pi), rnd.uniform(4, 11)
        col = (170, 60, 60) if rnd.random() < 0.5 else (60, 80, 160)
        d.line([x, y, x + l * math.cos(a), y + l * math.sin(a)], fill=col, width=1)
    paper = np.asarray(img, np.float32)

    ink = np.array((30, 46, 38), np.float32)       # тёмно-зелёная гравировка
    ink2 = np.array((78, 104, 86), np.float32)     # светлая сетка фона
    green = np.array((36, 112, 84), np.float32)    # печать и номера
    black = np.array((22, 24, 22), np.float32)

    # общий фон: тонкие диагональные линии с муаром
    wav = 6.0 * np.sin(XX / 97.0) * np.sin(YY / 61.0)
    bg = lines(XX * 0.6 + YY + wav, 4.4, 0.20)
    inside = (XX > 64) & (XX < W - 64) & (YY > 64) & (YY < H - 64)
    A_bg = bg * inside * 0.55

    # гильоше по краю: полосы из пересекающихся синусоид
    A_b = np.zeros((H, W), np.float32)
    band = np.minimum(np.minimum(XX, W - 1 - XX), np.minimum(YY, H - 1 - YY))   # расстояние до края
    along = np.where(np.minimum(XX, W - 1 - XX) < np.minimum(YY, H - 1 - YY), YY, XX)
    for k in range(7):
        ph = k * 0.9
        cur = 38 + 13 * np.sin(along / 11.0 + ph) * np.cos(along / 53.0 - ph)
        A_b = over(A_b, np.clip(1.2 - np.abs(band - cur) / 0.8, 0, 1) * 0.85)
    A_b *= (band > 16) & (band < 60)
    for m in (14, 16, 62, 64):                    # тонкие рамки
        A_b = over(A_b, (np.abs(band - m) < 0.7) * 1.0)

    # овал портрета: кольцо токарного узора и гравированный бюст
    ox, oy, rx, ry = 640, 322, 158, 188
    e = ellipse_field(ox, oy, rx, ry)
    ang = np.arctan2((YY - oy) / ry, (XX - ox) / rx)
    ring = (e > 1.0) & (e < 1.16)
    A_ring = ring * lines(ang * 180 + 14 * np.sin(ang * 24), 2.6, 0.55)
    A_ring = over(A_ring, (np.abs(e - 1.0) < 0.008) * 1.0)
    A_ring = over(A_ring, (np.abs(e - 1.16) < 0.006) * 1.0)
    A_bg *= (e > 1.18)                            # фон не заходит в медальон

    u = (XX - ox) / rx
    v = (YY - oy) / ry
    dark = np.full((H, W), 0.42, np.float32)      # фон медальона
    coord = YY.copy()                             # фон — горизонтальные линии
    # плечи и пиджак
    coat = ((u / 1.02) ** 2 + ((v - 0.98) / 0.62) ** 2) < 1.0
    dark = np.where(coat, 0.78 - 0.18 * np.clip(-u, 0, 1), dark)
    coord = np.where(coat, XX * 0.7 - YY * 0.7, coord)
    shirt = coat & (np.abs(u) < 0.34 - (v - 0.42) * 0.55) & (v > 0.42)
    dark = np.where(shirt, 0.16, dark)
    coord = np.where(shirt, YY, coord)
    neck = (np.abs(u + 0.01) < 0.19) & (v > 0.12) & (v < 0.42)
    dark = np.where(neck, 0.42 + 0.2 * np.clip(u * 4, 0, 1), dark)
    coord = np.where(neck, XX, coord)
    # голова — эллипсоид со светом слева сверху
    hx, hy, ha, hb = -0.02, -0.16, 0.4, 0.47
    hu, hv = (u - hx) / ha, (v - hy) / hb
    r2 = hu ** 2 + hv ** 2
    head = r2 < 1.0
    nz = np.sqrt(np.clip(1.0 - r2, 0, 1))
    lum = np.clip(-0.55 * hu - 0.45 * hv + 0.7 * nz, 0, 1)
    dark = np.where(head, 0.14 + 0.62 * (1 - lum), dark)
    coord = np.where(head, np.sqrt(r2) * 120.0, coord)
    # волосы — тёмная шапка сверху и сзади
    hair = head & ((hv < -0.45 + 0.25 * hu) | (hu > 0.62))
    dark = np.where(hair, 0.72, dark)
    coord = np.where(hair, (XX + 8 * np.sin(YY / 9.0)) * 0.9, coord)
    # черты лица: брови, глаза, тень носа, рот
    for cx, cy, a, b, dk in ((-0.13, -0.27, 0.08, 0.018, 0.8), (0.12, -0.27, 0.07, 0.018, 0.8),
                             (-0.13, -0.2, 0.05, 0.022, 0.85), (0.12, -0.2, 0.045, 0.022, 0.85),
                             (0.04, -0.06, 0.03, 0.1, 0.5), (0.0, 0.08, 0.08, 0.012, 0.55)):
        f = ((u - cx) / a) ** 2 + ((v - cy) / b) ** 2 < 1.0
        dark = np.where(f & head, np.maximum(dark, dk), dark)
    med = e <= 1.0
    A_por = med * lines(coord, 3.1, dark)
    cross = med & (dark > 0.6)                    # в тенях — перекрёстная штриховка
    A_por = over(A_por, cross * lines(XX * 0.7 + YY * 0.7, 3.4, (dark - 0.55) * 1.6))

    # водяной знак справа: светлое поле и бледный двойник портрета
    wx, wy = 1160, 290
    we = ellipse_field(wx, wy, 112, 140)
    wm = we < 1.0
    A_bg *= ~wm
    ghost = np.clip(1.0 - np.sqrt(((XX - wx) / 60) ** 2 + ((YY - wy + 30) / 78) ** 2), 0, 1) * 0.12
    A_wm = wm * ghost

    # печати: слева чёрная, справа зелёная — зубчатые круги с узором
    def seal(cx, cy, r, teeth):
        rr = np.sqrt((XX - cx) ** 2 + (YY - cy) ** 2)
        aa = np.arctan2(YY - cy, XX - cx)
        edge_r = r * (1.0 + 0.045 * np.sign(np.sin(aa * teeth)))
        A = (rr < edge_r) & (rr > r * 0.86)
        A = A * 1.0
        A = over(A, ((rr < r * 0.8) & (rr > r * 0.74)) * 1.0)
        A = over(A, (rr < r * 0.72) * lines(aa * r * 1.2, 3.0, 0.42))
        A = over(A, (rr < r * 0.36) * 0.9)
        return A
    A_black = seal(355, 352, 70, 48)
    A_green = seal(965, 430, 62, 40)

    # крупные цифры и надписи гравюрой
    A_txt = np.zeros((H, W), np.float32)
    A_txt = over(A_txt, engraved(text_mask("100", ImageFont.truetype(SERIF, 250), (1268, 612), "mb"),
                                 spacing=3.4, dark=0.7))
    for xy, anc in (((96, 84), "lm"), ((W - 96, 84), "rm"), ((96, H - 84), "lm")):
        A_txt = over(A_txt, engraved(text_mask("100", ImageFont.truetype(SERIF, 86), xy, anc), 3.0, 45, 0.6))
    A_txt = over(A_txt, text_mask("FOR MOTION PICTURE USE ONLY", ImageFont.truetype(SERIF, 38), (W // 2 + 40, 92), "mm"))
    A_txt = over(A_txt, text_mask("ONE HUNDRED DOLLARS", ImageFont.truetype(SERIF, 42), (640, 572), "mm"))
    A_txt = over(A_txt, text_mask("THIS NOTE IS A PROP", ImageFont.truetype(SERIF_R, 22), (355, 448), "mm"))
    A_txt = over(A_txt, text_mask("NOT LEGAL TENDER", ImageFont.truetype(SERIF_R, 22), (965, 520), "mm"))
    A_ser = text_mask("PR 20120329 P", ImageFont.truetype(MONO, 32), (118, 196), "lm")
    A_ser = over(A_ser, text_mask("PR 20120329 P", ImageFont.truetype(MONO, 30), (1492, 196), "rm"))

    out_rgb = paper
    for A, col in ((A_bg, ink2), (A_wm, ink2), (A_b, ink), (A_ring, ink), (A_por, ink),
                   (A_txt, ink), (A_black, black), (A_green, green), (A_ser, green)):
        out_rgb = out_rgb * (1.0 - A[..., None]) + col * A[..., None]
    im = Image.fromarray(np.clip(out_rgb, 0, 255).astype(np.uint8))
    im = im.filter(ImageFilter.GaussianBlur(0.45))
    im.save(out, quality=92)


def band(out):
    """Банковская лента на 10 000 $: горчичная, «$10000», штамп банка."""
    w, h = 640, 320
    rng = np.random.default_rng(7)
    base = np.empty((h, w, 3), np.float32)
    base[:] = (198, 150, 58)
    base += rng.normal(0, 4.0, (h, w, 1)).astype(np.float32)
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    for y in (26, 34, h - 34, h - 26):
        d.line([0, y, w, y], fill=(90, 62, 22), width=2)
    d.text((w // 2, h // 2 - 8), "$10000", font=ImageFont.truetype(SANS, 120), fill=(28, 22, 16), anchor="mm")
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.ellipse([400, 190, 610, 290], outline=(92, 40, 120, 170), width=5)
    sd.text((505, 240), "МЕГАПОЛИС", font=ImageFont.truetype(SANS, 26), fill=(92, 40, 120, 170), anchor="mm")
    st = st.rotate(-8, resample=Image.BICUBIC, center=(505, 240))
    im = Image.alpha_composite(im.convert("RGBA"), st).convert("RGB").filter(ImageFilter.GaussianBlur(0.5))
    im.save(out, quality=92)


if __name__ == "__main__":
    bill(sys.argv[1])
    if len(sys.argv) > 2:
        band(sys.argv[2])
