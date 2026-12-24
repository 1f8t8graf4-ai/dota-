"""Driver's mirror. Procedural scenery, A2 front portrait and continuous sprint."""

import os, sys, random, time
from pathlib import Path
from math import sin, cos, pi
import numpy as np
import skia, cv2

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "estates"))
import vadim as v
from vadim import tr, pop, P, L, R, G, glow, beat, S, ramp

out = Path(os.environ["DUET"])
cv2.setNumThreads(1)


def color(x):
    return int(("ff" if len(x) == 6 else "") + x, 16)


class Layer(v.Canvas):
    def paint(self, col, w=0):
        if type(col) != list:
            return super().paint(col, w)
        p = super().paint("ffffff", w)
        p.setShader(
            skia.GradientShader.MakeLinear(
                [tuple(col[:2]), tuple(col[2:4])], list(map(color, col[4]))
            )
        )
        return p


def begin(w, h):
    global c, E
    v.C = Layer(np.zeros((h, w, 3), np.uint8))
    E = v.E = v.C.oval
    c = v.c = v.C.c


def X(a, b, *colors):
    return [a, 0, b, 0, colors]


def path(pts):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        {2: p.lineTo, 4: p.quadTo, 6: p.cubicTo}[len(q)](*q)
    p.close()
    return p


def image(a, x, y, w, h):
    img = skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType)
    c.drawImageRect(
        img,
        skia.Rect.MakeXYWH(x, y, w, h),
        skia.SamplingOptions(skia.FilterMode.kLinear),
    )


def blur(a, s):
    if s > 2.8:
        h, w = a.shape[:2]
        return cv2.resize(
            cv2.GaussianBlur(cv2.resize(a, (w // 2, h // 2)), (0, 0), s * 0.5), (w, h)
        )
    return cv2.GaussianBlur(a, (0, 0), s)


def city(i, outer):
    # Two distinct sight lines. The reflected camera retreats down the street.
    rng = random.Random(938)
    travel = 0.07 * i + 0.0024 * i * i
    vp = (1390 - 180 * S(i, 0, 50)) if outer else 262 - 116 * S(i, 12, 62)
    hy = -85 if outer else -77
    focal = 1480 if outer else 1030
    unit = 0.4 if outer else 0.53
    h = 460 if outer else 345
    begin(960, h * 2)
    c.translate(480, h)
    c.scale(unit, unit)
    c.translate(vp, hy)
    R(G(-950, 180, "081628", "234867", "7397ae", "1c3951"), -3000, -1200, 1800, 1500)
    for k in range(-24, 17):
        x = k * 52
        y = -rng.uniform(130, 400)
        R("3a566e", x, y, x + 51, 0)
        for j in range(9):
            R(
                rng.choice(["39556d", "b19b7c", "688498"]),
                x + 8,
                y + 12 + j * 20,
                x + 31,
                y + 20 + j * 20,
            )
    # Quayside stone buildings, projecting cornices, tall mullioned windows.
    lights = []
    for side in (-1, 1):
        depth = 7 if outer else (5.5 if side < 0 else 8)
        for j in range(31, -5, -1):
            z = 4.5 * j + travel + 0.4
            if z + 4.5 < 2:
                continue
            a = focal / max(z, 1)
            b = focal / (z + 4.5)
            if abs(vp + side * depth * b) > 1500 and (side == 1 or vp - depth * b < 0):
                continue

            def slab(d, y, Y, col, l=0, r=1):
                u = side * d
                k = focal / max(z + 4.5 * l, 1)
                m = focal / max(z + 4.5 * r, 1)
                P(col, (u * k, y * k), (u * m, y * m), (u * m, Y * m), (u * k, Y * k))

            slab(depth, -20, 1.52, "182435" if j % 5 else "243748")
            for level in range(4):
                base = 1.48 - level * 4.25
                for l in (0.08, 0.54):
                    hot = level == 0 or sin(j * 319 + level * 923 + side * 84 + l * 40) > 0.42
                    slab(depth, base - 3.74, base - 0.24, "080f1c", l, l + 0.38)
                    col = (
                        G(
                            (base - 3.5) * a,
                            (base - 0.32) * b,
                            "8f4a27",
                            "ffbb60",
                            "ffd994",
                            "74321f",
                        )
                        if hot
                        else "304359"
                    )
                    slab(depth, base - 3.45, base - 0.36, col, l + 0.035, l + 0.34)
                    slab(depth, base - 3.45, base - 0.35, "2e2430", l + 0.16, l + 0.179)
                    slab(depth, base - 2.85, base - 2.78, "352230", l, l + 0.36)
                    if hot:
                        slab(
                            depth,
                            base - 3.47,
                            base - 3.39,
                            "fff3b1",
                            l + 0.03,
                            l + 0.33,
                        )
                slab(depth, base - 4.1, base, "785446", 0, 0.034)
                slab(depth, base - 4.08, base, "d09256", 0.033, 0.046)
                slab(depth, base - 4.11, base - 3.94, "050f1a")
                slab(
                    depth,
                    base - 3.96,
                    base - 3.92,
                    "fdb75f" if level == 0 else "826552",
                )
            if j % 3 == 0:
                slab(depth, -2.62, -1.7, "69162a", 0.03, 0.96)
                slab(depth, -1.77, -1.71, "ff3840", 0.03, 0.96)
            slab(depth, 1.44, 1.64, "665344")
            slab(depth - 2, 1.48, 1.6, "b5c5ce")
            if j % 2 == 0 and z > 1:
                lights.append((z, side * (depth - 1.6) * a, a))
    R(G(0, 790, "334457", "132637", "0a1422"), -3000, 0, 1600, 1300)
    for s in (-1, 1):
        d = (5 if outer else (3.5 if s < 0 else 6)) * s
        P("384350", (0, 0), (d * 800, 1240), (s * 10000, 1240))
        L("b9bdc2", 4, (0, 0), (d * 800, 1240))
        for j in range(-2, 15):
            z = 7 * j + travel
            if z < 1:
                continue
            a, b = focal / z, focal / (z + 3)
            P(
                "8c9ca3",
                (s * a * 1.72, a * 1.55),
                (s * a * 1.85, a * 1.55),
                (s * b * 1.85, b * 1.55),
                (s * b * 1.72, b * 1.55),
            )
    for z, x, a in sorted(lights, reverse=True):
        tr(x, 0, a)
        R("0b1720", -0.055, -2.4, 0.055, 1.48)
        R("a49066", -0.055, -2.45, -0.032, 1.48)
        R("0b1720", -0.13, 0.7, 0.13, 1.5)
        for l in (-0.38, 0.38):
            L("081222", 0.055, (0, -1.84), (l, -1.96, l, -2.29))
            P(
                "111526",
                (l - 0.23, -2.74),
                (l, -2.93),
                (l + 0.23, -2.74),
                (l + 0.13, -2.26),
                (l - 0.13, -2.26),
            )
            R("ffebad", l - 0.135, -2.7, l + 0.135, -2.35)
            glow(l, -2.54, 1.63, "ff941e", 176)
            E("fffadd", l, -2.54, 0.12, 0.17)
        pop()
    for j in range(14, -1, -1):
        z = 10 + j * 5.2 + travel * (0.27 if j % 2 else 1)
        a = focal / z
        x = (-2.23 if j % 2 else 2.67) * a
        tr(x, 0, a)
        P(
            "0a1420",
            (-1, 1.51),
            (-1, 0.68),
            (-0.68, 0.22),
            (0.63, 0.22),
            (1, 0.68),
            (1, 1.51),
        )
        P("364858", (-0.77, 0.67), (-0.54, 0.3), (0.55, 0.3), (0.74, 0.67))
        for s in [-1, 1]:
            col = "ff2639" if j % 2 == 0 else "fff9db"
            R(col, s * 0.73 - 0.21, 0.81, s * 0.73 + 0.21, 0.93)
            glow(s * 0.73, 0.85, 0.85, "ff1026" if j % 2 == 0 else "fffadc", 246)
        pop()
    rng = random.Random(938)
    for j in range(150):
        x = rng.uniform(-850, 750)
        y = rng.uniform(-120, 70)
        r = rng.uniform(3, 14)
        E(rng.choice(["eaff1f39", "faffbf55", "eafae1c2", "ca8aeaff"]), x, y, r, r)
    glow(0, -80, 440, "78bfe2", 82)
    buf = v.C.b
    # Ground reflection with anisotropic ripples
    Y, Xg = np.mgrid[: 2 * h, :960].astype("f")
    horizon = h + hy * unit
    dy = np.maximum(0, Y - horizon)
    rand = np.random.default_rng(i // 3)
    jitter = rand.normal(0, 1, (2 * h, 1)).astype("f") + rand.normal(
        0, 0.39, (2 * h, 960)
    ).astype("f")
    refl = cv2.remap(
        buf,
        Xg + jitter * dy * 0.033,
        horizon - dy * (0.83 + jitter * 0.17),
        cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_REPLICATE,
    )
    mix = np.minimum(0.64, dy * 0.007)[:, :, None]
    mix = cv2.merge([mix[:, :, 0]] * 4)
    buf = cv2.add(
        cv2.multiply(buf, 1 - mix * 0.64, dtype=cv2.CV_8U),
        cv2.multiply(refl, mix, dtype=cv2.CV_8U),
    )
    return blur(buf, 6 if outer else 3.9 - 2.5 * S(i, 13, 56))


def portrait(eye, jaw):
    col, shade = "efba8e", "b67060"
    for s in (-1, 1):
        tr(70 * s, 13, s, 0, 1)
        P(shade, (-9, -17), (12, -34, 19, -16, 10, 5), (5, 23, -8, 22, -9, 16))
        L("834654", 2, (3, -10), (10, -13, 4, 0, 1, 3))
        pop()
    contour = [
        (-72, -44),
        (-66, -88, 59, -97, 70, -47),
        (68, 11),
        (64, 45, 59, 66 + jaw),
        (36, 86 + jaw, 24, 96 + jaw, 8, 97 + jaw),
        (-17, 98 + jaw),
        (-32, 98 + jaw, -57, 72 + jaw, -61, 62 + jaw),
        (-71, 12),
    ]
    P([-61, -25, 64, 28, ["ffce97", col, "d99777"]], *contour)
    P(
        "ac675b",
        (43, -66),
        (70, -50),
        (68, 15),
        (60, 56, 59, 66 + jaw),
        (22, 100 + jaw, 10, 97 + jaw),
        (-12, 97 + jaw),
        (-32, 96 + jaw, -49, 76 + jaw),
        (0, 91 + jaw, 27, 82 + jaw),
        (50, 56, 41, 37),
        (51, 19),
        (53, -29),
    )
    P("ffda9d", (-67, -38), (-34, -66), (16, -73), (-38, -31, -65, -18))
    P("b9765e", (3, -8), (4, 16, 13, 28), (0, 34), (-12, 29), (2, 26))
    L("7a423e", 1.65, (-11, 29), (-6, 28, -1, 32), (8, 29, 11, 29))
    L("ffdea3", 3, (-2, 7), (-6, 22))
    L("864253", 1.2, (-9, 76 + jaw), (1, 79 + jaw, 10, 75 + jaw))
    # Swept wet fringe, the part is on his left.
    P(
        G(-106, -10, "f2c07b", "b98049", "69443a"),
        (-70, 4),
        (-81, -44, -80, -88, -36, -100),
        (-3, -113, 36, -102, 43, -88),
        (69, -87, 85, -52, 69, 7),
        (58, -12),
        (55, -53, 37, -68),
        (17, -53, -28, -57, -54, -35),
        (-64, -27, -70, 4),
    )
    P(
        "784432",
        (-73, -17),
        (-62, -61, -19, -49, 36, -74),
        (14, -51, -20, -52, -45, -40),
        (-62, -32, -64, -13),
        (-68, -1),
    )
    L("ffe29d", 3, (-74, -41), (-65, -105, 1, -105, 32, -91))
    for i in range(3):
        L(
            "eeb670",
            1.6,
            (-68 + 5 * i, -40 - i * 7),
            (-44, -83 - i * 9, 8, -68 - i * 9, 32, -86 - i * 2),
        )
    L("ffd293", 2, (44, -83), (67, -74, 65, -42))
    P(
        "90553a",
        (38, -73),
        (1, -37, -20, -54, -44, -25),
        (-30, -54, 16, -56, 38, -73),
    )
    L("ffecb3", 2.1, (-70, -18), (-68, 12), (-61, 48))
    for s in (-1, 1):
        eye(s)


def sleeve(side, swing, follow):
    # Project the two links onto the mirror plane. The elbow leads the wrist.
    tr(0, 0, side, 0, 1)
    drive = side * swing
    reach = 0.5 + 0.5 * side * follow
    ex = 215 - 28 * drive - 12 * drive**2
    ey = 297 - 28 * drive - 38 * drive**2
    wx = 173 - 78 * reach**1.5
    wy = 402 - 216 * reach
    rim = "edac71" if side < 0 else "74cadd"
    tr(168, 140, 1, -v.degrees(v.atan2(ex - 168, ey - 140)))
    n = v.hypot(ex - 168, ey - 140)
    P(
        X(-50, 54, "070c19", "1c3048", "35506a", "162338", "526a7c"),
        (-54, 5),
        (-56, -58, 30, -60, 48, -10),
        (55, 12, 43, n - 35, 40, n),
        (37, n + 54, -39, n + 54, -40, n),
    )
    L(rim, 2, (0, -40), (38, -38, 50, -15, 49, 21), (43, n - 22))
    P("82102336", (-43, 21), (38, n - 37), (-37, n - 70), (21, n - 24), (-38, n + 9))
    P(
        "365898be",
        (0, -35),
        (30, -32, 41, -16, 42, 18),
        (36, 9),
        (31, 31),
        (28, -17, 0, -35),
    )
    L("97c3d6e0", 1.3, (17, -31), (31, -24, 36, -10))
    L("7399bed8", 2, (41, n - 38), (5, n - 45), (-17, n - 56))
    pop()
    tr(ex, ey, 1, -v.degrees(v.atan2(wx - ex, wy - ey)))
    n = v.hypot(wx - ex, wy - ey)
    r = 26 + 5 * reach
    P(
        X(-43, 43, "081424", "1b2940", "425d76", "192d47", "080e20"),
        (-39, -6),
        (-25, -54, 36, -47, 42, 0),
        (46, n * 0.45, r, n),
        (-r, n),
        (-47, 22),
    )
    L("8798c9dd", 2, (-37, 1), (-36, n * 0.7, -r + 4, n - 8))
    P("73122032", (-40, 16), (33, 0), (-24, 24), (25, 23), (-31, 34))
    L("738ea7bd", 1.6, (-36, 17), (25, 3))
    # Cuff and curled fist in one wrist transform, thumb crossing the fingers.
    tr(0, n, r / 33, 9 * drive)
    P(X(-33, 33, "869eae", "c8d1d1", "415675"), (-29, -4), (30, -4), (27, 9), (-26, 9))
    P(
        X(-31, 32, "8b4940", "edab79", "c17a5b", "793f3d"),
        (-21, 7),
        (-30, 28),
        (-30, 47, -22, 58),
        (-14, 65, 16, 63, 23, 54),
        (30, 45, 29, 25, 20, 7),
    )
    P("90493e", (-22, 14), (-29, 30, -26, 49), (-16, 59, 3, 61), (7, 51), (-8, 23))
    for j in range(3):
        y = 30 + j * 10
        P(
            G(y - 5, y + 7, "e99b6f", "bd7154", "884442"),
            (-29 + j * 2, y + 2),
            (-29 + j, y - 9, -6, y - 5),
            (-2, y, 1, y + 6, -9, y + 6),
            (-24 + j, y + 8, -29 + j * 2, y + 2),
        )
    P(
        G(18, 46, "f7bd83", "df8961", "ae614b"),
        (17, 12),
        (1, 12, -7, 15, -18, 27),
        (-25, 38, -21, 49, -14, 48),
        (-7, 46, -7, 38, -4, 34),
        (11, 34, 22, 22, 17, 12),
    )
    L("f8c58f", 1.8, (-21, 34), (-18, 25, -5, 18))
    pop()
    pop()
    pop()


def actor(i, *, wet=True):
    loss = S(i, 39, 61)
    drop = S(i, 49, 62)
    phase = 0.36 * i + 0.36 - 0.0011 * max(i - 36, 0) ** 2
    swing = sin(phase)
    breath = -cos(2 * phase - 0.6)
    sc = 2.84 / (1 + 0.007 * i + 0.00018 * i * i)
    x = -63 - 26 * S(i, 12, 58) + sc * 15 * cos(phase - 0.4)
    y = -47 + sc * (10 * breath + 8 * drop - 9 * beat(i, 6, 6))
    tr(x, y, sc, -3 + 3 * S(i, 8, 35))
    tr(-9 * swing, 0, 1, -5.7 * swing)
    P(
        X(-204, 204, "516071", "1c3046", "0b1326", "18263a", "081324", "334863"),
        (-57, 65),
        (-109, 91, -181, 88, -200, 123),
        (-153, 295),
        (-143, 524),
        (147, 520),
        (156, 285),
        (201, 122),
        (176, 95, 115, 93, 56, 66),
    )
    P("0b1021", (-92, 85), (0, 362), (96, 87))
    P(G(87, 252, "788da2", "d5dbd9", "64778d"), (-63, 84), (66, 84), (5, 299))
    P("a35d4c", (-50, 34), (46, 40), (51, 101), (1, 147), (-52, 99))
    P("753743", (-49, 58), (43, 57), (44, 98), (4, 127), (-47, 97))
    for s in (-1, 1):
        tr(0, 0, s, 0, 1)
        P(
            G(65, 305, "51657a", "213754", "0b162a", "34445b"),
            (52, 61),
            (110, 96),
            (89, 121),
            (127, 130),
            (5, 343),
            (60, 110),
        )
        L("8ca1bccd", 1.7, (52, 65), (109, 96), (89, 121), (127, 130), (22, 313))
        L("86d7eeff", 2.4, (111, 90), (154, 101), (180, 105))
        P("80102032", (127, 206), (98, 260), (141, 228), (85, 337), (148, 290))
        P(
            G(84, 166, "687c92", "e0dcd2", "899db1"),
            (48, 72),
            (68, 95),
            (41, 167),
            (7, 140),
            (43, 108),
        )
        pop()
    k = -30 * sin(phase - 0.94) - 11
    P(
        X(-44, 40, "310f20", "8e2235", "390f24"),
        (-11, 155),
        (12, 156),
        (k + 29, 227, k / 2 + 17, 275),
        (1, 319),
        (k - 20, 235, -11, 155),
    )
    P(
        G(130, 166, "ca4743", "72162a", "310c24"),
        (-23, 139),
        (1, 130),
        (22, 140),
        (10, 165),
        (-10, 164),
    )
    L("e5785b", 1.5, (-19, 139), (2, 133), (13, 136))
    for s in (-1, 1):
        sleeve(s, swing, sin(phase - 0.32))
    pop()
    aperture = ramp(
        i,
        [
            (0, 0.25),
            (5, 0.64),
            (10, 0.38),
            (16, 0.08),
            (24, 0.37),
            (30, 0.24),
            (38, 0.45),
            (51, 0.18),
            (62, 0.31),
        ],
    )
    blink = max(beat(i, 17, 1.05), beat(i, 51, 1.1))

    def eye(s):
        tr(s * 30, 0, s * 0.86, 0, 1)
        h = (5.65 + 1.25 * beat(i, 3, 7) - 0.7 * drop) * (1 - blink)
        P("54382138", (-21, -10), (-13, -20, 17, -24, 24, -6), (18, 3), (-17, 4))
        shape = [
            (-16, 2),
            (-9, -1.34 * h, 8, -1.36 * h, 17, 0),
            (11, 0.88 * h, -6, 0.9 * h, -16, 2),
        ]
        P(G(-9, 9, "aea1a2", "fff6e9", "ffe4cd"), *shape)
        c.save()
        c.clipPath(path(shape), True)
        tr(-1 + s * (1.1 + 2.1 * S(i, 24, 28) - 4 * drop), -0.7 + 1.7 * drop)
        E("162135", 0, 0, 7, 7.8)
        E(G(-6, 7, "16243c", "457482", "a5c1bb"), 0, 0, 6, 6.8)
        E("101324", 0, 0, 4.35, 5.25)
        E("ffffff", -2.85 * s, -3, 1.1, 1.05)

        pop()
        c.restore()
        P(
            "271e30",
            (-17, 2),
            (-8, -1.8 * h - 2, 10, -1.6 * h - 2, 20, -2),
            (14, 1),
            (8, -1.12 * h, -7, -1.26 * h, -17, 2),
        )
        L("994e46", 1, (-10, 9), (3, 14, 15, 7))
        L("9d593e", 0.9, (17, 4), (22, 6))
        b = -14 - 5 * loss - 7 * beat(i, 5, 6) + s * 1.4
        z = -19 + 3 * loss + 1.6 * sin(phase)
        P(
            "512938",
            (-22, b),
            (-18, b - 7),
            (5, z - 5),
            (14, z - 2),
            (22, z + 6),
            (8, z + 1),
            (-17, b + 2),
        )
        L("ab6242", 1.2, (-20, b - 6), (4, z - 6, 14, z - 3))
        pop()

    tr(
        11 * swing + 4,
        4 * drop - 3 * breath,
        1.025,
        4 * sin(phase - 0.65) - 3 * loss,
        1 - 0.048 * drop,
    )
    jaw = 8 * aperture
    portrait(eye, jaw)
    # Tense, parted lips. Keep the corners pinned while the lower lip moves.
    h = aperture * 18
    tr(-1, 53 + jaw * 0.2, 1.02, 1.5 * sin(phase))
    P(
        "ad5e51",
        (-24, 4),
        (-13, -3 - h * 0.26, -5, -4 - h * 0.26, 0, -3 - h * 0.26),
        (7, -5 - h * 0.26, 19, -1, 23, 4),
        (12, h * 0.8 + 5, -11, h * 0.9 + 6, -24, 4),
    )
    P(
        "401c26",
        (-23, 4),
        (-16, -1 - h * 0.28, -6, -2 - h * 0.27, 0, -1 - h * 0.28),
        (9, -3 - h * 0.24, 20, 1, 23, 4),
        (13, h * 0.74, -9, h * 0.77, -23, 4),
    )
    if h > 2:
        P(
            "ecd4b6",
            (-16, 1 - h * 0.17),
            (-7, -2 - h * 0.22, 7, -2 - h * 0.22, 16, 1 - h * 0.17),
            (10, 1, -11, 1, -16, 1 - h * 0.17),
        )
    L("dc9270", 1.3, (-9, h * 0.62 + 3), (-4, h * 0.73 + 4, 5, h * 0.67 + 3))
    L("985246", 1.5, (-11, h * 0.72 + 8), (2, h * 0.75 + 10, 9, h * 0.72 + 8))
    pop()
    for side in (-1, 1):
        tr(0, 0, side, 0, 1)
        P("338b4742", (63, 11), (54, 31), (33, 33), (51, 25))
        L("62a75642", 1.1, (15, 31), (21, 34, 26, 43))
        L("74995342", 1, (23, 54), (26, 58, 25, 61))
        pop()
    # Damp temple locks, beard shadow, passing neon on the far cheek.
    jaw = 8 * aperture
    C = [
        (-72, -44),
        (-83, -111, 2, -119, 43, -88),
        (85, -80, 73, -25, 68, 11),
        (64, 45, 59, 66 + jaw),
        (36, 86 + jaw, 24, 96 + jaw, 8, 97 + jaw),
        (-17, 98 + jaw),
        (-32, 98 + jaw, -57, 72 + jaw, -61, 62 + jaw),
        (-71, 12),
    ]
    c.save()
    c.clipPath(path(C), True)
    R(
        X(-73, 72, "4fffde83", "00ff9a54", "17215d90", "5a233868", "92352042"),
        -80,
        -120,
        80,
        112,
    )
    R(G(38, 110, "00222255", "59333047"), -80, 38, 80, 110)
    glow(-61, -19, 93, "ff992b", int(28 + 68 * beat(i, 12, 8)))
    glow(71, 28, 69, "ff2041", int(60 + 106 * beat(i, 31, 9)))
    c.restore()
    for j in range(6):
        L(
            "96ffdf94",
            1.2,
            (-71 + j * 3, -45 - j * 6),
            (-59, -92 - j * 3, 2, -80 - j * 5, 36, -90),
        )
    P(
        "855033",
        (34, -72),
        (18, -52, -29, -56, -37, -20 + 3 * breath),
        (-38, -51, 12, -54, 34, -72),
    )
    L("ffcf86", 1, (-37, -28 + 3 * breath), (-27, -58, 17, -49, 36, -73))
    L("ffbf78", 1.6, (-68, 10), (-59, 58), (-42, 77 + jaw))
    L("f37259", 2, (67, 8), (64, 41, 54, 65 + jaw))
    if wet:
        for a, b in [(-52, 12), (48, -18), (-18, -45), (54, 32), (-48, 44), (15, 34)]:
            b += i * 0.23
            E("42522834", a, b, 1.15, 2.25)
            E("ccffedc5", a - 0.45, b + 0.69, 0.72, 1.2)
            L("72ffe9c4", 0.52, (a, b - 8), (a, b))
    pop()
    pop()


glass = [
    (-755, -245),
    (-727, -356, -649, -393, -502, -408),
    (-114, -460, 415, -421, 618, -343),
    (705, -307, 736, -183, 738, 110),
    (739, 303, 684, 339, 531, 368),
    (209, 435, -316, 435, -570, 348),
    (-756, 288, -800, -29, -755, -245),
]


def rain(i, n, w, h):
    rng = random.Random(243)
    for j in range(n):
        x = rng.uniform(-w, w)
        y = rng.uniform(-h, h)
        r = rng.uniform(0.6, 1.9)
        x = (x + r * i * 8 + w) % (2 * w) - w
        y = (y + r * i * 53 + h) % (2 * h) - h
        L("52cceeff", r, (x, y), (x + 6 * r, y + 36 * r))


def beads(i):
    # Sample the reflection before painting highlights. Each large drop
    # inverts a wider patch of light, fixed to the vibrating glass.
    reflected = v.C.s.makeImageSnapshot()
    matrix = c.getTotalMatrix()
    rng = random.Random(2719)
    for j in range(610):
        x = rng.uniform(-870, 850)
        y = rng.uniform(-505, 480)
        r = 1 + rng.random() ** 3 * 9
        if abs(x + 30) < 270 and -240 < y < 185:
            r *= 0.24
        if r < 1.1:
            continue
        d = max(0, i - j % 47) ** 1.37 * 0.59 if j % 7 == 0 else 0
        if d:
            L("43bbdefe", r * 0.7, (x, y), (x + d * 0.14, y + d))
        x += d * 0.14
        y += d
        if r > 3:
            u, w = matrix.mapXY(x, y)
            radius = r * matrix.getScaleX()
            if -radius < u < 1080 + radius:
                c.save()
                c.resetMatrix()
                c.translate(u, w)
                c.clipPath(
                    skia.Path().addOval(
                        skia.Rect.MakeLTRB(-radius, -radius * 1.29, radius, radius * 1.29)
                    ),
                    True,
                )
                c.scale(-0.36, -0.36)
                c.drawImage(
                    reflected,
                    -u + radius * 0.42,
                    -w - radius * 1.8,
                    skia.SamplingOptions(skia.FilterMode.kLinear),
                )
                c.restore()
        E("62061321", x, y, r, r * 1.29)
        E("7eacc4ca", x, y + r * 0.48, r * 0.82, r * 0.61)
        E("dcf9ffff", x - r * 0.39, y - r * 0.72, r * 0.28, r * 0.33)
        E("a9ffe3ac", x + r * 0.27, y + r * 0.88, r * 0.38, r * 0.19)


def frame(i):
    outside = city(i, True)
    inside = city(i, False)
    begin(1080, 1920)
    image(outside, 0, 0, 1080, 1920)
    R(G(0, 1800, "5900142b", "16182741", "d3040d1b"), 0, 0, 1080, 1920)
    rain(i, 196, 1100, 1920)
    # Beltline and leather sill inside the car
    q = 57 * sin(i * 0.068)
    tr(0, q)
    P(
        G(1250, 1860, "57738c", "131d2b", "050914", "131f2f"),
        (-20, 1560),
        (1100, 1210),
        (1100, 2000),
        (-20, 2000),
    )
    L(
        X(0, 1050, "181b28", "abada9", "de8550", "213044", "52799b"),
        21,
        (-10, 1570),
        (1100, 1211),
    )
    L("101121", 38, (-10, 1516), (1100, 1166))
    L("c2463b", 3, (-10, 1716), (1100, 1356))
    glow(1022, 1368, 400, "e81521", 66)
    pop()
    k = S(i, 6, 56)
    zoom = 1.38 + 0.10 * beat(i, 6, 5) - 0.66 * k + 0.045 * S(i, 54, 62)
    jitter = 1.2 + 2.3 * k
    tr(
        567 + 73 * sin(i * 0.085) - 47 * k + jitter * sin(i * 2.15),
        849 - 68 * k + 12 * sin(i * 0.27) + jitter * sin(2.51 * i),
        zoom,
        -6 + 9 * k + 1.6 * sin(i * 0.108) + 0.23 * sin(i * 1.93),
    )
    # Diecast support, painted cover, rolled edge and recessed rubber gasket
    P(
        G(166, 724, "172d43", "040912", "34506b", "0e1726", "030713"),
        (238, 280),
        (562, 137),
        (909, 361, 1098, 244),
        (1450, 419),
        (1157, 684),
        (621, 543, 434, 434, 238, 280),
    )
    L("859aa6", 5, (397, 347), (606, 464, 903, 512, 1120, 484))
    L("c43732", 3, (453, 378), (680, 507, 912, 489, 1120, 498))
    for scale, y, col in [
        (
            1.187,
            12,
            G(-489, 540, "537396", "13263d", "050910", "050910", "18283d", "050914"),
        ),
        (1.18, 7, X(-878, 830, "1c283b", "efad6e", "51728b", "111f36", "4f6984")),
        (
            1.173,
            14,
            G(
                -490,
                534,
                "152638",
                "060912",
                "192b41",
                "050815",
                "0a1223",
                "344763",
                "060915",
            ),
        ),
        (1.111, 8, G(-460, 465, "7a99ab", "172437", "070e17", "0c1a28", "030514")),
        (1.102, 12, G(-483, 440, "132a3a", "060b14", "060918", "060811", "3b5467")),
        (1.045, 2, X(-820, 802, "161c25", "536c7d", "bc935d", "314761", "152437")),
        (1.038, 1, "070c15"),
        (1.009, 0, G(-420, 426, "35465a", "060c1c", "94bbd2")),
    ]:
        tr(0, y, scale)
        P(col, *glass)
        pop()
    c.save()
    c.clipPath(path(glass), True)
    tr(3 * sin(i * 2.6), 4 * cos(i * 2.1), 1, 0.26 * sin(i * 1.74))
    image(inside, -906, -651, 1812, 1302)
    # Small strip of reflected door
    P(
        X(517, 745, "588499", "152438", "040916", "12263b"),
        (493, 61),
        (590, -99),
        (838, -223),
        (846, 444),
        (632, 440),
    )
    L("e7b577", 5, (495, 65), (831, -7))
    L("e63c37", 8, (501, 72), (827, 14))
    rain(i, 430, 810, 520)
    actor(i)
    rain(i, 64, 810, 520)
    R(
        G(-426, 413, "98223953", "08183653", "0e234574", "74112639"),
        -820,
        -520,
        840,
        506,
    )
    glow(-621 + 8 * i, -270, 493, "ff962a", 104)
    glow(523, 131, 330, "ff1f28", 80)
    a = -690 + 20 * i
    P(
        X(a - 190, a + 170, "00aadaff", "24bdedff", "00aacdff"),
        (a - 55, -471),
        (a + 270, -471),
        (a + 11, 432),
        (a - 296, 430),
    )
    L("3cb9deed", 2, (a + 176, -450), (a - 88, 430))
    pop()
    beads(i)
    c.restore()
    pop()
    buf = v.C.b[:, :, :3].copy()
    bloom = blur(cv2.subtract(cv2.resize(buf, (270, 480)), (164, 156, 145)), 5.4)
    buf = cv2.addWeighted(buf, 1, cv2.resize(bloom, (1080, 1920)), 0.38, 0)
    noise = np.empty((1920, 1080), np.int16)
    cv2.setRNGSeed(i + 1)
    cv2.randn(noise, 0, 2.1)
    return cv2.cvtColor(cv2.add(buf, cv2.merge([noise] * 3), dtype=cv2.CV_8U), cv2.COLOR_RGB2BGR)


def render(frames):
    start = time.time()
    for i in frames:
        target = out / f"rmirror{i}.jpg"
        ok, jpg = cv2.imencode(".jpg", frame(i), [cv2.IMWRITE_JPEG_QUALITY, 98])
        if not ok:
            raise OSError(target)
        with target.open("xb") as file:
            file.write(jpg)
        if i % 10 == 0 or i == 62:
            print(i, round(time.time() - start, 1), flush=True)


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor

    with ProcessPoolExecutor(max_workers=3) as pool:
        list(pool.map(render, [range(k, 63, 3) for k in range(3)]))
