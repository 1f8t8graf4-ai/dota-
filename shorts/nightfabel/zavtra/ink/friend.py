"""Vadim. The actual take A face and jacket, with two new performances."""

from stage import *
from contextlib import contextmanager


@contextmanager
def performance(f, lines, look, worry, blink):
    speech, eye = v.speech, v.eye

    def talk(t):
        return [ramp(f, [(k[0], k[i]) for k in lines]) for i in [1, 2, 3]]

    def expression(t, s, variant, a, w, b):
        # The original A drawing moves the pupils together with the time parameter.
        eye(2.24 + 0.25 * look, s, variant, 0.22 * (1 - worry), worry, blink)

    try:
        v.eye = expression
        v.speech = talk
        yield
    finally:
        v.speech, v.eye = speech, eye


def palm(force):
    # Right hand from inside the car. Fingers straighten as the palm hits the window.
    P(
        G(-59, 81, "f2bd8c", "d9926d", "975656"),
        (-47, -22),
        (-45, 16, -44, 23, -28, 48),
        (-26, 85),
        (24, 85),
        (24, 49),
        (39, 30, 51, 0),
        (46, -43),
        (-18, -45),
    )
    for j, (x, y, a, l, w) in enumerate(
        [
            (-38, -16, -21, 56, 8.2),
            (-17, -31, -10, 76, 9.3),
            (6, -36, 1, 86, 9.8),
            (30, -33, 12, 76, 10.2),
        ]
    ):
        tr(x, y, 1, a + (-1 if j < 2 else 1) * force * 4, 1 - 0.10 * (1 - force))
        P(
            [-w, 0, w, -6, ["f5c293", "f3b583", "c8795d"]],
            (-w, 1),
            (-w, -l + 8),
            (-w + 1, -l - 4, w - 2, -l - 4, w, -l + 6),
            (w + 1, -5),
            (w + 1, 9, -w, 11, -w, 1),
        )
        L("75ffe6ae", 1.3, (-w, -13), (-w + 1, -l + 10), (-w, -l + 3, -2, -l))
        E(f"{int(force * 65):02x}fff2d6", 0, -l + 12, w - 2, 10)
        for k in [0.36, 0.65]:
            L("9ab77662", 1.3, (-w + 3, -l * k), (0, 1 - l * k, w - 3, -l * k))
        pop()
    P(
        G(-40, 53, "ffd49b", "eaa579", "b56858"),
        (3, 19),
        (10, -7, 31, -16, 44, -6),
        (53, -10, 56, -31, 68, -38),
        (77, -44, 84, -36, 80, -25),
        (70, -6, 71, 7, 57, 20),
        (46, 30, 36, 49, 21, 53),
        (10, 56, 0, 40, 3, 19),
    )
    L("ffe0a2", 2, (41, -5), (53, -10, 56, -31, 68, -38), (73, -40, 77, -40, 79, -35))
    L("adab5d52", 1.7, (3, 37), (-4, 19, 3, 5, 14, -3))
    L("99ac6056", 1.5, (-37, -6), (-16, -11, 0, -10, 12, -16))
    L("66a3504c", 1.3, (-31, 11), (-14, 6, -3, -5, 18, -6))
    L("612c203a", 1.3, (-22, 49), (-10, 52, 10, 51))
    E(f"{int(force * 24):02x}ffecd1", -24, 9, 13, 22)
    E(f"{int(force * 24):02x}ffecd1", 25, 24, 17, 21)


callout = [
    (0, 0.15, 0.78, 0),
    (4, 0.01, 0.95, 0),
    (8, 0.82, 1.14, 1),
    (11, 0.99, 1.12, 1),
    (14, 0.22, 1.0, 1),
    (16, 0.25, 1.03, 1),
    (20, 0.08, 1.01, 0),
    (33, 0.19, 0.88, 0),
    (44, 0.23, 0.87, 0),
    (52, 0.045, 0.95, 0),
    (70, 0.19, 0.72, 0),
]


def knock(f, wide=False):
    t = f / 30
    push = S(f, 0, 14)
    close = S(f, 23, 58)
    away = S(f, 52, 73)
    snap = beat(f, 13, 1.8) + beat(f, 22, 1.8)
    shock = sin(2.3 * f) * (beat(f, 14, 2.4) + beat(f, 23, 2.4))
    v.alley(t, 164 + 46 * push + 55 * away, 5)
    v.drizzle(t, 243)
    tr(270 + 3 * shock - 104 * away, 345 - 5 * shock, 1 + 0.176 * close)
    v.c.translate(-270, -345)
    x = 318 + 57 * (1 - push) - 26 * close
    y = 324 + 31 * (1 - push) + 7 * sin(f * 0.14) - 19 * away
    if wide:
        v.tr(270, 385, 0.81)
        v.c.translate(-270, -340)
    tr(x, y, 1.65 + 0.14 * push + 0.03 * snap, -3 + 5 * (1 - push))
    with performance(
        f,
        callout,
        0.06 + 0.69 * S(f, 46, 52),
        0.49 + 0.43 * S(f, 18, 40),
        beat(f, 32, 1.46),
    ):
        v.suit(0.81 + 0.018 * f, "A", 1)
    pop()
    force = S(f, 7, 13) - 0.8 * S(f, 14, 18) + 0.8 * S(f, 18, 22) - S(f, 49, 63)
    hx = 86 + 12 * force - 8 * away
    hy = 451 + 215 * (1 - S(f, 0, 13)) + 18 * (1 - force) + 174 * away
    tr(hx, hy, 0.83 + 0.147 * force, -7 + 10 * force)
    P(
        [-55, 225, 38, 235, ["182437", "30425a", "172038"]],
        (-92, 261),
        (-46, 74),
        (30, 69),
        (21, 284),
    )
    L("88ffdb9c", 2.4, (-47, 82), (-85, 233))
    palm(force)
    P(G(60, 102, "efe9da", "8299b2"), (-34, 58), (29, 65), (32, 103), (-42, 96))
    P(
        G(76, 272, "384a62", "172339"),
        (-48, 77),
        (38, 89),
        (39, 171, 56, 215, 42, 270),
        (-95, 275),
    )
    L("78131e31", 5, (38, 91), (39, 171, 56, 215, 42, 270))
    L("84939f", 1.4, (-43, 80), (31, 91))
    pop()
    pop()
    if wide:
        pop()
    # Rain between lens and hand. A sparse highlight, independent of the skin layer.
    R("22162d4a", 0, 0, 540, 960)
    v.drizzle(t, 114, 694)
    for dx, a, b, c, k in optics.drops[170:]:
        x = dx * 579 - 18
        y = (a * 780 + f * (0.028 + c**7 * 2.7)) % 805 - 55
        if x > 185 and y > 184 and y < 415 and b < 0.7:
            continue
        r = 0.45 + 1.93 * b**3
        y += snap * 6 * b
        E("35121c29", x, y, r * 1.3, r * 1.71)
        E("abffebc5", x - 0.15 * r, y + r, r * 0.79, r * 0.36)
        if k > 0.925:
            L("267fb3dd", 1.9, (x - 1.6, y - 29 * c), (x, y - 1))
    u = 694 - 39 * close + 4 * shock
    P(
        G(u, 910, "273950", "0b1325", "070c15"),
        (-33, u),
        (180, u + 20, 590, u - 11),
        (589, 971),
        (-35, 971),
    )
    L("0b121f", 12, (-33, u), (180, u + 20, 590, u - 11))
    L("a5b2bf", 2, (-33, u + 5), (180, u + 25, 590, u - 6))
    P(
        G(0, 89, "090f1d", "1f2739"),
        (-2, -2),
        (543, -2),
        (543, 47),
        (282, 22, 58, 66, -2, 148),
    )
    L("74829b", 2, (-2, 148), (58, 66, 282, 22, 543, 47))
    L("58376790", 19, (-12, 825), (416, 800, 575, 751))
    L("131c30", 64, (616, 694), (440, 761, 405, 870, 429, 1056))
    L("53667b", 2, (575, 692), (445, 763, 375, 833, 400, 991))
    glow(71, 169, 264, "ffc27c", 60)
    glow(465, 491, 194, "7d9de6", 29)
    return v.grade(v.C.output())


def chase(f):
    i = f - 159
    scale = 1 + 0.39 * (1 - S(i, 0, 31)) + 0.09 * S(i, 65, 99)
    return cv2.warpAffine(
        run.frame(i + 76),
        np.float32([[scale, 0, (1 - scale) * 540], [0, scale, (1 - scale) * 1050]]),
        (v.W, v.H),
        flags=cv2.INTER_CUBIC,
    )


@lru_cache(None)
def apartment():
    reset()
    R(G(0, 663, "122b53", "536788", "ffad7d", "455574"), 0, 0, 660, 970)
    glow(143, 407, 300, "ffb371", 123)
    rng = random.Random(23)
    for j in range(3):
        x = -70
        while x < 668:
            w = rng.randint(37, 111)
            y = rng.randint(209 + 33 * j, 404 + 36 * j)
            R(["535877", "34455d", "1f304e"][j], x, y, x + w, 960)
            R("59667d", x + w - 6, y, x + w, y + 240)
            R("435069", x + 13, y - 17, x + 39, y)
            for k in range(13):
                for h in range(0, w - 17, 19):
                    if rng.random() < 0.30:
                        R(
                            rng.choice(["ffd9a1", "ffb774", "a6c5e0", "779aba"]),
                            x + 7 + h,
                            y + 9 + k * 23,
                            x + 16 + h,
                            y + 22 + k * 23,
                        )
            x += w + 9
    for i in [153, 512]:
        R("233349", i - 11, 0, i + 12, 960)
        R("637089", i - 15, 0, i - 10, 960)
    R("1b263b", 0, 82, 685, 108)
    R("2e354e", 0, 595, 683, 960)
    R("df9971", 0, 596, 682, 599)
    im = v.C.output()
    return cv2.GaussianBlur(cv2.resize(im, (234, 360)), (0, 0), 3.7)


def phone(grip):
    # Local coordinate system shared with the left ear. Far thumb is mostly occluded.
    tr(74, 7 + 2 * grip, 1, 13)
    P("45552939", (-19, -18), (-27, 22), (-24, 58), (-17, 68), (-10, 76), (-13, 15))
    P("98473329", (-21, -2), (-19, 68), (-10, 90), (3, 89), (4, 16))
    P(G(11, 64, "aa6957", "925555"), (-12, 23), (-31, 43, -23, 76, -2, 89), (12, 68))

    def rr(col, x, y, w, h, r):
        v.c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, v.C.paint(col))

    rr("0c192c", -15, -38, 36, 117, 6)
    rr(G(-37, 78, "f2d4b8", "718895", "b6c8c0", "3e475b"), -13, -38, 35, 117, 5.4)
    rr("16253b", -9, -37, 32, 115, 5)
    L("a7c7d8", 0.72, (-8, -34), (-8, 72))
    L("334659", 0.75, (-7, -20), (21, -20))
    E("080e19", 14, -29, 3.8, 4.2)
    E("5a8097", 15, -30, 1, 1.3)
    E("b8936b", 6, -29, 1.28, 1.6)
    L("c6edde", 1.3, (-14, -26), (-14, 17))
    # Palm wraps the outer edge, knuckle fan, three shortening lower fingers.
    P(
        [3, 40, 52, 54, ["a35c51", "d58261", "b56c54"]],
        (14, -4),
        (43, -4, 52, 25, 53, 52),
        (55, 68, 49, 89, 55, 104),
        (19, 110),
        (6, 84, -1, 83, -4, 61),
        (-4, 14),
    )
    for j, (sx, y, width) in enumerate(
        [(-21, 3, 7.8), (-22, 20, 8.35), (-19, 37, 8), (-10, 53, 7)]
    ):
        y += grip * (2 - j)
        jx = 35 + j * 3
        tr(0, y, 1, 2 * grip)
        P(
            G(-width, width * 1.6, "e9a476", "cc8062", "a15d50"),
            (sx, -1),
            (sx - 2, -width + 1, sx + 3, -width, sx + 7, -width),
            (9, -width - 1, jx - 5, -width - 4, jx, 0),
            (jx + 7, 7, jx + 8, 15, jx + 6, 21),
            (jx - 3, 22),
            (jx - 7, 10, jx - 14, 6, jx - 18, width - 1),
            (sx + 7, width),
            (sx + 1, width, sx, width - 4, sx, -1),
        )
        L(
            "ffc78c",
            1.3,
            (sx + 1, -2),
            (sx + 3, -width + 1, sx + 5, -width, sx + 10, -width),
            (16, -width - 1, jx - 6, -width - 3, jx, -1),
        )
        L("914d46", 1, (sx + 2, width - 2), (sx + 21, width + 1, 19, width - 3, 24, 9))
        L("a95f51", 0.82, (1, -width + 1), (3, -1, 1, 3))
        P("e8a680", (sx + 1, -3), (sx + 6, -6, sx + 10, -4), (sx + 10, 1), (sx + 2, 2))
        pop()
    P(
        G(49, 113, "bb6954", "d58661", "ac6859"),
        (18, 64),
        (30, 58, 33, 40, 42, 37),
        (50, 49, 48, 68, 51, 78),
        (57, 104),
        (20, 110),
        (13, 84, -2, 80, -3, 61),
    )
    L("ffbc7e", 1.3, (51, 31), (55, 59, 48, 69, 55, 95))
    L("a55d4c", 1.1, (18, 82), (24, 87, 31, 86))
    P(G(94, 149, "eee7da", "859fb7"), (10, 104), (62, 90), (68, 135), (17, 148))
    P(
        [12, 139, 92, 135, ["131f34", "314561", "21324b"]],
        (5, 119),
        (72, 101),
        (82, 163, 153, 314, 162, 454),
        (8, 448),
        (26, 263, 18, 173, 5, 119),
    )
    L("93a9b5", 1, (7, 119), (72, 102), (98, 193))
    L("405774", 1.25, (9, 124), (23, 184, 30, 233, 27, 267))
    for j in range(3):
        E("112036", 62 + j * 4, 120 + j * 13, 4, 4.5)
        L(
            "95836d",
            0.81,
            (59 + j * 4, 119 + j * 13),
            (61 + j * 4, 116 + j * 13, 64 + j * 4, 117 + j * 13),
        )
    pop()


words_phone = [
    (0, 0.01, 1, 0),
    (3, 0.07, 1, 0),
    (5, 0.61, 1.0, 1),
    (8, 0.18, 1, 1),
    (10, 0.03, 1, 0),
    (12, 0.37, 0.57, 0),
    (15, 0.02, 0.97, 0),
    (18, 0.36, 1.1, 1),
    (20, 0.12, 0.87, 0),
    (23, 0.47, 0.94, 0),
    (27, 0.08, 0.92, 0),
    (35, 0.02, 0.89, 0),
    (37, 0.18, 1.08, 1),
    (41, 0.41, 0.82, 1),
    (43, 0.14, 0.95, 1),
    (46, 0.49, 0.59, 0),
    (48, 0.09, 0.91, 0),
    (51, 0.25, 1.14, 1),
    (54, 0.18, 1.03, 1),
    (58, 0.53, 0.9, 0),
    (62, 0.15, 0.78, 0),
    (65, 0.05, 1, 0),
    (111, 0.03, 1, 0),
]


def answer(f, office=None):
    n = f - 1254
    drift = S(n, 0, 111)
    hesitation = S(n, 15, 34) - S(n, 37, 64)
    sink = S(n, 67, 103)
    grip = S(n, 28, 40) - S(n, 63, 90)
    if office is None:
        bg = cv2.resize(apartment(), (1280, 1920))
        offset = round(37 + drift * 106)
        v.start(bg[:, offset : offset + 1080])
        for j in range(61):
            y = 207 + (j * 34) % 309
            x = (j * 257.7) % 658 - 56 * drift
            if abs(x - (153 - offset / 2)) < 24 or abs(x - (512 - offset / 2)) < 24:
                continue
            r = 2 + 2.83 * (j % 6)
            E("54ffc88b" if j % 3 else "6f93ddee", x, y, r, r)
            glow(x, y, r * 3.1, "ffad64", 60)
    else:
        v.start(office)
    R("2301173d", 0, 0, 540, 960)
    glow(39, 251, 277, "ffc477", 98)
    tr(
        257 - 43 * drift,
        357 + 17 * hesitation + 21 * sink,
        1.65 + 0.37 * drift,
        3 + 5 * hesitation + 4 * sink,
    )
    P("16243a", (-195, 366), (203, 359), (238, 650), (-246, 658))
    look = 0.2 + 0.68 * S(n, 9, 15) - 0.85 * S(n, 31, 36) + 0.33 * S(n, 79, 84)
    with performance(
        n,
        words_phone,
        look,
        0.16 + 0.52 * hesitation + 0.36 * sink,
        beat(n, 31, 1.7) + beat(n, 79, 1.8),
    ):
        clock = 1.242 + 0.004 * n
        v.suit(clock, "A", 1)
    # Anchor the phone to the same head movement as suit().
    acc = beat(clock, 1.85, 0.16)
    tr(
        4 * sin(9 * clock) - 12 * acc,
        5 * acc,
        1 + 0.07 * acc,
        2 - 6 * beat(clock, 1.09, 0.24),
    )
    phone(grip)
    pop()
    pop()
    R("11172850", 0, 0, 540, 960)
    glow(478, 623, 232, "6095d0", 34)
    glow(18, 459, 298, "ffa862", 48)
    return v.grade(v.C.output())
