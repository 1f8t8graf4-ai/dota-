"""Hand inked Misha, the back bar and the printed budget. Units are half pixels."""

from design import *
import design as D
from cast import wash, ear, lid
from clubart import print_image


def portrait(i, bow, deal, grin=0):
    tired = E(i, 877, 894) if not deal else 0.7
    blink = max(hit(i, 846, 2.1), hit(i, 892, 3.8), hit(i, 1143, 2.6))
    gaze = (
        -0.66 + 0.85 * E(i, 850, 860) - 0.68 * E(i, 882, 890)
        if not deal
        else -0.35 + 0.6 * E(i, 1142, 1151)
    )
    turn = 6 * gaze
    for s in (-1, 1):
        ear(57 * s, 4, s, "ffdeac" if s > 0 else "9ee3ed")
    shape = (
        (-59, 1),
        (-65, -64, -45, -100, -5, -101),
        (43, -104, 66, -68, 59, 2),
        (57, 24, 52, 47, 45, 54),
        (27, 73, 18, 80, 11, 81),
        (-11, 81),
        (-23, 79, -34, 66, -46, 54),
        (-54, 42, -58, 18, -59, 1),
    )
    path(gr(-61, 5, 62, -4, "83b4c6", "b77968", "e7a97e", "f4c593", "dc9165"), *shape)
    ln("432334", 1.25, *shape)
    ln("a2ebff", 2, (-59, -1), (-64, -60, -46, -94, -16, -99))
    ln("ffe0a2", 2, (21, -97), (52, -85, 63, -52, 59, -9))
    wash(12, -56, 46, 43, "ffe4af", 0.59)
    wash(30, -68, 23, 13, "fff3d4", 0.43)
    wash(-30, 18, 26, 17, "d57658", 0.55)
    wash(29, 15, 22, 18, "ffe0a6", 0.47)
    wash(0, 68, 31, 11, "6e393a", 0.28)
    # Close cropped temples and the planes of the jaw
    for s in (-1, 1):
        tr(0, 0, s, 0, 1)
        path(
            gr(48, -45, 60, 8, "00503738", "85503738"),
            (59, -40),
            (53, -29, 54, -8),
            (57, 7),
            (61, -18),
        )
        ln("6e84483b", 1.1, (50, 21), (48, 41, 38, 53))
        ln("58692829", 1, (15, 69), (27, 64, 34, 55))
        pop()
    tr(turn, 8 * bow, 1, 0, 1 - 0.085 * bow)
    for j in range(2):
        ln("6483463b", 1, (-22 + j * 6, -34 - j * 6), (1, -38 - j * 6, 25, -35 - j * 6))
    for s in (-1, 1):
        x = s * 25
        lid(
            x,
            0,
            14.4,
            "56302b",
            gaze,
            (1 - blink) * (0.87 - 0.15 * tired - 0.16 * bow),
            "476875",
            -s * (1 + 5 * tired),
            2 + 3 * (s == 1) * (1 - tired),
            True,
        )
        ln("8c914c3f", 1.2, (s * 42, -1), (s * 46, -2, s * 49, -4))
        ln("80954e41", 1.2, (s * 41, 3), (s * 45, 4, s * 47, 6))
        ln("7f8e4d3e", 1.1, (s * 15, 27), (s * 25, 33, s * 27, 45))
    ln("945340", 1.2, (-4, -9), (-4, 3, -7, 11, -8, 18))
    path(gr(-11, 0, 4, 0, "985046", "edb180"), (-5, -6), (-12, 23), (1, 29), (6, 23))
    path("ae684e", (-12, 23), (-6, 27), (7, 25), (11, 24), (3, 30), (-4, 29))
    ln("ffdead", 2, (2, 4), (2, 13, 5, 20, 2, 21))
    for s in [-1, 1]:
        ln(
            "773832",
            1.75,
            (s * 12, 20),
            (s * 16, 28, s * 10, 26),
            (s * 6, 25, s * 4, 28),
        )
    wash(1, 43, 23, 10, "88393b", 0.36)
    q = 2.5 * tired - 1.65 * grin
    right = q - 5.2 * grin
    a = 1.7 * hit(i, 865, 7) + 2.4 * hit(i, 901, 8) + hit(i, 1158, 6)
    path(
        "a75847",
        (-22, 45 + q),
        (-10, 41, -5, 40, 0, 42),
        (6, 40, 14, 42 + (right - q) * 0.43, 22, 45 + right),
        (5, 53 + a, -9, 53 + a, -22, 45 + q),
    )
    path(
        "532631",
        (-23, 46 + q),
        (-11, 43, 13, 43 + (right - q) * 0.48, 23, 46 + right),
        (8, 45 + a, -9, 46 + a, -23, 46 + q),
    )
    if grin > 0:
        ln(tint("7d3b31", grin * 0.72), 1.3, (20, 35), (24, 37, 26, 43))
    ln("f3b384", 1.6, (-8, 48 + a), (1, 50 + a, 8, 48 + a))
    ln("ab684038", 1.7, (-9, 55 + a), (-1, 53 + a, 9, 55 + a))
    wash(3, 62, 18, 6, "ffd89e", 0.52)
    pop()
    rng = random.Random(222)
    for k in range(370):
        x = rng.uniform(-50, 50)
        y = rng.uniform(21, 77)
        if y > 78 - 0.71 * max(0, abs(x) - 11) or y < 59 and abs(x - turn) < 31:
            continue
        ln("4966433c", 0.84, (x, y), (x - 0.42, y + 0.85))


def misha(i, deal, push):
    bow = (
        (0.85 * (1 - E(i, 837, 854)) + 0.76 * E(i, 878, 900))
        if not deal
        else 1 - E(i, 1138, 1159)
    )
    lean = (E(i, 836, 870) - 0.8 * E(i, 881, 913)) if not deal else 0.92
    x = 272 + 10 * lean - 8 * bow
    y = 289 + 17 * bow + 5 * lean + 2 * cos(i * 0.13)
    # Back and upper arms. The continuous pieces disappear behind the table edge.
    shirt = gr(74, 392, 455, 530, "7496ab", "dbe3dc", "fff5dd", "fff9e9", "c4bcb5")
    path(
        shirt,
        (50, 589),
        (52, 489, 48, 425, 105, 407),
        (x - 67, 372),
        (x + 67, 372),
        (439, 411),
        (487, 423, 496, 518, 494, 577),
    )
    for s in [-1, 1]:
        tr(270, 0, s, 0, 1)
        path(
            gr(119, 430, 210, 518, "6c7d90", "becbd1", "fff3db", "c5bdb9"),
            (103, 487),
            (140, 423, 164, 397, 190, 428),
            (212, 459, 228, 537, 225, 566),
            (114, 565),
        )
        ln("657788", 1.6, (129, 467), (148, 409, 175, 406, 188, 425))
        ln("78ffffff", 2, (143, 438), (157, 408, 175, 410, 189, 429))
        path("41667182", (125, 456), (143, 516), (171, 535), (128, 519))
        ln("62697782", 1.7, (139, 477), (144, 516, 180, 524))
        ln("95ffffff", 2, (146, 492), (154, 512, 177, 518))
        pop()
    tr(x, 0)
    path(
        gr(-46, 365, 45, 404, "693836", "aa5943", "dc9568"),
        (-44, 307),
        (-54, 390),
        (9, 471),
        (57, 379),
        (41, 312),
    )
    path("713a33", (-42, 346), (0, 393), (44, 355), (11, 404), (-32, 395))
    ln("899aa2", 1.3, (5, 468), (9, 522, 5, 562))
    ln("ffffff", 2, (21, 464), (20, 505, 21, 537))
    for h in (480, 521):
        el(14, h + 2, 4, 4, "a89e91")
        el(14, h, 4, 4, "fff8e4")
        el(14, h, 1, 1, "536371")
    for s in (-1, 1):
        tr(0, 0, s, 0, 1)
        path("59657380", (50, 369), (93, 385), (78, 456), (34, 424), (5 * s, 470))
        path(
            gr(36, 380, 73, 441, "b7bbb9", "fff8ea", "ece8df"),
            (46, 345),
            (74, 363),
            (91, 389),
            (74, 446),
            (32, 416),
            (6 * s, 469),
            (20, 413),
            (49, 380),
        )
        ln("ffffec", 2, (91, 389), (74, 446), (32, 416))
        ln("737a81", 1.1, (73, 443), (58, 418, 34, 416))
        pop()
    pop()
    tr(x, y, 1.27 + 0.11 * lean, -2 + 3 * bow)
    portrait(i, bow, deal)
    pop()


def rocks(i, x, y, push):
    tr(x, y)
    wash(6, 6, 65, 21, "090b12", 0.9)
    el(0, 3, 44, 13, "161421")
    el(0, 1, 43, 12, "ab7650", 1.4)
    el(0, -2, 32, 8, "ffdea1")
    path(
        gr(-34, 0, 36, 0, "bbbbeaf9", "313c383b", "55ddd7bd", "2a492033", "a8ffdba4"),
        (-37, -78),
        (-30, -4),
        (-26, 5, 22, 6, 31, -4),
        (37, -78),
    )
    water = 4 * hit(i, 877, 7) - 4 * hit(i, 887, 6) + 2 * hit(i, 895, 4)
    path(
        gr(-30, -25, 30, -25, "f79c28", "8c2e0d", "e98213", "792716", "ffcf54"),
        (-31, -41 - water),
        (-28, -15),
        (-11, -7, 11, -7, 28, -15),
        (31, -41 + water),
    )
    tr(0, -41, 1, water * 1.7)
    el(0, 0, 31, 7, "ffc457")
    el(0, 0, 29, 6, "c86b16")
    for j, (u, v, a) in enumerate([(-14, -4, -23), (11, -9, 26), (1, 2, -9)]):
        tr(u + 1.6 * water, v, 1, a + water)
        rect(-10, -10, 21, 20, gr(-9, -7, 6, 12, "fafffbd8", "c7ffbf60", "44833e1a"), 4)
        ln("fff9dc", 1.6, (-8, 3), (-7, -7), (6, -8))
        path("acfff6cf", (-9, -7), (7, -8), (1, -4))
        pop()
    pop()
    for j in range(-4, 5):
        u = sin(j * 0.32)
        h = -11 - 5 * u * u
        path(
            "72fdedbe" if j % 2 else "4c422331",
            (32 * u, h),
            (34 * u, -54 + 4 * cos(j)),
            (32 * u + 4, -28),
        )
        ln("acffefd4", 1, (30 * u, -2 - 3 * u * u), (32 * u + 2, h), (30 * u + 5, -6))
    el(0, -78, 37, 8, "4a92cede")
    el(0, -78, 37, 8, "ecf9e9", 1.7)
    el(0, -78, 35, 6, "89879b9e", 1)
    ln("d1eeffff", 2.2, (-37, -77), (-30, -5), (-22, 7, 23, 6, 30, -4), (37, -77))
    ln("feffec", 3, (-30, -71), (-28, -50))
    ln("edfffa", 1.4, (-26, -69), (-25, -59))
    ln("ffedbb", 2.5, (31, -75), (27, -27))
    glow(-29, -73, 21, "fff3cc", 0.43)
    pop()


def forearms(i, deal, push):
    # Right hand nudges the coaster out of the way, fingers release after it stops.
    reach = E(i, 848, 869) - E(i, 889, 910) if not deal else 0.18
    g = 147 - 73 * push
    x = g + 39 + 38 * (1 - reach)
    wash(270, 571, 271, 48, "090a15", 0.84)
    path(
        gr(48, 510, 62, 584, "628096", "d7e3e1", "8997ac"),
        (76, 466),
        (34, 485, 26, 558, 47, 569),
        (70, 578, x - 14, 577),
        (x + 3, 521),
        (123, 497),
        (98, 471, 76, 466),
    )
    for j in (0, 1):
        ln("667b8b", 1.7, (52 + j * 11, 559), (47 + j * 11, 536, 87 + j * 14, 512))
    rect(x - 52, 513, 50, 62, gr(0, 513, 0, 575, "fff8e6", "d7e2e4", "a4b1b8"), 11)
    ln("748895", 1.4, (x - 24, 517), (x - 38, 533, x - 31, 571))
    el(x - 15, 549, 5, 5, "586276")
    el(x - 15, 548, 4, 4, "eadbc6")
    skin = gr(0, 519, 0, 581, "ffd4a2", "dc946b", "914b42")
    path(
        skin,
        (x - 7, 528),
        (x + 9, 518, x + 38, 521, x + 49, 533),
        (x + 62, 547),
        (x + 59, 571),
        (x + 24, 577, x - 8, 563),
    )
    # thumb rests on the near side
    path(
        skin,
        (x + 29, 536),
        (x + 13, 536, x - 6, 544, x - 7, 555),
        (x - 12, 568, x + 3, 569, x + 9, 560),
        (x + 20, 555),
    )
    for j in range(4):
        u = x + 10 + j * 14
        v = 541 + abs(j - 1) * 3
        tr(u, v, 1, -7 + j * 3)
        path(
            gr(0, -7, 0, 31, "efaf7f", "e59868", "ab604b"),
            (0, 2),
            (4, -9, 13, -7, 16, 2),
            (17, 18),
            (18, 28, 12, 32, 6, 31),
            (0, 31, 1, 20, 0, 16),
        )
        ln("844135", 1.4, (15, 3), (18, 25, 15, 31, 9, 31))
        rect(5, 19, 8, 9, "b6ffcea3", 3)
        ln("a9634b", 1, (4, 12), (11, 11))
        pop()
    rocks(i, g, 589, push)
    path(
        gr(0, 528, 0, 559, "ffd1a0", "e79868", "bb6250"),
        (x + 28, 531),
        (x + 6, 521, x - 7, 530, x - 14, 537),
        (x - 25, 546, x - 18, 558, x - 7, 553),
        (x + 7, 545, x + 16, 545, x + 21, 547),
    )
    ln(
        "914533",
        1.35,
        (x - 18, 549),
        (x - 16, 560, x - 3, 551),
        (x + 8, 544, x + 15, 546),
    )
    path(
        "efbf96",
        (x - 15, 544),
        (x - 9, 537),
        (x - 3, 545),
        (x - 11, 551),
        (x - 15, 550),
    )
    # Left forearm and a loose fist. Leather strap sits between cuff and wrist.
    tr(540, 0, -1, 0, 1)
    path(
        gr(0, 492, 0, 580, "b4bfcb", "fff5e0", "d9d4c9", "8d8890"),
        (74, 467),
        (28, 486, 27, 546, 50, 562),
        (71, 578, 138, 579),
        (149, 513),
        (112, 495),
        (95, 471, 74, 467),
    )
    ln("868895", 2, (49, 554), (48, 532, 83, 506))
    ln("aba8a6", 1.3, (84, 561), (67, 530, 121, 511))
    rect(107, 506, 46, 70, gr(0, 506, 0, 576, "fffeec", "e8e4d8", "95969c"), 10)
    path(
        skin,
        (146, 519),
        (175, 519, 202, 509, 214, 527),
        (231, 547),
        (222, 575, 190, 579, 146, 561),
    )
    rect(144, 510, 24, 62, "301d24", 9)
    el(156, 530, 18, 20, "72503d")
    el(156, 527, 18, 19, "e7b864")
    el(156, 527, 15, 16, "17202c")
    for j in range(12):
        el(156 + 12 * cos(j * pi / 6), 527 + 13 * sin(j * pi / 6), 1, 1, gold)
    ln("fff6de", 1.3, (150, 521), (156, 527), (164, 524))
    glow(143, 515, 16, "ffcc74", 0.5)
    for j in range(4):
        tr(177 + j * 14, 540 + abs(j - 2) * 4)
        rect(0, -5, 17, 34, gr(0, -7, 0, 30, "ffa779", "df9263", "a95b45"), 8)
        ln("8e4838", 1.2, (16, 4), (19, 29, 13, 29, 6, 29))
        rect(5, 17, 8, 9, "9effc598", 3)
        pop()
    path(
        skin,
        (186, 527),
        (211, 509, 224, 525, 233, 538),
        (240, 551, 230, 556, 222, 548),
        (208, 540),
    )
    ln("8b4536", 1.6, (203, 539), (213, 538, 228, 560, 234, 548))
    pop()


def bottles(rng, x, y, k):
    tr(x, y, k)
    w = rng.uniform(8, 14)
    b = rng.choice(["78352b", "433133", "31574d", "42352c", "5a3431"])
    path(
        gr(-w, 0, w, 0, "191724", b, "241925"),
        (-w, 0),
        (-w, -37),
        (-w, -52, -4, -42, -4, -58),
        (-4, -68),
        (4, -68),
        (4, -54),
        (4, -43, w, -50, w, -37),
        (w, 0),
    )
    rect(-4, -68, 8, 12, "9c6443", 2)
    ln("efad6e", 1.8, (-w + 2, -4), (-w + 2, -38), (-w + 2, -43, -3, -47))
    rect(
        -w + 1,
        -30,
        2 * w - 2,
        18,
        rng.choice(["aa743c", "92674f", "564035", "573337"]),
        1,
    )
    el(0, -21, 4, 6, "513233")
    ln("acdfdf", 1, (w - 2, -38), (w - 2, -33))
    pop()


@memo(None)
def backbar():
    bg()
    rng = random.Random(142)
    rect(0, 0, 540, 540, gr(0, 0, 0, 490, "090d21", "572b2a", "142735"))
    for y in (70, 166, 262, 358):
        glow(270, y - 25, 455, "e47527", 0.42, 90)
        for x in range(-10, 570, 32):
            if rng.random() > 0.13:
                bottles(rng, x, y, rng.uniform(0.72, 1.31))
        rect(0, y, 540, 14, "170f1b")
        rect(0, y, 540, 2, "ffcf7e")
        rect(0, y + 11, 540, 1, "bc7758")
        glow(270, y, 561, "eb8539", 0.44, 13)
    for x in (4, 144, 375, 525):
        rect(x, 0, 16, 383, gr(x, 0, x + 16, 0, "151c29", "ad7549", "3b1d21", "1c1622"))
    for x, y in [(60, 188), (476, 130)]:
        ln("bb804b", 3, (x, 0), (x, y))
        rect(x - 9, y - 14, 18, 18, "a15e37", 4)
        el(
            x,
            y + 21,
            26,
            26,
            gr(x - 15, y, x + 12, y + 43, "ffdc8d", "fff8dc", "ffab4a"),
        )
        glow(x, y + 18, 100, "ffae46", 0.8)
    # Quieter strip of upholstered leather behind shoulders.
    rect(0, 326, 540, 202, "091622")
    for x in range(-10, 550, 51):
        rect(x, 329, 50, 175, gr(x, 327, x + 47, 370, "608089", "214356", "102332"), 10)
        ln("ac956d", 1, (x + 5, 335), (x + 40, 335))
    return cv2.GaussianBlur(out(), (0, 0), 5)


@memo(None)
def print_tile():
    return sk.Image.fromarray(
        np.array(print_image().convert("RGBA")),
        colorType=sk.ColorType.kRGBA_8888_ColorType,
    )


def folder(deal):
    # Leather binding in perspective and cut brass corners.
    A = [(106, 0), (435, 0), (486, 236), (54, 236)]
    wash(273, 139, 337, 215, "100715", 0.9)
    for d, c in [
        (15, "160d19"),
        (11, "614331"),
        (9, "d9b384"),
        (7, "a77d55"),
        (4, "e4c898"),
        (1, "07141d"),
    ]:
        path(c, *[(x, y + d) for x, y in A])
    path(gr(80, 0, 420, 214, "344457", "0f2231", "102330", "263f4c"), *A)
    ln("d7a364", 1, (112, 6), (428, 6), (478, 230), (62, 230), (112, 6))
    for x, s in [(54, 1), (486, -1)]:
        path(
            gr(x, 227, x, 248, "dca453", "ffe7a4", "915528"),
            (x, 236),
            (x + 6 * s, 207),
            (x + 13 * s, 207),
            (x + 9 * s, 229),
            (x + 41 * s, 229),
            (x + 41 * s, 247),
            (x, 247),
        )
    if not deal:
        txt("П Р О Е К Т", 270, 131, 16, gold)
        txt("VOODOO", 270, 173, 49, "ffdf98")
        for s in (-1, 1):
            ln("b58d50", 1.5, (270 + s * 108, 205), (270 + s * 9, 205))
        el(270, 205, 4, 4, gold)
        return
    path(
        gr(94, 8, 438, 216, "cdb798", "f0dfc0", "fff0d4", "e7ccb0"),
        (116, 10),
        (423, 10),
        (465, 218),
        (76, 218),
    )
    path("122438", (116, 10), (423, 10), (436, 79), (103, 79))
    txt("VOODOO", 204, 38, 28, "ffe1a3")
    txt("С М Е Т А    /    0 1", 203, 62, 11, "e2bf8c")
    txt("ВЗНОС ПАРТНЁРА", 270, 109, 23, "281c24")
    ln("9b7649", 1, (107, 132), (431, 132))
    txt("−600 000 $", 270, 170, 53, "992e29", 346)
    for j in range(2):
        ln("b8ab5737", 1.2, (134, 203 + j * 3), (214, 198 + j * 2, 406, 202 + j * 2))
    path("fff6e1", (433, 217), (460, 201), (465, 217))
    D.c.drawImageRect(
        print_tile(),
        sk.Rect.MakeXYWH(306, 13, 112, 63),
        sk.SamplingOptions(sk.FilterMode.kLinear),
    )


@memo(None)
def walnut():
    bg()
    rng = random.Random(411)
    rect(0, 0, 540, 960, gr(-20, 550, 553, 789, "221420", "733626", "47232a", "2e1a20"))
    for _ in range(1300):
        y = rng.uniform(491, 993)
        x = rng.uniform(-280, 490)
        ln(
            rng.choice(["1d150f20", "0fefbb77", "11150813"]),
            rng.uniform(0.4, 2.7),
            (x, y),
            (x + 127, y + rng.uniform(-9, 9), x + rng.uniform(140, 442), y - 6),
        )
    return sk.Image.fromarray(
        np.array(D.rgba), colorType=sk.ColorType.kBGRA_8888_ColorType
    )


def tavern(i):
    deal = i >= 1087
    push = E(i, 866, 885) if not deal else 1
    scene = E(i, 825, 914)
    pull = E(i, 1086, 1114)
    z = (1030 / 63) ** (1 - pull) if deal else 1 + 0.079 * scene
    wood = walnut()
    if deal:
        M = cv2.getRotationMatrix2D((724, 979), 0, z)
        M[:, 2] -= np.array([184, 19]) * (1 - pull)
        bg(cv2.warpAffine(backbar(), M, (1080, 1920)))
    else:
        bg(backbar())
    if deal:
        tr(270 + (362 - 270) * pull, 480 + 9.5 * pull, z)
        tr(-362, -489.5)
        tr(270, -37, 0.79)
        tr(-270, 0)
    else:
        tr(270, 410, z)
        tr(-270, -410)
    misha(i, deal, push)

    D.c.save()
    D.c.clipRect(sk.Rect.MakeXYWH(-500, 530, 1550, 1000))
    # extend the wood under both sides of the smaller figure
    tabletop = (
        sk.Rect.MakeXYWH(-140, -358, 820, 1680)
        if deal
        else sk.Rect.MakeXYWH(-140, -35, 820, 1100)
    )
    D.c.drawImageRect(wood, tabletop)
    pop()
    ln("946044", 2, (-120, 531), (660, 531))
    forearms(i, deal, push)
    if deal:
        pop()
        pop()
        tr(0, 445)
    else:
        tr(0, 625)
    folder(deal)
    pop()
    pop()
    pop()
    glow(24, 299, 287, ice, 0.13)
    glow(512, 284, 206, gold, 0.12)
