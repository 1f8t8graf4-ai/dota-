"""Camera and lighting for the rear seat. No raster inputs or stock footage."""

from pathlib import Path
import os, sys, cv2, math, time
import numpy as np
from scipy.ndimage import gaussian_filter
from functools import lru_cache

root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root / "duet"), str(root / "slip")]
import lens
from lens import A, Mesh, pose, unit, Stage, gl, track, cache, S
import materials, interior
import satchel, notes

lens.VERT = lens.VERT.replace("out vec3 P,N,C;", "out vec3 localPos,P,N,C;").replace(
    "vec3 p=pos;", "localPos=pos;vec3 p=pos;"
)
lens.POST = materials.POST


@lru_cache(None)
def hide():
    size = 1024
    rng = np.random.default_rng(12868)
    v, u = np.mgrid[:size, :size].astype("f")

    def gauss(s):
        a = gaussian_filter(rng.normal(size=u.shape).astype("f"), s, mode="wrap")
        return a / (a.std() + 1.0e-6)

    u = u + gauss(13) * 2.0 + 0.55 * gauss(3)
    v = v + gauss(13) * 2.0 + 0.55 * gauss(3)
    # Worley cells distorted along the grain. Opposite edges of the texture match.
    x = u / 8.0
    y = v / 8.0
    i = np.floor(x).astype("i")
    j = np.floor(y).astype("i")
    seeds = rng.uniform(0.09, 0.91, (128, 128, 2)).astype("f")
    a = b = np.full(u.shape, 100, dtype="f")
    for s in (-1, 0, 1):
        for t in (-1, 0, 1):
            o = seeds[(i + s) % 128, (j + t) % 128]
            q = np.hypot(i + s + o[:, :, 0] - x, j + t + o[:, :, 1] - y)
            a, b = np.minimum(a, q), np.minimum(b, np.maximum(a, q))
    cell = np.tanh(5 * (b - a))
    relief = cell + 0.21 * gauss(0.83) + 0.21 * gauss(4.2) + 0.052 * gauss(0.22)
    gy, gx = np.gradient(relief)
    return np.uint8(
        np.clip(
            np.stack(
                [
                    0.5 - 0.86 * gx,
                    0.5 - 0.86 * gy,
                    0.41 + 0.17 * relief,
                    0.5 + 0.13 * gauss(0.8) + 0.072 * gauss(12),
                ],
                -1,
            ),
            0,
            1,
        )
        * 255
    )


def stacks():
    # 30 straps. Columns have different heights. The top two rest across them.
    rng = np.random.default_rng(458)
    m = Mesh()
    # Local height field in cm. Bridge the space between neighbouring stacks
    # instead of letting the thin sheets clip through their upper corners.
    hmap = np.full((640, 960), 12.0, dtype="f")
    dz, dx = np.mgrid[:640, :960].astype("f")

    def coords(X, Z):
        return np.float32(X * 20.0 + 480.0), np.float32(Z * 20.0 + 320.0)

    def put(seed, M):
        if seed:
            c = M[:3, :3]
            x = dx * 0.05 - 24.0 - M[0, 3]
            z = dz * 0.05 - 16.0 - M[2, 3]
            y = -(c[0, 1] * x + c[2, 1] * z) / c[1, 1]
            inside = (abs(x * c[0, 0] + z * c[2, 0] + y * c[1, 0]) < 7.91) & (
                abs(x * c[0, 2] + z * c[2, 2] + y * c[1, 2]) < 3.41
            )
            np.maximum(hmap, y + M[1, 3] + 0.106, out=hmap, where=inside)
        item = notes.pack(seed)
        v = np.vstack(item.items)
        v[:, :3] = v[:, :3] @ M[:3, :3].T + M[:3, 3]
        v[:, 3:6] = v[:, 3:6] @ M[:3, :3].T
        m.items.append(v)

    index = 1
    for ix, x in enumerate([-8.1, 8.1]):
        for iz, z in enumerate([-6.82, 0, 6.82]):
            n = [[5, 5, 4], [5, 5, 4]][ix][iz]
            for k in range(n):
                y = 10.73 + k * 1.14 + 0.33 * iz + 0.28 * ix
                jitter = (k / 5) ** 3
                if k == n - 1:
                    yaw = [[-0.155, 0.066, -0.153], [0.072, -0.089, 0.117]][ix][iz]
                else:
                    yaw = rng.uniform(-0.049, 0.049)
                X = x + (2 * ix - 1) * (0.53 * jitter + 0.12 * iz) + rng.uniform(-0.27, 0.27)
                Z = z + rng.uniform(-0.16, 0.16) + (iz - 1) * 0.48 * jitter
                put(
                    index,
                    pose(
                        X,
                        y + 0.14 * math.sin(1.7 * index),
                        Z,
                        rx=-0.036 + 0.11 * jitter * math.cos(index),
                        ry=yaw,
                        rz=0.012 * (ix - 0.5) + 0.011 * math.cos(index),
                    ),
                )
                index += 1
    put(29, pose(-8.14, 16.66, 5.04, rx=0.084, ry=-0.291, rz=0.026))
    # Bend the edges over a radius wider than the paper thickness.
    smoothed = cv2.GaussianBlur(cv2.dilate(hmap, np.ones((25, 25), "u1")), (0, 0), 10)
    ground = np.maximum(smoothed, hmap)
    # A few creased corners slip out below the uppermost strap.
    for j, (cx, cy, cz, ry, rx, rz) in enumerate(
        [
            (9.74, 15.7, 5.64, -0.33, 0.142, -0.044),
            (10.2, 15.9, 5.94, -0.248, 0.153, -0.029),
            (9.17, 16.07, 5.18, -0.18, 0.136, -0.039),
            (-8.94, 15.92, -4.58, 0.27, -0.031, -0.052),
            (5.8, 16.41, -3.85, -0.22, 0.037, -0.045),
            (-0.21, 15.57, 6.51, -0.079, 0.12, -0.037),
        ]
    ):
        M = pose(cx, cy, cz, rx=rx, ry=ry, rz=rz)
        x, z = np.meshgrid(np.linspace(-7.8, 7.8, 42), np.linspace(-3.31, 3.31, 22))
        p = (x + 7.8) / 15.6
        edge = (z + 3.31) / 6.62
        lift = (
            p**5 * (0.43 + 0.64 * edge**4)
            + 0.095 * np.sin(x * 0.71 + j)
            + 0.11 * np.sin(z + x * 0.28)
        )
        sheet = np.stack([x - 0.25 * p**8, lift, z], -1) @ M[:3, :3].T + M[:3, 3]
        a, b = coords(sheet[:, :, 0], sheet[:, :, 2])
        support = cv2.remap(ground, a, b, cv2.INTER_LINEAR)
        h = sheet[:, :, 1]
        h[:] = np.maximum(h, support + 0.022 + 0.025 * j)
        if j == 5:
            h[:] = np.maximum(h, 16.91 - 1.10 * (p * p * (3.0 - 2.0 * p)) + 0.11 * np.sin(z))
        h[:] = np.maximum(h, gaussian_filter(h, 1.14))
        m.grid(sheet, "ffffff", 12 if j % 2 == 0 else 2)
    m.loc = pose()
    put(0, pose(-0.4, 18.14, 1.35, rx=-0.044, ry=0.287, rz=-0.043))
    assert index == 29
    return m


def bake(g, dim):
    # 24 orthographic depth captures in local space, reused as the load slides.
    c = g.c
    pr = c.program(
        vertex_shader="""#version 330
        uniform mat4 light;in vec3 pos;
        void main(){gl_Position=light*vec4(pos,1.);}""",
        fragment_shader="""#version 330
        out float z;void main(){z=gl_FragCoord.z;}""",
    )
    vaos = [c.vertex_array(pr, [(g.objects[k][1], "3f 36x", "pos")]) for k in ("bag", "load")]
    atlas = c.texture_array((dim, dim, 24), 1, dtype="f4")
    atlas.repeat_x = atlas.repeat_y = False
    fb = c.framebuffer(
        [c.renderbuffer((dim, dim), 1, dtype="f4")], c.depth_renderbuffer((dim, dim))
    )
    fb.use()
    c.enable(gl.DEPTH_TEST)
    views = []
    for i in range(24):
        group = i // 8
        a = i * 2.399963
        t = math.sqrt((i % 8 + 0.5) / 8)
        d = unit(A([[-0.69, 0.75, 0.32], [0.58, 0.68, -0.65], [0.0, 1.0, 0.0]][group]))
        u = unit(np.cross(d, A([0, 0, 1])))
        v = np.cross(d, u)
        d = unit(d + t * (0.4 if group < 2 else 1.9) * (math.cos(a) * u + math.sin(a) * v))
        u = unit(np.cross(d, A([0, 0, 1])))
        v = np.cross(d, u)
        M = pose()
        M[:3, :3] = A([u / 34, v / 34, -d / 56])
        M[:3, 3] = -M[:3, 1] * 11
        views.append(M.T.copy())
        pr["light"].write(views[-1].tobytes())
        fb.clear(1, 1, 1, 1)
        for vao in vaos:
            vao.render()
        atlas.write(fb.read(components=1, dtype="f4"), viewport=(0, 0, i, dim, dim, 1))
    g.p["sun"].write(A(views).tobytes())
    g.p["depths"].value = 4
    return atlas


def studio(w, variant):
    fn = gl.create_standalone_context
    if os.name == "nt":
        gl.create_standalone_context = lambda **kwargs: fn()
    try:
        g = Stage(materials.SH, w, 4 if w >= 720 else 0)
    finally:
        gl.create_standalone_context = fn
    for i, (name, tex) in enumerate(
        [
            ("ink", notes.note()),
            ("band", notes.wrap()),
            ("back", notes.reverse()),
            ("fine", hide()),
        ]
    ):
        g.tex(i, tex)
        g.p[name].value = i
        if i == 3:
            g.textures[i].repeat_x = g.textures[i].repeat_y = True
    g.store("car", interior.seat())
    g.store("bag", satchel.build(variant))
    g.store("load", stacks())
    g.shade = bake(g, 1536 if w >= 720 else 896)
    return g


macro = track(
    (0, -8.3, 25.9, 14.2, 2.34, 18.14, 2.4, 48, -10),
    (0.56, -2, 27.5, 11.8, 1.45, 18.14, 1.53, 48, -4),
    (1, 3.5, 31.0, 13.2, -1.7, 18.14, 2.0, 55, 7),
)
wide = track(
    (0, -35, 43, 62, -2.1, 14.9, 0.8, 67, 6),
    (0.57, -16, 52, 68, -0.6, 15.0, 0.3, 66, 1.5),
    (1, 14, 66, 54, 0.05, 14.9, -1, 65, -4),
)


def shot(g, i):
    close = i < 105
    t = (i - (63 if close else 105)) / 30
    u = t * 30 / (41 if close else 63)
    cam = (macro if close else wide)(u)
    j = S(t, 0.83, 1.08) if not close else 0
    kick = j - S(t, 1.08, 1.38)
    cam += A(
        [
            kick * 1.8,
            0.123 * math.sin(21 * t),
            -kick * 1.5,
            kick * 0.9,
            kick * 1.9,
            0,
            kick * 2,
            kick * 0.8,
        ]
    )
    g.look(t, cam, 0 if close else 1)
    # Close near plane of the generic lens causes thin paper edges to fight at 70cm.
    near, far = 1.0, 300.0
    g.vp[2] = g.vp[3] * ((far + near) / (far - near))
    g.vp[2, 3] -= 2.0 * near * far / (far - near)
    g.p["vp"].write(g.vp.T.copy().tobytes())
    g.p["focus"].value = float(
        np.linalg.norm(cam[:3] - cam[3:6]) + (-0.08 + 0.22 * S(u, 0, 0.52) if close else -4.7)
    )
    delta = A([-1.3 * j, -0.06 + 0.14 * kick, -1.57 * j])
    g.p["moveBag"].value = tuple(delta)
    for k, tex in g.textures.items():
        tex.use(k)
    g.shade.use(4)
    g.draw("car")
    base = pose(*delta, rz=0.015 * kick, ry=0.042 * j)
    g.draw("bag", base)
    g.draw("load", base @ pose(0.14 * kick, 0.051 * kick, -0.29 * kick, ry=0.026 * kick))
    return g.finish(g.w / 1080)


if __name__ == "__main__":
    variant = int(sys.argv[1])
    ids = list(map(int, sys.argv[2:]))
    g = studio(540 if ids else 1080, variant)
    for i in ids or range(63, 169):
        im = shot(g, i)
        dest = f"study{variant}_{i}.jpg" if ids else f"grain{i}.jpg"
        if not cv2.imwrite(str(cache / dest), im, [1, 99]):
            raise OSError(dest)
        if i % 15 == 0:
            print(i, flush=True)
