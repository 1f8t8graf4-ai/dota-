"""VOODOO. A 24 x 31 metre hall with a rear balcony, islands, booths, side gallery and a stage."""

from light import *


def stamp(a, k, word, scale, c, sub="", bg="070912", ft=0):
    im, d, done = texture(a, k, bg)
    txt(d, (256, 244 if sub else 256), word, scale, c, ft)
    if sub:
        txt(d, (256, 352), sub, 24, c)
    done()


def tubes(m, p, sizes, c, k, n=7):
    m.tube(p, sizes, c, k, n)


def dancer(kind, pose, seed=1):
    m = Mesh()
    rng = random.Random(seed)
    coat = ["222439", "512139", "163859", "201a26", "303c48", "532a33"][seed % 6]
    hair = rng.choice(["301928", "382124", "24151f", "714732"])
    skin = "855052"
    girl = kind % 2
    k = 9
    w = 0.19 - 0.027 * girl
    for a in [-1, 1]:
        x = a * 0.083
        dx = x * 1.5 + rng.uniform(-0.05, 0.05)
        m.tube(
            [
                (x, 0.91, 0),
                (x, 0.74, 0),
                (dx, 0.52, -0.052),
                (dx, 0.33, 0.007),
                (dx, 0.082, 0.02),
            ],
            [0.086, 0.082, 0.061, 0.061, 0.038],
            coat if not girl else skin,
            k,
            6,
        )
        m.tube(
            [(dx, 0.058, 0.06), (dx, 0.058, -0.07), (dx, 0.046, -0.158)],
            [0.046, 0.062, 0.025],
            "121019",
            k,
            5,
        )
    m.tube(
        [
            (0, 0.8, 0),
            (0, 0.93, 0),
            (0, 1.116, 0),
            (0, 1.31, 0),
            (0, 1.422, 0),
            (0, 1.493, 0),
            (0, 1.53, 0),
        ],
        [w, w * 1.02, w * 0.76, w * 0.96, w * 1.13, w * 0.89, 0.06],
        coat,
        k,
        9,
        flat=([0, 0, 1], 0.69),
    )
    if girl:
        m.tube(
            [(0, 1, 0), (0, 0.86, 0), (0, 0.65, 0)],
            [0.145, 0.193, 0.223],
            coat,
            k,
            10,
            flat=([0, 0, 1], 0.74),
        )
    m.tube([(0, 1.43, 0), (0, 1.63, -0.02)], [0.066, 0.057], skin, k, 7)
    m.tube(
        [
            (0, 1.548, -0.064),
            (0, 1.601, -0.033),
            (0, 1.697, -0.017),
            (0, 1.756, -0.012),
            (0, 1.789, -0.01),
        ],
        [0.04, 0.082, 0.099, 0.085, 0.026],
        skin,
        k,
        8,
    )
    m.tube(
        [(0, 1.617, 0.047), (0, 1.71, 0.003), (0, 1.774, -0.002), (0, 1.808, -0.02)],
        [0.081, 0.115, 0.095, 0.032],
        hair,
        k,
        9,
    )
    if girl:
        m.tube(
            [
                (0, 1.75, 0.016),
                (0, 1.631, 0.058),
                (0, 1.512, 0.084),
                (0.035, 1.397, 0.092),
            ],
            [0.102, 0.128, 0.112, 0.062],
            hair,
            k,
            7,
        )
    for a in [-1, 1]:
        u = a * w
        lift = pose == 3 or pose == a
        if lift:
            el = [u * 1.97, 1.645 + rng.uniform(-0.05, 0.05), -0.13]
            wr = [u * rng.uniform(1.15, 2.53), 1.96 + rng.uniform(-0.12, 0.03), -0.18]
        elif pose == 4:
            el = [u * 1.48, 1.17, -0.115]
            wr = [u * 1.72, 1.21, -0.415]
        else:
            el = [u * 1.42, 1.128, -0.046]
            wr = [u * 1.36, 0.98, -0.318] if pose != 0 else [u * 1.22, 0.849, -0.106]
        colr = skin if girl else coat
        m.tube([(u, 1.407, 0), el, wr], [0.074, 0.051, 0.035], colr, k, 6)
        m.tube(
            [wr, A(wr) + norm(A(wr) - el) * 0.066, A(wr) + norm(A(wr) - el) * 0.142],
            [0.032, 0.043, 0.018],
            skin,
            k,
            6,
        )
    return m.arrays()


def crowd(m, groups):
    rng = random.Random(89)
    models = [dancer(i, rng.choice([0, 1, -1, 3, 4, 0, 1, -1]), i) for i in range(24)]
    for x, y, z, heading, sz in groups:
        v, idx = rng.choice(models)
        a = v.copy()
        rot = R(0, heading, 0)
        a[:, :3] = a[:, :3] @ rot.T * sz + [x, y, z]
        a[:, 3:6] = a[:, 3:6] @ rot.T
        a[:, 10:] = [rng.random() * 6.28, y]
        m.idx.append(idx + m.count)
        m.verts.append(a)
        m.count += len(a)


def hero():
    m = Mesh()

    def sh(t, r, c, k=1):
        m.tube(t, r, c, k, 18, flat=([0, 0, 1], 0.69))

    sh(
        [
            (0, 0.55, 0),
            (0, 0.84, 0),
            (0, 1.11, 0),
            (0, 1.32, -0.02),
            (0, 1.465, -0.04),
            (0, 1.515, -0.047),
            (0, 1.545, -0.047),
        ],
        [0.202, 0.211, 0.183, 0.245, 0.257, 0.16, 0.096],
        "1c192a",
    )
    sh(
        [(0, 1.487, -0.041), (0, 1.553, -0.048), (0, 1.58, -0.06)],
        [0.13, 0.114, 0.098],
        "777689",
    )
    m.tube([(0, 1.557, -0.057), (0, 1.66, -0.081)], [0.072, 0.066], "ad7250", 1, 12)
    m.tube(
        [
            (0, 1.606, -0.121),
            (0, 1.65, -0.101),
            (0, 1.75, -0.076),
            (0, 1.81, -0.079),
            (0, 1.84, -0.082),
        ],
        [0.044, 0.089, 0.102, 0.069, 0.021],
        "aa775d",
        1,
        18,
    )
    m.tube(
        [
            (0, 1.658, -0.033),
            (0, 1.707, -0.057),
            (0, 1.772, -0.08),
            (0, 1.823, -0.077),
            (0.016, 1.856, -0.086),
            (0.042, 1.855, -0.12),
        ],
        [0.061, 0.102, 0.119, 0.105, 0.068, 0.018],
        "1c141f",
        1,
        19,
    )
    for a in [-1, 1]:
        m.tube(
            [
                (0.094 * a, 1.674, -0.067),
                (0.104 * a, 1.704, -0.072),
                (0.098 * a, 1.739, -0.078),
            ],
            [0.009, 0.019, 0.012],
            "aa6656",
            1,
            9,
        )
        m.tube(
            [
                (0.048 * a, 1.5, -0.035),
                (0.179 * a, 1.458, -0.039),
                (0.227 * a, 1.388, -0.031),
                (0.315 * a, 1.17, -0.134),
                (0.293 * a, 1.154, -0.378),
            ],
            [0.063, 0.088, 0.088, 0.07, 0.057],
            "1e192c",
            1,
            12,
        )
        m.tube(
            [(0.292 * a, 1.154, -0.36), (0.29 * a, 1.154, -0.416)], 0.055, "dfc8b3", 1
        )
        m.tube(
            [
                (0.29 * a, 1.15, -0.403),
                (0.29 * a, 1.139, -0.494),
                (0.287 * a, 1.104, -0.556),
            ],
            [0.043, 0.051, 0.028],
            "ab6a56",
            1,
        )
        m.tube(
            [
                (0.09 * a, 1.508, 0.015),
                (0.172 * a, 1.48, 0.047),
                (0.222 * a, 1.443, 0.051),
            ],
            0.0035,
            "7d5262",
            1,
        )
        m.tube(
            [
                (0.095 * a, 1.756, -0.029),
                (0.062 * a, 1.799, 0.008),
                (0.023 * a, 1.817, 0.021),
            ],
            [0.002, 0.004, 0.001],
            "634838",
            1,
        )
    return m


def build():
    a = Image.new("RGB", (2048, 2048))
    stamp(a, 0, "VOODOO", 96, "ffecd9")
    stamp(a, 1, "WC  ›", 136, "ffd99c")
    stamp(a, 2, "B A R", 121, "ffe1a3")
    stamp(a, 3, "V I P", 110, "ffc99a")
    stamp(a, 4, "VOODOO", 96, "ffb6bc", "M   O   S   C   O   W")
    e = Room(a, 1)
    m = Mesh()
    b = m.box
    b((0, 4.7, -14.5), (24, 10, 0.23), "171121")
    b((0, 9.61, 0), (25, 0.22, 31), "120e21")
    for a in [-1, 1]:
        b((a * 12, 4.74, 0), (0.21, 9.61, 31), "15152b")
        for i in range(88):
            b((a * 11.83, 4.34, -14.3 + i * 0.332), (0.24, 8.68, 0.083), "342138", 1)
        for z in (-11, -6, -1, 4, 9, 14):
            b((a * 8.15, 4.81, z), (0.64, 9.54, 0.72), "201d31", 7)
            for side in (-1, 1):
                b(
                    (a * 7.82, 4.6, z + 0.284 * side),
                    (0.027, 8.7, 0.044),
                    "f74770" if a == -1 else "4281dc",
                    10,
                )
            for y in (3.77, 4.04, 8):
                b((a * 8.15, y, z), (0.79, 0.064, 0.83), "cf9563", 3)
        b((a * 10.15, 3.8, 0.24), (3.8, 0.44, 28.6), "221829", 7)
        b((a * 8.23, 3.72, 0.24), (0.08, 0.071, 28.6), "ff9655", 11)
        for j in range(114):
            b((a * 8.34, 4.512, -14 + j * 0.25), (0.039, 1.04, 0.036), "ab795c", 3)
        for y in [4.035, 5.04]:
            b((a * 8.345, y, 0.2), (0.07, 0.059, 28.3), "dea66b", 3)
        for z in [-10, -5, 0, 5, 10]:
            for i in range(3):
                b((a * (9.25 + i * 0.87), 7.65, z), (0.043, 0.056, 4.4), "df7352", 10)
            b((a * 11.55, 5.3, z), (0.63, 2.45, 0.094), "c07959", 3)
            b((a * 11.58, 2.95, z), (0.52, 0.044, 3.9), "d67859", 11)
    # truss, moving lights
    for j in range(5):
        z = -11.5 + 5.25 * j
        for y in [8.52, 8.94]:
            b((0, y, z), (23.6, 0.096, 0.11), "52435b", 7)
        for x in range(-19, 20):
            m.tube(
                [(0.6 * x, 8.52, z), (0.6 * x + 0.49, 8.94, z)], 0.028, "413955", 7, 5
            )
        for a in [-1, 1]:
            x = a * (4.9 + j * 0.42)
            disk(m, x, 8.3, z, 0.203, 0.32, "332c41", 3, 10)
            disk(m, x, 8.283, z, 0.142, 0.024, "fff4fb", 12, 10)
            b((a * 7.31, 8.68, z), (0.045, 0.054, 5.23), "375eae", 11)
    # stage backdrop, scalloped radial led halo, dj
    b((0, 0.455, -12.47), (15.3, 0.91, 3.74), "151127", 1)
    for j in range(4):
        b((0, 0.22 + j * 0.221, -9.6 - 0.28 * j), (7, 0.057, 0.36), "593d5b", 3)
        b((0, 0.225 + j * 0.221, -9.4 - 0.28 * j), (7, 0.028, 0.021), "ff518f", 11)
    for i in range(112):
        phi = i * pi / 56
        r = 3.63 + 0.86 * sin(phi * 6) ** 2
        x, y = cos(phi), sin(phi)
        m.tube(
            [(x * 2.7, 4.56 + 2.7 * y, -14.02), (r * x, 4.56 + r * y, -14.02)],
            0.038,
            "ff4f8d" if x < 0 else "7893ff",
            17,
            6,
        )
    for i in (0, 1, 2):
        m.tube(
            [
                (
                    (2.68 + i * 0.076) * cos(phi),
                    4.56 + (2.68 + i * 0.076) * sin(phi),
                    -13.97,
                )
                for phi in np.linspace(0, 2 * pi, 144)
            ],
            0.026,
            "ff8ba6",
            11,
        )
    m.panel((0, 4.6, -13.68), (8, 0, 0), (0, 7.2, 0), "ffffff", 25, 0)
    for a in [-1, 1]:
        for j in range(10):
            y = 2.0 + j * 0.52
            b(
                (a * (4.44 + 0.44 * sin(j * 0.64)), y, -13.91),
                (4.57, 0.079, 0.12),
                "f15d95" if a < 0 else "4196ff",
                17,
            )
        for i in range(5):
            b((a * 5.98, 1.36 + i * 0.86, -11.65), (1.2, 0.81, 1.18), "171623", 1, 0.07)
    b((0, 1.426, -11.5), (4.4, 1.08, 1.12), "140e26", 1)
    for i in range(55):
        b(
            ((i - 27) * 0.078, 1.452, -10.93),
            (0.048, 0.78 - 0.5 * sin(i * 0.3) ** 2, 0.03),
            "fb709c",
            17,
        )
    # Room on the right, behind the gallery
    b((9.95, 1.74, 6.53), (4.05, 3.48, 0.21), "282036", 1)
    b((9.94, 1.205, 6.67), (2.07, 2.41, 0.138), "100d18", 1)
    b((8.09, 2.24, 9.42), (0.76, 0.273, 0.074), "241d26", 1)
    m.panel((8.09, 2.24, 9.46), (0.6, 0, 0), (0, 0.57, 0), "ffffff", 25, 1)
    for i in (-1, 1):
        b((9.94 + 1.073 * i, 1.208, 6.73), (0.044, 2.422, 0.034), "ef8651", 10)
    m.panel((8.97, 2.96, 6.65), (1.32, 0, 0), (0, 1.33, 0), "ffffff", 25, 1)
    for a in (-1, 1):
        for z in [-8.45, -3.45, 1.55, 6.55, 11.55]:
            if a == 1 and z >= 6:
                continue
            b((a * 10.47, 0.374, z), (2.17, 0.73, 3.96), "681c33", 1, 0.17)
            b((a * 11.22, 0.931, z), (0.63, 1.1, 4.1), "681c33", 1, 0.19)
            for i in (-1, 1):
                b(
                    (a * 10.47, 0.74, z + i * 1.79),
                    (2.12, 0.85, 0.53),
                    "62132e",
                    1,
                    0.19,
                )
            disk(m, a * 9.39, 0.65, z, 0.64, 0.056, "b28056", 3, 30)
            disk(m, a * 9.39, 0.7, z, 0.126, 0.23, "ff9964", 11, 10)
    # gold island bar matching the last zero, backlit tiered bottle display
    for y, r, h, c, k, ri in [
        (0, 2.67, 1.085, "683d2c", 7, 2.22),
        (1.085, 2.88, 0.085, "755037", 7, 2.14),
        (0.12, 1.12, 2.96, "6b3b33", 3, 0.002),
        (2.88, 1.27, 0.14, "faca77", 11, 0),
    ]:
        disk(m, 0, y, 3, r, h, c, k, 88, ri)
    for y in [0.16, 1.05, 1.166]:
        hoop(m, (0, y, 3), 2.69 if y < 1.1 else 2.86, 0.02, "ffbb65", 11)
    for i in range(110):
        p = i * pi / 55
        disk(m, 2.68 * cos(p), 0.16, 3 + 2.68 * sin(p), 0.032, 0.89, "a66748", 3, 6)
    rng = random.Random(7)
    for j in range(3):
        y = 1.27 + 0.49 * j
        disk(m, 0, y, 3, 1.32, 0.047, "ffd297", 11, 52)
        for i in range(31):
            p = i * pi / 15.5
            x, z = 1.214 * cos(p), 3 + 1.214 * sin(p)
            h = rng.uniform(0.25, 0.39)
            m.tube(
                [
                    (x, y + 0.053, z),
                    (x, y + h * 0.68, z),
                    (x, y + h * 0.8, z),
                    (x, y + h, z),
                ],
                [0.06, 0.062, 0.025, 0.023],
                rng.choice(["181521", "743327", "834527", "233742"]),
                7,
                6,
            )
            disk(m, x, y + 0.119, z, 0.063, 0.078, "b69278", 1, 6)
    for j in range(4):
        hoop(m, (0, 3.33 + j * 0.23, 3), 2.97 - j * 0.25, 0.023, "e29a50", 10)
    for i in range(72):
        p = i * pi / 36
        m.tube(
            [
                (2.95 * cos(p), 3.37, 3 + 2.95 * sin(p)),
                (2.2 * cos(p), 4.01, 3 + 2.2 * sin(p)),
            ],
            0.012,
            "f5ae5d",
            10,
            5,
        )
    for x in (-1.84, 1.84):
        m.tube([(x, 3.5, 3), (x, 9.5, 3)], 0.017, "c69065", 3)
    for i in range(16):
        if i % 4 == 0:
            continue
        p = i * pi / 8
        x, z = 3.52 * cos(p), 3 + 3.52 * sin(p)
        disk(m, x, 0.014, z, 0.249, 0.034, "ac7e52", 3, 24)
        disk(m, x, 0.047, z, 0.034, 0.667, "c5976c", 3, 8)
        disk(m, x, 0.71, z, 0.241, 0.124, "7e2940", 1, 18)
    for r in [3.88, 4.01, 6.73]:
        hoop(m, (0, 0.014, 3), r, 0.017, "9b583d", 10, 116)
    # mezzanine: floor begins behind lip at z=11
    b((0, 3.8, 13.4), (23.7, 0.41, 4.88), "21182c", 1)
    b((0, 5.09, 11.08), (21, 0.076, 0.084), "cf9f63", 3, 0.031)
    b((0, 4.087, 11.08), (21, 0.06, 0.062), "da8d4a", 10)
    for i in range(65):
        b(((i - 32) * 0.32, 4.55, 11.08), (0.03, 1.14, 0.033), "9c7058", 3)
    e.add("hall", m)
    m = Mesh()
    m.box((0, -0.055, 0), (24, 0.11, 31), "252032", 6)
    e.add("floor", m)
    e.add("misha", hero())
    people = [(0, 0.916, -12.28, pi, 1)]
    for i in range(610):
        x = rng.uniform(-7.3, 7.3)
        z = rng.uniform(-9.24, 8.4)
        if (
            hypot(x, z - 3) < 4.03
            or (z > -0.55 and abs(x) < 4.45)
            or (z > 0 and rng.random() < 0.61)
        ):
            continue
        if min([hypot(x - u, z - w) for u, _, w, _, _ in people]) < 0.505:
            continue
        people.append((x, 0, z, rng.uniform(-0.69, 0.69), rng.uniform(0.89, 1.09)))
    for a in [-1, 1]:
        for i in range(20):
            z = rng.uniform(-11, 9)
            people.append(
                (
                    a * rng.uniform(8.64, 9.67),
                    4.022,
                    z,
                    a * pi / 2,
                    rng.uniform(0.9, 1.06),
                )
            )
        for phi in [0.1, 0.34, 0.65, 0.85, 1.21, 1.77, 1.97, 2.46, 2.75, 3.08]:
            people.append(
                (
                    a * 3.35 * sin(phi),
                    0,
                    3 + 3.38 * cos(phi),
                    a * phi,
                    rng.uniform(0.91, 1.04),
                )
            )
        for i in range(4):
            people.append(
                (
                    a * 1.67 * cos(0.8 * i),
                    0,
                    3 + 1.67 * sin(0.8 * i),
                    pi * 0.5 - 0.8 * i,
                    1.04,
                )
            )
    m = Mesh()
    crowd(m, people)
    e.add("crowd", m)
    return e


def circle(f):
    u = s(f, 1425, 1461)
    r = 39 + 293 * u
    cx = 360 + 204 * (1 - u)
    a = np.zeros((H, W, 3), np.uint8)
    a[:] = [9, 28, 44]
    for i in range(-18, 20):
        d = 33 + 42 * u
        x = int(cx + i * d)
        y = int(640 + i * d)
        cv2.line(a, (x, 0), (x, H), (19, 53, 71), 1, cv2.LINE_AA)
        cv2.line(a, (0, y), (W, y), (19, 53, 71), 1, cv2.LINE_AA)
    for rad in [1.32, 1.56, 2, 2.13, 3.8, 5, 6.45]:
        cv2.circle(a, (round(cx), 640), int(r * rad), (24, 75, 93), 2, cv2.LINE_AA)
    for i in range(24):
        p = i * pi / 12
        x = round(cx + 3 * r * cos(p))
        y = round(640 + 3 * r * sin(p))
        cv2.circle(a, (x, y), int(0.182 * r), (32, 85, 101), 1, cv2.LINE_AA)
    g = Image.fromarray(a)
    d = ImageDraw.Draw(g, "RGBA")
    for i in range(2):
        lift = s(f, 1358 + i * 14, 1374 + i * 14)
        k = 1 - s(f, 1408 + i * 2, 1415 + i * 2)
        if k:
            d.text(
                (
                    360 + (1 - lift) * (480 if i else -480),
                    327 + 109 * i + (1 - k) * (269 - 109 * i),
                ),
                ("+" if i else " ") + "300 000 $",
                font=cabin.font(63),
                fill=(255, 246, 221, int(255 * k)),
                anchor="mm",
            )
    q = s(f, 1411, 1419)
    if q:
        alpha = int(255 * q * (1 - s(f, 1429, 1449)))
        d.text(
            (cx + 1.26 * r, 640),
            "$",
            font=cabin.font(round(r * 1.78)),
            fill=(255, 214, 129, alpha),
            anchor="lm",
        )
        d.text(
            (cx - 1.09 * r, 640),
            "600 00",
            font=cabin.font(round(r * 2.40)),
            fill=(255, 214, 129, alpha),
            anchor="rm",
        )
        d.ellipse(
            (cx - r, 640 - r, cx + r, 640 + r),
            outline=(255, 203, 116, int(255 * q)),
            width=int(0.24 * r),
        )
    return lens(np.asarray(g).copy(), 0.67)


def film():
    e = build()

    def one(f):
        t = (f - 840) / 30
        if f < 921:
            u = (f - 840) / 81
            q = s(u, -0.19, 1.1)
            eye = lerp([-2.32, 5.72, 13.07], [-0.17, 7.44, 12.05], q)
            dest = lerp([-1.67, 5.40, 11.49], [0.43, 2.96, 1.13], q)
            fov = 59 + 24 * q
        elif f < 970:
            u = (f - 921) / 82
            q = s(u, -0.26, 1.22)
            eye = lerp([3.68, 7.75, 10.81], [5.41, 4.97, 4.57], q)
            dest = lerp([-1.96, 2.59, -1.03], [-1.71, 2.96, -5.7], q)
            fov = 87 - 11 * q
        elif f < 1003:
            u = (f - 970) / 33
            eye = lerp([-3.74, 2.29, -0.16], [-1.71, 1.86, -2.36], u)
            dest = lerp([0.51, 3.42, -12.1], [0.18, 2.68, -12.99], u)
            fov = 71 - 7 * u
        elif f < 1064:
            u = (f - 1003) / 61
            q = s(u, -0.11, 1.13)
            eye = lerp([7.88, 1.8, 10.91], [4.18, 1.84, 9.55], q)
            dest = lerp([7.62, 2.18, 5.47], [-0.24, 2.35, 1.95], q)
            fov = 69 + 10 * q
        else:
            u = (f - 1463) / 67
            q = s(u, -0.033, 1.08)
            eye = lerp([0, 8.06, 3.023], [-2.2, 3.17, 8.95], q)
            dest = lerp([0, 3.44, 3], [0.85, 3.49, -10.51], q * q)
            fov = 102 - 38 * q
        parts = {
            "floor": tr(),
            "hall": tr(),
            "crowd": tr(),
            "misha": tr([-1.42, 4, 11.57], [0, -0.056 + 0.055 * sin(t * 3), 0]),
        }
        a = e.shot(
            parts,
            eye,
            dest,
            fov,
            t,
            key=(0.44, 6, -13.41),
            look=(0, 0, -1),
            roll=0.009 * sin(t),
        )
        a = lens(a, 0.83)
        if f < 921:
            v.start(a)
            u = s(f, 843, 852) * (1 - s(f, 889, 900))
            if u:
                v.tr(37, 152 - 11 * u)
                L("f7bd78", 2, (0, 0), (93, 0))
                for j, (w, size) in enumerate(
                    [("МИША ВУДУ", 34), ("V O O D O O    /    M O S C O W", 10)]
                ):
                    v.c.drawString(
                        w,
                        0,
                        37 + 20 * j,
                        skia.Font(
                            skia.Typeface.MakeFromFile(
                                str(Path(os.environ["FONTS"]) / "Montserrat-700.ttf")
                            ),
                            size,
                        ),
                        skia.Paint(Color=0xFFF9EAD9, AntiAlias=True, Alphaf=float(u)),
                    )
                pop()
                a = v.C.output()
        if 1455 <= f < 1479:
            a = blend(circle(f), a, s(f, 1455, 1479))
        return a

    if not os.getenv("RINGS"):
        render(840, 1064, one)
    render(1360, 1456, circle)
    render(1456, 1530, one)


if __name__ == "__main__":
    film()
