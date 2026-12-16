"""One take. Seconds are on the fast test clock, at 30 samples per second."""

from pathlib import Path
import math
import argparse
import sys
import time

import cv2
import numpy as np
import moderngl as gl
from scipy.interpolate import PchipInterpolator

import art
import models
from geometry import A, camera, pose

cv2.setNumThreads(1)
ROOT = Path(__file__).parent
FRAMES = 220


def s(x, a, b):
    v = max(0, min(1, (x - a) / (b - a)))
    return v * v * (3 - 2 * v)


# t, camera xyz, aim xyz, vertical FOV, roll
path = A(
    [
        [0, -8.78, -21.98, 15.45, -0.28, -17.01, 4.55, 63, -7.2],
        [0.32, -6.76, -19.79, 15.99, -0.18, -15.58, 4.65, 60, -4.6],
        [0.97, -1.62, -17.34, 16.3, 0.04, -15.16, 4.58, 60, -1.7],
        [1.166, -0.44, -15.94, 16.81, 0.02, -14.12, 4.6, 61, -0.3],
        [1.48, 1.58, -10.04, 17.33, 0.02, -7.4, 4.6, 60, 1.3],
        [1.77, 2.52, -8.22, 17.45, 0.05, -6.53, 4.59, 58, 2.8],
        [2.57, 3.54, -6.70, 17.26, 0.05, -6.38, 4.61, 58, 4.7],
        [2.81, 3.28, -5.31, 16.34, 0.05, -5.40, 4.61, 59, 4.3],
        [3.15, 1.65, -0.48, 12.41, -0.01, 1.31, 4.0, 58, 1.6],
        [3.47, 0.73, 1.47, 7.56, -0.12, 1.13, 0, 50, -1.7],
        [3.87, 0.26, 1.445, 4.02, -0.054, 1.13, -0.29, 47, -2.4],
        [4.23, 0.125, 1.33, 3.31, 0.01, 1.08, -0.42, 46, -1.2],
        [4.72, -0.125, 1.29, 3.095, 0.005, 1.04, -0.36, 44.5, 1.2],
        [4.96, -0.205, 1.39, 2.745, 0.043, 0.97, -0.16, 44, 1.7],
        [5.26, -0.168, 1.677, 1.629, 0.05, 0.816, 0.6, 43, 1.1],
        [5.55, -0.037, 1.595, 1.16, 0.064, 0.80, 0.753, 43, -2.6],
        [6.08, 0.063, 1.559, 0.958, 0.061, 0.80, 0.748, 43, -1.2],
        [6.42, 0.086, 1.551, 0.90, 0.037, 0.8, 0.745, 44, -0.4],
        [6.84, 0.052, 1.497, 0.864, 0.052, 0.793, 0.736, 42, 0],
        [7.34, 0.039, 1.473, 0.836, 0.053, 0.793, 0.734, 40.5, 0],
    ]
)
curve = PchipInterpolator(path[:, 0], path[:, 1:])


class Film:
    def __init__(self, width):
        self.w = width
        self.h = width * 16 // 9
        self.ctx = c = gl.create_standalone_context(backend="egl")
        c.enable(gl.DEPTH_TEST)
        c.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA
        self.buf = c.texture((self.w, self.h), 4, dtype="f2")
        self.depth = c.depth_texture((self.w, self.h))
        self.fbo = c.framebuffer([self.buf], self.depth)
        self.p = p = c.program(
            vertex_shader=(ROOT / "stage.vert").read_text(),
            fragment_shader=(ROOT / "stage.frag").read_text(),
        )
        self.mesh = {}

        def add(key, m):
            vao = c.vertex_array(
                p,
                [
                    (
                        c.buffer(np.vstack(m.items).astype("f").tobytes()),
                        "3f 3f 2f 3f 1f",
                        "position",
                        "normal",
                        "coords",
                        "tint",
                        "material",
                    )
                ],
            )
            self.mesh[key] = vao

        for key in ["room", "chair", "table", "pen", "book", "lid", "exterior"]:
            add(key, getattr(models, key)())
        for key in ["title", "sky", "window", "paper", "cover", "inner"]:
            add(key, models.tile(key))

        def texture(bitmap):
            data = np.array(bitmap)
            tex = c.texture(bitmap.size, data.shape[-1], data.tobytes())
            tex.build_mipmaps()
            tex.repeat_x = False
            tex.repeat_y = False
            return tex

        self.textures = {
            k: texture(art.stationery(k)) for k in ["paper", "inner", "cover"]
        }
        self.textures.update({k: texture(art.label(k)) for k in [0, 1, 2]})
        self.textures["goal"] = texture(art.target())
        self.textures["goal"].use(5)
        self.sky = texture(art.city())
        self.sky.use(1)
        p["skyline"] = 1
        self.grain = c.texture(
            (512, 512),
            1,
            np.random.default_rng(42).integers(0, 256, (512, 512), "uint8").tobytes(),
        )
        self.grain.build_mipmaps()
        self.grain.use(2)
        p["grainmap"] = 2
        p["ink"] = 0
        self.post = c.program(
            vertex_shader="""#version 330
        out vec2 pt;
        void main(){vec2 xy=vec2(gl_VertexID==1?2:0,gl_VertexID==2?2:0);pt=xy;gl_Position=vec4(2.*xy-1.,0.,1.);}""",
            fragment_shader=(ROOT / "lens.frag").read_text(),
        )
        self.final = c.simple_framebuffer((self.w, self.h), components=3)
        self.blit = c.vertex_array(self.post, [])
        self.post["target"] = 5
        self.post["source"] = 3
        self.post["zBuffer"] = 4
        self.depth.compare_func = ""
        self.depth.filter = gl.NEAREST, gl.NEAREST
        self.buf.repeat_x = self.buf.repeat_y = False

    def draw(self, name, transform=None, tex=None):
        if tex is not None:
            self.textures[tex].use(0)
        self.p["world"].write(
            (pose() if transform is None else transform).T.copy().tobytes()
        )
        self.mesh[name].render()

    def frame(self, t):
        self.fbo.use()
        self.fbo.clear(0.05, 0.074, 0.11, 1)
        self.ctx.enable(gl.DEPTH_TEST)
        p = self.p
        vals = curve(t)
        eye = A(vals[:3])
        aim = A(vals[3:6])
        vp = camera(eye, aim, vals[6], math.radians(vals[7]))
        p["eye"] = tuple(eye)
        p["time"] = t
        p["vp"].write(vp.T.copy().tobytes())
        a = s(t, 6.065, 6.733)
        theta = a * 3.115 + 0.025 * np.exp(-max(t - 6.733, 0.0) * 14) * np.sin(
            35 * max(t - 6.733, 0.0)
        )
        p["cover"] = theta
        p["fade"] = max(0, 0.813 * (1 - s(t, 2.95, 3.68)))

        def project(v):
            x, y, z, w = vp @ np.r_[v, 1]
            return x / w * 0.5 + 0.5, y / w * 0.5 + 0.5

        if t < 3.96:
            self.draw("exterior")
            for i, y in enumerate([-15.19, -6.51, 3.82]):
                alpha = [
                    1 - s(t, 1.10, 1.36),
                    s(t, 1.16, 1.44) * (1 - s(t, 2.72, 3.06)),
                    1.0,
                ][i]
                if not alpha:
                    continue
                p["reveal"] = alpha
                self.draw(
                    "title",
                    pose(0, y, 5.046)
                    @ np.diag(
                        A([1.14, 1.14, 1, 1]) if i < 2 else A([0.687, 0.687, 1, 1])
                    ),
                    i,
                )
        if t > 2.42:
            self.draw("room")
            self.draw(
                "chair", pose(0.03, 0, -0.153, ry=-0.39 + 0.607 * s(t, 3.62, 5.08))
            )
            self.draw("table")
            self.draw("pen", pose(0.273, 0.782, 0.749, rx=-math.pi / 2, ry=-0.233))
            hinge = pose(0.055 - 0.141 * 0.993, 0.774, 0.768 + 0.141 * 0.119, ry=0.119)
            self.draw("book", hinge)
            self.draw("paper", hinge, "paper")
            lid = hinge @ pose(0, 0.024, 0, rz=theta)
            self.draw("lid", lid)
            self.draw("cover", lid, "cover")
            self.draw("inner", lid, "inner")
        self.draw("sky")
        if t < 3.68:
            self.ctx.enable(gl.BLEND)
            self.draw("window")
            self.ctx.disable(gl.BLEND)
        self.ctx.disable(gl.DEPTH_TEST)
        self.final.use()
        self.buf.build_mipmaps(max_level=5)
        self.buf.use(3)
        self.depth.use(4)
        self.post["time"] = t
        self.post["lamp"] = project([-0.522, 1.12, 0.474])
        self.post["crown"] = project([0.03, 1.412, -0.44])
        self.post["focus"] = float(np.linalg.norm(eye - aim))
        self.blit.render(vertices=3)
        return (
            np.frombuffer(self.final.read(components=3, alignment=1), np.uint8)
            .reshape((self.h, self.w, 3))[::-1, :, ::-1]
            .copy()
        )


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--width", type=int, default=1080)
    args.add_argument("--shutter", action="store_true")
    args.add_argument("--samples", type=int, nargs="*")
    args.add_argument("--out", type=Path, default=Path("/tmp/mb"))
    a = args.parse_args()
    a.out.mkdir(exist_ok=True, parents=True)
    t0 = time.time()
    film = Film(a.width)
    for f in a.samples or range(FRAMES):
        if a.shutter and (
            34 <= f <= 45 or 86 <= f <= 110 or 148 <= f <= 164 or 185 <= f <= 201
        ):
            # Temporal samples follow the physical camera and hinge, never warp a flat frame.
            left = film.frame((f - 0.161) / 30.0)
            right = film.frame((f + 0.161) / 30.0)
            img = cv2.addWeighted(left, 0.5, right, 0.5, 0)
        else:
            img = film.frame(f / 30.0)
        if a.samples:
            cv2.imwrite(str(a.out / f"{f}.jpg"), img, [1, 97])
        else:
            sys.stdout.buffer.write(img.tobytes())
        if a.samples or f % 25 == 0:
            print(f, round(time.time() - t0, 2), file=sys.stderr, flush=True)
