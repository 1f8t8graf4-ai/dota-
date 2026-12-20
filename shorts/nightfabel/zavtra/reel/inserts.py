from rooms import *


def sheet(k, w=24):
    box(0, 0, 0, w, w * 1.25, 0.09, "eae6d8", 8)
    box(0, 0, 0.052, w, w * 1.25, 0.02, "ffffff", 8, tex=paper(k))


def nib(x, y, angle, z):
    with at(x, y, z, d=angle):
        tube((0, 0, 0), (0, 1.53, 0.39), 0.28, gold, 2, ((-1, 0), (1, 1)))
        tube((0, 1.52, 0.38), (0, 13, 3.25), 0.395, "101821", 2)
        for k in (1.57, 8.5, 8.74, 13):
            tube((0, k, k * 0.25), (0, k + 0.12, k * 0.25 + 0.03), 0.425, gold, 2)
        tube((0.32, 9, 2.4), (0.32, 12.85, 3.32), 0.077, gold, 2)


def sign(u):
    path = [
        (-5, -10.07),
        (-4, -8.13),
        (-4.3, -10.02),
        (-2.87, -8.96),
        (-3.9, -10.34),
        (-1.9, -9.6),
        (-1.52, -9.97),
        (-0.83, -9.24),
        (-1.16, -9.98),
        (0.1, -9.75),
        (1.2, -8.87),
        (0.21, -9.95),
        (2.6, -9.3),
        (3.1, -9.54),
        (-3.4, -10.42),
        (3.75, -9.74),
    ]
    if u < 0:
        return
    x, y = path[0]
    f = 15 * ease(u / 0.59)
    for i, (a, b) in enumerate(path[1:]):
        if i >= f:
            break
        q = min(1, f - i)
        xx = x + (a - x) * q
        yy = y + (b - y) * q
        tube((x, y, 0.089), (xx, yy, 0.089), 0.054, "203e84", 6, n=7)
        x, y = xx, yy
    if u < 0.74:
        k = ease((u - 0.56) / 0.17)
        nib(x + 13 * k, y + 6 * k, -52, 0.1 + 5 * k)
    if u >= 0.63:
        h = 10 * (1 - ease((u - 0.63) / 0.124)) + 16 * ease((u - 0.79) / 0.14)
        with at(5, -9.4, 0.15 + h, d=-17):
            if h < 9:
                tube((0, 0, 0), (0, 0, 0.38), 3.25, "282631", 5, n=48)
                tube((0, 0, 0.38), (0, 0, 0.71), 3.21, gold, 2, n=48)
                tube((0, 0, 0.72), (0, 0, 5), 1.32, "61281b", 1)
                ball(0, 0, 5.1, 4, 4, 3, "81361d", 1)
        if u >= 0.754:
            with at(5, -9.4, 0.137, d=-17):
                box(0, 0, 0, 6.42, 6.42, 0.009, "ffffff", 6, tex=paper("seal"))


def document(k, u, ink):
    focus = {
        "sign": -8.6,
        "bank": -6.19,
        "file": -1.6,
        "club": 1.4,
        "out": 1,
        "no": 1,
    }.get(k, 0)
    if k == "file":
        focus = 6.9 - 12.5 * ease(u)
    if k == "sign":
        focus = 4.65 - 13.25 * ease((u - 0.14) / 0.185) if u < 0.36 else -8.6
    zoom = 38 if k == "sign" and u > 0.31 else 43
    z = 56 - 4 * u if k != "sign" else 56 - 10 * ease((u - 0.15) / 0.23)
    cam(
        (-3 * (1 - ink) + 2 * u, focus - 6 * (1 - ink), z),
        (0, focus, 0),
        48,
        (-0.6, 0.6, 1),
        66,
    )
    for j in range(10):
        box(0, j * 7 - 32, -1.62, 94, 6.98, 2, "693921", 1, 0.048)
    with at(0, 0, -0.32, d=-4.5):
        box(0, 0, 0, 26, 32, 0.48, "102e38", 5, 0.15)
        for j in (-1, 1):
            box(12.7 * j, 0, 0.246, 0.024, 31, 0.02, gold, 2)
    with at(0, 0, 0.01, d=2.8 - 2 * u if not ink else 0):
        sheet(k)
        if k == "sign":
            sign(max(-0.5, (u - 0.32) / 0.68))
        if k == "file":
            nib(16 - 27 * ease(u * 2.7), -2, -83, 1)
        if k == "bank":
            for j in range(int(53 * ease(2 * u))):

                def spot(j):
                    return (
                        7.95 * cos(j * 0.12) - 3.4,
                        -7.12 + 2.38 * sin(j * 0.12) + 0.016 * j,
                        0.091,
                    )

                tube(spot(j), spot(j + 1), 0.064, "b83831", 0, n=6)


def mobile(u, ink):
    cam((5 - 6 * u, -3, 24 - 3 * u), (0, 0, 0), 43)
    sky(ink, True)
    with at(0, 0, 0, a=17 * u - 13, d=4 - 9 * u):
        phone()
    with at(-2.85, -6, -2, d=18):
        ball(0, -2, -1, 8, 14, 5, "cf8861")
        tube((-1, -3, 1), (-1, 4, 3.2), 1.12, "f1b386", 0, squircle)
        for i in range(4):
            ball(6.6 - i * 0.65, 4 - i * 2.1, 1, 1.71, 1.97, 2.7, "e19d73")


def luggage(t, ink):
    box(0, -4, 0, 150, 8, 91, "2c313a", 5, 3)
    box(0, 25, -31, 176, 77, 13, "372b2d", 5, 5)
    for i in range(-18, 19):
        for j in (1, -1):
            tube(
                (i * 10 - 23 * j, -1, -24.39),
                (i * 10 + 23 * j, 61, -24.39),
                0.087,
                "b17b56",
                n=5,
            )
    sky(ink, True)
    with at(0, 0, 0, a=-14 + sin(t * 3) * 2):
        leather = "652f22"
        ball(0, 9, 0, 57, 20, 33, leather, 5, squircle, 56)
        ball(0, 12, 0, 55, 5, 30, "240f12", 5, squircle, 52)
        for j in range(3):
            for i in range(3):
                with at(
                    (i - 1) * 15.23,
                    18.72 + (i + j) % 3 * 1.32,
                    (j - 1) * 6.73,
                    a=6 * sin(i * 25 + j),
                    d=5 * sin(i - j),
                ):
                    for k in range(8):
                        box(
                            0.12 * sin(k),
                            k * 0.4,
                            0,
                            14,
                            0.39,
                            6.18,
                            "9aa781" if k % 2 else "bfc19b",
                            8,
                        )
                    with at(0, 3.04, 0, b=-90):
                        box(0, 0, 0, 14, 6.18, 0.05, "ffffff", 8, tex=paper("note"))
                    box(1, 1.63, 0, 2.74, 3.14, 6.37, "e5d7ac", 8)
                    for x in (-0.17, 2.17):
                        box(x, 1.63, 0, 0.14, 3.16, 6.39, "cc8b3c", 0)
        for l in (-1, 1):

            def lip(a, h=0):
                return (
                    28.1 * cos(a),
                    20.43 + h + 2.0 * cos(2 * a) + 0.63 * sin(7 * a),
                    l * (15.9 * sin(a) + 0.31 * cos(9 * a)),
                )

            for j in range(44):
                a = j * pi / 44
                b = (j + 1) * pi / 44
                tube(lip(a), lip(b), 1, leather, 5)
                tube(lip(a, 0.91), lip(b, 0.91), 0.22, gold, 2)
                for dh in (-1.45, -3.92):
                    tube(lip(a, dh), lip(b, dh), 1.84, leather, 5, n=12)
            for x in [-12, 12]:
                box(x, 12, l * 15, 3.8, 11, 2, leather, 5, 0.62)
                ball(x, 13, l * 16, 1.3, 1.3, 0.46, gold, 2)

            def handle(j):
                a = j * pi / 32
                return (
                    12.5 * cos(a),
                    16 + (14 if l < 0 else -11) * sin(a),
                    l * (15.3 + 2.21 * sin(a)),
                )

            for j in range(32):
                tube(handle(j), handle(j + 1), 1.06, leather, 5, n=12)
