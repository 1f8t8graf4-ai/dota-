"""One forward crane move from construction to the framed print."""

from design import *
from clubart import artpanel
from scipy.interpolate import CubicSpline


@memo(None)
def parquet():
    # Book-matched oak in a brass border, painted streaks in the grain.
    rng = random.Random(67)
    a = Image.new("RGB", (1536, 1536), "#271722")
    d = ImageDraw.Draw(a)
    for k in range(48):
        x = 32 * k
        for j in range(-1, 9):
            y = j * 192 + (k % 3) * 64
            l = rng.uniform(0.66, 1.14)
            d.rectangle(
                (x + 1, y + 1, x + 31, y + 191),
                tuple(int(q * l) for q in (126, 69, 55)),
            )
            d.line((x, y, x, y + 191), "#b37b5b")
            for n in range(28):
                b = x + rng.randint(2, 30)
                v = y + rng.randrange(162)
                d.line(
                    (b, v, b + rng.choice([-1, 0, 1]), v + rng.randint(6, 29)),
                    rng.choice(["#61362e", "#673533", "#7a4331", "#945a44"]),
                )
    for delta in [0, 7, 23]:
        d.rounded_rectangle(
            (467 + delta, 212 + delta, 1069 - delta, 1324 - delta),
            164 - delta,
            outline="#c98e54",
            width=3 if not delta else 2,
        )
    for j in range(32):
        theta = 2 * pi * j / 32
        d.polygon(
            [
                (768 + r * cos(theta + a), 820 + r * sin(theta + a))
                for r, a in [(53, 0), (114, 0.09), (189, 0), (114, -0.09)]
            ],
            outline="#c8955f",
            width=2,
        )
    # Recessed aisle lighting and darker margins along the gallery.
    yy, xx = np.mgrid[:1536, :1536].astype("f")
    l = 0.66 + 0.28 * np.exp(-(((xx - 768) / 267) ** 2))
    for row in range(3):
        q = ((yy - (480 + 235 * row)) / 117) ** 2
        l += 0.62 * np.exp(-q - ((abs(xx - 768) - 124) / 60) ** 2)
    return texture(
        Image.fromarray(np.uint8(np.clip(np.array(a) * l[..., None], 0, 255)))
    )


def lamp(m, x, y, z):
    for h, r, c, t in [
        (0, 0.21, "ad6a36", 1),
        (0.055, 0.105, "492732", 1),
        (0.215, 0.028, "c2874a", 1),
    ]:
        m.cyl(x, y + h, z, r, 0.05 if h < 0.2 else 0.33, c, t)
    m.tube((x, y + 0.29, z), (x, y + 0.56, z), 0.255, "ffc170", 6.3, 0.14)
    m.cyl(x, y + 0.564, z, 0.146, 0.02, "842e29", 1)
    m.cyl(x, y + 0.29, z, 0.26, 0.02, "ffe19c", 7)


def salon():
    m = Model()
    # Bentwood frame, brass shoes and sprung cushions.
    for s in (-1, 1):
        for r in (-1, 1):
            m.tube(
                (s * 1.67, 0.02, r * 0.61),
                (s * 1.53, 0.39, r * 0.52),
                0.048,
                "c09156",
                1,
                0.083,
            )
        m.box((s * 1.77, 0.77, 0), (0.37, 0.91, 1.45), "73233a", 0.177)
        m.box((s * 1.77, 1.18, 0.06), (0.4, 0.25, 1.46), "bb3b48", 0.11)
        m.box((s * 1.77, 0.75, 0.739), (0.15, 0.83, 0.03), "a46437", 0.014, 1)
    m.box((0, 0.4, 0), (3.88, 0.31, 1.49), "401527", 0.13)
    m.box((0, 0.33, 0), (3.92, 0.057, 1.51), "d99b59", 0.022, 1)
    m.box((0, 1, -0.616), (3.69, 1.3, 0.38), "822438", 0.17, R=rx(-0.15))
    for j in [-1, 0, 1]:
        x = j * 1.067
        m.box((x, 0.654, 0.14), (1.057, 0.34, 1.23), "be4949", 0.149)
        m.box((x, 1.21, -0.37), (1.054, 0.94, 0.33), "ae3441", 0.16, R=rx(-0.18))
        m.box((x, 0.651, 0.752), (0.91, 0.018, 0.016), "ee8561", 0.007)
        for k in [-1, 1]:
            m.ball((x + 0.223 * k, 1.223, -0.207), (0.044, 0.045, 0.02), "692435", N=8)
    for s in (-1, 1):
        m.box(
            (1.28 * s, 1.08, 0.056),
            (0.69, 0.7, 0.267),
            "19545d",
            0.127,
            R=rz(0.21 * s) @ rx(-0.34),
        )
    return m


def console():
    m = Model()
    for x in [-0.78, 0.78]:
        for z in [-0.35, 0.35]:
            m.tube(
                (x, 0.027, z), (x * 0.68, 0.689, z * 0.63), 0.039, "cb8749", 1, 0.063
            )
    m.box((0, 0.72, 0), (1.99, 0.16, 1.13), "392433", 0.07, 1)
    m.box((0, 0.719, 0), (2, 0.024, 1.14), "edb561", 0.01, 1)
    lamp(m, 0, 0.81, -0.02)
    return m


def cabinet():
    bar = Model()
    rng = random.Random(55)
    bar.box((0, 2, -17.67), (13, 4, 0.27), "2a1826")
    for j in range(3):
        y = 1.62 + j * 0.72
        bar.box((0, y, -17.26), (12, 0.086, 0.74), "67302d")
        bar.box((0, y, -16.88), (12, 0.031, 0.048), "ffd484", 7.4)
        for k in range(38):
            if rng.random() < 0.13:
                continue
            x = (k - 18.5) * 0.303
            z = -17.16
            b = rng.choice(["28605a", "773a20", "602129", "cd7426", "6b8844"])
            w = rng.uniform(0.072, 0.13)
            h = rng.uniform(0.235, 0.396)
            bar.cyl(x, y + 0.045 + h * 0.5, z, w, h, b, 1, N=12)
            bar.tube((x, y + 0.04 + h, z), (x, y + 0.126 + h, z), w, b, 1, 0.04, 12)
            bar.cyl(x, y + 0.197 + h, z, 0.041, 0.15, b, 1, N=10)
            bar.cyl(x, y + 0.235 + h, z, 0.044, 0.08, "cc9862", 1, N=10)
            bar.cyl(
                x,
                y + 0.169,
                z,
                w + 0.004,
                0.104,
                rng.choice(["ffd691", "a26634", "351826"]),
                N=12,
            )
    bar.box((0, 0.699, -14.88), (11.8, 1.39, 1.65), "3e1c29", 0.16)
    for j in range(-33, 34):
        bar.box((j * 0.174, 0.705, -14.033), (0.121, 1.226, 0.115), "985032", 0.05)
    for y in [0.12, 1.27, 1.42]:
        bar.box((0, y, -14), (11.71, 0.033, 0.14), "ffc06b", 6.3)
    bar.box((0, 1.487, -14.83), (12.47, 0.178, 2.1), "391e27", 0.084, 1)
    for x in [-4.7, -2.8, -0.94, 0.94, 2.8, 4.7]:
        for s in (-1, 1):
            for r in (-1, 1):
                bar.tube(
                    (x + s * 0.43, 0, -13 + r * 0.4),
                    (x + s * 0.29, 1, -13 + r * 0.29),
                    0.036,
                    "c58846",
                    1,
                    0.059,
                )
            bar.tube(
                (x + s * 0.291, 0.84, -12.72),
                (x + s * 0.34, 1.6, -12.55),
                0.037,
                "ad7143",
                1,
            )
            bar.tube(
                (x - 0.367, 0.36, -13 + 0.35 * s),
                (x + 0.367, 0.36, -13 + 0.35 * s),
                0.026,
                "c69658",
                1,
            )
        bar.box((x, 1, -13), (0.91, 0.22, 0.85), "9c323d", 0.104)
        bar.box((x, 1.54, -12.57), (0.89, 0.38, 0.18), "a33738", 0.088, R=rx(0.18))
    return bar


@memo(None)
def build():
    shell, rig, screen = Model(), Model(), Model()
    shell.panel((0, 0, -4), 28, 32, parquet(), rx(-pi / 2))
    shell.box((0, 5, -18.2), (25, 12, 0.36), "3e2331")
    shell.box((0, 11, -4), (24, 0.32, 30), "151625")
    for s in (-1, 1):
        for y in [4.1, 9.75]:
            shell.box((s * 8.83, y, -4), (5.5, 0.4, 28), "392333", 0.11)
            for k in (-1, 1):
                shell.box(
                    (s * 6.06, y + 0.17 * k, -4), (0.05, 0.042, 28), "ffb451", m=6
                )
        for j in range(7):
            z = 7 - j * 4
            shell.box((s * 10.4, 5, z), (1, 11, 4), "252432")
            for x in [6.9, 9.46]:
                shell.cyl(x * s, 4.96, z, 0.265, 10, "5b3941", 0.5)
                for y in [0.29, 3.8, 4.49, 9.34]:
                    shell.cyl(x * s, y, z, 0.32, 0.117, "d58c45", 1)
            for k in range(12):
                shell.cyl(6.23 * s, 4.92, z - k / 3, 0.024, 1.31, "bd874b", 1, N=8)
            shell.box((6.23 * s, 5.61, z - 2), (0.14, 0.14, 4), "c08853", 0.051, 1)
            shell.box((s * 8, 2, z), (0.14, 3.6, 0.14), "ffac55", m=6.9)
            # A wave of pendant rods running down each side of the floor.
            for k in range(9):
                a = j * 9 + k
                x = s * (4 + 0.74 * sin(a * 0.31))
                h = 2 + 1.23 * sin(a * 0.37) + 0.19 * cos(2 * a)
                b = z - k * 0.44
                rig.cyl(x, 10.7 - h * 0.5, b, 0.029, h, "ae7843", 1, N=8)
                rig.cyl(x, 10 - h, b, 0.067, 1.43, "ffd995", 7, N=12)
                rig.ball((x, 9.29 - h, b), (0.11, 0.11, 0.11), "ffe89a", 7, N=8)
        for j in range(22):
            x = s * (4.4 + j * 0.27)
            screen.box((x, 6.42, -17.74), (0.134, 5.91, 0.413), "b5693b", 0.046, 1)
            screen.box((x, 6.42, -17.5), (0.035, 5.91, 0.027), "ffb950", m=6.3)
    for j in range(8):
        z = 9 - j * 3.96
        shell.box((0, 10.39, z), (17, 0.33, 0.32), "593838", 0.04)
        for x in (-5.85, 5.85):
            shell.cyl(x, 9.93, z, 0.28, 0.84, "28192b")
            shell.cyl(x, 9.498, z, 0.26, 0.04, "ffe199", 7)
    for s in (-1, 1):
        for j in range(11):
            x = s * (0.22 + j * 0.48)
            shell.box((x, 6.41, -17.953), (0.41, 5.25, 0.079), "4f3038", 0.032)
            shell.box((x, 6.41, -17.9), (0.025, 5.25, 0.024), "945842", m=1)
    for y in [3.78, 9.2]:
        shell.box((0, y, -17.92), (18, 0.085, 0.12), "ea9252", m=6.1)
    return shell, rig, screen, artpanel(), cabinet(), salon(), console()


# Camera elevation, distance down the aisle, point of interest.
camera = CubicSpline(
    [914, 952, 986, 1012, 1040, 1059, 1086],
    [
        [5.4, 13.2, 1.9, -6],
        [5.16, 9.3, 0.97, -5],
        [4.3, 6.62, 0.75, -4],
        [3.61, 5.1, 1.35, -5.7],
        [3.77, 2.52, 4.21, -13],
        [5.52, -5.27, 6.25, -17.3],
        [6.44, -14.2, 6.44, -17.3],
    ],
    bc_type="clamped",
)


def drop(i, a, b):
    t = min(1, max(0, (i - a) / (b - a)))
    # accelerate under gravity then brake over the last third
    return (1 - t * t) ** 3


def floor(i):
    if i >= 1087:
        from lounge import tavern

        tavern(i)
        return
    shell, rig, screen, art, bar, seat, table = build()
    h, z, y, b = camera(i)
    begin([0, h, z], [0, y, b], 66, 1)
    main["time"].value = i / 30
    main["ignite"].value = 0.13 + 0.87 * E(i, 998, 1046)
    draw(shell)
    draw(bar, (0, 11 * drop(i, 933, 969), 0))
    draw(rig, (0, 6 * drop(i, 993, 1035), 0))
    draw(screen, (0, 10 * drop(i, 996, 1040), 0))
    draw(art, (0, 6.44 + 9 * drop(i, 1004, 1046), -17.3))
    for j in range(3):
        for sign in (-1, 1):
            t = 947 + j * 9 + (4 if sign > 0 else 0)
            a = drop(i, t, t + 32)
            x = sign * (3.46 - 0.49 * j)
            r = ry(-sign * 1.18)
            draw(seat, (x, 11 * a + 0.015, -10 + 4.9 * j), r)
            draw(
                table,
                (x - sign * 1.37, 11 * drop(i, t + 6, t + 39) + 0.016, -9.6 + 4.9 * j),
                r,
            )
    im = finish(2, 10)
    bg(cv2.convertScaleAbs(im, alpha=1.09, beta=-12))
    if i >= 1080:
        # Keep the fibres in focus as we hand off the same print to the estimate.
        from lounge import print_tile

        ph = 480 * 4.32 / ((z + 17.3) * math.tan(math.radians(33)))
        fade(E(i, 1080, 1086))
        import design as D

        D.c.drawImageRect(
            print_tile(),
            sk.Rect.MakeXYWH(270 - ph * 8 / 9, 480 - ph * 0.5, ph * 16 / 9, ph),
            sk.SamplingOptions(sk.FilterMode.kLinear),
        )
        pop()
    particles(i, n=53)
    if 967 < i < 1023:
        fade(E(i, 967, 976) * (1 - E(i, 1015, 1023)))
        for x, city, price in [(141, "MILANO", "2 850 €"), (399, "ROMA", "3 400 €")]:
            tr(x, 224)
            rect(-100, -53, 200, 116, "84080816", 9)
            rect(-99, -56, 198, 112, "ffe7b7", 7)
            rect(-94, -51, 188, 102, "9a5831", 5, 1.4)
            txt(city, 0, -23, 23, "612b22")
            txt(price, 0, 17, 37, "19101a")
            pop()
        pop()
    if 1045 < i < 1085:
        fade(E(i, 1045, 1052) * (1 - E(i, 1075, 1079)))
        rect(0, 615, 540, 283, gr(0, 615, 0, 898, "00090c17", "f7090c17", "00090c17"))
        pop()
        fade(E(i, 1046, 1053) * (1 - E(i, 1071, 1077)))
        txt("И Н В Е С Т И Ц И И", 270, 720, 19)
        txt("2 000 000+ $", 270, 777, 54, "ffdb8d")
        pop()
