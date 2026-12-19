"""Two sides of the skyscraper. Coordinates in metres, +Y up, +Z toward the visitor."""

from design import *
from cast import player, wash
import office as axis_office


def bank(i):
    if i < 455:
        return axis_office.bank(i)
    office(i, i >= 511)


@memo(None)
def city(b):
    rng = random.Random(144 + b)
    scene = Model()
    # Balcony breaks, variation in floor heights and atmospheric perspective.
    sky = Image.new("RGB", (512, 1024))
    p = ImageDraw.Draw(sky)
    for y in range(1024):
        q = y / 1024
        palette = (
            ([15, 22, 46], [102, 103, 143], [242, 149, 101], [253, 198, 130], [132, 115, 117])
            if b
            else ([15, 28, 63], [77, 125, 179], [205, 161, 155], [255, 205, 160], [67, 98, 134])
        )
        ys = [0, 0.29, 0.409, 0.457, 0.68]
        rgb = [int(np.interp(q, ys, c)) for c in zip(*palette)]
        p.line((0, y, 512, y), tuple(rgb))
    scene.panel((0, -1, -64), 116, 76, texture(sky), m=5.13)
    for k in range(3):
        for j in range(27):
            x = (j - 13) * (3.1 - 0.48 * k)
            z = -53 + 11 * k + rng.uniform(-1.5, 1.5)
            h = rng.uniform(-0.6, 3.8) - k * 1.52
            w = rng.uniform(1.3, 3.1) - k * 0.29
            scene.box((x, h - 7, z), (w, 14, w * 0.85), ["786877", "514c63", "343750"][k])
            scene.box((x, h + 0.07, z), (w * 0.6, 0.14, w * 0.58), "61586a")
            for n in range(18):
                row = h - 0.22 - 0.37 * n
                if rng.random() < 0.54:
                    scene.box(
                        (x, row, z + w * 0.427),
                        (w * 0.87, 0.078, 0.02),
                        rng.choice(["6b7792", "a38378", "535875"]),
                        m=5.1,
                    )
                for c in range(4):
                    if rng.random() < 0.26:
                        scene.box(
                            (x + (c - 1.5) * w * 0.204, row, z + w * 0.439),
                            (0.101, 0.112, 0.02),
                            rng.choice(["ffc380", "f4cb9a", "7297be"]),
                            m=5.57,
                        )
    for j in range(3):
        x = [-3.1, 1.45, 4.7][j] if b else [-3.1, 1.54, 4.6][j]
        z = -14 - 2 * j
        if b:
            # Alternating floor outlines and diagonal corner braces.
            h = [3.78, 4.64, 2.34][j]
            for k in range(44):
                a = (k * 0.027 if j != 1 else -0.52) + j * 0.17
                y = h - k * 0.179
                R = ry(a)
                scene.box((x, y, z), (1.72, 0.181, 1.48), "23314a", R=R)
                scene.box(
                    (x, y + 0.067, z),
                    (1.754, 0.013, 1.53),
                    "ad7455" if k % 4 else "dfab73",
                    m=5.2,
                    R=R,
                )
                for n in range(9):
                    scene.box(
                        [x, y, z] + R @ [(n - 4) * 0.187, 0, 0.749],
                        (0.162, 0.11, 0.015),
                        rng.choice(["434860", "354a5c", "2c334a", "384568", "ebad6c"]),
                        m=5.21,
                        R=R,
                    )
        elif j == 0:
            for k in range(6):
                h = 4.36 - k * 0.5
                w = 0.33 + k * 0.336
                scene.box((x, h - 4, z), (w, 8, w * 0.91), "978079")
                scene.box((x, h, z), (w + 0.033, 0.055, w * 0.92), "f4bf80", m=5.72)
                for n in range(-1 - k, 2 + k):
                    xx = x + 0.125 * n
                    scene.box((xx, h - 0.25, z + w * 0.46), (0.069, 0.35, 0.027), "574957")
                    scene.box(
                        (xx, h - 0.155, z + w * 0.469), (0.031, 0.153, 0.032), "ffcb84", m=6
                    )
            scene.tube((x, 4.32, z), (x, 5.69, z), 0.075, "ffdb9c", 5.81, end=0.007)
            scene.ball((x, 5.694, z), (0.042, 0.043, 0.042), "ff4332", 6.6)
        else:
            scene.box((x, -2, z), (1.6, 6 - j * 0.51, 1.48), "585164")
            for k in range(18):
                scene.box(
                    (x, 0.71 - k * 0.193, z),
                    (1.61, 0.03, 1.5),
                    "fcb373" if k % 7 == 0 else "90828a",
                    m=5.3,
                )
    return scene


@memo(None)
def room(b):
    m = Model()
    m.box((0, -0.074, 0.12), (6, 0.146, 5.2), "2a2a3a", m=3)
    for x in [-2.4, -1.58, -0.589, 0.578, 1.61, 2.45]:
        m.box((x, 1.34, -1.76), (0.047, 3.62, 0.091), "121622")
        m.box((x + 0.024, 1.34, -1.71), (0.007, 3.62, 0.013), "ae8c6b", m=0.64)
    for y in [0.18, 0.87, 2.22, 2.93]:
        m.box((0, y, -1.75), (6.1, 0.033, 0.08), "1a2331")
    for s in (-1, 1):
        m.box((1.41 * s, 1.51, -0.61), (0.22, 3.22, 1.91), "422d28", m=3)
        for k in range(18):
            m.box(
                (1.3 * s, 1.48, -1.53 + 0.103 * k),
                (0.108, 3.33, 0.048),
                "844f36" if b else "32404e",
                m=0.32,
            )
        m.box((1.221 * s, 1.45, -1.17), (0.011, 3.24, 0.018), "ffe6ac", m=6)
    m.box((0, 0.515, -1.263), (2.7, 0.302, 0.39), "28242a", 0.014, m=3)
    m.box((0, 0.678, -1.256), (2.71, 0.031, 0.41), "905d42", 0.006, m=3)
    m.box((0, 0.654, -1.063), (2.71, 0.008, 0.01), "ffbd6a", m=6.47)
    for side in (-1, 1):
        for j in range(9):
            h = 0.112 + j % 4 * 0.049
            m.box(
                (side * (0.511 + 0.037 * j), 0.692 + h / 2, -1.15),
                (0.031, h, 0.16),
                ["192334", "906047", "bc9f73", "313240"][j % 4],
            )
            m.box((side * (0.511 + 0.037 * j), 0.738, -1.061), (0.03, 0.006, 0.02), "c69851")
    return m


@memo(None)
def seat(b):
    m = Model()
    skin = "4b291e" if b else "162231"
    edge = "986343" if b else "4d5e67"
    # Cantilevered arms with metal caps and piped upholstery.
    m.box((0, 0.465, 0.05), (0.58, 0.12, 0.524), skin, 0.056)
    m.cyl(0, 0.248, 0, 0.041, 0.417, "59616e", 0.86)
    for s in (-1, 1):
        x = s * 0.304
        m.box((x, 0.695, 0.024), (0.066, 0.055, 0.375), skin, 0.025)
        m.box((x, 0.663, 0.024), (0.064, 0.015, 0.362), "b78959", 0.007, 1)
        m.tube((x, 0.67, 0.154), (x, 0.422, 0.012), 0.016, "916955", 1)
        m.box((s * 0.289, 0.919, -0.133), (0.022, 0.853, 0.048), "776762", 0.009, 1, rx(-0.102))
    m.box((0, 0.903, -0.164), (0.598, 0.956, 0.126), skin, 0.061, 0.14, rx(-0.105))
    m.box((0, 1.238, -0.121), (0.568, 0.195, 0.133), skin, 0.062, 0.1, rx(-0.108))
    for j in range(8):
        y = 0.565 + j * 0.079
        m.box((0, y, -0.074 - (y - 0.565) * 0.107), (0.525, 0.08, 0.102), skin, 0.037)
    for s in [-1, 1]:
        m.tube((s * 0.256, 0.563, -0.051), (s * 0.256, 1.17, -0.116), 0.0025, edge)
        m.tube((s * 0.233, 1.18, -0.054), (s * 0.233, 1.301, -0.068), 0.0025, edge)
    return m


def workstation(m):
    # Low-profile keyboard with separate modifier keys, space bar and aluminium rim.
    m.box((0, 0.766, 0.409), (0.342, 0.012, 0.121), "727883", 0.005, 0.65)
    m.box((0, 0.772, 0.409), (0.334, 0.006, 0.114), "151820", 0.003)
    for j in range(5):
        row = [
            [1, 1, 1, 7, 1, 1, 1, 1, 1],
            [2] + [1] * 11 + [3],
            [1.75] + [1] * 12 + [2.25],
            [1.5] + [1] * 13 + [1.5],
            [1] * 14 + [2],
        ][j]
        x = -0.16
        for units in row:
            w = units * 0.02
            m.box(
                (x + w / 2, 0.777, 0.366 + j * 0.021), (w - 0.002, 0.008, 0.018), "313744", 0.002
            )
            x += w
    # Mouse shell lofted across the wheel, palm swell and tapering heel.
    mouse = Model()
    mouse.box((0, 0.765, 0), (0.056, 0.011, 0.098), "10151e", 0.005)
    z = np.linspace(-0.056, 0.054, 29)
    t = np.linspace(-pi / 2, pi / 2, 27)
    a, b = np.meshgrid(t, z)
    u = np.clip((b + 0.056) / 0.11, 0, 1)
    w = 0.032 * (0.89 + 0.15 * np.sin(2 * pi * u)) * np.maximum(0, 1 - (2 * u - 1) ** 8) ** 0.23
    h = 0.009 + 0.022 * np.sin(pi * u) ** 0.72 + 0.005 * np.cos(pi * u)
    pts = np.stack((w * np.sin(a), 0.768 + h * np.cos(a), b), axis=-1)
    mouse.add(
        pts,
        unit(np.cross(np.gradient(pts, axis=0), np.gradient(pts, axis=1)) + [0, 1e-10, 0]),
        "434957",
        0.38,
    )
    for j in range(14, 28):
        mouse.tube(pts[j, 13], pts[j + 1, 13], 0.00095, "0a0e17")
    # Separated rocker buttons, inset scroll wheel and dark lower seam.
    for j in range(26):
        mouse.tube(pts[15, j], pts[15, j + 1], 0.00062, "171921")
    for j in range(3, 25):
        mouse.tube(pts[j, 2], pts[j + 1, 2], 0.0009, "808592", 0.64)
    mouse.tube((-0.004, 0.789, 0.028), (0.004, 0.789, 0.028), 0.009, "11151d")
    mouse.tube((-0.002, 0.789, 0.028), (0.002, 0.789, 0.028), 0.0094, "949695", 0.72)
    m.copy(mouse, [-0.226, 0, 0.402], ry(-0.22))


@memo(None)
def partition():
    post = Model()
    post.box((0, 0, 0), (0.212, 2, 0.046), "202331", 0.006, 0.45)
    for side in (-1, 1):
        post.box((side * 0.101, 0, 0.023), (0.005, 2, 0.006), "be9167", 0.001, 0.88)
        post.box((side * 0.075, 0, 0.024), (0.003, 2, 0.004), "090c16")
    # Fluted walnut, trimmed in brushed bronze; a near jamb fills the
    # lens for the seat change, while the two edges remain identifiable.
    for j in range(6):
        post.box(
            ((j - 2.5) * 0.023, 0, 0.026),
            (0.020, 2, 0.011),
            ["513933", "624036", "714638"][j % 3],
            0.003,
            3,
        )
    for s in (-1, 1):
        post.box((s * 0.089, 0, 0.027), (0.011, 2, 0.006), "ae8059", 0.002, 0.7)
        post.box((s * 0.096, 0, 0.029), (0.0017, 2, 0.003), "f6d79d", 0.0007, 5.17)
    return post


@memo(None)
def desktop(b, final):
    m = Model()
    m.box((0, 0.701, 0.764), (2.76, 0.102, 1.044), "60362a" if b else "364250", 0.022, 3)
    m.box((0, 0.646, 0.764), (2.72, 0.012, 1.018), "af845b", 0.004, 1)
    m.box((0, 0.302, 0.985), (2.14, 0.596, 0.039), "2d2325" if b else "162235", 0.015, 3)
    m.box((0, 0.755, 0.678), (1.056, 0.008, 0.762), "15252c", 0.003)
    for z in [0.314, 1.043]:
        m.box((0, 0.761, z), (1.02, 0.001, 0.002), "8d755f")
    for s in (-1, 1):
        m.box((s * 0.509, 0.761, 0.68), (0.001, 0.001, 0.73), "8d755f")
    # Machined monitor, bevel, stand, vents and cable grommet.
    side = -1 if b else 1
    mon = Model()
    mon.box((0, 0.769, 0), (0.253, 0.017, 0.155), "9e9ea0", 0.005, 0.9)

    mon.box((0, 1.048, 0), (0.543, 0.316, 0.044), "313542", 0.017, 0.51, rx(-0.06))
    # Back of the display: a tapered mount, tilt hinge and recessed covers.
    mon.tube((-0.052, 0.997, 0.046), (0.052, 0.997, 0.046), 0.014, "151720", 0.68)
    mon.box((0, 0.899, 0.055), (0.052, 0.191, 0.021), "6a6b75", 0.005, 0.8, rx(-0.09))
    mon.box((0, 0.796, 0.055), (0.063, 0.048, 0.036), "4a4b52", 0.005, 0.87)
    mon.box((0, 1.043, 0.021), (0.381, 0.188, 0.021), "474954", 0.009, 0.8)
    for j in range(40):
        mon.box((0.008 * j - 0.157, 0.981, 0.033), (0.004, 0.023, 0.003), "10151c")
    m.copy(mon, [0.59 * side, 0, 0.556], ry(0.583 * side))
    if not final:
        workstation(m)
        name = "ДИРЕКТОР" if b else "ВИЦЕ-ПРЕЗИДЕНТ"
        pic = Image.new("RGB", (800, 149), "#161d27")
        dr = ImageDraw.Draw(pic)
        dr.rectangle((8, 8, 792, 141), outline="#be9252", width=4)
        label(dr, (400, 72), name, 71, "#fac786")
        m.box((0, 0.776, 0.781), (0.407, 0.027, 0.093), "574138", 0.009)
        m.box((0, 0.811, 0.79), (0.39, 0.085, 0.012), "ce9453", 0.004, 1, rx(-0.41))
        m.panel((0, 0.812, 0.797), 0.383, 0.077, texture(pic), rx(-0.41), m=5.1)
        for j in range(3):
            m.box(
                (-0.266 * side, 0.765 + j * 0.012, 0.633),
                (0.205, 0.012, 0.261),
                ["773b32", "d3c3a2", "393640"][j],
                0.004,
                R=ry(0.085 * j * side),
            )
            m.box(
                (-0.266 * side, 0.768 + j * 0.012, 0.633),
                (0.204, 0.004, 0.263),
                "cfc9ac",
                0.002,
                R=ry(0.085 * j * side),
            )
    # Porcelain cup, foot, rolled rim and recessed coffee surface.
    x = -0.387 * side
    m.cyl(x, 0.764, 0.418, 0.078, 0.008, "a79079", 0.34)
    m.cyl(x, 0.769, 0.418, 0.072, 0.005, "f2e6cf", 0.25)
    m.tube((x, 0.771, 0.418), (x, 0.849, 0.418), 0.032, "e5d6c3", 0.26, end=0.046, N=48)
    m.cyl(x, 0.850, 0.418, 0.046, 0.002, "fff2da", 0.15)
    m.cyl(x, 0.851, 0.418, 0.043, 0.001, "986e50")
    m.cyl(x, 0.8515, 0.418, 0.041, 0.001, "3e241d", 0.45)

    def handle(t):
        return (x - side * (0.036 + 0.032 * sin(t)), 0.812 + 0.025 * cos(t), 0.418)

    for j in range(16):
        m.tube(handle(pi * j / 16), handle(pi * (j + 1) / 16), 0.0045, "e4ded0")

    # Cap, clip and narrow brass ferrule on a single pen.
    def stem(u):
        return (
            (0.202 + 0.14 * u) * (-side if not final else 1),
            0.765 if final else 0.801,
            0.601 + 0.049 * u,
        )

    for a, b0, r, c in [
        (0, 0.98, 0.005, "131623"),
        (0.02, 0.05, 0.0056, "cfad74"),
        (0.29, 0.31, 0.0058, "d6b785"),
        (0.98, 1, 0.004, "b79b66"),
    ]:
        m.tube(stem(a), stem(b0), r, c, 0.85)
    m.tube(
        np.add(stem(0.04), [0, 0.006, 0]), np.add(stem(0.25), [0, 0.006, 0]), 0.0015, "cfb075", 1
    )
    return m


@memo(None)
def letter():
    im = Image.new("RGB", (1220, 1520), "#efe7d2")
    d = ImageDraw.Draw(im)
    dark = "#172637"
    d.rectangle((77, 78, 100, 191), fill="#912c1b")
    label(d, (125, 106), "МЕГАПОЛИС", 47, dark, "lm")
    label(d, (125, 169), "МОСКВА    /    2012", 27, dark, "lm")
    for j, s in enumerate(
        ["Директору банка И. Гарридо", "от вице-президента", "Максима Андреева"]
    ):
        label(d, (1120, 268 + j * 58), s, 39, dark, "rm")
    d.line((82, 476, 1136, 476), "#af8f6c", 4)
    label(d, (610, 597), "ЗАЯВЛЕНИЕ", 105, dark)
    label(d, (610, 755), "ОБ УВОЛЬНЕНИИ", 113, "#8f2921")
    label(d, (605, 982), "Прошу уволить меня с занимаемой", 45, dark)
    label(d, (605, 1044), "должности по собственному желанию.", 45, dark)
    label(d, (95, 1357), "21 июня 2012 г.", 40, dark, "lm")
    d.line((710, 1375, 1126, 1375), dark, 3)
    o = Model()
    o.box((0, -0.001, 0), (0.342, 0.002, 0.45), "ddd0a9", 0.0007)
    o.panel((0, 0.001, 0), 0.341, 0.45, texture(im), rx(-pi / 2))
    return o


def office(i, b=True, final=False):
    a = E(i, 455, 510) if not b else E(i, 511, 561)
    chair = seat(b)
    setting = room(b)
    skyline = city(b)
    top = desktop(b, final)
    note = letter() if final else None
    if final:
        t = E(i, 1764, 1796)
        push = E(i, 1765, 1786)
        eye = mix([0.26, 1.46, 2.03], [0.012, 1.74, 1.42], t)
        look = mix([0, 0.982, 0.485], [0, 0.971, 0.478], t)
        fov = 43 + 15 * t
    elif i >= 565:
        t = E(i, 565, 634)
        eye = mix([-0.07, 1.234, 2.18], [0.18, 1.106, 1.85], t)
        look = mix([0.034, 0.962, 0.16], [0, 0.908, 0.22], t)
        fov = 45 - 4 * t
    elif b:
        eye = mix([-0.67, 1.308, 2.327], [-0.07, 1.234, 2.18], a)
        look = mix([-0.052, 0.96, 0.175], [0.034, 0.962, 0.16], a)
        fov = 49 - 4 * a
    else:
        eye = mix([0.63, 1.38, 2.38], [-0.18, 1.223, 2.18], a)
        look = mix([0.054, 0.94, 0.18], [-0.039, 0.98, 0.15], a)
        fov = 47 - 2 * a
    begin(eye, look, fov)
    draw(skyline)
    draw(setting)
    swivel = -0.14 if b else 0.15 - 0.24 * a
    if not final and i >= 565:
        swivel = -0.14 + 0.75 * sin((i - 565) * 0.097) * math.exp(-(i - 565) / 28)
    draw(chair, [0, 0, 0], ry(swivel))
    draw(top)
    if final:
        draw(note, [0, 0.762, 0.537 + 0.231 * push], ry(-0.055 + 0.065 * push))
    if 600 <= i < 649:
        e = E(i, 600, 619)
        fall = E(i, 626, 647)
        player.place(
            [-0.04 + 0.04 * e, 1.221 + 0.027 * e - 0.016 * fall, 0.052 + 0.062 * fall],
            0.00135,
            -0.014,
            "max",
            i,
            -5 + 7 * e,
            0.36 - 0.31 * e,
            0.9 * (1 - fall),
            hit(i, 631, 2.6),
            -0.54 + 0.85 * E(i, 605, 618),
            0,
            0.1 + 0.45 * fall,
        )
    if final or i < 565:
        if b:
            turn = 0.28 + 0.38 * E(i, 521, 552) if not final else 0.24
            lean = 0.21 + 0.69 * push if final else 0.23 - 0.23 * a
            player.place(
                [-0.006 - 0.031 * lean, 1.235 - 0.057 * lean, 0.045 + 0.079 * lean],
                0.00134,
                -0.063,
                "chief",
                i,
                -1.7 + 6 * lean,
                turn,
                0.02,
                hit(i, 540, 2.4),
                -0.34 + 0.95 * E(i, 534, 541) if not final else -0.24,
                0,
                lean,
            )
        else:
            gaze = 0.63 - 1.42 * E(i, 466, 473)
            turn = 0.04 + 0.86 * E(i, 471, 494)
            player.place(
                [0.027 - 0.042 * a, 1.228 + 0.013 * a, 0.082 - 0.042 * a],
                0.00135,
                0.08 - 0.23 * a,
                "max",
                i,
                6 - 12 * a,
                turn,
                0.14 + 0.72 * a,
                hit(i, 469, 2.01),
                gaze,
                0,
                0.4 - 0.33 * a,
            )
    for seam in (564.5, 599.5):
        if abs(i - seam) <= 7:
            forward = unit(np.subtract(look, eye))
            right = unit(np.cross(forward, [0, 1, 0]))
            draw(
                partition(),
                eye + 0.36 * forward - right * 0.042 * (i - seam),
                ry(math.atan2(-forward[0], -forward[2])),
            )
    bg(
        finish(
            6, focus=np.linalg.norm(eye - [0, 0.846, 0.875]) if i > 628 and not final else None
        )
    )
    if final:
        gesture(i, push)
    glow(453 if b else 35, 207, 244, "ffba69", 0.184)


def proj(pt):
    q = np.frombuffer(main["vp"].read(), np.float32).reshape(4, 4).T @ [*pt, 1.0]
    return np.array([270 * (1 + q[0] / q[3]), 480 * (1 - q[1] / q[3])])


def gesture(i, push):
    # Top of the paper travels on the desk. Use the same point in world space
    # to drive the tip of the middle finger, then unlock the wrist.
    rest = E(i, 1786, 1796)
    q = np.array([0.008, 0.765, 0.537 + 0.231 * push]) + ry(-0.055 + 0.065 * push) @ np.array(
        [0.025, 0, -0.160]
    )
    q += np.array([0.025, 0.001, -0.018]) * rest
    finger = proj(q)
    wrist = proj(q + [0.063, 0.065 - 0.018 * push, -0.158])
    ax = proj([0.153, 1.045 - 0.043 * push, 0.139 + 0.021 * push])
    outer = proj([0.235, 0.87, 0.244])
    elbow = proj([0.236, 0.815, 0.245 + 0.105 * push])
    width = np.linalg.norm(proj(q + [0.084, 0, 0]) - finger)
    r = width / 71
    turn = math.degrees(math.atan2(*(wrist - finger)[::-1])) + 90
    h = np.linalg.norm(finger - wrist)
    wx, wy = wrist
    under = proj([q[0] + 0.018, 0.763, q[2] - 0.059])
    wash(*under, width * 0.69, width * 0.36, "180f18", 0.33)
    a = math.radians(turn)
    for x, y in [(-20, 93), (0, 99), (14, 93), (26, 82)]:
        px = wx + r * x * cos(a) - h * y * sin(a) / 99
        py = wy + r * x * sin(a) + h * y * cos(a) / 99
        wash(px + 1, py, r * 10, r * 5, "281513", 0.53)
    # Upper sleeve joins the shoulder in the same seam as the lapel.
    mx, my = ax
    ex, ey = elbow
    ox, oy = outer
    path(
        gr(mx, my, ox + 23 * r, oy, "34313f", "232235", "101224"),
        (mx - 12 * r, my + 1 * r),
        (mx + 37 * r, my - 14 * r, ox + 34 * r, oy - 39 * r, ex + 31 * r, ey - 8 * r),
        (ex + 27 * r, ey + 25 * r, ex - 12 * r, ey + 27 * r, ex - 36 * r, ey - 3 * r),
        (mx - 12 * r, my + 41 * r),
    )

    # Anchor both sleeve edges behind the rotated cuff.
    def cuff(x, y):
        return (
            wx + r * x * cos(a) - h * y * sin(a) / 99,
            wy + r * x * sin(a) + h * y * cos(a) / 99,
        )

    path(
        gr(wx, wy - 33 * r, ex, ey + 33 * r, "504656", "333144", "141727"),
        cuff(-28, 1),
        (wx - 15 * r, wy - 42 * r, ex - 36 * r, ey - 46 * r, ex + 21 * r, ey - 23 * r),
        (ex + 46 * r, ey + 5 * r, ex + 10 * r, ey + 26 * r, ex - 24 * r, ey + 24 * r),
        cuff(26, 3),
    )
    ln(
        "675e66",
        1.33 * r,
        (wx + 4 * r, wy - 23 * r),
        (ex - 26 * r, ey - 35 * r, ex + 7 * r, ey - 19 * r),
    )
    tr(wx, wy, r, turn, h / 99)
    path("252434", (-28, 1), (-23, -14), (26, -10), (26, 4))
    ln("615767", 1.3, (-25, -8), (-2, -6, 25, -2))
    path(
        gr(-24, -4, 19, 3, "a6b0bd", "fbf4e3", "7d8499"),
        (-25, -4),
        (22, -1),
        (25, 12),
        (8, 18, -15, 17, -26, 11),
    )
    # One continuous silhouette. Four metacarpals and the folded thumb.
    path(
        gr(-37, 33, 26, 38, "653832", "b16c52", "dc976e", "965044"),
        (-20, 9),
        (-23, 19, -34, 27, -37, 43),
        (-42, 58, -46, 65, -40, 69),
        (-34, 72, -29, 62, -24, 55),
        (-24, 70, -29, 89, -23, 94),
        (-18, 98, -14, 96, -13, 89),
        (-8, 53),
        (-7, 93, -6, 98, 0, 99),
        (7, 99, 6, 95, 6, 89),
        (6, 50),
        (8, 86, 10, 94, 15, 93),
        (21, 92, 18, 84, 17, 52),
        (21, 77, 21, 82, 27, 82),
        (32, 81, 28, 66, 28, 54),
        (28, 36, 23, 23, 19, 10),
    )
    path(
        "48824235",
        (-21, 14),
        (-10, 22),
        (-7, 46),
        (-16, 69),
        (-14, 50),
        (-28, 50),
        (-40, 66),
        (-29, 43),
    )
    path("58f9c891", (-17, 26), (-10, 15), (12, 17), (17, 34), (-1, 46))
    ln("754532", 1.25, (-30, 47), (-23, 46, -22, 58, -23, 60))
    ln("eeb68d", 1.61, (-22, 18), (-33, 27, -36, 43))
    for x, y in [(-20, 93), (0, 97), (14, 91), (25, 80)]:
        ln("77733b2c", 1.1, (x - 2, y - 17), (x + 1, y - 16))
        ln("beefb58a", 1.3, (x - 3, y - 3), (x - 2, y, x + 2, y - 2))
        ln("7a763e31", 1, (x - 4, y - 36), (x - 2, y - 38, x + 1, y - 37))
    path("24ffe6b5", (-20, 17), (14, 15), (21, 36), (5, 30), (-17, 47))
    pop()
