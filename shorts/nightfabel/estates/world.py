"""One set of models, dimensions in model space. Z up, Y toward the far shore."""

import math, random, os
from math import sin, cos, pi, radians
import numpy as np

V = np.array
fps = 30
frames = 210
root = os.environ.get("CACHE", "/tmp/lake")
W = int(os.environ.get("WIDTH", "720"))
H = W * 16 // 9


def smooth(x, l=0, r=1):
    a = min(1, max(0, (x - l) / (r - l)))
    return a * a * (3 - 2 * a)


def camera(t):
    # target, radius, elevation, bearing and focal length in widths
    keys = V(
        [
            [0, -19.35, -6.02, 0, 6.35, 47, -11, 1.26],
            [0.86, -18.54, -6.04, 0, 6.0, 50, -7, 1.28],
            [1.12, -17.38, -5.7, 0, 8.05, 56, -4, 1.25],
            [1.60, -7, -2.5, 0, 24, 70, 6, 1.12],
            [2.11, -0.15, -1.7, 0, 25.5, 68, 9, 1.12],
            [2.82, 0.15, -1.4, 0.28, 26.1, 60, 4, 1.08],
            [3.84, 0, 0.2, 0.6, 28.1, 53, -3, 1.04],
            [4.38, 0, 0.7, 0.62, 27.7, 51, -5, 1.04],
            [4.95, -1.35, -0.65, 0.3, 18.9, 39, -10, 1.0],
            [5.45, -1.85, 0.48, 0.65, 12.5, 23, -14, 0.92],
            [5.95, -0.2, 4.0, 1.06, 9.3, 12, -16, 0.94],
            [6.49, 0.12, 10.45, 1.2, 8.65, 8, -19, 1.1],
            [7, 0, 11.42, 1.24, 8.75, 7, -26, 1.22],
        ]
    )
    i = np.searchsorted(keys[:, 0], t, side="right") - 1
    i = min(i, len(keys) - 2)
    lo, hi = keys[i], keys[i + 1]
    d = hi[0] - lo[0]
    a = (t - lo[0]) / d
    u, v = keys[max(i - 1, 0)], keys[min(i + 2, len(keys) - 1)]
    s1 = (hi - u) / (hi[0] - u[0]) * d
    s2 = (v - lo) / (v[0] - lo[0]) * d
    p = lo + (hi - lo) * a * a * (3 - 2 * a) + a * (1 - a) * ((1 - a) * s1 - a * s2)
    e, b = map(radians, p[5:7])
    f = V([-sin(b) * cos(e), cos(b) * cos(e), -sin(e)])
    x = V([cos(b), sin(b), 0])
    y = np.cross(x, f)
    return p[1:4] - p[4] * f, V([x, y, f]), p[7]


def project(cam, q, w=W):
    eye, rot, fl = cam
    a = (V(q) - eye) @ rot.T
    z = a[..., 2:3]
    return a[..., :2] * [w * fl, -w * fl] / np.maximum(0.001, z) + [
        w * 0.5,
        w * 8 / 9,
    ], z


def rgb(c):
    return tuple(bytes.fromhex(c)) if isinstance(c, str) else c


def tint(c, f):
    return tuple(min(255, round(e * f)) for e in rgb(c))


def group(x, y, z, phi, start, span, kind="up"):
    global obj
    obj = [(x, y, z, phi, start, span, kind), [], [], []]
    models.append(obj)


def trans(info, t):
    x, y, z, phi, start, span, kind = info
    p = smooth(t, start, start + span)
    s = p
    if kind == "tree":
        p = 1 - (1 - p) ** 2
        s = 0.25 + 0.75 * p
    else:
        s = 1
    if kind == "roof":
        z *= smooth(t, start - 0.26, start + 0.18)
    return x, y, z, phi, s, max(0.0001, p)


def face(c, *points):
    _, v, f, cs = obj
    f.append(tuple(range(len(v), len(v) + len(points))))
    v.extend(points)
    cs.append(rgb(c))


def box(c, x, y, z, w, d, h):
    a, b = x - w / 2, x + w / 2
    l, r = y - d / 2, y + d / 2
    P = [(a, l, z), (b, l, z), (b, r, z), (a, r, z)]
    Q = [(i, j, z + h) for i, j, _ in P]
    for i in range(4):
        face(c, P[i - 1], P[i], Q[i], Q[i - 1])
    face(c, *Q)
    face(c, *P[::-1])


def cone(c, x, y, z, r, h, n=7, r2=0.001, lean=0):
    a = [(cos(i * 2 * pi / n + 0.45), sin(i * 2 * pi / n + 0.45)) for i in range(n)]
    p = [(x + r * i, y + r * j, z) for i, j in a]
    q = [(x + r2 * i + lean, y + r2 * j, z + h) for i, j in a]
    for i in range(n):
        face(c, p[i - 1], p[i], q[i], q[i - 1])
    if r2 > 0.01:
        face(c, *q)


def pine(x, y, height, when, seed):
    h = height
    group(x, y, 0, seed * 1.35, when, 0.53, "tree")
    cone("5a4534", 0, 0, 0, 0.04, h * 0.65, 5, 0.026)
    for i, c in enumerate(
        [
            ["18443b", "24604d", "387458"],
            ["1f3940", "2f5653", "477260"],
            ["344935", "47603f", "768345"],
        ][seed % 3]
    ):
        cone(
            c,
            0,
            0,
            h * (0.12 + 0.19 * i),
            h * (0.207 - i * 0.033),
            h * (0.48 + i * 0.01),
            7,
            0.005,
            0.033 * (-1) ** i,
        )


def roof(c, x, y, z, w, d, h):
    a, b = x - w / 2, x + w / 2
    l, r = y - d / 2, y + d / 2
    p = (a, l, z)
    q = (b, l, z)
    u = (b, r, z)
    v = (a, r, z)
    m = (a + d * 0.33, y, z + h)
    n = (b - d * 0.33, y, z + h)
    face(c, p, q, n, m)
    face(c, u, v, m, n)
    face(tint(c, 0.87), q, u, n)
    face(c, v, p, m)
    box(tint(c, 1.14), x, y, z + h - 0.02, w - d * 0.66 + 0.08, 0.075, 0.05)
    box("4a3931", x, y, z - 0.089, w, d, 0.09)
    box("f0d7b0", x, y, z - 0.096, w - 0.045, d - 0.045, 0.026)
    # standing seams
    for i in range(-5, 6):
        X = x + i * w * 0.083
        dx = 0.013
        f = min(1, (w * 0.5 - abs(X - x)) / (d * 0.33))
        for sign in (-1, 1):
            Y = y + sign * d / 2
            Y2 = Y - sign * d * 0.5 * f
            Z = z + h * f
            face(
                tint(c, 0.8),
                (X, Y, z + 0.008),
                (X + dx, Y, z + 0.008),
                (X + dx, Y2, Z + 0.008),
                (X, Y2, Z + 0.008),
            )


def pane(x, y, z, w, h, lit):
    box("4b3b34", x, y, z, w, 0.049, h)
    col = ["37535d", "769099", "edac56", "ffdb8d"][lit]
    box(col, x, y - 0.029, z + 0.039, w - 0.073, 0.02, h - 0.076)
    box("352e2a", x, y - 0.047, z, 0.033, 0.036, h)
    box("54463c", x, y - 0.042, z + h * 0.77, w, 0.026, 0.027)
    box("f3e7d4", x, y - 0.034, z - 0.02, w + 0.07, 0.11, 0.041)
    face(
        "ffeeae" if lit > 1 else "a2b9ba",
        (x - w * 0.44, y - 0.041, z + 0.1),
        (x - 0.024, y - 0.041, z + h * 0.59),
        (x - 0.024, y - 0.041, z + h * 0.77),
        (x - w * 0.44, y - 0.041, z + h * 0.32),
    )


def villa(i, x, y, phi, t):
    special = i == 7
    w = 4.5 if special else 3.8
    walls = ["ebdebf", "dcc3a4", "ebdbbf", "f0dfc4", "e7ded2", "f6e8cd", "ffe9c9"][
        i - 1
    ]
    tiles = ["465968", "92442f", "37495a", "37504d", "a04732", "56483e", "b34528"][
        i - 1
    ]
    group(x, y, 0, phi, t, 0.48)
    box("9a8b72", 0, 0, 0, w + 0.57, 2.95, 0.11)
    box("d6c6a9", 0, -0.17, 0.11, w + 0.38, 3.01, 0.09)
    box(walls, 0, 0, 0.2, w, 2.25, 1.58)
    if os.environ.get("DAYLIGHT") == "1":
        # Cool recess under the eaves and a band of reflected sky on each pane.
        box("9aa9bc", 0, -1.126, 1.56, w, 0.002, 0.14)
        box("9aa9bc", 0, -1.126, 0.872, w, 0.002, 0.068)
        for floor in range(2):
            for j in range(5):
                mid = (j - 2) * w * 0.19
                box(
                    "6a8391",
                    mid,
                    -1.177,
                    0.275 + 0.774 * floor + 0.491,
                    w * 0.155 - 0.075,
                    0.002,
                    0.085,
                )
    box("bb9371", 0, 0, 0.2, w + 0.03, 2.27, 0.079)
    box("e7d1ad", 0, 0, 0.94, w + 0.14, 2.36, 0.097)
    for sign in [-1, 1]:
        for floor in range(2):
            for j in [-1, 0, 1]:
                box(
                    "655547",
                    sign * (w / 2 + 0.011),
                    j * 0.69,
                    0.34 + floor * 0.77,
                    0.05,
                    0.47,
                    0.53,
                )
                box(
                    ["55737d", "c69455", "facf77"][(j + i + floor) % 3],
                    sign * (w / 2 + 0.038),
                    j * 0.69,
                    0.38 + floor * 0.77,
                    0.018,
                    0.39,
                    0.45,
                )
                box(
                    "4d3e31",
                    sign * (w / 2 + 0.05),
                    j * 0.69,
                    0.38 + floor * 0.77,
                    0.022,
                    0.021,
                    0.45,
                )
        for floor in range(2):
            for j in range(5) if sign == 1 else []:
                pane(
                    (j - 2) * w * 0.19,
                    -1.136,
                    0.275 + 0.774 * floor,
                    w * 0.155,
                    0.615,
                    (i + floor + j) % 4,
                )
    # second gable wing, recessed woodwork, deck
    dx = w * (0.227 if i % 2 else -0.227)
    box("91603f", dx, -1.31, 0.2, 1.17, 0.55, 1.85)
    for j in range(11):
        box("603d2e", dx + (j - 5) * 0.11, -1.591, 0.22, 0.022, 0.033, 1.79)
    pane(dx, -1.612, 0.23, 0.87, 0.71, 2)
    pane(dx, -1.612, 1.14, 0.86, 0.72, 3)
    box("624332", dx, -1.58, 1.028, 1.42, 0.96, 0.08)
    for j in range(11):
        box("362e2f", dx + (j - 5) * 0.134, -2.042, 1.093, 0.022, 0.032, 0.285)
    box("49382d", dx, -2.04, 1.366, 1.414, 0.043, 0.039)
    for j in [-1, 1]:
        box("d5c7ae", dx + j * 0.63, -1.92, 0.17, 0.073, 0.08, 0.87)
    for k in range(3):
        box(
            "e4d6be",
            0,
            -1.94 + 0.093 * k,
            0.01 + k * 0.064,
            1.16,
            0.47 - 0.089 * k,
            0.064,
        )
    group(x, y, 1.8, phi, t + 0.264, 0.34, "roof")
    roof(tiles, 0, 0, 0, w + 0.51, 2.77, 0.82 if special else 0.69)
    roof(tiles, dx, -1.45, 0.286, 1.64, 1.33, 0.345)
    box("c8aa89", -dx, 0.18, 0.27, 0.39, 0.41, 0.69)
    box("443637", -dx, 0.18, 0.95, 0.45, 0.46, 0.086)
    if special:
        for xx in [-0.49, 0.53]:
            box("f1dabc", xx, -0.72, 0.27, 0.51, 0.51, 0.39)
            pane(xx, -0.98, 0.31, 0.397, 0.287, 2)
            roof(tiles, xx, -0.72, 0.68, 0.67, 0.67, 0.18)


def quay(x, y, a, t):
    group(x, y, 0, a, t, 0.45)
    for j in range(-6, 15):
        box(
            ["ba825a", "d49f6b", "ce9367"][j % 3],
            0,
            -j * 0.13,
            0.047,
            0.68,
            0.122,
            0.058,
        )
    for side in (-1, 1):
        for j in range(3):
            cone("73513f", 0.34 * side, -0.89 * j, 0, 0.041, 0.199, 6, 0.041)


def grove(x, y, height, when, seed):
    # Broken rings and clustered leaves keep the edge irregular during the dive.
    r = random.Random(int(x * 707 + y * 29))
    group(x, y, 0, seed * 1.35, when, 0.53, "tree")
    h = height
    cone("59402f", 0, 0, 0, 0.048, h * 0.76, 6, 0.021)
    if seed % 4 == 0:
        for i in range(5):
            phi = i * 2.4
            xx = h * 0.127 * cos(phi)
            yy = h * 0.127 * sin(phi)
            z = h * (0.25 + 0.072 * i)
            c = ["375448", "4c6750", "456b56", "6c814c", "87914d"][i]
            cone(c, xx, yy, z, h * 0.095, h * 0.184, 7, h * 0.17)
            cone(c, xx, yy, z + 0.184 * h, h * 0.17, h * 0.21, 7, 0.011, 0.04)
        return
    for j in range(5):
        a = h * (0.135 + j * 0.139)
        rad = h * (0.225 - j * 0.027)
        az = j * 1.83
        pts = []
        for k in range(12):
            b = az + k * pi / 6
            rr = rad * r.uniform(0.76, 1.15)
            pts.append((rr * cos(b), rr * sin(b), a + h * r.uniform(-0.041, 0.07)))
        for k in range(12):
            c = ["193d37", "204b40", "315c49", "4b7151", "73844e"][j]
            face(
                tint(c, r.uniform(0.81, 1.08)),
                pts[k - 1],
                pts[k],
                (0.019 * j, -0.015 * j, a + 0.35 * h),
            )


def build(landscaping=False):
    tree = grove if landscaping else pine
    global models
    models = []
    rnd = random.Random(606)
    for i, (x, y) in enumerate(plots, 1):
        t = times[i - 1]
        side = np.sign(x)
        a = -side * 1.12
        villa(i, x, y, a, t)
        if side:
            quay(side * 3.27, y - 0.86, a, t + 0.36)
            group(x, y, 0, 0, t + 0.21, 0.38)
            for s in (-1, 1):
                box("445840", 0.35 * side, s * 3.08, 0.04, 5.63, 0.24, 0.25)
                for k in range(8):
                    box(
                        "c3b492",
                        (k * 0.81 - 2.44) * side,
                        s * 3.08,
                        0,
                        0.095,
                        0.266,
                        0.36,
                    )
            for k in range(11):
                xx = x + side * (
                    rnd.uniform(-2.28, 2.45) if k < 6 else 2.26 + rnd.random() * 0.56
                )
                yy = y + (
                    (k % 2 * 2 - 1) * rnd.uniform(2.42, 2.89)
                    if k < 6
                    else rnd.uniform(-2.16, 2.16)
                )
                tree(xx, yy, rnd.uniform(1, 2.57), t + 0.075 + k * 0.031, k + i)
        else:
            quay(0, 8.92, 0, t + 0.41)
            group(0, 0, 0, 0, t + 0.1, 0.44)
            for k in range(15):
                box("b99772", 0, 8.91 + k * 0.066, 0.01, 1.09, 0.064, 0.035)
            for s in [-1, 1]:
                for k in range(18):
                    tree(
                        s * rnd.uniform(2.92, 7.8),
                        rnd.uniform(9.27, 13.2),
                        rnd.uniform(1.33, 3.27),
                        t + 0.07 + k * 0.019,
                        i + k,
                    )
    # Launch moored to the jetty
    group(1.05, 7.61, 0.011, -0.21, 3.54, 0.48, "tree")
    p = [
        (-0.29, -0.5),
        (-0.21, -0.74),
        (0, -0.96),
        (0.21, -0.74),
        (0.29, -0.5),
        (0.29, 0.64),
        (-0.29, 0.64),
    ]
    for j in range(len(p)):
        u, v = p[j - 1]
        a, b = p[j]
        face(
            "fff3da",
            (u * 0.72, v * 0.9, 0),
            (a * 0.72, b * 0.9, 0),
            (a, b, 0.23),
            (u, v, 0.23),
        )
        face(
            "a75536",
            (u, v, 0.23),
            (a, b, 0.23),
            (0.86 * a, 0.86 * b, 0.23),
            (0.86 * u, 0.86 * v, 0.23),
        )
    face("694936", *((x * 0.86, y * 0.86, 0.199) for x, y in p))
    box("f0d7b3", 0, 0.32, 0.2, 0.44, 0.28, 0.13)
    box("172c36", 0, 0.67, 0.08, 0.23, 0.18, 0.28)
    face(
        "7fa1ac",
        (-0.25, -0.31, 0.23),
        (0.25, -0.31, 0.23),
        (0.23, -0.16, 0.42),
        (-0.23, -0.16, 0.42),
    )
    for j in [-1, 1]:
        for k in range(3):
            group(j * 2.7, 9.5 + 1.67 * k, 0, 0, 3.42 + 0.085 * k, 0.42)
            cone("3b3430", 0, 0, 0, 0.033, 0.82, 8, 0.028)
            cone("ffcd73", 0, 0, 0.82, 0.078, 0.22, 6, 0.103)
            cone("493636", 0, 0, 1.04, 0.13, 0.11)
    return models


plots = [
    (-6.34, 6.65),
    (6.34, 6.65),
    (-6.10, -0.31),
    (6.10, -0.31),
    (-6.42, -7.3),
    (6.42, -7.3),
    (0, 11.6),
]
times = [2.19, 2.33, 2.49, 2.63, 2.8, 2.95, 3.19]
