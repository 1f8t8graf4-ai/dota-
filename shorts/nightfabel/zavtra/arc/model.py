"""A cutaway club on a drawing. All heights, furniture and lights use the same camera."""

from base import *


def model(i):
    lift = S(i, 943, 965) * (1 - S(i, 1033, 1056))
    seat = S(i, 972, 988) * (1 - S(i, 1031, 1054))
    lit = S(i, 1007, 1026) * (1 - S(i, 1035, 1055))
    a = -0.32 + 0.54 * S(i, 935, 1046)
    sy = 0.77 - 0.33 * S(i, 943, 1005) + 0.39 * S(i, 1026, 1056)
    cy = math.sqrt(1 - sy**2)
    zoom = (
        0.76 + 0.35 * S(i, 924, 978) + 0.035 * S(i, 978, 1007) - 0.45 * S(i, 1023, 1059)
    )
    origin = 770 - 302 * S(i, 913, 951) + 58 * S(i, 985, 1019) - 90 * S(i, 1025, 1059)
    ca, sa = cos(a), sin(a)

    def p(x, y, h=0):
        u = ca * x - sa * y
        w = sa * x + ca * y
        k = zoom / (1 - (cy * w + sy * h) / 1190)
        return 270 + k * u, origin + k * (sy * w - cy * h)

    def plane():
        tr()
        d.g.concat(
            sk.Matrix.MakeAll(
                zoom * ca - 270 * cy * sa / 1190,
                -zoom * sa - 270 * cy * ca / 1190,
                270,
                zoom * sy * sa - origin * cy * sa / 1190,
                zoom * sy * ca - origin * cy * ca / 1190,
                origin,
                -cy * sa / 1190,
                -cy * ca / 1190,
                1,
            )
        )

    plane()
    roll = S(i, 896, 935)
    edge = -245 + roll * 505
    glow(0, -236 + roll * 251, 320, 45 + roll * 292, "070815", 212)
    box(-248, -250, 496, edge + 258, "08111e", 3)
    box(
        -248,
        -250,
        496,
        edge + 250,
        linear(-214, -240, 180, 167, "246273", "10384e", "0e233a"),
        2,
    )
    for n in range(-230, 240, 15):
        line(n, -246, n, edge, "307ec8d4", 0.65)
        if n < edge:
            line(-243, n, 243, n, "307ec8d4", 0.65)
    tr()
    d.clip(-240, -247, 480, edge + 247)
    for j in [0, 5]:
        box(-218 + j, -210 + j, 436 - 2 * j, 391 - 2 * j, "95d3e2d9", 2, 1.1)
    for r in [63, 70, 89]:
        el(0, 20, r, r, "99f8ce90", 1.25)
    for x in [-170, 170]:
        for y in [-71, 33, 133]:
            box(x - 34, y - 35, 68, 70, "709be4ee", 9, 1)
    text("VOODOO", 0, -110, 28, "eac687", 640, "Unbounded", 4)
    text("МОСКВА    /    ПЛАН ЗАЛА", 0, 215, 12, "eab876", 660, sp=2)
    back()
    if roll < 1:
        box(
            -252,
            edge - 32,
            504,
            40,
            grad(edge - 32, edge + 8, "723921", "eed5a9", "fff0c8", "a97759", "352e36"),
            4,
        )
    back()
    if lift <= 0:
        return

    def prism(x, y, w, b, z, h, colors, rad=3):
        q = []
        for u, vv, theta in [
            (w / 2 - rad, b / 2 - rad, 0),
            (-w / 2 + rad, b / 2 - rad, pi / 2),
            (-w / 2 + rad, -b / 2 + rad, pi),
            (w / 2 - rad, -b / 2 + rad, pi * 1.5),
        ]:
            for j in range(5):
                ang = theta + j * pi / 8
                q.append((x + u + rad * cos(ang), y + vv + rad * sin(ang)))
        lo = [p(*b0, z) for b0 in q]
        hi = [p(*b0, z + h) for b0 in q]
        for j in range(len(q)):
            if hi[j][0] < hi[j - 1][0]:
                seg(
                    colors[0 if j > 1 and j < 9 else 1],
                    0,
                    lo[j - 1],
                    lo[j],
                    hi[j],
                    hi[j - 1],
                )
        seg(linear(*hi[11], *hi[1], colors[2], colors[3]), 0, *hi)
        seg("b8ffcf8b", 0.72, *hi[:10])

    def rail(x, y, z, X, Y, Z, c, w=1):
        seg(c, w, p(x, y, z), p(X, Y, Z))

    # Bronze back bar and mirror with fluted verticals.
    for j in range(31):
        x = j * 13 - 195
        rail(
            x,
            -178,
            0,
            x,
            -178,
            (94 + 30 * cos(x * 0.028)) * lift,
            "462433" if j % 2 else "713138",
            13 * zoom,
        )
        rail(
            x - 5,
            -178,
            0,
            x - 5,
            -178,
            (94 + 30 * cos(x * 0.028)) * lift,
            "e99e56",
            1.2,
        )
    for z in [33, 62]:
        rail(-175, -171, z * lift, 175, -171, z * lift, "ffcf7e", 2.4)
        for j in range(27):
            x = -166 + j * 12.7
            h = z + 8 + 4 * sin(j * 9)
            rail(
                x,
                -168,
                z * lift,
                x,
                -168,
                h * lift,
                ["23545d", "aa542f", "563048"][j % 3],
                6,
            )
            rail(x, -168, h * lift, x, -168, (h + 4) * lift, "f9c57b", 1.7)
    prism(0, -113, 309, 46, 0, 45 * lift, ("7c3a32", "3d2330", "d9a968", "2c1822"), 14)
    for x in range(-136, 137, 8):
        rail(x, -90, 0, x, -90, 44 * lift, "cb864c", 1)
    prism(
        0,
        -113,
        320,
        53,
        45 * lift,
        5 * lift,
        ("ffbc6c", "e69249", "714442", "251e31"),
        15,
    )
    for x in range(-100, 101, 50):
        rail(x, -54, 0, x, -54, 29 * lift, "d8a464", 3)
        prism(
            x,
            -54,
            28,
            28,
            29 * lift,
            6 * lift,
            ("532332", "652136", "e77851", "76233b"),
            13,
        )
    for s in (-1, 1):
        for y in [-20, 100]:
            x = 149 * s
            H = seat * (0.72 + 0.28 * S(i, 979 + y * 0.04, 994 + y * 0.04))
            if H < 0.01:
                continue
            plane()
            glow(x + 6, y + 6, 76, 80, "050b16", 233)
            back()
            leather = (
                ("71333b", "482131", "ea965b", "913c39")
                if y > 0
                else ("5e2233", "32172a", "bd5050", "792039")
            )
            prism(x, y, 78, 94, 0, 12 * H, ("301927", "141427", "99594a", "2e1b25"), 12)
            prism(x, y, 80, 93, 12 * H, 19 * H, leather, 15)
            prism(x + s * 32, y, 19, 96, 23 * H, 43 * H, leather, 9)
            for k in (-1, 1):
                prism(x, y + k * 39, 78, 17, 20 * H, 28 * H, leather, 8)
            for k in range(-2, 3):
                rail(
                    x + s * 22,
                    y + k * 11,
                    34 * H,
                    x + s * 22,
                    y + k * 11,
                    62 * H,
                    "a26246",
                    1,
                )
            tx = x - s * 67
            rail(tx, y, 0, tx, y, 29 * H, "cca661", 4)
            prism(
                tx,
                y,
                42,
                42,
                29 * H,
                3 * H,
                ("e4ac65", "986650", "714942", "281e28"),
                20,
            )
    if lit:
        # Folded fan of individually hinged luminous blades over the central floor.
        for j in range(3):
            ang = j * 2 * pi / 3
            rail(
                104 * cos(ang),
                104 * sin(ang) + 19,
                0,
                104 * cos(ang),
                104 * sin(ang) + 19,
                174 * lit,
                "9fce9965",
                1.3,
            )
        for j in range(32):
            a0 = j * pi / 16 + i * 0.011
            h = (167 + 19 * sin(3 * a0)) * lit

            def blade(r, a, z):
                return p(r * cos(a), r * sin(a) + 19, z)

            r = 111 * lit
            A, B, C, D = (
                blade(14, a0, h + 16),
                blade(r, a0, h),
                blade(r, a0 + 0.18, h + 11),
                blade(14, a0 + 0.18, h + 20),
            )
            seg(linear(*A, *C, "9e4634", "ffb85d", "fff1ae"), 0, A, B, C, D)
            seg("fff3c9", 1.25, A, B)
            if j % 4 == 0:
                glow(*B, 43, 48, "ffad4b", int(120 * lit))
        glow(*p(0, 19, 164 * lit), 215, 153, "ffa348", int(85 * lit))
        glow(*p(0, 19), 154, 93, "ff9044", int(115 * lit))
