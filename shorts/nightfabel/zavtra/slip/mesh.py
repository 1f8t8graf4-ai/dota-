"""Tessellate the project's Noir solid model in memory, without Blender."""

import numpy as np
from pathlib import Path
import math, os
from math import sin, cos, pi, sqrt, exp

root = Path(__file__).resolve().parents[1]


def coupe():
    model = (root / "noir/coach.py").read_text("utf8")
    parts = []

    def surface(name, verts, faces, mat, smooth=True, bev=0):
        p = np.asarray(verts, dtype="f")
        idx = np.array([(f[0], f[j], f[j + 1]) for f in faces for j in range(1, len(f) - 1)])
        tris = p[idx]
        normals = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
        if smooth:
            n = np.zeros_like(p)
            for k in range(3):
                np.add.at(n, idx[:, k], normals)
            n = n[idx]
        else:
            n = np.repeat(normals[:, None], 3, 1)
        n /= np.maximum(1e-10, np.linalg.norm(n, axis=-1, keepdims=True))
        parts.append(
            np.column_stack(
                (
                    tris.reshape(-1, 3),
                    n.reshape(-1, 3),
                    np.tile([mat, scope["rot"]], (len(idx) * 3, 1)),
                )
            ).astype("f")
        )

    scope = dict(globals(), surface=surface, rot=0)
    # Only procedural body and wheel constructors. Skip Blender scene setup/export.
    exec(
        model[model.index("(\n    PAINT,") : model.index("mats = []")]
        + model[model.index("def grid(") : model.index("# Export evaluated")],
        scope,
    )
    return np.concatenate(parts)


if __name__ == "__main__":
    m = coupe()
    print(m.shape, m[:, :3].min(0), m[:, :3].max(0))
    np.save(Path(os.environ["DUET"]) / "slip-car.npy", m)
