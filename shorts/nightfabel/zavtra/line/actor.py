"""Vadim A, performance in desk coordinates. The two elbows stay at the desk."""

from room import *


def eye(s, down, side, worry, blink):
    tr(30 * s, 1, s, 1)
    h = (1 - blink) * (7.2 - down * 2)
    b = -18 - 7 * worry
    seg(
        "30672b40",
        0,
        (-23, b),
        (-1, b - 5, 21, -14),
        (22, 0),
        (12, -4, -12, -6, -18, 6),
    )
    seg(
        "573136",
        0,
        (-22, b),
        (-19, b - 4),
        (-4, -24, 7, -24, 21, -13),
        (5, -17, -9, -18, -22, b + 1),
    )
    p = sk.Path()
    p.moveTo(-16, 2)
    p.cubicTo(-9, -1.28 * h + 2, 7, -1.31 * h, 17, 1)
    p.quadTo(2, 2 + h * 1.72, -16, 2)
    if h > 0.35:
        d.g.drawPath(p, d.paint("f2dcc2"))
        d.g.save()
        d.g.clipPath(p, doAntiAlias=True)
        x = side * s - 1.05
        y = 1.5 + down * 2.45
        el(x, y, 6.45, 7, "211e31")
        el(x, y + 1, 5.6, 6, "485165")
        el(x, y, 4.2, 5.4, "151623")
        el(x - 2 * s, y - 3, 1.52, 1.55, "fff3d4")
        back()
    seg("342131", 2.4, (-16, 2), (-9, -1.28 * h + 1, 7, -1.31 * h - 1, 18, 1))
    seg("7548504e", 1, (-11, 10), (0, 14, 12, 8))
    back()


from gesture import hold


def body(n, b=None, hands=None):
    t = n / 30
    down = (
        S(n, 12, 35)
        - S(n, 37, 51)
        + S(n, 57, 79)
        - S(n, 103, 127)
        + 0.4 * S(n, 164, 203)
    )
    side = (
        -3
        + 3 * S(n, 13, 16)
        - 3.4 * S(n, 38, 42)
        + 4.4 * S(n, 55, 59)
        - 5 * S(n, 104, 108)
        + 3 * S(n, 166, 171)
    )
    if getattr(hands, "ARC", False):
        down += 0.89 * S(n, 117, 138)
        side += 5 * S(n, 119, 124)
    grip = S(n, 48, 78) - S(n, 127, 173)
    lean = S(n, 19, 70) - S(n, 106, 166)
    x = -2 - 10 * lean + 2 * sin(2 * t)
    y = 1.6 * sin(3 * t) + 13 * down + 4 * F.beat(n, 98, 4) - 3 * F.beat(n, 46, 5)
    a = 4 - 10 * lean + 2 * sin(2.1 * t) + 4 * S(n, 144, 191)
    blink = sum(F.beat(n, m, 1.78) for m in [17, 61, 119, 172])
    worry = 0.12 + 0.35 * grip + 0.35 * S(n, 106, 123)
    quiet = getattr(hands, "CRADLE", 0) == 2
    fresh = b is not None
    if fresh:
        from call_pose import skin, face, receive

        x -= 12 * b
        y -= 8
        a *= 0.69
        tr(-15 * b, 0, 1 - 0.08 * b, 1)
        d.g.skew(0.046 * b, 0.034 * b)
    # Coat, turned lapels, rolled shoulder and separate sleeve head.
    tr(-5 * lean, 3 * sin(t * 2.9) + 3 * lean)
    seg(
        linear(-190, 137, 206, 270, "67434a", "2c354b", "14233b", "0e172c", "233148"),
        0,
        (-208, 340),
        (-202, 180, -198, 130, -148, 118),
        (-66, 81),
        (64, 78),
        (162, 112),
        (197, 129, 203, 163, 218, 347),
    )
    seg("122038", 0, (-176, 310), (-144, 194), (-140, 320))
    seg(
        (
            grad(60, 144, skin(0), skin(1), skin(3))
            if fresh
            else grad(60, 144, "693347", "a35249", "c47a61")
        ),
        0,
        (-44, 32),
        (39, 38),
        (46, 123),
        (-4, 159),
        (-49, 100),
    )
    seg(
        grad(106, 293, "e7d4be", "8296af", "3e5069"),
        0,
        (-64, 86),
        (-3, 151),
        (58, 79),
        (94, 113),
        (-13, 316),
        (-84, 123),
    )
    seg(
        "511b2c",
        0,
        (-6, 146),
        (-29, 162),
        (-17, 186),
        (-42, 315),
        (-3, 321),
        (2, 187),
        (18, 159),
    )
    seg("a0413f", 0, (-7, 144), (-26, 161), (-20, 171), (-1, 153), (14, 160))
    seg("802c3b", 0, (-16, 188), (-6, 183), (-15, 278), (-35, 303))
    for s in (-1, 1):
        tr(0, 0, s, 1)
        seg(
            grad(
                92,
                184,
                "ffedc9" if s < 0 else "acc6d8",
                "e9e3dc" if s < 0 else "7091a7",
            ),
            0,
            (-4 * s, 144),
            (44, 81),
            (66, 91),
            (76, 125),
            (39, 184),
        )
        seg(
            linear(
                60,
                120,
                119,
                229,
                *(
                    ["485069", "2f3e57", "1b2b45"]
                    if s < 0
                    else ["243852", "13233c", "0a152a"]
                )
            ),
            0,
            (61, 81),
            (134, 111),
            (108, 135),
            (132, 153),
            (-14 * s, 336),
        )
        if quiet:
            seg(
                grad(80, 140, "47547490" if s > 0 else "68eab183", "0014253e"),
                0,
                (61, 81),
                (132, 111),
                (106, 134),
                (122, 112),
            )
        else:
            seg("8595a5", 1, (65, 84), (130, 111), (106, 134))
        seg("24517484" if quiet else "6f8dabc4", 0.85, (129, 155), (17 - 11 * s, 298))
        back()
    seg(
        (
            linear(-195, 160, -63, 83, "80fba762", "cfefb16a", "65abc5dd")
            if quiet
            else "ffc483"
        ),
        2.2,
        (-195, 169),
        (-190, 138, -176, 130, -150, 119),
        (-63, 83),
    )
    seg(
        "35314962" if quiet else "859bc2" if fresh else "96bdea",
        1.15 if fresh else 1.4,
        (111, 96),
        (164, 112, 191, 119, 199, 164),
    )
    seg(
        linear(-200, 217, -122, 267, "78504a", "363b53", "19283e"),
        0,
        (-158, 126),
        (-202, 134, -208, 208, -234, 283),
        (-243, 325, -182, 338, -139, 286),
        (-140, 200, -121, 164, -158, 126),
    )
    seg("99745e", 1, (-173, 140), (-151, 152, -157, 232, -149, 266))
    seg(
        "12233b",
        0,
        (-218, 267),
        (-192, 247, -162, 245, -140, 260),
        (-127, 277),
        (-128, 326),
        (-197, 335),
    )
    back()
    # Seams and folded cloth.
    seg(
        "84213249",
        0,
        (-163, 235),
        (-153, 208, -122, 198),
        (-141, 203, -158, 177),
        (-149, 203),
    )
    seg("4066788a" if quiet else "66788a", 1, (-107, 134), (-82, 147))
    seg("5e1b1524", 0, (-44, 193), (-24, 175), (-20, 181), (-43, 201))
    seg("28486385" if quiet else "65486385", 1.1, (-28, 194), (-62, 222))
    if fresh:
        seg(
            grad(83, 125, "68351a2c", "00342024"),
            0,
            (-38, 98),
            (-31, 87),
            (-10, 90),
            (38, 60),
            (38, 96),
            (15, 124, -25, 118, -38, 98),
        )
        seg("75fbba80", 1.1, (-116, 107), (-69, 88))
        back()
    tr(x, y, 0.974, 1 - 0.051 * down, r=a)
    if fresh:
        face(n, b, down, side, worry, blink, eye, quiet)
        wrist = (receive if hands is None else hands.receive)(n, grip, a, b)
        back()
        return x, y, a, down, wrist
    with F.performance(n - 44, F.words_phone, 0, worry, blink):
        v.eye = lambda t, s, *args: eye(s, down, side, worry, blink)
        v.face(1.63, "A")
    # The projecting nose and the far cheek intercept the warm pool.
    seg(
        linear(22, -12, 56, 4, "1a39233c", "92352848"),
        0,
        (38, -66),
        (55, -53, 58, -17, 69, 7),
        (62, 45),
        (42, 74),
        (19, 90),
        (-13, 89),
        (20, 79, 23, 70, 30, 55),
        (36, 37, 29, 25, 29, 13),
        (20, 7, 18, -10, 28, -20),
        (40, -38, 37, -51, 38, -66),
    )
    seg("623c2139", 0, (4, -5), (14, 26), (21, 30), (10, 32), (0, 34), (12, 27))
    seg(
        "40884f42",
        0,
        (-61, 36),
        (-48, 59, -40, 69, -22, 78),
        (0, 83),
        (22, 74),
        (29, 64),
        (18, 87),
        (-13, 92),
        (-32, 85, -53, 64, -61, 36),
    )
    seg("78ffe5a7", 1.45, (-67, 23), (-61, 52), (-53, 65))
    seg("8a7a453d", 1.25, (-71, -62), (-55, -106, -6, -99, 29, -91))
    seg("a8623a36", 1.1, (-66, -46), (-54, -75, -12, -64, 21, -80))
    seg("779c5734", 1.3, (-54, -52), (-19, -76, 12, -57, 37, -84))

    seg("7de6bd8b", 1.6, (-76, -42), (-70, -93, -43, -97, -27, -103))
    seg("ffe0a6", 1.4, (-78, -6), (-90, -3, -79, 26, -69, 31))
    seg("a5d9fa", 1.45, (44, -87), (66, -86, 80, -53, 72, -18))
    wrist = hold(n, grip, a)
    # Resolve the phone's wrist into the fixed support on the table.
    back()
    return x, y, a, down, wrist


def support(pose, b=0, slim=False, quiet=False):
    x, y, a, down, wrist = pose
    angle = a * pi / 180
    u, q = wrist
    xx = x + 0.974 * u * cos(angle) - (1 - 0.051 * down) * q * sin(angle)
    yy = y + 0.974 * u * sin(angle) + (1 - 0.051 * down) * q * cos(angle)
    z = 0.84 if slim else 1
    tr(xx, yy, z, 1)
    dx = (145 - 19 * b - xx) / z
    dy = 307 + 17 * b - yy
    seg(
        linear(-20, -2, 24, 0, "ffdfbb", "cedce2", "8597b2"),
        0,
        (-27, -2),
        (23, -10),
        (31, 28),
        (-19, 32),
    )
    seg(
        linear(
            -25, 7, dx + 40, dy * 0.36, "152336", "3b4d69", "23334e", "141e34", "293e54"
        ),
        0,
        (-30, 13),
        (33, 0),
        (dx + 32, dy * 0.46, dx + 66, dy - 22, dx + 48, dy + 5),
        (dx + 34, dy + 27, dx - 48, dy + 24, dx - 55, dy + 8),
        (dx - 69, dy - 29, -25, 54, -30, 13),
    )
    seg(
        grad(0, dy, "686b819d", "1f344660", "0a12223a") if quiet else "a7bbce",
        1.4,
        (-29, 13),
        (33, 0),
        (dx + 9, dy * 0.24, dx + 46, dy - 55, dx + 52, dy - 13),
    )
    seg("33576681" if quiet else "576681", 1, (-27, 19), (-13, 94, dx - 58, dy - 10))
    for i in range(3):
        el(23 + 4 * i, 15 + 12 * i, 3.8, 4.3, "0e1a31")
        seg(
            "b3ac9d",
            0.9,
            (20 + 4 * i, 15 + 12 * i),
            (22 + 4 * i, 10 + 12 * i, 26 + 4 * i, 13 + 12 * i),
        )
    back()
