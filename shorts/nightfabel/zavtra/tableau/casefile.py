"""Two offices share a skyline. The land survey and the brochure share one shoreline."""

from palette import *

paper = "ffefd4"
navy = "1a2c40"
gold = "dda95d"


def desk(t):
    wood()
    box(-18, 112, 568, 725, "9008131f", 23)
    box(-24, 100, 566, 727, linear(0, 100, 326, 790, "334454", "192a37", "0d1927"), 16)
    box(-18, 108, 551, 711, "827566", 13, 1)
    for k in range(10):
        line(1, k * 91, 539, k * 91 - 70, "06cbe4fa", 0.65)
    glow(42, 138, 414, 502, "ffbc66", 88)


def lamp(x, y, z):
    tr(x, y, z)
    glow(28, 0, 158, 29, "0a0c1a", 180)
    el(0, 0, 58, 14, "201523")
    el(0, -6, 57, 14, linear(-58, 0, 55, 0, "702f18", "f0a051", "ffed9a", "9f5d33", "352123"))
    el(0, -10, 38, 10, "37242a")
    box(-6, -201, 12, 190, linear(-6, 0, 6, 0, "4f271f", "ffe4a0", "98532d", "4c3032"), 4)
    line(36, -152, 36, -71, "ddbd7d", 1.8)
    el(36, -71, 3, 7, "ffc474")
    glow(0, -140, 175, 219, "ffb342", 154)
    poly(
        linear(-81, 0, 82, 0, "583e32", "142130", "293340", "0f1524"),
        (-82, -146),
        (-51, -225),
        (52, -225),
        (82, -146),
    )
    el(0, -145, 82, 10, "ffdd84")
    el(0, -225, 52, 6, "b48958")
    seg("fecd81", 2, (-82, -146), (-48, -156, 47, -156, 81, -146))
    glow(0, -130, 137, 68, "ffc443", 160)
    back()


def chair(x, y, z, turn):
    tr(x, y, z * (1 - 0.14 * turn), z)
    glow(0, 180, 234, 244, "060c1b", 155)
    box(-124, 1, 256, 445, linear(-124, 0, 119, 0, "172236", "62453f", "291d29"), 42)
    box(-123, 4, 236, 422, linear(-123, 0, 113, 0, "956352", "3c3338", "422f37", "1f2430"), 38)
    box(-117, 9, 224, 405, linear(-120, 0, 98, 0, "413644", "151f2d", "101426", "352831"), 35)
    box(-108, 17, 206, 391, "9e6654", 31, 1.4)
    for y0 in (87, 202, 314):
        seg("100f1b", 5, (-109, y0), (0, y0 - 16, 97, y0))
        seg("5e4640", 1.4, (-107, y0 + 3), (0, y0 - 13, 96, y0 + 3))
    glow(82, 77, 92, 190, "ff9352", 56)
    back()


def hand(x, y, s=1, r=0):
    # Fingertip is the origin. Cuff follows the heel of the hand.
    tr(x, y, s, r=r)
    glow(66, -127, 122, 158, "0d0e18", 99)
    poly(
        linear(-11, -111, 89, -83, "efaf78", "ffcf96", "bd7052", "874538"),
        (-10, -8),
        (-21, -37, -16, -84, 16, -123),
        (35, -158),
        (103, -142),
        (91, -64),
        (66, -29),
        (20, -44),
        (11, -9),
        (6, 3, -7, 4, -10, -8),
    )
    for j in range(3):
        xx = 26 + 21 * j
        yy = -60 - 12 * j
        tr(xx, yy, r=16)
        box(-10, -38, 22, 57, grad(-38, 22, "cb7951", "ffbc7b", "9e4735"), 10)
        back()
    seg("ffd5a1", 2, (-8, -9), (-18, -41, -11, -72, 9, -103))
    poly("ffd2a3", (-12, -79), (-8, -122, 9, -143, 32, -153), (32, -125), (3, -73))
    tr(22, -138, r=16)
    box(-8, -47, 103, 54, linear(-8, 0, 83, 0, "b5c8ca", "fff8da", "a3b3ba"), 5)
    box(-16, -682, 124, 658, linear(-16, 0, 108, 0, "465468", "1a2b41", "0c1b2c"), 9)
    for j in range(3):
        el(81, -47 - 18 * j, 6, 6, "916b44")
    back()
    back()


def office(i):
    sky = room.distance()
    start()
    t = S(i, 455, 630)
    b = S(i, 499, 524)
    c = S(i, 559, 611)
    show(sky, -16 - t * 265, -29, 912, 820)
    for j in range(-1, 4):
        x = j * 327 + 71 - 378 * b - 21 * t
        box(x, 0, 14, 711, "111827")
        box(x + 12, 0, 2, 690, "a36c56")
        poly("0ce4ebff", (x, 0), (x + 114, 0), (x - 22, 694), (x - 102, 694))
    for y in (58, 74, 90, 106):
        box(0, y, 540, 11, "101525")
    box(0, 591, 540, 151, "0b1425")
    for k in range(23):
        box(24 * k, 592, 3, 128, "263442")
    # Physically pan from the visitor chair and laptop to the executive desk.
    x = -706 * b - 22 * t
    for j in [0, 1]:
        tr(x + 706 * j, 0)
        if j:
            chair(304 - 35 * c, 310 - 24 * c, 0.91 + 0.11 * c, 1 - c)
        else:
            chair(477, 452, 0.74, 1)
        poly(
            linear(0, 600, 0, 880, "513137", "222231", "101925"),
            (-100, 601),
            (625, 601),
            (720, 975),
            (-112, 975),
        )
        for k in range(16):
            line(-92, 611 + k * 18, 612, 611 + k * 18, "24c99771", 1)
        box(-121, 863, 821, 110, "0d0e15")
        lamp(86 if j else 399, 673, 0.71 if j else 0.52)
        poly("192332", (144, 629), (434, 629), (497, 765), (111, 765))
        if not j:
            poly("0c1122", (34, 484), (265, 487), (290, 671), (58, 667))
            poly("20384d", (47, 496), (254, 498), (272, 647), (71, 645))
            for k in range(17):
                box(78 + k * 10, 625 - (k % 7) * 7 - k * 3, 7, 10 + (k % 7) * 7 + k * 3, "c49c64")
            poly("4c6375", (58, 667), (290, 671), (352, 716), (67, 711))
            for k in range(4):
                line(85, 680 + k * 6, 276 + k * 11, 683 + k * 6, "172031", 3)
            text("МЕГАПОЛИС", 132, 525, 10, "ffdfa0")
        else:
            for k in range(3):
                box(440, 606 - k * 12, 105, 14, "352630", 3)
                box(451, 608 - k * 12, 92, 9, "b4a081")
            button(164, 672, 183, 36)
            text("КОНДРАТЬЕВ", 255, 690, 14, "f1cc86", 750, sp=1)
            u = S(i, 611, 647)
            if u:
                tr(664 - 339 * u, 664 + 25 * u, 0.68 + 0.23 * u, 0.5 + 0.13 * u, r=-7 + 12 * u)
                folder(-156, -101, 312, 246)
                hand(96, -23, 0.63, 48 + 38 * S(i, 642, 658))
                back()
        back()
    if i < 510:
        # A near shoulder in soft focus.
        poly(
            grad(470, 921, "28334a", "0d1323"),
            (-50, 452),
            (140 - 430 * b, 552, 165 - 430 * b, 684, 189 - 430 * b, 960),
            (-489, 960),
        )
    glow(430, 367, 185, 334, "ffb35a", round(34 + 40 * c))
    cap(
        i,
        [
            (458, "ИЗ ТВОЕГО КАБИНЕТА|ВИДНО ПОЛ-МОСКВЫ."),
            (513, "ИЗ КАБИНЕТА ШЕФА|ВТОРУЮ ПОЛОВИНУ."),
            (566, "ШЕФ НА ПЕНСИЮ,|ТЫ В ЕГО КРЕСЛО."),
            (616, "ПО КРАЙНЕЙ МЕРЕ,|ТЫ ТАК ДУМАЕШЬ."),
        ],
        814,
    )
    return frame()


def folder(x, y, w, h):
    box(x + 6, y + 9, w, h, "820a101f", 9)
    box(x, y, w, h, linear(x, y, x + w, y + h, "2a5a55", "153533", "15282e"), 8)
    box(x + 8, y + 8, w - 16, h - 16, "b48a51", 5, 1.6)
    box(x + 13, y + 13, 11, h - 26, "64192223")
    text("М Е Г А П О Л И С", x + w * 0.5, y + 46, 10, "d6b77c", 680)
    text("РАЙ МИЛЛИОНЕРОВ", x + w * 0.52, y + h * 0.45, w / 16, "f5ddaa", 710)
    text("Кредитное дело   /   047", x + w * 0.52, y + h * 0.45 + 34, 12, "ebcf99")


@lru_cache(1)
def picture():
    return d.img(get("plates/Podpis-D-Clean.mp4", 269))


def bankpaper(t):
    box(-143, -190, 286, 392, paper, 3)
    box(-134, -181, 268, 373, "b49b77", 1, 1)
    text("МЕГАПОЛИС     /     КРЕДИТНЫЙ ОТДЕЛ", 0, -159, 9, navy)
    text("КРЕДИТНЫЙ ДОГОВОР", 0, -117, 18, navy, 810)
    text("№ 047    •    Москва, 2012", 0, -91, 10, "694c3b")
    line(-114, -70, 114, -70, "b59a74")
    text("СУММА КРЕДИТА", 0, -43, 10, "815938", 730, sp=1)
    text("24 000 000 €", 0, -9, 30, navy, 830)
    text("Проект «Рай миллионеров»", 0, 37, 13, navy)
    text("Обеспечение  /  земельный участок", 0, 59, 11, navy)
    line(-114, 85, 114, 85, "ad936d")
    text("БАНК   /   М. АНДРЕЕВ", -37, 110, 11, navy, 720)
    line(-104, 158, 99, 158, "786d55")
    pts = [
        (-90, 155),
        (-75, 126),
        (-84, 153),
        (-59, 132),
        (-68, 150),
        (-43, 143),
        (-64, 160),
        (-12, 140),
        (-41, 152),
        (15, 145),
        (-15, 141),
        (-42, 151),
        (58, 136),
    ]
    pos = S(t, 749, 778) * (len(pts) - 1)
    if pos > 0:
        k = min(len(pts) - 2, int(pos))
        x, y = [p + (q - p) * (pos - k) for p, q in zip(pts[k], pts[k + 1])]
        seg("203c65", 2.4, *pts[: k + 1], (x, y))
    if 723 < t < 795:
        u = 1 - S(t, 720, 749) + S(t, 778, 795)
        a.pen((-90 if not pos else x) + 451 * u, (155 if not pos else y) + 137 * u)


def loan(i):
    start()
    desk(i)
    t = S(i, 684, 723)
    q = S(i, 776, 811)
    tr(300 + 123 * q, 433, 1 + 0.11 * t, r=6 - 11 * t)
    box(-170, -242, 340, 498, "183331", 6)
    for j in range(3):
        box(-150 + j * 3, -208 + j * 3, 292, 419, "d5c7ab", 2)
    bankpaper(i)
    if t < 0.5:
        tr(-170, 0, 1 - 2 * t, 1)
        folder(0, -242, 340, 498)
        back()
    else:
        box(-170 - 340 * (2 * t - 1), -242, 340 * (2 * t - 1), 498, "213e3b", 4)
    back()
    tr(-240 + 280 * t + 127 * q, 476, 0.78 + 0.29 * q, r=-14 + 13 * q)
    box(-124, -188, 248, 376, "f1e5cc")
    show(picture(), -116, -172, 232, 346)
    text("РАЙ МИЛЛИОНЕРОВ", 0, -131, 15, "fff4d1", 800)
    back()
    if i >= 786:
        hand(-137 + 255 * q, 229 + 200 * q, 0.65, -48)
    lamp(24, 178, 0.57)
    cap(
        i,
        [
            (656, "ШЕФ ПОРУЧАЕТ ТЕБЕ|«РАЙ МИЛЛИОНЕРОВ»."),
            (711, "ТЫ ПОДПИСЫВАЕШЬ КРЕДИТ|НА 24 МИЛЛИОНА ЕВРО."),
            (787, "В ЗАЛОГ БЕРЁШЬ ЗЕМЛЮ."),
        ],
    )
    return frame()


def shot(i):
    if i < 656:
        return office(i)
    if i < 825:
        return loan(i)
    if i < 1498:
        import club

        k = S(i, 1477, 1498)
        return contour(i, k, club.tabletop(1477), reveal(i))
    if i < 1634:
        return reveal(i)
    return verdict(i)


def shore(path):
    path.moveTo(117, 203)
    path.cubicTo(105, 220, 128, 245, 126, 287)
    path.cubicTo(120, 320, 135, 369, 151, 408)
    path.cubicTo(168, 450, 295, 443, 275, 388)
    path.cubicTo(254, 321, 204, 296, 207, 262)
    path.cubicTo(206, 221, 181, 227, 178, 205)
    path.cubicTo(172, 187, 115, 186, 117, 203)
    path.close()


@lru_cache(1)
def field():
    # Coordinates are from plate D at frame 269. Keep the far hills above the lots.
    start()
    tr(0, 0, 540 / 290)
    rng = random.Random(921)
    show(picture(), 0, 0, 290, 516)
    box(0, 50, 290, 466, grad(50, 464, "50435257", "9f292f29", "ff474431"))
    poly(
        grad(141, 450, "354531", "75684a", "534735"),
        (0, 172),
        (146, 133),
        (290, 175),
        (291, 516),
        (0, 516),
    )
    for j in range(520):
        x = rng.random() * 290
        y = 161 + rng.random() * 311
        el(
            x,
            y,
            1 + rng.random() * 7,
            1 + rng.random() * 2,
            rng.choice(["50301e14", "38473d1a", "50998152", "4a38372d"]),
        )
    for j in range(180):
        x = rng.randrange(290)
        y = rng.randrange(127, 185)
        for k in range(3):
            poly(["1c3025", "273d2a", "30442f"][k], (x - 10, y), (x, y - 27), (x + 8, y))
    for x, y, z in [
        (43, 200, 1),
        (200, 181, 0.74),
        (54, 255, 1.3),
        (247, 236, 1.2),
        (33, 338, 1.9),
        (269, 320, 1.6),
    ]:
        tr(x, y, z, r=-12 if x < 100 else 18)
        for j in [-1, 0, 1]:
            yy = 13 * j
            poly("382d21", (-24, yy - 3), (17, yy - 5), (26, yy + 2), (-17, yy + 6))
            poly(
                grad(yy - 7, yy + 4, "92734b", "51432e"),
                (-25, yy - 1),
                (-16, yy - 6),
                (12, yy - 7),
                (22, yy),
                (-12, yy + 3),
            )
            for l in range(17):
                xx = rng.uniform(-15, 14)
                line(
                    xx,
                    yy - 4 + rng.random() * 4,
                    xx + 3,
                    yy - 3 + rng.random() * 4,
                    "7a6749",
                    0.64,
                )
        for side in (-19, 21):
            line(side, 14, side, 2, "433226", 1.8)
            box(side - 3, 1, 7, 5, "cd9942", 0.3)
            line(side - 1, 4, side + 1, 2, "1e241e", 1)
        back()
    for x, y, z in [(51, 370, 1.18), (210, 228, 0.6), (93, 324, 0.8), (79, 260, 0.6)]:
        tr(x, y, z, r=8)
        for j in range(3):
            tr(j * 13, 7 * sin(j * 3), r=13 * j)
            box(-7, -16, 14, 20, linear(-7, 0, 7, 0, "352920", "ad5830", "3a2a27"), 2)
            for k in (-13, -2):
                box(-7, k, 14, 1.5, "24291f")
            el(0, -16, 7, 2.4, "9c6443")
            box(-5, -10, 10, 5, "d5ae52")
            text("!", 0, -7.5, 4, "18191d", 800)
            back()
        back()
    p = sk.Path()
    shore(p)
    d.g.drawPath(p, d.paint("c4ae7c", 6))
    d.g.drawPath(p, d.paint(grad(195, 450, "425853", "213b37", "647053")))
    d.g.save()
    d.g.clipPath(p, doAntiAlias=True)
    for j in range(490):
        x = rng.randrange(106, 276)
        y = rng.randrange(181, 450)
        line(
            x,
            y,
            x + rng.randrange(2, 22),
            y,
            rng.choice(["5092a680", "434d5b3e", "38242f27"]),
            0.7,
        )
    d.g.restore()
    for x, y, z in [
        (74, 180, 0.7),
        (34, 219, 0.93),
        (237, 201, 0.95),
        (81, 299, 1.2),
        (28, 386, 1.68),
        (271, 289, 1.26),
        (100, 377, 1.5),
    ]:
        for j in range(14):
            xx = x + rng.random() * 25
            yy = y + rng.random() * 7
            seg("322d24", 0.86 * z, (xx, yy), (xx - 2, yy - 11 * z), (xx + 4, yy - 26 * z))
            line(xx - 2, yy - 10 * z, xx - 7, yy - 20 * z, "282619", 0.83)
    for k in range(3):
        line(1, 438 + k * 12, 290, 376 + k * 12, "272520", 1.2)
        for x in range(0, 298, 9):
            y = 438 + k * 12 - 0.214 * x
            line(x - 1, y - 2, x + 2, y + 2, "191a19", 0.9)
    for x in [16, 116, 261]:
        y = 451 - 0.214 * x
        line(x, y - 38, x, y + 41, "222529", 5)
        line(x + 1.6, y - 38, x + 1.6, y + 41, "746c59", 1)
    back()
    return room.snapshot()


def reveal(i):
    slide = S(i, 1535, 1584)
    t = S(i, 1487, 1617)
    real = field()
    start()
    tr(270, 418, 1.19 + 0.085 * t, r=-1.9 + 2.7 * t)
    tr(-270, -443)
    show(real, 0, 0, 540, 960)
    # The glossy sales overlay peels back, exposing the same cove, not a cutaway.
    edge = 1025 - 1130 * slide
    tr()
    clip(-10, -20, 565, max(0.1, edge + 20))
    show(picture(), 0, 0, 540, 960)
    back()
    if 0.01 < slide < 0.99:
        box(-8, edge, 580, 59, grad(edge, edge + 59, "a0101010", "00111113"))
        box(-8, edge - 34, 580, 34, grad(edge - 34, edge, "00f3ead4", "fff6edcd", "ffad956b"))
    back()
    back()
    u = S(i, 1565, 1595)
    tr(276, 1080 - 449 * u, 1, r=-8)
    box(-134, -54, 268, 96, "8a000000", 6)
    box(-135, -60, 270, 94, "cca552", 6)
    box(-131, -56, 262, 86, "242422", 4, 3)
    text("БЫВШИЙ ПОЛИГОН", 0, -32, 19, "30241b", 830)
    text("СТРОИТЬ ЗАПРЕЩЕНО", 0, -1, 17, "30241b", 810)
    back()
    if i < 1548:
        alpha(1 - S(i, 1530, 1547))
        text("РАЙ МИЛЛИОНЕРОВ", 270, 141, 26, "fff4d8", 800)
        back()
    cap(
        i,
        [
            (1491, "ПОМНИШЬ ЗЕМЛЮ,|КОТОРУЮ ТЫ ВЗЯЛ В ЗАЛОГ?"),
            (1548, "ТАМ БЫЛ ПОЛИГОН|ХИМИЧЕСКОГО ОРУЖИЯ."),
            (1601, "СТРОИТЬ ТАМ НЕЛЬЗЯ."),
        ],
    )
    return frame()


def resignation():
    box(-168, -231, 342, 464, "670e1220", 3)
    box(-170, -240, 340, 468, grad(-240, 228, "fff5e3", "e2d4b8"), 2)
    for n, s in enumerate(
        ["Председателю правления", "банка «Мегаполис»", "от вице-президента", "Андреева Максима"]
    ):
        text(s, 65, -205 + 17 * n, 11, navy, 570)
    text("ЗАЯВЛЕНИЕ", 0, -75, 26, navy, 830, sp=1)
    text("ОБ УВОЛЬНЕНИИ", 0, -41, 18, "92362b", 800, sp=0.7)
    line(-128, -18, 128, -18, "a88a6e", 1)
    for j, t in enumerate(
        [
            "Прошу уволить меня с занимаемой",
            "должности вице-президента банка",
            "по собственному желанию.",
        ]
    ):
        text(t, 0, 19 + j * 22, 13, navy, 520)
    text("«       »                        2012 г.", -71, 131, 12, navy)
    line(-135, 142, -9, 142, "696959")
    line(22, 142, 135, 142, "696959")
    text("Дата", -70, 160, 11, navy)
    text("Подпись", 75, 160, 11, navy)


def verdict(i):
    start()
    desk(i)
    p = S(i, 1693, 1729)
    tr(263 - 61 * p, 445, 1 + 0.07 * p, r=-5)
    box(-281, -269, 563, 527, "132827", 12)
    box(-276, -262, 554, 511, "9d865a", 8, 1)
    box(-258, -239, 244, 467, "f9eed1")
    show(picture(), -249, -205, 225, 370)
    text("РАЙ МИЛЛИОНЕРОВ", -138, 191, 15, navy, 800)
    # Empty binding, not a counter.
    box(12, -239, 246, 465, "c1a47d")
    box(18, -223, 234, 420, "473b32", 5, 1.4)
    text("ПРОЕКТНАЯ", 133, -159, 19, "54382d", 790)
    text("ДОКУМЕНТАЦИЯ", 133, -127, 18, "54382d", 780)
    for y in [-65, 69]:
        line(47, y, 206, y, "77614b", 4)
        for x in [58, 196]:
            el(x, y, 6, 6, "c1af90")
    for j in range(3):
        h = S(i, 1633 + j * 13, 1652 + j * 13)
        scale = cos(pi * h)
        if abs(scale) < 0.02:
            continue
        tr(0, 0, scale, 1)
        box(7, -233, 251, 455, linear(0, 0, 240, 0, "cfba97", "fff0d4", "e7dec4"), 4)
        if scale > 0:
            text(["ОПИСЬ", "ВЫПИСКА", "АКТ ПРОВЕРКИ"][2 - j], 132, -177, 17, navy, 750)
            for m in range(18):
                line(42, -132 + m * 16, 208 + 14 * sin(m), -132 + m * 16, "968c7e", 1)
            el(196, 133, 33, 33, "607791", 1.6)
            text("БАНК", 196, 133, 10, "587392", 720)
        back()
    # The reverse of the last sheet still carries the municipal filing marks.
    if i >= 1678:
        alpha(S(i, 1678, 1689))
        text("ПРИЛОЖЕНИЯ", -134, -155, 13, navy, 750)
        for j, t in enumerate(["План территории", "Акт осмотра", "Выписка из архива"]):
            text(t, -138, -99 + j * 43, 12, navy)
            line(-225, -82 + j * 43, -48, -82 + j * 43, "a09276")
        el(-139, 110, 41, 41, "72848d", 1.8)
        text("АРХИВ", -139, 110, 12, "647988", 710)
        back()
    for y in [-183, -73, 42, 158]:
        box(-17, y, 34, 7, grad(y, y + 7, "49535c", "dadcce", "595856"), 3)
    if p > 0:
        tr(44 + 352 * (1 - p), -755 * (1 - p), 1.04, r=12 * (1 - p))
        bankpaper(900)
        t = S(i, 1725, 1756)
        if t:
            angles = np.linspace(0, 2 * pi * t, 50)
            seg("ac3321", 2, *[(83 * cos(h) - 18, 150 + 26 * sin(h)) for h in angles])
        back()
    back()
    if i < 1765:
        u = S(i, 1642, 1683)
        w = S(i, 1696, 1728)
        hand(
            554 - 178 * u - 191 * w + 520 * S(i, 1730, 1765),
            185 + 222 * u + 218 * w - 312 * S(i, 1732, 1764) + 12 * sin(i * 0.2),
            0.83,
            6 + 25 * w,
        )
    else:
        u = S(i, 1765, 1783)
        tr(303, 425 - 720 * (1 - u), 0.95, r=10 - 4 * u)
        resignation()
        hand(-111, -101 - 445 * S(i, 1786, 1802), 0.8, -19)
        back()
    cap(
        i,
        [
            (1634, "А ЗАСТРОЙЩИК|И НЕ СОБИРАЛСЯ."),
            (1678, "ОН ДАЖЕ ПРОЕКТ|НЕ ЗАКАЗАЛ."),
            (1722, "А ПОДПИСЬ|ПОД КРЕДИТОМ ЧЬЯ?"),
            (1764, "ЗАЯВЛЕНИЕ|ОБ УВОЛЬНЕНИИ."),
        ],
    )
    return frame()


def contour(i, k, before, after):
    # The ink outline opens onto the parcel, in the same orientation as the pen.
    lay(before)
    tr(209 + 61 * k, 421 + 58 * k, 1, r=-6 * (1 - k))
    rx = 108 + 364 * k
    ry = 29 + 614 * k * k
    d.g.save()
    path = sk.Path()
    path.addOval(d.rect(-rx, -ry, 2 * rx, 2 * ry))
    d.g.clipPath(path, doAntiAlias=True)
    tr(0, 0, 1, r=6 * (1 - k))
    show(d.img(after), -209 - 61 * k, -421 - 58 * k, 540, 960, S(k, 0, 0.39))
    back()
    d.g.restore()
    el(0, 0, rx, ry, tint("244469", 1 - k), 2.3)
    back()
    return frame()


def bank(i):
    # From the quay to a view of the same dusk skyline in two rows of office windows.
    sky = room.distance()
    start()
    show(sky, -142, -66, 1042, 1129)
    t = S(i, 326, 460)
    for x, s in [(-66, 1), (668, -1)]:
        tr(x, 0, s, 1)
        for j in range(13):
            box(j * 15, 250 + 13 * j, 16, 750, grad(400, 930, "4c485c", "141d34"))
            for h in range(12):
                box(
                    j * 15 + 4,
                    312 + 31 * h + 11 * j,
                    7,
                    17,
                    "855345" if (j + h) % 3 else "cab389",
                )
        back()
    tr(270, 200 + 234 * t, 0.89 + 0.105 * t)
    box(-236, -44, 472, 1235, linear(-236, 0, 236, 0, "080c18", "344258", "1a2234"))
    show(sky, -222, -6, 444, 681)
    box(-224, -19, 448, 1100, grad(1, 870, "5228394a", "9b131d33", "e3081424"))
    for j in range(15):
        y = j * 64
        box(-223, y, 446, 10, "152033")
        box(-223, y, 446, 1, "987357")
        for k in range(10):
            if (k * 11 + j * 7) % 13 in [0, 1, 6]:
                box(-218 + k * 44, y + 10, 40, 52, grad(y + 10, y + 61, "46d7b79a", "084d3540"))
                box(-215 + k * 44, y + 15, 29, 1.8, "afffdf97")
    for j in range(-5, 6):
        x = j * 44
        box(x, -21, 5, 1215, "101d31")
        box(x + 1, -22, 1.2, 1215, "95745b")
    box(-241, -78, 482, 79, "151d2b")
    line(-227, -1, 229, -1, "deae71", 2)
    text("MEGAPOLIS   BANK", 0, -44, 24, "ffe7b5", 780, sp=2)
    text("MOSCOW     /     PARIS", 0, -16, 10, "fccea5", 560, sp=3)
    for x in (-233, 230):
        box(x, -80, 5, 1237, "ba8c57")
        glow(x, 77 + 407 * (1 - t), 51, 328, "f6a049", 156)
    back()
    box(0, 334, 540, 626, grad(334, 814, "00111e35", "c90e182b", "93080d1d"))
    if i < 363:
        txt, val = "ТЕБЕ", "29 ЛЕТ"
    elif i < 416:
        txt, val = "ВИЦЕ-ПРЕЗИДЕНТ", "КРУПНОГО БАНКА"
    else:
        txt, val = "ТВОЙ ДОХОД", "500 000 €"
    y = 554 - 8 * sin(i * 0.13)
    for dy, c in [(4, "161727"), (0, "ffebcf")]:
        text(txt, 270, y + dy, 22, c, 760, sp=2)
        text(
            val,
            270,
            y + 54 + dy,
            33 if i in range(363, 416) else 50,
            "141421" if dy else "ffcd7a",
            840,
        )
    if i >= 416:
        text("В ГОД", 270, y + 108, 19, "fff6d8", 720, sp=3)
    return frame()
