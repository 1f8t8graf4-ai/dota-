"""One street, in metres. Traffic, frontages, lights and spire."""

import numpy as np, math
from math import sin, cos, pi
from random import Random
from functools import lru_cache
from PIL import Image, ImageFont, ImageDraw


def atlas():
    im = Image.new("L", (1024, 128 * 16))
    d = ImageDraw.Draw(im)
    for i, word in enumerate(
        [
            "АПТЕКА",
            "КОФЕ",
            "ОПТИКА",
            "ГАЛЕРЕЯ",
            "МОСКВА",
            "РЕСТОРАН",
            "ЦВЕТЫ",
            "КНИГИ",
            "ПЕКАРНЯ",
            "ТЕАТР",
            "ОТЕЛЬ",
            "БИБЛИОТЕКА",
            "БАНК",
            "ТВЕРСКАЯ",
            "ЦЕНТР",
            "М",
        ]
    ):
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", min(102, int(1380 / len(word))))
        d.text((512, 64 + i * 128), word, fill=255, font=font, anchor="mm")
    return im


@lru_cache(None)
def rgb(h):
    return tuple(n / 255 for n in bytes.fromhex(h))


def avenue(district=None):
    r = Random(81)
    out = []
    lamps = []

    def quad(a, b, c, d, co, k=0, w=1, h=1):
        col = (*rgb(co), k)
        A = (*a, *col, 0, 0)
        B = (*b, *col, w, 0)
        C = (*c, *col, w, h)
        D = (*d, *col, 0, h)
        out.extend((A, B, C, A, C, D))

    def box(x, y, z, w, d, h, c, s="212a43", t="4f637e", kind=0):
        a, b = x - w / 2, x + w / 2
        l, m = y - d / 2, y + d / 2
        q = z + h
        for yy in (l, m):
            quad((a, yy, z), (b, yy, z), (b, yy, q), (a, yy, q), c, kind, w, h)
        for xx in (a, b):
            quad((xx, l, z), (xx, m, z), (xx, m, q), (xx, l, q), s, kind, d, h)
        quad((a, l, q), (b, l, q), (b, m, q), (a, m, q), t)

    def rod(a, b, d, c):
        a = np.array(a)
        b = np.array(b)
        for ax in np.eye(3):
            off = ax * d
            quad(a - off, a + off, b + off, b - off, c)

    def glow(x, y, z, r, c):
        lamps.append((x, y, z, r, *rgb(c)))

    for side in (-1, 1):
        box(116, side * 16, -0.15, 350, 10, 0.36, "8294a6", "304263", "354660")
        for i in range(-1, 8):
            x = i * 22 + 4.5
            y = side * 16.8
            z = r.choice([16, 19, 22, 25, 31, 34])
            if i >= 6:
                z = 17 - 6 * (i - 6)
            color = r.choice(["536585", "59627c", "425779", "2e4666", "71555a"])
            box(x, y + side * 7, 0, 21.6, 14, z, color, "354462", "37506c", 1)
            for dz in [4.6, 5, z - 1, z]:
                box(x, y, 0.08 + dz, 21.9, 0.85, 0.23, "8b8390", "344769", "68738b")
            for j in range(8):
                box(x - 10.5 + j * 3, y, 4.7, 0.32, 0.5, z - 5.3, "47546e", "283553")
            if i % 2:
                box(x + 3, y + side * 5, z - 0.1, 8, 7, 2.4, "435677")
            for j in range(3):
                X = x + 7 * (j - 1)
                box(X, y, 0, 6.85, 0.65, 4.44, "131c33")
                Y = y - 0.35 * side
                quad(
                    (X - 3, Y, 0.55),
                    (X + 3, Y, 0.55),
                    (X + 3, Y, 3.3),
                    (X - 3, Y, 3.3),
                    r.choice(["ffbf71", "ffe5ae", "98ddff", "ffc490"]),
                    2,
                    6,
                    2.75,
                )
                for k in range(5):
                    box(X - 3 + 1.5 * k, Y, 0.2, 0.11, 0.21, 3.2, "243651")
                box(X, Y, 3.24, 6.3, 1, 0.13, "f9c67f")
                u = Y - 0.14 * side
                quad(
                    (X + side * 2.7, u, 3.4),
                    (X - side * 2.7, u, 3.4),
                    (X - side * 2.7, u, 4.3),
                    (X + side * 2.7, u, 4.3),
                    r.choice(["ffd897", "ff8164", "b3eaff"]),
                    10 + r.randrange(13),
                )
                if i < 6:
                    glow(X, Y - side * 0.75, 2, 4.5, "ff9a42")
            if district:
                district.block(box, quad, rod, glow, x, side, i, z)
            for j in range(0 if district else 4):
                X = x + r.uniform(-10, 10)
                Y = side * r.uniform(12.1, 15.7)
                height = r.uniform(1.55, 1.9)
                rod((X, Y, 1.55), (X, Y, height + 0.24), 0.108, "c48a69")
                box(X, Y, 0.87, 0.39, 0.33, 0.79, r.choice(["131e31", "2a3551", "9e4735"]))
                for s in (-1, 1):
                    rod((X + s * 0.19, Y, 0.2), (X, Y, 1.1), 0.082, "131e31")
                if j % 2 == 0:
                    for m in range(10):
                        a = m * pi / 5
                        b = a + pi / 5
                        quad(
                            (X, Y, 2.13),
                            (X + 0.7 * sin(a), Y + 0.7 * cos(a), 1.91),
                            (X + 0.7 * sin(b), Y + 0.7 * cos(b), 1.91),
                            (X, Y, 2.13),
                            "753340" if i % 2 else "182641",
                        )
            for j in range(3):
                X = x + r.uniform(-8, 8)
                Y = side * r.uniform(51, 91)
                box(X, Y, 0, 19, 20, r.uniform(29, 72), "253c5e", "182d50", "1c3157", 1)
        for j in range(-2, 16):
            x = 16 * j + 5
            y = 11.46 * side
            box(x, y, 0.05, 0.22, 0.22, 8, "1d2c49")
            box(x, y, 0.16, 0.41, 0.41, 1.32, "1c2438")
            for a in range(2):
                t = side * (8.4 + a * 6)
                rod((x, y, 6.72), (x, t, 7.88), 0.065, "28425a")
                rod((x, y, 7.94), (x, t, 7.94), 0.081, "31415b")
                box(x, t, 7.65, 1.06, 0.53, 0.27, "26394f")
                box(x, t, 7.56, 0.96, 0.46, 0.115, "fff3cc", "ffe693")
                glow(x, t, 7.51, 4.1, "ffab53")
            if j % 2 == 0:
                rod((x, y, 7.23), (x, 0, 6.7), 0.018, "202e44")
                rod((x, side * 6.4, 6.93), (x + 32, side * 6.4, 6.93), 0.014, "14253e")
            for k in range(5):
                box(x + 3.2 * k, y, 0.22, 0.105, 0.105, 0.92, "20324a")
            for k in [0.52, 1.09]:
                box(x + 8, y, k, 16, 0.061, 0.065, "62738a")
        for j in range(12):
            x = 190 + j * 13
            y = side * r.uniform(62, 102)
            box(x, y, 0, 14, 15, r.uniform(29, 72), "334263", "2a3d60", "35516c", 1)
        # Set the last blocks back from the square so the wings meet the street.
        for i in range(5):
            x = 186 + 19 * i
            y = side * (29 + 6 * i)
            z = 18 - 2 * i
            box(x, y, 0, 18, 19, z, "475675", "354466", "394c65", 1)
            box(x, y, z, 18.5, 19.5, 0.47, "92887e", "866957")
    if district:
        district.crown(box, quad, rod, glow)
        return np.array(out, "f"), np.array(lamps, "f")
    # The illuminated stepped crown closes the avenue.
    # A continuous plinth and stepped wings interlock with the central shaft.
    box(305, 4, 0, 52, 94, 18, "605a61", "806055", "967961", 1)
    for side in (-1, 1):
        for i in range(2):
            y = 4 + side * (27 + 10 * i)
            h = 47 - 16 * i
            box(306, y, 0, 43, 16, h, "605a61", "986f58", "977259", 1)
            box(306, y, h, 44, 16, 0.75, "d6aa79", "f7c478")
            for j in (-6, -3, 0, 3, 6):
                box(284.35, y + j, 17, 0.55, 0.51, h - 17, "be885b", "dc9f62")
    for j in range(-15, 16):
        box(278.8, 4 + 3 * j, 0, 0.9, 0.8, 18, "aa8254", "e5b369")
    box(279, 4, 18, 1.65, 95, 1, "e3af67", "ffe3a3")
    for z, w, h in [
        (0, 49, 56),
        (56, 38, 28),
        (84, 29, 14),
        (98, 21, 10),
        (108, 14, 9),
        (117, 7, 6),
        (123, 3, 6),
    ]:
        box(304, 4, z, w, w, h, "99775d", "b58e6c", "c8ac75", 1)
        box(304, 4, z + h, w + 1, w + 1, 0.75, "ffd894", "ffdd91")
        for i in range(-int(w / 6), int(w / 6) + 1):
            box(304 - w / 2, 4 + 3 * i, z, 0.53, 0.51, h, "ffcf87", "e8ab61")
            glow(303 - w / 2, 4 + 3 * i, z + h, 6, "eaa158")
    rod((304, 4, 129), (304, 4, 148), 0.58, "ffc559")
    glow(304, 4, 148, 18, "ff5639")
    for j in range(5):
        a = j * 2 * pi / 5
        rod((304, 4, 148), (304, 4 + 3 * sin(a), 148 + 3 * cos(a)), 0.63, "ffbb58")
    return np.array(out, "f"), np.array(lamps, "f")
