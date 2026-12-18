"""Desk, small props, and turned brass lamp. Solid profiles project through the same lens as the desk."""

from room import *


def tabletop(c, view, fixed_shadow=True):
    arc = getattr(c, "arc", False)
    office = hasattr(c, "turn")
    if office:
        plane = c.table
        edge = [c.desk_edge(x) for x in (-520, 525)]
        seg(
            grad(552, 975, "241727", "714035", "211928", "171324"),
            0,
            *edge,
            (1020, 1020),
            (-670, 1020)
        )
    else:
        plane = c.plane
        y = c.p(0, 0, 18)[1]
        box(0, y, 540, 960 - y, grad(y, 980, "241727", "764039", "241b2a", "121322"))
        # Lacquer dyad, grazing-angle reflection of chair and coat.
        tr(0, y, 1, -1)
        d.clip(0, y - 960, 540, 960 - y)
        show(blur(view.resize(108, 192), 2.6), 0, -y, 540, 960, 0.13)
        back()
    plane(0, 0, 0)
    rng = random.Random(144)
    for i in range(330):
        x = rng.uniform(-470, 140)
        t = rng.uniform(-581, -1)
        seg(
            rng.choice(["17eab376", "17271d2d", "28151121"]),
            rng.uniform(0.4, 1.1),
            (x, t),
            (x + 130, t - 6, x + 153, t + 4, x + 369, t - 2),
        )
    box(-490, -2, 980, 1.2, "ad854f")
    (
        glow(-204, -187, 442, 470, "ffa053", 112)
        if office
        else glow(-204, -239, 442, 470, "ffa053", 143)
    )
    (
        glow(-187, -182, 220, 310, "ffbb65", 84)
        if office
        else glow(-210, -260, 217, 310, "ffbb65", 119)
    )
    glow(154, -66, 220, 170, "0b0e1e", 194)
    glow(136, -92, 95, 48, "090a17", 224)
    glow(-62, -82, 160, 50, "0a0817", 192)
    back()
    plane(16 if office else 1, 1, -260 if office else -302, 0.006 if office else 0.034)
    if office:
        d.g.scale(1, 0.883)
    box(-168, -217, 344, 439, "6b100b15", 13)
    box(-170, -210, 342, 424, "111222", 12)
    box(
        -170,
        -207,
        342,
        422,
        linear(-180, -85, 173, -187, "764538", "42323a", "292639", "1a2031"),
        11,
    )
    for k in (3, 6):
        box(
            -170 + k,
            -207 + k,
            342 - k * 2,
            422 - k * 2,
            "84d49a69" if k == 3 else "9e120d19",
            11 - k,
            0.85,
        )
    for i in range(11):
        line(-143 + i * 2, -202, -154 + i * 2, -192, "694327", 0.4)
    back()
    # Paper is oriented toward the reader at the desk.
    if office:
        plane(6 + 3 * c.turn, 3, -259 + 40 * c.turn, -0.085 + 0.08 * c.turn)
        tr(0, 0, -1, 1)
        for o in ((1.7, 0) if arc else (12, 8, 4, 0)):
            tr(-o * 0.39, o * 0.35, r=o * 0.48)
            box(-108, -154, 212, 296, "75100917", 2)
            box(-103, -148, 206, 293, "654b42", 1)
            box(
                -103,
                -145,
                206,
                290,
                (
                    linear(110, 72, -102, -98, "ffd998", "e7c592", "cab098", "958591")
                    if o == 0
                    else "b59372"
                ),
                1,
            )
            line(-102, -145, 102, -145, "fff3cc", 1.3)
            back()
        # A lifted outer corner, soft edge shadow and bright underside.
        tr(103, -145, 0.38 if arc else 1)
        d.g.translate(-103, 145)
        seg("6852322a", 0, (57, -144), (103, -152), (103, -102), (78, -124))
        seg(
            linear(69, -125, 103, -144, "ecd1a3", "fff0be", "a87754"),
            0,
            (51, -145),
            (82, -145, 91, -121, 103, -99),
            (103, -119),
            (101, -148, 82, -157, 51, -145),
        )
        seg("fff0c8", 1.2, (51, -145), (73, -154, 99, -149, 103, -119))
        back()
    else:
        c.plane(3, 3, -260, -0.14)
        tr(0, 0, -1, 1)
        for o in (7, 4, 0):
            tr(-o * 0.34, o, r=o * 0.48)
            box(-107, -146, 207, 288, "550f0a17", 1)
            box(
                -103,
                -143,
                206,
                288,
                (
                    linear(110, 72, -102, -98, "ffd697", "e0b98b", "b19482", "746e77")
                    if o == 0
                    else "947d73"
                ),
                1,
            )
            back()
    ink = "43343a"
    text("МЕГАПОЛИС", 47, -116, 9, ink, 770, sp=0.42)
    text("МОСКВА    /    2012", -60, -116, 5.4, ink, 600)
    line(-84, -100, 84, -100, ink, 0.8)
    text("ВЫПИСКА ПО СЧЁТУ", 29, -81, 8, ink, 680)
    if arc:
        for j, (day, entry, amount) in enumerate(
            [
                ("01", "Валюта счёта", "USD"),
                ("02", "Тип счёта", "Текущий"),
                ("03", "Доступно", "300 000,00"),
            ]
        ):
            Y = -48 + 19 * j
            line(-84, Y - 9, 84, Y - 9, "875d504c", 0.62)
            for tx, cx in [(day, -70), (entry, -14), (amount, 57)]:
                text(tx, cx, Y, 6, ink, 570)
        line(-84, 6, 84, 6, ink, 0.85)
        text("ОСТАТОК НА СЧЁТЕ", 0, 23, 7, ink, 660, sp=1)
        text("300 000 $", 0, 48, 18, ink, 730)
    for j in range(0 if arc else 9):
        Y = -54 + j * 14
        box(-84, Y - 2, 168, 12, "190d1f39" if j % 2 == 0 else "14e9cfa6")
        for x, w in [(-76, 23), (-31, 46), (54, 22)]:
            for i in range(0, w - 2, 3):
                box(x + i, Y + 2, 1.8, rng.uniform(1, 3.8), "88403539")
    line(-84, 85, 84, 85, ink, 1)
    for i in [0, 5, 10]:
        box(-78, 95 + i, 68 - i * 1.6, 1.5, "863c3542")
    el(50, 103, 23, 23, "80475870", 1)
    el(50, 103, 19, 19, "80475870", 0.6)
    for i in range(29):
        a = i * 2 * pi / 29
        el(50 + 16 * sin(a), 103 + 16 * cos(a), 1.3, 1.3, "59475870")
    seg(
        "7b2c424a",
        1,
        (21, 111),
        (74, 55, 18, 151, 35, 110),
        (50, 76, 45, 91, 54, 104),
        (69, 84, 56, 123, 80, 89),
    )
    back()
    back()
    if office:
        from goods import fountain, humidor

        fountain(c)
        humidor(c)
    else:
        c.plane(129, 6, -252, 0.068)
        glow(3, -9, 14, 115, "060e1e", 185)
        box(
            -5,
            -93,
            10,
            180,
            linear(-5, 0, 5, 0, "121323", "595666", "1b2032", "131420", "413846"),
            4,
        )
        for t in [-84, -78, 14, 18, 79]:
            box(
                -5,
                t,
                10,
                2,
                linear(-5, 0, 5, 0, "91643a", "ffdb8d", "be8558", "f9c993"),
            )
        box(-2, -79, 2, 38, "deb773", 0.9)
        back()
    # Large soft shadow on the paper from his fingers.
    px, py = c.p(0, 302, 0)
    c.flat(0, 302, 0)
    if fixed_shadow:
        glow(-29, 354, 143, 41, "3b2530", 141)
        glow(-45, 344, 104, 23, "260f1b", 152)
    glow(140, 322, 92, 17, "08091b", 208)
    back()


def hand(c, n, hands=None):
    c.flat(0, 302, 0)
    pull = S(n, 52, 84) - 0.65 * S(n, 142, 181)
    tap = F.beat(n, 37, 5) + F.beat(n, 127, 7)
    tr(3 * getattr(c, "turn", 0), 1 * getattr(c, "turn", 0))
    # Sleeve reaches around the elbow and ends at the cuff.
    seg(
        linear(-194, 265, -153, 344, "7c524c", "394256", "222d46", "131b32"),
        0,
        (-225, 258),
        (-199, 243, -166, 249, -119, 276),
        (-124, 337),
        (-178, 340, -218, 332, -231, 319),
        (-240, 306, -241, 292, -225, 258),
    )
    seg("bb8965", 1.8, (-225, 258), (-201, 243, -169, 250, -120, 276))
    seg("4b5670", 1, (-137, 272), (-152, 296, -145, 321, -140, 333))
    for i in range(3):
        el(-156 - 12 * i, 315 - 2 * i, 4, 3.5, "1b1b2f")
    seg(
        grad(278, 338, "ffe1ad", "a4a2a3", "5b647a"),
        0,
        (-120, 275),
        (-95, 285),
        (-99, 335),
        (-128, 337),
        (-136, 313, -133, 294, -120, 275),
    )
    from gesture import reading_hand

    if hands is None:
        reading_hand(n, pull, tap, hasattr(c, "turn"))
    else:
        hands.paper(n, pull)
    back()
    back()


def lamp(c):
    x, z = getattr(c, "foot", (-211, -233))
    c.plane(x, 0, z)
    if hasattr(c, "foot"):
        glow(14, -7, 91, 92, "180e17", 235)
        el(4, -2, 51, 50, "b01a1017")
        el(0, 0, 48, 48, "14101b")
    else:
        glow(18, -4, 108, 116, "4b2123", 217)
        el(0, 0, 67, 67, "381f2a")
    back()

    # Lathed profiles. Front half is painted in strips of curved, metallic light.
    def turn(profile, colors, cap_top=True):
        k = 920 / (c.z + z)
        for (h, r), (hh, rr) in zip(profile, profile[1:]):

            if hasattr(c, "foot") and h < 25:
                r *= 0.72
                if hh < 25:
                    rr *= 0.72

            def contour(h, r):
                a = math.atan2(c.x - x, c.z + z)
                return [
                    c.p(x + r * sin(t + a), h, z - r * cos(t + a))
                    for t in np.linspace(-1.57, 1.57, 48)
                ]

            a, b = contour(h, r), contour(hh, rr)
            mid = c.p(x, h, z)[0]
            w = max(rr, r) * k
            col = linear(mid - w, 0, mid + w, 0, *colors)
            if cap_top and hh < c.y:
                cap = [
                    c.p(x + rr * sin(t), hh, z - rr * cos(t))
                    for t in np.linspace(0, 2 * pi, 64)
                ]
                seg(col, 0, *cap)
            seg(col, 0, *a, *b[::-1])
            seg(col, 0.85, *b)

    metal = [
        "694032",
        "daa167",
        "472735",
        "8e5643",
        "e2a261",
        "ffe3a3",
        "ab6d44",
        "422a35",
        "ffbf6a",
    ]
    turn(
        [
            (1, 65),
            (6, 65),
            (9, 59),
            (12, 58),
            (16, 44),
            (18, 19),
            (23, 11),
            (34, 8),
            (37, 5),
            (185, 5),
            (188, 12),
            (222, 12),
        ],
        metal,
    )
    turn([(4, 65), (6, 65)], ["482936", "241827"], False)
    turn([(24, 12), (27, 12)], metal, False)
    # Inner diffuser is visible below the enamel skirt.
    k = 920 / (c.z + z)
    X, Y = c.p(x, 186, z)
    el(
        X,
        Y,
        96 * k,
        abs(186 - c.y) * 96 * k / (c.z + z),
        (
            ring(X, Y, 100 * k, "ffe9af", "ed933b", "713535")
            if getattr(c, "arc", False)
            else "ffe790"
        ),
    )
    turn([(184, 99), (188, 99), (192, 98)], ["ffd887", "fff7b6", "f98637", "ffdc83"])
    turn(
        [
            (192, 98),
            (205, 94),
            (217, 88),
            (229, 81),
            (241, 71),
            (251, 60),
            (258, 48),
            (263, 37),
            (266, 26),
            (267, 0),
        ],
        [
            "081728",
            "152939",
            "213649",
            "2a4153",
            "38485b",
            "243042",
            "121d30",
            "0a1528",
        ],
    )
    turn([(197, 96.8), (199, 96)], metal, False)
    turn([(262, 27), (267, 23), (271, 8), (278, 7), (281, 0)], metal)
    X1, Y1 = c.p(x + 42, 185, z + 4)
    line(X1, Y1, X1, Y1 + 64 * k, "935532", 1.1)
    for i in range(18):
        el(X1, Y1 + i * 3.55 * k, 1.28 * k, 1.42 * k, "ffca75")
    el(
        X1,
        Y1 + 65 * k,
        3.2 * k,
        5 * k,
        linear(X1 - 3, 0, X1 + 3, 0, "633532", "ffd394", "6b4134"),
    )
    glow(X, Y + 17, 189, 111, "ff9941", 90)
    glow(X, Y + 11, 122, 42, "ffbf60", 154)
