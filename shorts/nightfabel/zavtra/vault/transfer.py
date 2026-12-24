from design import *
from legal import touch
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


def deed(i):
    bar_top(i)
    t = E(i, 1112, 1150)
    # From the frame on the back wall to its identical reproduction on paper.
    size = 1 - 0.31 * t - 0.09 * E(i, 1165, 1190)
    x = 270 - 26 * t
    y = 480 - 213 * t
    tr(x, y, size, -9 * t + 15 * E(i, 1179, 1209))
    rect(-341, -183, 701, 996, "72070814", 5)
    rect(-340, -196, 680, 975, gr(-271, -155, 288, 439, "c2ac82", "f4ecd8", "eddfbf"), 5)
    D.c.drawImageRect(
        sk.Image.fromarray(
            np.array(screen().convert("RGBA")), colorType=sk.ColorType.kRGBA_8888_ColorType
        ),
        sk.Rect.MakeXYWH(-300, -168.75, 600, 337.5),
        sk.SamplingOptions(sk.FilterMode.kLinear),
    )
    txt("ДОГОВОР О ПЕРЕДАЧЕ ДОЛИ", 0, 226, 38, ink, 610)
    txt(
        "МОСКВА    /    2012                                      ООО «VOODOO»",
        0,
        268,
        16,
        "775449",
    )
    ln("8f6c52", 2, (-299, 297), (299, 297))
    txt("01    /    Доля выбывшего участника", -288, 340, 23, ink, 540, 0)
    txt("02    /    Новый участник", -288, 398, 23, ink, 530, 0)
    ln("5b4841", 1, (54, 418), (291, 418))
    txt("03    /    Размер взноса", -288, 460, 23, ink, 540, 0)
    if i >= 1182:
        txt("600 000 $", 152, 459, 44, "813629", 287)
    txt("Подписи сторон", -290, 555, 19, ink, 290, 0)
    for j in range(2):
        ln("44312a", 1, (-286 + j * 328, 636), (-42 + j * 328, 636))
    pop()
    if i < 1152:
        tr(375 + 371 * (1 - ramp(i, 1114, 1126)) + 301 * E(i, 1138, 1152), 511, 0.9, 6)
        rect(-117, -99, 242, 196, "471b24", 7)
        rect(-116, -102, 232, 189, "f0d7aa", 6)
        rect(-116, -102, 232, 43, "a63030", 6)
        txt("ДО ОТКРЫТИЯ", 0, -81, 17)
        txt("30 ДНЕЙ", 0, 1, 39, ink)
        ln("a34631", 3, (-78, 44), (79, 44))
        pop()
    if 1134 <= i < 1187:
        u = ramp(i, 1134, 1146)
        out = E(i, 1171, 1186)
        tr(261 - 498 * (1 - u) + 684 * out, 514 - 81 * out, 1, -7 + 17 * out)
        rect(-207, -88, 421, 185, "75180810", 4)
        rect(-212, -97, 424, 181, "e3d8b7", 4)
        rect(-204, -89, 408, 165, "775044", 3, 1)
        txt("РАСХОДНЫЙ ОРДЕР    /    VOODOO", 0, -62, 15, ink)
        txt("−600 000 $", -12, -11, 48, "942f2e", 308)
        txt("ВОЗВРАТ ДОЛИ ПАРТНЁРУ", 0, 42, 16, ink)
        touch(136 + 376 * (1 - E(i, 1160, 1172)), 24, 0.88, -4)
        pop()
    if 1185 <= i < 1229:
        touch(211 + 347 * (1 - ramp(i, 1185, 1195)), 208 - 210 * E(i, 1204, 1229), 1.08, -68)
    if i >= 1220:
        u = ramp(i, 1220, 1239)
        tr(249 - 559 * (1 - u), 470, 1, -4)
        rect(-201, -124, 415, 238, "7d130a11", 7)
        rect(-211, -134, 422, 238, "d7d2ab", 7)
        rect(-200, -124, 400, 216, "465043", 3, 2)
        for j in range(24):
            el(133, 0, 35 + 1.9 * j, 54 + 1.3 * j, "4f455947", 0.6)
        txt("БАНК   /   ПЛАТЁЖНОЕ ПОРУЧЕНИЕ", -178, -91, 14, ink, 350, 0)
        txt("300 000 $", -175, -25, 48, "1a372f", 352, 0)
        txt("МАКС     /     ВЗНОС В VOODOO", -175, 26, 14, ink, 320, 0)
        ln("726442", 1, (-176, 49), (177, 49))
        tr(88, 76, 0.43, -6)
        rect(-178, -31, 356, 62, "1b6041", 4, 4)
        txt("ИСПОЛНЕНО", 0, 0, 39, "1b6041")
        pop()
        pop()
        if i >= 1240:
            tr(303, 631 + 377 * (1 - ramp(i, 1240, 1255)), 1, 4)
            rect(-212, -61, 414, 117, "fff1d2", 6)
            txt("ОСТАЛОСЬ ВНЕСТИ", 0, -35, 14, "813629")
            txt("300 000 $", 0, 6, 36, "9a2925")
            pop()
