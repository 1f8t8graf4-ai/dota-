"""Small parametric mesh builder. Right handed, +y is vertical, +z points to the viewer."""

import numpy as np
from math import sin, cos, pi

A = lambda x: np.array(x, dtype=np.float32)


def unit(x):
    return x / np.maximum(1e-10, np.linalg.norm(x, axis=-1, keepdims=True))


def pose(x=0, y=0, z=0, rx=0, ry=0, rz=0):
    m = np.eye(4, dtype="f")
    c, s = cos(rx), sin(rx)
    B = A([[1, 0, 0], [0, c, -s], [0, s, c]])
    c, s = cos(ry), sin(ry)
    B = A([[c, 0, s], [0, 1, 0], [-s, 0, c]]) @ B
    c, s = cos(rz), sin(rz)
    m[:3, :3] = A([[c, -s, 0], [s, c, 0], [0, 0, 1]]) @ B
    m[:3, 3] = x, y, z
    return m


def camera(eye, look, vfov, roll):
    f = unit(A(look) - eye)
    r = unit(np.cross(f, A([0, 1, 0])))
    u = np.cross(r, f)
    c, s = cos(roll), sin(roll)
    view = pose()
    view[:3, :3] = A([r * c + u * s, u * c - r * s, -f])
    view[:3, 3] = -view[:3, :3] @ eye
    n = 0.015
    far = 300
    l = 1 / np.tan(np.radians(vfov * 0.5))
    return (
        A(
            [
                [l * 16 / 9, 0, 0, 0],
                [0, l, 0, 0],
                [0, 0, -(far + n) / (far - n), -2 * far * n / (far - n)],
                [0, 0, -1, 0],
            ]
        )
        @ view
    )


class Mesh:
    def __init__(self):
        self.items = []
        self.loc = pose()

    def add(self, p, n, uv, col, mat=0):
        rgb = (
            np.array(list(bytes.fromhex(col)), "f") / 255
            if isinstance(col, str)
            else A(col)
        )
        out = np.empty((len(p), 12), "f")
        out[:, :3] = p @ self.loc[:3, :3].T + self.loc[:3, 3]
        out[:, 3:6] = n @ self.loc[:3, :3].T
        out[:, 6:8] = uv
        out[:, 8:11] = rgb
        out[:, 11] = mat
        self.items.append(out)

    def grid(self, p, col, mat=0, n=None):
        p = A(p)
        if n is None:
            v, u = np.gradient(p, axis=(0, 1))
            n = unit(np.cross(u, v))
        h, w = p.shape[:2]
        ids = np.arange(w * h).reshape(h, w)[:-1, :-1].ravel()
        inds = (ids[:, None] + [0, 1, w, w, 1, w + 1]).ravel()
        uv = np.stack(np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h)), -1)
        self.add(
            p.reshape(-1, 3)[inds],
            A(n).reshape(-1, 3)[inds],
            uv.reshape(-1, 2)[inds],
            col,
            mat,
        )

    def plane(self, center, dx, dy, col, mat=0):
        c = A(center)
        u = A(dx) / 2
        v = A(dy) / 2
        self.grid([[c - u - v, c + u - v], [c - u + v, c + u + v]], col, mat)

    def box(self, c, d, col, mat=0, bevel=0):
        h = A(d) / 2
        if not bevel:
            for i in [0, 1, 2]:
                b = np.diag(h)
                for s in [-1, 1]:
                    self.plane(
                        A(c) + b[i] * s, 2 * b[i - 2] * s, 2 * b[i - 1], col, mat
                    )
            return
        r = min(bevel, min(h) * 0.99)
        for i in range(3):
            j, k = i - 2, i - 1

            def coords(l):
                return np.array([-l, -l + 0.5 * r, -l + r, l - r, l - 0.5 * r, l])

            for s in [-1, 1]:
                p = np.zeros((6, 6, 3), "f")
                p[:, :, i] = h[i] * s
                p[:, :, j], p[:, :, k] = np.meshgrid(coords(h[j]) * s, coords(h[k]))
                inset = np.clip(p, -h + r, h - r)
                n = unit(p - inset)
                self.grid(A(c) + inset + r * n, col, mat, n)

    def turn(self, center, profile, col, mat=0, count=48, ratio=1):
        radius, heights = A(profile).T
        ang = np.linspace(0, -2 * pi, count + 1)[None, :]
        p = np.stack(
            [
                radius[:, None] * np.cos(ang),
                heights[:, None] + ang * 0,
                radius[:, None] * np.sin(ang) * ratio,
            ],
            axis=-1,
        )
        self.grid(p + A(center), col, mat)

    def pipe(self, pts, r, col, mat=0, count=10):
        p = A(pts)
        along = unit(np.gradient(p, axis=0))
        v = np.eye(3)[np.argmin(np.max(np.abs(along), axis=0))]
        right = unit(np.cross(along, v))
        up = np.cross(right, along)
        theta = np.linspace(0, 2 * pi, count + 1)[None, :, None]
        normals = right[:, None, :] * np.cos(theta) + up[:, None, :] * np.sin(theta)
        self.grid(p[:, None, :] + normals * r, col, mat, normals)
