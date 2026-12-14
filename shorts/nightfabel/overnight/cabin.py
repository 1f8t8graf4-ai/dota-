from engine import *
import pathlib

fonts = pathlib.Path(os.environ.get("FONTS", "../../../tools/tt_demo_fonts"))


@lru_cache(None)
def font(size, kind=0):
    name = [
        "Montserrat-700.ttf",
        "Oswald[wght].ttf",
        "JetBrainsMono[wght].ttf",
        "Rubik[wght].ttf",
    ][kind]
    f = ImageFont.truetype(str(fonts / name), size)
    if kind == 1:
        f.set_variation_by_axes([640])
    if kind == 3:
        f.set_variation_by_axes([750])
    return f


def atlas():
    pic = Image.new("RGB", (2048, 2048))
    for j in range(16):
        a = Image.new("RGB", (512, 512), "#10151f")
        d = ImageDraw.Draw(a)

        def text(x, y, t, k, c="white", f=0):
            d.text((x, y), t, font=font(k, f), anchor="mm", fill=c)

        if j == 0:
            a.paste("#b3bd9b", (0, 0, 512, 512))
            for n in range(10, 26, 4):
                d.rectangle((n, n, 512 - n, 512 - n), outline="#314937", width=2)
            for x in range(15, 495, 4):
                d.line([(x, 25), (x + 18, 487)], fill="#92a585")
            for i in [68, 440]:
                for l in [77, 425]:
                    text(i, l, "100", 41, "#263f2e", 1)
            for n in range(90, 35, -4):
                d.ellipse(
                    (257 - n, 245 - 2 * n, 257 + n, 245 + 2 * n),
                    outline="#536952",
                    width=2,
                )
            d.ellipse((230, 132, 285, 256), fill="#52654a")
            d.ellipse((216, 252, 297, 355), fill="#52654a")
            text(256, 48, "F E D E R A L    R E S E R V E", 16, "#2c3b25")
            text(256, 462, "ONE HUNDRED", 22, "#283e31")
            text(394, 340, "KL 367991", 15, "#245d42")
            for i in range(32, 148, 3):
                d.line((i, 160, i + 8, 300), fill="#536952")
            d.rectangle((327, 10, 377, 505), fill="#ada896")
        if j == 1:
            for i in range(512):
                d.line((0, i, 512, i), fill=(14 + i // 20, 41 + i // 15, 57 + i // 20))
            text(257, 80, "ВАДИМ", 72)
            text(256, 147, "вызов…", 42, "#d7e8eb")
            d.rounded_rectangle((62, 388, 450, 469), 36, fill="#c93a2b")
            text(256, 427, "Завершить", 39)
        lines = {
            2: ("707", 180),
            3: ("V E L V E T", 78),
            4: ("ПРОДАЖА", 70),
            5: ("А 712 МА  77", 72),
            6: ("ПАРКИНГ", 80),
            7: ("МОСКВА", 86),
            8: ("10 000", 102),
            9: ("07:18", 134),
            10: ("BAR", 160),
            11: ("ВЫХОД", 90),
            12: ("ОТЕЛЬ", 116),
            13: ("ВХОД", 120),
        }
        if j in lines:
            l, k = lines[j]
            a.paste("#dad09e" if j == 8 else "black", (0, 0, 512, 512))
            text(256, 256, l, k)
        pic.paste(a, (512 * (j % 4), 512 * (j // 4)))
    return pic


def cash(m, p, rot, seed):
    g = m.m
    m.m = g @ tr(p, rot)
    m.box((0, 0, 0), (0.156, 0.021, 0.071), "c2ba97", 4, 0.0014)
    for i in range(5):
        m.box((0, -0.008 + 0.003 * i, 0.03555), (0.155, 0.00057, 0.00022), "7c8060", 4)
    m.panel((0, 0.01068, 0), (0.156, 0, 0), (0, 0, -0.071), "ffffff", 4, 0)
    m.box(
        (-0.021, 0.0003, 0),
        (0.024, 0.0218, 0.0716),
        ["d0a967", "efd999", "e4c283"][seed % 3],
        4,
    )
    m.box((-0.031, 0.00045, 0), (0.002, 0.0219, 0.0717), "94643d", 4)
    m.panel((-0.021, 0.0114, 0), (0, 0, -0.043), (0.022, 0, 0), "886843", 10, 8)
    m.m = g


def belt(m, points, width, color, ax, thick=0.0025):
    curve = CubicSpline(np.linspace(0, 1, len(points)), points)
    t = np.linspace(0, 1, 55)
    p = curve(t)
    z = norm(np.cross(curve(t, 1), ax))
    w = norm(np.cross(z, curve(t, 1)))
    a = np.linspace(0, 2 * pi, 21)[None, :, None]
    m.grid(
        p[:, None]
        + width * 0.5 * w[:, None] * signed(np.cos(a), 0.38)
        + thick * z[:, None] * signed(np.sin(a), 0.38),
        color,
        2,
    )
    for sign in (-1, 1):
        for j in [-1, 1]:
            m.tube(
                p + w * sign * width * 0.395 + z * thick * j, 0.00056, "938068", 2, 5
            )


def shell(x, t):
    a = x / 0.314
    y = 0.147 + 0.145 * signed(np.sin(t), 0.67)
    z = 0.129 * signed(np.cos(t), 0.65)
    h = np.maximum(0, (np.abs(a) - 0.86) / 0.14)
    y = 0.147 + (y - 0.147) * (1 - 0.105 * h * h)
    y += (
        0.004 * np.sin(21 * x + t * 2)
        + 0.003 * np.cos(45 * x - t * 8)
        + 0.004 * np.sin(t * 7 + a * 2)
    )
    z = (
        z * (1 - 0.12 * h * h)
        + 0.003 * np.sin(a * 8 + t * 4)
        + 0.003 * np.sin(51 * x - t * 11)
    )
    return np.stack(np.broadcast_arrays(x, y, z), axis=-1)


def bag():
    m = Mesh()
    x = np.linspace(-0.314, 0.314, 104)
    edge = 0.17 + 0.68 * (1 - (x / 0.314) ** 4)
    angle = np.linspace(0, 1, 72)[:, None] * (2 * pi - 2 * edge) + pi / 2 + edge
    m.grid(shell(x, angle), "232e35", 2)
    for sign in [-1, 1]:
        p = shell(0.314 * sign, np.linspace(0, 2 * pi, 70))
        m.tube(p, 0.0039, "634631", 1)
        mid = A([0.329 * sign, 0.14, 0])
        m.grid(mid + (p - mid) * np.linspace(0.01, 1, 10)[:, None, None], "4a3931", 1)
        m.tube(
            [
                (0.32 * sign, 0.197, 0.057),
                (0.332 * sign, 0.15, 0.06),
                (0.332 * sign, 0.10, 0.018),
                (0.325 * sign, 0.06, -0.035),
            ],
            0.006,
            "241e18",
            1,
            10,
            24,
        )
        for off in [0, 0.045]:
            p = shell(x, pi / 2 + sign * (edge + off))
            m.tube(
                p, 0.0058 if off == 0 else 0.002, "151818" if off == 0 else "82654c", 1
            )
        for i, t in enumerate(np.linspace(-0.308, 0.308, 119)):
            p = shell(t, pi / 2 + sign * (0.17 + 0.68 * (1 - (t / 0.314) ** 4)))
            m.box(p + [0, 0.005, 0], (0.0037, 0.003, 0.008), "be9a65", 3)
        m.tube(shell(x, -pi / 2 + sign * 0.99), 0.004, "31271f", 2)
    for t in [-0.194, 0.194]:
        pts = shell(t, np.linspace(pi * 0.5 + 0.86, 2.5 * pi - 0.86, 28))
        belt(m, pts * [1, 1.023, 1.032] + [0, -0.002, 0], 0.038, "231e1a", [1, 0, 0])
        for j in [-1, 1]:
            ring = [
                (t + a, 0.24 + b, j * 0.115)
                for a, b in [
                    (-0.02, 0.0),
                    (-0.02, 0.027),
                    (0.02, 0.027),
                    (0.02, 0),
                    (-0.02, 0.0),
                ]
            ]
            m.tube(ring, 0.0037, "ce9c57", 3)
            m.box(
                (t, 0.221, j * 0.132),
                (0.039, 0.05, 0.01),
                "503629",
                1,
                0.003,
                R(-0.33 * j),
            )
    m.box((0, 0.115, 0.132), (0.294, 0.137, 0.037), "334046", 2, 0.016)
    m.tube([(-0.138, 0.16, 0.152), (0.138, 0.16, 0.152)], 0.003, "bea673", 3)
    m.box(
        (0.112, 0.141, 0.156), (0.009, 0.039, 0.006), "d5ac6d", 3, 0.002, R(0, 0, 0.32)
    )
    m.box((0, 0.103, 0.155), (0.069, 0.032, 0.006), "654433", 1, 0.002)
    for i in [-1, 0, 1]:
        m.box(
            (i * 0.011, 0.104, 0.159),
            (0.006, 0.011, 0.002),
            "bb8e58",
            3,
            0,
            R(0, 0, -0.42),
        )
    m.box((-0.266, 0.27, 0.034), (0.018, 0.012, 0.013), "d7964e", 3, 0.003)
    m.tube(
        [(-0.266, 0.27, 0.034), (-0.282, 0.267, 0.04), (-0.302, 0.253, 0.055)],
        0.004,
        "ce9b5b",
        3,
    )
    for i in range(3):
        for j in range(3):
            cash(
                m,
                ((i - 1) * 0.161, 0.208 + 0.004 * cos(i * 24 + j), 0.071 * (j - 1)),
                (
                    0.065 * sin(i * 3 + j),
                    0.034 * cos(i * 2 - j),
                    0.065 * sin(i * 3 + j),
                ),
                i + j,
            )
    return m


def handles(which):
    m = Mesh()
    if which == "back":
        p = [
            (-0.194, 0.26, -0.115),
            (-0.171, 0.322, -0.131),
            (-0.078, 0.366, -0.155),
            (0.054, 0.361, -0.16),
            (0.148, 0.34, -0.13),
            (0.194, 0.26, -0.115),
        ]
    else:
        p = [
            (-0.194, 0.262, 0.115),
            (-0.18, 0.198, 0.164),
            (-0.146, 0.10, 0.185),
            (-0.057, 0.069, 0.187),
            (0.059, 0.073, 0.19),
            (0.151, 0.123, 0.18),
            (0.194, 0.262, 0.115),
        ]
    belt(m, p, 0.028, "553725", [1, 0, 0] if which == "back" else [0, 0, 1], 0.004)
    q = np.linspace(-0.076, 0.076, 26)
    m.tube(
        np.c_[q, 0.072 + q * q * 1.35, 0.188 + q * 0.05]
        if which != "back"
        else np.c_[q, 0.364 - q * q * 0.45, -0.158 - q * 0.03],
        0.015,
        "3a251d",
        1,
        16,
    )
    return m


def cabin():
    m = Mesh()
    m.box((0, 0.72, -0.74), (2, 2, 0.07), "0e1a2b", 19)
    m.box((0, 0.485, -0.58), (1.72, 0.053, 0.43), "211e1d", 2, 0.02)
    m.box((0, 1.06, 0), (2, 0.1, 2.2), "29282a", 2, 0.04)
    for i in range(-1, 2):
        x = i * 0.487
        color = "352b2a" if i else "312625"
        m.box((x, -0.036, 0), (0.49, 0.164, 0.616), color, 1, 0.057)
        m.box((x, 0.274, -0.32), (0.491, 0.577, 0.178), color, 1, 0.06, R(-0.16))
        for j in [-1, 1]:
            m.tube(
                [(x + j * 0.077, 0.51, -0.366), (x + j * 0.077, 0.665, -0.366)],
                0.009,
                "afb3b6",
                3,
            )
            m.box((x + j * 0.178, 0.019, 0.043), (0.08, 0.053, 0.43), color, 1, 0.026)
            m.box(
                (x + j * 0.189, 0.295, -0.24),
                (0.096, 0.502, 0.123),
                color,
                1,
                0.045,
                R(-0.16),
            )
            for a in [0.144, 0.15]:
                m.tube(
                    [
                        (x + j * a, 0.06, -0.214),
                        (x + j * a, 0.25, -0.183),
                        (x + j * a, 0.49, -0.231),
                    ],
                    0.0014,
                    "94705b",
                    2,
                    6,
                    12,
                )
            if i:
                m.tube(
                    [
                        (x + j * 0.132, 0.575, -0.296),
                        (x + j * 0.132, 0.68, -0.286),
                        (x + j * 0.132, 0.746, -0.312),
                    ],
                    0.001,
                    "c19577",
                    2,
                    6,
                    10,
                )
        m.box(
            (x, 0.665 if i else 0.605, -0.358),
            (0.323, 0.203 if i else 0.144, 0.162),
            color,
            1,
            0.051,
            R(-0.08),
        )
        m.box((x, 0.295, -0.238), (0.309, 0.437, 0.056), "392c29", 1, 0.025, R(-0.16))
        for k in range(-3, 4):
            m.tube(
                [(x + k * 0.037, 0.116, -0.18), (x + k * 0.037, 0.429, -0.231)],
                0.0024,
                "261d1e",
                1,
            )
            m.tube(
                [(x + k * 0.037, 0.046, -0.2), (x + k * 0.037, 0.046, 0.255)],
                0.0014,
                "352624",
                1,
            )
    for sign in [-1, 1]:
        m.box(
            (sign * 0.79, 0.455, -0.422),
            (0.184, 1.09, 0.425),
            "25252b",
            1,
            0.04,
            R(-0.45),
        )
        m.box((sign * 0.791, 0.255, 0.24), (0.119, 0.574, 1.01), "282328", 1, 0.045)
        m.box((sign * 0.729, 0.376, 0.21), (0.03, 0.057, 0.878), "473125", 5, 0.01)
        belt(
            m,
            [
                (sign * 0.655, 0.594, -0.35),
                (sign * 0.58, 0.443, -0.176),
                (sign * 0.447, 0.294, -0.126),
                (sign * 0.353, 0.17, -0.109),
                (sign * 0.26, 0.057, -0.054),
            ],
            0.048,
            "201f22",
            [1, 0.16, 0],
        )
        m.box((sign * 0.26, 0.078, -0.056), (0.041, 0.032, 0.036), "772622", 1, 0.004)
    for j in range(9):
        m.tube(
            [(-0.81, 0.561 + 0.048 * j, -0.67), (0.81, 0.561 + 0.048 * j, -0.67)],
            0.001,
            "634633",
            1,
        )
    return m


def mobile():
    m = Mesh()
    m.box((0, 0, 0), (0.073, 0.012, 0.147), "a3937e", 3, 0.005)
    m.box((0, 0.006, 0), (0.071, 0.004, 0.145), "080a10", 5, 0.0018)
    m.panel((0, 0.0083, 0), (0.064, 0, 0), (0, 0, -0.108), "ffffff", 19, 1)
    m.tube([(-0.011, 0.0085, -0.062), (0.011, 0.0085, -0.062)], 0.0012, "5b5048")
    m.tube([(0, 0.008, 0.063), (0, 0.0089, 0.063)], 0.005, "364141", 3, 20)
    return m


def init(e):
    for k, m in [
        ("bag", bag()),
        ("strap", handles("front")),
        ("loop", handles("back")),
        ("seat", cabin()),
        ("phone", mobile()),
    ]:
        e.add(k, m)


def luggage(base, ang, parts, back=0):
    parts["bag"] = base
    for name, h, d in [("strap", 0.115, ang), ("loop", -0.115, back)]:
        parts[name] = base @ tr([0, 0.26, h], [d, 0, 0]) @ tr([0, -0.26, -h])


def interior(e, t, day=False):
    a = t if not day else 0
    u = s(a, 0, 2.55)
    pulse = damp(a - 0.31, 12)
    parts = {"seat": tr()}
    base = tr(
        [-0.021 + 0.011 * pulse, 0.05, 0.046 + 0.022 * s(a, 0.21, 0.53)],
        (0, -0.112 + 0.04 * pulse, -0.026),
    )
    luggage(base, -0.083 - 0.19 * damp(a - 0.38), parts, -0.11 * pulse)
    if day:
        parts["phone"] = tr(
            [0.422 + 0.0007 * sin(146 * t), 0.054, 0.136], [0, 0.24, 0.0]
        )
        eye = [
            0.465 + 0.08 * s(t, 0, 4),
            0.363 + 0.39 * s(t, 0, 4),
            0.27 + 0.532 * s(t, 0, 4),
        ]
        return e.draw(
            parts,
            eye,
            [0.411 - 0.176 * s(t, 0, 4), 0.092 + 0.021 * s(t, 0, 4), 0.132],
            59,
            [-0.62, 0.92, 0.35],
            [1.58, 1.71, 1.97],
            [0.69, 0.84, 0.97],
            [0.99, 1.15, 1.39],
            mode=1,
            time=t,
            focus=[0, 0.18, 0],
            cone=88,
        )
    return e.draw(
        parts,
        [0.225 - 0.381 * u, 0.671 - 0.255 * u, 0.898 + 0.914 * u],
        [0, 0.208 + 0.053 * u, 0.003],
        60,
        [-0.75 + a * 0.611, 0.945, 0.568],
        [1.55, 1.18, 0.812],
        [0.32, 0.51, 0.73],
        [0.48, 0.61, 0.8],
        mode=1,
        time=t,
        focus=[0, 0.18, 0],
        cone=95,
    )


if __name__ == "__main__":
    import time

    e = Engine(540, 960, atlas())
    init(e)
    for j in range(6):
        st = time.time()
        a = interior(e, j % 4 * 0.76, j >= 4)
        print(time.time() - st)
        Image.fromarray(a).save("/tmp/c%d.jpg" % j, quality=95)
