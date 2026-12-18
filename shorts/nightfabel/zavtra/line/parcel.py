"""From the advertised site to a fenced range, then the empty project sleeve."""

from room import *
from draw import start, out, captions, paint, clip, setline, ivory, amber


def pines(seed, x, y, depth, c):
    rng = random.Random(seed)
    for j in range(80):
        a = x + j * 13 + rng.uniform(-7, 7)
        h = depth * rng.uniform(0.25, 1.3) * (1 + 0.15 * sin(j * 0.36))
        w = h * rng.uniform(0.18, 0.27)
        line(a, y - h * 0.85, a, y + 10, c, max(1, w * 0.15))
        for k in range(4):
            q = (k + 1) / 4
            seg(
                c,
                0,
                (a, y - h * (1 - 0.185 * k)),
                (a - w * q, y - h * (0.67 - 0.205 * k)),
                (a + w * q, y - h * (0.63 - 0.205 * k)),
            )


def tower():
    for k in [0, 1]:
        a = 44 - 14 * k
        for sign in (-1, 1):
            line(sign * a, 0, sign * (a + 24), 195, "22313e", 6)
        for j in range(3):
            b = a + j * 8
            for sign in (-1, 1):
                line(sign * b, j * 63, -sign * (b + 8), j * 63 + 63, "273746", 2.4)
    box(-67, -10, 134, 12, "121e2b")
    box(-44, -69, 88, 60, "192633")
    box(-42, -64, 84, 28, linear(-35, -60, 34, -38, "e8ac73", "9a6050", "3c3841"))
    for i in range(-2, 3):
        box(i * 19, -66, 4, 36, "182330")
    seg("162333", 0, (-54, -67), (0, -86), (55, -70), (56, -63), (-54, -63))
    for k in [-66, 66]:
        line(k, -9, k, -33, "1a2934", 3)
    line(-66, -30, 66, -30, "172632", 2)
    line(27, -71, 27, -140, "142332", 2)
    el(27, -140, 3, 3, "ff8963")
    glow(27, -140, 17, 17, "ff3b22", 115)
    glow(-23, -53, 51, 43, "ffab53", 68)


def field(i):
    start()
    t = S(i, 1531, 1638)
    box(0, 0, 540, 960, grad(0, 584, "101c32", "35455d", "77818a", "dc9366", "60443c"))
    glow(433, 365, 301, 258, "f39a64", 116)
    el(424 - 10 * t, 378, 23, 23, "ffe4ac")
    pines(73, -130 - 16 * t, 459, 57, "52545a")
    pines(6, -112 - 25 * t, 490, 95, "323d47")
    glow(290, 454, 480, 90, "cadaaf", 76)
    box(0, 488, 540, 480, grad(489, 898, "515559", "252d38", "0e1725"))
    for x in [220, 417, 566]:
        tr(x - 48 * t, 477, 1.05 + t * 0.08)
        box(-79, -51, 178, 58, "27323b")
        seg("17232e", 0, (-84, -48), (-11, -81), (107, -72), (117, -47))
        for b in range(6):
            box(b * 27 - 65, -36, 17, 11, "76564a" if b == 4 else "12212d")
        back()
    tr(124 - 46 * t, 304, 0.94 + t * 0.08)
    tower()
    back()
    pines(9, -164 - 68 * t, 516, 34, "202c34")
    rng = random.Random(82)
    for j in range(75):
        x, y = rng.uniform(-25, 590), rng.uniform(511, 870)
        line(x, y, x + rng.uniform(3, 43), y - 0.7, "255a7076", rng.uniform(0.5, 2))
    glow(217, 488, 345, 93, "a5b6b9", 79)
    # Backlit, out-of-focus buildings. The camera approaches the fence at a different rate.
    bg = d.img(d.soft(out(), 1.15))
    start()
    show(bg, 0, 0, 540, 960)
    tr(317 - 66 * t, 510 - 9 * t, 0.8 + 0.32 * t, r=-4 + 3 * t)
    for x in range(-735, 730, 24):
        for a in [-1, 1]:
            line(x, -170, x + 480 * a, 550, "84142129", 1.45)
    for x in range(-600, 620, 244):
        box(x, -244, 13, 836, linear(x, 0, x + 12, 0, "826355", "19252b", "0e1722"))
        line(x, -241, x - 29, -293, "152330", 6)
    box(-740, -174, 1460, 11, grad(-174, -163, "837467", "121f2b", "162634"))
    for j in range(4):
        y = -194 - 27 * j
        for x in range(-600, 640, 244):
            a = x - 9 * j
            seg("161f2b", 2, (a, y), (a + 114, y + 22, a + 244, y))
            for k in range(1, 8):
                b = k / 8
                u, vv = a + 244 * b, y + 44 * b * (1 - b)
                for s in (-1, 1):
                    line(u + s * 4, vv - 4, u - s * 4, vv + 4, "1b222a", 1.6)
    tr(0, 0, r=2.3)
    box(-184, -121, 383, 288, "94101a21", 10)
    box(-192, -136, 384, 287, "684536", 9)
    box(
        -192,
        -140,
        384,
        286,
        linear(-169, -138, 172, 140, "f8d8a2", "d29b5f", "82523d"),
        9,
    )
    box(-184, -132, 368, 270, "402225", 5, 4)
    for x in (-170, 170):
        for y in (-118, 125):
            el(x + 2, y + 2, 4, 4, "78513a")
            el(x, y, 4, 4, "372d2b")
    # Stencilled skull and crossed bones on the warning sign.
    tr(0, -62)
    for r in [-29, 29]:
        tr(r=r)
        line(-51, 16, 51, 16, "2d2324", 8)
        for x in [-52, 52]:
            for y in [12, 20]:
                el(x, y, 5, 5, "2d2324")
        back()
    el(0, -10, 34, 32, "dba76b")
    el(0, -11, 28, 25, "29222a")
    box(-14, 4, 28, 19, "29222a", 3)
    for x in (-11, 11):
        el(x, -8, 8, 7, "e4af72")
    seg("dba76b", 0, (0, -5), (-4, 4), (4, 4))
    for x in [-7, 0, 7]:
        line(x, 16, x, 24, "e4af72", 2)
    back()
    text("ХИМИЧЕСКИЙ", 0, 9, 29, "321e24", 850, sp=1)
    text("ПОЛИГОН", 0, 47, 37, "321e24", 850, sp=2)
    line(-147, 76, 147, 76, "673b31", 2)
    text("ПРОХОД ЗАПРЕЩЁН", 0, 102, 17, "502128", 800, sp=1.6)
    for k in range(98):
        el(
            rng.uniform(-179, 179),
            rng.uniform(-125, 133),
            rng.uniform(0.2, 2),
            1,
            "32483121",
        )
    back()
    back()
    box(0, 0, 540, 960, grad(559, 958, "00041121", "3e071223", "ca06101e"))
    return captions(i, out())


def project(i):
    # The open wallet stays in shot. Its empty tracing-paper pocket catches the light.
    start()
    d.table()
    u = S(i, 1633, 1723)
    tr(270, 441, 0.81 + 0.19 * u, r=-7 + 11 * u)
    box(-317, -395, 656, 824, "7d080b13", 15)
    box(
        -339,
        -411,
        659,
        822,
        linear(-336, -320, 312, 395, "274744", "17383b", "0c202a"),
        12,
    )
    box(-304, -397, 608, 790, "af996e", 9, 1.4)
    box(-289, -386, 578, 773, "0d2028", 7)
    for y in [-231, 238]:
        box(-349, y, 83, 17, grad(y, y + 17, "795439", "f7e3ab", "57402d"), 6)
    # One physical project divider behind a translucent sleeve.
    tr(2, -21 - 83 * S(i, 1643, 1686))
    box(-257, -303, 514, 692, "140e1b", 4)
    box(
        -263,
        -310,
        520,
        684,
        linear(-263, -300, 243, 346, "f9dca7", "f5ebd7", "ac9581"),
        4,
    )
    text("РАЙ МИЛЛИОНЕРОВ", 0, -242, 19, "6c4a3e", 720, sp=1)
    line(-213, -205, 212, -205, "8d785f", 1.5)
    text("ПРОЕКТ", 0, -141, 46, "1e3040", 770, "Unbounded")
    for n in range(8):
        line(-204, -54 + n * 40, 204, -54 + n * 40, "306c543f")
    back()
    seg(
        linear(-240, -49, 226, 344, "7c587177", "ec334951", "ff1c333e"),
        0,
        (-282, -64),
        (-72, -64),
        (-57, -35),
        (57, -35),
        (72, -64),
        (282, -64),
        (282, 383),
        (-282, 383),
    )
    seg(
        "b4f8eaca",
        1.6,
        (-282, -64),
        (-72, -64),
        (-57, -35),
        (57, -35),
        (72, -64),
        (282, -64),
    )
    tr(3, 75, r=-4)
    box(-205, -50, 410, 100, "c0e8d1a7", 2)
    box(-193, -40, 386, 80, "745246", 1, 1.3)
    text("ЛИСТОВ", -63, -3, 26, "47362e", 710, sp=2)
    if i >= 1676:
        t = S(i, 1676, 1682)
        tr(124, 0, 1.4 - 0.4 * t, r=-9)
        text("0", 0, 0, 57, "862535", 790, "Unbounded", op=t)
        back()
    back()
    back()
    glow(80, 176, 392, 398, "ffb56e", 46)
    return captions(i, out())


def reveal(i):
    # The same lake appears as on the credit file. A torn margin runs across
    # the print to expose what stands on this site beyond the sales pitch.
    from draw import reverseLake

    t = S(i, 1470, 1554)
    start()
    d.table()
    tr(270, 441 + 32 * t, 0.84 + 0.45 * t, r=6 - 8 * t)
    box(-272, -366, 544, 744, "302026", 12)
    box(-252, -352, 501, 708, "826a58")
    box(
        -254, -355, 502, 704, linear(-251, -222, 251, 224, "d1bda0", "fff6e2", "d7c4a8")
    )
    text("РАЙ МИЛЛИОНЕРОВ", 0, -301, 27, "162a36", 760)
    line(-212, -270, 212, -270, "8d785b")
    tr()
    clip(-219, -248, 438, 497)
    show(reverseLake(min(318, 267 + max(0, i - 1481))), -247, -442, 494, 879)
    back()
    text("ЗЕМЕЛЬНЫЙ УЧАСТОК", 0, 298, 16, "342c30", 710, sp=1)
    back()
    a = out()
    if i < 1534:
        return captions(i, a)
    b = field(i)
    start()
    show(d.img(a), 0, 0, 540, 960)
    rng = random.Random(44)
    y = 1120 - 1350 * S(i, 1533, 1551)
    edge = [
        (x, y + 0.32 * (x - 270) + rng.uniform(-13, 13) + 7 * sin(0.13 * x))
        for x in range(-5, 554, 5)
    ]

    def tear(offset):
        path = sk.Path()
        path.moveTo(-5, 1060)
        for x, vv in edge:
            path.lineTo(x, vv + offset)
        path.lineTo(554, 1060)
        path.close()
        return path

    d.g.drawPath(tear(-5), paint("fff1d2"))
    d.g.save()
    d.g.clipPath(tear(1), doAntiAlias=True)
    show(d.img(b), 0, 0, 540, 960)
    d.g.restore()
    a = out()
    return captions(i, a) if i < 1548 else a


def signature(i):
    u = S(i, 1719, 1764)
    start()
    d.table()
    tr(270, 368, 1.19 + 0.13 * u, r=3.5 - 6 * u)
    tr(-792, -468 - 23 * u)
    d.pages(765, d.reverseLake(267), True, True)
    k = S(i, 1738, 1755)
    if k:
        tr(742, 603, r=-2)
        pts = [
            (197 * cos(j * 0.063), 58 * sin(j * 0.063)) for j in range(2 + int(k * 101))
        ]
        seg("ab942238", 2.4, *pts)
        back()
    back()
    back()
    if i >= 1762:
        # The resignation covers the signed contract. The two sheets remain on the same desk.
        u = S(i, 1762, 1776)
        tr(
            270 + 42 * (1 - u),
            415 - 1040 * (1 - u),
            1.04 + 0.04 * S(i, 1774, 1800),
            r=9 - 12 * u,
        )
        box(-274, -345, 578, 773, "91221225")
        box(
            -284,
            -366,
            568,
            754,
            linear(-280, -340, 251, 350, "ffe4bf", "f6ecd9", "b09788"),
        )
        text("ДИРЕКТОРУ БАНКА", 123, -283, 13, "453537", 700, sp=1)
        text("ЗАЯВЛЕНИЕ", 0, -142, 39, "1f2739", 790, "Unbounded")
        text("ОБ УВОЛЬНЕНИИ", 0, -82, 29, "882435", 780)
        line(-213, -36, 213, -36, "795b56", 1)
        text("Прошу уволить меня", 0, 46, 24, "392e32", 560)
        line(-188, 171, 168, 171, "887369", 1.3)
        text("ПОДПИСЬ", 97, 197, 13, "5a4846", 620, sp=1)
        tr(0, 0, r=-37)
        d.nib(-105, 125)
        back()
        back()
    frame = out()
    a = S(i, 1720, 1724) * (1 - S(i, 1759, 1764))
    if a:
        setline(frame, "А ПОДПИСЬ", 468, 64, ivory, a, 770)
        setline(frame, "ПОД КРЕДИТОМ ЧЬЯ?", 524, 65, amber, a, 770)
    return frame
