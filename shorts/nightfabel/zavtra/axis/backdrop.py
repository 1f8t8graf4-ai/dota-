from design import *

import design as D


@memo(None)
def screen():
    # One physical artwork, also printed as the contract's frontispiece.
    pic = Image.new("RGB", (1024, 576), "#161823")
    d = ImageDraw.Draw(pic)
    for j in range(576):
        d.line((0, j, 1024, j), tuple(map(int, mix([16, 29, 44], [121, 75, 47], j / 576))))
    d.ellipse((477, 44, 898, 465), "#ed8c46")
    for j in range(35):
        y = 99 + 11 * j
        d.line((192 + int(31 * sin(j)), y, 834 - 10 * j, y), fill="#d8a456", width=1)
    for j in range(3):
        curve = [
            (x, round(319 + 48 * j + 68 * sin(0.006 * x + j * 1.72) + 31 * cos(0.009 * x)))
            for x in range(1025)
        ]
        d.polygon(curve + [(1024, 576), (0, 576)], ["#875333", "#342e33", "#0b1b2b"][j])
        d.line(curve, fill="#ffcb73", width=5)
        for k in range(4):
            d.line([(x, y + 8 + k * 7) for x, y in curve], fill="#cc864a", width=1)
    for j in range(19):
        x = 30 + j * 22
        y = 340 + 48 * sin(j * 0.8)
        h = 60 + 85 * cos(j) ** 2
        for k in range(8):
            w = 6 + k * 2
            top = y - h + k * 11
            d.polygon([(x, top), (x - w, top + 29), (x + w, top + 29)], fill="#102232")
    for j in [5, 17]:
        d.rectangle((j, j, 1023 - j, 575 - j), outline="#e1b06c", width=4)
    d.text((512, 503), "V  O  O  D  O  O", font=font(43), fill="#ffe0a2", anchor="mm")
    return pic


@memo(None)
def art():
    o = Model()
    o.box((0, 0, -0.12), (6.97, 4.04, 0.22), "b47642", 0.06, 1)
    o.panel((0, 0, 0.002), 6.8, 3.825, texture(screen()), m=5.1)
    return o


def bar_top(i):
    bg()
    rect(0, 0, 540, 960, gr(-61, 163, 480, 651, "613331", "2a1424", "140f1d", "3d2127"))
    for j in range(165):
        y = 6 * j
        ln("28b3876d", 0.54, (0, y), (136, y - 11, 364, y + 11, 562, y - 26))
    glow(25, 267, 400, "ff9c59", 0.51)
    for j in range(7):
        x = j * 98 + 32
        glow(x, 46, 99, "fb8b47", 0.19)
    tr(488, 176, 1.3, -17, 0.95)
    el(0, 12, 74, 79, "81100c1a")
    for j, k in [(72, "9c6443"), (70, "2f1722"), (56, "c59777"), (52, "a85226"), (43, "ee9239")]:
        el(0, 0, j, j, k)
    rect(-29, -21, 28, 33, "88ffd995", 6)
    rect(6, -1, 28, 28, "a5fff2c3", 3)
    pop()
