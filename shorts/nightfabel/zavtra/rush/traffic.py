"""Lightweight estate cars and delivery vans for traffic."""

import numpy as np
from math import *
from random import Random


def flow():
    # The coupe accelerates along y=-5.4. Keep a full braking gap ahead of it.
    r = Random(353)
    cars = []
    for lane, x, speed in [
        (-3, 21, 7.7),
        (-1, 13, 8.3),
        (-2, 88, 9.2),
        (1, 3, -11),
        (2, 14, -10),
        (3, 7, -9.5),
    ]:
        for i in range(17):
            color = r.choice(["152039", "585457", "18100d", "731512", "171c23", "154258"])
            if i == 0 and lane == -1:
                color = "ed8610"
            if i == 0 and lane == -3:
                color = "6a737c"
            cars.append((x, copysign(3.6 * (abs(lane) - 0.5), lane), speed, color))
            x += r.uniform(14, 23)
    return cars


def fleet(g, p):
    def make(van):
        buf = []

        def q(a, b, c, d, k):
            n = np.cross(np.subtract(b, a), np.subtract(d, a))
            n = n / max(1e-9, np.linalg.norm(n))
            buf.extend([(*t, *n, k, 0) for t in (a, b, c, a, c, d)])

        def box(x, y, z, w, d, h, k):
            a, b = x - w / 2, x + w / 2
            m, l = y - d / 2, y + d / 2
            t = z + h
            for yy in (l, m):
                q((a, yy, z), (b, yy, z), (b, yy, t), (a, yy, t), k)
            for xx in (a, b):
                q((xx, l, z), (xx, m, z), (xx, m, t), (xx, l, t), k)
            q((a, l, t), (a, m, t), (b, m, t), (b, l, t), k)

        box(0, 0, 0.24, 4.87, 1.86, 0.68, 0)
        box(0, 0, 0.23, 4.93, 1.84, 0.12, 3)
        # Raked glass with a narrower roof and continuous window trim.
        for side in (-1, 1):
            q(
                (-2.34, 0.9 * side, 0.91),
                (1.42, 0.9 * side, 0.91),
                (0.63, 0.78 * side, 1.53),
                (-2.02, 0.78 * side, 1.53),
                1,
            )
        for a, b in [(-2.34, -2.02), (1.42, 0.63)]:
            q((a, -0.9, 0.91), (a, 0.9, 0.91), (b, 0.78, 1.53), (b, -0.78, 1.53), 1)
            for side in (-1, 1):
                q(
                    (a, 0.91 * side, 0.91),
                    (a, 0.81 * side, 0.91),
                    (b, 0.69 * side, 1.54),
                    (b, 0.79 * side, 1.54),
                    0,
                )
        if van:
            box(-0.89, 0, 0.8, 3.06, 1.88, 1.53, 0)
        box(-0.695, 0, 1.52, 2.78, 1.62, 0.086, 0)
        box(-2.06, 0, 1.51, 0.28, 1.58, 0.048, 3)
        box(-2.45, 0, 0.75, 0.035, 1.77, 0.05, 2)
        box(-2.446, 0, 0.5, 0.025, 0.5, 0.11, 12)
        box(-2.467, 0, 0.34, 0.075, 1.8, 0.081, 4)
        box(2.44, 0, 0.48, 0.04, 0.84, 0.25, 10)
        box(2.47, 0, 0.35, 0.041, 1.53, 0.031, 2)
        box(2.48, 0, 0.42, 0.04, 0.49, 0.11, 12)
        if van:
            box(-2.435, 0, 1.49, 0.051, 1.62, 0.68, 1)
            box(-2.466, 0, 1.45, 0.056, 0.048, 1.58, 3)
            box(-2.466, 0, 2.18, 0.06, 0.56, 0.052, 6)
            for s in [-1, 1]:
                box(-0.92, s * 0.94, 1.5, 2.58, 0.04, 0.68, 1)
                box(-1.22, s * 0.96, 1.48, 0.065, 0.045, 0.71, 3)
        for side in (-1, 1):
            box(-2.446, 0.69 * side, 0.59, 0.03, 0.42, 0.19, 6)
            box(2.446, 0.68 * side, 0.58, 0.03, 0.44, 0.17, 5)
            for a in [-1.34, -0.21]:
                q(
                    (a, 0.91 * side, 0.91),
                    (a + 0.105, 0.91 * side, 0.91),
                    (a + 0.105, 0.79 * side, 1.54),
                    (a, 0.79 * side, 1.54),
                    3,
                )
            box(0.9, 1.01 * side, 1.0, 0.18, 0.24, 0.12, 3)
            box(0, 0.936 * side, 0.42, 4.65, 0.025, 0.058, 3)
            box(0, 0.934 * side, 0.88, 4.68, 0.019, 0.025, 2)
            box(-2.3, 0.935 * side, 0.59, 0.29, 0.017, 0.19, 7)
            for x in (-1.12, 0.09):
                box(x, 0.94 * side, 0.79, 0.19, 0.035, 0.048, 2)
            for X in [-1.52, 1.52]:
                for j in range(16):

                    def pt(j, y, r=0.354):
                        return (X + r * cos(j * pi / 8), y * side, 0.358 + r * sin(j * pi / 8))

                    q(pt(j, 0.78), pt(j + 1, 0.78), pt(j + 1, 1), pt(j, 1), 4)
                    for rad, mat, y in [(0.354, 4, 1), (0.218, 9, 1.003), (0.146, 2, 1.005)]:
                        q(pt(j, y, rad), pt(j + 1, y, rad), pt(j + 1, y, 0), pt(j, y, 0), mat)
        return g.vertex_array(
            p, [(g.buffer(np.array(buf, "f")), "3f 3f 1f 1f", "pos", "nor", "material", "axle")]
        )

    return [make(False), make(True)]
