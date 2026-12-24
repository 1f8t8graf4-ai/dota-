from cabin import *


def sedan(color="19202d"):
    m = Mesh()
    b = m.box
    # Horizontal profiles, rear to front
    sections = [
        [2.45, 0.72, 0.69, 0.76, 0.74],
        [2.39, 0.87, 0.82, 0.86, 0.75],
        [2.18, 0.928, 0.87, 0.87, 0.81],
        [1.75, 0.948, 0.908, 0.866, 0.823],
        [1.41, 0.94, 0.95, 0.94, 0.83],
        [1.1, 0.932, 1.22, 1.13, 0.77],
        [0.76, 0.939, 1.421, 1.325, 0.694],
        [0.4, 0.941, 1.458, 1.385, 0.674],
        [-0.28, 0.938, 1.448, 1.37, 0.669],
        [-0.55, 0.941, 1.386, 1.32, 0.69],
        [-1.28, 0.947, 0.951, 0.93, 0.834],
        [-1.52, 0.958, 0.922, 0.895, 0.87],
        [-2.15, 0.924, 0.838, 0.817, 0.801],
        [-2.36, 0.871, 0.744, 0.73, 0.756],
        [-2.418, 0.734, 0.589, 0.613, 0.702],
    ]
    profiles = []
    for z, w, h, top, d in sections:
        low = min(0.837, top - 0.037)
        q = [
            (0, 0.182),
            (w * 0.92, 0.178),
            (w, 0.327),
            (w, 0.486),
            (w * 0.983, low - 0.04),
            (w * 0.972, low),
            (w * 0.95, low + 0.021),
            (d, top - 0.026),
            (d * 0.91, top),
            (d * 0.6, h - 0.01),
            (0, h),
        ]
        q = q + [(-a, y) for a, y in q[-2::-1]]
        profiles.append([(a, y, z) for a, y in q])
    a = A(profiles)
    for i in range(len(profiles[0]) - 1):
        for j in range(len(a) - 1):
            window = 4 <= j < 10 and i in (6, 13) or j in (4, 5, 9) and 7 <= i <= 12
            m.grid(
                a[j : j + 2, i : i + 2],
                "071525" if window else color,
                5 if window else 7,
            )
    for j in [0, -1]:
        for i in range(10):
            m.grid(np.stack([a[j, [i, i + 1]], a[j, [-i - 1, -i - 2]]]), color, 7)
    for side in (-1, 1):
        x = side * 0.937
        b((side * 0.867, 0.51, 0), (0.13, 0.584, 1.96), color, 7, 0.035)
        for i in [3, 5, 7]:
            m.tube(
                a[3:12, i if side == 1 else 20 - i],
                0.011,
                "a0a9ac" if i == 5 else "293446",
                3,
            )
        for j in [4, 7, 10]:
            m.tube(
                [a[j, 6 if side == 1 else 14], a[j, 7 if side == 1 else 13]],
                0.046,
                "14171b",
                7,
            )
            m.tube([(x, 0.208, a[j, 0, 2]), (x, 0.759, a[j, 0, 2])], 0.006, "030812")
        for z in [1.01, -0.12]:
            b((x, 0.731, z), (0.041, 0.032, 0.176), "777a84", 3, 0.01)
        b((side * 1.011, 0.965, -0.921), (0.245, 0.109, 0.183), color, 7, 0.044)
        b((side * 1.031, 0.965, -0.825), (0.168, 0.065, 0.01), "515664", 5)
        for z in [1.577, -1.518]:
            m.tube(
                [(side * 0.735, 0.342, z), (side * 0.958, 0.342, z)],
                0.348,
                "090811",
                0,
                40,
            )
            for r in [0.367, 0.393]:
                m.tube(
                    [
                        (side * 0.962, 0.342 + r * sin(t), z + r * cos(t))
                        for t in np.linspace(-0.31, pi + 0.31, 35)
                    ],
                    0.024,
                    color,
                    7,
                )
        b((side * 0.594, 0.747, 2.411), (0.562, 0.177, 0.09), "490610", 7, 0.043)
        for y in [0.714, 0.753, 0.792]:
            m.tube(
                [
                    (side * 0.34, y, 2.461),
                    (side * 0.687, y + 0.008, 2.46),
                    (side * 0.849, y + 0.022, 2.415),
                    (side * 0.904, y + 0.036, 2.259),
                ],
                0.018,
                "ff1920",
                11,
                10,
                14,
            )
        b((side * 0.494, 0.223, 2.405), (0.225, 0.079, 0.124), "423e3e", 3, 0.032)
        b((side * 0.494, 0.223, 2.47), (0.179, 0.042, 0.016), "060608", 0, 0.007)
        m.tube(
            [
                (side * 0.448, 0.634, -2.445),
                (side * 0.816, 0.676, -2.397),
                (side * 0.876, 0.684, -2.25),
            ],
            0.042,
            "d2ebff",
            12,
            10,
            9,
        )
    b((0, 0.388, 2.335), (1.803, 0.25, 0.25), color, 7, 0.076)
    m.tube([(-0.831, 0.509, 2.467), (0.831, 0.509, 2.467)], 0.011, "a7a7b2", 3)
    b((0, 0.607, 2.457), (0.558, 0.153, 0.015), "999b9b", 3, 0.005)
    m.panel((0, 0.61, 2.47), (0.54, 0, 0), (0, 0.251, 0), "f1ede0", 10, 5)
    b((0, 0.852, 2.411), (1.51, 0.036, 0.081), color, 7, 0.013)
    m.tube([(0, 0.768, 2.452), (0, 0.768, 2.468)], 0.042, "a4aaa9", 3, 20)
    return m


def wheel():
    m = Mesh()
    for side in [1, -1]:
        for r, c, k, h in [
            (0.324, "0d0e15", 0, 0.965),
            (0.253, "a3a7af", 3, 0.971),
            (0.225, "10121a", 0, 0.978),
            (0.071, "75727a", 3, 0.982),
        ]:
            m.tube([(side * 0.954, 0, 0), (side * h, 0, 0)], r, c, k, 42)
            t = np.linspace(0, 2 * pi, 41)
            m.grid(
                np.stack(
                    [
                        np.c_[t * 0 + side * h, r * np.sin(t), r * np.cos(t)],
                        np.c_[t * 0 + side * h, t * 0, t * 0],
                    ]
                ),
                c,
                k,
            )
        for j in range(12):
            t = pi * j / 6
            m.box(
                (side * 0.986, 0.136 * cos(t), 0.136 * sin(t)),
                (0.019, 0.213, 0.03),
                "a3a9b5",
                3,
                0,
                R(t + 0.14, 0, 0),
            )
    return m


def city():
    m = Mesh()
    b = m.box
    rng = np.random.default_rng(116)
    for side in [-1, 1]:
        x = -2 if side < 0 else 6
        b((x + side * 2, 0.031, 0), (4, 0.182, 156), "53545b", 6)
        for z in np.arange(-66, 65, 2):
            b((x, 0.065, z), (0.183, 0.153, 1.97), "777480", 6)
        for step in range(-5, 5):
            z = step * 13
            height = int(rng.integers(4, 9))
            mat = ["604f43", "535361", "8f7863", "614342"][step % 4]
            a = x + side * (2.92 + rng.uniform(-0.27, 0.41))
            b((a + side * 3, height * 1.63, z), (6, 3.26 * height, 12.93), mat, 6)
            for l in range(1, height):
                y = l * 3.2 + 1.68
                if l < 3 or l == height - 1:
                    b((a, y - 1.42, z), (0.51, 0.227, 12.95), "907b62", 6)
                for j in range(5):
                    v = z - 4.9 + j * 2.44
                    b((a, y, v), (0.18, 1.94, 1.57), "201f28", 1)
                    on = rng.random() > 0.57
                    c = (
                        ["ffb966", "da8653", "54779a", "bcaca1"][rng.integers(4)]
                        if on
                        else "111929"
                    )
                    b(
                        (a - side * 0.103, y, v),
                        (0.055, 1.723, 1.382),
                        c,
                        10 if on else 5,
                    )
                    b((a - side * 0.167, y, v), (0.055, 1.74, 0.061), "16151e")
                    b((a - side * 0.141, y + 0.338, v), (0.055, 0.058, 1.42), "16151e")
                    if (step + j) % 4 == 0:
                        b((a - side * 0.23, y - 0.967, v), (0.76, 0.253, 1.919), mat)
            for j in range(4):
                v = z - 4.54 + 3 * j
                b((a - side * 0.088, 1.49, v), (0.38, 2.92, 2.48), "10151c", 7)
                b(
                    (a - side * 0.289, 1.62, v),
                    (0.04, 2.453, 2.28),
                    ["7f542e", "1e3141", "242027", "6c4638"][abs(step * 3 + j) % 4],
                    10,
                )
                b((a - side * 0.35, 1.5, v), (0.16, 2.92, 0.1), "141626")
            b((a - side * 0.38, 2.97, z), (0.97, 0.21, 12.66), "151921", 3)
            b(
                (a - side * 0.72, 2.853, z),
                (0.116, 0.043, 12.24),
                "ff9543" if step % 2 else "b2c5e1",
                11,
            )
            if step % 2 == 0:
                m.panel(
                    (a - side * 0.32, 3.42, z),
                    (0, 0, side * 5.1),
                    (0, 2.43, 0),
                    "ffa659",
                    11,
                    6 if step else 12,
                )
            if step % 3:
                for j in range(8):
                    b(
                        (a - side * 0.28, 1.54, z - 5.8 + j * 1.6),
                        (0.6, 3.1, 0.305),
                        mat,
                        6,
                    )
        for z in range(-55, 58, 11):
            q = z - side * 3.65
            m.tube(
                [
                    (x + side * 0.36, 0.11, q),
                    (x + side * 0.36, 4.7, q),
                    (x - side * 0.36, 5.25, q),
                    (x - side * 1.4, 5.29, q),
                ],
                0.069,
                "414045",
                3,
                7,
                14,
            )
            b(
                (x - side * 1.26, 5.219, q),
                (0.693, 0.069, 0.29),
                "ffb455" if side < 0 else "badfff",
                12,
            )
            for j in range(4):
                m.tube(
                    [
                        (x + side * 0.336, 0.085, q + 2.1 * j),
                        (x + side * 0.336, 0.74, q + 2.1 * j),
                    ],
                    0.059,
                    "484b51",
                    3,
                )
    return m


def ground():
    m = Mesh()
    b = m.box
    b((1, -0.068, 0), (10, 0.13, 145), "11131d", 9)
    for i in range(-8, 9):
        b((2, 0.001, 4 * i), (0.143, 0.009, 1.91), "898677", 4)
    return m


def init_street(e):
    for k, m in [
        ("hero", sedan()),
        ("guest", sedan("4c4540")),
        ("wheel", wheel()),
        ("block", city()),
        ("street", ground()),
    ]:
        e.add(k, m)
    for i in range(5):
        e.geo["g" + str(i)] = e.geo["guest"]
    e.geo["front"] = e.geo["wheel"]


def mileage(t):
    return 1.99 * t**2 if t < 2.75 else 15.049375 + 10.945 * (t - 2.75)


def setup(t):
    u = t - 20.1
    rev = t >= 23.26
    d = mileage(u)
    parts = {"block": tr()}
    for i, z in enumerate([8, -14, -32, 23, -49]):
        parts["g" + str(i)] = tr([4.98, 0, z], [0, pi, 0])
    parts["guest"] = tr([2.73, 0, -27 + 7.13 * u], [0, pi, 0])
    if not rev:
        parts["hero"] = tr(
            [0.32 * s(u, 0, 2.1), 0, -d], (-0.008 * damp(u), -0.032 * sin(u), 0)
        )
        for k, z in [("wheel", 1.577), ("front", -1.518)]:
            parts[k] = parts["hero"] @ tr([0, 0.342, z], [-d / 0.347, 0, 0])
    # shot and reverse shot share the same street
    eye = (
        [-1.48 + 0.39 * s(u, 0, 2), 1.31 + 0.35 * s(u, 0, 3), 6.43 - u * 0.94]
        if not rev
        else [0.39, 1.26, -d + 1.48]
    )
    at = [-0.06, 1.31, -0.7 - d * 0.41] if not rev else [-1.12, 1.14, -7.0]
    return parts, eye, at, (60 if not rev else 18.5)


def get(e, t):
    parts, eye, at, f = setup(t)
    l = [-1.24, 4.86, -1]
    args = [f, l, [6.68, 3.89, 2.27], [0.28, 0.39, 0.62], [0.33, 0.37, 0.53]]
    kw = dict(air=[0.071, 0.122, 0.177], haze=0.032, focus=[0, 0.4, -1], cone=115)
    mirror = tr(scale=[1, -1, 1])
    low = e.draw({k: mirror @ v for k, v in parts.items()}, eye, at, *args, **kw)
    main = e.draw({**parts, "street": tr()}, eye, at, *args, **kw)
    h, w = main.shape[:2]
    y = int(e.project([0, 0, -102 if t < 23.26 else 115])[1])
    y = max(0, min(h - 1, y))
    a = main[y:]
    b = low[y:]
    Y, X = np.indices(a.shape[:2], dtype="f")
    noise = cv2.resize(
        np.random.default_rng(304).standard_normal((h // 2, 33)).astype("f"),
        (w, len(a)),
    )
    g = cv2.remap(
        b,
        X + noise * 2,
        Y + noise * 8,
        cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_REPLICATE,
    )
    g = cv2.blur(g, (5, 15))
    mask = e.road[y:] * np.clip((Y - 1) / 54.0, 0, 1)
    a[:] = cv2.add(a, (g * (0.76 * mask[:, :, None])).astype("uint8"))
    return main
