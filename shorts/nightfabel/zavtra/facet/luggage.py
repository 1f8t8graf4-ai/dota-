"""Facet, shots 54–173. Run this file separately to render the rear bench."""

import os
import sys
from pathlib import Path
from math import pi, sin, cos
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "overnight"))
import cabin as c
import engine

work = Path(os.environ["DUET"])
lin = np.linspace


def prop():
    # Entirely fictional engraving, composed at the aspect ratio of the paper.
    im = Image.new("RGB", (1024, 448), "#e8ead1")
    d = ImageDraw.Draw(im)
    ink, green, mid, light = "#1c342f", "#326752", "#697f69", "#c5d0af"

    def label(x, y, msg, size, color=ink):
        font = ImageFont.truetype("timesbd.ttf", size)
        d.text((x, y), msg, font=font, fill=color, anchor="mm")

    for y in range(31, 425, 5):
        d.line(
            [
                (x, y + 5 * sin(x * 0.05 + y * 0.07) + 4 * cos(x * 0.11 - y * 0.03))
                for x in range(32, 994, 3)
            ],
            light,
            2,
        )
    for k in (14, 19, 25, 32, 38):
        d.rectangle(
            (k, k, 1023 - k, 447 - k),
            outline=ink if k == 19 else green,
            width=4 if k == 19 else 2,
        )
    # Rosette fields, ornamental rails and a split masthead.
    for y in (31, 414):
        for j in range(6):
            d.line([(x, y + 6 * sin(x * 0.13 + j * 0.43)) for x in range(36, 990, 2)], green)
    for x in (43, 980):
        for j in range(8):
            d.line([(x + 7 * sin(y * 0.17 + j * 0.4), y) for y in range(36, 413)], green)
    for j in range(24):
        d.arc((647 + j, 136, 955 - j, 295), 0, 360, mid)
        d.arc((56 + j, 143, 275 - j, 295), 0, 360, mid)
    for x, y, r in [(121, 217, 58), (787, 219, 66), (93, 75, 60), (93, 373, 60), (930, 75, 60)]:
        for j in range(10):
            d.line(
                [
                    (
                        x + (r + 9 * sin(22 * t + j * 0.34)) * cos(t),
                        y + (r + 8 * sin(22 * t + j * 0.34)) * sin(t),
                    )
                    for t in lin(0, 2 * pi, 520)
                ],
                green,
                2,
            )
        d.ellipse((x - r + 6, y - r + 6, x + r - 6, y + r - 6), fill=green, outline=ink, width=4)
        label(
            x, y - 3, "100" if y != 217 and y != 219 else "$", 52 if y != 219 else 80, "#edf0d6"
        )
    label(389, 55, "N I G H T F A B E L", 30)
    label(747, 55, "P I C T U R E S", 26)
    label(399, 389, "ONE HUNDRED", 36)
    label(719, 389, "DOLLARS", 31)
    label(237, 114, "NF 071532", 25, green)
    label(243, 323, "PROP", 30, green)
    label(916, 189, "NF", 31, green)
    label(919, 230, "7", 38)
    label(764, 316, "STAGE MONEY", 28, green)
    label(898, 364, "100", 106, "#ac6125")
    label(739, 112, "THE RESERVE", 28)
    for i in range(8):
        d.ellipse(
            (305 + i * 4, 68 + i * 3, 590 - i * 4, 375 - i * 3), fill=light, outline=ink, width=2
        )
    for x in range(354, 545, 5):
        h = 118 * (1 - ((x - 449) / 105) ** 2) ** 0.5
        d.arc((x - 23, 220 - h, x + 15, 220 + h), 270, 450, mid, 2)

    def poly(pts, color):
        d.polygon(pts, fill=color, outline=ink, width=2)

    poly(
        [
            (341, 297),
            (383, 268),
            (401, 246),
            (389, 204),
            (390, 155),
            (416, 114),
            (458, 109),
            (494, 132),
            (504, 180),
            (495, 237),
            (510, 271),
            (555, 300),
            (513, 339),
            (457, 354),
            (400, 344),
        ],
        ink,
    )
    poly([(411, 233), (473, 244), (489, 280), (438, 339), (402, 271)], "#ece9cc")
    poly(
        [
            (407, 158),
            (427, 131),
            (467, 137),
            (486, 160),
            (481, 191),
            (490, 211),
            (480, 217),
            (473, 243),
            (450, 259),
            (423, 244),
            (414, 222),
            (401, 217),
            (398, 195),
            (409, 198),
        ],
        "#d9ddbf",
    )
    poly(
        [
            (416, 172),
            (433, 147),
            (422, 184),
            (432, 203),
            (427, 214),
            (448, 244),
            (470, 241),
            (450, 258),
            (419, 239),
            (410, 201),
        ],
        mid,
    )
    for j in range(10):
        d.arc((372 + j, 114 + j * 2, 471 + j, 261 - j), 106, 280, mid, 2)
        d.arc((423 + j, 113 + j, 501 - j, 242 - j), 270, 369, mid, 2)
        d.line((446 + j * 2, 213, 440 + j * 2, 221), mid, 1)
    for j in range(16):
        d.arc((375 - j, 114 + j * 4, 460 - j, 242 + j * 2), 100, 260, light, 2)
        d.arc((381 - j * 3, 266 + j * 3, 430 + j, 356 + j), 216, 306, mid, 2)
        d.line((508 + j * 2, 287 + j, 468 + j * 2, 338 - j), mid, 2)
        d.line((419, 202 + j * 2, 430 + j, 199 + j * 3), ink, 1)
    for x in [439, 473]:
        d.line((x - 13, 182, x, 178, x + 9, 182), ink, 5)
        d.line((x - 9, 189, x, 186, x + 7, 189), ink, 3)
        d.ellipse((x - 3, 185, x + 3, 192), ink)
        d.arc((x - 9, 187, x + 8, 197), 5, 163, mid, 2)
    d.line((461, 185, 468, 210, 455, 212, 451, 209), ink, 3)
    d.line((443, 227, 457, 224, 475, 226), ink, 3)
    d.line((450, 231, 468, 232), mid, 2)
    for j in range(5):
        d.arc((431, 149 + j * 5, 475, 162 + j * 4), 197, 342, mid, 1)
        d.line((414, 265 + j * 8, 465, 272 + j * 6), mid, 2)
    d.rectangle((600, 22, 624, 426), "#48778b")
    for j in range(29):
        d.line((601, 28 + j * 14, 623, 35 + j * 14), "#86a99f", 3)
    return im


def bundle(m, center, rot, seed):
    m.m = c.tr(center, rot)
    band = -0.041 + 0.005 * sin(4 * seed)

    def paper(x, z, h):
        u = x - band
        curve = (0.27 + 0.18 * cos(seed)) * u**2 + 0.0021 * np.sin(x * 37 + seed) * z / 0.034
        return np.stack(np.broadcast_arrays(x, h + curve, z), -1)

    x, z = np.meshgrid(lin(-0.078, 0.078, 25), lin(-0.034, 0.034, 8))
    # Slightly deckled edges and curved sheets, with the binding under tension.
    for a, b in [(x[0], z[0]), (x[-1], z[-1]), (x[:, 0], z[:, 0]), (x[:, -1], z[:, -1])]:
        v = lin(-1, 1, 25)[:, None]
        ripple = 0.00048 * np.sin(v * 28 + seed)
        m.grid(
            paper(a + ripple, b + ripple * 0.6, v * 0.009),
            c.col("aca991") * (0.87 + 0.11 * v + 0.19 * np.cos(v * 9 * pi + seed))[:, :, None],
            4,
        )
    m.grid(paper(x, z, -0.009), "9a9d83", 4)
    uv = np.stack((0.5 + x / 0.157, 0.5 + z / 0.0686), -1)
    if seed in (23, 26):
        uv = 1 - uv
    m.grid(paper(x, z, 0.00912), "b7baa4", 4, uv=uv)
    # A few untrimmed leaves slip out from the fore edge.
    for j in range(3):
        q = x[:2, 10:] + 0.0007 * np.sin(seed + j * 5)
        w = z[:2, 10:] + 0.058 + 0.00075 * j
        m.grid(paper(q, w, 0.004 + j * 0.0015), "848574", 4)
    for j, (offset, w, col) in enumerate(
        [(0, 0.022, "c6a674"), (-0.008, 0.0015, "873623"), (0.008, 0.0015, "873623")]
    ):
        xx = lin(band + offset - w / 2, band + offset + w / 2, 6)
        top = 0.00960 + j * 0.00018
        m.grid(paper(xx, np.array([-0.0347, 0.0347])[:, None], top), col, 4)
        for side in (-1, 1):
            m.grid(
                paper(xx, side * (0.0347 + 0.00008 * j), np.array([-0.009, top])[:, None]), col, 4
            )
    m.m = c.tr()


def pile(m):
    rng = np.random.default_rng(42)
    n = 0
    for j in (-1, 0, 1):
        for i in (-1, 0, 1):
            for k in range([[2, 3, 2], [3, 3, 3], [2, 2, 2]][j + 1][i + 1]):
                bundle(
                    m,
                    (
                        i * 0.162 + rng.normal() * 0.003,
                        0.147 + 0.019 * k + 0.003 * cos(i + 4 * j),
                        j * 0.070,
                    ),
                    (0.06 * rng.normal(), 0.085 * rng.normal(), 0.04 * rng.normal()),
                    n,
                )
                n += 1
    for p, r in [
        ((-0.165, 0.190, -0.047), (0.16, 0.19, -0.12)),
        ((0.150, 0.198, 0.049), (0.125, -0.26, 0.095)),
        ((-0.127, 0.196, 0.059), (0.14, -0.27, 0.09)),
        ((0.060, 0.202, -0.054), (0.06, 0.40, -0.04)),
        ((-0.030, 0.216, 0.032), (0.125, -0.51, 0.055)),
        ((0.170, 0.219, -0.027), (0.095, 0.28, -0.075)),
        ((-0.129, 0.218, -0.008), (0.165, 0.43, 0.09)),
        ((0.008, 0.235, -0.004), (0.095, -0.22, 0.015)),
    ]:
        bundle(m, p, r, n)
        n += 1


# Pattern coordinates: x runs along the bag, v goes from foot to zipper.
def hide(x, v, s):
    x, v = np.broadcast_arrays(x, v)
    u = x / 0.294
    end = u**6
    top = (
        0.177
        + 0.026 * (s < 0)
        + 0.064 * end
        + 0.008 * np.sin(18 * x + 0.6 * s)
        + 0.007 * np.cos(31 * x)
    )
    y = 0.008 + top * v
    z = 0.136 + 0.012 * np.sin(pi * v) - 0.020 * np.exp(-22 * v)
    z -= end * (0.028 + 0.083 * v**4)
    z += 0.010 * np.sin(x * 22 + s) * v**3
    # Tension folds follow the pull of each handle and the gussets.
    for sign in (-1, 1):
        a = (x - sign * 0.156) * sign
        for offset, amp, slope in [(0.72, 0.006, 2.4), (0.28, 0.005, -1.7), (0.50, 0.003, 1.3)]:
            k = (v - offset + a * slope) / 0.085
            z += amp * k * np.exp(-k * k * 0.55 - (a / 0.105) ** 2) * 2
    z += 0.002 * np.sin(12 * v + x * 26) * np.sin(x * 34 + s)
    return np.stack((x * (0.96 + 0.043 * np.sin(v * 2.7) + 0.032 * v**6), y, s * z), -1)


def seams(m, p, color="d8a66a", radius=0.00052):
    # Dash spacing measured along the actual curve.
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    a = np.arange(0.001, d[-1] - 0.003, 0.005)
    points = np.stack([np.interp(np.c_[a, a + 0.003], d, q) for q in p.T], -1)
    for pair in points:
        m.tube(pair, radius, color, 2, 4)


def weekender():
    m = c.Mesh()
    x = lin(-0.294, 0.294, 165)
    v = lin(0, 1, 69)[:, None]
    gold = "c7904b"
    for s in (-1, 1):
        wall = hide(x, v, s)
        m.grid(
            wall,
            c.col("854327") * (0.77 + 0.22 * v + 0.07 * np.cos(25 * x + 6 * v))[..., None],
            1,
        )
        m.grid(wall * [1, 0.987, 0.951], "2a1818", 2)
        for t in (0, 0.145, 0.912, 1):
            m.tube(
                hide(x, t, s) + [0, 0, s * 0.001], 0.0032 if t != 0.912 else 0.0012, "421d15", 1
            )
        for a, b, color in [(0, 0.145, "401e18"), (0.912, 1, "562916")]:
            m.grid(hide(x, lin(a, b, 13)[:, None], s) + [0, 0, s * 0.0016], color, 1)
        for t in (0.125, 0.943):
            seams(m, hide(x, t, s) + [0, 0, s * 0.0025])
        rim = hide(x, 1, s)
        m.tube(rim + [0, 0.001, -s * 0.0035], 0.0016, "996133", 3)
        for k, p in enumerate(rim):
            m.box(p + [0, 0.002, -s * 0.004], (0.00225, 0.0037, 0.005), gold, 3)
        for a in (-0.156, 0.156):
            # Sewn reinforcements wrap the body, ending in turned leather tabs.
            def strap(y, f):
                return hide(a + y, f, s) + [0, 0, s * 0.0044]

            t = lin(0.015, 0.81, 64)
            m.grid(strap(lin(-0.020, 0.020, 15), t[:, None]), "4a2016", 1)
            for sign in (-1, 1):
                m.tube(strap(0.020 * sign, t), 0.002, "351714", 1)
                seams(m, strap(0.016 * sign, t) + [0, 0, 0.001 * s], "ca8551")
            p = strap(0, 0.81)
            m.box(p, (0.033, 0.015, 0.013), "481e11", 1, 0.005)
            arc = lin(0, 2 * pi, 54)
            ring = p + np.stack(
                [
                    0.021 * c.signed(np.cos(arc), 0.56),
                    0.014 + 0.016 * c.signed(np.sin(arc), 0.56),
                    0.002 * s * np.sin(arc),
                ],
                -1,
            )
            m.tube(ring, 0.003, gold, 3, 12)
            for h in (0.24, 0.675, 0.745):
                b = strap(0, h)
                m.tube(
                    [b, b + [0, 0, 0.0025 * s], b + [0, 0, 0.0036 * s], b + [0, 0, 0.004 * s]],
                    [0.004, 0.004, 0.003, 0.0001],
                    gold,
                    3,
                    12,
                )
        # Sculpted end gusset under a rolled welt with inset stitch line.
        a = 0.294 * s
        left, right = [hide(a, v[:, 0], j) for j in (-1, 1)]
        k = lin(-1, 1, 65)[None, :]
        p = left[:, None, :] + (right - left)[:, None, :] * (1 + k[..., None]) * 0.5
        p[:, :, 0] += (
            s
            * (1 - k * k)
            * (0.016 * np.sin(pi * v) - 0.009 * v**4 + 0.005 * np.cos(7 * k + 3 * v) * v)
        )
        p[:, :, 1] += 0.008 * (1 - k * k) * v**4
        m.grid(p, "68301f", 1)
        m.grid(p - [s * 0.004, 0, 0], "221618", 2)
        edge = np.concatenate([left, p[-1, 1:-1], right[::-1]])
        m.tube(edge, 0.004, "3d1912", 1, 12)
        for j in (-1, 1):
            seams(m, hide(a - 0.007 * s, v[:, 0], j) + [0, 0, 0.001 * j])
        # Drop tab with a brass shoulder-strap ring on each end.
        q = hide(a, 1, 1) * [1, 1, 0] + [s * 0.017, 0, 0]
        m.box(q + [0, -0.039, 0], (0.014, 0.091, 0.035), "421d15", 1, 0.005)
        m.box(q + [-s * 0.009, 0.002, 0], (0.026, 0.010, 0.035), "421d15", 1, 0.004)
        m.tube(
            q
            + np.stack(
                [
                    0.003 * s * np.cos(arc) + s * 0.005,
                    -0.091 + 0.018 * np.cos(arc),
                    0.021 * np.sin(arc),
                ],
                -1,
            ),
            0.0032,
            gold,
            3,
            12,
        )
        m.box(q + [0.007 * s, -0.052, 0], (0.004, 0.008, 0.008), gold, 3, 0.002)
    m.grid(np.stack([hide(x, 0, -1), hide(x, 0, 1)]), "321821", 1)
    p = hide(0.239, 1, 1)
    m.box(p + [0, 0.004, 0], (0.020, 0.008, 0.011), gold, 3, 0.003)
    m.tube(
        [p, p + [0.003, 0.009, 0.009], p + [0.005, 0.004, 0.017], p + [0, -0.012, 0.020]],
        0.002,
        gold,
        3,
        8,
        14,
    )
    m.box(
        p + [-0.005, -0.026, 0.022],
        (0.014, 0.044, 0.005),
        "482016",
        1,
        0.002,
        c.R(-0.12, 0, -0.36),
    )
    pile(m)
    return m


def handle(s):
    m = c.Mesh()
    ends = [hide(x, 0.81, s) + [0, 0.029, s * 0.006] for x in (-0.156, 0.156)]
    if s > 0:
        controls = [
            ends[0],
            [-0.153, 0.125, 0.177],
            [-0.114, 0.061, 0.189],
            [-0.022, 0.047, 0.186],
            [0.081, 0.052, 0.18],
            [0.142, 0.092, 0.171],
            ends[1],
        ]
    else:
        controls = [
            ends[0],
            [-0.145, 0.241, -0.176],
            [-0.094, 0.296, -0.207],
            [0.002, 0.303, -0.216],
            [0.102, 0.289, -0.199],
            [0.148, 0.237, -0.177],
            ends[1],
        ]
    path = c.CubicSpline(lin(0, 1, len(controls)), controls)
    t = lin(0, 1, 99)
    p = path(t)
    width = c.norm(np.cross(path(t, 1), [0, 0, 1]))
    normal = c.norm(np.cross(width, path(t, 1)))
    a = lin(0, 2 * pi, 23)[None, :, None]
    grip = np.clip((0.118 - abs(p[:, 0])) / 0.028, 0, 1)[:, None, None]
    power = 0.37 + 0.63 * grip
    m.grid(
        p[:, None]
        + width[:, None] * (0.014 - 0.002 * grip) * c.signed(np.cos(a), power)
        + normal[:, None] * (0.004 + 0.008 * grip) * c.signed(np.sin(a), power),
        "512416",
        1,
    )
    for j in (-1, 1):
        seams(m, p + width * (j * 0.010) + normal * (0.0043 + 0.0026 * grip[:, 0]), "c68b59")
    for idx in (0, -1):
        m.tube(p[idx] + lin(-0.014, 0.014, 5)[:, None] * width[idx], 0.006, "4b2015", 1, 12)
    return m


def rear_bench():
    # Keep the outer cabin and replace the old narrow centre bucket above the cushion.
    src = c.cabin()
    m = c.Mesh()
    for a, b in zip(src.verts, src.idx):
        x, y, z = a[:, :3].T
        if y.min() > 0.97:
            continue
        if max(abs(x)) < 0.25 and z.mean() < -0.12 and y.mean() > 0.07:
            continue
        m.verts.append(a)
        m.idx.append(b - b.min() + m.count)
        m.count += len(a)
    m.box((0, -0.143, 0.386), (1.94, 0.07, 1.4), "0b0b13", 2, 0.032)
    m.m = c.tr((0, 0.276, -0.319), (-0.16, 0, 0))
    m.box((0, 0, 0), (0.505, 0.58, 0.178), "332927", 1, 0.049)
    m.box((0, -0.013, 0.079), (0.361, 0.458, 0.046), "241b1b", 1, 0.022)
    m.box((0, -0.014, 0.085), (0.345, 0.446, 0.060), "453531", 1, 0.029)
    for s in (-1, 1):
        m.box((s * 0.213, -0.01, 0.058), (0.086, 0.467, 0.104), "3b2e2c", 1, 0.042)
        m.tube([(s * 0.150, -0.212, 0.114), (s * 0.150, 0.174, 0.114)], 0.0013, "86604a", 1)
        m.box((0.092 * s, 0.302, 0.001), (0.016, 0.099, 0.017), "8f8980", 3, 0.007)
    m.box((0, 0.367, 0.018), (0.333, 0.166, 0.146), "382d2a", 1, 0.051)
    for k in range(4):
        y = -0.13 + 0.068 * k
        m.tube([(-0.145, y, 0.115), (0.145, y, 0.115)], 0.0014, "2a1e1b", 1)
    m.box((0, 0.164, 0.115), (0.082, 0.024, 0.009), "23191a", 2, 0.004)
    m.box((0, 0.166, 0.120), (0.065, 0.008, 0.004), "715347", 1, 0.002)
    return m


def stage():
    create = engine.gl.create_context
    shader = engine.fs
    try:
        if os.name == "nt":
            engine.gl.create_context = lambda **kw: create(standalone=True)
        engine.fs = shader.replace("grain.r*.36+cloud*.3", "grain.r*.20+cloud*.18").replace(
            "grain*.115);spec=.105;hard=32.;rim=.23", "grain*.087);spec=.127;hard=26.;rim=.16"
        )
        engine.fs = engine.fs.replace(
            "if(mode==1 && P.y<.3 && Q.z<-.05 && P.z<-.2)c*=.65;",
            "if(mode==1)c*=1.-.35*smoothstep(.15,.24,-P.z)*(1.-smoothstep(.15,.38,P.y));",
        )
        e = c.Engine(1620, 2880, prop())
    finally:
        engine.gl.create_context = create
        engine.fs = shader
    e.add("seat", rear_bench())
    e.add("bag", weekender())
    e.add("front", handle(1))
    e.add("back", handle(-1))
    return e


def shot(e, i):
    t = (i - 53) / 120
    u = 0.64 * (1 - (1 - t) ** 4) + 0.36 * c.s(t, 0.43, 1)
    base = c.tr([-0.016, 0.044, 0.032], (0.002, -0.23, -0.014))
    pivot = hide(0.156, 0.81, 1) + [0, 0.029, 0.006]
    sway = 0.063 * sin(12 * t) + 0.028 * sin(21 * t)
    parts = dict(
        seat=c.tr(), bag=base, back=base, front=base @ c.tr(pivot, (sway, 0, 0)) @ c.tr(-pivot)
    )
    im = e.draw(
        parts,
        [0.64 - 0.49 * u, 0.67 + 0.322 * u, 1.56 - 0.90 * u],
        [0, 0.222 + 0.034 * u, 0.022],
        56,
        [-0.58 + 1.06 * t, 1, 0.49],
        [1.04, 0.89, 0.73],
        [0.32, 0.43, 0.58],
        [0.43, 0.52, 0.70],
        mode=1,
        time=2.3 * t,
        focus=[0, 0.18, 0],
        cone=91,
        roll=0.058 - 0.125 * u,
    )
    return cv2.cvtColor(
        cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR
    )


if __name__ == "__main__":
    e = stage()
    for i in range(54, 174):
        if not cv2.imwrite(
            str(work / f"fbag{i}.jpg"), shot(e, i), [cv2.IMWRITE_JPEG_QUALITY, 98]
        ):
            raise OSError(i)
