"""Drawing coordinates are 540 × 960. The RGB canvas renders at double size."""

from pathlib import Path
import os, sys, random
import cv2, numpy as np, skia
from math import sin, cos, pi
from functools import lru_cache

here = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"]).resolve()
os.environ.update(CACHE=str(cache), WIDTH="1080")
sys.path.insert(0, str(here.parent / "onyx"))
import words, optics, blueprint

sys.path.insert(0, str(here.parents[1] / "estates"))
os.chdir(here.parents[1] / "estates")
import vadim as v, vadim_run as run
from vadim import P, L, R, G, tr, pop, glow, beat, ramp, wheel, S
from vadim_run import E

source = here.parent / "onyx" / "Zavtra-Onyx.mp4"


def reset():
    v.start(np.zeros((v.H, v.W, 3), "uint8"))


def proof(i, im):
    cv2.imwrite(
        str(cache / f"{i:04d}.jpg"),
        cv2.resize(im, (405, 720), interpolation=cv2.INTER_AREA),
        [1, 96],
    )


def limousine(x, d, t, wet=False):
    E = v.E
    tr(x, 669)
    E("9c09101e", 459, -12, 480, 34)
    for wx in (179, 739):
        wheel(wx, d)
    sq = 5 * beat(t, 2.64, 0.18)
    if wet:
        sq += (
            4 * beat(t, 2.7, 0.23) - 2 * beat(t, 2.98, 0.16) + 2.6 * beat(t, 3.8, 0.22)
        )
    tr(0, sq, 1, -sq * 0.12)
    P(
        G(
            -294,
            -35,
            "668196",
            "1e283b",
            "141f32",
            "45516a",
            "121926",
            "262d40",
            "0d1320",
        ),
        (4, -58),
        (-4, -112),
        (9, -159),
        (20, -183),
        (127, -195),
        (240, -269, 296, -276, 350, -282),
        (420, -292, 537, -286, 572, -277),
        (622, -265, 674, -218, 726, -187),
        (857, -180, 913, -166, 923, -139),
        (940, -65),
        (929, -50),
        (815, -46),
        (819, -165, 666, -177, 662, -49),
        (255, -48),
        (251, -172, 103, -172, 100, -51),
    )
    P(
        G(-278, -184, "363e52", "182236", "253754"),
        (167, -196),
        (249, -252, 276, -260, 328, -269),
        (411, -282, 514, -275, 555, -269),
        (586, -266, 637, -228, 690, -190),
        (447, -191),
    )
    L(
        "d1b08a",
        3,
        (166, -196),
        (249, -252, 276, -260, 328, -269),
        (412, -282, 514, -275, 555, -269),
        (586, -266, 637, -228, 690, -190),
    )
    L("222f43" if wet else "101929", 8 if wet else 13, (445, -272), (453, -190))
    L("111829", 8, (274, -255), (232, -193))
    P("0d1523", (464, -269), (557, -266), (629, -236, 675, -193), (459, -192))
    for j in [0, 1]:
        k = 463 + (154 - d * 0.37 + j * 97) % 181
        if k < 585:
            P(
                "3757789e",
                (k, -257 + 0.18 * (k - 463)),
                (k + 11, -251 + 0.19 * (k - 463)),
                (k - 1, -195),
                (k - 21, -195),
            )
    for u in (282, 456, 702):
        L("101a2b", 2, (u, -189), (u - 11, -138), (u - 12, -70))
    L("999da8", 2, (14, -178), (184, -190), (717, -185))
    L("e5bc7e", 1.8, (18, -179), (180, -190), (385, -188))
    L("6e7c96", 1.7, (26, -155), (257, -155), (719, -155))
    for u in [296, 476]:
        L("0c1022", 13, (u, -163), (u + 37, -163))
        L("aea9a8", 5, (u, -165), (u + 36, -165))
    L("707886", 3, (260, -62), (653, -62))
    P("101723", (628, -188), (624, -211), (654, -217, 671, -206, 661, -189))
    L("8f9099", 3, (630, -209), (647, -217, 660, -206))
    # Streetlight catches the paint and glass
    for w in [202, 639, 1098, 1567]:
        u = w - d * 0.74
        if 110 < u < 741:
            glow(u, -160, 99, "ffd18d", 47)
            L("94f4d8ac", 2, (u - 60, -188), (u + 25, -188))
        if 283 < u < 422:
            P("4281b4dd", (u, -257), (u + 24, -261), (u - 27, -195), (u - 53, -195))
    P("87192e", (7, -164), (112, -170), (87, -132), (2, -125))
    L("ef3631", 10, (13, -153), (92, -158), (78, -144), (7, -139))
    L("ff9c6a", 3, (7, -154), (92, -158))
    L("a23337", 4, (4, -63), (64, -67))
    L("62687a", 5, (3, -83), (72, -82))
    glow(43, -149, 114, "ff2e1a", 179)
    glow(4, -142, 56, "ff331e", 124)
    E("39ff5045", 36, -149, 138, 2)
    pop()
    rng = random.Random(23)
    for j in range(110):
        age = (rng.random() + t * 3) % 1
        E("37fbe0d5", 35 + rng.gauss(0, 22), 30 + j * 2, rng.uniform(3, 34), 0.6)
        for ax in (168, 735):
            u = ax - age * rng.uniform(45, 180) * S(d, 0, 350)
            E(
                "40bad4ea",
                u,
                -sin(pi * age) * rng.uniform(1, 33) * S(d, 0, 300),
                1 + 1.6 * age,
                1,
            )
    pop()


v.limousine = limousine
