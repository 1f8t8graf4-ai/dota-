"""Measure the car's margins using the convex hull, for every camera sample."""

import numpy as np
from scipy.spatial import ConvexHull
from motor import cam, cache, orbit
from quay import street


class Stop(Exception):
    pass


class Probe:
    def __init__(self, width, height):
        self.w, self.h = width, height
        self.set = True

    def look(self, e, l, fov):
        self.eye, self.proj = cam(e, np.array(l), fov, self.w, self.h)
        raise Stop


def check():
    mesh = np.load(cache / "coupe.npz")["mesh"]
    body = mesh[mesh[:, 7] == 0, :3]
    # Enclose each rotating wheel in a circumscribed cylinder.
    t = np.arange(48) * np.pi / 24
    hoops = [
        np.array(
            [
                j * 1.49 + 0.376 * np.cos(t),
                np.full(48, s * y),
                0.372 + 0.376 * np.sin(t),
            ]
        ).T
        for j in [-1, 1]
        for s in [-1, 1]
        for y in [0.67, 0.966]
    ]
    pts = np.vstack([body] + hoops)
    pts = pts[ConvexHull(pts).vertices]
    points = np.column_stack([pts, np.ones(len(pts))])
    for name, n, w, h, shot in [
        ("Studio", 270, 1280, 720, orbit),
        ("Moscow", 240, 1080, 1920, street),
    ]:
        probe = Probe(w, h)
        margins = []
        for i in range(n):
            try:
                shot(probe, i / n)
            except Stop:
                pass
            v = points @ probe.proj.T
            assert np.min(v[:, 3]) > 1
            q = (v[:, :2] / v[:, 3:]) * [0.5, -0.5] + 0.5
            margins.append(np.r_[q.min(axis=0) * [w, h], (1 - q.max(axis=0)) * [w, h]])
        print(
            name,
            "minimum left, top, right, bottom in pixels",
            np.floor(np.min(margins, axis=0)).astype(int),
        )
        assert np.min(margins) > 0


if __name__ == "__main__":
    check()
