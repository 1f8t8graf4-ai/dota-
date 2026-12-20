import os, sys
from pathlib import Path
from math import *
import numpy as np, cv2, moderngl as gl
from PIL import Image, ImageFont, ImageDraw

sys.path.insert(1, str(Path(__file__).resolve().parents[1] / "rush"))
import traffic
import avenue

sys.path.insert(1, str(Path(__file__).resolve().parents[1] / "slip"))
import light

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "noir"))
import motor as m

tmp = Path(os.environ["DUET"])
cv2.setNumThreads(1)


def tag(num=0):
    im = Image.new("RGB", (640, 144), "#e2edf7")
    d = ImageDraw.Draw(im)
    for x, y, t, size in [
        (
            198,
            65,
            ("М 047 КМ" if num == 0 else f"{'КСОХАВРТ'[num-1]} {num*109:03d} АС"),
            77,
        ),
        (525, 45, "197", 65),
        (478, 105, "RUS", 27),
    ]:
        d.text(
            (x, y),
            t,
            font=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", size),
            anchor="mm",
            fill="#151927",
        )
    d.line((411, 0, 411, 144), fill="#151927", width=7)
    for i, c in enumerate(["white", "#1a4196", "#a63227"]):
        d.rectangle((533, 92 + 10 * i, 602, 101 + 10 * i), fill=c)
    return im


class Scene:
    def __init__(self, width=1080):
        self.w = width
        self.h = round(width * 16 / 9)
        self.dim = (self.w, self.h)
        self.g = g = gl.create_standalone_context()
        self.fb = g.simple_framebuffer(self.dim, components=4, samples=4)
        self.res = g.simple_framebuffer(self.dim, components=4)
        sm = (self.w // 2, self.h // 2)
        self.mirr = g.texture(sm, 3)
        self.rfb = g.framebuffer([self.mirr], g.depth_renderbuffer(sm))
        p = self.city = g.program(vertex_shader=light.V, fragment_shader=light.F)
        geo, self.points = avenue.avenue()
        self.va = g.vertex_array(
            p, [(g.buffer(geo), "3f 3f 1f 2f", "p", "c", "k", "uv")]
        )

        def tex(img):
            t = g.texture(img.size, len(img.getbands()), img.tobytes())
            t.build_mipmaps()
            t.repeat_x = t.repeat_y = False
            return t

        self.sign = tex(avenue.atlas())
        self.plates = [tex(tag(k)) for k in range(9)]
        # Preserve the actual reflected lamps. Remove Slip's painted red patches.
        road = light.ROAD
        road = (
            road[: road.index(" for(int j=0;j<2;j++)")]
            + road[road.index(" c+=vec3(.21,.15,.082)") :]
        )
        self.road = g.program(vertex_shader=light.S, fragment_shader=road)
        self.quad = g.vertex_array(self.road, [])
        self.lamp = g.program(vertex_shader=light.LV, fragment_shader=light.LF)
        self.glow = g.buffer(reserve=2048 * 28, dynamic=True)
        self.lights = g.vertex_array(
            self.lamp, [(self.glow, "3f 1f 3f", "p", "rad", "co")]
        )
        frag = m.frag.replace(
            "uniform vec3 eye;", "uniform vec3 eye,paint;uniform float haze;"
        ).replace(
            "col=vec4(clamp(c*contact,.005,1.),1.);",
            """
        float side = .5+.5*cos((travel+p.x+R.x*5.)*1.73);
        if(k<3){
        if(k==1)c*=.65; if(k==0)c=c*.86+paint*(.61+.69*v);
        c+=vec3(.78,.46,.17)*pow(side,9.)*band(h-.28,.095,.15)*.46;
        c+=vec3(.21,.39,.62)*band(h-.5,.16,.09)*smoothstep(.2,.8,sin(.75*travel+R.y*4.5));
        }
        if(k==3||k==4)c*=.62;
        if(k==6)c=vec3(1.,.092,.022);
        col=vec4(mix(clamp(c*contact,.005,1.),vec3(.26,.39,.57),haze),1.);
        """,
        )
        self.p = p = g.program(vertex_shader=m.vert, fragment_shader=frag)
        self.fleet = traffic.fleet(g, p)
        model = tmp / "slip-car.npy"
        if model.exists():
            mesh = np.load(model)
        else:
            from mesh import coupe

            mesh = coupe()
        tris = mesh.reshape(-1, 3, 8)
        # Keep rear lenses flush. A protruding strip along the side panel
        # is a separate piece of the original tail light assembly.
        mid = tris.mean(axis=1)
        mesh = tris[
            ~(
                (mid[:, 6] >= 6)
                & (mid[:, 6] <= 7)
                & (mid[:, 0] > -2.355)
                & (mid[:, 0] < -1.98)
                & (mid[:, 2] > 0.54)
            )
        ].copy()
        self.car = g.vertex_array(
            p, [(g.buffer(mesh), "3f 3f 1f 1f", "pos", "nor", "material", "axle")]
        )
        self.traffic = traffic.flow()

    def frame(self, f):
        if f < 202:
            # 200-degree exposure. Evaluate movement in the scene before compositing rain.
            total = None
            for dt in (-0.245, -0.175, -0.105, -0.035, 0.035, 0.105, 0.175, 0.245):
                sample, P, run = self.sample(f + dt)
                if total is None:
                    total = sample.astype("uint16")
                else:
                    total += sample
            im = ((total + 4) // 8).astype("uint8")
            # Wider aperture during the tracking close-up.
            h, w = im.shape[:2]
            amount = np.clip((0.37 - np.linspace(0, 1, h)) / 0.18, 0, 1).astype("f")[
                :, None, None
            ]
            soft = cv2.GaussianBlur(im, (0, 0), w * 0.0041)
            im = (soft * amount + im * (1 - amount)).astype("u1")
        else:
            im, P, run = self.sample(f)
        return weather(im, P, f, run)

    def sample(self, f):
        t = (f - 169) / 30
        run = t * (6.4 + 3.45 * t)
        if f < 202:
            u = (f - 169) / 33
            eye = [-1.82 - 1.93 * u * u, -2.83 - 0.49 * u, 0.33 + 0.38 * u]
            look = [-1.65 - 0.49 * u, -0.81, 0.455 + 0.099 * u]
            fov = 56
            roll = -0.095 + 0.085 * u
        else:
            u = (f - 202) / 97
            # Stay with the passes, then crane up as the last car clears.
            lift = max(0, (u - 0.44) / 0.56)
            a = lift * lift * (3 - 2 * lift)
            swing = sin(pi * u)
            eye = [
                -7.38 - 2.1 * u - 4.65 * a,
                -1.28 + 0.96 * swing + 1.21 * u,
                1.43 + 1.14 * u + 3.53 * a,
            ]
            look = [
                -1.94 + 1.05 * u + 1.98 * a,
                0.14 * eye[1] + 0.66 * a,
                1.96 + 0.88 * u + 2.87 * a,
            ]
            fov = 61 + 5 * swing + 11 * a
            roll = 0.028 * (1 - u) - 0.028 * swing
        if hasattr(self, "sequence"):
            i = self.sequence
            if i < 2300:
                u = (i - 2216) / 62
                eye = [-13 + u * 5, 6 - 3 * u, 18 - 13 * u]
                look = [4.1 - 3 * u, -0.56, 0.28 + 1.05 * u]
                fov, roll = 68, 0.13 * (1 - u)
            elif i < 3100:
                u = (i - 3045) / 52
                eye = [-6.3 - u * u * 5, 1.43 - 0.45 * u, 0.59 + 0.7 * u]
                look = [-0.56, 0, 1.08 + u * 0.88]
                fov, roll = 52 + 9 * u, -0.045 + 0.045 * u
            else:
                u = (i - 3158) / 93
                eye = [-7.6 - 33 * u * u, -1.7 + 2 * u, 1.3 + 2.17 * u]
                look = [0, 0, 1.28 + 2.8 * u]
                fov, roll = 48 - 0.7 * u, 0
        shift = np.array([run, -5.4, 0.0])
        eye = np.array(eye) + shift
        look = np.array(look) + shift
        eye[2] += 0.009 * sin(t * 24)
        eye, P = m.cam(eye, look, fov, self.w, self.h)
        P[:2] = (
            np.array(
                [
                    [cos(roll), -sin(roll) * self.h / self.w],
                    [sin(roll) * self.w / self.h, cos(roll)],
                ]
            )
            @ P[:2]
        )
        P[2] = P[3] * 1.00009
        P[2, 3] -= 0.17
        g = self.g
        autos = [(run, -5.4, 1, run, (0.012, 0.044, 0.103), -1)]
        pts = []
        for idx, (x, y, v, color) in enumerate(self.traffic):
            X = x + v * t
            if X < eye[0] - 5:
                continue
            s = np.sign(v)
            if X - eye[0] < 190:
                autos.append((X, y, s, v * t, avenue.rgb(color), idx))
            for side in (-0.74, 0.74):
                pts.append(
                    (
                        X - 2.61,
                        y + side,
                        0.66,
                        1.65 if s > 0 else 4.2,
                        *((0.99, 0.045, 0.009) if s > 0 else (1.0, 0.96, 0.81)),
                    )
                )
        for y in [-0.73, 0.73]:
            pts.append((run - 2.62, y - 5.4, 0.74, 1.4, 1, 0.04, 0.021))
        dots = np.vstack((self.points, np.array(pts, "f")))
        self.glow.write(dots.tobytes())

        def matrix(program, name, M):
            program[name].write(M.T.astype("f").tobytes())

        for mirror, fb in [(-1, self.rfb), (1, self.fb)]:
            fb.use()
            fb.clear(0.117, 0.193, 0.31, 1)
            g.enable_only(gl.DEPTH_TEST)
            if mirror == 1:
                self.mirr.use(0)
                self.road["refl"] = 0
                self.road["run"] = run
                self.road["eye"] = tuple(eye)
                matrix(self.road, "inv", np.linalg.inv(P.astype("d")))
                self.quad.render(vertices=3)
            M = P.copy()
            M[:, 2] *= mirror
            matrix(self.city, "proj", M)
            self.sign.use(0)
            self.city["letters"] = 0
            self.va.render()
            p = self.p
            self.plates[0].use(0)
            p["tag"] = 0
            p["road"] = 1.0
            p["mirror"] = mirror
            for x, y, s, travel, paint, idx in autos:
                R = P.copy()
                R[:, 3] += P[:, 0] * x + P[:, 1] * y
                R[:, :2] *= s
                if R[3, 3] < -3 or abs(R[0, 3]) > R[3, 3] + 10:
                    continue
                self.plates[0 if idx < 0 else 1 + idx % 8].use(0)
                matrix(p, "proj", R)
                p["eye"] = ((eye[0] - x) * s, (eye[1] - y) * s, eye[2])
                p["angle"] = travel / 0.373
                p["travel"] = x
                p["paint"] = paint
                p["haze"] = 0 if idx < 0 else 1 - exp(-max(0, x - eye[0] - 4) * 0.016)
                if idx < 0:
                    self.car.render()
                else:
                    self.fleet[idx % 9 == 6].render()
            g.enable(gl.BLEND | gl.PROGRAM_POINT_SIZE)
            g.blend_func = gl.ONE, gl.ONE
            matrix(self.lamp, "proj", M)
            self.lamp["H"] = fb.height * 0.85
            self.lights.render(mode=gl.POINTS, vertices=len(dots))
        g.copy_framebuffer(self.res, self.fb)
        im = (
            np.frombuffer(self.res.read(components=3, alignment=1), "u1")
            .reshape(self.h, self.w, 3)[::-1]
            .copy()
        )
        return m.finish(im), P, run


def weather(im, P, f, run):
    h, w = im.shape[:2]
    rng = np.random.default_rng(42)
    # Trails follow the projected flight of droplets from each rear tyre.
    n = 2900
    age = (rng.random(n) + (f - 169) / 10.5) % 1.0
    v = min(1.0, 0.57 + 0.012 * (f - 169))
    side = rng.choice([-1, 1], n) if f >= 202 else -1
    speed = v * rng.uniform(2.4, 4.7, n)
    spread = rng.uniform(0.22, 1.35, n)
    rise = rng.gamma(1.7, 0.54, n).clip(0.16, 2.85) * v

    def project(t):
        xyz = np.column_stack(
            (
                run - 1.66 - t * speed,
                -5.4 + side * (0.93 + t * spread),
                0.025 + t * (1.0 - t) * rise,
                np.ones(n),
            )
        )
        xy = xyz @ P.T
        z = xy[:, 3]
        screen = (xy[:, :2] / z[:, None] * [0.5, -0.5] + 0.5) * [w, h]
        return screen.astype("i"), z

    points, z = project(age)
    tails, _ = project(age + rng.uniform(0.006, 0.026, n))
    layer = np.zeros((h, w, 3), "u1")
    alpha = (1 - age) ** 1.35 * rng.uniform(62, 235, n)
    for j in np.flatnonzero(
        (points[:, 0] > 0)
        & (points[:, 0] < w)
        & (points[:, 1] > 0)
        & (points[:, 1] < h)
        & (z > 0.3)
    ):
        a = int(alpha[j])
        cv2.line(
            layer,
            tuple(points[j]),
            tuple(tails[j]),
            (a, int(a * 0.85), int(a * 0.68)),
            1,
            cv2.LINE_AA,
        )
    mist = cv2.resize(layer, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    mist = cv2.GaussianBlur(mist, (0, 0), max(1, w / 290))
    layer = cv2.addWeighted(layer, 0.86, cv2.resize(mist, (w, h)), 1.65, 0)
    for i in range(780):
        x, y, d = rng.random(3)
        x = int(w * ((x - 0.008 * f * d) % 1))
        y = int(h * ((y + 0.064 * f * (0.5 + d)) % 1))
        a = int(d * d * 46)
        cv2.line(
            layer,
            (x, y),
            (x - int(0.004 * w * d), y + int(0.017 * h * d)),
            (a, int(0.86 * a), int(0.62 * a)),
            1,
            cv2.LINE_AA,
        )
    im = cv2.add(im, layer)
    small = cv2.resize(im, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    bright = cv2.GaussianBlur(cv2.subtract(small, (135, 124, 111, 0)), (0, 0), w / 85)
    return cv2.addWeighted(im, 1.025, cv2.resize(bright, (w, h)), 0.6, -4)


if __name__ == "__main__":
    fast = len(sys.argv) > 1
    s = Scene(432 if fast else 1080)
    for f in (map(int, sys.argv[1:]) if fast else range(169, 300)):
        im = s.frame(f)
        if not cv2.imwrite(
            str(tmp / f"{'rstreet_preview' if fast else 'fullstreet'}{f}.jpg"),
            im,
            [1, 98],
        ):
            raise OSError(f)
        if f % 20 == 0:
            print(f, flush=True)
