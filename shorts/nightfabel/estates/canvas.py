from world import *
import skia, cv2, ctypes
from functools import lru_cache
from scipy.interpolate import CubicSpline
from paper import font
from PIL import Image, ImageDraw

cv2.setNumThreads(1)


def raster():
    lib = ctypes.CDLL(root + "/raster.so")
    lib.draw.argtypes = [ctypes.c_int] * 3 + [ctypes.c_void_p] * 3
    return lib


@lru_cache(None)
def prepare(sunset=False):
    all = []
    for info, v, faces, cols in build(sunset):
        tr = []
        c = []
        for f, col in zip(faces, cols):
            for i in range(1, len(f) - 1):
                tr.append((f[0], f[i], f[i + 1]))
                c.append(col)
        a = info[3]
        r = V([[cos(a), sin(a), 0], [-sin(a), cos(a), 0], [0, 0, 1]])
        m = (V(v) @ r)[tr]
        n = np.cross(m[:, 1] - m[:, 0], m[:, 2] - m[:, 0])
        n /= np.maximum(1e-8, np.linalg.norm(n, axis=1)[:, None])
        shade = (n @ V([-0.52, -0.65, 0.55])).clip(0, 1)
        C = V(c) * ([0.53, 0.61, 0.68] + shade[:, None] * [0.63, 0.515, 0.38])
        if sunset:
            direct = (n @ V([0.26, 0.86, 0.436])).clip(0, 1)
            ambient = (n @ V([-0.56, -0.44, 0.70])).clip(0, 1)
            C = V(c) * (
                [0.57, 0.607, 0.708]
                + direct[:, None] * [0.74, 0.47, 0.21]
                + ambient[:, None] * [0.34, 0.26, 0.196]
            )
            lit = (V(c)[:, 0] > 228) & (V(c)[:, 2] < 150)
            C[lit] = V(c)[lit]
        C = C @ [[0.94, 0.03, 0.008], [0.09, 0.98, 0.08], [-0.03, 0.024, 0.91]] + [
            4,
            3,
            4,
        ]
        if sunset == "day":
            from daylight import materials

            C = materials(info, V(c), n)
        all.append(
            (
                info,
                m,
                np.column_stack([C.clip(0, 255), np.full(len(C), 255)]).astype("uint8"),
            )
        )
    return all, raster()


def art(cam, t, sunset=False):
    models, lib = prepare(sunset)
    buf = np.zeros((H * 2, W * 2, 4), "uint8")
    geo = []
    colors = []
    for info, m, col in models:
        x, y, z, a, s, p = trans(info, t)
        if p < 0.001:
            continue
        geo.append(m * [s, s, p] + [x, y, z])
        colors.append(col)
    if not geo:
        return buf[::2, ::2].copy()
    pts = np.concatenate(geo)
    xy, d = project(cam, pts, W * 2)
    arr = np.concatenate([xy, d], axis=2).astype("f")
    colors = np.concatenate(colors)
    lib.draw(
        2 * W, 2 * H, len(arr), arr.ctypes.data, colors.ctypes.data, buf.ctypes.data
    )
    return cv2.resize(buf, (W, H), interpolation=cv2.INTER_AREA)


class Canvas:
    def __init__(self, img):
        self.b = np.ascontiguousarray(cv2.cvtColor(img, cv2.COLOR_RGB2RGBA))
        self.s = skia.Surface(self.b, colorType=skia.ColorType.kRGBA_8888_ColorType)
        self.c = self.s.getCanvas()

    def paint(self, color, w=0):
        paint = skia.Paint(AntiAlias=True)
        if type(color) == list:
            x, y, u, v, cols = color
            paint.setShader(
                skia.GradientShader.MakeLinear(
                    [(x, y), (u, v)], [int("ff" + j, 16) for j in cols]
                )
            )
        else:
            paint.setColor(int(("ff" if len(color) == 6 else "") + color, 16))
        if w > 0:
            paint.setStyle(skia.Paint.kStroke_Style)
            paint.setStrokeWidth(w)
            paint.setStrokeCap(skia.Paint.kRound_Cap)
        return paint

    def path(self, col, ps, w=0):
        p = skia.Path()
        p.moveTo(*ps[0])
        for q in ps[1:]:
            if len(q) == 2:
                p.lineTo(*q)
            elif len(q) == 4:
                p.quadTo(*q)
            else:
                p.cubicTo(*q)
        if not w:
            p.close()
        self.c.drawPath(p, self.paint(col, w))

    def oval(self, col, x, y, r, s, w=0):
        self.c.drawOval(
            skia.Rect.MakeXYWH(x - r, y - s, 2 * r, 2 * s), self.paint(col, w)
        )

    def output(self):
        return self.b[:, :, :3].copy()


def nib(C, xy, scale, ang, style):
    # Engraved gold nib, slit and barrel. Tip stays on the signed stroke.
    C.c.save()
    C.c.translate(*xy)
    C.c.rotate(ang)
    C.c.scale(scale, scale)
    P = C.path
    gold = ["784422", "ffda85", "fff9df", "df9a39", "9c5525", "efb15c", "fff1b1"]
    black = ["09131c", "162632", "3e5153", "192632", "081423", "080f19", "28434b"]
    if style == "a":
        gold = ["8b5426", "ffd78a", "fff4c9", "b37335", "edbc69"]
        black = ["0d2427", "324346", "0c1a21", "131e25"]
    P(
        [-22, 0, 22, 0, gold],
        [(0, 1), (-5, -19, -22, -55), (-18, -87), (18, -87), (22, -55), (4, -18, 0, 1)],
    )
    P("603824", [(0, 0), (0, -51)], 1)
    C.oval("271925", 0, -44, 2.7, 3.8)
    for s in [-1, 1]:
        P("774224", [(s * 4, -30), (s * 16, -61), (s * 10, -72)], 0.94)
        P("fff2b7", [(s * 5, -34), (s * 13, -56), (s * 8, -66)], 0.85)
    P("673322", [(0, -55), (-4, -61), (0, -67), (4, -61), (0, -55)], 1)
    P(
        [-31, 0, 31, 0, black],
        [
            (-23, -77),
            (-22, -123, -33, -187),
            (-39, -257),
            (-39, -1150),
            (39, -1150),
            (39, -257),
            (33, -187),
            (22, -123, 23, -77),
        ],
    )
    for y, r, h in [
        (-79, 25, 8),
        (-177, 33, 6),
        (-189, 34, 13),
        (-230, 38, 3),
        (-405, 40, 9),
    ]:
        P(
            [-r, 0, r, 0, gold],
            [(-r, y), (0, y + 8, r, y), (r, y - h), (0, y - h + 7, -r, y - h)],
        )
    P("b4ffedc7", [(-25, -388), (-25, -256), (-19, -239)], 2)
    P("88ddf4ef", [(-29, -227), (-29, -255), (-28, -717)], 1.8)
    C.oval("332637", 0, 0, 1.9, 2.7)
    C.c.restore()


def signing(img, cam, t, style):
    if t > 1.68:
        return img
    coords = V(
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
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(coords, axis=0), axis=-1) ** 0.7)]
    ps = CubicSpline(d / d[-1], coords)(np.linspace(0, 1, 350))
    tr = smooth(t, -0.014, 1.035)
    n = 2 + int(tr * 347)
    q = np.column_stack([ps[:n] + [-20.14, -6.44], np.zeros(n)])
    xy, z = project(cam, q)
    C = Canvas(img)
    scale = W * cam[2] / z[-1, 0] / 139
    for i in range(1, n):
        C.path("183967", [xy[i - 1], xy[i]], scale * (2.45 + 1.18 * sin(i * 0.225)))
    up = smooth(t, 1.01, 1.395)
    xy = project(cam, q[-1] + [16.4 * up, up * 3, 2.4 * up])[0]
    angle = 40 + 3 * cos(t * 5) + up * 16
    if t < 1.39:
        C.c.save()
        C.c.translate(*xy + [scale * (14 + up * 85), scale * 11])
        C.c.rotate(64)
        C.c.scale(scale, scale)
        C.path("303d1c0c", [(0, 0), (-35, -95), (-76, -1100), (41, -1100), (21, -95)])
        C.c.restore()
        blur = cv2.GaussianBlur(
            cv2.resize(C.output(), (W // 3, H // 3)), (0, 0), max(1, scale * 4)
        )
        s = C.output()

        # keep the ink sharp
        if t < 1.32:
            a = np.zeros((H, W), np.uint8)
            cv2.line(
                a,
                tuple(xy.astype(int)),
                tuple((xy + V([850, -350]) * scale).astype(int)),
                124,
                int(scale * 53 + 2),
            )
            a = cv2.GaussianBlur(
                cv2.resize(a, (W // 4, H // 4)), (0, 0), max(1, scale * 6)
            )
            a = cv2.resize(a, (W, H))[:, :, None] / 255.0
            C = Canvas((s * (1 - a) + cv2.resize(blur, (W, H)) * a).astype("uint8"))
        nib(C, xy, scale, angle, style)
    return C.output()
