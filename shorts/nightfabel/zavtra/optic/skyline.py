"""Modular background at real depth. Lit facades and bent foliage."""


def skyline():
    rng = random.Random(141)
    lights = [
        light(c, f)
        for c in ("ffa854", "fff0c1", "8fbdff", "ffdf92")
        for f in (0.41, 1.1, 2.4, 6.0)
    ]
    for j in range(3):
        for i in range(-4, 3):
            x = i * (2.40 + 1.57 * j) + 0.9 - j * 0.42
            y = 8.94 + 6 * j + rng.uniform(-0.72, 0.81)
            h = (
                rng.uniform(-0.74, 0.64)
                if j == 0
                else rng.uniform(0.98, 3.54) + j * 0.66
            )
            if j == 2 and i == 0:
                h = 2.3
            width = (2.19 + 1.32 * j) * rng.uniform(0.78, 1.09)
            wall = mat(
                rng.choice(["263657", "344361", "2d384e", "22304b"]),
                0.74,
                0,
                0.54 + j * 0.58,
            )
            block((x, y, h - 3), (width, 2, 6), wall)
            block((x, y, h), (width + 0.08, 2.11, 0.052), steel)
            for k in range(4):
                z = rng.uniform(0.09, 0.43)
                block(
                    (x + rng.uniform(-0.39, 0.39) * width, y - 0.34, h + z / 2),
                    (0.26, 0.26, z),
                    wall,
                )
            for a in range(-6, 7):
                xx = x + a * width * 0.073
                block((xx - 0.051, y - 1.026, h - 3), (0.013, 0.05, 6), steel)
                for k in range(22):
                    if rng.random() < 0.54:
                        continue
                    block(
                        (xx, y - 1.01, h - 0.114 - k * (0.184 + 0.05 * j)),
                        (0.061 + 0.017 * j, 0.03, 0.095 + 0.02 * j),
                        rng.choice(lights),
                    )
            for k in range(12):
                block(
                    (x, y - 1.022, h - k * (0.368 + 0.1 * j)),
                    (width, 0.051, 0.014),
                    steel,
                )
            if j == 0:
                for k in range(3):
                    x2 = x + rng.uniform(-0.42, 0.42) * width
                    stick((x2, y, h), (x2, y, h + 0.59), 0.005, steel, n=6)
                    stick(
                        (x2 - 0.101, y, h + 0.49),
                        (x2 + 0.101, y, h + 0.49),
                        0.005,
                        steel,
                        n=6,
                    )
    x = 0.39
    for j, (z, w, h) in enumerate(
        [
            (0, 2.84, 2.3),
            (1.36, 1.77, 0.57),
            (1.812, 1.04, 0.47),
            (2.18, 0.69, 0.34),
            (2.425, 0.39, 0.2),
        ]
    ):
        block((x, 10.43, z), (w, 0.98, h), mat("394766", 0.67, 0, 0.83))
        block(
            (x, 10.43, z + h * 0.5),
            (w + 0.056, 1.011, 0.033),
            mat("ba9275", 0.5, 0, 0.72),
        )
        for k in range(-4, 5):
            xx = x + w * 0.106 * k
            block((xx, 9.91, z), (0.014, 0.056, h), light("df9e5e", 0.82))
            for u in range(int(h / 0.124)):
                if U(0, 1) < 0.81:
                    block(
                        (xx + 0.044, 9.91, z - h / 2 + 0.074 + 0.124 * u),
                        (0.037, 0.045, 0.066),
                        rng.choice(lights),
                    )
    stick((x, 10.4, 2.51), (x, 10.4, 3.53), 0.011, light("ffb862", 1.33))
    turn((x, 10.4, 3.53), (0.034,) * 3, light("ff4f20", 5))
    for j in (-1, 1):
        block(
            (j * 0.98, 3.74, -0.45), (1.29, 1.1, 2.78), mat("1e2939", 0.48, 0.15, 0.25)
        )
    for i in range(52):
        x1 = U(-3, 0.5)
        z1 = U(-0.71, 0.32)
        turn((x1, 4.6, z1), (0.009,) * 3, light("ffd593", 7), n=8)
    for i in range(840):
        x1 = U(-1.3, 1.25)
        z1 = U(0.3, 2.67)
        v = U(0.001, 0.0035)
        turn(
            (x1, 1.24, z1),
            (v, v, 0.002 + v * 1.14),
            mat("7991ac", 0.12, 0.28, 0.18),
            n=7,
        )
        if i % 7 == 0:
            stick(
                (x1, 1.24, z1),
                (x1 - 0.002, 1.24, z1 + U(0.021, 0.088)),
                0.00076,
                mat("435a74", 0.16, 0.5, 0.24),
                n=5,
            )


def leaf_shape(leaf):
    v = []
    faces = []
    rows = []
    for j in range(13):
        t = j / 12
        w = 0.073 * (0.016 + sin(pi * t) ** 0.86)
        y = -0.14 + 0.327 * t
        z = 0.024 * sin(pi * t) - 0.059 * t**3
        rows.append((0, y, z))
        for k in range(5):
            s = (k - 2) / 2
            v.append(
                (
                    s * w,
                    y + 0.011 * abs(s),
                    z + 0.025 * abs(s) * sin(pi * t) + 0.006 * sin(j * 0.88 + s),
                )
            )
            if k and j:
                a = 5 * j + k
                faces.append((a - 6, a - 5, a, a - 1))
    mesh(
        "Leaf",
        v,
        faces,
        (0, 0, 0),
        mat(r.choice(["165440", "375921", "58712a", "094035"]), 0.46),
        leaf,
        True,
    )
    path(rows, 0.0018, "698441", leaf)


def spines(parent, x, h):
    raised = r.choice([brass, suede, ink])
    for offset in (0.019, h - 0.019, 0.031, h - 0.033):
        block((x, -0.128, offset), (0.048, 0.004, 0.003), raised, 0.001, parent)
    block((x, -0.126, h * 0.63), (0.039, 0.011, h * 0.26), suede, 0.002, parent)
    for v in (0.54, 0.73):
        block((x, -0.132, h * v), (0.032, 0.002, 0.0016), brass, 0.0006, parent)
    for j in range(3):
        block(
            (x, -0.132, h * 0.61 + 0.006 * j),
            (0.02 + 0.006 * sin(j), 0.002, 0.0015),
            brass,
            0.0004,
            parent,
        )
