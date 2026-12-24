"""Off-axis dolly. X right, Y up, positive Z into the room. One unit = a pixel at the actor."""

from pathlib import Path
import math, sys, os, random, subprocess
from math import sin, cos, pi
from functools import lru_cache
import numpy as np, cv2, skia as sk

base = Path(__file__).resolve().parent
os.environ.setdefault("DUET", "/tmp")
sys.path[:0] = [str(base.parent / "signal"), str(base.parent / "ink")]
import draw as d
from draw import tr, back, box, el, line, seg, text, glow, show, grad, linear, ring, S
import friend as F

os.chdir(base)
v = F.v
cv2.setNumThreads(1)


def surf(w, h, scale=2):
    d.surf = sk.Surface(w * scale, h * scale)
    d.g = d.surf.getCanvas()
    d.g.scale(scale, scale)


def snapshot():
    return d.surf.makeImageSnapshot()


def blur(im, r):
    raw = im.toarray(
        colorType=sk.ColorType.kRGBA_8888_ColorType,
        alphaType=sk.AlphaType.kPremul_AlphaType,
    )
    a = cv2.GaussianBlur(raw, (0, 0), r)
    return sk.Image.fromarray(
        a,
        colorType=sk.ColorType.kRGBA_8888_ColorType,
        alphaType=sk.AlphaType.kPremul_AlphaType,
    )


@lru_cache(None)
def distance():
    surf(880, 820)
    rng = random.Random(37)
    box(0, 0, 880, 820, grad(0, 415, "11203d", "394775", "916780", "f58776"))
    glow(344, 342, 440, 204, "ffa46e", 157)
    for j in range(110):
        el(rng.randrange(880), rng.randrange(275), 0.6, 0.6, "78ffe8c8")
    el(499, 126, 9, 9, "ffe8cd")
    glow(499, 126, 53, 53, "ffefda", 72)
    for j in range(38):
        x = rng.randrange(860)
        y = rng.randrange(170, 351)
        seg(
            "0efec194", 0, (x - 96, y + 1), (x + 18, y - 6, x + 35, y), (x + 154, y - 1)
        )

    def block(x, y, w, h, c, step, lit):
        box(x, y, w, h, c)
        box(x + w * 0.72, y, w * 0.28, h, "46132140")
        box(x, y, w, 1.3, "ad9b98")
        for i in np.arange(x + 2, x + w - 2, step):
            for j in np.arange(y + 4, y + h - 4, step * 1.35):
                if rng.random() < lit:
                    box(
                        i,
                        j,
                        step * 0.42,
                        step * 0.73,
                        rng.choice(
                            ["eab077", "fedda0", "d99371", "bacbde", "ffcb7a", "956369"]
                        ),
                    )

    for i in range(28):
        x = i * 33
        y = rng.randint(307, 377)
        block(x, y, rng.randint(30, 73), 470 - y, "705875", 5, 0.28)
    # Tiered hotel on the far embankment, long low wings and a single luminous spire.
    c = 298
    for s in (-1, 1):
        block(c + s * 100 - 57, 321, 114, 80, "805f72", 7, 0.48)
        block(c + s * 139 - 17, 309, 34, 92, "946b74", 6, 0.44)
        for z in range(3):
            box(c + s * 139 - 14 + 3 * z, 306 - z * 4, 28 - 6 * z, 3, "f9b979")
        glow(c + s * 139, 310, 38, 53, "ffad66", 102)
    for i, (y, w, h) in enumerate(
        [
            (306, 127, 99),
            (229, 86, 78),
            (197, 66, 33),
            (178, 49, 20),
            (162, 30, 17),
            (151, 16, 12),
        ]
    ):
        block(c - w / 2, y, w, h, "775669", 6, 0.54)
        for x in np.arange(c - w / 2, c + w / 2, 12):
            box(x, y, 1.7, h, grad(y, y + h, "fbd7a2", "b57662", "ffc182"))
        box(c - w / 2 - 2, y - 2, w + 4, 2.1, "ffdc99")
        for s in (-1, 1):
            seg(
                "ffbb75",
                0,
                (c + s * w / 2 - 2, y),
                (c + s * w / 2 + 2, y),
                (c + s * w / 2, y - 12),
            )
    seg("ffd386", 0, (c - 4, 151), (c, 108), (c + 4, 151))
    el(c, 109, 3, 3, "fff9ae")
    glow(c, 109, 19, 19, "ffef93", 176)
    glow(c, 211, 97, 135, "ffad63", 70)
    for x in [206, 232, 361, 394]:
        box(x, 346, 5, 55, "b2827c")
    for i in range(14):
        x = i * 68
        y = rng.randint(374, 407)
        block(x, y, 74, 76, "3b3956", 7, 0.38)
    box(0, 440, 880, 153, grad(440, 593, "645978", "353956", "142c49"))
    for i in range(50):
        x = rng.randrange(880)
        glow(x, 440, 17, 90, rng.choice(["ffbc75", "9aeaff", "fd8c70"]), 110)
        el(x, 439, 2, 2, "ffd397")
    for j in range(300):
        x = rng.randrange(880)
        y = rng.randrange(444, 550)
        box(x, y, rng.randrange(4, 44), 1, "39f3c9c3")
    for x, y, w in [
        (0, 218, 162),
        (566, 304, 68),
        (630, 233, 110),
        (730, 276, 150),
        (107, 477, 190),
        (400, 504, 200),
        (280, 555, 220),
        (465, 466, 102),
        (595, 372, 136),
        (48, 387, 145),
    ]:
        block(x, y, w, 819 - y, "192940", 12, 0.38)
        for i in range(16):
            glow(rng.randint(x, x + w), rng.randint(y, 798), 14, 17, "ffbb7a", 56)
    return blur(snapshot(), 4.3)


@lru_cache(None)
def library():
    surf(285, 1150)
    rng = random.Random(77)
    box(0, 0, 285, 1150, "101828")
    for j in range(6):
        y = 110 + j * 187
        box(0, y - 175, 285, 176, grad(y - 175, y, "593238", "241e2a", "121525"))
        glow(110, y - 172, 167, 122, "ffae56", 115)
        x = 12
        while x < 254:
            w = rng.randint(10, 26)
            h = rng.randint(88, 146)
            box(
                x,
                y - h,
                w,
                h,
                rng.choice(
                    [
                        "364151",
                        "753f36",
                        "4c3030",
                        "263040",
                        "25303a",
                        "151c29",
                        "ab7352",
                        "79604b",
                    ]
                ),
                2,
            )
            box(
                x,
                y - h,
                w,
                h,
                linear(x, 0, x + w, 0, "71292122", "10ffe2a1", "78131a2b"),
                2,
            )
            for o in (8, 13, h - 8, h - 12):
                box(x + 1, y - o, w - 2, 1.2, "98dfaf6c")
            for k in range(5):
                box(x + w * 0.42, y - h + 22 + k * 5, 3, 3, "87867968")
            x += w + 1
        box(0, y, 285, 13, grad(y, y + 13, "886457", "4d3234", "171524"))
        box(0, y + 13, 285, 2, "ffce85")
        glow(123, y + 12, 252, 31, "ffa454", 114)
    box(0, 0, 19, 1150, linear(0, 0, 19, 0, "080f1c", "312533", "201c23"))
    box(0, 0, 2, 1150, "926e5d")
    return blur(snapshot(), 3.6)


class Camera:
    def __init__(self, n):
        self.t = n / 30
        u = S(n, -24, 213)
        self.x = -73 + 138 * u
        self.z = 1035 - 222 * u
        self.y = 252 - 21 * u
        self.a = 302 - 32 * u + 920 * self.x / self.z
        self.b = 371 - 19 * u + 920 * (302 - self.y) / self.z

    def p(self, x, y, z):
        k = 920 / (z + self.z)
        return self.a + k * (x - self.x), self.b - k * (y - self.y)

    def flat(self, x, y, z):
        tr(*self.p(x, y, z), 920 / (self.z + z))

    def plane(self, x, y, z, r=0):
        a, b = self.p(x, y, z)
        l = self.z + z
        i, j = cos(r), sin(r)
        d.g.save()
        d.g.concat(
            sk.Matrix.MakeAll(
                (920 * i - self.a * j) / l,
                (920 * j + self.a * i) / l,
                a,
                -self.b * j / l,
                self.b * i / l,
                b,
                -j / l,
                i / l,
                1,
            )
        )

    def window(self):
        self.flat(0, 302, 4600)
        tr(0, 0, 6.45)
        show(distance(), -440, -407, 880, 820)
        for i in range(24):
            x = (i * 172 + self.t * (23 if i % 2 else -31)) % 870 - 440
            y = 25 + i % 2 * 4
            glow(x, y, 10, 4, "ff6342" if i % 2 else "efdcc2", 153)
        back()
        back()
        self.flat(0, 302, 370)
        box(-600, -600, 1200, 1200, grad(-360, 388, "30172547", "05142646", "a31a2d4d"))
        for x in [-393, 208, -500, 422]:
            box(
                x,
                -600,
                22,
                1200,
                linear(x, 0, x + 22, 0, "13192a", "29384f", "0b1425", "0b172b"),
            )
            box(x - 1, -600, 1.6, 1200, "8aadacb6")
            box(x + 22, -600, 2, 1200, "947486")
        box(-620, 173, 1240, 14, grad(173, 187, "89838d", "19243a", "0c192c"))
        box(-620, 223, 1240, 135, "121f34")
        box(-620, 223, 1240, 2, "685362")
        glow(-311, -30, 112, 89, "ffa95c", 49)
        for x in [-143, -102, 96]:
            seg(
                "0bdee8f5", 0, (x, -600), (x + 27, -600), (x - 187, 280), (x - 227, 280)
            )
        back()
        self.flat(222, 302, 184)
        show(library(), 0, -612, 285, 1150)
        back()

    def chair(self):
        self.flat(3, 302, 83)
        box(
            -193,
            -151,
            386,
            563,
            linear(-193, 0, 193, 0, "955c47", "482f37", "2b2030", "191827", "363243"),
            45,
        )
        for j in [5, 8, 12]:
            box(
                -193 + j,
                -151 + j,
                386 - 2 * j,
                563 - 2 * j,
                "6dc38762" if j != 8 else "9a14121c",
                45 - j,
                1,
            )
        box(-155, -122, 310, 460, grad(-15, 230, "432b31", "221d2a", "141624"), 41)
        box(-153, -120, 306, 454, "5eb17755", 39, 1)
        back()
