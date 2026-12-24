"""Ink drawings for three performers. Pose origin at the bridge of the nose."""

from design import *
import design as D


def wash(x, y, w, h, color, strength):
    """Soft light on a plane, with the hard contours kept in ink."""
    tr(x, y, 1, 0, h / w)
    shader = sk.GradientShader.MakeRadial(
        (0, 0), w, [col(tint(color, strength * k)) for k in (1, 0.72, 0.24, 0)]
    )
    el(0, 0, w, w, shader)
    pop()


def ear(x, y, s, rim):
    tr(x, y, s, -8 * s, 1)
    path(
        gr(-7, 0, 14, 8, "693c3c", "be7159", "e9ad83"),
        (-9, -17),
        (3, -33, 19, -21, 13, 0),
        (11, 15, 4, 26, -6, 19),
    )
    ln(rim, 1.6, (0, -21), (11, -26, 18, -15, 11, 6))
    path("904932", (-2, -11), (8, -21, 12, -10, 5, 0), (3, 13, -2, 13, -5, 7))
    ln("df946e", 2, (6, -11), (2, -7, 7, -4, -1, 1))
    pop()


def lid(x, y, w, b, gaze, open_, col, angle, high=0, age=False):
    tr(x, y, 1, angle)
    wash(0, -5, w * 1.6, 18, "512834", 0.62)
    wash(1, 6, w * 1.37, 9, "723944", 0.36)
    t = 4.25 * open_
    z = (1 - open_) * 3
    if t > 0.35:
        eye = sk.Path()
        eye.moveTo(-w, z)
        eye.cubicTo(-0.45 * w, z - 1.6 * t, 0.46 * w, z - 1.44 * t, w, z - 0.32 * t)
        eye.cubicTo(0.35 * w, z + 1.23 * t, -0.34 * w, z + 1.1 * t, -w, z)
        D.c.save()
        D.c.clipPath(eye, doAntiAlias=True)
        rect(-w, -9, 2 * w, 18, gr(0, -5, 0, 4, "875c56", "ead7bb", "fff4d8"))
        p = gaze * w * 0.41
        el(p, -0.63, 5.1, 5.48, gr(0, -3, 0, 4, "14131e", col, "ab9981"))
        el(p, -0.9, 3.05, 3.3, "14141d")
        el(p - 1.6, -2, 1.22, 1.07, "fffdf4")
        pop()
    ln("38222a", 2.22, (-w, z), (-0.45 * w, z - 1.6 * t, 0.46 * w, z - 1.44 * t, w, z - 0.32 * t))
    ln("9f653e39", 1.15, (-w + 2, -2), (-2, -4 - 10 * open_, w, -3))
    ln("a7734134", 1.2, (-w + 1, z + 1), (0, z + t * 1.52, w, z))
    ln("9cffe2ac", 1.22, (-w + 4, 6), (0, 8, w - 1, 2))
    if age:
        ln("9b78443c", 1.26, (-w, 5), (-1, 12, w + 2, 4))
    tr(0, -high + 1, 1 if x > 0 else -1, 0, 1)
    path(
        b,
        (-w - 2, -9),
        (-0.32 * w, -12, 0.34 * w, -16, w + 6, -10),
        (0.83 * w, -19, 0.29 * w, -19, -w, -15),
        (-w - 2, -12),
    )
    ln(tint(b, 0.67), 0.87, (-w, -16), (0.3 * w, -21, w, -14))
    pop()
    pop()


def lips(cx, y, z, smile, talk, older=False):
    tr(cx, y, z, 0)
    h = 9 * talk
    path(
        "92493c",
        (-23, 0),
        (-9, -4, -7, -4, -3, -2),
        (3, -5, 9, -2, 23, -6 * smile),
        (8, h + 9, -5, h + 11, -23, 0),
    )
    path(
        "461d21",
        (-24, 0),
        (-12, -1, -5, 2, 2, 0),
        (11, 0, 22, -6 * smile),
        (5, 3 + h, -11, 2 + h, -24, 0),
    )
    if talk > 0.2 or smile > 0.46:
        path(
            "fae5c4",
            (-17, 1),
            (-1, 2, 15, -3 * smile),
            (5, 2 + h * 0.41, -9, 3 + h * 0.37, -17, 1),
        )
    ln("eba085", 1.6, (-8, 5 + h * 0.68), (0, 7 + h * 0.64, 7, 4 + h * 0.6))
    ln("885041", 1.7, (-11, 14 + h * 0.61), (-1, 13 + h * 0.61, 6, 14 + h * 0.61))
    if older:
        ln("845241", 1.3, (17, -2), (23, -4, 27, 6))
    pop()


def max_head(r, gaze, blink, s):
    # Short forward fringe, broad mandible. The far temple recedes on the turn.
    c = -10 - 21 * r
    ear(60 - 8 * r, 7, 1, "e6a980")
    jaw = -12 - 15 * r
    path(
        gr(-54, -24, 55, 18, "ffe0ad", "e8b588", "d48c69", "965648", "482b37"),
        (-59, -12),
        (-63, -66, -30, -90, 26, -81),
        (61, -71, 62, -14, 52, 22),
        (48, 36, 45, 46, 36, 54),
        (jaw + 19, 80, jaw + 14, 81, jaw - 10, 81),
        (jaw - 22, 80, -49 - 4 * r, 59, -53 - 3 * r, 48),
        (-60, 16),
        (-61, 4),
    )
    wash(-23, -35, 39, 33, "ffdfa5", 0.65)
    wash(34, -17, 24, 44, "4c202d", 0.52)
    wash(15 - 15 * r, 16, 30, 17, "f4ad76", 0.65)
    wash(7 - 13 * r, 31, 29, 17, "933f39", 0.37)
    path(
        gr(31, 13, 36, 56, "00764141", "73482731"),
        (51, 5),
        (21, 26),
        (8, 46),
        (jaw + 7, 80),
        (36, 54),
        (47, 35),
    )
    path(
        gr(-17, 42, -8, 81, "00515156", "65504447"),
        (-52, 36),
        (-29, 33),
        (19, 35),
        (38, 24),
        (36, 50),
        (jaw + 9, 80),
        (jaw - 12, 80),
        (-46, 56),
    )
    wash(jaw, 67, 21, 10, "f9bc91", 0.56)
    ln("ffcf8c", 1.82, (-59, 7), (-53 - 3 * r, 47), (-38 - r * 6, 68))
    # Hairline shadow and individually broken locks over the forehead.
    path(
        gr(0, -68, 0, -34, "bd4b2a25", "004b2728"),
        (-57, -36),
        (-53, -68),
        (27, -68),
        (47, -17),
        (24, -41),
        (-10, -32),
        (-30, -45),
    )
    path(
        gr(-39, -104, 17, -4, "503937", "271e23", "15141e", "0d111d"),
        (-59, -9),
        (-67, -36, -66, -57, -60, -66),
        (-67, -64),
        (-56, -87, -44, -90),
        (-50, -92),
        (-18, -105, -9, -100),
        (9, -109, 25, -103, 34, -93),
        (51, -92, 71, -67, 66, -31),
        (61 - 7 * r, -1),
        (54 - 6 * r, 11),
        (47 - 7 * r, 6),
        (39 - 7 * r, -35),
        (25 - 8 * r, -44, 22 - 8 * r, -58),
        (21 - 9 * r, -52, 25 - 9 * r, -44),
        (11 - 9 * r, -51, 9 - 9 * r, -63),
        (8 - 9 * r, -53, 11 - 9 * r, -49),
        (-4 - 9 * r, -52, -12 - 9 * r, -63),
        (-9 - 9 * r, -51, -7 - 9 * r, -48),
        (-16 - 9 * r, -51, -22 - 9 * r, -60),
        (-34 - 8 * r, -52, -42 - 8 * r, -51),
        (-36 - 8 * r, -59),
        (-50, -48),
    )
    rng = random.Random(26)
    for j in range(53):
        x = rng.uniform(-57, 46)
        y = -93 + 0.009 * (x + 8) ** 2 + rng.uniform(-5, 17)
        dx = (x + 7) * 0.23
        ln(
            tint(rng.choice(["daab77", "a38670", "080914"]), rng.uniform(0.06, 0.27)),
            rng.uniform(0.7, 1.8),
            (x, y),
            (x + dx - 5, y + 5, x + dx, y + rng.uniform(11, 26)),
        )
    ln("e8b67f", 1.48, (-62, -27), (-67, -66, -51, -84, -35, -89))
    ln("ffcb89", 1.14, (-52, -86), (-24, -103, -14, -97, -5, -101))
    lid(-36 - 14 * r, -2, 13 - 5 * r, "322127", gaze, 0.93 - blink, "544634", 5, 1.5 * s)
    lid(16 - 20 * r, -3, 15, "241d23", gaze, 0.92 - blink, "554636", -5, 3 * s)
    # Bridge, alar wing and cast shadow on the upper lip.
    tr(c, 0)
    wash(4, 23, 16, 14, "753331", 0.49)
    path(
        gr(-6, 0, 6, 0, "e9ae82", "c97c59", "00a56754"),
        (-3, -10),
        (-10 - 4 * r, 24),
        (-6, 30),
        (10, 27),
        (4, 17),
        (2, -9),
    )
    path(
        gr(0, -6, 0, 24, "00fff6cf", "f0ffe6b4"), (-4, -6), (-11 - 4 * r, 23), (-3, 24), (-2, 17)
    )
    ln("8d4737", 1.45, (-10 - 4 * r, 26), (-5, 31, -1, 29, 2, 27))
    path("5a2926", (0, 28), (2, 23, 7, 24, 8, 26))
    ln("925143", 1.14, (8, 20), (14, 26, 8, 28))
    ln("efb489", 1.18, (-4, 32), (-5, 38))
    pop()
    wash(c + 4, 50, 24, 11, "70332f", 0.32)
    lips(c + 2, 46, 0.99, 0.67 * s - 0.14, 0)
    if s > 0.25:
        ln(tint("834237", s * 0.66), 1.25, (c + 15, 28), (c + 24, 33, c + 27, 43))
    for j in range(152):
        x, y = rng.uniform(-44, 36), rng.uniform(28, 78)
        if abs(x - c) < 24 and y < 61 or y > 78 - 0.71 * abs(x - jaw):
            continue
        ln("43453b39", 0.76, (x, y), (x + 0.54, y - 1.48))


def chief_head(r, gaze, blink):
    # Long bridge, heavy lids, high forehead and a low, square chin.
    ear(62, 8, 1, "d08b67")
    path(
        gr(-55, -27, 62, 11, "fbe0bc", "d79976", "ac6654", "603438"),
        (-58, -30),
        (-51, -104, -5, -118, 47, -83),
        (64, -63, 63, 0, 60, 37),
        (51, 63),
        (20, 81),
        (-27, 83),
        (-45, 73),
        (-52, 54),
        (-58, 48),
        (-63, 17),
    )
    path(
        "69763831",
        (41, -60),
        (62, -18),
        (54, 50),
        (20, 80),
        (-27, 83),
        (-45, 73),
        (-11, 74),
        (20, 66),
        (32, 34),
        (15, 19),
        (40, 2),
    )
    path(
        gr(-38, -81, 48, -15, "f6ecda", "a5a7b0", "676776", "343446"),
        (-61, -10),
        (-77, -41, -68, -86, -41, -92),
        (-20, -121, 29, -117, 50, -96),
        (67, -96, 82, -68, 65, -4),
        (55, 7),
        (48, -35),
        (28, -67),
        (3, -75),
        (-32, -73),
        (-51, -54),
    )
    wash(5, -46, 47, 30, "ffd398", 0.35)
    wash(45, -2, 19, 49, "532b35", 0.48)
    wash(11, 24, 26, 16, "fcb483", 0.46)
    wash(-24, 69, 21, 10, "ffce9d", 0.44)
    wash(-14, 47, 23, 11, "914432", 0.32)
    path(
        gr(34, -78, 54, -8, "50606c7a", "c9262635"),
        (35, -74),
        (61, -57, 66, -19, 55, 7),
        (48, -35),
    )
    for j in range(9):
        ln(
            tint("fff8d5", 0.51 - 0.031 * j),
            1.8,
            (-52 + j, -78 + 1.5 * j),
            (-19, -121 + 4 * j, 42, -112 + 2 * j, 60, -83 + 3 * j),
        )
    for j in range(5):
        ln("90c3cdd5", 1.3, (34 + j * 4, -72 - j * 2), (54 + j * 3, -58, 51 + j * 2, -26 + j * 2))
    for j in range(3):
        ln(
            "936051",
            1.25,
            (-45, -43 - j * 6),
            (-24, -40 - 6 * j, -12, -51 - 6 * j, 16, -44 - j * 6),
        )
        ln("80fddda5", 1, (-41, -41 - j * 6), (-21, -37 - j * 6, 4, -47 - j * 6, 16, -43 - j * 6))
    c = -9 - 12 * r
    for j in range(2):
        x = -38 + 55 * j - r * 9
        lid(x, 0, 13 + j * 3, "54443e", gaze, 0.87 * (1 - blink), "393641", 4 - 9 * j, -1, True)
        path("6f994136", (x - 15, 13), (x + 13, 11), (x + 5, 20))
    wash(c + 6, 30, 17, 14, "552831", 0.53)
    path("af6c50", (c - 4, -2), (c - 16 - r * 3, 31), (c - 7, 37), (c + 12, 31))
    path("f5c69c", (c - 5, -1), (c - 15 - r * 3, 29), (c - 3, 31))
    ln("743931", 2, (c - 15, 32), (c - 10, 38, c - 3, 34), (c + 8, 31))
    ln("905143", 1.7, (c + 9, 31), (c + 22, 37, c + 27, 62))
    path("642e24", (c - 5, 35), (c, 30, c + 4, 30, c + 6, 33))
    ln("8a4538", 1.3, (c + 8, 25), (c + 15, 29, c + 9, 33))
    ln("e8a375", 1.2, (c + 11, 34), (c + 24, 40, c + 29, 61))
    ln("985b48", 1.3, (c - 16, 35), (c - 25, 41, c - 26, 54))
    ln("9b614d", 1.05, (c - 4, -28), (c - 5, -21, c, -16))
    ln("914b41", 1.1, (c + 5, -30), (c + 1, -22, c + 3, -16))
    lips(c - 3, 52, 0.94, -0.27, 0.0, True)
    # Narrow metal reading glasses, low on his nose.
    for j in range(2):
        x = -39 + 55 * j - r * 9
        rect(x - 20 - j * 4, -3, 39 + j * 9, 26, "49713432", 8, 2.2)
        rect(
            x - 20 - j * 4,
            -6,
            39 + j * 9,
            26,
            gr(x, -6, x + 4, 20, "5e425978", "09517285", "36b4e5e3"),
            8,
        )
        rect(x - 20 - j * 4, -6, 39 + j * 9, 26, "533835", 8, 2.4)
        ln("e1c38f", 1.37, (x - 18, -7), (x + 18, -7))
        ln("70fff5ce", 2, (x - 15, 12), (x - 4, -4))
    ln("6a4b36", 3, (-21 - r * 9, 0), (-15 - r * 9, -4, -7 - r * 9, 0))
    ln("392932", 3, (39 - r * 9, -3), (63, -14))
    ln("ceac79", 1.3, (39 - r * 9, -5), (61, -15))
    ln("efc8a9", 1.4, (-62, 20), (-57, 50), (-40, 73))


def misha_head(r, gaze, blink, s, talk):
    # Shaved crown continues directly into the temple. The off-axis grin lifts one cheek.
    cx = 9 + 22 * r
    jaw = 6 * talk
    ear(-58, 4, -1, "ffdcad")

    el(59, 4, 10, 20, "bd795d")
    path(
        gr(-61, -53, 68, 31, "93b5b6", "f6dcb9", "e6ad89", "b67d65", "434452"),
        (-59, 1),
        (-71, -62, -41, -102, -9, -105),
        (45, -110, 65, -66, 64, -13),
        (65, 5, 57, 38, 53, 54),
        (42, 71 + jaw),
        (24, 80 + jaw),
        (-2, 78 + jaw),
        (-36, 57),
        (-49, 31),
    )
    path(
        gr(-50, -89, 45, -12, "59fff4c2", "00fff5d5"),
        (-61, -26),
        (-56, -101, -5, -116, 33, -94),
        (54, -56),
        (23, -37),
    )
    path(
        "56a15a4b",
        (-53, 9),
        (-34, 19),
        (-19, 16),
        (-9, 27),
        (-25, 40),
        (-10, 65),
        (17, 77 + jaw),
        (-4, 76 + jaw),
        (-39, 53),
    )
    wash(-16, -65, 38, 35, "fff1c8", 0.54)
    wash(-31, -69, 17, 17, "fffbde", 0.51)
    wash(44, -24, 18, 45, "634047", 0.38)
    wash(-24, 13, 28, 16, "ffdbac", 0.73)
    wash(-19, 32, 28, 12, "975149", 0.38)
    wash(20, 65 + jaw, 23, 13, "ffd09e", 0.47)
    path(
        gr(-58, 11, -29, 69, "63d4fbff", "50445d70"),
        (-57, 6),
        (-39, 21),
        (-29, 46),
        (1, 78 + jaw),
        (-36, 57),
        (-49, 31),
    )
    path("47542732", (53, -52), (64, -22), (61, 15), (47, 35), (38, 17), (54, 5))
    ln("d9fff6", 2.73, (-56, 15), (-79, -76, -26, -123, 25, -100))
    ln("b5dbde", 1.47, (-62, 23), (-45, 34), (-33, 58))
    for j in range(2):
        x = -18 + j * 55 + 14 * r
        lid(
            x,
            -5 + j,
            14.6 - 3 * j * r,
            "775641",
            gaze,
            (1 - blink) * (0.81 - 0.19 * s + 0.11 * talk),
            "487985",
            -1 + 4 * j,
            1 + 6 * s * (1 - j),
            False,
        )
        if j == 0:
            for a in range(2):
                ln("90704a44", 1, (x - 15, -4 + a * 4), (x - 20, -4 + a * 5, x - 23, -6 + a * 8))
    wash(cx - 5, 23, 16, 13, "66343a", 0.51)
    path("8d503c", (cx - 3, -9), (cx + 13 + 4 * r, 24), (cx + 6, 30), (cx - 10, 28))
    path("e6ab83", (cx - 7, -11), (cx + 2, -7), (cx + 9 + 4 * r, 22), (cx - 4, 25))
    ln("733939", 1.8, (cx - 10, 26), (cx - 4, 32, cx + 3, 27), (cx + 12, 26))
    ln("9b6042", 1.42, (cx - 14, 24), (cx - 28, 32 - s * 8, cx - 31, 47))
    ln("9b5948", 1.4, (cx + 12, 26), (cx + 24, 31, cx + 26, 45))
    path("713528", (cx - 10, 26), (cx - 8, 23, cx - 3, 24, cx, 28))
    ln("ffdaac", 1.8, (cx - 2, 1), (cx + 6, 19, cx + 3, 22))
    wash(cx - 29, 42 - s * 6, 7, 10, "6c3840", s * 0.55)
    wash(cx + 1, 51 + jaw, 24, 8, "7e4140", 0.44)
    # Pale stubble on the cheek follows the moving jaw.
    rng = random.Random(741)
    for j in range(285):
        x = rng.uniform(-42, 51)
        y = rng.uniform(21, 76)
        if y > 76 - abs(x - 10) * 0.65 or (y < 56 and abs(x - cx) < 27):
            continue
        ln("4959453d", 1, (x, y + 0.6 * jaw), (x + 0.7, y + 1.2 + 0.6 * jaw))
    tr(cx - 1, 44 - 1.6 * s, -1, 0, 1)
    lips(0, 0, 1.12, 1.4 * s, talk)
    pop()
    path("36ebd8af", (-42, 11), (-17, 12), (-27, 17))
    ln("71b07353", 1, (-26, -34), (7, -42, 33, -36))


def costume(role, i, roll, yaw, smile=0, blink=0, gaze=0, talk=0, bend=0):
    host = role == "misha"
    chief = role == "chief"
    jacket = (
        ("f7fbef", "c4d6d5", "88a9bb", "47647a")
        if host
        else (
            ("666570", "373442", "221f2e", "110f19")
            if chief
            else ("4a6481", "25334b", "121f33", "0c1221")
        )
    )
    a, b, c, d = jacket
    w = 1.12 if chief else (1.043 if host else 0.984)
    # Counter-rotation of shoulders and head; jacket has its own breathing cycle.
    tr(-bend * 17, 82, w, roll * 0.25, 1)
    path(
        gr(-131, -5, 130, 148, a, b, c, d),
        (0, -28),
        (-60, -7),
        (-139, 32),
        (-186, 46, -194, 56, -198, 115),
        (-212, 210),
        (-174, 458),
        (177, 456),
        (203, 169),
        (183, 56),
        (150, 34),
        (60, -7),
    )
    for sign in (-1, 1):
        tr(0, 0, sign, 0, 1)
        path(
            gr(140, 90, 201, 101, b, c, d),
            (162, 42),
            (197, 48, 191, 97, 208, 147),
            (223, 275),
            (209, 433),
            (140, 428),
            (152, 197),
            (137, 119),
        )
        path(tint(d, 0.59), (148, 119), (159, 164), (147, 210), (123, 245), (148, 181))
        ln(tint(a, 0.43), 1.4, (150, 35), (180, 41, 188, 61, 195, 102))
        if not host:
            for j in range(10):
                x = 60 + j * 10
                ln(tint(a, 0.087), 0.83, (x, 39), (x - 25, 260))
            path(
                gr(64, 22, 18, 192, a, b, c),
                (53, -6),
                (117, 31),
                (94, 55),
                (119, 53),
                (10, 242),
                (31, 101),
            )
            ln(tint(a, 0.72), 1.7, (95, 55), (119, 53), (17, 231))
            path(d, (58, 2), (96, 52), (89, 58), (114, 60), (11, 235))
        else:
            path(
                tint(c, 0.6), (48, 101), (93, 137), (132, 132), (119, 158), (133, 207), (103, 183)
            )
            ln("d2eded", 2, (105, 21), (154, 35), (175, 56))
        pop()
    # Continuous collar stand behind the neck and cast shadow under the chin.
    path(
        gr(-57, -6, 39, 80, "b6c1bd", "f0e9d8", "b0bec3"),
        (-67, 15),
        (-46, -27),
        (36, -26),
        (65, 16),
        (5, 222 if not host else 156),
    )
    depth = 74 if host else 32
    path(
        gr(-45, 0, 45, 19, "8b4c42", "b76f55", "e8a77a", "b16c51"),
        (-43, -60),
        (40, -57),
        (44, 9),
        (0, depth + 6),
        (-49, 8),
    )
    path(
        gr(2, -28, 3, depth, "562d2c", "b2683432", "00693432"),
        (-43, -43),
        (40, -45),
        (43, 2),
        (4, depth),
        (-43, 6),
    )
    ln("64ffd492", 1.3, (36, -10), (26, 16, 5, depth - 7))
    if not host:
        tie = "74453a" if chief else "263e61"
        path(
            gr(-13, 50, 12, 53, "100f19", tie, "130f1a"),
            (-8, 56),
            (4, 56),
            (16, 192),
            (5, 226),
            (-12, 184),
        )
        path(
            gr(-18, 37, 11, 56, tie, "462620" if chief else "14233e"),
            (-21, 38),
            (0, 33),
            (15, 39),
            (4, 62),
            (-9, 62),
        )
        path("68575867", (-57, -4), (-4, 39), (-30, 73), (-66, 19))
        path("6350515e", (45, -3), (-3, 38), (24, 75), (66, 16))
        path(
            gr(-58, -9, -18, 53, "b8b2a7", "fff9ea", "e0d9ce"),
            (-47, -17),
            (-18, 27, -3, 34),
            (-29, 66),
            (-66, 9),
        )
        path(
            gr(39, -15, 21, 64, "a39e9a", "eee9dc", "cdcac0"),
            (42, -17),
            (30, 14, -3, 34),
            (23, 65),
            (65, 9),
        )
        ln("faf4ed", 1.5, (43, -13), (63, 9), (23, 64))
        ln("67ffebae", 1.4, (-15, 43), (-9, 54))
        path("ecece0", (84, 137), (130, 123), (130, 132))
        ln("6b6b72", 2, (76, 139), (134, 131))
        if chief:
            for j in range(6):
                ln("cea965", 1.45, (-9, 92 + j * 15), (4, 84 + j * 15))
    else:
        path(
            gr(-60, -10, -20, 84, "fffff0", "98c5d3"),
            (-50, -14),
            (-4, 79),
            (-64, 49),
            (-84, 63),
            (-69, 6),
        )
        path(
            gr(45, 0, 26, 68, "afc4ce", "fffef5", "ccdadb"),
            (46, -13),
            (69, 29),
            (73, 84),
            (40, 62),
            (-4, 79),
        )
        ln("7e9ca4", 1.53, (-4, 79), (-16, 183), (-10, 235))
        for j in range(3):
            el(-6, 128 + j * 43, 4, 4, "e0ebdf")
        ln("effaf4", 2, (60, 143), (124, 141))
        for sign in (-1, 1):
            tr(0, 0, sign, 0, 1)
            path("2380a1ae", (40, 112), (99, 64), (87, 82))
            path(
                "33557488", (157, 141), (174, 79), (162, 163), (206, 185), (170, 176), (146, 204)
            )
            ln("85112f38", 1, (157, 65), (143, 131, 150, 184))
            pop()
    pop()
    tr(-bend * 13, 1 + 6 * bend + 1.6 * sin(i * 0.16), 1, roll)
    if host:
        misha_head(yaw, gaze, blink, smile, talk)
    elif chief:
        tr(0, 0, -1, 0, 1)
        chief_head(yaw, -gaze, blink)
        pop()
    else:
        max_head(yaw, gaze, blink, smile)
    pop()


class Ink:
    """Premultiplied Skia ink at the seat, depth tested against physical furniture."""

    def __init__(self):
        self.p = ctx.program(
            vertex_shader="""#version 330
        uniform mat4 vp;uniform vec3 origin;uniform float scale,yaw;
        out vec2 tc;
        void main(){
            tc=vec2(gl_VertexID%2,gl_VertexID/2);
            vec2 pt=(tc-vec2(.5,.25))*vec2(512.,704.)*scale;
            gl_Position=vp*vec4(origin+vec3(cos(yaw)*pt.x,-pt.y,-sin(yaw)*pt.x),1.);
        }""",
            fragment_shader="""#version 330
        uniform sampler2D face;in vec2 tc;out vec4 color;
        void main(){
           vec4 c=texture(face,tc);if(c.a<.42) discard;
           color=vec4(c.bgr/c.a,1./gl_FragCoord.w);
        }""",
        )
        self.tex = ctx.texture((1024, 1408), 4)
        self.p["face"].value = 4
        self.v = ctx.vertex_array(self.p, [])
        self.vao = self

        class Empty:
            def render(self):
                pass

        self.mask = Empty()

    def render(self):
        self.tex.use(4)
        self.p["vp"].write(main["vp"].read())
        self.v.render(gl.TRIANGLE_STRIP, vertices=4)

    def place(self, pt, scale, angle, *args):
        buf = np.zeros((1408, 1024, 4), "uint8")
        D.c = sk.Canvas(buf)
        D.c.scale(2, 2)
        D.c.translate(256, 176)
        costume(*args)
        D.c.flush()
        self.tex.write(buf)
        self.tex.build_mipmaps()
        self.p["origin"].value = tuple(pt)
        self.p["scale"].value = scale
        self.p["yaw"].value = angle
        queue.append((self, (0, 0, 0), I))


player = Ink()
