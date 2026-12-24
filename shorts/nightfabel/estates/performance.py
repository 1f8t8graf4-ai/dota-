"""Two ink treatments of the same character. All artwork is constructed here."""

import math
import os
import random
import sys
from functools import lru_cache

import numpy as np

from acting import Boss, ease
from canvas import Canvas, cv2, skia


def start(C, x, y, angle=0, sx=1, sy=None):
    C.c.save()
    C.c.translate(x, y)
    C.c.rotate(angle)
    C.c.scale(sx, sx if sy is None else sy)


def grad(x, y, u, v, *cols):
    return [x, y, u, v, list(cols)]


def shape(points):
    p = skia.Path()
    p.moveTo(*points[0])
    for q in points[1:]:
        {2: p.lineTo, 4: p.quadTo, 6: p.cubicTo}[len(q)](*q)
    p.close()
    return p


def clip(C, points):
    C.c.save()
    C.c.clipPath(shape(points), True)


def box(C, col, x, y, w, h, r=0, stroke=0):
    C.c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, C.paint(col, stroke))


def halo(C, col, x, y, r, s, opacity=120):
    start(C, x, y, 0, r, s)
    co = int(col, 16)
    paint = skia.Paint()
    paint.setShader(
        skia.GradientShader.MakeRadial(
            (0, 0), 1, [co + (opacity << 24), co + ((opacity // 3) << 24), co]
        )
    )
    C.c.drawCircle(0, 0, 1, paint)
    C.c.restore()


def eye(C, b, side, flat):
    P, O = C.path, C.oval
    left = side == -1
    start(
        C,
        side * 43,
        -2 + (1 if left else 0),
        -side * 2,
        side * (1 + side * 0.093 * b.yaw),
        1,
    )
    lift = (7 if left else 4) * b.brow
    h = (
        (1 - 0.20 * ease(b.t, 5.25, 5.94))
        * (1 - b.close)
        * (1 - 0.41 * b.eyes)
        * (0.61 if flat else 0.84)
    )
    ink = "39282c" if not flat else "302535"
    if flat:
        # Keep the lids heavy even in the open pose.
        O("b98179", 1, 3, 23, 13)
        P("a66e6b", [(-24, 2), (-7, -16, 16, -11, 25, 0), (10, 7), (-12, 5)])
        P("915e60", [(-14, 12), (1, 17, 14, 11)], 1.35)
        P(ink, [(-23, 4 - h * 4), (1, 3 - h * 9, 24, 1 - h * 4)], 2.5)
        P(ink, [(-24, -13 - lift), (8, -21 - lift, 24, -14 - lift)], 3.7)
        if h > 0.04:
            lid = [
                (-22, 5 - 6 * h),
                (21, 3 - 7 * h),
                (7, 4 + 10 * h, -11, 5 + 7 * h, -22, 5 - 6 * h),
            ]
            P("f6e3d3", lid)
            clip(C, lid)
            O(ink, side * (-6 + 4 * b.eyes), 1 + 5 * b.eyes, 7, 9)
            C.c.restore()
        P(ink, [(-23, 5 - 6 * h), (22, 3 - 7 * h)], 3.1)
        C.c.restore()
        return
    if not flat:
        P(
            "b67561",
            [
                (-28, -20 - lift),
                (-4, -20 - lift),
                (24, -17),
                (31, -9),
                (23, 3),
                (8, 7),
                (-21, 4),
            ],
        )
        P("e4a77f", [(-18, 10), (10, 12), (25, 4), (22, 18), (-1, 23)])
        P("92574b", [(-17, 9), (3, 16, 22, 6), (15, 14, 2, 14)])
        P("ffdab0", [(-6, -14 - lift), (15, -15 - lift), (22, -10), (3, -12)])
    q = 4 - h * 4
    top = [(-21, 4), (-15, 4 - 12 * h, 6, 6 - 15 * h, 23, 1)]
    if h > 0.03:
        aperture = top + [(11, 2 + 8 * h, -4, 7 + 5 * h, -21, 4)]
        P("f6dfc9" if not flat else "ecdbcc", aperture)
        clip(C, aperture)
        x = side * (-6 + 4 * b.eyes + 0.8 * math.sin(b.t * 2))
        O(ink, x, q - 1 + 4 * b.eyes, 8.2, 8.8)
        if not flat:
            O("665041", x, q + 4 * b.eyes, 6, 6.8)
            O("251e2b", x, q - 1 + 4 * b.eyes, 4, 5.8)
            P("403c2735", [(-23, -20), (26, -20), (26, -1), (3, -4, -23, 4)])
            O("fff8d8", x - 2.6 * side, q - 3 + 4 * b.eyes, 1.7, 1.6)
        C.c.restore()
    P(ink, top + [(26, 0), (12, -2 - 16 * h, -15, 2 - 16 * h, -21, 4)])
    P(ink, top, 1.5 if not flat else 2.4)
    if not flat:
        P("865043", [(-18, -5), (3, -12, 21, -4)], 1.2)
        P("995c4b", [(23, 3), (30, 5)], 1)
    P(
        "594038" if not flat else ink,
        [
            (-27, -13 - lift),
            (-26, -20 - lift),
            (-20, -20 - lift),
            (6, -25 - lift, 18, -23 - lift, 29, -12 - lift),
            (14, -16 - lift),
            (-14, -12 - lift, -22, -12 - lift),
        ],
    )

    C.c.restore()


def mouth(C, b, flat):
    span, gap, teeth, purse = b.lips
    start(C, -2 - purse * 5, 59 + gap * 1.6, 1, span * (0.88 if flat else 1), 1)
    P = C.path
    h = gap * 21
    if not flat:
        P(
            "a25549",
            [(-31, 4), (-10, -5, -5, -2), (0, -1), (7, -2), (30, 4), (12, 4), (-20, 5)],
        )
        P("ca7d67", [(-29, 4), (-6, 13 + h, 13, 13 + h, 29, 4), (7, 1 + h)])
        P("975947", [(-14, 14 + h), (5, 18 + h, 16, 13 + h), (2, 20 + h, -10, 17 + h)])
    lip = [(-29, 5 + 5 * gap), (-13, -1 - 2 * gap, 10, -1 - 2 * gap, 29, 5 + 5 * gap)]
    if gap > 0.015:
        aperture = lip + [(24, 5 + h, 4, 3 + h), (-21, 4 + h, -29, 5 + 5 * gap)]
        P("4a252c", aperture)
        clip(C, aperture)
        P(
            "f6dbbf",
            [
                (-21, -6),
                (23, -6),
                (22, 1 + teeth * 6),
                (4, 4 + teeth * 6, -21, 2 + teeth * 6),
            ],
        )
        if gap > 0.46:
            C.oval("b9635d", -5, 6 + h, 18, 8)
        C.c.restore()
    P("4b2c31" if not flat else "432636", lip, 2.1 if not flat else 3.1)
    C.c.restore()


def face(C, b, flat):
    P = C.path
    f = b.yaw
    d = b.pitch
    mx = -9 - 18 * f
    j = 8 * b.lips[1]
    start(C, *b.head[:2], b.roll, b.size)
    for side in (-1, 1):
        start(C, side * 94, 12, -side * 6, side, 1)
        P(
            "c58570" if flat else "b86f5b",
            [(-9, -12), (6, -42, 27, -28, 20, -7), (18, 1), (12, 41, -5, 25)],
        )
        if not flat:
            P("864742", [(3, -9), (15, -28, 20, -16, 11, 1), (10, -7, 4, 9), (0, 14)])
            P("ffc799", [(1, -20), (17, -35, 20, -21, 21, -11)], 2)
        C.c.restore()
    contour = [
        (-95, -31),
        (-98, -105, -65, -138, -8, -139),
        (59, -144, 94, -113, 95, -38),
        (94, 12),
        (99, 53, 90, 78 + j * 0.4),
        (76, 105 + j, 39 + mx * 0.4, 119 + j),
        (18 + mx * 0.45, 125 + j, -16 + mx * 0.5, 121 + j),
        (-53 + mx * 0.52, 110 + j, -74 + mx * 0.3, 84 + j * 0.6),
        (-92, 67, -93, 40),
        (-94, 17),
    ]
    P(
        "d7a38e" if flat else grad(-73, -52, 70, 43, "ffcf9f", "ecaa82", "ce896e"),
        contour,
    )
    clip(C, contour)
    if flat:
        P(
            "b47f75",
            [
                (-112, 49),
                (-56, 93, -27, 96),
                (23, 102, 67, 62),
                (80, -60),
                (40, -121),
                (117, -113),
                (115, 138),
                (-82, 130),
            ],
        )
    else:
        P(
            "f8bd91",
            [
                (-108, -110),
                (-38, -94),
                (40, -94),
                (52, -50),
                (34, -30),
                (-43, -30),
                (-102, -9),
            ],
        )
        P("ffdaa8", [(-106, -85), (-39, -104), (-65, -57), (-58, -36), (-99, -29)])
        P("df9671", [(-105, 4), (-59, 25), (-66, 65), (-51, 95), (-90, 64)])
        P(
            "b3705d",
            [
                (28, -110),
                (76, -45),
                (71, -4),
                (58, 29),
                (47, 36),
                (38, 70),
                (21, 88 + j),
                (6, 108 + j),
                (-26, 113 + j),
                (-70, 92),
                (-47, 132),
                (101, 136),
                (112, -120),
            ],
        )
        P(
            "985753",
            [
                (77, -14),
                (102, 2),
                (96, 88),
                (32, 130 + j),
                (-53, 135 + j),
                (-79, 82),
                (-36, 109 + j),
                (0, 114 + j),
                (42, 92 + j),
                (70, 64),
                (84, 37),
            ],
        )
        P(
            "e4a582",
            [
                (-66, 68),
                (-30, 84 + j),
                (10, 81 + j),
                (3, 93 + j),
                (-26, 104 + j),
                (-53, 96 + j),
            ],
        )
        P("edad86", [(0, 20), (41, 8), (68, 20), (36, 39), (19, 61)])
        P("ffd19d", [(-91, -2), (-90, 35), (-74, 70), (-84, 26)])
        P("ffe2b7", [(-98, -88), (-87, -78), (-90, -19), (-87, 25), (-99, 4)])
    C.c.restore()
    P("65313b60" if not flat else "66312131", contour, 1.5)
    # Receding temples, combed side part. Keep the hair mass for both treatments.
    hair = "41323b" if flat else grad(-75, -115, 53, -63, "937161", "684838", "483239")
    P(
        hair,
        [
            (-95, 3),
            (-105, -83, -88, -101),
            (-84, -119, -69, -117),
            (-50, -142, -21, -148),
            (19, -147, 37, -141),
            (88, -129, 95, -84),
            (103, -54, 95, 0),
            (82, -1),
            (74, -49),
            (57, -80),
            (51, -95),
            (32, -98),
            (-5, -93, -30, -104, -50, -115),
            (-63, -111, -78, -99),
            (-86, -50),
            (-88, -1),
        ],
    )
    P(
        "756068" if flat else "a3806e",
        [
            (61, -92),
            (83, -69, 96, -71),
            (92, -55),
            (81, -62),
            (93, -41),
            (92, -6),
            (83, -3),
            (76, -51),
        ],
    )
    if not flat:
        P(
            "89614a",
            [
                (-69, -118),
                (-9, -169, 48, -141, 74, -113),
                (34, -123, -16, -98, -69, -118),
            ],
        )
        for i in range(5):
            P(
                "ac8061" if i % 2 else "644033",
                [
                    (-66 + i * 6, -119 + i * 3),
                    (-26, -144 + i * 5, 14, -154 + i * 6, 65, -120 + i * 4),
                ],
                1.7,
            )
        P("f6d69d", [(-96, -57), (-94, -129, -70, -117), (-45, -140, -16, -146)], 2.8)
        P("67403c", [(71, -86), (80, -63, 96, -65)], 2)
    start(C, mx, 15 * d, 0, 1 - 0.085 * f, 1 - 0.025 * abs(d))
    if not flat:
        P("78ad6952", [(-42, -54 - b.brow * 3), (-12, -47, 20, -48, 43, -55)], 1.4)
        P("57a36451", [(-29, -45), (0, -40, 24, -44)], 1)
    for side in (-1, 1):
        eye(C, b, side, flat)
    tip = -6 - 6 * f
    if flat:
        P("bb8276", [(0, 12), (tip, 32), (tip + 10, 35)])
        P("72414a", [(tip - 4, 32), (tip + 4, 37), (6, 35)], 1.8)
    else:
        P(
            "ca805f",
            [
                (-11, -15),
                (-4, 1),
                (tip - 9, 28),
                (tip - 7, 35),
                (tip + 8, 40),
                (14, 34),
                (14, 27),
                (7, 21),
                (9, -14),
            ],
        )
        P(
            "ffcc97",
            [
                (-8, -11),
                (0, -1),
                (tip + 4, 23),
                (tip + 8, 29),
                (tip - 1, 33),
                (tip - 10, 28),
            ],
        )
        P(
            "965045",
            [(tip - 9, 31), (tip, 35), (7, 30), (15, 32), (tip + 7, 39), (tip - 1, 38)],
        )
        P("663537", [(1, 34), (5, 30, 11, 33), (5, 35)])
        P("a96353", [(17, 34), (27, 40, 32, 55), (24, 41)])
        P("a96353", [(tip - 11, 34), (tip - 21, 40, tip - 24, 54), (tip - 18, 41)])
    mouth(C, b, flat)
    C.c.restore()
    C.c.restore()


def chair(C, b):
    P = C.path
    start(
        C, 413 + 7 * b.lean, 193 - 6 * b.lean, 0.8 - 1.6 * b.lean, 1 - 0.03 * b.lean, 1
    )
    leather = grad(-238, 0, 231, 0, "ad7052", "603635", "381e26", "482731", "211924")
    box(C, "1d1621", -241, 4, 482, 728, 62)
    box(C, leather, -238, 0, 472, 703, 54)
    box(C, "a46a52", -233, 4, 461, 660, 51, 2)
    box(C, "26161f", -205, 19, 400, 630, 43)
    for y, h in [(21, 242), (270, 351)]:
        box(
            C,
            grad(0, y, 0, y + h, "78453c", "48292d", "34202a", "211c27"),
            -202,
            y,
            397,
            h,
            37,
        )
        box(C, "60eaa47b", -192, y + 9, 377, h - 23, 30, 1)
        P(
            "46ffcd9a",
            [(-185, y + 12), (-173, y + 3, -128, y + 3), (146, y + 3), (174, y + 6)],
            2,
        )
        for i in range(4):
            P(
                "60221320",
                [
                    (-193, y + 20 + i * 4),
                    (-184 + i * 5, y + 30 + i * 7, -178 + 10 * i, y + 69),
                ],
                1.5,
            )
    P("ffbb75", [(-238, 298), (-238, 57), (-236, 3, -189, 1), (-104, 1)], 3)
    P("7d514d", [(231, 108), (231, 439)], 2)
    C.c.restore()


def torso(C, b, flat, follow=False):
    P = C.path
    start(C, *b.chest[:2], 3.7, b.scale)
    cloth = (
        "243146"
        if flat
        else grad(-211, -60, 160, 169, "4b6176", "2c4055", "18273a", "132034")
    )
    P(
        cloth,
        [
            (-229, 47),
            (-223, -11, -184, -23),
            (-94, -57),
            (-76, -78),
            (71, -77),
            (99, -54),
            (188, -19),
            (229, -4, 227, 71),
            (209, 352),
            (-198, 372),
        ],
    )
    P("8296a7", [(-208, -1), (-186, -25), (-101, -56), (-87, -53), (-143, -25)])
    P("e1af81", [(-202, -9), (-179, -26), (-89, -61), (-99, -54)])
    P("0e1a2c", [(-105, -36), (46, -43), (114, 28), (-42, 270), (-161, 60)])
    P(
        grad(-87, 0, 74, 35, "e9edf0", "f5f2e7", "9caebf"),
        [(-105, -46), (-66, -93), (53, -99), (92, -39), (-40, 230)],
    )
    if follow:
        anchor = (b.head[0] - b.chest[0]) / b.scale
        P(
            "67404a",
            [
                (anchor - 51, -143),
                (anchor + 48, -142),
                (59, -53),
                (-32, -13),
                (-81, -57),
            ],
        )
        P("472634", [(anchor - 45, -132), (anchor + 44, -138), (49, -73), (-31, -22)])
    else:
        P("965e56", [(-87, -126), (56, -133), (59, -53), (-32, -13), (-81, -57)])
        P("422839", [(-85, -90), (56, -133), (59, -63), (-36, -30)])
    P("738aa5", [(-53, -1), (-9, -7), (29, 111), (-56, 220), (-77, 93)])
    tie = [(-49, 8), (-22, 8), (3, 207), (-37, 227), (-42, 192)]
    P(grad(-71, 60, -14, 69, "162233", "38516f", "20324d"), tie)
    clip(C, tie)
    for i in range(6):
        P("93adc3", [(-96, 69 + 37 * i), (3, 21 + 37 * i)], 3)
        P("566e88", [(-96, 76 + 37 * i), (3, 28 + 37 * i)], 1)
    C.c.restore()
    P("16233d", [(-63, -14), (-37, -28), (-3, -17), (-21, 16), (-49, 12)])
    P("354c66", [(-57, -12), (-38, -24), (-13, -16), (-31, 11), (-49, 5)])
    P("faf9f2", [(-76, -89), (-34, -26), (-74, 31), (-107, -49)])
    P("d7e1ea", [(-34, -26), (55, -88), (85, -44), (22, 29)])
    P("f6f7ed", [(-34, -26), (55, -88), (68, -68), (17, 4)])
    P(
        "35455a" if flat else grad(-80, -35, 129, 195, "526477", "354759", "1a2a3c"),
        [
            (-108, -53),
            (-91, -65),
            (-80, 55),
            (-34, 237),
            (-147, 67),
            (-128, 36),
            (-170, 20),
        ],
    )
    P(
        "334357" if flat else grad(11, 0, 121, 152, "435469", "2a3b50", "192639"),
        [(64, -78), (105, -49), (151, 18), (110, 26), (137, 53), (-52, 277), (26, 48)],
    )
    P("7c8990", [(62, -75), (28, 48), (-47, 262)], 1.6)
    P("657689", [(-93, -62), (-82, 56), (-35, 229)], 1.7)
    if not flat:
        P("1e3045", [(102, 6), (117, 0)], 3)
        P("0f1e32", [(118, 113), (193, 101), (191, 115), (119, 124)])
        P("c8d7e5", [(121, 113), (147, 102), (158, 105), (176, 95), (190, 102)])
        P("415267", [(111, 116), (194, 103)], 3)
        P(
            "8c0c172a",
            [(186, 68), (176, 156), (93, 240), (155, 185), (135, 269), (195, 255)],
        )
        P("9922354e", [(-176, 85), (-90, 215), (-154, 136), (-118, 240), (-182, 194)])
    C.c.restore()


def sleeve(C, arm, flat, layer):
    P = C.path
    for i, (a, z) in enumerate([(arm.shoulder, arm.elbow), (arm.elbow, arm.wrist)]):
        if i != layer:
            continue
        dx, dy = (z - a)[:2]
        L = math.hypot(dx, dy)
        start(C, *a[:2], math.degrees(math.atan2(-dx, dy)))
        wide = 67 if not i else 61
        r = 58 if not i else 45
        end = L if not i else L - 17
        hi = "42556b" if dx < 0 else "303e51"
        ink = "253146" if flat else grad(-wide, 0, wide, 10, hi, "1a293e", "101b2c")
        P(
            ink,
            [
                (-wide, 5),
                (-wide, -69, wide - 10, -65, wide - 3, 6),
                (wide, end * 0.54, r, end),
                (r, end + 62, -r, end + 67, -r, end),
                (-wide, end * 0.4),
            ],
        )
        if not flat:
            P(
                "515e70",
                [(-wide, 18), (-wide, -41, -21, -43), (-wide + 6, -27, -wide, 18)],
            )
            P(
                "78122232",
                [
                    (-r, end - 24),
                    (r - 9, end - 42),
                    (-21, end - 36),
                    (r - 28, end - 61),
                ],
            )
            P("655e7182", [(-r + 8, end - 31), (r - 26, end - 54), (-15, end - 39)])
        if i:
            P("acbcc9", [(-42, L - 23), (41, L - 22), (36, L + 14), (-35, L + 13)])
            P(
                "e6ebeb",
                [(-42, L - 21), (-5, L - 11, 37, L - 21), (37, L + 8), (-38, L + 4)],
            )
            P(
                "132137",
                [
                    (-46, L - 29),
                    (2, L - 13, 45, L - 27),
                    (44, L - 16),
                    (-3, L - 3, -43, L - 15),
                ],
            )
        C.c.restore()


def hand(C, b, side, flat):
    arm = b.arms[side == 1]
    left = side == -1
    P, O = C.path, C.oval
    lift = b.lift if left else 0
    ang = -19 + 10 * b.push - 8 * lift if left else 45 - 6 * b.lean
    s = 1 + 0.09 * b.push - 0.09 * b.release if left else 1
    start(C, *arm.wrist[:2], ang, -s * side, s)
    skin = "dba184" if flat else grad(-47, 26, 38, 61, "ffe0b0", "e6a479", "bf765d")
    if left:
        # A rounded carpal joint bridges the change of projected forearm angle.
        O("df9e76" if not flat else "dba184", 0, 2, 31, 23)
    P(
        skin,
        [
            (-32, -10),
            (26, -8),
            (35, 15),
            (49, 26),
            (62, 41, 69, 55, 61, 62),
            (52, 69, 45, 56, 35, 52),
            (27, 50),
            (20, 67),
            (-46, 60),
            (-43, 21),
        ],
    )
    P(
        "b06b59",
        [(27, 55), (36, 43), (48, 51), (65, 59), (58, 67, 48, 57), (34, 54), (25, 66)],
    )
    for i, (x, y, a, l) in enumerate(
        [(-38, 53, 15, 37), (-19, 57, 6, 46), (1, 56, -3, 52), (21, 50, -13, 48)]
    ):
        tap = 0 if left or i != 3 else max(0, 1 - abs(b.t - 5.73) / 0.21) ** 2
        curl = lift * (0.5 + 0.15 * i) + tap
        start(C, x, y - 6 * tap, a + (1.5 - i) * 6 * curl, 1, 1 - 0.21 * curl)
        d = lift * (11 - i * 2) if left else 6
        P(
            "a76658",
            [(-10, -5), (9, -5), (10, l - 5), (7, l + 6, -8, l + 5, -10, l - 2)],
        )
        P(
            skin,
            [
                (-10, 1),
                (-8, -11, 5, -12, 9, -3),
                (10, l * 0.46),
                (8 - d, l - 4),
                (5 - d, l + 4, -8 - d, l + 4, -9 - d, l - 4),
                (-10, l * 0.48),
            ],
        )
        if not flat:
            P(
                "f3bc94",
                [
                    (-6 - d, l - 4),
                    (-6 - d, l - 13, 5 - d, l - 13, 5 - d, l - 4),
                    (1 - d, l - 1, -6 - d, l - 4),
                ],
            )
            P("a96a5b", [(-6, 13), (-3, 10, 4, 12)], 1)
            P("86ffe7aa", [(-7, -3), (-1, -8, 6, -3)], 1.8)
        if i == 1 and not left:
            P("80503d", [(-9, 1), (10, 0), (10, 8), (-10, 9)])
            P(
                grad(-10, 0, 10, 0, "95643d", "fff8bd", "e9ae55", "915232"),
                [(-10, 0), (9, 0), (10, 6), (-10, 7)],
            )
        C.c.restore()
    if not left:
        box(C, "281e26", -40, -15, 78, 27, 6)
        for r, col in [(24, "5d3c31"), (22, "dfac63"), (19, "fce39a"), (17, "17283a")]:
            O(col, 0, -1, r, r * 0.79)
        for i in range(12):
            q = i * math.pi / 6
            O("fce8bb", 14 * math.cos(q), -1 + 11 * math.sin(q), 1, 0.8)
        P("fce2a5", [(-8, -5), (0, -1), (7, -9)], 1.6)
        P("539db2c5", [(-15, 4), (1, -14), (13, -9), (-8, 10)])
    C.c.restore()


@lru_cache(1)
def skyline():
    C = Canvas(np.zeros((1440, 920, 3), np.uint8))
    R = random.Random(3)
    P = C.path
    box(C, grad(0, 0, 0, 700, "80a5c1", "e7ecec", "f8e4c2"), 0, 0, 920, 1440)
    halo(C, "fff2c6", 170, 293, 450, 460, 225)
    for i in range(3):
        for x in range(-25, 920, 40):
            y = R.randrange(390 + 85 * i, 550 + 90 * i)
            w = R.randrange(40, 105)
            box(C, ["c5c6c4", "a7b3b7", "8099a6"][i], x, y, w, 600)
            box(C, "41fffff1", x, y, w * 0.2, 500)
            for u in range(5):
                box(C, "3fa1bac5", x + u * 9, y + 8, 4, 320)
    for x, y, w in [
        (328, 210, 124),
        (77, 258, 104),
        (169, 116, 128),
        (689, 259, 127),
        (759, 58, 161),
    ]:
        start(C, x, y)
        tower = [(0, 31), (w * 0.66, 0), (w, 18), (w, 774), (0, 774)]
        P(grad(0, 0, 0, 700, "42678a", "85a3b6", "c8c7c1"), tower)
        clip(C, tower)
        box(C, "84365470", w * 0.66, 0, w, 790)
        for j in range(1, 81):
            v = j * 10
            P("70c0d8dd", [(0, v + 29), (w * 0.66, v), (w, v + 18)], 1.9)
            if R.random() > 0.38:
                q = R.randrange(0, 7) * w / 12
                P(
                    R.choice(["7ffff7dc", "3a1a4059", "76fff2be"]),
                    [(q, v + 25 - q * 0.35), (q + 9, v + 22 - q * 0.35)],
                    5,
                )
        for q in range(0, w, 10):
            box(C, "55466881", q, 0, 2, 800)
        for q in [0, w * 0.66, w - 2]:
            box(C, "89ffedc5", q, 0, 3, 800)
        P("35ffffff", [(0, 170), (w * 0.65, 89), (w * 0.65, 150), (0, 413)])
        C.c.restore()
        C.c.restore()
    for x in [57, 249, 718, 904]:
        box(C, "2c3c4c", x, 0, 23, 1110)
        box(C, "758594", x - 3, 0, 4, 1100)
        box(C, "f4debd", x + 22, 0, 2, 1120)
    box(C, "304253", 0, 719, 930, 26)
    halo(C, "ffe6b7", 120, 350, 428, 520, 176)
    return skia.Image.fromarray(
        cv2.GaussianBlur(C.b, (0, 0), 3.3),
        colorType=skia.ColorType.kRGBA_8888_ColorType,
    )


def office(C, b, scale):
    start(C, 360, 540, 0, 1 + (scale - 1) * 0.52)
    C.c.drawImage(
        skyline(), -465 + 3 * b.t, -623, skia.SamplingOptions(skia.FilterMode.kLinear)
    )
    C.c.restore()
    for i in range(36):
        x = (i * 173 + 18 * math.sin(b.t * 0.41 + i)) % 710
        y = (i * 91 + 9 * b.t) % 780
        C.oval("6cffffe3", x, y, 1 + i % 3 * 0.45, 1 + i % 3 * 0.45)


@lru_cache
def typeface():
    return skia.Typeface.MakeFromFile(
        "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
    )


def label(C, x, y, size, words, col):
    f = skia.Font(typeface(), size)
    f.setSubpixel(True)
    C.c.drawString(words, x, y, f, C.paint(col))


def desk(C, b):
    P = C.path
    box(C, grad(0, 860, 75, 1340, "7e4532", "492833", "281e27"), -400, 851, 1590, 700)
    for i in range(93):
        y = 854 + 6 * i
        P(
            "16653120" if i % 2 else "24f2af79",
            [(-150, y), (350, y - 9 * math.sin(i), 790, y + 6)],
            1 + i % 4,
        )
    box(C, "f4bd86", -110, 851, 1000, 3)
    P("1a1720", [(-9, 894), (678, 894), (826, 1260), (-175, 1260)])
    P(
        grad(47, 879, 310, 1210, "49555a", "24303c", "131d2b"),
        [(-9, 891), (678, 891), (825, 1251), (-174, 1251)],
    )
    P("896f51", [(2, 898), (665, 898), (804, 1240), (-146, 1240), (2, 898)], 1.5)
    halo(C, "060917", 391, 878, 449, 82, 239)
    x, y = b.paper
    start(C, x - 23, y + 16, -4, 0.93 + 0.0011 * (y - 907), 0.54 + 0.0005 * (y - 907))
    C.c.skew(-0.19, 0)
    box(C, "90091119", -15, -2, 380, 419, 8)
    box(C, grad(-13, 50, 342, 350, "24515b", "122230"), -19, -12, 380, 418, 7)
    box(C, "bb9052", -13, -6, 367, 399, 4, 2)
    box(C, "a0927d", 1, 5, 344, 380)
    box(C, "e8e1d6", 0, 1, 344, 378)
    box(C, grad(0, 0, 310, 334, "d2cec5", "fffef4", "dddfe1"), -2, -4, 344, 380)
    label(C, 62, 47, 16, "КРЕДИТНЫЙ ДОГОВОР", "1d344c")
    box(C, "516274", 19, 60, 296, 1)
    label(C, 23, 91, 14, "«Рай миллионеров»", "344052")
    label(C, 23, 124, 20, "24 000 000 EUR", "273752")
    for i in range(12):
        box(C, "788190", 23, 150 + 10 * i, 295 if i % 4 != 3 else 170, 2)
    for u in [24, 193]:
        box(C, "4d6271", u, 313, 121, 1.4)
    label(C, 29, 332, 9, "ЗАЁМЩИК", "334859")
    label(C, 200, 332, 9, "БАНК", "334859")
    P(
        "304874",
        [
            (35, 322),
            (89, 260, 90, 286, 52, 312),
            (47, 295, 72, 267, 71, 324),
            (88, 277, 100, 277, 79, 315),
            (91, 307),
            (93, 291, 89, 325, 111, 294),
            (102, 321),
            (146, 295),
        ],
        2.4,
    )
    for dx in [169]:
        P(
            "304874",
            [
                (29 + dx, 319),
                (79 + dx, 266, 45 + dx, 308),
                (85 + dx, 276, 51 + dx, 330),
                (85 + dx, 293),
                (79 + dx, 325, 91 + dx, 275, 95 + dx, 308),
                (108 + dx, 300),
                (103 + dx, 305),
                (138 + dx, 292),
            ],
            2.5,
        )
    C.c.restore()
    # Pen rest.
    start(C, 601, 1107, 11)
    box(C, "66101b23", -9, -95, 27, 198, 12)
    box(
        C,
        grad(-9, 0, 10, 0, "080e1e", "546477", "0e1728", "121625"),
        -10,
        -105,
        20,
        196,
        10,
    )
    for dy in [-96, -24, -17, 77]:
        box(C, grad(-10, 0, 10, 0, "9d693a", "ffecaf", "a67040"), -10, dy, 20, 5, 2)
    box(C, "ecbb72", -5, -94, 4, 61, 2)
    C.c.restore()
    for i, a in enumerate(b.arms):
        x, y = a.wrist[:2]
        halo(
            C,
            "0a1220",
            x + (36 if i == 0 else -35),
            max(943, y + 68),
            120,
            42,
            199 if i or b.lift < 0.1 else int(199 - 98 * b.lift),
        )


def frame(t, flat=False, aa=1):
    b = Boss(t)
    C = Canvas(np.zeros((1280 * aa, 720 * aa, 3), np.uint8))
    C.c.scale(aa, aa)
    # A cut on the eye movement, a return to the desk on the reach.
    if 0.8 <= t < 2.6:
        z = 1.75 + 0.095 * (t - 0.8)
        y = 558
    else:
        z = 1.002 + 0.046 * t / 6.5 + 0.05 * ease(t, 4.12, 6.6)
        y = 640
    office(C, b, z)
    start(C, 360, 640, 0, z)
    C.c.translate(-360, -y)
    chair(C, b)
    for a in b.arms:
        sleeve(C, a, flat, 0)
    torso(C, b, flat)
    face(C, b, flat)
    desk(C, b)
    for a in b.arms:
        sleeve(C, a, flat, 1)
    for s in (-1, 1):
        a = b.arms[s == 1]
        x, w = a.wrist[:2]
        strength = (1 - b.lift) if s < 0 else 1
        halo(C, "191420", x - 46 * s, w + 76, 110, 56, int(116 * strength))
        hand(C, b, s, flat)
    C.c.restore()
    halo(C, "ffdfaf", 0, 242, 364, 422, 56)
    halo(C, "030b19", 707, 1310, 750, 300, 133)
    return cv2.resize(C.output(), (720, 1280), interpolation=cv2.INTER_AREA)


if __name__ == "__main__":
    dst = sys.argv[1]
    os.makedirs(dst, exist_ok=True)
    for arg in sys.argv[2:]:
        n = int(arg)
        for flat, key in enumerate("AB"):
            im = frame(n / 30, flat, 2)
            assert cv2.imwrite(f"{dst}/{key}{n:03}.png", im[:, :, ::-1], [16, 1])
