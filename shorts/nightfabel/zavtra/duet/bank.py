"""Two parallel reads of the bank. Personal access in A, structural ascent in B."""

from lens import *
import shot, art, models
from scipy.interpolate import CubicSpline
from PIL import ImageFont
import moderngl

original = shot.curve


def signature():
    pts = A(
        [
            (0, 0),
            (0.03, 0.34),
            (0.57, 0.84),
            (0.17, 0.04),
            (0.85, 0.76),
            (0.53, 0.04),
            (0.89, 0.34),
            (0.82, 0.09),
            (1.2, 0.39),
            (1, 0.07),
            (1.32, 0.32),
            (1.16, 0.13),
            (1.51, 0.25),
            (1.83, 0.77),
            (1.41, 0.03),
            (1.74, 0.34),
            (1.92, 0.1),
            (2.2, 0.34),
            (2.51, 0.71),
            (1.44, 0.58),
            (-0.04, -0.05),
            (1.01, -0.01),
            (2.91, 0.37),
        ]
    )
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=-1) ** 0.7)]
    return A([178, 1676]) + CubicSpline(d / d[-1], pts)(np.linspace(0, 1, 351)) * A(
        [201, -119]
    )


def contract(n, alert=False):
    im = art.stationery("paper")
    d = ImageDraw.Draw(im)
    if n > 1:
        d.line(
            list(map(tuple, signature()[:n])), fill="#173eab", width=10, joint="curve"
        )
    if alert:
        d.rounded_rectangle((94, 1495, 864, 1786), 15, outline="#c43034", width=10)
    return im


def tag(k):
    im = Image.new("RGBA", (2048, 1024))
    d = ImageDraw.Draw(im)
    if k == 1:
        type_at(d, (1024, 328), "ВИЦЕ-", 232, "#ffd77d", 740, "Unbounded")
        type_at(d, (1024, 589), "ПРЕЗИДЕНТ", 232, "#ffd77d", 740, "Unbounded")
        type_at(d, (1024, 834), "РОССИЙСКАЯ СТОРОНА", 76, "#eef6ff", 660, track=12)
    else:
        mark(d, 1024, 334, 250, "#ffcb71")
        type_at(d, (1024, 544), "MEGAPOLIS BANK", 150, "#e1ebff", 740, "Unbounded")
        type_at(d, (1024, 729), "MOSCOW   /   PARIS", 75, "#ffd28b", 620, track=17)
    return im


def nameplate():
    im = Image.new("RGBA", (1536, 370))
    d = ImageDraw.Draw(im)
    type_at(d, (768, 203), "[  ШЕФ  ]", 134, "#ffce87", 710, "Unbounded", 13)
    return im


def bankA():
    m = Mesh()
    # Private landing with etched brass pillars and a window to the skyline.
    for x in [-2.7, -1.47, 1.47, 2.7]:
        m.box((x, 1.63, -1.78), (0.11, 3.8, 0.22), "122134", 1)
        m.box((x - 0.009, 1.58, -1.664), (0.022, 3.8, 0.022), "ffc276", 5)
    m.box((0, 0.02, -1), (8, 0.16, 9), "213341", 15)
    for i in range(3):
        x = (i - 1) * 1.64
        m.box((x, 1.49, -1.55), (1.544, 0.869, 0.07), "0d2136", 10, 0.022)
        for k in (-1, 1):
            m.box((x, 1.49 + 0.43 * k, -1.506), (1.535, 0.012, 0.014), "d39958", 5)
            m.box((x + 0.765 * k, 1.49, -1.506), (0.009, 0.869, 0.012), "bd9559", 1)
        for j in range(11):
            m.box(
                (x - 0.63 + 0.127 * j, 1.018, -1.497),
                (0.006, 0.041 - 0.014 * (j % 5 != 0), 0.014),
                "ffb459",
                5,
            )
    return m


def tower():
    m = models.exterior()
    m.plane((0, -23.87, 4.717), (6.13, 0, 0), (0, 2.98, 0), "041020", 10)
    for i in range(15):
        y = -i * 2.17
        for s in (-1, 1):
            m.box((s * 5.01, y, 5.25), (3.25, 0.04, 1.54), "274655", 9)
            m.box((s * 5.01, y, 6.044), (3.34, 0.033, 0.036), "7ed7f8", 5)
            for k in range(5):
                m.box(
                    (s * (3.92 + 0.55 * k), y + 0.45, 5.34),
                    (0.33, 0.8, 0.44),
                    "364a5b",
                    9,
                )
    return m


oldext = models.exterior


def exterior():
    global oldext
    models.exterior = oldext
    try:
        return tower()
    finally:
        models.exterior = exterior


models.exterior = exterior


def overlay(e, key, im):
    tex = e.ctx.texture(im.size, 4, im.tobytes())
    tex.build_mipmaps()
    tex.repeat_x = tex.repeat_y = False
    e.textures[key] = tex


class Bank(shot.Film):
    def setup(self):
        for k, m in [("lobby", bankA())]:
            p = self.p
            self.mesh[k] = self.ctx.vertex_array(
                p,
                [
                    (
                        self.ctx.buffer(np.vstack(m.items).astype("f").tobytes()),
                        "3f 3f 2f 3f 1f",
                        "position",
                        "normal",
                        "coords",
                        "tint",
                        "material",
                    )
                ],
            )
        overlay(self, "vp", tag(1))
        overlay(self, "paris", tag(2))
        overlay(self, "boss", nameplate())
        self.line = signature()

    def draw(self, name, transform=None, tex=None):
        f, u = self.f, self.u
        if f < 450:
            if name == "exterior":
                if u:
                    super().draw(name)
                else:
                    super().draw("lobby")
                self.p["reveal"] = 1
                if u:
                    for i, y in enumerate([-23.87, -15.19, -6.51, 3.82]):
                        if i == 0:
                            super().draw("title", pose(0, y, 5.046) @ scale(1.02), 0)
                        elif i == 3:
                            super().draw(
                                "title", pose(0, y, 5.046) @ scale(0.666), "paris"
                            )
                        else:
                            super().draw(
                                "title",
                                pose(0, y, 5.046) @ scale(1.10),
                                ["vp", 1][i - 1],
                            )
                else:
                    for i, k in enumerate([0, "vp", 1]):
                        super().draw(
                            "title",
                            pose(1.64 * (i - 1), 1.49, -1.481) @ scale(0.221),
                            k,
                        )
            if name == "sky":
                super().draw("sky")
            return
        if 450 <= f < 511:
            if name == "sky":
                super().draw(name, pose(18.5 if u else -14, 0, 0))
            elif name == "room":
                super().draw(name)
            return
        if name == "table":
            self.p["time"] = (
                5.37
                if f >= 651
                else 5.37 - 0.13 * (1 - S(f, 639, 651))
                if f >= 638
                else 4.1
            )
        if name in ["lid", "paper", "book", "cover", "inner"]:
            lift = 0.44 * (1 - S(f, 639, 651)) + 0.009 * max(
                0, sin(0.61 * (f - 651))
            ) * (1 - S(f, 651, 664))
            if f < 638:
                return
            transform = (
                pose(-lift * 0.26, lift, lift * 0.29, rz=lift * 0.35) @ transform
            )
            if name == "paper":
                self.hinge = transform
        if name == "pen":
            self.p["time"] = self.timecode
        if name == "pen" and f >= 719:
            return
        if name == "inner" and f >= 719:
            super().draw(name, transform, tex)
            tr = S(f, 729, 767)
            x, y = self.line[round(350 * tr)]
            lift = 0.13 * (1 - S(f, 718, 729)) + 0.17 * S(f, 767, 784)
            tip = self.hinge @ pose(
                0.141 + (x / 1400 - 0.5) * 0.266,
                0.01991 + lift,
                (y / 1880 - 0.5) * 0.355,
            )
            super().draw(
                "pen",
                tip @ pose(lift * 0.47, 0, 0, rx=0.34, rz=-0.82) @ pose(0, 0.077, 0),
            )
            return
        if name == "chair":
            angle = (-0.47 if u else 0.67) * (1 - S(f, 530, 617))
            transform = pose(0.03, 0, -0.153, ry=angle)
        super().draw(name, transform, tex)


Bcurve = track(
    (325, -5.7, -28, 16.9, 0, -24.95, 4.7, 62, -4),
    (337, -2.62, -25, 17.21, 0, -23.87, 4.7, 60, -2),
    (351, -0.21, -24.3, 17.43, 0, -23.31, 4.7, 60, 0),
    (363, 1.16, -16, 17.6, 0, -15.76, 4.7, 59, 1),
    (390, 1.65, -14.64, 17.69, 0, -15, 4.7, 60, 1),
    (405, -1.16, -7.51, 17.49, 0, -6.93, 4.7, 60, -1),
    (432, -2.41, -5.68, 17.25, 0, -6.46, 4.7, 59, -1),
    (449, -0.62, 1.7, 12.21, 0, 2.03, 4.6, 57, 0),
)
Acurve = track(
    (325, -2.15, 1.26, 0.87, -1.65, 1.43, -1.49, 61, -5),
    (345, -1.72, 1.47, 0.76, -1.64, 1.5, -1.48, 62, -1),
    (354, -1.38, 1.58, 0.81, -1.58, 1.53, -1.48, 62, 2),
    (366, -0.44, 1.74, 0.89, -0.06, 1.48, -1.48, 61, 3),
    (393, 0.33, 1.53, 0.81, 0.00, 1.52, -1.48, 62, 0),
    (408, 1.23, 1.61, 0.91, 1.58, 1.49, -1.48, 61, -3),
    (433, 1.86, 1.48, 0.78, 1.65, 1.48, -1.48, 61, -1),
    (449, 2.02, 1.68, 0.64, 1.73, 1.62, -1.48, 63, 0),
)


def render(mode, test=False):
    shaders = cache / "office"
    shaders.mkdir(exist_ok=True)
    for filename in ["stage.vert", "lens.frag", "stage.frag"]:
        shader = (root.parent / "ascent" / filename).read_text()
        if filename == "stage.frag":
            shader = shader.replace(
                "float shade=.29*exp(-max(0.,fd)*33.)+.38*exp(-max(0.,fd)*146.);",
                "float shade=(.29*exp(-max(0.,fd)*33.)+.38*exp(-max(0.,fd)*146.))*smoothstep(5.24,5.37,time);",
            ).replace("shade+=.24*exp", "shade+=.24*smoothstep(5.24,5.37,time)*exp")
        (shaders / filename).write_text(shader)
    shot.ROOT = shaders
    if not test:
        writer = Writer("bank" + str(mode))
    e = Bank(360 if test else 720)
    e.setup()
    e.u = mode
    e.textures["boss" if mode else "goal"].use(5)
    for f in (
        [326, 342, 379, 424, 447, 474, 518, 568, 605, 653, 682, 720, 747, 778, 800]
        if test
        else range(325, 808)
    ):
        e.f = f
        if f < 450:
            x = (Bcurve if mode else Acurve)(f)
            t = 0.14 + (f - 325) / 44.0
        elif f < 511:
            l = (f - 450) / 61
            j = 1 if mode else -1
            x = [
                j * (1.9 - 2.1 * l),
                1.39 + 0.32 * l,
                -0.26 - 0.65 * l,
                j * (-4.0 + 3.36 * l),
                1.37,
                -18,
                51 - 6 * l,
                j * 1.6,
            ]
            t = 4.4
        elif f < 638:
            k = (f - 511) / 127
            j = 1 if mode else -1
            t = 3.64 + 1.47 * k
            x = [
                j * (1.93 if not mode else 0.38) * (1 - k) ** 1.37 - 0.1,
                1.24 + 0.32 * (1 - k),
                3.7 - 1.6 * k,
                0,
                1.11 + 0.18 * (1 - k),
                -0.1,
                48 - 2 * k,
                j * 3 * (1 - k),
            ]
        else:
            t = np.interp(
                f,
                [638, 652, 686, 700, 721, 735, 779, 807],
                [5.11, 5.42, 5.91, 6.095, 6.76, 6.98, 7.23, 7.33],
            )
            x = original(t).copy()
            if not mode:
                x[0] -= 0.085 * (1 - S(f, 659, 779))
                x[7] -= 5.1
            z = S(f, 721, 741) * (1 - S(f, 754, 792))
            x[4] -= 0.016 * z
            x[5] += 0.057 * z
            x[1] -= 0.082 * z
            if 729 <= f <= 768 or test:
                im = contract(1 + round(S(f, 729, 767) * 350))
                e.textures["paper"].write(im.tobytes())
                e.textures["paper"].build_mipmaps()
        shot.curve = lambda t: x
        if 450 <= f < 511:
            e.textures["goal"].use(5)
            t = 5.16
        elif f == 511 or (test and f > 511):
            e.textures["boss" if mode else "goal"].use(5)
        e.timecode = t
        im = e.frame(t)
        if test:
            save("bank" + str(mode), f, im)
        else:
            writer.put(im)
        if f % 75 == 0:
            print(mode, f, flush=True)
    if not test:
        writer.finish()


if __name__ == "__main__":
    for i in [0, 1]:
        render(i, "test" in sys.argv)
