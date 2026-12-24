"""Lightweight estate cars and delivery vans for traffic."""

import numpy as np
from math import *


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
        box(-0.49, 0, 0.91, 3.8, 1.79, 0.65, 1)
        if van:
            box(-0.89, 0, 0.8, 3.06, 1.88, 1.53, 0)
        box(-0.54, 0, 1.56, 3.78, 1.82, 0.094, 0)
        box(-2.446, 0, 0.5, 0.025, 0.5, 0.11, 12)
        box(-2.467, 0, 0.34, 0.075, 1.8, 0.081, 4)
        if van:
            box(-2.435, 0, 1.49, 0.051, 1.62, 0.68, 1)
            box(-2.466, 0, 1.45, 0.056, 0.048, 1.58, 3)
            box(-2.466, 0, 2.18, 0.06, 0.56, 0.052, 6)
            for s in [-1, 1]:
                box(-0.92, s * 0.94, 1.5, 2.58, 0.04, 0.68, 1)
                box(-1.22, s * 0.96, 1.48, 0.065, 0.045, 0.71, 3)
            box(2.449, 0, 0.48, 0.04, 0.8, 0.24, 10)
            box(2.47, 0, 0.35, 0.041, 1.54, 0.031, 2)
        for side in (-1, 1):
            box(-2.446, 0.69 * side, 0.47, 0.03, 0.35, 0.32, 6)
            box(2.446, 0.68 * side, 0.58, 0.03, 0.44, 0.17, 5)
            for a in [-2.32, -1, -0.03, 1.31]:
                box(a, 0.89 * side, 0.91, 0.11, 0.08, 0.71, 0)
            for X in [-1.52, 1.52]:
                for j in range(16):

                    def pt(j, y, r=0.354):
                        return (X + r * cos(j * pi / 8), y * side, 0.358 + r * sin(j * pi / 8))

                    q(pt(j, 0.78), pt(j + 1, 0.78), pt(j + 1, 1), pt(j, 1), 4)
                    for rad, mat, y in [(0.354, 4, 1), (0.218, 9, 1.003)]:
                        q(pt(j, y, rad), pt(j + 1, y, rad), pt(j + 1, y, 0), pt(j, y, 0), mat)
        return g.vertex_array(
            p, [(g.buffer(np.array(buf, "f")), "3f 3f 1f 1f", "pos", "nor", "material", "axle")]
        )

    return [make(False), make(True)]
