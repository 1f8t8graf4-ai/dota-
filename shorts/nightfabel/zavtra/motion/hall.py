"""One continuous crane shot through the double-height Voodoo hall."""

from stage import *
from scipy.interpolate import CubicSpline

gold = "d19552"
copper = "a05029"
warm = "ffba60"
oak = "663024"
ink = "191829"


def woodcut():
    im = Image.new("RGB", (1400, 920), "#ffdfaa")
    d = ImageDraw.Draw(im)
    d.ellipse((559, 85, 1000, 526), "#d84929")
    r = random.Random(27)
    for i in range(32):
        x = r.randrange(1400)
        y = r.randrange(65, 384)
        d.rounded_rectangle((x, y, x + r.randrange(60, 300), y + 5), 2, "#ffe6b9")
    d.polygon(
        [
            (0, 647),
            (322, 499),
            (558, 263),
            (665, 266),
            (871, 480),
            (1400, 652),
            (1400, 920),
            (0, 920),
        ],
        "#365475",
    )
    d.polygon(
        [
            (450, 372),
            (558, 263),
            (665, 266),
            (805, 411),
            (648, 327),
            (674, 372),
            (598, 317),
            (503, 427),
            (539, 346),
        ],
        "#fef2cc",
    )
    for j, c in enumerate(["#203a50", "#13616b", "#134554", "#0c293b"]):
        pts = [
            (x, 535 + j * 84 + int(70 * cos(0.006 * x + j * 1.1) + 20 * sin(0.014 * x - j)))
            for x in range(-2, 1405, 4)
        ]
        d.polygon(pts + [(1402, 925), (-2, 925)], c)
        d.line(pts, "#e8c38b", 6)
        for k in range(1, 7):
            d.line([(x, y + 11 * k) for x, y in pts], "#be9964", 1)
    for x, y in [(280, 197), (350, 164), (209, 245)]:
        d.line([(x - 26, y - 10), (x, y), (x + 18, y - 16)], "#272131", 5)
    d.rectangle((1244, 75, 1296, 189), "#aa3322")
    for j in range(3):
        d.rectangle((1253, 83 + 34 * j, 1286, 110 + 34 * j), outline="#ffce8f", width=4)
    return im


art = woodcut()
print_id = texture(art)


def arc(o, x, y, z, r, w, h, ang, c, mat=0, count=42):
    for j in range(count):
        a = (j + 0.5) * ang / count
        o.box(
            (x + r * sin(a), y, z + r * cos(a)), (r * ang / count * 1.025, h, w), c, 0, mat, ry(a)
        )


def booth():
    o = Model()
    for j in range(-6, 7):
        a = j * 0.245
        R = ry(a)
        for rad, y, w, h, depth, c, r in [
            (1.74, 0.17, 0.46, 0.28, 1.0, "42212a", 0.046),
            (1.72, 0.45, 0.51, 0.31, 0.98, "af442d", 0.11),
            (2.14, 0.91, 0.53, 1.08, 0.32, "8f2d20", 0.115),
            (2.15, 1.46, 0.53, 0.038, 0.17, gold, 0.016),
        ]:
            o.box((rad * sin(a), y, rad * cos(a)), (w, h, depth), c, r, 1 if c == gold else 0, R)
    for y, r, h, c, m in [
        (0.05, 0.46, 0.09, gold, 1),
        (0.38, 0.09, 0.75, copper, 1),
        (0.74, 0.97, 0.11, gold, 1),
        (0.803, 0.94, 0.06, "28202a", 1),
        (0.94, 0.13, 0.26, warm, 6),
        (0.98, 0.15, 0.035, gold, 1),
    ]:
        o.cyl(0, y, 0, r, h, c, m)
    for x, z in [(-0.51, 0.3), (-0.21, 0.56), (0.51, -0.24), (0.48, 0.12)]:
        o.cyl(x, 0.959, z, 0.083, 0.25, "edb779", 1)
    for x in [-0.54, 0.54]:
        o.cyl(x, 0.26, -1.34, 0.27, 0.5, copper, 1)
        o.cyl(x, 0.55, -1.34, 0.43, 0.22, "bd563b")
    return o


def build():
    shell, furn, decor, lamp = [Model() for _ in range(4)]
    shell.box((0, -0.17, -6), (38, 0.34, 40), "393040", 0, 4)
    shell.box((0, 13, -6), (38, 0.4, 40), ink)
    shell.box((0, 6, -23.5), (38, 14, 0.62), "291d29")
    for x in range(-18, 19, 3):
        shell.box((x, 12.55, -6), (0.22, 0.6, 40), "61373a")
    for z in range(-23, 15, 4):
        shell.box((0, 12.36, z), (38, 0.41, 0.42), copper, 0, 1)
        shell.box((0, 0.003, z), (38, 0.005, 0.023), "86654f")
    for x in range(-18, 19, 3):
        shell.box((x, 0.003, -6), (0.021, 0.005, 40), "755855")
    for j in range(4):
        shell.box(
            (0, 0.1 + j * 0.20, -21.0 - j * 0.38), (17 - j * 0.4, 0.2, 4.4 - j * 0.76), ink, 0.06
        )
        lamp.box((0, 0.17 + j * 0.2, -18.79 - j * 0.76), (16.9 - j * 0.4, 0.05, 0.04), warm, 0, 7)
    for x in [-1, 1]:
        shell.box((x * 16, 6, -5), (1, 14, 39), ink)
        shell.box((x * 13.6, 4.73, -5), (7, 0.68, 39), "431e25", 0.08)
        for h in [4.51, 4.89, 6.34]:
            shell.box((x * 10.08, h, -5), (0.1, 0.09, 39), warm, 0, 6 if h < 6 else 1)
        for j in range(-46, 28):
            shell.box((x * 10.13, 5.67, j * 0.5), (0.049, 1.32, 0.05), gold, 0, 1)
        for z in range(-21, 15, 6):
            shell.cyl(x * 10.7, 6, z, 0.43, 12.7, "4c2b31", 1)
            for y in [0.3, 4.3, 5.27, 11.75]:
                shell.cyl(x * 10.7, y, z, 0.51, 0.15, gold, 1)
            for y in [2.0, 7.55]:
                for j in range(5):
                    lamp.cyl(
                        x * 15, y, z + j * 0.44, 0.054, 3.8, "ff8e52" if x > 0 else "34cde7", 7
                    )
        for j in range(40):
            h = 7.6 + 3.3 * sin(j * 0.247)
            decor.box((x * (4.7 + j * 0.32), h / 2, -22.79), (0.16, h, 0.42), gold, 0.03, 1)
            lamp.box((x * (4.63 + j * 0.32), h / 2, -22.56), (0.035, h, 0.036), "ff9245", 0, 6)
    b = booth()
    for s in [-1, 1]:
        for j in range(6):
            z = 9 - 5.53 * j
            furn.copy(b, (s * 7.42, 0.02, z), ry(s * 1.39))
            furn.copy(b, (s * 12.98, 5.1, z), ry(s * 1.63))
        for z in [6.8, -15.65]:
            furn.copy(b, (s * 2.9, 0.015, z), ry(s * 0.55 if z > 0 else s * 2.55))
    # Cards on the two tables closest to the camera.
    for x, z, title, price in [
        (-2.87, 6.65, "MILANO", "2 850 €"),
        (-7.3, 3.54, "ROMA", "3 400 €"),
    ]:
        im = Image.new("RGB", (800, 410), "#ffedcc")
        d = ImageDraw.Draw(im)
        d.rectangle((15, 15, 785, 395), outline="#a74a28", width=6)
        label(d, (400, 130), title, 103, "#622727")
        label(d, (400, 278), price, 111, "#241421")
        R = ry(-0.37) @ rx(-0.68)
        furn.box((x, 1.34, z), (1.6, 0.82, 0.057), gold, 0.02, 1, R)
        furn.panel(np.array([x, 1.34, z]) + R[:, 2] * 0.033, 1.58, 0.81, texture(im), R, m=5.32)
        furn.cyl(x, 1.03, z, 0.026, 0.55, gold, 1)
    # Circular dance floor and suspended concentric light sculpture.
    shell.cyl(0, 0.026, -6, 5.55, 0.04, "1e2231", 4, 128)
    for k in [3.7, 4.93, 5.08, 5.44]:
        arc(lamp, 0, 0.055, -6, k, 0.042, 0.022, 2 * pi, "ffb668", 6, 104)
    for j in range(24):
        a = j * pi / 12
        lamp.box(
            (2.44 * sin(a), 0.058, -6 + 2.44 * cos(a)), (0.02, 0.012, 4.9), gold, 0, 1, ry(a)
        )
    for j in range(5):
        arc(decor, 0, 9.12 + j * 0.44, -6, 3.48 + j * 0.74, 0.19, 0.31, 2 * pi, copper, 1, 84)
        arc(lamp, 0, 8.94 + j * 0.44, -6, 3.48 + j * 0.74, 0.15, 0.052, 2 * pi, warm, 7, 84)
    for j in range(80):
        a = j * pi / 40
        h = 2.1 + 0.92 * cos(5 * a)
        x, z = 4.26 * sin(a), -6 + 4.26 * cos(a)
        decor.cyl(x, 10.6, z, 0.014, 3.65, gold, 1, 8)
        lamp.cyl(x, 8.85 - h / 2, z, 0.082, h, "ffa447", 5.85, 10)
    # Backlit bar, individual bottles and fluted brass front.
    furn.box((0, 1.53, -20.3), (14, 1.54, 1.6), oak, 0.16)
    furn.box((0, 2.38, -20.3), (14.36, 0.18, 2.0), "e9bb86", 0.08, 1)
    lamp.box((0, 2.22, -19.35), (14.1, 0.07, 0.07), warm, 0, 7)
    for j in range(-53, 54):
        furn.cyl(j * 0.129, 1.48, -19.49, 0.042, 1.34, gold, 1, 8)
    for j in range(-5, 6):
        x = j * 1.19
        furn.cyl(x, 1.27, -18.48, 0.06, 1.07, gold, 1)
        furn.cyl(x, 1.81, -18.48, 0.39, 0.2, "b1482c")
        furn.cyl(x, 0.79, -18.48, 0.27, 0.12, ink)
    rng = random.Random(16)
    for j in range(-32, 33):
        x = j * 0.204
        h = rng.uniform(0.25, 0.55)
        c = rng.choice(["22777b", "e58429", "8d3746", "436654", "bcad78"])
        furn.cyl(x, 2.47 + h / 2, -20.65, 0.079, h, c, 1, 9)
        furn.cyl(x, 2.51 + h, -20.65, 0.036, 0.16, c, 1, 9)
        furn.cyl(x, 2.62, -20.65, 0.081, 0.099, "f6cf91", 0, 9)
    for w, h, z, c, m in [
        (9.42, 6.51, -22.74, "3a161d", 0),
        (9.05, 6.16, -22.49, gold, 1),
        (8.64, 5.81, -22.32, ink, 0),
        (8.21, 5.46, -22.16, warm, 6),
    ]:
        shell.box((0, 6.21, z), (w, h, 0.22), c, 0.035, m)
    shell.panel((0, 6.21, -22.02), 8, 5.26, print_id, m=5.1)
    return shell, furn, decor, lamp


hall = functools.lru_cache(None)(build)
rail = CubicSpline(
    [921, 951, 979, 1006, 1035, 1058, 1084, 1106, 1116],
    [
        [-4.5, 11.7, 13, 0, 1, -7, 100, -0.05],
        [-5, 10.2, 12.7, -1, 1, -8, 104, -0.055],
        [-6.43, 6.43, 11.6, -3.3, 1, -5.7, 103, -0.042],
        [-5.21, 3.48, 7.25, -2.53, 1.21, -6.51, 97, 0.041],
        [-1.85, 3.03, 4.51, 0.29, 4.01, -13, 103, 0.043],
        [0.58, 2.81, -1.2, 0, 4.74, -17, 86, 0.019],
        [0.49, 4.45, -10, 0, 5.85, -21, 68, 0.007],
        [0, 6.14, -17.1, 0, 6.21, -22.02, 62, 0],
        [0, 6.21, -18.4, 0, 6.21, -22.02, 62, 0],
    ],
)


def fly(i):
    shell, seats, ribs, lights = hall()
    a = rail(i)
    begin(a[:3], a[3:6], a[6], 1, a[7])
    main["ignite"].value = ease(i, 1021, 1045)
    main["time"].value = i / 30
    draw(shell)
    if i >= 963:
        draw(seats, (0, -2.6 * (1 - ease(i, 963, 985)) ** 2, 0))
    if i >= 993:
        draw(ribs, (0, 13 * (1 - ease(i, 993, 1024)) ** 3, 0))
    if i >= 1021:
        main["ignite"].value = ease(i, 1021, 1045)
        draw(lights)
    return finish(1.5 + 3 * ease(i, 1010, 1040))
