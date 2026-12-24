from design import *
from backdrop import bar_top, screen
from portraits import man
import design as D


@memo(None)
def mirror():
    bg()
    rect(0, 0, 540, 960, gr(0, 0, 0, 638, "131931", "23546a", "142231", "091522"))
    rng = random.Random(301)
    for x in range(-10, 611, 103):
        rect(x, 0, 4, 511, "c0804a")
        rect(x + 7, 0, 8, 521, "121822")
    for n in range(4):
        y = 193 + n * 106
        for j in range(16):
            x = 35 * j + rng.randrange(-4, 5)
            h = rng.uniform(29, 55)
            col = rng.choice(["812430", "815021", "1c352e", "325053", "6e4935", "293638"])
            rect(x - 12, y - h, 24, h, gr(x - 15, 0, x + 14, 0, "19121b", col, "160e14"), 5)
            rect(x - 4, y - h - 23, 8, 25, col, 2)
            rect(x - 5, y - h - 23, 10, 7, "e49453", 1)
            rect(x - 10, y - h * 0.8, 20, h * 0.43, "8bb9935d", 1)
            rect(x - 9, y - h, 2, h - 7, "87ffc99a")
        rect(-10, y, 620, 16, "361f1c")
        rect(-10, y + 3, 620, 3, "ffbd71")
        glow(262, y, 461, "ffa13d", 0.27, 46)
    for x, y in [(86, 196), (432, 126), (479, 217), (35, 99)]:
        ln("151e2f", 3, (x, 0), (x, y))
        el(x, y, 24, 39, "ffc87b")
        for k in range(-4, 5):
            ln("9e6027", 1, (x + 5 * k, y - 23), (x + 5 * k, y + 23))
        glow(x, y, 125, "ffc36b", 0.58)
    for j in range(88):
        x = rng.uniform(0, 530)
        y = rng.uniform(121, 430)
        r = rng.uniform(2, 7)
        el(x, y, r, r, rng.choice(["61fbe69c", "50ffa546", "5675bdf9"]))
    return cv2.GaussianBlur(out(), (0, 0), 6.2)


def dram(x, y):
    tr(x, y)
    el(10, 8, 61, 14, "9205040b")
    rect(
        -31, -83, 62, 82, gr(-31, -53, 31, -53, "97747776", "185c3530", "6682584c", "62dfb88a"), 6
    )
    rect(-29, -46, 58, 39, gr(-29, -50, 30, -21, "a63b12", "f6b345", "6d230e"), 3)
    el(0, -46, 29, 6, "e49837")
    rect(-21, -53, 22, 25, "72ffe4af", 5)
    el(0, -83, 31, 7, "baf7ddba", 1.8)
    el(0, -4, 30, 6, "bcdbbfa6", 2.2)
    ln("d1ffffff", 2, (-27, -82), (-26, -6))
    pop()


def tavern(i):
    deal = i >= 1110
    t = E(i, 1110, 1170) if deal else E(i, 825, 902)
    im = mirror()
    M = cv2.getRotationMatrix2D((520, 708), -1.6 + t, 1.15 + 0.09 * t)
    M[0, 2] += 68 - 129 * t
    bg(cv2.warpAffine(im, M, (W, H)))
    tr(270, 455, 1 + 0.12 * t if deal else 0.96 + 0.196 * t)
    tr(-270 + 24 - (22 if deal else 55) * t, -455 - 43 * t if deal else -455 + 16 * t)
    rect(-120, 337, 813, 324, gr(0, 341, 0, 500, "8f542e", "582a24", "2d1925"), 35)
    for j in range(16):
        rect(
            -94 + j * 49,
            345,
            48,
            285,
            gr(-94 + j * 49, 351, -46 + j * 49, 357, "271728", "673031", "211622"),
            21,
        )
    # The reference has a very close light crop, long jaw and an open collar.
    smile = E(i, 865, 894) if not deal else 0.54 * (1 - t)
    man(
        i,
        "host",
        272 if deal else 333,
        292 if deal else 346,
        0.758 if deal else 0.777,
        2 - 8 * smile,
        smile,
        0.7 - t,
    )
    y = 510 if deal else 555
    rect(-180, y, 941, 617, gr(0, y, 0, 875, "7b4734", "482623", "140e1b"))
    for j in range(72):
        h = y + j * 4.6
        ln("22f5bc80", 0.91, (-190, h), (115, h - 4, 355, h + 6, 740, h - 4))
    ln("ffa572", 2, (-113, y), (727, y))
    dram(473 if deal else 194, y + 76)
    if deal:
        tr(285, 621, 1.02, -4, 0.71)
        D.c.concat(sk.Matrix.MakeAll(1, 0, 0, 0, 1, 0, 0, -0.00089, 1))
        rect(-157, -131, 331, 281, "9616151e")
        rect(-163, -140, 332, 281, gr(0, -130, 0, 144, "e7dac2", "fdeed0"))
        txt("VOODOO     /     СМЕТА", 0, -94, 20, ink)
        ln("936444", 1, (-141, -63), (144, -63))
        txt("ВЗНОС ПАРТНЁРА", 0, -26, 20, ink)
        txt("−600 000 $", 0, 42, 45, "7f2322", 295)
        u = E(i, 1144, 1159)
        if u:
            ln("d22b2e", 6, (-133, 66), (-133 + 268 * u, 66 - 51 * u))
        pop()
    else:
        tr(391, 621, 0.69, -7, 0.41)
        rect(-110, -130, 220, 267, "141d27", 6)
        rect(-104, -122, 209, 249, "bc9057", 4, 2)
        txt("П Р О Е К Т", 0, -44, 16, gold)
        txt("VOODOO", 0, 12, 34, white)
        pop()
    pop()
    pop()
    path(
        gr(0, 534, 153, 641, "101524", "243047", "090f1f"),
        (-7, 384),
        (126, 405, 132, 664, 143, 713),
        (174, 1023),
        (-7, 1023),
    )
    glow(41, 234, 189, "84cae5", 0.29)
    glow(497, 340, 136, "ffb578", 0.28)


def ledger(i, end=False):
    bar_top(i)
    t = E(i, 1424, 1487) if end else E(i, 1170, 1234)
    tr(
        233 + 64 * t if end else 264 - 33 * t,
        442 - 34 * t,
        1 + 0.19 * t if end else 0.88 + 0.041 * t,
        5 - 9 * t,
        0.947 + 0.143 * t,
    )
    rect(-226, -246, 430, 597, "91090611", 5)
    rect(
        -240, -258, 430, 593, gr(-240, -128, 154, 255, "c8b494", "f7eacf", "ffefcf", "dfc9aa"), 3
    )
    txt("VOODOO", -209, -213, 32, ink, 248, 0)
    txt("СМЕТА    /    02", 153, -213, 15, ink, 121, 1)
    ln("8a7c5e", 2, (-210, -176), (158, -176))
    txt("ВЗНОСЫ", -209, -133, 19, "624735", 210, 0)
    for j in range(2):
        y = -70 + j * 94
        txt(["Макс", "Вадим"][j], -208, y, 23, ink, 93, 0)
        if j == 0 or end:
            if j:
                fade(E(i, 1426, 1436))
            txt("300 000 $", 143, y, 36, ink, 221, 1)
            if j:
                pop()
        ln("998969", 1.2, (-207, y + 40), (152, y + 40))
    if end:
        fade(E(i, 1442, 1452))
        txt("ВСЕГО", -205, 113, 16, "7b2822", 130, 0)
        txt("600 000 $", -24, 186, 59, "862324", 369)
        pop()
    else:
        txt("ПРОЕКТ    /    МОСКВА", -208, 261, 14, "926043", 200, 0)
    pop()
    if not end:
        a = E(i, 1213, 1220)
        tr(556 - 124 * t, 521 - 53 * t, 0.823 + 0.052 * t, 11 - 7 * t)
        rect(-86, -162, 197, 362, "800d0b19", 29)
        rect(-94, -173, 188, 353, "a6aeb2", 24)
        rect(-91, -170, 182, 345, "080d14", 23)
        rect(-82, -139, 164, 276, gr(0, -137, 0, 141, "2f4d61", "0a1525"), 6)
        rect(-21, -159, 42, 5, "494950", 4)
        txt("ВАДИМ", 0, -78, 25, white)
        txt("вызов…" if a else "мобильный", 0, -42, 16, ice)
        for q in range(3):
            r = ((i + q * 7) % 21) / 21
            if a:
                el(0, 74, 34 + 46 * r, 34 + 46 * r, tint(ice, 0.77 * (1 - r)), 1.6)
        el(0, 74, 34, 34, "ba4239" if a else "32996c")
        ln(white, 7, (-13, 63), (-9, 79, 12, 86))
        ln(white, 10, (-13, 63), (-10, 66))
        ln(white, 10, (10, 83), (13, 85))
        pop()


def balance(i):
    t = E(i, 1375, 1424)
    bar_top(i)
    rect(4, 100, 515, 729, gr(0, 103, 452, 782, "273340", "0b121e"), 9)
    rect(12, 107, 497, 712, "b08e5a", 6, 2)
    tr(264, 441 - 84 * t, 1.06 + 0.14 * t, -7 + 10 * t)
    rect(-175, -249, 379, 551, "85060910")
    rect(-186, -257, 378, 538, gr(-99, -225, 122, 210, "c5b395", "fff5dd", "ebd7af"))
    txt("МЕГАПОЛИС    /    МОСКВА", -156, -214, 13, ink, 310, 0)
    ln("946645", 1, (-157, -187), (158, -187))
    txt("ВЫПИСКА ПО СЧЁТУ", 0, -133, 26, ink, 335)
    txt("ВАДИМ    /    ••••   3820", 0, -86, 17, "783429")
    for j, (date, row) in enumerate(
        [("01.03", "Зачисление"), ("14.04", "Перевод"), ("19.05", "Пополнение")]
    ):
        y = -26 + 32 * j
        txt(date, -153, y, 12, ink, 90, 0)
        txt(row, 155, y, 14, ink, 190, 1)
        ln("ae9462", 1, (-153, y + 15), (155, y + 15))
    txt("ОСТАТОК НА СЧЁТЕ", 0, 113, 19, ink)
    txt("300 000 $", 0, 174, 52, "a43127", 330)
    ln("c78952", 3, (-142, 211), (-142 + 284 * E(i, 1380, 1397), 211))
    pop()
    glow(0, 127, 310, "ffbc68", 0.36)
    tr(466, 668, 1, 14)
    rect(-10, -189, 21, 366, gr(-10, 0, 10, 0, "090b11", "525a63", "090d13"), 9)
    rect(-10, -121, 21, 7, "d3ae7c")
    pop()


def phone(i):
    if i < 1170:
        tavern(i)
    elif i < 1245:
        ledger(i)
    elif i < 1375:
        n = int(np.interp(i, [1245, 1262, 1299, 1314, 1374], [0, 3, 33, 45, 103]))
        im = cv2.imread(str(cache / f"v{3000+n}.jpg"))
        z = 1 + 0.09 * E(i, 1245, 1305) if i < 1305 else 1.36 + 0.157 * E(i, 1305, 1375)
        M = cv2.getRotationMatrix2D((594, 725), 0, z)
        M[1, 2] += 71 * (z - 1)
        bg(cv2.warpAffine(im, M, (W, H)))
    elif i < 1424:
        balance(i)
    else:
        ledger(i, True)
