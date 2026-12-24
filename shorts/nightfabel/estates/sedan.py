"""Section-built sedan. Rear axle follows a straight line and a tangent right turn."""

from canvas import *
from functools import lru_cache


def quad(c, *ps):
    for i in range(1, len(ps) - 1):
        polygons.append((ps[0], ps[i], ps[i + 1]))
        cols.append(rgb(c))
        parts.append(tag)


def car():
    global polygons, cols, parts, tag
    polygons = []
    cols = []
    parts = []
    tag = 0
    # height, half width, near & far end of each loft
    rings = [
        (0.269, 0.848, 0.106, 4.52),
        (0.302, 0.91, 0.018, 4.62),
        (0.344, 0.952, -0.014, 4.69),
        (0.46, 0.975, 0, 4.68),
        (0.62, 0.974, 0.039, 4.61),
        (0.796, 0.967, 0.052, 4.575),
        (0.845, 0.945, 0.09, 4.52),
        (0.908, 0.91, 0.19, 4.39),
        (0.938, 0.89, 0.56, 3.54),
        (0.994, 0.899, 0.704, 3.35),
        (1.028, 0.867, 0.752, 3.31),
        (1.37, 0.734, 1.435, 2.52),
        (1.415, 0.686, 1.535, 2.39),
        (1.436, 0.58, 1.61, 2.28),
    ]
    layers = [
        "0b101b",
        "424554",
        "121726",
        "222637",
        "1a2030",
        "393e4b",
        "60606a",
        "393c48",
        "232b39",
        "424956",
        "171d2d",
        "515463",
        "393746",
        "272c3e",
    ]

    def points(z, w, a, b):
        corners = [
            (-0.785 * w, a),
            (0.785 * w, a),
            (0.933 * w, a + 0.051),
            (w, a + 0.17),
            (w, b - 0.23),
            (0.896 * w, b - 0.066),
            (0.65 * w, b),
            (-0.65 * w, b),
            (-0.896 * w, b),
            (-w, b - 0.066),
            (-w, a + 0.17),
            (-0.933 * w, a + 0.051),
        ]
        return [(x, y, z) for x, y in corners]

    for j, args in enumerate(rings):
        q = points(*args)
        if j == 0:
            quad("0e121b", *q[::-1])
        else:
            for i in range(len(q)):
                c = layers[j - 1]
                if i in (4, 10):
                    c = "2c3240" if j < 9 else "151a29"
                if i in (0, 2, 3) and j in [5, 7, 9, 12]:
                    c = "706362"
                quad(c, p[i - 1], p[i], q[i], q[i - 1])
        p = q
    quad("373b48", *p)

    def back(c, x1, z1, x2, z2, y):
        quad(c, (x1, y, z1), (x2, y, z1), (x2, y, z2), (x1, y, z2))

    back("161821", -0.576, 0.439, 0.576, 0.797, 0.008)
    back("090d17", -0.316, 0.423, 0.316, 0.644, -0.012)
    back("c6c1af", -0.263, 0.466, 0.263, 0.594, -0.025)
    back("393642", 0.135, 0.466, 0.141, 0.594, -0.026)
    back("837662", -0.26, 0.61, 0.26, 0.625, -0.028)
    back("a2927a", -0.79, 0.34, 0.79, 0.353, -0.036)
    back("aaa299", -0.043, 0.716, 0.043, 0.753, -0.02)
    back("88806e", -0.76, 0.81, 0.76, 0.82, 0.039)
    back("0e111c", -0.71, 0.265, 0.71, 0.307, -0.014)
    for s in [-1, 1]:
        back("aaa7a0", s * 0.69, 0.264, s * 0.499, 0.318, -0.043)
        back("090d11", s * 0.674, 0.27, s * 0.515, 0.306, -0.055)
        back("913436", s * 0.76, 0.372, s * 0.622, 0.399, -0.026)
        tag = 1
        # Tail lights wrap around the quarter panel
        for a, b, y, u in [
            (0.348, 0.747, -0.015, -0.015),
            (0.747, 0.884, -0.015, 0.042),
            (0.884, 0.967, 0.042, 0.20),
        ]:
            for z, h, c in [
                (0.562, 0.199, "76202d"),
                (0.598, 0.033, "e44335"),
                (0.668, 0.046, "ff5837"),
                (0.71, 0.017, "ff9c6a"),
            ]:
                lift = 0.0 if c == "76202d" else 0.012 + (z - 0.598) * 0.064
                quad(
                    c,
                    (s * a, y - lift, z),
                    (s * b, u - lift, z + 0.017),
                    (s * b, u - lift, z + h + 0.017),
                    (s * a, y - lift, z + h),
                )
        tag = 0
        # pillars, window chrome and side mirror
        for y in [1.01, 2.0, 3.17]:
            b = y + (1 if y < 1.6 else -1) * (0.51 if abs(y - 2) > 0.4 else 0.012)
            quad(
                "171825",
                (s * 0.876, y, 1.019),
                (s * 0.876, y + 0.06, 1.019),
                (s * 0.746, b + 0.06, 1.382),
                (s * 0.746, b, 1.382),
            )
        for z, w, c in [(0.933, 0.902, "b5a28f"), (0.42, 0.979, "565360")]:
            quad(
                c,
                (s * w, 0.66, z),
                (s * w, 4.07, z),
                (s * w, 4.07, z + 0.017),
                (s * w, 0.66, z + 0.017),
            )
        for y in [1.18, 2.28]:
            quad(
                "bfaa91",
                (s * 0.949, y, 0.847),
                (s * 0.949, y + 0.196, 0.847),
                (s * 0.949, y + 0.196, 0.87),
                (s * 0.949, y, 0.87),
            )
        quad(
            "171b2a",
            (s * 0.86, 2.98, 0.961),
            (s * 1.126, 2.92, 1.039),
            (s * 1.105, 2.92, 1.145),
            (s * 0.898, 2.982, 1.136),
        )
        quad(
            "a0978c",
            (s * 0.919, 2.91, 1.138),
            (s * 1.105, 2.91, 1.145),
            (s * 1.09, 2.91, 1.168),
            (s * 0.911, 2.912, 1.158),
        )
        for y in [0.932, 3.72]:
            pts = np.linspace(0, 2 * pi, 25)

            def wheel(r, x, a):
                return (s * x, y + r * sin(a), 0.345 + r * cos(a))

            for a, b in zip(pts, pts[1:]):
                quad(
                    "090c13",
                    wheel(0.349, 1, a),
                    wheel(0.349, 1, b),
                    wheel(0.349, 0.763, b),
                    wheel(0.349, 0.763, a),
                )
                for r, x, c in [
                    (0.35, 1, "0d1017"),
                    (0.231, 1.008, "67616a"),
                    (0.196, 1.011, "202233"),
                    (0.085, 1.018, "91857b"),
                ]:
                    quad(c, wheel(0, x, 0), wheel(r, x, a), wheel(r, x, b))
    # Glass and metal edge
    quad(
        "263348",
        (-0.717, 0.821, 1.042),
        (0.717, 0.821, 1.042),
        (0.609, 1.418, 1.361),
        (-0.609, 1.418, 1.361),
    )
    for z in [1.075, 1.126, 1.177, 1.228, 1.279, 1.33]:
        y = 0.77 + (z - 1.04) * 1.84
        back("414353", -0.619, z, 0.619, z + 0.003, y)
    tag = 2
    back("ff543b", -0.29, 1.055, 0.29, 1.08, 0.781)
    return np.array(polygons), np.array(cols).astype("f"), np.array(parts), raster()


@lru_cache(None)
def geom():
    return car()


def pose(t):
    u = max(0, t - 0.16)
    d = 1.675 * min(2.58, u) ** 2
    turn = max(0, u - 2.58) * 8.65
    a = min(pi * 0.5, turn / 4.29)
    y = 3.69 + d + 4.29 * sin(a)
    x = -0.68 + 4.29 * (1 - cos(a)) + max(0, turn - 4.29 * pi / 2)
    return x, y, a, d + turn


def proj(points):
    x, y, z = np.moveaxis(points, -1, 0)
    return np.stack((219 + 440 * x / y, 415 + 440 * (1.60 - z) / y, y), axis=-1)


def run(t, lane=0, parked=None):
    x, y, a, d = pose(t)
    if parked is not None:
        x, y, a, d = parked
    x += lane
    r = V([[cos(a), -sin(a), 0], [sin(a), cos(a), 0], [0, 0, 1]])
    raw, c, tags, lib = geom()
    xyz = raw.copy()
    pitch = (
        0.042 * math.exp(-(((t - 0.35) / 0.19) ** 2))
        - 0.018 * math.exp(-(((t - 0.68) / 0.18) ** 2))
        + 0.007 * sin(t * 12)
    )
    xyz[:, :, 2] += np.where(
        xyz[:, :, 2] > 0.37, pitch * (xyz[:, :, 1] / 3.6 - 0.81), 0
    )
    pos = xyz @ r + [x, y, 0]
    cols = c.copy()
    lift = 1 - smooth(t, 0.11, 0.235)
    brake = max(lift, smooth(t, 2.08, 2.34) * (1 - smooth(t, 2.55, 2.71)))
    cols[tags == 1] *= 0.67 + 0.58 * brake
    cols[tags == 2] *= 0.12 + brake
    shift = pos.mean(axis=1)
    lamp = sum(
        np.exp(-(((shift[:, 1] - s) / 1.44) ** 2)) for s in [5, 9.1, 13.43, 18.42]
    )
    cols += lamp[:, None] * [47, 33, 19] * np.clip(shift[:, 2:3], 0, 1) ** 2
    # Sweeping band of reflected lights across roof and glass
    strips = []
    colors = []
    for lampY in [4.57, 8.36, 12.79, 18.09]:
        frac = (lampY - y + 0.8) / 2.79
        if not 0 < frac < 1:
            continue
        for sign in [-1, 1]:
            for delta, w, c1 in [
                (0.0, 0.079, [98, 85, 76]),
                (0.019, 0.019, [205, 168, 113]),
            ]:
                f = min(0.968, frac + delta)
                p = -0.35 + sign * (0.28 + f * 0.23)
                zz = 1.044 + f * 0.314 - pitch * 0.63
                yy = 0.785 + 0.613 * f
                q = [
                    (p, yy, zz),
                    (p + w, yy, zz),
                    (p + w + 0.044, yy + 0.052, zz + 0.032),
                    (p + 0.049, yy + 0.052, zz + 0.032),
                ]
                strips.extend([q[:3], [q[0], q[2], q[3]]])
                colors.extend([c1, c1])
    for s in [-1, 1]:
        for ax in [0.932, 3.72]:
            for i in range(6):
                b = i * pi / 3 + d / 0.35

                def spoke(r, angle):
                    return [1.02 * s, ax + r * sin(angle), 0.345 + r * cos(angle)]

                strips.append([spoke(0.03, b), spoke(0.206, b), spoke(0.206, b + 0.24)])
                colors.append([152, 140, 126])
    pos = np.concatenate([pos, V(strips) @ r + [x, y, 0]])
    cols = np.concatenate([cols, V(colors)])
    buf = np.zeros((H * 2, W * 2, 4), "uint8")
    data = (proj(pos) * [2 * W / 540, 2 * W / 540, 1]).astype("f")
    rgba = np.column_stack([cols.clip(0, 255), np.full(len(cols), 255)]).astype("uint8")
    lib.draw(
        W * 2, H * 2, len(data), data.ctypes.data, rgba.ctypes.data, buf.ctypes.data
    )
    anchors = proj(
        V(
            [
                [-0.668, 0, 0.672],
                [0.668, 0, 0.672],
                [0, -0.045, 0.529],
                [-0.918, 0.70, 0],
                [0.918, 0.70, 0],
                [0, 0, 0.0],
            ]
        )
        @ r
        + [x, y, 0]
    )
    return cv2.resize(buf, (W, H), interpolation=cv2.INTER_AREA), anchors, brake
