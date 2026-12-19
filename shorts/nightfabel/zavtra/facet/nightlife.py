from design import *
from backdrop import art, MATCH, WALL_H, CROP, FOV
from booth import tavern


def circle(m, r, y, z, c, t=0.035, lum=6.4, x=0):
    a = np.linspace(0, 2 * pi, 33 if r < 0.5 else 97)[:, None, None]
    b = np.linspace(0, 2 * pi, 7)[None, :, None]
    radial = np.concatenate((np.cos(a), np.zeros_like(a), np.sin(a)), axis=2)
    normal = radial * np.cos(b) + [0, 1, 0] * np.sin(b)
    m.add([x, y, z] + radial * r + normal * t, normal, c, lum)


@memo(None)
def interior():
    hall, wood, lounge, ornament, barset = [Model() for _ in range(5)]
    hall.box((0, -0.2, -4), (24, 0.38, 34), "302742", m=4)
    hall.box((0, 11, -4), (24, 0.45, 35), "111321")
    hall.box((0, 5, -20), (24, 12, 0.5), "151525")
    rng = random.Random(9)
    for r in [3.2, 3.32, 4.76]:
        circle(hall, r, 0, -6, "ffc17b", 0.021)
    for side in (-1, 1):
        hall.box((side * 11, 5, -4), (0.5, 11, 34), "172033")
        hall.box((side * 8.15, 4.3, -4), (6, 0.51, 33), "151723", 0.12)
        hall.box((side * 5.13, 4.3, -4), (0.079, 0.093, 33), "ffc182", m=6)
        hall.box((side * 5.17, 5.63, -4), (0.07, 0.07, 33), "a57953", m=1)
        for j in range(29):
            hall.cyl(side * 5.2, 5, -19 + j * 1.1, 0.035, 1.27, "956c55", 1, 8)
        for j in range(6):
            z = 9 - j * 5.5
            hall.cyl(side * 7.9, 5.37, z, 0.51, 11, "171727", 0.87)
            for k in range(18):
                a = 2 * pi * k / 18
                wood.cyl(
                    side * 7.9 + 0.54 * cos(a),
                    5.37,
                    z + 0.54 * sin(a),
                    0.04,
                    10.64,
                    "b2764c" if k % 4 else "ffb369",
                    5.81 if k % 4 == 0 else 0.19,
                    7,
                )
            hall.box(
                (side * 10.55, 3, z), (0.14, 6, 0.22), "fa3b59" if side > 0 else "47dcef", m=6.2
            )
        for j in range(47):
            wood.box(
                (side * (2.25 + j * 0.17), 4.4, -19),
                (0.072, 9 + 1.6 * cos(j * 0.28), 0.25),
                "bd7745",
                m=3,
            )
        for j in range(14):
            hall.box(
                (side * 7.5, 0.16 * j, -11.8 - 0.37 * j), (4.32, 0.19, 0.38), "392e3c", 0.025
            )
            hall.box((side * 7.5, 0.16 * j, -11.6 - 0.37 * j), (4.26, 0.033, 0.02), "ffc477", m=6)
    barset.box((0, 1.01, -16), (10, 2, 1.86), "18161f", 0.09)
    barset.box((0, 2, -16), (10.2, 0.1, 2.1), "ffc96b", 0.04, 6.1)
    for j in range(42):
        barset.box((-4.88 + j * 0.236, 1, -15), (0.05, 1.85, 0.04), "84563c")
    for h in [2.4, 3.24, 4.08]:
        barset.box((0, h, -18), (9, 0.065, 0.75), "ffb866", m=6)
        for j in range(42):
            x = -4.25 + 0.203 * j
            barset.cyl(
                x,
                h + 0.24,
                -17.85,
                0.077,
                0.41,
                rng.choice(["fa9f31", "407f7f", "ffe2b7", "8d563a"]),
                0.5,
                8,
            )
            barset.cyl(x, h + 0.52, -17.85, 0.036, 0.19, "d3954a", 0.6, 8)
    # Floating lanterns, shoji lattice and a wave of cedar baffles.
    for j in range(43):
        x = (j - 21) * 0.414
        y = 8.67 + 0.88 * sin(x * 0.93)
        wood.box((x, y + 0.93, -3), (0.106, 0.56, 16), "8f4329", 0.026, R=rz(0.23 * cos(x)))
        wood.box((x, y + 0.653, -3), (0.044, 0.045, 16), "ffca85", m=6)
    for side in (-1, 1):
        for j in range(6):
            z = -14 + j * 3.86
            x = side * 5.87
            wood.box((x, 2.2, z), (0.11, 4, 3.8), "bb673a", m=5.43)
            for k in range(9):
                wood.box(
                    (x - side * 0.106, 2.2, z - 1.88 + 0.47 * k), (0.135, 4, 0.059), "47252a"
                )
            for k in range(6):
                wood.box((x - side * 0.11, 0.25 + 0.75 * k, z), (0.14, 0.08, 3.84), "48222a")
        for j in range(10):
            z = 4 - j * 2.15
            x = side * (3.71 + 0.36 * cos(j))
            y = 6.14 + sin(j * 1.49) * 0.63
            ornament.cyl(x, (y + 10.3) / 2, z, 0.015, 10.3 - y, "201723")
            ornament.ball((x, y, z), (0.42, 0.71, 0.42), "ff9954", m=5.32)
            for k in range(-5, 6):
                h = 0.114 * k
                circle(
                    ornament, 0.422 * sqrt(1 - (h / 0.71) ** 2), y + h, z, "893122", 0.012, 0.4, x
                )
            for k in [-1, 1]:
                ornament.cyl(x, y + 0.67 * k, z, 0.175, 0.1, "322232")
    for j in range(5):
        circle(ornament, 2.5 + 0.23 * j, 6.91 + j * 0.185, -6, "ffc878", 0.033, 5.59)
    # Continuous curved banquette. Two radii keep the inside edge seam aligned.
    for j in range(52):
        a = (j - 25.5) * 0.056
        for radius, y, w, d, h, c in [
            (2.55, 0.16, 0.154, 1.51, 0.21, "181820"),
            (2.57, 0.289, 0.152, 1.57, 0.051, "d8ad67"),
            (3.21, 0.96, 0.197, 0.29, 1.34, "185052"),
            (3.04, 1.15, 0.171, 0.29, 0.88, "347376"),
        ]:
            lounge.box(
                (radius * sin(a), y, radius * cos(a)), (w, h, d), c, 0.058, m=0.23, R=ry(a)
            )
        if j % 2 == 0:
            lounge.box(
                (2.855 * sin(a), 1.136, 2.855 * cos(a)),
                (0.314, 0.93, 0.256),
                "236266",
                0.124,
                R=ry(a) @ rx(0.141),
            )
    for j in range(9):
        a = (j - 4) * 0.305
        lounge.box(
            (2.35 * sin(a), 0.527, 2.35 * cos(a)), (0.775, 0.429, 1.24), "367276", 0.15, R=ry(a)
        )
        if j in [0, 1, 5, 7]:
            lounge.box(
                (2.316 * sin(a), 1.04, 2.316 * cos(a)),
                (0.761, 0.751, 0.284),
                "c1824d" if j % 2 else "dec6a4",
                0.141,
                R=ry(a) @ rx(0.36) @ rz(0.15 * (-1) ** j),
            )
    for x, z, r in [(0, 0.25, 0.918), (0.99, -0.48, 0.46)]:
        lounge.cyl(x, 0.692, z, r, 0.082, "e3ccb1", 0.68)
        lounge.cyl(x, 0.634, z, r * 1.01, 0.04, "e3b878", 1)
        lounge.cyl(x, 0.31, z, r * 0.36, 0.64, "886744", 1)
        lounge.cyl(x, 0.84, z, 0.134, 0.21, "ffbb64", 6.3)
        lounge.cyl(x + 0.28, 0.878, z, 0.06, 0.31, "a26c37", 1)
    return hall, wood, lounge, ornament, barset


@memo(None)
def doors():
    # Paired lacquer doors, with one continuous brass medallion across the seam.
    leaves = []
    for side in (-1, 1):
        m = Model()
        m.box((side * 1.5, 2.5, 0), (3, 5.5, 0.14), "202838", 0.025)
        for j in range(32):
            x = side * (0.06 + 0.09 * j)
            m.box((x, 2.5, 0.07), (0.061, 5.45, 0.04), "53352e", 0.012)
        for x in [0.026, 0.91, 0.97]:
            m.box((side * x, 2.5, 0.1), (0.013, 5.5, 0.03), "f3b062", m=5.35)
        for r in [0.77, 0.72, 0.635]:
            for j in range(36):

                def point(k):
                    a = k * pi / 36
                    return (side * r * sin(a), 2.46 + r * cos(a), 0.134)

                m.tube(point(j), point(j + 1), 0.012, "ffbf6a", 5.27, N=6)
        m.box((side * 0.136, 2.45, 0.18), (0.044, 0.85, 0.13), "dcac62", 0.019, 1)
        leaves.append(m)
    return leaves


def floor(i):
    entrance = doors() if i < 938 else None
    a, b, d, f, g = interior()
    panel = art()
    one = E(i, 944, 979)
    two = E(i, 977, 1000)
    three = E(i, 995, 1039)
    four = E(i, 1034, 1074)
    eye = mix([-0.2, 6.32, 1.7], [-2.8, 4.87, 8.35], one)
    eye = mix(eye, [-1.39, 2.73, 5.49], two)
    eye = mix(eye, [3.2, 2.31, 7.48], three)
    eye = mix(eye, [0.18, 4.09, 10.08], four)
    eye[0] += 0.53 * sin(i * 0.036)
    focus = mix([0, 0, -6], [0, 2.34, -7], one)
    focus = mix(focus, [-2.53, 0.81, 0.21], two)
    focus = mix(focus, [0, 5.13, -6], three)
    focus = mix(focus, [0, 3.65, -6], four)
    enter = E(i, 918, 948)
    eye = mix([0, 2.46, 11.48], eye, enter)
    focus = mix([0, 2.46, -6], focus, enter)
    # Aim first, then travel exponentially so the printed image occupies
    # precisely the same fraction of the frame on both sides of MATCH.
    aim = E(i, 1079, 1097)
    fly = E(i, 1080, MATCH)
    target = np.array([0, 6.84, -18.478])
    focus = mix(focus, target, aim)
    dist = WALL_H * CROP / (2 * math.tan(pi * FOV / 360))
    eye = target + (eye - target) * (dist / (eye[2] - target[2])) ** fly
    eye[:2] = mix(eye[:2], target[:2], aim)
    angle = 72 + enter * (4 - 11 * two + 6 * three)
    begin(eye, focus, angle + (FOV - angle) * fly, 1, 0.065 * sin(i * 0.071) * enter * (1 - aim))
    main["time"].value = i / 30
    main["ignite"].value = (0.69 + 0.14 * sin(i * 0.244)) * E(i, 962, 999) * (1 - fly) + fly
    draw(a)
    if entrance:
        for side, leaf in zip((-1, 1), entrance):
            draw(leaf, [side * 3.3 * E(i, 914, 938), 0, 8.48])
    if i >= 963:
        draw(g, [0, -5 * (1 - E(i, 963, 994)), 0])
    for j, (x, z, angle) in enumerate(
        [
            (-3.11, 0.03, 2.06),
            (3.8, 0.74, 4.14),
            (-6.47, -5, -1.62),
            (6.47, -5, 1.65),
            (-5.65, -11.45, -1.13),
            (5.65, -11.45, 1.16),
        ]
    ):
        u = E(i, 969 + 2 * j, 984 + 2 * j)
        if u > 0:
            draw(
                d,
                [x + (4 if x > 0 else -4) * (1 - u), 0.04, z],
                ry(angle) @ np.diag([0.77, u * 0.86, 0.8]),
            )
    u = E(i, 1009, 1036)
    if u:
        draw(b, [0, 11 * (1 - u), 0])
        draw(panel, [0, 6.84 + 7 * (1 - E(i, 1019, 1035)), -18.48])
        draw(f, [0, 11 * (1 - u), 0])
    im = finish(6, 2.85 + 9 * E(i, 916, 925) if i < 925 else None)
    if 916 < i < 983:
        t = 1 - E(i, 916, 938) + E(i, 962, 983)
        mono = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        im = cv2.addWeighted(mono, 0.73 * (1 - t), im, 0.27 + 0.73 * t, 0)
    bg(im)
    atmosphere = E(i, 919, 943) * (1 - E(i, 1075, 1092))
    if atmosphere > 0:
        fade(atmosphere)
        glow(162 + 130 * sin(i * 0.068), 330, 224, "6f65ff", 0.15)
        particles(i)
        for side in (-1, 1):
            x = 270 + side * 209
            u = 270 + 222 * sin(i * 0.112 + side * 2)
            path(
                gr(x, 162, u, 606, "66b6d2ff" if side < 0 else "55ffc987", "00ffebbe"),
                (x, 162),
                (u - 58, 606),
                (u + 58, 606),
            )
            glow(x, 162, 94, ice if side < 0 else gold, 0.49)
        pop()
    if 936 < i < 976:
        fade(E(i, 936, 946) * (1 - E(i, 966, 976)))
        txt("VOODOO    /    МОНТАЖ", 270, 602, 18, white)
        pop()
    if 982 <= i < 1010:
        fade(E(i, 982, 991) * (1 - E(i, 1003, 1010)))
        for j, (x, y, city, price) in enumerate(
            [(148, 359, "MILANO", "2 850 €"), (367, 418, "ROMA", "3 400 €")]
        ):
            tr(x + 9 * sin(i * 0.112), y, 0.76, -6 + 11 * j)
            ln("d2a65e", 1, (0, 35), (16, 108))
            el(16, 108, 4, 4, gold)
            rect(-81, -44, 162, 88, "efe0c3", 3)
            rect(-81, -44, 162, 88, "e2b568", 6, 1)
            txt(city, 0, -18, 17, "542e26")
            txt(price, 0, 13, 26, ink)
            pop()
        pop()
    elif 1013 < i < 1046:
        fade(E(i, 1013, 1020) * (1 - E(i, 1039, 1046)))
        rect(0, 522, 540, 185, gr(0, 522, 0, 707, "00050911", "cb050911", "00050911"))
        el(135, 617, 12, 12, "ef5037")
        txt("ТОКИО", 165, 617, 25, white, 120, 0)
        txt("ДИЗАЙН СВЕТА", 280, 618, 18, gold, 172, 0)
        pop()
    elif 1046 < i < 1087:
        fade(E(i, 1046, 1054) * (1 - E(i, 1082, 1087)))
        tr(270, 618, 0.83 + 0.17 * ramp(i, 1046, 1069))
        rect(-332, -152, 664, 268, gr(0, -152, 0, 116, "00060913", "e3060913", "00060913"))
        txt("И Н В Е С Т И Ц И И", 0, -60, 16, white)
        s = num(round(2000 * E(i, 1046, 1069)) * 1000) + ("+ $" if i >= 1069 else " $")
        for j in range(4, -1, -1):
            txt(s, 0, j, 60, "5b251b" if j else "ffe7a4", 465)
        glow(0, 0, 290, gold, 0.2, 85)
        pop()
        pop()


def club(i):
    if i < 902 or i >= MATCH:
        tavern(i)
    elif i < 914:
        # Track behind the jamb into the closed double doors.
        tavern(i)
        bar = out()
        floor(i)
        hall = out()
        x = round(W * (1 - E(i, 901, 914)))
        bar[:, x:] = hall[:, : W - x]
        bg(bar)
        rect(x / 2 - 26, 0, 26, 960, gr(x / 2 - 26, 0, x / 2, 0, "00060b14", "ed060b14"))
    else:
        floor(i)
