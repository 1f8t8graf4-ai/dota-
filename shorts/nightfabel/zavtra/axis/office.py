from portraits import man
import design as D
from design import *


def skyline(m, b):
    # Receding layers in metres, gaps between the towers show the horizon.
    sky = Image.new("RGB", (256, 1024))
    p = ImageDraw.Draw(sky)
    for y in range(1024):
        t = math.exp(-(((y - 558) / 172) ** 2))
        p.line(
            (0, y, 256, y),
            fill=tuple(map(int, mix([9, 17, 45], [241, 138, 111] if b else [112, 134, 176], t))),
        )
    m.panel((0, 3, -74), 200, 103, texture(sky), m=5.1)
    rng = random.Random(301 + int(b))
    for k in range(3):
        for j in range(-9, 10):
            w = rng.uniform(1.9, 3.8)
            h = rng.uniform(-1.6, 4.7) - k * 0.81
            x = j * 4.3
            z = -49 + 10 * k
            m.box((x, h - 10, z), (w, 20, 3), "202641" if k else "494159")
            for n in range(15):
                for a in range(4):
                    if rng.random() < 0.42:
                        m.box(
                            (x + (a - 1.5) * w / 4.7, h - 0.3 - 0.71 * n, z + 1.56),
                            (0.27, 0.26, 0.05),
                            rng.choice(["497a96", "fcb477", "ffcd82"]),
                            m=5.15,
                        )
    for j in range(3):
        x = [-5, 0, 4][j]
        z = -24 + j * 1.6
        if b:
            h = [3.5, 6.6, 9.3][j]
            for k in range(39):
                y = h - 0.49 * k
                r = ry(k * 0.019 + 0.42 * j)
                m.box((x, y, z), (3, 0.43, 2.77), "212940", R=r)
                m.box(
                    (x, y + 0.24, z),
                    (3.02, 0.04, 2.8),
                    "83bbd7" if k % 4 else "ffb178",
                    m=5.18,
                    R=r,
                )
                for q in range(5):
                    if rng.random() < 0.46:
                        m.box(
                            np.array([x, y, z]) + r @ np.array([0.59 * (q - 2), 0, 1.39]),
                            (0.37, 0.26, 0.04),
                            "e6975a",
                            m=5.23,
                            R=r,
                        )
        else:
            for k in range(5):
                h = [9.4, 4.2, 2.6][j] - k * 1.31
                w = 0.63 + k * 0.86
                m.box((x, h - 6.1, z), (w, 12, w), "89635b")
                m.box((x, h, z), (w + 0.07, 0.11, w + 0.07), "ffac6a", m=5.5)
                for q in range(-k - 1, k + 2):
                    m.box(
                        (x + 0.35 * q, h - 0.71, z + w / 2 + 0.03), (0.18, 1.05, 0.08), "43333a"
                    )
                    m.box(
                        (x + 0.35 * q, h - 0.34, z + w / 2 + 0.08),
                        (0.092, 0.36, 0.04),
                        "ffdd94",
                        m=5.65,
                    )
            m.tube((x, h + 5, z), (x, h + 8, z), 0.086, "ffc485", 5.52, end=0.01)
            m.ball((x, h + 8, z), 0.113, "ff4316", 6.9)


@memo(None)
def room(b):
    m = Model()
    skyline(m, b)
    for x in [-5.4, -2.35, 0.96, 4.52]:
        m.box((x, 3, -3.5), (0.1, 10, 0.21), "0c111d")
        m.box((x + 0.061, 3, -3.45), (0.018, 10, 0.12), "93716c")
    m.box((0, 1.31, -3.5), (19, 0.071, 0.15), "1a1e2d")
    for side in (-1, 1):
        m.box((side * 3.1, 3, -2.61), (0.27, 8, 0.35), "19212b")
        m.box((side * 3.1, 3, -2.39), (0.036, 8, 0.03), "ffc17b", m=5.8)
    return m


def bank(i):
    if i < 455:
        im = get(
            "motion/Zavtra-Motion.mp4",
            int(
                np.interp(
                    i, [325, 339, 360, 394, 416, 445, 454], [330, 341, 358, 389, 412, 440, 450]
                )
            ),
        )
        bg(cv2.resize(im, (W, H)))
        return
    office(i, i >= 511)


def office(i, b=True, final=False):
    a = E(i, 455, 510) if not b else (E(i, 1757, 1796) if final else E(i, 511, 558))
    leave = 0 if final else E(i, 558, 589) if b else 0
    close = 0 if final else E(i, 586, 621) if b else 0
    begin([(-0.84 + 1.67 * a) * (-1 if b else 1), 2.29, 6.52], [0, 0.93, -3.3], 55)
    draw(room(b))
    bg(finish(9))
    glow(465 if b else 79, 262, 320, "ffae5e", 0.28)
    # Interior track. Layers move at different speeds relative to the windows.
    tr(270, 437, 1 + 0.092 * a + 0.19 * close)
    tr(-270 - 42 * (a - 0.5) * (-1 if b else 1), -435 - 12 * close)
    for x in (4, 512):
        rect(x - 50, 329, 72, 304, "263040")
        for q in range(13):
            ln("786259", 1.6, (x - 49 + q * 6, 331), (x - 49 + q * 6, 610))
        rect(x - 50, 329, 72, 4, "ffdea1")
    x = 253 if b else 296
    tr(x, 451, 1, -7 * close)
    rect(-113, -170, 226, 322, gr(-113, 0, 113, 0, "705542", "2d2630", "473733", "1a1721"), 34)
    rect(-105, -161, 210, 312, "211d26", 29)
    rect(-97, -154, 194, 71, gr(0, -153, 0, -85, "584236", "31252a"), 20)
    rect(-107, -164, 214, 318, "ab8060", 32, 1)
    for j in [-1, 1]:
        ln("513735", 3, (j * 81, -72), (j * 59, 37, j * 96, 85))
    pop()
    push = E(i, 1756, 1774) * (1 - E(i, 1774, 1791)) if final else 0
    if leave < 1:
        man(
            i,
            "boss" if b else "max",
            x - 11 + 380 * leave**2,
            343 + 8 * push - 82 * sin(leave * 2) + 4 * sin(0.1 * i),
            0.666 + 0.03 * push if b else 0.639,
            2 - 3 * a if b else -2 + 5 * a,
            0 if b else 0.48,
            a - 0.4,
        )
    rect(
        -161,
        512,
        876,
        488,
        gr(0, 512, 0, 836, "805646" if b else "556377", "302027" if b else "283044", "141721"),
    )
    for j in range(37):
        y = 512 + 0.239 * j * j
        ln("28eeb47e", 0.81, (-140, y), (760, y + 6 * sin(j)))
    rect(-112, 512, 841, 3, "d79d70")
    path("161f2a", (130, 524), (391, 524), (495, 735), (32, 735))
    path("846449", (69, 661), (451, 661), (452, 663), (68, 663))
    tr(39 if b else 487, 480, 1 if b else -1, 0, 1)
    el(10, 77, 116, 16, "7b0b0c13")
    path("60636c", (-57, 44), (87, 44), (116, 75), (-68, 75))
    rect(-14, -71, 42, 128, "282833", 3)
    path(
        gr(0, -166, 0, 29, "818998", "373e4e", "1c2030"),
        (-146, -143),
        (115, -94),
        (111, 40),
        (-135, 40),
    )
    ln("d2c7af", 2, (-116, -136), (115, -94), (111, 40))
    rect(-37, -67, 76, 108, gr(-37, 0, 39, 0, "373d49", "717785"), 8)
    el(74, 26, 2, 2, "79c7ee")
    pop()
    if not final:
        tr(260, 554, 0.77, -5, 0.49)
        rect(-119, -27, 238, 70, "101420", 4)
        for k in range(4):
            for j in range(17):
                rect(-112 + j * 13, -22 + k * 15, 11, 12, "4a505a", 2)
        pop()
    tr(464 if b else 65, 541, 0.93)
    el(-4, 37, 48, 8, "7c090e15")
    for j in range(4):
        rect(-37, 13 - j * 9, 85, 11, "724933" if j % 2 else "2b3345", 2)
        rect(-33, 15 - j * 9, 78, 6, "d8cbb1")
    for j in range(4):
        ln("141a26", 4, (7, 2), (j * 13 - 17, -89 + 14 * sin(j * 9)))
    rect(-19, -50, 57, 51, gr(-19, 0, 38, 0, "171d23", "7c6347", "151925"), 6)
    pop()
    if final:
        travel = E(i, 1759, 1778)
        tr(265, 560 + 37 * travel, 0.65 + 0.43 * travel, -4 + 4 * travel, 0.39 + 0.24 * travel)
        D.c.concat(sk.Matrix.MakeAll(1, 0, 0, 0, 1, 0, 0, -0.00089, 1))
        rect(-166, -115, 355, 263, "84100510", 3)
        rect(-174, -122, 351, 258, gr(0, -120, 0, 132, "c4b498", "fff4d8", "e8d6b3"))
        txt("МЕГАПОЛИС    /    БАНК", -157, -100, 10, "752824", 153, 0)
        txt("Директору банка И. Гарридо", 154, -82, 11, ink, 205, 1)
        txt("от вице-президента М. Андреева", 154, -66, 10, ink, 231, 1)
        ln("9b8568", 1, (-158, -53), (155, -53))
        txt("ЗАЯВЛЕНИЕ", 0, -26, 24, ink)
        txt("ОБ УВОЛЬНЕНИИ", 0, 6, 25, "8b2926")
        txt("Прошу уволить меня по собственному желанию.", 0, 48, 12, ink, 310)
        txt("21 июня 2012 г.", -147, 98, 10, ink, 135, 0)
        ln("675247", 1, (34, 101), (146, 101))
        pop()
        # The far edge is pushed away from the director. Fingertips release before the close.
        release = 0.27 * E(i, 1776, 1790)
        xw = 275 + 14 * travel + 59 * release
        yw = 493 + 14 * travel - 12 * release
        path(
            gr(312, 457, 354, 509, "4c4958", "363648", "181a28"),
            (338, 429),
            (371, 444, 379, 478, 363, 493),
            (346, 510),
            (xw - 14, yw + 4),
            (xw - 16, yw - 18),
            (327, 451),
        )
        tr(xw, yw, 1, 7 - 18 * release)
        el(0, 21, 32, 6, "580e1117")
        path(gr(-24, -8, 22, 10, "fdede3", "a4b4c6"), (-21, -14), (18, -10), (21, 3), (-21, 1))
        path(
            gr(-25, -4, 18, 18, "f2bd86", "d48f68", "8f4637"),
            (-17, -5),
            (14, -4),
            (24, 9),
            (16, 15),
            (-20, 12),
            (-26, 5),
        )
        for j, (xx, dy) in enumerate([(-17, 21), (-8, 24), (1, 23), (10, 18)]):
            ln("7d4938", 8, (xx, 9), (xx - 5, dy + 1))
            ln(gr(xx, 6, xx, dy, "de9866", "bf7653"), 7.3, (xx, 7), (xx - 5, dy))
            ln("f3c199", 4, (xx - 4, dy - 3), (xx - 5, dy - 1))
        ln("d98f69", 8, (14, 4), (24, 13))
        pop()
    else:
        tr(276, 623, 1, 0)
        path("bd946a", (-118, -26), (115, -26), (128, 21), (-131, 21))
        rect(-116, -23, 230, 41, "151b25", 2)
        txt("ДИРЕКТОР" if b else "ВИЦЕ-ПРЕЗИДЕНТ", 0, -2, 18, gold, 214)
        pop()
    pop()
    pop()
    if not final and i > 594:
        glow(239, 505, 270, gold, 0.17 * hit(i, 610, 12))
