"""Rain on a side street facing a T junction. Perspective coordinates in 540x960."""

from rain import *
import rain as g
from PIL import ImageFont
from subtitles import save
import sys

VAN = 219
BASE = 415


def begin(img):
    global C
    g.C = C = Canvas(img)


def disk(x, y, r, colour, power):
    glow(x, y, r, colour, power)


def text(s, x, y, size, color, anchor=0.5):
    f = skia.Font(typeface, size * K)
    C.c.drawString(s, x * K - f.measureText(s) * anchor, y * K, f, C.paint(color))


def far():
    # Open sky framed by two blocks of unequal height
    rect(grad(0, 421, "101b31", "2b3d5a", "86606a"), 0, 0, 540, 421)
    rng = random.Random(22)
    for i in range(19):
        x = rng.uniform(100, 385)
        y = rng.uniform(43, 274)
        oval("0cbea293", x, y, rng.uniform(29, 125), rng.uniform(1, 7))
    for j in range(12):
        x = 60 + j * 31
        y = rng.randrange(233, 316)
        rect("424459", x, y, x + 42, 443)
        for k in range(9):
            rect(
                rng.choice(["64616d", "afa088", "383f4e"]),
                x + 7 * (k % 4) + 5,
                y + 6 + k // 4 * 12,
                x + 7 * (k % 4) + 8,
                y + 12 + k // 4 * 12,
            )
    # transverse facade and a roofline, visible in the gap across the crosswalk
    rect(grad(282, 449, "535166", "51434c", "433444"), 72, 289, 384, 445)
    draw("33364a", (67, 290), (99, 262), (351, 262), (390, 290))
    for x in [125, 183, 303, 367]:
        rect("363547", x, 249, x + 11, 284)
    for y in [288, 294, 391, 398]:
        seg("292b41", 68, y, 389, y, 4)
        seg("948076", 68, y + 1, 389, y + 1, 1.3)
    for x in range(84, 373, 23):
        if 191 < x < 249:
            continue
        for y in range(301, 391, 31):
            c = rng.choice(["35374a", "30374a", "c58a60", "514954", "be896b", "727c8a"])
            rect("302b39", x, y, x + 13, y + 22)
            rect(c, x + 1, y + 1, x + 12, y + 20)
            seg("463546", x + 6, y, x + 6, y + 20, 1)
            seg("292736", x - 1, y + 22, x + 14, y + 22, 2)
        rect("282739", x, 410, x + 16, 441)
        rect("98755d", x + 1, 415, x + 15, 433)
    rect("494151", 192, 278, 250, 443)
    draw("2e3348", (179, 280), (221, 246), (263, 280))
    draw("937566", (180, 280), (221, 246), (262, 280), w=2)
    for x in (194, 243):
        rect("695560", x, 281, x + 6, 443)
        seg("978277", x, 282, x, 437, 0.96)
    oval("292938", 221, 307, 16, 16)
    oval("e7bf89", 221, 307, 12.5, 12.5)
    for i in range(12):
        a = i * pi / 6
        seg(
            "624344",
            221 + 9 * cos(a),
            307 + 9 * sin(a),
            221 + 11 * cos(a),
            307 + 11 * sin(a),
            1.1,
        )
    seg("352f40", 221, 307, 225, 300, 1.5)
    seg("352f40", 221, 307, 214, 311, 1)
    glow(220, 307, 44, "ec9450", 50)
    for x in (206, 228):
        rect("302e3c", x, 333, x + 11, 376)
        rect("a47659", x + 1, 337, x + 10, 373)
    draw("1e2334", (204, 445), (204, 412), (221, 383, 238, 412), (238, 445))
    rect("533e41", 205, 428, 237, 444)
    glow(218, 419, 109, "d9906e", 62)
    for i in range(7):
        x = 114 + i * 32
        rect("353544", x, 431, x + 2, 446)
    # overhead wire bows
    for y in [75, 187, 209]:
        draw("91202230", (0, y - 33), (198, y + 99, 540, y - 49), w=0.95)


def front(side, near, far, levels, tone, seed, shop=False):
    rng = random.Random(seed)
    dx = side * (2.14 if side > 0 else 2.45)

    def coord(d, z):
        return (VAN + d * dx, BASE - z * d)

    def pt(x, z):
        return coord(1 / ((1 - x) / near + x / far), z)

    def plane(u, v, a, b, c):
        draw(c, pt(u, a), pt(v, a), pt(v, b), pt(u, b))

    def bar(z, w, c):
        plane(0, 1, z, z + w, c)

    top = 1.28 + levels * 1.41
    plane(0, 1, -1, top, tone)
    plane(0, 0.026, -1, top, "151c2d")
    for z in [1.01, 1.15, top - 0.24, top]:
        bar(z, 0.052, "605464")
        bar(z - 0.095, 0.093, "141a2a")
    n = 4 if not shop else 5
    for j in range(n):
        l = (j + 0.135) / n
        r = (j + 0.845) / n
        for m in range(levels):
            z = 1.49 + m * 1.41
            plane(l - 0.011, r + 0.011, z - 0.033, z + 0.99, "0e1423")
            bright = rng.random()
            col = (
                rng.choice(["161e30", "192237", "202436"])
                if bright < 0.51
                else rng.choice(
                    ["6b768c", "b98960", "da9656", "a57962", "ddae78", "88796c"]
                )
            )
            plane(l + 0.009, r, z, z + 0.944, col)
            mid = (l + r) / 2
            if bright > 0.51:
                if rng.random() < 0.54:
                    plane(
                        l + 0.009, r, z + rng.uniform(0.25, 0.78), z + 0.939, "933e3541"
                    )
                plane(l + 0.009, l + 0.041, z, z + 0.93, "62463940")
                if rng.random() < 0.28:
                    plane(mid, r, z, z + 0.94, "9d10192a")
                if rng.random() < 0.24:
                    plane(l + 0.017, mid, z, z + 0.23, "a5242033")
                glow(*pt(mid, z + 0.48), near * 0.415, "ffa641", 17)
            plane(mid - 0.006, mid + 0.006, z, z + 0.97, "242232")
            plane(l, r, z + 0.683, z + 0.709, "2c2732")
            plane(l - 0.012, r + 0.01, z - 0.052, z + 0.001, "78645e")
            if (seed + 2 * m + j) % 5 == 0:
                plane(l - 0.02, r + 0.017, z - 0.124, z - 0.07, "111422")
                for k in range(8):
                    p = l + (r - l) * k / 7
                    plane(p, p + 0.005, z - 0.07, z + 0.307, "101722")
                plane(l - 0.009, r + 0.008, z + 0.28, z + 0.31, "151726")
    if shop:
        plane(0, 1, -1, 1, "151e30")
        for j in range(n):
            l = (j + 0.123) / n
            r = (j + 0.94) / n
            col = "92afae" if seed == 3 else "ce9062"
            plane(l, r, -0.86, 0.41, col)
            plane(l + 0.01, r, -0.69, -0.411, "3d4149")
            for z in [-0.33, -0.1, 0.139]:
                plane(l, r, z, z + 0.035, "54434a")
                for k in range(4):
                    p = l + 0.01 + k * 0.032
                    plane(
                        p,
                        p + 0.017,
                        z + 0.035,
                        z + rng.uniform(0.067, 0.181),
                        "8360686a",
                    )
            plane(l, l + 0.044, -0.86, 0.41, "73203546")
        plane(0, 1, 0.46, 0.88, "11343b" if seed == 3 else "4e2e33")
        bar(0.887, 0.023, "977860")
    else:
        plane(0, 1, -1, 0.995, "312e3b")
        for k in range(9):
            bar(-0.94 + k * 0.231, 0.016, "171826")
        if seed == 5:
            # courtyard arch
            draw(
                "111729",
                pt(0.22, -0.965),
                pt(0.22, 0.39),
                (*pt(0.48, 1.29), *pt(0.82, 0.39)),
                pt(0.82, -0.96),
            )
            glow(*pt(0.57, -0.4), near * 0.4, "df8254", 74)
        else:
            for j in range(3):
                l = (j + 0.21) / 3
                r = (j + 0.82) / 3
                plane(l, r, -0.67, 0.67, "131928")
                plane(l + 0.024, r, -0.44, 0.58, "714e44")
                plane((l + r) / 2, (l + r) / 2 + 0.009, -0.61, 0.62, "292632")
    for x in [0.014, 0.971]:
        plane(x, x + 0.016, -0.97, top, "171b2b")
        plane(x, x + 0.003, -0.97, top, "7b6a61")


def lamp(x, y, z):
    d = y - BASE
    le = x + z * d * 0.285
    top = BASE - 1.63 * d
    oval("940f1420", x, y, 0.089 * d, 0.025 * d)
    seg("161725", x, y, x, top + 0.142 * d, 0.042 * d)
    seg("86564a", x - 0.016 * d, y, x - 0.016 * d, top + 0.15 * d, 0.006 * d)
    draw("181924", (x, top + 0.15 * d), (x, top, le, top), w=0.024 * d)
    rect("202030", x - 0.036 * d, y - 0.19 * d, x + 0.036 * d, y)
    seg("98785d", x - 0.03 * d, y - 0.185 * d, x + 0.03 * d, y - 0.185 * d, 0.009 * d)
    oval("282330", le, top, 0.085 * d, 0.027 * d)
    oval("fff7d4", le, top + 0.018 * d, 0.072 * d, 0.018 * d)
    glow(le, top, d * 0.724, "ffb76f", 118)
    glow(le, top, d * 0.247, "ffe7ac", 187)
    oval("23efb475", le, y, d * 0.58, d * 0.12)
    return le, top, y


def street(wide_lane=False):
    begin(np.zeros((H, W, 3), np.uint8))
    far()
    rect(grad(442, 960, "64505a", "35343e", "202332", "101623"), 0, 442, 540, 960)
    # curb, drain and pavement joints
    slope = 0.99 if wide_lane else 0.339
    cur = lambda q: VAN + q * slope
    draw(
        grad(440, 960, "62535c", "3d3843", "1c1c2a"),
        (cur(34), 449),
        (540, 449),
        (540, 960),
        (cur(545), 960),
    )
    for k in range(11):
        seg("7f1a1822", VAN + (34 if wide_lane else 12) + k * 5, 450, cur(545) + k * 74, 960, 0.8)
    for i in range(2, 34):
        d = 1190 / (i + 0.52)
        seg("931c1925", cur(d), BASE + d, 540, BASE + d, 0.89)
    draw("151927", (cur(37), 452), (cur(545) - 25, 960), (cur(545), 960))
    draw(
        "a08e79",
        (cur(37) - 2, 452),
        (cur(545) - 8, 960),
        (cur(545) + 8, 960),
        (cur(37) + 2, 452),
    )
    seg("dcb273", cur(37), 452, cur(545) + 1, 960, 1.2)
    for i in range(7):
        u = -1.85 + i * 0.30
        draw(
            "aeada79c",
            (VAN + 49 * u, 464),
            (VAN + 49 * (u + 0.17), 464),
            (VAN + 63 * (u + 0.17), 478),
            (VAN + 63 * u, 478),
        )
    for d in [81, 137, 231, 395]:
        draw(
            "95b0ada3",
            (VAN - 1.11 * d, BASE + d),
            (VAN - 1.08 * d, BASE + d),
            (VAN - 0.889 * d, BASE + 0.82 * d),
            (VAN - 0.91 * d, BASE + 0.82 * d),
        )
    for side in (-1, 1):
        if side < 0:
            front(-1, 53, 35, 3, "353443", 8, True)
            front(-1, 81, 55, 5, "2c2d3f", 5)
            front(-1, 211, 83, 4, "252535", 3, True)
        else:
            front(1, 52, 36, 5, "33303b", 7)
            front(1, 83, 57, 2, "363243", 9, True)
            front(1, 207, 89, 6, "272637", 12)
    # projecting lightbox and pharmacy cross
    draw("0c1625", (0, 332), (56, 351), (56, 381), (0, 366))
    draw("164448", (0, 336), (51, 352), (51, 377), (0, 364))
    for u, v in [(58, 344)]:
        seg("153737", u - 4, v, u + 14, v, 12)
        seg("153737", u + 5, v - 9, u + 5, v + 9, 12)
        seg("78ddd0", u - 5, v, u + 15, v, 6)
        seg("78ddd0", u + 5, v - 10, u + 5, v + 10, 6)
    glow(61, 343, 34, "52ccb4", 54)
    label = Image.new("RGBA", (360, 78))
    ImageDraw.Draw(label).text(
        (180, 38),
        "АПТЕКА",
        font=ImageFont.truetype("../../../tools/tt_demo_fonts/Montserrat-700.ttf", 69),
        fill="#caf2df",
        anchor="mm",
    )
    m = cv2.getPerspectiveTransform(
        np.float32([(0, 0), (360, 0), (360, 78), (0, 78)]),
        np.float32([(4, 341), (48, 354), (48, 370), (4, 360)]) * K,
    )
    txt = cv2.warpPerspective(np.asarray(label), m, (W, H))
    a = txt[:, :, 3:4] / 255.0
    begin((C.output() * (1 - a) + txt[:, :, :3] * a).astype("uint8"))
    g.entrance(True)
    for j in range(8):
        x = VAN + random.Random(j).uniform(-80, 74)
        glow(x, 429 + j, 12, "ffad66", 76)
    glow(220, 409, 163, "a699aa", 49)
    for x, y, z in [(144, 470, 1), (282, 487, -1), (67, 526, 1), (308, 608, -1)]:
        if wide_lane and z < 0:
            x = VAN + (y - BASE) * 1.10
        sources.append(lamp(x, y, z))
    for x in [136, 276]:
        seg("1a1b29", x, 461, x, 402, 2.2)
        rect("131828", x - 5, 399, x + 5, 418)
        oval("87bfb0", x, 413, 2.35, 2.35)
        glow(x, 413, 15, "7affbe", 91)
    im = C.output()
    yy, xx = np.indices((H, W), dtype="f") / K
    for x, y, f in [*sources, (461, 284, 585)]:
        q = (yy - y) / (f - y)
        a = (
            np.exp(-(((xx - x) / np.maximum(5, (yy - y) * 0.218)) ** 2))
            * np.clip(q * 18, 0, 1)
            * np.clip((1 - q) * 6, 0, 1)
        )
        im = cv2.add(im, np.uint8(a[:, :, None] * [29, 21, 11]))
    return im


sources = []


def scene(wide_lane=False):
    sources.clear()
    base = street(wide_lane)
    b, r, x, y, g0 = wet(base)
    begin(b)
    for x0, y0, k in [(104, 485, 0.245), (43, 519, 0.384), (-36, 579, 0.61)]:
        C.c.save()
        C.c.translate(*pt(x0, y0))
        C.c.scale(k, k)
        oval("ad121120", 0, 3, 111, 12)
        rect("151724", -89, -33, -65, 0)
        rect("151724", 62, -33, 86, 0)
        draw(
            grad(-127, -20, "574e4e", "485366", "292432"),
            (-104, -16),
            (-102, -71),
            (-76, -78),
            (-58, -126),
            (64, -126),
            (86, -79),
            (97, -71),
            (101, -16),
        )
        draw("282e3c", (-72, -80), (-55, -120), (57, -120), (79, -80))
        rect("181b26", -97, -33, 94, -22)
        rect("8e423a", -96, -68, -54, -53)
        rect("8e423a", 57, -68, 97, -53)
        rect("918272", -22, -48, 23, -34)
        C.c.restore()
    return C.output(), r, x, y, g0


import sedan


def suit_leg(hip, foot, far):
    # The ankle travels only during the passing phase. Solve the knee on the leading side.
    d = foot - hip
    length = np.linalg.norm(d)
    f = np.array([-d[1], d[0]]) / length
    bend = math.sqrt(max(0, 32.0**2 - (length / 2) ** 2))
    knee = (hip + foot) * 0.5 + f * bend

    def tube(a, b, w, h, c):
        az = (b - a) / np.linalg.norm(b - a)
        ax = V([-az[1], az[0]])
        draw(
            c,
            a - ax * w - az * 3,
            a + ax * w - az * 3,
            b + ax * h + az * 3,
            b - ax * h + az * 3,
        )

    col = "161b2b" if far else "242534"
    tube(hip, knee, 8.5, 6.1, col)
    tube(knee, foot, 6.1, 4.87, col)
    if not far:
        draw("50424a", hip + [5, 0], knee + [4, 0], foot + [3, -4], w=1)
        seg("161825", *(knee - [2, 1]), *(foot - [1, 3]), 0.83)
    x, y = foot
    draw(
        "0f111c",
        (x - 5, y - 2),
        (x - 10, y + 1),
        (x - 16, y + 2, x - 14, y + 6),
        (x + 5, y + 6),
        (x + 5, y),
    )
    seg("564a46", x - 11, y + 2, x - 6, y + 1, 0.78)


def actor(t):
    step = smooth(t, 0.31, 0.89)
    stop = smooth(t, 0.82, 1.37)
    drop = smooth(t, 0.87, 2.4)
    q = (
        smooth(t, 1.21, 2.66)
        - 0.23 * smooth(t, 3.15, 3.74)
        + 0.42 * smooth(t, 4.01, 4.98)
    )
    shift = smooth(t, 0.24, 1.19)
    px = 398 - 35 * shift + 1.6 * drop
    C.c.save()
    C.c.translate(*pt(398, 572))
    C.c.scale(1.215, 1.215)
    L = V([-8 - 31 * step, -6 - 6 * step - 10 * sin(pi * step)])
    R = V([10 - 26 * stop, -6 - 6 * stop - 7 * sin(pi * stop)])
    hip = V(
        [
            (px - 398) / 1.215,
            -70 - 5.8 * shift + 2.2 * sin(pi * shift * 2) ** 2 + 0.13 * drop,
        ]
    )
    for f in [L, R]:
        x = f[0]
        y = -6 * shift
        draw("630b1220", (x - 10, y), (x + 4, y), (x - 23, y + 53), (x - 36, y + 53))
        oval("90111620", x - 3, y + 1, 13, 2.25)
    suit_leg(hip + [-5, 0], L, True)
    suit_leg(hip + [6, 0], R, False)
    C.c.save()
    C.c.translate(*pt(*hip))
    C.c.rotate(-8.5 + 6 * drop - 5 * q - 4 * sin(pi * step))
    C.c.translate(*pt(0, -1 + 4 * drop + 0.6 * sin(3.2 * t)))
    draw("121827", (-14, -42), (-21, -20), (-20, 0), (-13, 2), (-8, -24))
    draw("94644c", (-18, -1), (-20, 4), (-16, 9), (-14, 6), (-14, -1))
    draw(
        grad(-55, 9, "494043", "2b2b3b", "202333", "141a2b"),
        (-18, -39),
        (-13, -49),
        (-5, -52),
        (12, -47),
        (19, -38),
        (13, -13),
        (17, 10),
        (-1, 11),
        (-18, 10),
        (-14, -18),
    )
    draw("d9d4c8", (-14, -46), (-4, -50), (-8, -23))
    draw("151e2f", (-12, -44), (-8, -45), (-9, -42), (-8, -27), (-10, -31), (-11, -42))
    draw("5b4c4a", (-4, -52), (4, -43), (-1, -41), (2, -39), (-8, -23))
    draw("121b2c", (-6, -18), (-6, 6), (-10, 10))
    seg("98765c", 1, -48, 12, -44, 1)
    C.c.save()
    C.c.translate(*pt(-7, -51 + 2 * q))
    C.c.rotate(5 - 24 * q + 3 * sin(4 * t))
    draw("99654e", (-4, -7), (-6, 1), (1, 4), (5, -1), (5, -9))
    draw(
        "c58b67",
        (-8, -17),
        (-9, -11),
        (-11, -8),
        (-9, -7),
        (-8, -2),
        (-3, -2),
        (4, -7),
        (6, -13),
        (5, -18),
    )
    draw("8c5545", (-8, -3), (-3, -6), (0, -11), (2, -8), (-3, -2))
    seg("493439", -8, -12, -5, -12, 0.95)
    draw(
        "715142",
        (-8, -14),
        (-10, -18),
        (-3, -23, 6, -21, 8, -17),
        (9, -11),
        (5, -5),
        (2, -9),
        (-1, -15),
    )
    draw("cea16c", (-10, -18), (-4, -24, 7, -21, 8, -16), (1, -18), (-5, -17))
    oval("be875b", 1, -10, 1.65, 2.3)
    seg("f3c788", 4, -20, 8, -16, 0.84)
    C.c.restore()
    a = -0.69 - 0.39 * sin(step * pi) + 0.87 * drop + 0.073 * sin(t * 4) * drop
    b = -1.52 - 0.31 * step + 1.68 * drop + 0.076 * sin(t * 4 - 0.39) * drop
    elbow = V([10 + 23 * sin(a), -40 + 23 * cos(a)])
    hand = elbow + V([22 * sin(b), 22 * cos(b)])
    seg("1d2132", 10, -41, *elbow, 13.3)
    seg("2b2936", *elbow, *hand, 10.2)
    seg("685044", 16, -41, *(elbow + [5, 0]), 1.26)
    seg("89634c", *(elbow + [4, 0]), *(hand + [4, 0]), 1.1)
    C.c.save()
    C.c.translate(*pt(*hand))
    C.c.rotate(-b * 180 / pi)
    rect("d4cbb9", -3.39, -1, 3.39, 3)
    draw(
        "ba7954",
        (-3, 3),
        (-4, 7),
        (-2, 6),
        (-1, 12 - 3 * drop),
        (2, 10 - 2 * drop),
        (3, 4),
    )
    C.c.restore()
    C.c.restore()
    C.c.restore()


def drizzle(t, amount=865):
    rng = random.Random(22)
    for i in range(amount):
        v = rng.uniform(0, 1) ** 3
        speed = 382 + v * 917
        x1 = rng.uniform(-80, 605)
        y1 = (rng.uniform(-38, 986) + speed * t) % 1030 - 35
        x1 -= y1 * 0.076
        length = 5 + v * 24
        a = (0.66 + v * 0.49) * (
            53 + 98 * math.exp(-((x1 - 454) ** 2 + (y1 - 348) ** 2) / 15000)
        )
        seg(
            "%02x" % int(a) + "dfdce0",
            x1,
            y1,
            x1 - length * 0.076,
            y1 + length,
            0.39 + v * 0.62,
        )


def shoot(t, scene, player=actor, lane=0, rain_clock=None):
    base, r, x, y, g0 = scene
    car, pts, brake = sedan.run(t, lane)
    im = base.astype("f")
    u, v, z = pts[5]
    k = 3.22 / z
    # Red light on the wet surface tracks the actual rear lamp positions.
    turn = smooth(t, 2.71, 3.6)
    lamp = np.zeros_like(x)
    for cx, cy, _ in pts[:2]:
        sy = np.maximum(y - v, 0)
        xs = x - cx + r * (3 * k + 0.029 * sy) + g0 * 2
        lamp += np.exp(
            -((xs / (19 * k + sy * 0.068)) ** 2)
            - (sy / (266 * k)) ** 2
            - np.maximum(0, v - y) / 14
        )
    amp = (0.57 + 0.43 * brake) * (1 - turn)
    im += (amp * lamp * np.clip(0.61 + 0.25 * r + 0.16 * g0, 0, 1))[:, :, None] * F32(
        [191, 34, 14]
    )
    begin(im.clip(0, 255).astype("uint8"))
    rng = random.Random(424)
    for i in range(321):
        q = rng.random() ** 1.5
        yy = 464 + q * 512
        xx = rng.uniform(-2, 542)
        life = (rng.random() + t * 1.72) % 1
        radius = (2 + q * 11) * life
        if yy < 553 and xx < 122:
            continue
        oval(
            "%02x" % int((1 - life) * 95) + "e0caba",
            xx,
            yy,
            radius,
            radius * 0.235,
            0.55 + q * 0.5,
        )
    # A distant pedestrian under an umbrella passes the arch
    xx = 297 - t * 29.5
    if 140 < xx < 284:
        yy = 442 + 0.45 * cos(t * 13)
        seg("292533", xx, yy - 21, xx, yy - 5, 5)
        for s in [-1, 1]:
            seg("191d29", xx, yy - 7, xx + 3 * s * sin(t * 6.5), yy - 1, 1.74)
        draw(
            "4c3040",
            (xx - 10, yy - 21),
            (xx - 6, yy - 32, xx + 6, yy - 32, xx + 10, yy - 21),
        )
        draw(
            "ad6552",
            (xx - 9, yy - 22),
            (xx - 3, yy - 32, xx + 5, yy - 29, xx + 9, yy - 22),
            w=0.72,
        )
    # Occlusion by the corner on the right
    C.c.save()
    C.c.clipRect(skia.Rect.MakeLTRB(0, 0, (296 if t > 2.65 else 540) * K, H))
    if t < 3.86:
        for i in range(8):
            oval("34110f19", u, v - 21 * k, (117 + i * 4) * k, k * (14 + i * 1.48))
        for wx, wy, _ in pts[3:5]:
            oval("e4090a12", wx, wy + 2 * k, 22 * k, 4 * k)
            if t < 2.8:
                rect("0b0c13", wx - 15 * k, wy - 33 * k, wx + 15 * k, wy + 1 * k)
                oval("090c13", wx, wy, 15 * k, 3 * k)
            for i in range(50):
                age = (rng.random() + t * 2.7) % 1
                side = 1 if wx > u else -1
                sp = smooth(t, 0.18, 1.4)
                size = (1 + age * 7) * k * sp
                dx = (8 + age * rng.uniform(12, 46)) * k
                oval(
                    "18e1dad3",
                    wx + dx * side,
                    wy + age * 21 * k - k * 16 * sin(pi * age) * sp,
                    size,
                    size * 0.53,
                )
    C.c.restore()
    back = C.output()
    if t > 2.65:
        car[:, round(296 * K) :] = 0
    im = np.uint8(
        np.minimum(255, back * (1 - car[:, :, 3:] / np.float32(255)) + car[:, :, :3])
    )
    begin(im)
    if t > 2.65:
        seg("1a1b29", 276, 461, 276, 402, 2.2)
    if t < 3.37:
        for lx, ly, _ in pts[:2]:
            if lx < 293:
                glow(
                    lx,
                    ly,
                    75 * k,
                    "ff2511",
                    int((123 + brake * 79) * (1 - 0.66 * turn)),
                )
                glow(lx, ly, 26 * k, "ff3311", int(80 * amp))
        nx, ny, _ = pts[2]
        if k > 0.38:
            text("А 712 МА", nx - 8 * k, ny + 3 * k, 9.3 * k, "181923")
            text("77", nx + 27 * k, ny + 2 * k, 8.1 * k, "181923")
    player(t)
    drizzle(t if rain_clock is None else rain_clock, 1180)
    im = C.output()
    b = cv2.resize(im, (W // 4, H // 4))
    lit = cv2.GaussianBlur(cv2.subtract(b, (160, 160, 160, 0)), (0, 0), 3.7)
    im = cv2.addWeighted(im, 1, cv2.resize(lit, (W, H)), 0.39, 0)
    fall = np.clip(1.035 - ((x - 270) / 850) ** 2 - ((y - 450) / 1160) ** 2, 0.59, 1)
    return np.uint8((im * fall[:, :, None] + g0[:, :, None] * 2.33).clip(0, 255))


def wide(i, b):
    t = (i - 87) / 30
    frame = shoot(t, b)
    words = ""
    if t < 0.69:
        words = "ТЫ МОГ ВЕРНУТЬ/*ДЕНЬГИ СРАЗУ."
    elif 1.05 < t < 2.34:
        words = "«ЗАВТРА, ВАДЯ."
    elif 2.34 <= t < 3.96:
        words = "*ПОМУЧАЙСЯ»."
    save(root + "/exit", i, frame, words, 0.723, 45)


if __name__ == "__main__":
    b = scene()
    for i in range(87, 240):
        wide(i, b)
