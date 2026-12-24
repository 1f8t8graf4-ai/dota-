"""Articulated finger chains, tapered flesh and palm volumes, surfaced together in 3D."""

import numpy as np
from pathlib import Path
from math import sin, cos, pi, radians
import ctypes as ct, subprocess, tempfile
from functools import lru_cache


def axis(i, angle):
    a = radians(angle)
    m = np.eye(3)
    u, v = (i + 1) % 3, (i + 2) % 3
    m[u, u] = m[v, v] = cos(a)
    m[v, u] = sin(a)
    m[u, v] = -sin(a)
    return m


def unit(u):
    return u / max(np.linalg.norm(u), 1e-6)


def transform(P, M):
    return np.array(P) @ M.T


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory() as tmp:
        so = tmp + "/f.so"
        subprocess.run(
            [
                "g++",
                "-std=c++17",
                "-O3",
                "-ffast-math",
                "-fPIC",
                "-shared",
                str(Path(__file__).with_name("surface.cpp")),
                "-o",
                so,
            ],
            check=True,
        )
        fn = ct.CDLL(so).skin
        fn.argtypes = [
            ct.c_void_p,
            ct.c_int,
            ct.c_float,
            ct.c_void_p,
            ct.c_void_p,
            ct.c_int,
            ct.POINTER(ct.c_int),
        ]
        return fn


def mesh(points, normals, faces, mat):
    return (
        np.column_stack((points, normals, np.full(len(points), mat))).astype("f"),
        np.array(faces, "i").reshape(-1, 3),
    )


def merged(parts):
    points = []
    tri = []
    i = 0
    for a, b in parts:
        points.append(a)
        tri.append(b + i)
        i += len(a)
    return np.concatenate(points), np.concatenate(tri)


def sphere(center, axes, mat):
    ph, th = np.mgrid[-pi / 2 : pi / 2 : 14j, 0 : 2 * pi : 25j]
    q = (
        np.array([np.cos(ph) * np.cos(th), np.cos(ph) * np.sin(th), np.sin(ph)])
        .reshape(3, -1)
        .T
    )
    v = q @ axes + center
    n = q @ np.linalg.inv(axes).T
    n /= np.linalg.norm(n, axis=1, keepdims=True)
    s = np.arange(len(v)).reshape(ph.shape)[:-1, :-1].ravel()
    return mesh(v, n, (s[:, None] + [0, 1, 25, 25, 1, 26]), mat)


class Pose:
    def __init__(self):
        self.parts = []
        self.detail = []
        self.joints = {}

    def bone(self, a, b, r1, r2, s=2.2):
        self.parts.append([0, s, *a, *b, r1, r2, *([0] * 10)])

    def pad(self, p, r, rot=np.eye(3), s=4):
        self.parts.append(
            [1, s, *p, *p, max(r), 0, *(rot.T / np.array(r)[:, None]).flatten(), 0]
        )

    def chain(self, key, points, r, nail, flex=0, hinge=0, axis_id=2):
        # Forward kinematics around MCP, PIP and DIP pivots. Constant bone lengths.
        q = np.array(points, float)
        for j, deg in enumerate((flex, hinge, hinge * 0.48)):
            if j >= len(q) - 1:
                break
            q[j + 1 :] = transform(q[j + 1 :] - q[j], axis(axis_id, deg)) + q[j]
        self.joints[key] = q
        for i, (a, b) in enumerate(zip(q, q[1:])):
            self.bone(a, b, r[i], r[i + 1], 2.65 if i == 0 else 1.18)
        # Plate sits along the dorsal face of the distal phalanx.
        t = unit(q[-1] - q[-2])
        lat = unit(np.cross(t, nail))
        normal = unit(np.cross(lat, t))
        rad = r[-1]
        pos = q[-1] - t * 2.35 + normal * (rad - 0.54)
        self.detail.append(
            sphere(pos, np.array([lat * rad * 0.72, t * rad * 0.99, normal * 0.92]), 1)
        )

    def surface(self, step=0.86):
        src = np.array(self.parts, "f")
        v = np.empty((165000, 6), "f")
        ind = np.empty((480000, 3), "i")
        nt = ct.c_int()
        size = kernel()(
            src.ctypes.data,
            len(src),
            step,
            v.ctypes.data,
            ind.ctypes.data,
            len(v),
            ct.byref(nt),
        )
        assert 0 < size < len(v)
        return merged(
            [mesh(v[:size, :3], v[:size, 3:], ind[: nt.value], 0), *self.detail]
        )


def handset():
    # Round-corner profile, narrow bevels and metal side rail. Screen faces the actor.
    pts = []
    normals = []
    ind = []
    layers = []
    for depth, w, h, r, mat in [
        (-4, 23.1, 54.1, 5, 4),
        (-3.1, 24, 55, 6, 3),
        (-2.2, 24.4, 55.4, 6.4, 3),
        (2.6, 24.4, 55.4, 6.4, 3),
        (3.4, 24, 55, 6, 3),
        (4, 23.2, 54.2, 5.2, 2),
    ]:
        ring = []
        for j, (sx, sy) in enumerate([(1, 1), (-1, 1), (-1, -1), (1, -1)]):
            for t in np.linspace(j * pi / 2, (j + 1) * pi / 2, 10):
                ring.append(
                    [sx * (w - r) + r * cos(t), sy * (h - r) + r * sin(t) + 18, depth]
                )
        if layers:
            for j in range(len(ring)):
                k = (j + 1) % len(ring)
                a, b, c, d = layers[-1][j], layers[-1][k], ring[k], ring[j]
                n = unit(np.cross(np.subtract(b, a), np.subtract(d, a)))
                i = len(pts)
                pts.extend((a, b, c, d))
                normals.extend([n] * 4)
                ind.extend([[i, i + 1, i + 2], [i, i + 2, i + 3]])
        layers.append(ring)
    pieces = [mesh(pts, normals, ind, 3)]
    for l, z in [(0, -1), (-1, 1)]:
        pieces.append(
            mesh(layers[l], [[0, 0, z]] * 40, [(0, i, i + 1) for i in range(1, 39)], 2)
        )
    for x, y, z, r, mat in [
        (14, -28, 4, 4.2, 3),
        (14, -28, 4.35, 3.55, 4),
        (13, -29, 4.87, 1, 5),
        (5, -28, 4, 1.8, 6),
    ]:
        pieces.append(sphere([x, y, z], np.diag([r, r, 0.52]), mat))
    return merged(pieces)


def grip(s, cradle=False):
    p = Pose()
    # Wrist and carpal arch, viewed from the back of the left hand.
    p.bone([37, 121, 13], [25, 83, 17], 16, 14, 5)
    p.pad([21, 72, 18.6], [20, 33, 12], axis(2, -17) @ axis(1, 9), 6)
    p.pad([35.6, 55, 10.6], [11.3, 25, 14.4], axis(2, 12) @ axis(0, 13), 5)
    # Opposition of the thumb behind the phone.
    p.chain(
        "thumb",
        [[35, 62, 7], [37, 39, -6], [29, 23, -12], [14, 14, -9.69]],
        (9, 8, 6.9, 5.7),
        [1, -0.2, -0.8],
    )
    fingers = [
        (
            "index",
            [[33, 41, 17], [18, 18, 14], [-1, 10, 10.4], [-14, 7, 8.94]],
            (6.7, 6.2, 5.35, 4.9),
            [0.3, -0.05, 1],
            (5, -3),
        ),
        (
            "middle",
            [[21, 47, 21], [4, 28, 14], [-12, 22, 10.2], [-23, 20, 9.1]],
            (7.1, 6.35, 5.6, 5.1),
            [0.05, -0.2, 1],
            (-1.5, 2),
        ),
        (
            "ring",
            [[11, 54, 21], [-9, 41, 13], [-29.25, 35, 9.6], [-29.2, 34, -1]],
            (6.45, 5.9, 5.16, 4.65),
            [-0.88, 0, 0.7],
            (0, 0),
        ),
        (
            "little",
            [[3, 62, 15], [-12, 54, 11], [-28.65, 50, 8.8], [-28.6, 49, -0.8]],
            (5.43, 5.0, 4.38, 4.06),
            [-0.75, 0, 0.75],
            (0, 0),
        ),
    ]
    if cradle:
        p.pad([12, 64, 18], [17, 17, 9], axis(2, -23), 5)
        # Keep the index free. Middle and ring fingers sit close together.
        # The little finger cradles the bottom, so the wrist takes the weight.
        fingers = [
            (
                "index",
                [[35, 40, 17], [15, 27, 15], [0, 26, 10.4], [-14, 27, 8.94]],
                (6.7, 6.2, 5.35, 4.9),
                [0.28, -0.05, 1],
                (4, -2),
            ),
            (
                "middle",
                [[25, 52, 21], [4, 41, 16], [-11, 40, 11], [-24, 41, 9.06]],
                (7.1, 6.35, 5.6, 5.1),
                [0.05, -0.2, 1],
                (0, 0),
            ),
            (
                "ring",
                [[18, 63, 21], [1, 54, 15], [-11, 54, 10.8], [-19, 57, 8.65]],
                (6.45, 5.9, 5.16, 4.65),
                [-0.25, 0, 1],
                (0, 0),
            ),
            (
                "little",
                [[11, 72, 16], [1, 73, 11], [-5, 78.8, 4], [-8, 77.5, -4]],
                (5.43, 5.0, 4.38, 4.06),
                [-0.1, 1, 0.28],
                (0, 0),
            ),
        ]
    if cradle == 2:
        # Hinge in depth at the rail. The distal segments lie along the back
        # of the handset, slightly staggered, with no curl in the image plane.
        fingers = [
            (
                "index",
                [[36, 34, 13], [15, 25, 12], [-3, 21.5, 9.9], [-16, 19, 9.15]],
                (6.6, 6.35, 5.55, 5.14),
                [0, 0, 1],
                (1, -0.8),
            ),
            (
                "middle",
                [[30, 45, 19], [8, 37, 12], [-11, 33, 9.95], [-24, 30, 9.3]],
                (7.2, 6.45, 5.8, 5.25),
                [0, 0, 1],
                (0, 0),
            ),
            (
                "ring",
                [[22, 56, 20], [5, 49, 12], [-10, 46, 9.8], [-22, 43.5, 9.05]],
                (6.7, 6.05, 5.45, 5.01),
                [0, 0, 1],
                (0, 0),
            ),
            (
                "little",
                [[11, 65, 17], [-1, 59, 12], [-9, 57.8, 9.2], [-15, 56.9, 8.35]],
                (5.55, 5.2, 4.7, 4.31),
                [0, 0, 1],
                (0, 0),
            ),
        ]
    for name, points, rr, tilt, bend in fingers:
        root = np.array(points[0])
        p.bone([23, 84, 17], root, 11, rr[0] + 0.18, 4.3)
        p.chain(name, points, rr, tilt, s * bend[0], s * bend[1])
    return p


def desk_hand(tap, relaxed=False):
    p = Pose()
    # y=0 is the plane of the top sheet. Fingers bend over the writing surface.
    p.bone([-19, -23, -4], [20, -21, 0], 14, 13, 4)
    p.pad([38, -20, 1], [32, 11, 23], axis(2, -3) @ axis(0, -12), 6)
    p.pad([41, -13, -12], [19, 10, 12], axis(2, 7), 5)
    p.chain(
        "thumb",
        [[38, -14, -13], [57, -11, -26], [73, -7, -24], [80, -5.7, -16]],
        (9, 7.8, 6.6, 5.68),
        [0, -0.7, -1],
    )
    for name, points, rr, nail, deg in [
        (
            "index",
            [[63, -26, -13], [86, -19, -10], [101, -10, -6], [114, -4.95, -3]],
            (7.35, 6.66, 5.46, 4.93),
            [0.35, -1, 0],
            -12,
        ),
        (
            "middle",
            [[64, -24, 0], [84, -20, 5], [95, -12, 8], [100, -5.32, 9]],
            (7.38, 6.73, 5.63, 5.3),
            [1, -0.4, 0.15],
            0,
        ),
        (
            "ring",
            [[60, -22, 13], [77, -17.5, 19], [85, -11.2, 21], [88, -5, 22]],
            (6.9, 6.2, 5.44, 4.97),
            [1, -0.25, 0.25],
            0,
        ),
        (
            "little",
            [[54, -17, 23], [66, -14, 29], [73, -9, 32], [76, -4.3, 32]],
            (5.8, 5.5, 4.63, 4.27),
            [1, -0.25, 0.35],
            0,
        ),
    ]:
        if relaxed:
            points = {
                "index": [
                    [63, -26, -13],
                    [85, -20, -9],
                    [101, -10, -6],
                    [114, -4.95, -3],
                ],
                "middle": [[64, -24, 0], [84, -20, 4], [97, -12, 7], [102, -5.32, 8]],
                "ring": [[60, -22, 13], [78, -18, 17], [91, -11, 18], [95, -5, 18.5]],
                "little": [[54, -17, 23], [67, -15, 28], [78, -10, 28], [84, -4.3, 28]],
            }[name]
            if deg:
                deg = -10
        p.bone([23, -20, 1], points[0], 11, rr[0], 4.6)
        p.chain(name, points, rr, nail, tap * deg, tap * 1.6 if deg else 0)
    return p
