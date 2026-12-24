from inserts import *


def hall(u, ink):
    # Moving above the aisle, then passing below the gallery to the framed sun.
    t = ease(0.03 + u * 0.96)
    end = ease((u - 0.64) / 0.36)
    x = (-98 if ink else 156) * sin(u * pi * 1.77) * (1 - end)
    z = 1260 - 930 * t - 644 * end
    y = 356 - 205 * ease(u * 1.89) + 76 * end
    cam(
        (x, y, z),
        (-x * 0.15, 50 + 228 * t, -324 - 240 * end),
        77 - 24 * end,
        (-0.25, 1, 0.8),
        1640,
    )
    box(0, 290, -627, 1510, 900, 20, "232236", 3)
    box(0, 278, -593, 326, 237, 15, black, 5, 4)
    box(0, 278, -581, 316, 228, 11, gold, 2, 2)
    box(0, 278, -574, 303, 213, 3, "ffffff", 6, tex=paper("sun"))
    box(0, -15, 415, 1500, 25, 2400, "291a20", 1)
    for i in range(-10, 11):
        for j in range(6):
            with at(i * 66, 0, -410 + j * 366 + (i % 2) * 101, a=90):
                box(
                    0,
                    -2,
                    0,
                    365,
                    4,
                    65.6,
                    ["432124", "4b2723", "65372c"][(i + j * 2) % 3],
                    1,
                )
    for x in (-291, -274, 274, 291):
        box(x, 0.1, 345, 2, 0.6, 1830, gold, 2)
    for l in [-1, 1]:
        box(l * 668, 320, 350, 18, 745, 2160, "512624", 1)
        for j in range(-5, 12):
            z = j * 117
            box(l * 590, 330, z, 30, 670, 47, "26212a", 2)
            for x in (565, 602):
                box(l * x, 268, z - 12, 9, 455, 8, "ffb454" if l > 0 else "87e3ff", 4)
        box(l * 477, 258, 375, 326, 35, 1940, "583226", 1)
        box(l * 311, 242, 375, 5, 5, 1940, "ffbc66", 4)
        for h in (292, 340):
            box(l * 312, h, 380, 6, 6, 1920, gold, 2)
        for j in range(40):
            box(l * 312, 306, -500 + j * 47, 3, 72, 3, gold, 2)
        for j in range(5):
            z = -212 + 291 * j
            with at(l * 357, 0, z, a=-90 * l + 4):
                if u < 0.09 + (0.018 * j):
                    continue
                with at(y=136 * (1 - ease((u - 0.09 - j * 0.018) * 11))):
                    box(0, 26, 0, 234, 41, 95, "5f2228", 3, 12)
                    for n in range(-3, 4):
                        box(n * 32, 71, -42, 31.7, 95, 24, "a33b37", 3, 10)
                        box(n * 32, 47, 6, 31.9, 17, 82, "bf4540", 3, 5)
                    box(0, 15, 41, 219, 3, 2, gold, 2)
                    tube((0, 0, 133), (0, 56, 133), 8.6, gold, 2)
                    tube((0, 55, 133), (0, 63, 133), 52, "764029", 1, n=36)
                    tube((0, 60, 133), (0, 61, 133), 52.5, gold, 2, n=36)
                    tube((0, 63, 133), (0, 85, 133), 7, "ffc264", 4)
                    for s in (-1, 1):
                        tube((s * 24, 63, 133), (s * 24, 74, 133), 4, "744727", 2)
    for j in range(5):
        z = -265 + j * 315
        for n in range(16):
            a = n * pi / 8
            x = 151 * cos(a)
            d = z + 81 * sin(a)
            tube((x, 840, d), (x, 435, d), 1, gold, 2, n=5)
            tube(
                (x, 428 + 32 * cos(a * 3), d),
                (x, 536, d),
                7,
                "ffb557" if u > 0.34 else "50353b",
                4 if u > 0.34 else 2,
            )
    for l in [-1, 1]:
        box(l * 259, 61, -452, 192, 122, 91, "622f24", 1)
        box(l * 259, 125, -452, 209, 8, 105, gold, 2)
        for i in range(14):
            box(l * (169 + 14 * i), 61, -404, 3, 109, 3, "ffac60", 4)
            x = l * (168 + i * 13)
            tube(
                (x, 129, -444),
                (x, 150 + 10 * sin(i), -444),
                5.2,
                ["4d2234", "266453", "c17c36"][i % 3],
                2,
            )
    for k in range(-4, 6):
        for l in (-1, 1):
            tube((l * 333, 346, k * 171), (l * 333, 423, k * 171), 2.2, gold, 2)
            ball(l * 333, 426, k * 171, 27, 27, 27, "feb561", 4, sphere, 12)
    return render(ink, (1, 0.69, 0.52), (0.53, 0.56, 0.81), (0.14, 0.08, 0.14), 3400)


def car(col, hero=False):
    # Contact in the puddle travels with the chassis.
    ball(0, -0.52, 0, 172, 1.08, 380, "20202e", 6, squircle, 24)
    for j in (-1, 1):
        for l in (-1, 1):
            ball(j * 86, -0.18, l * 134, 26, 1.15, 44, "11131f", 6)
    box(0, 45, 0, 188, 28, 426, "101420", 5, 11)
    box(0, 71, 0, 188, 53, 435, col, 2, 16)
    box(0, 108, -11, 159, 71, 251, "182a3e", 2, 27)
    box(0, 142, -6, 140, 8, 187, col, 2, 3)
    for j in (-1, 1):
        for l in (-1, 1):
            tube((j * 76, 34, l * 134), (j * 97, 34, l * 134), 34, "0c111a", 5, n=28)
            tube((j * 97, 34, l * 134), (j * 98, 34, l * 134), 21, "727988", 2, n=16)
            tube((j * 69, 136, l * 66), (j * 81, 85, l * 138), 4, col, 2)
        box(j * 66, 80, 216, 49, 12, 8, "ff2019", 4, 3)
        box(j * 62, 81, 221, 31, 2, 1, "ff8350", 4)
        box(j * 65, 74, -216, 42, 12, 8, "ffe7ae", 4, 3)
        box(j * 94, 105, -75, 25, 12, 18, col, 2, 5)
    box(0, 57, 218, 49, 13, 2, "eee4cb")
    for i in range(7):
        box(-18 + i * 5, 57, 219.2, 2, 7, 0.6, "283333")
    if hero:
        box(0, 104, 121, 45, 2, 4, "ff4731", 4)


def road(t, ink):
    r = random.Random(878)
    cam(
        (
            (-101 + 157 * t) if not ink else (155 - 140 * t),
            92 + (448 if not ink else 213) * ease(t),
            690 + 230 * t,
        ),
        (0, 84 + 118 * t, -460 * t),
        56,
        (0.4, 1, -0.35),
        2700,
    )
    skyz = -8600
    box(0, 1500, skyz, 13200, 7400, 1, "ffffff", 6, tex=city(ink, True, 0))
    box(0, -14, -3000, 3500, 26, 10600, "33364a", 2)
    for j in range(7):
        x = (j - 3) * 310 + 155
        for i in range(10):
            z = 1550 - ((i * 868 + 432 - 3284 * t) % 8680)
            box(x, 0, z, 9, 1, 310, "c7c7b9")
    for l in (-1, 1):
        for j in range(10):
            z = 1760 - ((j * 983 + 643 - 3284 * t) % 9830)
            with at(l * 1250, 0, z, a=-l * 90):
                h = r.uniform(1320, 2750)
                box(
                    0, h * 0.5, -270, 964, h, 530, ["6b4244", "554453", "334058"][j % 3]
                )
                for i in range(-3, 4):
                    box(
                        i * 134,
                        123,
                        3,
                        114,
                        208,
                        13,
                        "ffbb66" if i % 2 else "b67242",
                        4,
                    )
                    for k in range(11):
                        box(
                            i * 134,
                            375 + 154 * k,
                            1,
                            66,
                            95,
                            10,
                            r.choice(["fbb466", "6784b1", "21304a", "29344d"]),
                            4 if r.random() > 0.58 else 0,
                        )
                box(0, 244, 20, 956, 13, 41, "ffc791", 4)
                box(0, 12, 139, 978, 23, 294, "545461")
                box(0, 302, 210, 10, 604, 10, "262633", 2)
                box(0, 602, 280, 10, 10, 150, "35374a", 2)
                box(0, 593, 347, 31, 6, 40, "ffdf94", 4)
    for i in [-2, -1, 1, 2]:
        for j in range(4):
            z = 610 - ((j * 1701 + i * 313) % 6804) + (790 if abs(i) == 1 else 1260) * t
            with at(310 * i, 0, z):
                car(r.choice(["526780", "c98532", "75271e", "adb3b1"]))
    with at(22 * sin(t * 4), 0, -138 * t * t):
        car("202a3b", True)
    return render(ink, (1, 0.68, 0.5), (0.48, 0.62, 0.94), (0.22, 0.27, 0.39), 11000)


def lake(u, ink, dead):
    r = random.Random(6)
    y = (2110 if ink else 1870) - 810 * ease(u) if not dead else 1320 - 1070 * ease(u)
    cam(
        (
            (
                300 * sin(2 * u) * (1 - ease(u))
                if dead
                else (0 if ink else 210 * sin(u * 3))
            ),
            y,
            62 + 892 * u,
        ),
        (0, 80 * ease(u) if dead else 0, 493 * ease(u) if dead else 0),
        49,
        (-0.6, 0.88, -0.36),
        2300,
    )
    box(0, -23, 0, 9000, 42, 9000, "303723" if dead else "7da657", 3)
    tube((0, -2, 0), (0, 0, 0), 457, "686762" if not dead else "504938", n=84)
    tube((0, 0, 0), (0, 1, 0), 407, "b9c68a" if not dead else "625738", n=84)
    tube((0, 1, 0), (0, 2, 0), 290, "378bad" if not dead else "494e30", 2, n=88)
    for j in range(60):
        a = r.uniform(-186, 186)
        z = r.uniform(-186, 186)
        box(a, 2.1, z, 35 + 23 * sin(j), 0.13, 1.3, "a6d8d2" if not dead else "798356")
    for j in range(24):
        with at(a=15 * j):
            box(0, 0.15, 431, 46, 0.24, 2, "fbf3d9" if not dead else "786b57")
            if not dead:
                for z in [352, 540]:
                    box(0, 24, z, 76, 45, 55, "fff3d4")
                    for x in (-35, 35):
                        box(x, 23, z + 29, 4, 47, 3, "efe4ca")
                    box(0, 4, z - 42, 55, 2, 21, "63ccd9")
                    box(0, 49, z, 83, 9, 63, ["584840", "324854", "ad5239"][j % 3])
                    for x in (-21, 0, 21):
                        box(x, 25, z + 28, 12, 20, 1, "295169")
                    box(0, 1, z + 49, 27, 2, 43, "eedebe")
            for n in range(9):
                x = r.uniform(-86, 86)
                z = r.uniform(593, 1112)
                if dead and j in (0, 1, 23):
                    z += 600
                tube(
                    (x, 0, z),
                    (x, 119, z),
                    r.uniform(29, 53),
                    "345230" if not dead else "383722",
                    shape=((-1, 0), (-0.98, 1), (1, 0)),
                    n=7,
                )
            if dead:
                box(0, 52, 471, 5, 102, 5, "34312b", 2)
                for h in (30, 50, 70, 90):
                    box(0, h, 469, 132, 2, 2, "362f28", 2)
                for i in range(3):
                    x = r.uniform(-54, 54)
                    z = r.uniform(300, 394)
                    tube((x, 0, z), (x, 36, z), 12, "8f4126", 2)
                    tube((x, 16, z), (x, 26, z), 12.4, "dea834")
    if dead:
        with at(0, 84, 493, a=13, b=-25):
            box(0, 0, 0, 216, 116, 7, "322d24", 2)
            box(0, 0, 4, 211, 111, 2, "e6b246")
            box(0, 0, 6, 206, 106, 2, "ffffff", 6, tex=warning())
    return render(ink, (1, 0.94, 0.8), (0.74, 0.87, 1), (0.62, 0.67, 0.68), 5400)


@memo(None)
def warning():
    init(792, 400, "e5b249")
    R(12, 12, 768, 376, "2b221c", 5, 7)
    P("2b2419", (396, 36), (478, 166), (314, 166))
    R(388, 78, 16, 51, "efb132", 6)
    E(396, 145, 9, 9, "efb132")
    center("ХИМИЧЕСКИЙ ПОЛИГОН", 252, 51, "251918")
    center("СТРОИТЬ ЗАПРЕЩЕНО", 332, 39, "50251b")
    return tex()
