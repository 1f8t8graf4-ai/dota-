from cast import *
import art


@memo(None)
def city(ink, night, near):
    r = random.Random(301 + near)
    U = r.uniform
    art.init(2400, 1360)
    if not near:
        a, b = (
            ((16, 29, 60), (246, 149, 91))
            if night
            else ((92, 156, 215), (255, 237, 204))
        )
        for y in range(1360):
            art.R(
                0,
                y,
                2400,
                1,
                bytes(round(i + (j - i) * min(1, y / 881)) for i, j in zip(a, b)).hex(),
            )
        for i in range(45):
            art.E(U(0, 2400), U(150, 650), U(50, 340), U(1, 8), "23fff9dd")
        art.E(1725, 605, 91, 91, "ffeba9")
    for layer in range(2):
        x = -10
        while x < 2400:
            w = int(U(60, 144)) if near else int(U(40, 110))
            y = (
                int(U(750, 930) + layer * 124)
                if near
                else int(U(400, 683) + layer * 140)
            )
            if 960 < x < 1420:
                y += 180
            if not near and 620 < x < 805:
                y -= 192
            c = r.choice(
                ["253150", "434057", "2a3045", "484560"]
                if night
                else (
                    ["96b2c7", "a9bed1", "819ab1", "e5c7aa"]
                    if not near
                    else ["a1b5b9", "c4b498", "738da9", "e9d8bb"]
                )
            )
            art.R(x, y, w, 1360 - y, c)
            art.R(x, y, w * 0.18, 1360 - y, "290c2138")
            art.R(x, y, w, 4, "a3fff7db")
            art.R(x + w * 0.6, y - 19, 10, 19, c)
            if not near and w > 76:
                art.R(x + w * 0.68, y - 110, 2, 110, c)
                art.E(x + w * 0.68, y - 109, 2, 2, "ff5040")
            for j in range(y + 10, 1350, 22 if not near else 26):
                if not near:
                    art.R(x, j, w, 2, "4af4fbff")
                for i in range(x + 6, x + w - 8, 14 if not near else 19):
                    art.R(
                        i,
                        j,
                        8 if not near else 11,
                        12,
                        (
                            r.choice(["f6ad64", "ffe7ae", "89b8f5"])
                            if night and r.random() < 0.39
                            else "43213247"
                        ),
                    )
            if w > 75:
                art.R(x + w * 0.62, y, 4, 1360 - y, "60fff6d8")
            x += w + 2
    return art.tex()


def sky(ink, night=False):
    for near in (0, 1):
        box(
            0,
            45 - near * 12,
            -660 + near * 336,
            1490 - near * 584,
            844 - near * 330,
            1,
            "ffffff",
            6,
            tex=city(ink, night, near),
        )


def window(ink, night, wood=False):
    sky(ink, night)
    box(0, -48, -81, 890, 15, 76, "32242a", 1)
    box(0, -111, 0, 1800, 8, 1400, "52372d", 1)
    for x in range(-400, 401, 80):
        box(x + 40, 30, -106, 4, 310, 6, "27374b", 2)
        box(x + 41, 30, -102.8, 0.47, 309, 0.35, "ebdab5", 4)
    for y in [-31, 120]:
        box(0, y, -105, 820, 5, 7, "334456", 2)
    box(0, -37, -90, 820, 6, 36, "927051", 1)
    for j in range(13):
        box(0, 123 + j * 8, -83, 788, 7.8, 11, "c5b19d" if ink else "906249", 1)
    if not wood:
        for j in (-1, 1):
            box(122 * j, 23, -75, 41, 228, 42, "635247", 1)
            for offset in range(8):
                box(122 * j - 14 + offset * 4, 24, -53, 1.42, 203, 2, gold, 2)
    if wood:
        for i in range(18):
            with at(-234 + 10.2 * i, 32, -85, d=90):
                box(0, 0, 0, 225, 10, 6, "6f3a29" if i % 2 else "743f30", 1, 0.26)
        for y in [-5, 44, 90]:
            box(-137, y, -68, 158, 3, 33, "884e33", 1)
            box(-137, y - 2, -52, 158, 0.8, 0.76, "ffbd63", 4)
            for i in range(12):
                box(
                    -144 + i * 6,
                    y + 14,
                    -74,
                    5,
                    26 - (i % 3) * 3,
                    16,
                    ["43332f", "485363", "904732"][i % 3],
                    5,
                )
                box(-144 + i * 6, y + 8, -65, 5, 1.3, 1, gold, 2)
    for i in range(22):
        a = i * 2.39
        with at(89, 0, -49, a=degrees(a), b=27 + i % 6 * 7):
            tube((0, 0, 0), (0, 89, 0), 0.34, "456039")
            ball(0, 77, 0, 10, 41, 2, ["2f6035", "427743", "604f1e"][i % 3])
    ball(89, -25, -49, 48, 59, 48, "f5f0d7", 0, squircle)


def desk(ink, k, t, u):
    wood = "985936" if ink else "74381e"
    v = k == "v"
    for i in range(6):
        box(0, -3.1, 22.26 + 13 * i, 234, 6.21, 12.95, wood, 1, 0.09)
    box(0, -49, 90, 221, 87, 3, wood, 1)
    box(0, -9, 91.7, 218, 0.56, 0.45, gold, 2)
    box(0, 20, -21, 68, 87, 14, "522e22" if k == "b" else "212635", 5, 5)
    for y in range(0, 60, 10):
        box(0, y, -14, 59, 9.7, 3, "402d29" if k == "b" else "272d3a", 5, 1.42)
    for i in range(4):
        box(
            46,
            i * 0.71 + 0.31,
            46,
            22,
            0.68,
            29,
            ["45313a", "fbf2da", "244543", "fff2e1"][i],
            8,
            0.1,
        )
    with at(-51, 0, 43):
        tube((0, 0, 0), (0, 2, 0), 10, gold, 2)
        tube((0, 0, 0), (0, 30, 0), 1.2, gold, 2)
        ball(0, 30, 0, 29, 14, 15, "22503f", 5, squircle)
        ball(0, 25, 0, 27, 5, 14, "ffc985", 4)
        tube((9, 29, 2), (9, 17, 2), 0.12, gold, 2)
        ball(9, 17, 2, 1.1, 1.6, 1, gold, 2)
    for j in range(3):
        tube((52 + j, 2, 29), (47 + 6 * j, 19 + j, 29), 0.44, black, 2)
    tube((52, 0, 29), (52, 12, 29), 4.8, "222d3a", 5)
    if k == "x":
        with at(38, 0, 58, a=23):
            box(0, 0.61, 0, 34, 1, 16, metal, 2, 0.29)
            for i in range(-7, 8):
                for j in range(4):
                    box(i * 2, 1.3, -4 + j * 2, 1.84, 0.5, 1.71, black)
            with at(0, 11, 8, b=9):
                box(0, 0, 0, 34, 22, 0.86, "687888", 2, 0.36)
                box(0, 0, 0.49, 4, 4, 0.21, "ccd9dd", 2, 0.08)
        with at(-29, 0.1, 69, a=5):
            box(0, 1.7, 0, 19, 3.4, 8, "172536", 5, 0.58)
            box(0, 3.47, 0, 19, 0.14, 8, gold, 2)
            for j in range(3):
                tube((-7, 4.14, 2 * j - 2), (7, 4.14, 2 * j - 2), 0.53, "212226", 2)
    if k == "b":
        with at(-3, 0, 45 + 17 * u, a=9 - 8 * u, b=-90):
            box(0, 0, 0.4, 24, 30, 0.8, "221922", 5)
            box(0, 0, 0.83, 22, 27.5, 0.04, "ffffff", 8, tex=paper("sign"))
    else:
        with at(7, 0.5, 59, a=-7, b=-90):
            box(
                0,
                0,
                0,
                21,
                26.25,
                0.25,
                "ffffff",
                8,
                tex=paper("bank" if v else "file"),
            )
        tube((-8, 1, 56), (-13, 1, 69), 0.63, "222831", 2)


def office(ink, k, t, u, action=0, call=False):
    window(ink, k == "v", k != "b")
    desk(ink, k, t, action)
    man(k, t, ink, k == "b" or call, k == "v", call, action)


def tumbler(x, z, t):
    # horizontal meniscus and highlights, exposed amber fill
    with at(x, 0, z):
        tube((0, 0.24, 0), (0, 0.74, 0), 4.5, "b4a093", 2)
        tube((0, 0.74, 0), (0, 1.6, 0), 4.3, "68432c", 2)
        tube((0, 1.61, 0), (0, 5.1, 0), 4.22, "9a4016", 2)
        tube((0, 5.1, 0), (0, 5.19, 0), 4.23, "cc6f26", 2)
        for j in range(3):
            with at(
                1.7 * cos(j * 2.09),
                5.18 + 0.045 * cos(t * 5 + j),
                1.6 * sin(j * 2.09),
                a=j * 39,
                b=13,
                d=23,
            ):
                box(0, 0, 0, 1.77, 1.41, 1.8, "e5bd76", 2, 0.2)
        for i in range(32):
            a = i * pi / 16

            def pt(a, y):
                return (4.39 * cos(a), y, 4.39 * sin(a))

            for y in [10, 0.26, 5.18]:
                tube(pt(a, y), pt(a + pi / 16, y), 0.087, "ffeac9", 2, n=6)
            if i % 7 in (2, 3):
                tube(pt(a, 0), pt(a, 10), 0.063, "ffeac9", 2, n=6)


def bar(t, ink):
    r = random.Random(1)
    for i in range(55):
        with at(-270 + i * 10, 34, -112, d=90):
            box(0, 0, 0, 268, 9.87, 8, "63321f" if i % 3 else "77402b", 1, 0.21)
    for y in (4, 52, 100):
        box(0, y, -94, 444, 4, 26, "40241a", 1)
        box(0, y - 3, -82, 440, 1, 1, "ffab53", 4)
        for i in range(-15, 16):
            h = r.uniform(17, 26)
            x = i * 13
            col = r.choice(["2d452e", "1e343a", "8a4218", "542b22"])
            tube((x, y + 2, -94), (x, y + h, -94), 4.5, col, 2, squircle)
            tube((x, y + h * 0.89, -94), (x, y + h + 8, -94), 1.59, col, 2)
            tube((x, y + h + 6, -94), (x, y + h + 9, -94), 1.86, gold, 2)
            tube(
                (x, y + 6, -94),
                (x, y + 14, -94),
                4.61,
                r.choice(["efda9c", "713a22", "eadbbb"]),
            )
    for j in (-1, 1):
        x = j * 61
        tube((x, 160, -31), (x, 75, -31), 0.48, gold, 2)
        ball(x, 72, -31, 17, 17, 17, "ffb96a", 4)
        tube((x, 77, -31), (x, 81, -31), 5, gold, 2)
    box(0, 0, -160, 640, 520, 3, black)
    box(0, 11, -29, 174, 59, 18, "175251", 5, 6)
    for x in range(-80, 85, 11):
        box(x, 13, -20, 10.94, 51, 6, "174c49", 5, 2)
    tube((0, -5, 55), (0, 0, 55), 48, "79432e", 1, n=72)
    tube((0, -4, 55), (0, -3, 55), 48.5, gold, 2, n=72)
    tube((0, -80, 55), (0, -5, 55), 11, black, 2)
    box(0, -83, 0, 550, 6, 500, "422623", 1)
    man("m", t, ink, True, False, False, 0.45 + 0.36 * sin(t * 3))
    tumbler(-26, 56, t)
    with at(1, 0.27, 61, a=-12, b=-90):
        box(0, 0, 0, 24, 30, 0.5, "ffffff", 8, tex=paper("club"))
