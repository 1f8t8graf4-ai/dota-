"""NightFabel prop stock. Plate coordinates start at the far left corner."""

from functools import lru_cache
from math import cos, sin, pi, sqrt

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

from lens import Mesh, A


@lru_cache(None)
def _font(face, size):
    return ImageFont.truetype(face + ".ttf", size)


def _type(d, x, y, text, size, ink=225, halo=0, face="timesbd"):
    d.text(
        (x, y), text, ink, font=_font(face, size), anchor="mm", stroke_width=halo, stroke_fill=0
    )


def _stock(im, seed, ink=(33, 65, 53), paper=(232, 229, 207)):
    """Mottled rag paper, stray fibres and uneven ink transfer."""
    rng = np.random.default_rng(seed)
    w, h = im.size

    def noise(scale):
        a = rng.normal(128, 28, (h // scale, w // scale)).clip(0, 255)
        return (np.asarray(Image.fromarray(a.astype("B")).resize(im.size), dtype="f") - 128) / 28

    d = ImageDraw.Draw(im)
    for _ in range(w * h // 1450):
        x, y = rng.integers([w, h])
        dx, dy = rng.normal(0, 8, 2)
        d.line((x, y, x + dx, y + dy), int(rng.integers(10, 85)))
    fibres = noise(2)
    grain = rng.standard_normal((h, w), dtype="f")
    shade = 3 * noise(87) + 2.4 * noise(17) + 4 * fibres + 4.7 * grain
    density = np.array(im.filter(ImageFilter.GaussianBlur(0.52)), dtype="f") / 255
    density *= (0.965 + 0.06 * noise(33) + 0.09 * fibres + 0.055 * grain).clip(0.27, 1.12)
    out = np.empty((h, w, 3), "B")
    for i, (a, b) in enumerate(zip(paper, ink)):
        out[..., i] = (a + shade + (b - a) * density).clip(0, 255)
    return Image.fromarray(out)


def wrap():
    im = Image.new("L", (640, 1600))
    d = ImageDraw.Draw(im)
    for x in (0, 639):
        s = 1 if x == 0 else -1
        for offset, width in [(25, 16), (44, 4)]:
            k = x + s * offset
            d.line((k, 0, k, 1600), 225, width)
    stamp = Image.new("L", (600, 200))
    _type(ImageDraw.Draw(stamp), 300, 100, "$10,000", 119, 234, face="arialbd")
    im.paste(255, (19, 713), stamp.rotate(1.3, Image.Resampling.BICUBIC))
    buff = _stock(im, 81, (168, 126, 61), (236, 226, 200))
    buff.paste(_stock(im, 81, (61, 58, 45), (236, 226, 200)).crop((64, 700, 576, 926)), (64, 700))
    return buff


def _rose(d, x, y, w, h, petals, strength=168):
    # Interlaced lathe cuts. Alternate direction on the two banks of lines.
    t = np.linspace(0, 2 * pi, 1500)
    for s in (-1, 1):
        for j in range(14):
            phase = petals * t + s * j * 0.24
            r = 0.774 - j * 0.008 + 0.18 * np.cos(phase)
            u = t + s * 2.7 / petals * np.sin(phase)
            d.line(list(zip(x + w * r * np.cos(u), y + h * r * np.sin(u))), strength, 1)
    for r in (0.48, 0.50, 0.79, 0.84, 0.88):
        d.ellipse((x - w * r, y - h * r, x + w * r, y + h * r), outline=strength, width=2)


def _frame(back):
    im = Image.new("L", (3000, 1274))
    d = ImageDraw.Draw(im)
    for y in range(108, 1169, 7):
        d.line(
            [
                (x, y + 7 * sin(x * 0.034 + y * 0.025) + 5 * cos(x * 0.02 - y * 0.03))
                for x in range(103, 2898, 3)
            ],
            52 if back else 40,
            2,
        )
    for k, width in [(51, 2), (58, 6), (65, 2), (99, 5), (107, 2), (116, 2)]:
        d.rounded_rectangle((k, k, 3000 - k, 1274 - k), 22, outline=216, width=width)
    for j in range(12):
        for s in (-1, 1):
            d.line(
                [(x, 637 + s * (555 + 13 * sin(0.078 * x + j * 0.53))) for x in range(84, 2917)],
                175,
            )
            d.line(
                [
                    (1500 + s * (1418 + 13 * sin(0.078 * y + j * 0.53)), y)
                    for y in range(85, 1190)
                ],
                175,
            )
    for x in (276, 2724):
        _rose(d, x, 637, 159, 305, 29, 128)
        for y in (235, 1039):
            d.ellipse((x - 201, y - 144, x + 201, y + 144), 0, 226, 5)
            _rose(d, x, y, 201, 143, 32, 217)
            d.ellipse((x - 149, y - 88, x + 149, y + 88), 237, 0, 5)
            for k in range(-73, 78, 5):
                r = 134 * sqrt(1 - (k / 80) ** 2)
                d.line((x - r, y + k, x + r, y + k), 137)
            _type(d, x + 3, y + 3, "100", 151, 0)
        _type(d, x, 637, "PROP", 62, 237, 6)
        for y in (457, 817):
            d.ellipse((x - 22, y - 22, x + 22, y + 22), 220, 0, 3)
            _type(d, x, y, "N", 29, 0)
    _rose(d, 2240, 636, 325, 418, 44, 80)
    _type(d, 2240, 616, "100", 274, 124, 9)
    _type(d, 2240, 758, "N I G H T F A B E L", 35, 177, 4)
    for y in (180, 1094):
        _type(d, 2180, y, "F I L M   •   S E R I E S   X V", 32, 196, 4)
    return im, d


def _titles(d):
    _type(d, 1210, 185, "MOTION  PICTURE  /  PROP", 86, 248, 10)
    _type(d, 1210, 1103, "ONE HUNDRED DOLLARS", 89, 241, 9)
    for y in (248, 1028):
        for s in (-1, 1):
            for i in range(4):
                d.line((1210 + s * 48, y, 1210 + s * (628 - i * 48), y + i * 4 - 6), 188, 2)
        d.polygon([(1178, y), (1210, y - 11), (1242, y), (1210, y + 11)], 220)


def _sky(d, cx, cy, w, h):
    for y in range(cy - h, cy + h, 5):
        span = int(w * sqrt(1 - ((y - cy) / h) ** 2))
        for x in range(cx - span, cx + span - 5, 6):
            cloud = (
                sin(x * 0.022 + y * 0.051)
                + cos(x * 0.008 - y * 0.06)
                + 0.4 * sin(x * 0.085 + y * 0.12)
            )
            d.line((x, y, x + 6, y), int(65 + 24 * cloud), 1 if cloud < 0 else 3)


def _hall(d):
    c = 1210
    _sky(d, c, 645, 788, 385)

    def ledge(x, y, r, h=12):
        d.rectangle((x - r, y, x + r, y + h), 12, 233, 2)
        d.line((x - r, y + h - 2, x + r, y + h - 2), 191, 3)
        for k in range(x - r + 4, x + r, 9):
            d.line((k, y + 2, k, y + h - 4), 166, 2)

    def column(x, y, base, r):
        d.polygon([(x - r + 3, y), (x + r - 3, y), (x + r, base), (x - r, base)], 4, 225, 2)
        for k in range(-r + 3, r, 4):
            d.line(
                (x + k * (r - 3) / r, y, x + k, base), 119 if k < 0 else 219, 1 if k < 0 else 3
            )
        for a in (y + 5, base - 12):
            ledge(x, a, r + 4, 8)
        ledge(x, y - 5, r + 9)
        ledge(x, base - 4, r + 8)

    # Lantern, ribbed copper roof and the recessed drum.
    d.line((c, 269, c, 362), 244, 4)
    d.ellipse((c - 8, 274, c + 8, 290), 244)
    d.pieslice((c - 39, 291, c + 39, 362), 180, 360, 202)
    d.rectangle((c - 34, 327, c + 34, 365), 227)
    for i in range(-30, 31, 12):
        d.rectangle((c + i, 327, c + i + 4, 365), 8)
    ledge(c, 319, 43)
    ledge(c, 356, 53)
    for y in range(367, 512):
        r = 178 * sqrt(1 - ((y - 510) / 149) ** 2)
        d.line((c - r, y, c + r, y), 30 if y % 5 < 2 else 158)
        for i in range(-12, 13):
            x = c + r * sin(i * pi / 24)
            d.line((x - 4, y, x + 3, y), 232)
            d.line((x - 4, y, x - 1, y), 3)
    d.rectangle((c - 178, 512, c + 178, 618), 228)
    for k in range(-168, 169, 28):
        column(c + k, 518, 609, 8)
    ledge(c, 501, 193, 15)
    ledge(c, 483, 180)

    # Ashlar wings, two storeys of sash windows and a parapet.
    d.rectangle((554, 633, 1866, 928), 39, 231, 4)
    for y in range(654, 923, 11):
        d.line((555, y, 1865, y), 149, 2)
        for x in range(563 + y % 2 * 22, 1865, 44):
            d.line((x, y - 10, x, y), 141)
    for i in range(-10, 11):
        x = c + i * 62
        for y in (675, 792):
            d.rectangle((x - 19, y, x + 19, y + 85), 11, 211, 2)
            d.rectangle((x - 15, y + 4, x + 15, y + 81), 236)
            for k in range(9, 79, 10):
                d.line((x - 14, y + k, x + 14, y + k), 96, 2)
            d.line((x, y + 4, x, y + 80), 32, 3)
            ledge(x, y + 81, 23, 8)
            ledge(x, y - 6, 22, 8)
        for k in range(-25, 28, 12):
            d.rectangle((x + k, 606, x + k + 6, 637), 85, 191, 2)
    for y in (601, 631, 646, 765, 887, 907):
        ledge(c, y, 665)
    for s in (-1, 1):
        x = c + s * 558
        for k in range(-90, 91, 60):
            column(x + k, 646, 888, 12)
        ledge(x, 615, 118, 20)

    # Deep portico. Arched doors sit in shadow behind the fluted shafts.
    d.rectangle((925, 675, 1495, 920), 190)
    for k in range(7):
        x = c + (k - 3) * 76
        d.rectangle((x - 25, 763, x + 25, 909), 246, 94, 3)
        d.pieslice((x - 26, 737, x + 26, 789), 180, 360, 245, 76, 3)
        for j in range(-20, 21, 8):
            d.line((x + j, 764, x + j, 904), 137, 2)
        for y in range(769, 906, 19):
            d.line((x - 24, y, x + 24, y), 98, 2)
    for k in range(8):
        column(944 + k * 76, 684, 905, 20)
    for j in range(10):
        ledge(c, 917 + j * 8, 303 + j * 9, 8)
    d.polygon([(885, 639), (c, 535), (1535, 639)], 15, 233, 4)
    for j in range(8):
        d.line([(910 + j * 8, 635), (c, 546 + j * 3), (1510 - j * 8, 635)], 187, 2)
    for j in range(-20, 21):
        x = c + 11 * j
        d.line((x, 589 + abs(j) * 2, x, 635), 182, 5)
        d.ellipse((x - 4, 583 + abs(j) * 2, x + 4, 591 + abs(j) * 2), 207)
    d.ellipse((c - 33, 569, c + 33, 635), 217, 0, 4)
    _type(d, c, 602, "N", 52, 0)
    ledge(c, 635, 333, 15)
    d.rectangle((905, 650, 1515, 682), 212)
    _type(d, c, 666, "H A L L   O F   T H E   A R T S", 25, 0)
    ledge(c, 679, 313)

    rng = np.random.default_rng(42)
    for y in range(930, 1010, 4):
        for _ in range(32):
            x = int(rng.uniform(490 + (y - 930) * 4, 1930 - (y - 930) * 4))
            if abs(x - c) > 400 or y > 994:
                d.line((x, y, x + rng.integers(12, 70), y), int(rng.integers(74, 238)), 2)
    for x, y in [(527, 724), (624, 842), (1853, 762), (1914, 826)]:
        d.polygon([(x - 9, 954), (x, y), (x + 8, 954)], 223)
        for _ in range(49):
            a, b = rng.normal(0, 1, 2)
            u, v = x + 34 * a, y + 53 * b
            d.line((x, min(914, y + 119), u, v), 225, 2)
            for _ in range(29):
                i, j = rng.normal((u, v), (15, 12))
                d.line((i, j, i + 10, j - 3), int(rng.integers(73, 250)), 3)


def reverse():
    im, d = _frame(True)
    _hall(d)
    _titles(d)
    return _stock(im, 140)


def pack(seed=0):
    """One hundred sheets. UV v increases towards +Z, matching Stage.tex."""
    rng = np.random.default_rng(seed)
    m = Mesh()
    center = rng.uniform(2.94, 3.55)
    skew = rng.uniform(-0.041, 0.041)
    phase, twist = rng.uniform(0, 2 * pi, 2)
    bow = rng.uniform(0.023, 0.06)
    reverse_up = seed == 0 or rng.random() < 0.43
    # Extra samples at frayed corners and around the two strap shoulders.
    xs = A(
        [
            -7.8,
            -7.55,
            -7.27,
            -6.6,
            -5.6,
            -4,
            -2,
            0,
            center - 1.68,
            center - 1.24,
            center,
            center + 1.24,
            center + 1.68,
            6.1,
            7.1,
            7.55,
            7.8,
        ]
    )
    zs = A([-3.31, -3.06, -2.72, -1.86, 0, 1.86, 2.72, 3.06, 3.31])
    x, z = np.meshgrid(xs, zs)
    pressure = np.clip((abs(x - center) - 1.22) / 1.8, 0, 1)

    def shape(x, z):
        return (
            bow * (x / 7.8) ** 2
            + 0.022 * np.sin(0.64 * x + 0.33 * z + phase)
            + 0.018 * np.sin(0.8 * z + twist) * x / 7.8
            + 0.012 * (z / 3.31) ** 2
        )

    # Sheet shifts correlated through the stack, clamped under the band.
    i = np.arange(100)[:, None, None]
    dx, dz, angle = rng.normal(size=(3, 100, 1, 1))
    u = x + 0.024 * dx + 0.037 * np.sin(i * 0.155 + phase) - z * 0.004 * angle
    v = (
        z
        + (0.006 + 0.025 * pressure) * dz
        + pressure * (0.038 * np.sin(i * 0.118 + twist) + (x - center) * 0.004 * angle)
    )
    u += rng.normal(0, 0.009, u.shape) * pressure
    v += rng.normal(0, 0.008, v.shape) * pressure
    # Small worn bevel on the four tips.
    corner = (abs(x) > 7.7) & (abs(z) > 3.2)
    u -= corner * np.sign(x) * rng.uniform(0.022, 0.059, u.shape)
    v -= corner * np.sign(z) * rng.uniform(0.022, 0.059, v.shape)
    high = (
        shape(x, z)
        - i * 0.0114
        + pressure
        * (0.018 * np.sin(phase + i * 0.11 + x * 0.64 + z * 0.44) + 0.015 * (0.5 - i / 99))
    )
    for sx, sz in ((-1, 1), (-1, -1), (1, 1), (1, -1)):
        crease = np.maximum(
            0, 1 - (7.8 - sx * x) / rng.uniform(1, 2.8) - (3.31 - sz * z) / rng.uniform(0.83, 2.3)
        )
        high += rng.uniform(0.038, 0.103) * crease**2 * np.exp(-i / rng.uniform(0.8, 2.4))
    sheets = np.stack((u, high, v), -1)
    low = sheets.copy()
    low[..., 1] -= 0.0092

    def face(p, k, underside=False):
        # Reverse rows for +Y winding, then recover physical UV spacing.
        m.grid(p if underside else p[::-1], "d5ceaf" if k == 9 else "ffffff", k)
        data = m.items[-1]
        data[:, 6] = np.interp(data[:, 6] * 16, np.arange(17), xs) / 15.6 + 0.5
        row = data[:, 7] if underside else 1 - data[:, 7]
        data[:, 7] = np.interp(row * 8, np.arange(9), zs) / 6.62 + 0.5
        np.clip(data[:, 6:8], 0, 1, out=data[:, 6:8])

    for j in range(4):
        face(sheets[j], 12 if reverse_up else 2)
        if j < 3:
            face(low[j], 9, True)
    face(low[-1], 9, True)

    def rim(p):
        return np.concatenate(
            (p[:, 0, :-1], p[:, :-1, -1], p[:, -1, :0:-1], p[:, :0:-1, 0], p[:, 0, :1]), axis=1
        )

    # Two strips per layer: the cut and the narrow exposed paper shelf.
    top, bottom = rim(sheets), rim(low)
    colors = A([0.863, 0.842, 0.746]) + rng.normal(0, 0.052, (100, 1))
    for j in range(100):
        m.grid([top[j], bottom[j]], colors[j].clip(0, 1), 3)
        if 3 <= j < 99:
            m.grid([bottom[j], top[j + 1]], colors[j] * 0.79, 3)

    # A continuous loop with eased turns over the compressed edges.
    def strap(z, t):
        x = np.linspace(-1.32, 1.32, 11) + center + skew * z
        y = shape(x, z) - 1.14 * t + 0.004 * np.sin(5 * x + z + phase)
        return np.stack((x, y, z + 0 * x), -1)

    for under in (False, True):
        zz = np.linspace(-3.29, 3.29, 25)
        p = [strap(a, 1.018 if under else -0.018) for a in zz]
        if under:
            m.grid(p, "d8ccaf", 9)
        else:
            m.grid(p[::-1], "ffffff", 4)
            m.items[-1][:, 7] = 1 - m.items[-1][:, 7]
    for s in (-1, 1):
        turn = [
            (3.29, -0.018),
            (3.332, -0.011),
            (3.354, 0.012),
            (3.363, 0.057),
            (3.373, 0.48),
            (3.363, 0.943),
            (3.354, 0.988),
            (3.332, 1.011),
            (3.29, 1.018),
        ]
        p = [strap(s * a, t) for a, t in turn]
        m.grid(p[::-1] if s > 0 else p, "bb955b", 7)
    # Fit the complete bent silhouette (including strap) to the stacking bounds.
    vertices = np.concatenate(m.items)
    pos = vertices[:, :3]
    scale = A([15.6, 1.14, 6.62]) / np.ptp(pos, axis=0)
    pos -= (pos.min(0) + pos.max(0)) * 0.5
    pos *= scale
    pos[:, 1] -= 0.57
    normals = vertices[:, 3:6]
    normals /= scale
    normals /= np.maximum(1e-10, np.linalg.norm(normals, axis=1, keepdims=True))
    m.items = [vertices]
    return m


def note():
    im, d = _frame(False)
    cx = 1180
    _rose(d, cx, 636, 567, 401, 52, 181)
    for k in (0, 7, 17, 22):
        d.ellipse((cx - 452 + k, 272 + k, cx + 452 - k, 1000 - k), 0, 211, 3)
    _sky(d, cx, 636, 425, 336)
    # A fictional barque, with individually ruled sailcloth and standing rigging.
    rng = np.random.default_rng(413)
    for y in range(790, 970, 4):
        w = int(422 * sqrt(1 - ((y - 636) / 336) ** 2))
        for x in range(cx - w, cx + w - 12, 12):
            h = 2 * sin(0.09 * x + 0.2 * y)
            d.line(
                (x, y + h, x + 12, y + 2 * sin(0.09 * (x + 12) + 0.2 * y)),
                int(rng.integers(61, 235)),
                2,
            )
    d.line((817, 704, 1026, 781), 236, 6)
    d.polygon(
        [
            (910, 729),
            (1060, 762),
            (1363, 742),
            (1457, 696),
            (1421, 799),
            (1330, 828),
            (1016, 816),
        ],
        236,
    )
    for y in range(755, 814, 8):
        d.line([(954 + (y - 753), y - 4), (1189, y + 7), (1416, y - 18)], 102, 3)
    for x in range(1000, 1410, 24):
        y = 782 - 0.00048 * (x - 1144) ** 2
        d.rectangle((x, y, x + 10, y + 8), 3)
    for x, y, width, count in [(1040, 420, 91, 3), (1225, 328, 117, 4), (1399, 461, 74, 3)]:
        d.line((x - 26, 776, x, y), 247, 8)
        d.polygon([(x, y), (x - 49, y + 6), (x - 102, y - 2), (x - 56, y + 23), (x, y + 21)], 202)
        for end in (830, x - 110, x + 95, 1450):
            d.line((x, y + 24, end, 714), 206, 2)
        for k in range(8):
            d.line((x - 11, 588, x - 80 + 16 * k, 760), 208, 2)
        for j in range(count):
            top = y + 42 + (685 - y - 42) * j / count
            height = (685 - y - 42) / count
            r = width * (0.55 + 0.45 * j / (count - 1))
            left, right = x - r - 10, x + r - 10
            d.line((left - 15, top + 4, right + 16, top - 7), 237, 5)
            for k in range(int(height)):
                t = k / height
                a = left - 19 * sin(t * pi * 0.8) - 12 * t
                b = right - 16 * sin(t * pi) + 5 * t
                d.line((a, top + k + 6, b, top + k - 5), 14, 2)
                for f in range(0, 101, 3):
                    u = a + (b - a) * f / 100
                    strength = 88 + 125 * (f / 100) ** 3 + 32 * cos(0.23 * f)
                    d.line(
                        (u, top + k + 6 - 0.11 * f, u + 1, top + k + 6 - 0.11 * f),
                        int(strength),
                        2,
                    )
                if k % 11 == 0:
                    d.line((a, top + k + 6, b, top + k - 5), 103)
    for x, y in [(605, 378), (1841, 906)]:
        _type(d, x, y, "NF  071532  X", 41, 204, 4, "consolab")
    for x in (587, 1813):
        _rose(d, x, 636, 143, 148, 21, 182)
        _type(d, x, 636, "C", 124, 234, 6)
    _titles(d)
    return _stock(im, 71, (37, 59, 52))
