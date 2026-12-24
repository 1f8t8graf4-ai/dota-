"""Original 3D portrait study. Sculpted surfaces, projected ink and a painted office."""

import math, sys
from functools import lru_cache
import numpy as np
from scipy.interpolate import PchipInterpolator
from canvas import Canvas, raster, cv2, root, skia, smooth

W, H = 720, 1280
V = np.array
cv2.setNumThreads(1)


def spline(points):
    return PchipInterpolator(*np.array(points).T)


# Horizontal skull sections, running from the crown down to the chin.
width = spline(
    [
        (-166, 1),
        (-152, 58),
        (-124, 103),
        (-93, 122),
        (-62, 126),
        (-8, 123),
        (29, 125),
        (68, 120),
        (107, 110),
        (128, 99),
        (152, 75),
        (174, 42),
        (180, 1),
    ]
)
depth = spline(
    [
        (-166, 0),
        (-147, 67),
        (-118, 102),
        (-73, 121),
        (-31, 120),
        (-17, 121),
        (2, 110),
        (38, 116),
        (74, 113),
        (103, 107),
        (125, 98),
        (149, 86),
        (173, 48),
        (180, 0),
    ]
)
center = spline(
    [
        (-166, -10),
        (-30, -4),
        (42, -2),
        (88, 0),
        (120, 7),
        (151, 29),
        (173, 58),
        (180, 87),
    ]
)


def gauss(x, c, s):
    return np.exp(-(((x - c) / s) ** 2))


def relief(x, y):
    a = abs(x)
    return (
        9 * gauss(a, 51, 39) * gauss(y, -22, 13)
        - 13 * gauss(a, 50, 31) * gauss(y, 3, 18)
        + 10 * gauss(a, 70, 29) * gauss(y, 37, 22)
        - 6 * gauss(a, 80, 24) * gauss(y, 81, 28)
        + 7 * gauss(x, 0, 45) * gauss(y, 89, 29)
        + 13 * gauss(x, 0, 41) * gauss(y, 144, 21)
        - 4 * gauss(x, 0, 37) * gauss(y, 122, 10)
        + 19 * gauss(x, 0, 14) * gauss(y, 24, 43)
        + 31 * gauss(x, 0, 17) * gauss(y, 52, 16)
        + 16 * gauss(a, 20, 11) * gauss(y, 58, 10)
        - 3 * gauss(a, 31 + 0.48 * (y - 62), 6) * gauss(y, 78, 23)
    )


def front(x, y):
    a = x / np.maximum(width(y), 1)
    return center(y) + depth(y) * np.maximum(0, 1 - a * a) ** 0.36 + relief(x, y)


def surface(a, y):
    x = width(y) * np.sin(a)
    c = np.cos(a)
    z = (
        center(y)
        + depth(y) * np.sign(c) * abs(c) ** 0.72
        + relief(x, y) * np.clip(4 * c, 0, 1)
    )
    return np.stack((x, y, z), axis=-1)


def hairline(a):
    s = abs(a)
    return (
        -101
        + 15 * np.cos(a * 2)
        + 20 * gauss(s, 0.89, 0.26)
        + 48 * gauss(s, 1.27, 0.21)
        + 117 * np.clip((s - 0.94) / 0.48, 0, 1) ** 1.2
        + 57 * np.clip((s - 1.68) / 0.65, 0, 1)
        + 9 * np.sin(4 * a) * gauss(a, 0, 0.84)
    )


def hair(a, v):
    y = hairline(a) * (1 - v) - 165.99 * v
    p = surface(a, y)
    wave = gauss(a, 0.21, 0.67) * np.sin(np.pi * v)
    p[..., 0] *= 1.028 + 0.04 * v
    p[..., 1] -= 4 + 13 * v + 14 * wave + 7 * gauss(a, -0.42, 0.42) * np.sin(np.pi * v)
    p[..., 2] += np.cos(a) * (5 + 16 * wave) * (1 - v)
    return p


def triangulate(p, kind):
    rows, cols = p.shape[:2]
    grid = np.arange(rows * cols).reshape(rows, cols)[:-1, :-1].ravel()
    idx = (grid[:, None] + V([0, 1, cols, 1, cols + 1, cols])).reshape(-1, 3)
    flat = p.reshape(-1, 3)
    dy, dx = np.gradient(p, axis=(0, 1))
    n = np.cross(dx, dy).reshape(-1, 3)
    n /= np.maximum(1e-8, np.linalg.norm(n, axis=1, keepdims=True))
    return flat, idx, n, kind


@lru_cache(None)
def meshes():
    a, y = np.meshgrid(
        np.linspace(-np.pi, np.pi, 210), np.linspace(-165.99, 179.99, 184)
    )
    A, v = np.meshgrid(np.linspace(-np.pi, np.pi, 190), np.linspace(1.0, 0.0, 56))
    return [triangulate(surface(a, y), "skin"), triangulate(hair(A, v), "hair")]


def rgb(s):
    return np.array(tuple(bytes.fromhex(s)), dtype="f")


def ramp(vals, stops):
    return np.stack(
        [
            np.interp(vals, [s for s, c in stops], [rgb(c)[i] for s, c in stops])
            for i in range(3)
        ],
        axis=-1,
    )


class Head:
    def __init__(self, t):
        self.t = t
        turn = smooth(t, 0.31, 1.23)
        self.look = smooth(t, 0.18, 0.4)
        self.raise_brow = smooth(t, 1.03, 1.52) - 0.62 * smooth(t, 1.66, 2.24)
        self.blink = 1 - (smooth(t, 0.395, 0.461) - smooth(t, 0.505, 0.61))
        self.drop = smooth(t, 1.84, 2.59)
        yaw = 0.475 - 0.595 * turn + 0.065 * self.drop
        pitch = -0.11 + 0.178 * turn - 0.076 * self.drop
        roll = 0.04 - 0.1 * turn + 0.026 * self.drop
        self.yaw = yaw
        self.turn = turn
        c, s = math.cos, math.sin
        self.R = (
            V([[c(roll), -s(roll), 0], [s(roll), c(roll), 0], [0, 0, 1]])
            @ V([[1, 0, 0], [0, c(pitch), -s(pitch)], [0, s(pitch), c(pitch)]])
            @ V([[c(yaw), 0, s(yaw)], [0, 1, 0], [-s(yaw), 0, c(yaw)]])
        )
        self.origin = V(
            [368 - 22 * turn + 8 * self.drop, 521 - 11 * turn + 6 * self.drop]
        )
        self.scale = 1.53 + 0.12 * smooth(t, 0, 2.75)

    def project(self, p):
        p = np.asarray(p) @ self.R.T
        z = 1190 - p[..., 2:]
        return np.concatenate(
            [self.origin + p[..., :2] * self.scale * 1190 / z, z], axis=-1
        )

    def xy(self, x, y):
        return tuple(self.project([x, y, front(x, y)])[:2])

    def mesh(self, background):
        geo = []
        colors = []
        for points, idx, n, kind in meshes():
            nn = n @ self.R.T
            xyz = points
            x, y, z = xyz.T
            d = nn @ V([0.78, -0.46, 0.42])
            if kind == "skin":
                d -= 0.19 * gauss(abs(x), 51, 33) * gauss(y, 4, 19)
                col = ramp(
                    d,
                    [
                        (-1, "523c4d"),
                        (-0.24, "805560"),
                        (-0.19, "a86762"),
                        (0.19, "bb7d70"),
                        (0.22, "da9780"),
                        (0.52, "e7aa8b"),
                        (0.56, "f1bc96"),
                        (0.9, "ffdab2"),
                    ],
                )
                beard = np.clip((y - 86 + abs(x) * 0.24) / 42, 0, 1) * 0.19
                col = col * (1 - beard[:, None]) + rgb("594760") * beard[:, None]
            else:
                col = ramp(
                    d,
                    [
                        (-1, "1f2031"),
                        (-0.2, "302735"),
                        (0, "433440"),
                        (0.03, "584342"),
                        (0.52, "73574b"),
                        (0.56, "977665"),
                        (1, "b29276"),
                    ],
                )
            rim = np.clip((-nn[:, 0] - 0.82) * 6, 0, 1) * np.clip(
                1 - nn[:, 2] * 1.6, 0, 1
            )
            col += (rgb("97bcd6") - col) * rim[:, None] * 0.83
            geo.append(self.project(points)[idx])
            colors.append(col[idx].reshape(-1, 3))
        arr = np.concatenate(geo).astype("f")
        arr[:, :, :2] *= 2
        cols = np.concatenate(colors)
        pal = np.column_stack([cols.clip(0, 255), np.full(len(cols), 255)]).astype(
            "uint8"
        )
        buf = np.zeros((H * 2, W * 2, 4), "uint8")
        lib = raster()
        lib.portrait.argtypes = lib.draw.argtypes
        lib.portrait(
            2 * W, 2 * H, len(arr), arr.ctypes.data, pal.ctypes.data, buf.ctypes.data
        )
        buf = cv2.resize(buf, (W, H), interpolation=cv2.INTER_AREA)
        return cv2.add(
            buf[:, :, :3],
            cv2.multiply(
                background,
                cv2.cvtColor(255 - buf[:, :, 3], cv2.COLOR_GRAY2RGB),
                scale=1 / 255,
            ),
        )

    def ink(self, C):
        def path(col, ps, w=0):
            C.path(
                col,
                [sum((self.xy(x, y) for x, y in zip(p[::2], p[1::2])), ()) for p in ps],
                w * self.scale,
            )

        for side in (-1, 1):

            def eye(col, ps, w=0):
                path(
                    col,
                    [
                        tuple(x * side if j % 2 == 0 else x for j, x in enumerate(p))
                        for p in ps
                    ],
                    w,
                )

            lift = self.raise_brow * (6 if side == 1 else 1.4)
            eye(
                "50333145",
                [
                    (16, -7),
                    (33, -23 - lift, 67, -25 - lift, 89, -10),
                    (76, 6, 65, 13, 38, 10),
                    (25, 9),
                ],
            )
            eye("49383145", [(20, 9), (43, 20, 64, 15, 80, 5), (67, 26, 38, 23, 20, 9)])
            eye("503e3b46", [(26, 15), (41, 23, 60, 21, 70, 16)], 0.88)
            eye("512e2c36", [(25, -20), (13, -28, 18, -40)], 1.25)
            eye(
                "382930",
                [
                    (17, -18),
                    (29, -21 - lift, 52, -31 - lift, 71, -27 - lift),
                    (84, -24 - lift, 92, -17, 93, -14),
                    (77, -19, 55, -19 - lift, 36, -13 - lift),
                    (21, -13),
                ],
            )
            for j in range(5):
                eye(
                    "946c5c",
                    [
                        (23 + j * 7, -18 - lift - j * 0.83),
                        (35 + j * 6, -23 - lift - j * 0.72),
                    ],
                    0.62,
                )
            opening = self.blink * (1 - 0.18 * self.drop)
            if opening < 0.03:
                eye("462e36", [(23, 5), (37, 10, 57, 11, 78, 2), (55, 7, 39, 7, 23, 5)])
                eye("875054", [(26, 1), (47, 5, 59, 3, 73, -2)], 0.92)
                continue
            top = 4 - 10.3 * opening
            bottom = 4 + 8 * opening
            outline = [
                (23, 5),
                (34, top, 55, top - 3 * opening, 76, 2),
                (61, bottom, 40, bottom, 23, 5),
            ]
            eye("eadfcd" if side > 0 else "cec2bc", outline)
            clip = skia.Path()
            clip.moveTo(*self.xy(23 * side, 5))
            for seg in outline[1:]:
                clip.cubicTo(
                    *sum(
                        (self.xy(side * x, y) for x, y in zip(seg[::2], seg[1::2])), ()
                    )
                )
            C.c.save()
            C.c.clipPath(clip, doAntiAlias=True)
            gaze = (
                7 * (1 - self.look)
                - 5 * self.look
                + 7 * self.turn
                - 3.5 * smooth(self.t, 1.95, 2.4)
            )
            cx, cy = self.xy(
                48.7 * side + gaze, 2.2 + 2.1 * (1 - self.look) + self.drop * 2.2
            )
            r = 10.9 * self.scale
            C.oval("231f2b", cx, cy, r * 0.96, r)
            C.oval("6c7065", cx, cy + 1, r * 0.78, r * 0.78)
            C.oval("191824", cx, cy, r * 0.52, r * 0.58)
            C.oval("fffaea", cx + r * 0.27, cy - r * 0.32, r * 0.18, r * 0.16)
            C.oval("b3dae6", cx - r * 0.37, cy + r * 0.26, r * 0.07, r * 0.07)
            C.c.restore()
            eye(
                "4b2f36",
                [
                    (23, 5),
                    (34, top - 3, 55, top - 6 * opening, 76, 2),
                    (81, 1),
                    (70, 5),
                    (54, top, 33, top + 1, 23, 5),
                ],
            )
            eye(
                "58363a",
                [(27, 7), (46, 4 + 10 * opening, 63, 4 + 7 * opening, 75, 3)],
                0.89,
            )
            eye(
                "774644",
                [(23, top - 2), (36, top - 8, 58, top - 11, 75, top - 4)],
                1.12,
            )
            eye("7c493c4b", [(81, 6), (90, 5, 96, 7)], 0.81)
            eye(
                "5f7c4439",
                [(33, 63), (47, 71, 55, 85, 54, 93), (49, 80, 44, 74, 33, 63)],
            )
            eye(
                "93472932", [(5, 65), (14, 56, 22, 55, 25, 61), (18, 60, 14, 66, 5, 65)]
            )
        path("80503f44", [(-14, 62), (-1, 66, 6, 65, 13, 62), (4, 72, -5, 72, -14, 62)])
        path("8dffe2c1", [(6, 7), (10, 32, 8, 35, 12, 48), (4, 53, 0, 50, 5, 39)])
        path("a0ffebc4", [(-6, 53), (0, 49, 7, 50, 9, 53), (1, 52, -3, 56, -6, 53)])
        path("644e3741", [(-14, 75), (-4, 77, 5, 77, 14, 72)], 0.86)
        sm = 4.8 * self.raise_brow
        path(
            "a8514048",
            [
                (-42, 96),
                (-31, 95, -5, 87, -1, 90),
                (4, 88, 24, 92, 42, 94 - sm),
                (17, 100, -13, 102, -42, 96),
            ],
        )
        path(
            "a0c37f70",
            [(-39, 96), (-23, 107, 14, 110, 40, 94 - sm), (16, 100, -20, 96, -39, 96)],
        )
        path(
            "422631",
            [
                (-43, 96),
                (-32, 94, -8, 95, 0, 95),
                (20, 95, 29, 95, 42, 93 - sm),
                (38, 97 - sm, 11, 98, -2, 97),
                (-20, 97, -33, 95, -43, 96),
            ],
        )
        path(
            "82683d42",
            [(-24, 108), (-9, 113, 9, 114, 24, 107), (-1, 111, -11, 110, -24, 108)],
        )
        path("76ffdcaf", [(-14, 102), (-6, 104, 10, 104, 17, 101)], 1.3)
        for j in range(2):
            path(
                "4378413b",
                [
                    (-50 + 10 * j, -46 - 12 * j),
                    (0, -51 - 12 * j, 19, -47 - 12 * j, 56 - 8 * j, -51 - 12 * j),
                ],
                0.9,
            )
        for j in range(38):
            a = -1.23 + j * 0.069
            fade = 1 - smooth(abs(a + self.yaw), 1.08, 1.33)
            if not fade:
                continue
            strand = []
            for v in np.linspace(0.02, 0.81 + 0.12 * math.sin(3 * j), 18):
                p = hair(a - 0.49 * math.sin(v * 2) + 0.18 * v, v)
                strand.append(tuple(self.project(p)[:2]))
            color = ["7864534b", "659b7c63", "80382935", "84664e44", "8fd2b595"][j % 5]
            C.path(
                f"{int(int(color[:2], 16) * fade):02x}" + color[2:],
                strand,
                1.12 + (j % 3) * 0.62,
            )

    def ears(self, C):
        for s in [-1, 1]:
            x, y = self.project([s * 118, 28, 2])[:2]
            C.c.save()
            C.c.translate(x, y)
            C.c.scale(s * self.scale, self.scale)
            C.path(
                "dd9b79" if s > 0 else "a8685d",
                [
                    (-12, -19),
                    (21, -61, 34, -31, 28, -5),
                    (26, 16, 16, 40, 2, 41),
                    (-15, 37),
                ],
            )
            C.path(
                "884842",
                [(2, -17), (20, -44, 27, -26, 20, -7), (12, -11, 14, 19, 4, 22)],
            )
            C.path("c18068", [(6, 13), (6, -14, 20, -12, 16, 1), (8, 1, 16, 13, 6, 13)])
            C.c.restore()


@lru_cache(None)
def office():
    rng = np.random.default_rng(92)
    c = Canvas(np.zeros((H, W, 3), "uint8"))

    def rect(color, x, y, w, h):
        c.path(color, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)])

    rect([0, 0, 0, 780, ["4c789d", "a2c6d6", "f9e3ce"]], 0, 0, W, H)
    for x, y, w in [
        (0, 67, 182),
        (176, 230, 102),
        (502, 108, 102),
        (590, 39, 132),
        (60, 340, 223),
        (491, 351, 192),
    ]:
        rect([x, y, x, 880, ["41657e", "adc9d1"]], x, y, w, 870)
        for k in range(23):
            rect("83324b61", x, y + 30 * k, w, 4)
            for j in range(w // 19):
                rect(
                    rng.choice(["6b7baabe", "8a1b3d56", "80fde4ba", "993e5e77"]),
                    x + 19 * j,
                    y + k * 30 + 6,
                    16,
                    19,
                )
    for x in [46, 552]:
        rect("182638", x, 0, 23, 1280)
        rect("94745a", x + 23, 0, 4, 1280)
    rect("172332", 0, 163, 720, 20)
    rect("efc58a", 0, 182, 720, 3)
    c = Canvas(cv2.GaussianBlur(c.output(), (0, 0), 7))
    for j, col in enumerate(["161721", "84503e", "392932", "563636", "2f252c"]):
        k = j * 5
        c.c.drawRoundRect(
            skia.Rect.MakeLTRB(74 + k, 200 + k, 653 - k, 1280), 56, 59, c.paint(col)
        )
    for x in (100, 621):
        c.path("ae684f", [(x, 286), (x, 963)], 2)
        for y in range(290, 1100, 42):
            c.oval("bd8654", x + 6, y, 3.8, 4)
    for y in (237, 545, 863):
        c.c.drawRoundRect(
            skia.Rect.MakeXYWH(111, y, 504, 301),
            31,
            24,
            c.paint([0, y, 0, y + 294, ["65463e", "412c31", "31232d", "211f2a"]]),
        )
    return cv2.GaussianBlur(c.output(), (0, 0), 3)


def jacket(c, h):
    c.c.save()
    lean = smooth(h.t, 0.58, 1.63) - 0.38 * smooth(h.t, 1.85, 2.7)
    c.c.translate(358 - 8 * lean, 528 + 4 * math.cos(h.t * 2) - 4 * lean)
    c.c.rotate(-1.3 * lean)
    c.c.scale(1 + 0.027 * lean, 1 + 0.027 * lean)
    c.c.scale(1.59, 1.59)
    P = c.path
    P(
        [0, 195, 0, 484, ["344256", "111623"]],
        [
            (-315, 565),
            (-294, 278, -291, 243, -245, 228),
            (-84, 151),
            (82, 151),
            (258, 221),
            (334, 296, 331, 463, 328, 539),
        ],
    )
    P("121b2c", [(-254, 230), (-212, 232, -203, 353, -186, 486), (-316, 488)])
    P("49586b", [(91, 160), (274, 226), (200, 241), (167, 263), (156, 248)])
    P("85504a", [(-79, 73), (75, 64), (84, 200), (0, 241), (-80, 199)])
    P("503240", [(-84, 125), (57, 100), (69, 179), (-17, 220), (-82, 173)])
    P(
        [0, 162, 20, 409, ["fcf6ec", "9eb4c9", "5c7190"]],
        [
            (-117, 189),
            (-77, 157),
            (-64, 176),
            (0, 208),
            (81, 152),
            (118, 180),
            (8, 436),
        ],
    )
    P("364658", [(-32, 210), (0, 201), (32, 210), (16, 254), (-12, 253)])
    P(
        [0, 226, 52, 237, ["192b45", "3a5675", "162339"]],
        [(-15, 249), (17, 249), (25, 443), (-26, 443)],
    )
    for j in range(7):
        y = 271 + j * 21
        P("b2c8ce", [(-15 - j * 0.5, y), (17 + j * 0.48, y - 14)], 1.9)
    P("aec2d1", [(-83, 144), (0, 205), (-47, 250), (-113, 196)])
    P("f6f1e7", [(82, 144), (0, 205), (49, 245), (124, 187)])
    for sign in (-1, 1):
        c.c.save()
        c.c.scale(sign, 1)
        P(
            "27364a" if sign < 0 else "3b4d60",
            [(86, 147), (158, 190), (126, 221), (159, 226), (0, 466), (41, 323)],
        )
        P("758496", [(86, 147), (155, 190), (122, 222), (152, 228), (12, 440)], 1.3)
        P("182739", [(86, 147), (37, 339), (0, 458), (8, 402)])
        c.c.restore()
    P("1e293c", [(136, 337), (223, 327), (223, 337), (136, 347)])
    P("c3cdd0", [(141, 336), (158, 322), (167, 329), (190, 315), (218, 327)])
    P("141e30", [(136, 337), (223, 327), (223, 333), (136, 343)])
    c.c.restore()


grain = np.random.default_rng(8).normal(0, 1.9, (H, W, 1)).astype("f")


def frame(i):
    h = Head(i / 30)
    c = Canvas(office())
    jacket(c, h)
    h.ears(c)
    c = Canvas(h.mesh(c.output()))
    h.ink(c)
    im = c.output().astype("f")
    im += grain
    cv2.imwrite(
        f"{root}/boss/{i:03d}.jpg", np.uint8(im.clip(0, 255))[:, :, ::-1], [1, 98]
    )


if __name__ == "__main__":
    for i in map(int, sys.argv[1:]):
        frame(i)
