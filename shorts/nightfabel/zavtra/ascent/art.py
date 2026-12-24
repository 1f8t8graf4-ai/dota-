"""Artwork in local surface coordinates, all type uses the project's OFL fonts."""

from pathlib import Path
import math
import random
from functools import lru_cache

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONTS = Path(__file__).resolve().parents[4] / "tools" / "tt_demo_fonts"


@lru_cache(maxsize=70)
def font(size, face="Montserrat", weight=600):
    f = ImageFont.truetype(str(FONTS / (face + "[wght].ttf")), size)
    f.set_variation_by_axes([weight])
    return f


def type_at(
    d, pos, text, size, color, weight=600, face="Montserrat", track=0, anchor="m"
):
    f = font(size, face, weight)
    if not track:
        d.text(pos, text, font=f, fill=color, anchor=anchor + "m")
        return
    lengths = [d.textlength(c, font=f) + track for c in text]
    x = pos[0] - (sum(lengths) - track) * {"l": 0, "r": 1, "m": 0.5}[anchor]
    for ch, adv in zip(text, lengths):
        d.text((x, pos[1]), ch, font=f, fill=color, anchor="lm")
        x += adv


def mark(d, x, y, w, ink, sw=3):
    for i in range(-3, 4):
        dx = x + w * i / 8
        h = w * (0.62 - abs(i) * 0.12)
        d.polygon(
            [
                (dx - w * 0.045, y),
                (dx - w * 0.045, y - h * 0.86),
                (dx + w * 0.045, y - h),
                (dx + w * 0.045, y),
            ],
            ink,
        )


def label(i):
    im = Image.new("RGBA", (2048, 1024))
    d = ImageDraw.Draw(im)
    gold = "#ffcd7b"
    white = "#effbff"
    if i == 0:
        type_at(d, (1024, 209), "ТЕБЕ", 109, white, 650, track=35)
        type_at(d, (774, 542), "29", 528, gold, 710, "Unbounded", -24)
        type_at(d, (1490, 615), "ЛЕТ", 159, white, 800, "Unbounded")
        for s in (-1, 1):
            d.line((1024 + s * 290, 202, 1024 + s * 550, 202), gold, 5)
    elif i == 1:
        type_at(d, (1024, 215), "ТВОЙ ДОХОД", 84, white, 650, track=20)
        type_at(d, (1024, 503), "500 000 €", 260, gold, 720, "Unbounded", -10)
        type_at(d, (1024, 788), "В ГОД", 97, white, 680, track=19)
        for s in (-1, 1):
            d.line((1024 + s * 288, 785, 1024 + s * 623, 785), gold, 5)
    else:
        mark(d, 1024, 363, 291, gold)
        type_at(d, (1024, 538), "МЕГАПОЛИС", 132, white, 720, "Unbounded", 17)
        type_at(d, (1024, 725), "Б А Н К", 83, gold, 600, track=19)
    return im


def stationery(which):
    W, H = 1400, 1880
    im = Image.new(
        "RGB", (W, H), "#e2e2da" if which in ("paper", "inner") else "#153235"
    )
    d = ImageDraw.Draw(im)
    gold = "#eac78b"
    if which == "cover":
        for j, t in [(41, 5), (54, 2), (69, 1)]:
            d.rounded_rectangle((j, j, W - j, H - j), radius=10, outline=gold, width=t)
        for x, s in [(58, 1), (W - 58, -1)]:
            for y, q in [(58, 1), (H - 58, -1)]:
                d.line(
                    [
                        (x, y + 74 * q),
                        (x + 40 * s, y + 74 * q),
                        (x + 40 * s, y + 40 * q),
                        (x + 74 * s, y + 40 * q),
                        (x + 74 * s, y),
                    ],
                    gold,
                    4,
                )
        mark(d, 700, 221, 111, gold)
        type_at(d, (700, 287), "БАНК  МЕГАПОЛИС", 38, gold, 600, track=9)
        # Embossed fan of roof lines. Motif repeats on the loan and on the pen.
        for j in range(10):
            x = 331 - j * 27
            y = 571 + j * 20
            d.line([(700 - x, 788), (700, y), (700 + x, 788)], gold, 5)
        type_at(d, (700, 959), "РАЙ", 176, "#ffdea2", 680, "Unbounded", 9)
        type_at(d, (700, 1133), "МИЛЛИОНЕРОВ", 95, "#ffdea2", 630, "Unbounded", 1)
        d.line((500, 1281, 900, 1281), gold, 3)
        type_at(d, (700, 1579), "КРЕДИТНОЕ ДЕЛО", 45, gold, 580, track=11)
        type_at(d, (700, 1680), "МОСКВА   /   2012", 31, gold, 590, track=6)
    if which == "inner":
        d.rectangle((19, 19, W - 19, H - 19), outline="#a6aaa6", width=3)
        for x in range(50, 1399, 40):
            d.line((x, 30, x, H - 32), "#ccccbf", 1)
        for y in range(50, H, 40):
            d.line((30, y, W - 30, y), "#bebfb7", 1)
        d.polygon(
            [(170, 460), (796, 223), (1346, 527), (1353, 1355), (320, 1422)],
            fill="#9ebba9",
            outline="#537b7e",
            width=5,
        )
        d.polygon(
            [
                (360, 505),
                (717, 361),
                (846, 536),
                (676, 840),
                (1175, 1232),
                (696, 1195),
                (461, 746),
            ],
            fill="#6893a1",
        )
    if which == "paper":
        navy = "#102939"
        grey = "#545d63"
        red = "#942f31"
        d.line((107, 216, 1293, 216), navy, 4)
        mark(d, 162, 165, 124, navy)
        type_at(d, (255, 139), "МЕГАПОЛИС", 40, navy, 760, "Unbounded", 3, "l")
        type_at(d, (1290, 139), "МОСКВА   /   2012", 37, navy, 610, track=4, anchor="r")
        type_at(d, (700, 347), "КРЕДИТНЫЙ ДОГОВОР", 72, navy, 710, "Unbounded")
        type_at(d, (700, 463), "«Рай миллионеров»", 56, grey, 520)
        d.rectangle((110, 590, 1290, 994), fill="#cbd3cf")
        d.rectangle((110, 590, 125, 994), fill=red)
        type_at(d, (700, 692), "СУММА КРЕДИТА", 43, navy, 660, track=7)
        type_at(d, (700, 852), "24 000 000 €", 131, navy, 680, "Unbounded", -4)
        type_at(d, (114, 1120), "Предмет залога", 46, grey, 560, anchor="l")
        type_at(d, (1280, 1120), "Земельный участок", 47, navy, 720, anchor="r")
        for j in [1208, 1319]:
            d.line((110, j, 1290, j), grey, 2)
        type_at(d, (110, 1435), "ОТ БАНКА", 35, grey, 600, track=4, anchor="l")
        type_at(d, (110, 1515), "Банк «Мегаполис»", 51, navy, 620, anchor="l")
        d.line((110, 1687, 836, 1687), navy, 4)
        type_at(d, (473, 1746), "ПОДПИСЬ", 33, grey, 620, track=4)
        d.polygon([(81, 1665), (110, 1678), (81, 1695)], red)
    return im


def city():
    """Back-lit skyline on the far plane. Distance haze, asymmetric shore and light trails."""
    rng = random.Random(26)
    W, H = 3840, 2304
    a = np.zeros((H, W, 3), np.float32)
    Y, X = np.ogrid[:H, :W]
    for j, c in enumerate(
        [
            [7, 20, 56, 120, 223, 248, 53, 23, 10],
            [14, 42, 82, 125, 157, 179, 73, 43, 20],
            [36, 74, 124, 164, 162, 155, 100, 66, 34],
        ]
    ):
        a[:, :, j] = np.interp(
            np.arange(H), [0, 350, 658, 890, 1140, 1260, 1400, 1650, 2303], c
        )[:, None]
    a += np.exp(-(((X - 2320) / 680) ** 2 + ((Y - 1150) / 340) ** 2))[:, :, None] * [
        65,
        35,
        7,
    ]
    n = np.random.default_rng(42).standard_normal((370, 40)).astype("f")
    a += (
        cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC)[:, :, None]
        * np.exp(-(((Y - 980) / 350) ** 2))[:, :, None]
        * 4.3
    )
    im = Image.fromarray(np.uint8(a.clip(0, 255)))
    d = ImageDraw.Draw(im)

    def block(x, y, w, b, color, p, light=0.28):
        side = int(w * 0.23)
        d.rectangle((x, y, x + w, b), color)
        d.rectangle((x + w - side, y, x + w, b), tuple(int(k * 0.78) for k in color))
        d.line(
            (x, y, x + w, y),
            tuple(min(252, int(k * 1.35)) for k in color),
            max(1, p // 4),
        )
        for yy in range(y + 5, b - p, p):
            if rng.random() < 0.17:
                continue
            for xx in range(x + 2, x + w - p, p):
                if rng.random() < light:
                    c = rng.choice(
                        ["#f8b25b", "#ffe3ad", "#fca55b", "#99bedf", "#5e7188"]
                    )
                    d.rectangle((xx, yy, xx + max(1, p // 2), yy + max(1, p // 2)), c)

    for k, color in enumerate(
        [(146, 129, 150), (101, 108, 136), (67, 82, 112), (39, 55, 83)]
    ):
        for j in range(140):
            x = rng.randint(0, W)
            wid = rng.randint(35, 128)
            y = rng.randint(1150 + k * 50, 1300 + k * 42)
            block(x, y, wid, 1470, color, 5 + 2 * k, 0.22 + k * 0.04)
            if j % 4 == 0:
                d.line((x + 10, y - 20, x + 10, y), color, 2)
                d.ellipse((x + 8, y - 22, x + 12, y - 18), "#ffa472")

    def highrise(x, y, h):
        # A stepped 1950s Moscow silhouette. Facade relief, cornices and crown.
        def tower(cx, sy, w, hh):
            x1 = round(cx - w / 2)
            block(x1, sy, w, sy + hh, (66, 69, 87), 9, 0.4)
            for i in range(0, w, 17):
                d.line((x1 + i, sy, x1 + i, sy + hh), "#b5846c", 3)
            for off in [0, 6, hh // 2]:
                d.line((x1 - 3, sy + off, x1 + w + 3, sy + off), "#ffb56f", 3)

        for s in (-1, 1):
            tower(x + s * 179, y + 388, 176, 236)
            tower(x + s * 130, y + 325, 78, 300)
            tower(x + s * 129, y + 291, 42, 65)
            d.polygon(
                [
                    (x + s * 129 - 15, y + 290),
                    (x + s * 129, y + 232),
                    (x + s * 129 + 15, y + 290),
                ],
                "#e4ae78",
            )
        for j, (w, l) in enumerate(
            [(168, 278), (135, 221), (95, 180), (66, 141), (38, 107)]
        ):
            tower(x, y + l, w, 342 if j == 0 else 61)
        d.polygon([(x - 12, y + 106), (x, y), (x + 13, y + 106)], "#ffd192")
        d.ellipse((x - 5, y - 3, x + 5, y + 7), "#fff8df")

    highrise(2264, 774, 615)
    for x in range(60, 3800, 86):
        block(
            x,
            rng.randint(1358, 1420),
            rng.randint(86, 116),
            1510,
            (35, 49, 71),
            12,
            0.45,
        )
    d.rectangle((0, 1498, W, 1511), "#192c43")
    for j in range(450):
        x = rng.randint(0, W)
        d.line(
            (x, 1505, x + rng.randint(1, 12), 1505),
            rng.choice(["#f07e49", "#ffdda3", "#639dc6"]),
            2,
        )
    a = np.array(im)
    river = cv2.GaussianBlur(a[1061:1511][::-1].copy(), (9, 65), 0)
    for y in range(450):
        a[1511 + y] = np.uint8(river[y] * 0.59 + [3, 8, 16])
    im = Image.fromarray(a)
    d = ImageDraw.Draw(im)
    for x in range(13, 3840, 52):
        d.ellipse((x - 3, 1493, x + 3, 1499), "#ffda98")
        for i in range(34):
            y = int(155 * rng.random() ** 2)
            u = x + rng.randint(-6, 6)
            d.line(
                (u, 1511 + y, u + rng.randint(3, 14), 1511 + y),
                rng.choice(["#bf8168", "#996959", "#f1b579", "#524e57"]),
                2,
            )
    for i in range(56):
        x = rng.randint(-150, 3840)
        block(
            x,
            rng.randint(1600, 2000),
            rng.randint(100, 270),
            2304,
            (22, 35, 60),
            22,
            0.29,
        )
    a = np.array(im)
    bright = np.maximum(0, a.astype("f") - 135)
    return Image.fromarray(
        np.uint8(np.clip(a + cv2.GaussianBlur(bright, (0, 0), 6) * 1.15, 0, 255))
    )


def target():
    im = Image.new("RGBA", (1536, 370))
    d = ImageDraw.Draw(im)
    fg = "#fff8e9"
    gold = "#ffcf82"
    type_at(d, (768, 80), "ТВОЯ ЦЕЛЬ", 73, gold, 710, "Montserrat", 18)
    type_at(d, (768, 233), "КРЕСЛО ШЕФА", 135, fg, 790, "Montserrat", 2)
    for x, s in [(119, 1), (1417, -1)]:
        d.line((x + s * 50, 175, x, 175, x, 290, x + s * 50, 290), gold, 10)
    return im
