"""Revised take A. Shared skeleton filmed in profile and looking along the road."""

import sys
from functools import lru_cache
import random
from math import degrees, atan2, cos, sin, hypot, radians, sqrt
from pathlib import Path
import cv2
import numpy as np
import skia
import vadim as v
from vadim import P, L, G, tr, pop, glow, beat, S, K, W, H, district
from stride import marks, posture, travel, drive, dolly, key

CUT = 140
FLOOR = 720
# Rear camera station measured on the same axis as the side camera.
ORIGIN = travel(CUT) - 570


def E(*args):
    v.E(*args)


def segment(a, b, r, s, base, shade, rim, crease=False):
    x, y = a
    dx, dy = b[0] - x, b[1] - y
    h = hypot(dx, dy)
    tr(x, y, 1, -degrees(atan2(dx, dy)))
    P(
        base,
        (-r, 0),
        (-r, -1.23 * r, r, -1.23 * r, r, 0),
        (r * 0.94, h * 0.46, s, h),
        (s, h + s, -s, h + s, -s, h),
        (-0.94 * r, 0.44 * h, -r, 0),
    )
    P(
        shade,
        (-r, 0),
        (-r * 0.45, 0.09 * h),
        (-0.22 * s, 0.7 * h),
        (0.35 * s, h),
        (-s, h),
    )
    L(rim, 1.35, (-r, 0.05 * h), (-r * 0.86, h * 0.59, -s, 0.98 * h))
    if crease:
        P(shade, (-s, h - 10), (s * 0.82, h - 3), (-s, h - 5))
        L("557f8b9b", 1, (-0.84 * s, h - 11), (0.37 * s, h - 6))
    pop()


def shoe(foot, near):
    tr(foot.x, foot.y, 1, foot.angle)
    P(
        "0b1321",
        (-13, 13),
        (-14, -7),
        (-5, -11),
        (7, -9),
        (17, 0),
        (34, 3, 39, 6, 36, 13),
    )
    P(
        "1f2938" if near else "172032",
        (-12, -5),
        (6, -6),
        (20, 2),
        (34, 4),
        (30, 8),
        (10, 7),
        (-13, 9),
    )
    L("666673", 1.45, (12, -1), (22, 4, 34, 4, 36, 8))
    P("070c17", (-13, 9), (36, 10), (36, 14), (12, 14), (1, 12), (-1, 14), (-13, 14))
    L("695c58", 0.85, (-11, 9), (35, 10))
    pop()


def side_leg(leg, near):
    p, k, foot = leg.hip, leg.knee, leg.shoe
    col, shade, rim = (
        ("26334a", "131f34", "65758d") if near else ("152239", "0d1525", "34465c")
    )
    shoe(foot, near)
    segment(p, k, 22, 15, col, shade, rim, True)
    segment(k, foot.ankle, 15, 12, col, shade, rim)
    tr(*k, 1, -degrees(atan2(foot.x - k[0], foot.y - k[1])))
    h = hypot(foot.x - k[0], foot.y - k[1])
    P(col, (-13, 10), (10, 5), (12, h - 6), (14, h + 3), (-13, h + 4), (-10, h - 11))
    P(shade, (-12, h), (-2, h - 6), (12, h + 3), (-13, h + 4))
    L(rim, 0.85, (5, 15), (9, h - 7))
    pop()


def fingers(a):
    x, y = a.wrist
    f = a.open
    tr(x, y, 1, -degrees(atan2(x - a.elbow[0], y - a.elbow[1])) + 5 - 10 * f)
    P(
        G(0, 27, "fac68d", "cc815e", "985451"),
        (-7, -3),
        (7, -2),
        (10, 11),
        (7, 19),
        (-3, 20),
        (-10, 14),
    )
    for j in range(4):
        h = 18 + f * (14 - abs(1.3 - j) * 4)
        u = -7 + j * 4.4
        L(
            "eda975" if j < 2 else "d98d67",
            3.95,
            (u, 11),
            (u + f * (j - 1) * 2, h - 3),
            (u + f * (j - 1) * 2 + 2 * (1 - f), h),
        )
    L("ffd599", 5, (-5, 5), (-11, 10), (-6 - 7 * f, 15 + 2 * f))
    pop()


def arm(a, near):
    p, q, w = a.shoulder, a.elbow, a.wrist
    col, shade, rim = (
        ("384b66", "22334b", "75869d") if near else ("21324a", "142035", "515f77")
    )
    segment(p, q, 19, 14, col, shade, rim, True)
    fingers(a)
    for frac, r1, r2, b, s, l in [
        (1, 10, 9, "c4d2df", "9ca9bb", "e5dcbe"),
        (0.897, 15, 12, col, shade, rim),
    ]:
        end = (q[0] + (w[0] - q[0]) * frac, q[1] + (w[1] - q[1]) * frac)
        segment(q, end, r1, r2, b, s, l)
    L("7c86a0", 1, (p[0] - 13, p[1] - 7), (p[0] - 8, p[1] - 19, p[0] + 6, p[1] - 16))


def head(p, t):
    # The same part, low hairline, rounded chin, ear and amber rim as A.
    tr(*p.head, 0.94, p.pitch)
    P("b47158", (-20, 11), (-17, 42), (6, 45), (12, 17))
    P(
        [-21, 0, 33, -7, ["be7860", "e6a679", "ffd097"]],
        (-27, -9),
        (-24, -40, 24, -43, 28, -19),
        (29, -6),
        (27, -2),
        (35, 7),
        (30, 9),
        (30, 15),
        (28, 19),
        (28, 35, 19, 35),
        (5, 32),
        (-16, 21),
    )
    P("b6755c", (-15, 8), (-4, 20), (6, 28), (22, 35), (8, 34), (-12, 26))
    P(
        G(-46, 23, "ebbe73", "b47a42", "734136"),
        (-25, 22),
        (-39, 9, -43, -34, -10, -42),
        (6, -48, 32, -42, 33, -23),
        (20, -30, 1, -16, -7, -13),
        (-11, 6),
        (-19, 4),
    )
    P("965d37", (-17, 0), (-15, -19, 7, -24, 24, -24), (9, -19, -4, -12, -11, -4))
    L("ffe198", 2.2, (-34, -8), (-33, -39, 3, -52, 23, -34))
    L("e7ac63", 1.2, (-30, -9), (-21, -37, 8, -39, 25, -30))
    L("ebba72", 0.9, (-23, -14), (-11, -33, 6, -29, 21, -29))
    E("df9568", -13, 7, 6, 9)
    L("995443", 1.4, (-16, 7), (-14, -1, -8, 6, -13, 10))
    relax = S(t, 4.52, 5.6)
    tr(0, 0, 1, 0, 1 - 0.6 * S(t, 5.71, 6.26) - 0.93 * beat(t, 5.41, 0.054))
    P("f6dfbd", (12, 1), (18, -4, 25, 0), (21, 4))
    E("2d2832", 21, 1, 2.4, 3.2)
    L("482f31", 1.4, (12, 1), (17, -3, 25, 0))
    pop()
    P(
        "5a3631",
        (11, -9 + 4 * relax),
        (16, -10 + 4 * relax),
        (26, -6 - 4 * relax),
        (25, -4 - 4 * relax),
    )
    P("7a3934", (19, 18), (30, 14), (29, 17 + 4 * beat(t, 4.12, 0.23)), (25, 18))
    pop()


def profile(p, t):
    side_leg(p.legs[-1], False)
    side_leg(p.legs[1], True)
    arm(p.arms[-1], False)
    tr(*p.hip, 1, p.lean)
    x = 5 * p.twist
    tail = p.speed * (26 + 6 * sin(27 * t))
    P(
        [-50, -44, 43, -52, ["122338", "24354c", "34455b", "1a2941"]],
        (-42 - tail, 29),
        (-34, -20, -42, -69, -38, -96),
        (-35, -119, -10, -129, 11, -127),
        (45, -119, 38, -80, 36, -59),
        (36, 5, 42, 22),
        (14 + x, 27),
        (-6 + x, 19),
    )
    P("142339", (-40 - tail, 29), (-15, -18), (8 + x, -7), (-5, 18))
    P("40526c", (5 + x, -119), (36, -107), (28, -96), (38, -88), (31, -35))
    L("e8bb7e", 2, (-39, -74), (-42, -103, -28, -120, -8, -123))
    L("50617a", 1, (-41 - tail, 27), (-10, 18), (5, 22))
    P("d1dce4", (10, -124), (27, -129), (43, -97))
    P("111b2e", (32, -110), (44, -98), (46 + 11 * p.speed, -69), (40, -60))
    P("1c2a3d", (31, -79), (44, -53), (40, 12), (29, 21))
    pop()
    head(p, t)
    tr(*p.hip, 1, p.lean)
    P("b6cadb", (-11, -134), (17, -127), (30, -105), (8, -117), (-12, -124))
    pop()
    arm(p.arms[1], True)


def spray(f, cam):
    # Each splash remains at impact after the sole lifts off.
    for i, (start, _, x, _, _) in enumerate(marks):
        q = (f - start) / 10
        if not 0 < q < 1:
            continue
        rng = random.Random(i)
        for _ in range(29):
            span = rng.uniform(-69, 59)
            h = rng.uniform(12, 104)
            E(
                "%02x" % int(175 * (1 - q)) + "dae8f7",
                x - cam + 9 + q * span,
                FLOOR - q * (1 - q) * h,
                1.18,
                0.56 + q,
            )
        E("657e99ad", x - cam + 8, FLOOR, 16 + q * 47, 2 + q * 5, 0.76)


def pavement(f, cam, p):
    rng = random.Random(44)
    for j in range(68):
        x = (j * 237 - cam) % 604 - 24
        y = 663 + j * 167 % 320
        life = (17.85 * j + f * 0.064) % 1
        E("%02x" % int(80 * (1 - life)) + "d4e5ef", x, y, life * 14, life * 3, 0.83)
    for _ in range(127):
        y = rng.uniform(699, 960)
        u = (rng.random() * 1000 - cam) % 1000 - 100
        L("19374962", rng.uniform(1, 3), (u, y), (u + 33, y))
    x = p.hip[0] - cam
    E("440b1221", x, FLOOR + 7, 138, 10)
    for leg in p.legs.values():
        sole = leg.shoe
        xx = sole.x - cam
        if sole.fixed:
            E("bf0a0f1b", xx + 14, FLOOR + 2, 33, 3)
        for i in range(56):
            q = i / 55
            E(
                "390d1326",
                xx + (leg.knee[0] - sole.x) * q + 5 * sin(q * 64),
                FLOOR + q * 91 - sole.y - 11,
                14 + 4 * sin(11 * i),
                1.6,
            )
    spray(f, cam)


def side(f):
    p = posture(f)
    t = f / 30
    cam = dolly(f)
    d = drive(f)
    x = d - 496 - cam
    # Perspective parallax. Ground below the subject travels with the feet.
    bg = v.street()
    rows = np.arange(H) / K
    offset = (290 + cam * (0.66 + 0.34 * np.clip((rows - 622) / 98, 0, 1))) * K
    img = bg[np.arange(H)[:, None], np.arange(W)[None, :] + offset.astype(int)[:, None]]
    dx = abs(cam - dolly(f - 0.45))
    v.start(cv2.GaussianBlur(img, (0, 0), 1.1 + dx * 0.17, sigmaY=1.28))
    v.drizzle(t, 274)
    if x < 620:
        v.limousine(x, d, t)
    pavement(f, cam, p)
    tr(-cam, FLOOR)
    profile(p, t)
    pop()
    glow(x + 31, 519, 179, "ff472b", 83)
    glow(654 - cam * 0.66, 253, 379, "ffad66", 50)
    glow(63, 585, 358, "335eab", 31)
    v.drizzle(t, 222)
    return v.grade(v.C.output())


def rear_pos(pt, lateral):
    # World coordinates: sideways offset, distance down the road, vertical height.
    z = (pt[0] - ORIGIN) / 200
    return 219 + 440 * (lateral - 163) / (200 * z), 415 + 440 * (320 + pt[1]) / (
        200 * z
    )


def rear_actor(f, contact=None):
    v.C = district.C
    v.c = v.C.c
    v.E = v.C.oval
    tr(0, 0, K)
    p = posture(f)
    x, y = p.hip
    scale = 440 / (x - ORIGIN)
    sway = 5 * p.twist - 10 * S(f, 169, 184)
    base = rear_pos((x, 0), sway)
    for i in range(50 if contact is None else 0):
        E(
            "18090e1e",
            base[0] + sin(i) * 4,
            base[1] + i * 1.7,
            scale * (42 - 0.58 * i),
            1.2,
        )
    if contact is None:
        E("860d121f", *base, scale * 64, scale * 8)
    else:
        contact(p, f)
    for s, leg in p.legs.items():
        ankle = rear_pos(leg.shoe.ankle, s * 21)
        st = rear_pos((leg.shoe.x, 0), s * 21)
        knee = rear_pos(leg.knee, s * 19 + sway * 0.5)
        hh = rear_pos(leg.hip, s * 17 + sway)
        E("73070b12", *st, scale * 18, scale * 3)
        E(
            "0a101d",
            ankle[0],
            ankle[1] + 6 * scale,
            scale * 13,
            scale * (10 + leg.shoe.angle * 0.17),
        )
        segment(hh, knee, scale * 19, scale * 13, "1e2b40", "111c2c", "616f81", True)
        segment(knee, ankle, scale * 14, scale * 11, "172438", "0e1728", "4f607b")
        for start, _, pos, _, _ in marks:
            if abs(leg.shoe.x - pos) > 26:
                continue
            u = (f - start) / 9
            if 0 < u < 1:
                for j in range(10):
                    E(
                        "58d1ebfa",
                        st[0] + u * scale * 43 * sin(j * 6.92),
                        st[1] - u * (1 - u) * ((j * 23) % 74) * scale,
                        0.91,
                        1.3,
                    )
    # Drop shoulders as his momentum dies. Forearm passes behind the jacket when reaching.
    fall = S(f, 164, 185)
    chest = rear_pos(p.chest, sway)
    hip = rear_pos(p.hip, sway)
    for s, a in p.arms.items():
        if a.wrist[0] > a.shoulder[0]:
            rear_arm(a, s, scale, sway, fall)
    tr(*hip, scale, -2 * p.twist - 3 * fall)
    shoulder_y = (chest[1] - hip[1]) / scale
    P(
        [-49, 0, 49, 0, ["162232", "31435c", "25344d", "162337"]],
        (-51, 28),
        (-42, -32),
        (-53, shoulder_y + 26),
        (-58, shoulder_y + 3, -47, shoulder_y - 2, -26, shoulder_y - 11),
        (23, shoulder_y - 11),
        (49, shoulder_y - 4, 56, shoulder_y - 1, 52, shoulder_y + 23),
        (41, -31),
        (52, 28),
        (6, 31),
        (-2, 17),
        (-6, 31),
    )
    L("586278", 1, (-2, shoulder_y - 3), (-1, -18), (-2, 17))
    P(
        "19273b",
        (-42, shoulder_y - 2),
        (1, shoulder_y + 6),
        (42, shoulder_y - 2),
        (20, shoulder_y - 10),
        (-19, shoulder_y - 10),
    )
    L("7e644f", 1.8, (24, shoulder_y - 11), (49, shoulder_y - 3))
    P(
        "bfcedd",
        (-23, shoulder_y - 10),
        (-22, shoulder_y - 21),
        (20, shoulder_y - 21),
        (25, shoulder_y - 10),
    )
    pop()
    hx, hy = rear_pos(p.head, sway + 6 - 5 * fall)
    tr(hx, hy + fall * 13 * scale, scale, 3 + 9 * fall)
    E("a15e4a", -3, 18, 23, 20)
    for s in (-1, 1):
        E("d19471", s * 29, 5, 5, 9)
    P(
        G(-40, 25, "edbe76", "ac7345", "764439", "5e3333"),
        (-30, 9),
        (-42, -31, -15, -45, 10, -39),
        (37, -35, 39, -6, 26, 17),
        (17, 31),
        (-21, 28),
    )
    L("ffe197", 2, (32, 1), (36, -34, 5, -49, -20, -32))
    L("c28952", 1.6, (-26, -17), (1, -41, 24, -19))
    if contact is not None:
        P(
            "744036",
            (-30, 7),
            (-13, 15, 14, 24, 28, 5),
            (21, 26),
            (14, 30),
            (8, 27),
            (-14, 28),
            (-21, 24),
        )
        for j in range(4):
            L(
                "83965839",
                1.3,
                (-30, -9 + j * 5),
                (-8, -31 + j * 9, 13, -13 + j * 7, 30, -15 + j * 6),
            )
        L("ffd994", 1.5, (-29, -13), (-21, -37, 14, -45, 27, -19))
    L("8e5238", 1.5, (-22, 21), (-11, 27, 21, 24))
    pop()
    for s, a in p.arms.items():
        if a.wrist[0] <= a.shoulder[0]:
            rear_arm(a, s, scale, sway, fall)
    pop()


def rear_arm(a, s, scale, sway, fall):
    h = a.open
    shoulder = rear_pos(a.shoulder, s * 45 + sway)
    shoulder = (shoulder[0], shoulder[1] + scale * fall * (5 + s * 2))
    elbow = rear_pos(a.elbow, s * (66 + 13 * h - 13 * fall) + sway)
    wrist = rear_pos(a.wrist, s * (61 + 30 * h - 16 * fall) + sway)
    rim = "b4966d" if s > 0 else "526680"
    E("cb8967", wrist[0], wrist[1] + 8 * scale, 8 * scale, 12 * scale)
    for j in range(4):
        u = wrist[0] + s * (j - 1.6) * scale * 3.6
        L(
            "dc9b6a",
            (3.5 - j * 0.1) * scale,
            (u, wrist[1] + 9 * scale),
            (u + scale * s, wrist[1] + scale * (20 - abs(j - 1) * 2)),
        )
    segment(shoulder, elbow, 17 * scale, 13 * scale, "283851", "152336", rim)
    segment(elbow, wrist, 14 * scale, 10 * scale, "22314a", "122135", rim)
    L(
        "9dabb8",
        scale * 2,
        (wrist[0] - 8 * scale, wrist[1] + 3 * scale),
        (wrist[0] + 8 * scale, wrist[1] + 3 * scale),
    )


@lru_cache(None)
def junction():
    return district.scene(wide_lane=True)


def rear(f, scene=None, contact=None):
    # Match the side view's longitudinal distance exactly up to the bend, then
    # continue on the tangent defined by sedan.pose at its cornering speed.
    z = (drive(f) - 496 - ORIGIN) / 200
    bend_f = 30 * (2.32 + sqrt((200 * (3.69 + 1.675 * 2.58**2) + 496 + ORIGIN) / 335))
    if f <= bend_f:
        clock = 0.16 + sqrt(max(0, (z - 3.69) / 1.675))
    else:
        clock = 2.74 + (f - bend_f) / 30
    return district.shoot(
        clock,
        junction() if scene is None else scene,
        lambda _: rear_actor(f, contact),
        lane=1.04,
        rain_clock=f / 30,
    )


def frame(f):
    if f < 76:
        return v.frame(f, "A")
    if f < CUT:
        return side(f)
    return rear(f)


if __name__ == "__main__":
    dest = Path(sys.argv[1])
    dest.mkdir(exist_ok=True, parents=True)
    for i in range(v.N):
        img = frame(i)
        cv2.imwrite(str(dest / f"run{i:03d}.jpg"), img[:, :, ::-1], [1, 97])
        if i >= 76:
            angle = img if i < CUT else side(i)
            cv2.imwrite(str(dest / f"side{i:03d}.jpg"), angle[:, :, ::-1], [1, 97])
