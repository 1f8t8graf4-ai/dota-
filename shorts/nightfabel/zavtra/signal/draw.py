"""Vector plates, 540 x 960 art coordinates, 2x raster. No generated stills."""

from pathlib import Path
import math, sys, os, random, subprocess
from math import sin, cos, pi, exp
from functools import lru_cache
import skia as sk, cv2, numpy as np
from PIL import Image, ImageDraw

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base.parent / "onyx"))
import words, optics
from words import S, type_at, setline, captions, ramp, ivory, amber

tmp = Path(os.environ["DUET"])
source = base.parent / "ink" / "Zavtra-Ink.mp4"
estate = base.parent / "plates" / "Podpis-D-Clean.mp4"
GOLD = "efd39b"
MILK = "f7f0dd"
MID = "122336"
COPPER = "c48a57"


def col(s):
    return int(("ff" + s) if len(s) == 6 else s, 16)


def paint(c, width=0):
    p = sk.Paint(AntiAlias=True)
    if isinstance(c, str):
        p.setColor(col(c))
    else:
        p.setShader(c)
    if width:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(width)
        p.setStrokeCap(sk.Paint.kRound_Cap)
        p.setStrokeJoin(sk.Paint.kRound_Join)
    return p


def linear(x, y, a, b, *cols):
    return sk.GradientShader.MakeLinear([(x, y), (a, b)], list(map(col, cols)))


def grad(y, b, *cols):
    return linear(0, y, 0, b, *cols)


def ring(x, y, r, *cols):
    return sk.GradientShader.MakeRadial((x, y), r, list(map(col, cols)))


def box(x, y, w, h, c, k=0, line=0):
    g.drawRoundRect(sk.Rect.MakeXYWH(x, y, w, h), k, k, paint(c, line))


def el(x, y, w, h, c, line=0):
    g.drawOval(sk.Rect.MakeLTRB(x - w, y - h, x + w, y + h), paint(c, line))


def glow(x, y, w, h, c, op):
    tr(x, y, 1, h / w)
    el(0, 0, w, w, ring(0, 0, w, f"{op:02x}" + c, f"{op//3:02x}" + c, "00" + c))
    back()


def tr(x=0, y=0, z=1, zy=None, r=0):
    g.save()
    g.translate(x, y)
    g.rotate(r)
    g.scale(z, z if zy is None else zy)


def back():
    g.restore()


def seg(c, w, *pts):
    p = sk.Path()
    p.moveTo(*pts[0])
    for a in pts[1:]:
        if len(a) == 2:
            p.lineTo(*a)
        elif len(a) == 4:
            p.quadTo(*a)
        else:
            p.cubicTo(*a)
    if w == 0:
        p.close()
    g.drawPath(p, paint(c, w))


def line(x, y, a, b, c, w=1):
    seg(c, w, (x, y), (a, b))


def rect(x, y, w, h):
    return sk.Rect.MakeXYWH(x, y, w, h)


def clip(x, y, w, h):
    g.clipRect(rect(x, y, w, h), doAntiAlias=True)


def img(a):
    return sk.Image.fromarray(
        cv2.cvtColor(a, cv2.COLOR_BGR2RGBA), colorType=sk.ColorType.kRGBA_8888_ColorType
    )


def show(im, x, y, w, h, opacity=1):
    if opacity <= 0:
        return
    p = sk.Paint(AntiAlias=True)
    p.setAlphaf(min(1, opacity))
    g.drawImageRect(im, rect(x, y, w, h), sk.SamplingOptions(sk.FilterMode.kLinear), p)


@lru_cache(240)
def label(t, size, c, weight, style, space):
    w = int(size * len(t) * 4.4 + space * 3 * len(t) + 72)
    h = int(size * 4 + 10)
    a = Image.new("RGBA", (w, h))
    type_at(
        ImageDraw.Draw(a),
        (w / 2, h / 2),
        t,
        round(3 * size),
        "#" + c,
        weight,
        style,
        3 * space,
    )
    a = a.crop(a.getbbox())
    return sk.Image.fromarray(
        np.ascontiguousarray(a), colorType=sk.ColorType.kRGBA_8888_ColorType
    )


def text(t, x, y, size, c=MILK, w=650, face="Montserrat", sp=0, op=1):
    im = label(t, size, c, w, face, sp)
    show(
        im, x - im.width() / 6, y - im.height() / 6, im.width() / 3, im.height() / 3, op
    )


def start():
    global g, surf
    surf = sk.Surface(1080, 1920)
    g = surf.getCanvas()
    g.clear(col("0a1120"))
    g.scale(2, 2)


def out():
    assert g.getSaveCount() == 1
    return cv2.cvtColor(
        surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType),
        cv2.COLOR_RGBA2BGR,
    )


def soft(im, sigma):
    return cv2.resize(
        cv2.GaussianBlur(
            cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA), (0, 0), sigma
        ),
        (1080, 1920),
        interpolation=cv2.INTER_LINEAR,
    )


def city(t, night):
    rng = random.Random(741)
    box(
        -120,
        -40,
        880,
        1120,
        grad(
            0,
            880,
            "061326",
            "285582",
            "7799a6" if night else "e6ad94",
            "2a2435",
            "060e22",
        ),
    )
    glow(240, 360, 360, 465, "ffc385" if night else "ffd0ae", 180)
    for j in range(2):
        for i in range(-2, 14):
            x = i * 58 - t * (j + 1) * 20
            y = rng.randint(80, 395) + j * 134
            box(x, y, 56, 900, grad(y, 766, "284560" if j == 0 else "172b43", "0a1422"))
            for row in range(15):
                for k in range(3):
                    if rng.random() < 0.48:
                        yy = y + 9 + row * 23
                        xx = x + k * 17 + 6
                        c = rng.choice(["ae8b6d", "6689b1", "ffdeb0", "fed499"])
                        box(xx, yy, 10, 9, "99" + c)
    if night:
        for i in range(7):
            x = i * 126 - 89 - t * 70
            box(x, 0, 9, 700, "163047")
            box(x + 9, 0, 3, 700, "ab795b")
            for j in range(4):
                box(
                    x + 16,
                    164 * j - 50,
                    96,
                    129,
                    grad(164 * j - 50, 164 * j + 79, "142131", "4e5060", "e39a63"),
                )
        for j in [0, 1]:
            x = 35 + j * 415 - t * 44
            line(x, 137, x, 800, "131d2b", 8)
            glow(x, 136, 135, 180, "ffb35a", 226)
            el(x, 136, 24, 9, "fff6bb")
    for i in range(105):
        x = rng.random() * 700 - 50
        y = rng.uniform(194, 650)
        c = rng.choice(["ffbc67", "9cdff7", "e1997d"])
        rad = rng.uniform(2, 14)
        glow(x, y, rad * 2.7, rad * 2.7, c, 158)
        el(x, y, rad, rad, "84" + c)


def suit(x, y, z, phone=False):
    # Entire figure seen from behind on the call, through the side window in rain.
    tr(x, y, z)
    if not phone:
        seg(
            grad(0, 390, "1e3047", "0e1c31", "040e1b"),
            0,
            (-68, 14),
            (-130, 37, -165, 31, -179, 119),
            (-219, 360),
            (-115, 380),
            (-104, 264),
            (-85, 520),
            (125, 520),
            (117, 242),
            (155, 366),
            (225, 358),
            (185, 112),
            (180, 62, 165, 47, 78, 14),
            (0, 1),
        )
        seg("dbac78", 1.8, (-180, 105), (-172, 51, -157, 46, -78, 18))
        seg("6b8cac", 2, (80, 16), (176, 47, 175, 61, 184, 101))
        seg("283951", 0, (-108, 37), (-62, 44), (-2, 223), (-120, 83), (-95, 69))
        seg("1a283c", 0, (105, 36), (60, 44), (0, 218), (119, 77), (99, 64))
    if phone:
        seg(
            grad(10, 360, "203044", "0a1422", "071120"),
            0,
            (-54, 8),
            (-89, 31, -162, 31, -175, 86),
            (-199, 375),
            (-145, 381),
            (-123, 178),
            (-117, 560),
            (129, 560),
            (116, 170),
            (146, 151),
            (181, 134, 182, 97, 163, 66),
            (149, 45, 91, 36, 51, 13),
        )
        seg("ae8d70", 1.8, (-178, 100), (-169, 34, -108, 47, -46, 8))
        seg("273448", 2, (-121, 121), (-146, 246), (-136, 383))
        seg("8895a4", 0, (-58, 27), (-54, 0), (54, -2), (69, 29), (0, 18))
        seg(
            linear(68, 30, 192, 60, "0e1929", "101d30", "090f1d"),
            0,
            (58, -65),
            (99, -57),
            (129, 7),
            (188, 77),
            (193, 97, 195, 132, 174, 144),
            (156, 164, 119, 155, 111, 118),
            (87, 4),
        )
        seg(
            "534237",
            0,
            (58, -44),
            (71, -78),
            (89, -81),
            (107, -61),
            (103, -25),
            (82, -15),
        )
        seg("ddaa75", 1.8, (101, -37), (122, 1), (182, 75))
        tr(81, -62, r=-10)
        box(-16, -51, 31, 96, "0a1221", 6)
        line(14, -48, 14, 40, "dca877", 1.4)
        back()
    else:
        seg("8092a7", 0, (-54, 10), (59, 12), (6, 185))
        seg(
            "411e29",
            0,
            (-15, 49),
            (16, 49),
            (6, 74),
            (11, 151),
            (6, 181),
            (-8, 141),
            (-6, 72),
        )
    seg("161b28", 0, (-44, -62), (-42, 14), (2, 48), (42, 12), (47, -73))
    seg(
        grad(-168, -9, "1e2c3b", "0e1725", "1a1b28"),
        0,
        (-78, -117),
        (-64, -179, 51, -178, 71, -120),
        (72, -82),
        (77, -96, 87, -88, 80, -61),
        (74, -43, 67, -49, 66, -44),
        (54, -14, 31, 10, 7, 10),
        (-13, 15, -52, -16, -62, -42),
        (-77, -40, -86, -74, -78, -83),
    )
    seg(
        grad(-177, -46, "745239", "433731", "191d29"),
        0,
        (-71, -74),
        (-97, -124, -65, -168, -32, -178),
        (-47, -177),
        (-12, -201, 57, -177, 68, -147),
        (88, -123, 83, -90, 70, -65),
        (62, -95, 54, -109, 18, -123),
        (-20, -111, -44, -119, -61, -100),
        (-65, -70),
    )
    seg("ffd69a", 2, (-80, -105), (-84, -174, -6, -211, 52, -165))
    seg("c38c5c", 2, (-75, -115), (-63, -151, 0, -184, 42, -160))
    if phone:
        seg(
            grad(-121, -22, "45382f", "302c2c", "151e2f"),
            0,
            (-71, -98),
            (-31, -149, 21, -154, 74, -107),
            (57, -40),
            (38, -18),
            (-33, -17),
            (-62, -45),
        )
    else:
        seg(
            grad(-128, 4, "58443c", "3b3333", "201f2a"),
            0,
            (-61, -100),
            (-8, -119),
            (19, -122),
            (51, -102),
            (26, -76),
            (21, -61),
            (7, -42),
            (-21, -37),
            (-43, -9),
            (-58, -33),
        )
        seg(
            "17202b",
            0,
            (-56, -70),
            (-33, -83, -12, -75, -7, -70),
            (-19, -66),
            (-44, -62),
        )
        seg("171f29", 0, (13, -73), (40, -80), (52, -70), (20, -63))
        seg("ad7651", 2, (-59, -39), (-40, -7, -10, 8, 7, 9))
        seg("101620", 5, (-22, -19), (6, -21), (19, -15))
        seg("805844", 2, (-6, -63), (-14, -42), (-4, -40))
    back()


def window(i):
    t = i / 70
    city(t, True)
    bg = img(soft(out(), 4))
    start()
    show(bg, 0, 0, 540, 960)
    u = S(i, 0, 14)
    push = S(i, 0, 56)
    end = S(i, 51, 71)
    k = exp(-(((i - 13) / 2.8) ** 2)) + 0.9 * exp(-(((i - 22) / 2.5) ** 2))
    tr(
        225 + 92 * u - 204 * end,
        380 - 24 * u + 5 * k,
        1.0 + 0.37 * push,
        r=10 - 17 * u - 8 * end,
    )
    suit(0, 0, 1)
    # Closed fist, cuff and foreshortened sleeve all in the same local space.
    tr(
        -160 + 18 * u,
        -43 + 106 * (1 - u) + 47 * (1 - k) + 114 * S(i, 28, 58),
        0.92 + 0.19 * k,
        r=-34 + 16 * k + 13 * u,
    )
    seg(
        grad(32, 253, "1a293d", "0a1322"),
        0,
        (-31, 31),
        (33, 31),
        (58, 140),
        (53, 192, -19, 209, -45, 168),
        (-46, 174),
    )
    seg("8191a0", 0, (-27, 37), (-29, 21), (29, 17), (31, 39))
    seg(
        "121725",
        0,
        (-26, 22),
        (-42, -6),
        (-39, -28, -35, -42, -23, -43),
        (-15, -50, -6, -49, 0, -45),
        (10, -48, 17, -45, 20, -42),
        (34, -43, 37, -34, 33, -17),
        (40, -8, 34, 8, 24, 23),
    )
    seg(
        "daa26b",
        1.5,
        (-40, -20),
        (-36, -44, -26, -43, -23, -43),
        (-15, -49, -9, -49, 0, -45),
        (11, -48, 15, -45, 20, -42),
    )
    seg("c28f65", 1, (-32, 53), (-44, 139))
    back()
    back()
    glow(113, 233, 173, 252, "f39b54", 85)
    tr(347 - i * 1.1, 310, r=14)
    box(-80, -455, 172, 1111, linear(-80, 0, 92, 0, "005e8eb8", "565e8eb8", "006984ab"))
    back()
    a = soft(out(), 2.7 + 0.6 * sin(i * 0.1))
    a = cv2.resize(a, (720, 1280))
    rng = random.Random(231)
    for j in range(75):
        x = round(rng.random() * 700)
        y = round((rng.random() * 1270 + i * (1 + 4 * rng.random())) % 1280)
        cv2.line(a, (x, y), (x + 3, y - rng.randint(9, 115)), (97, 87, 68), 1, 16)
    a = cv2.GaussianBlur(a, (5, 5), 1.2)
    for dx in [0, 114]:
        a = optics.droplets(a, i + dx, True)
    a = optics.through_glass(a, i)
    a = optics.wipe(a, i)
    return captions(i, cv2.resize(a, (1080, 1920)))


def call(i):
    t = (i - 1254) / 112
    city(t, False)
    a = img(soft(out(), 1.9))
    start()
    show(a, 0, 0, 540, 960)
    glow(152, 401, 334, 309, "d3dcff", 87)
    for x in [-40, 138, 461, 657]:
        x -= t * 68
        box(x, 0, 17, 830, "0a1525")
        box(x + 17, 0, 2, 830, "858aa0")
    for j in range(2):
        y = 521 + j * 7
        box(0, y, 540, 4, "172435")
    box(0, 620, 540, 340, grad(620, 960, "132538", "07101f"))
    tr(
        265 - t * 45,
        377 + 15 * S(i, 1284, 1310),
        0.53 + 0.10 * t,
        r=-4 + 3 * sin(pi * t),
    )
    suit(0, 0, 1, True)
    back()
    glow(167, 444, 270, 400, "f7b984", 53)
    for x in (-97, 464):
        x -= t * 86
        box(x, 0, 81, 940, linear(x, 0, x + 81, 0, "030d19", "182539", "040917"))
    box(0, 517, 540, 480, grad(517, 832, "00091325", "fa091222", "081123"))
    line(116, 541, 424, 541, "77a9c1", 0.7)
    text("ВАДИМ", 270, 511, 12, "b8d5e0", 710, sp=4)
    for j in range(-30, 31):
        k = 1 + abs(sin(j * 0.46 + i * 0.29) * cos(j * 0.37 - i * 0.25)) * 12 * (
            1 - S(i, 1320, 1325)
        )
        line(270 + j * 4, 541 - k, 270 + j * 4, 541 + k, "b4def4", 1.4)
    a = out()
    if i < 1290:
        captions(i, a)
    else:
        words.cue(i, a)
    return a


class Clip:
    def __init__(self, path):
        self.path = str(path)
        self.cap = None
        self.n = -2

    def at(self, i):
        if self.n != i:
            if not self.cap:
                self.cap = cv2.VideoCapture(self.path)
            if self.n + 1 != i:
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, i)
            ok, self.buf = self.cap.read()
            assert ok, (self.path, i)
            self.n = i
        return self.buf


lake = Clip(estate)
paper = Clip(source)


def table(red=False):
    colors = ["381d28", "592d2d", "1f1721"] if red else ["16273b", "213144", "080f19"]
    box(-100, -100, 740, 1200, linear(0, -50, 440, 860, *colors))
    glow(30, 133, 510, 702, "ffad66", 86 if red else 55)
    glow(519, 884, 524, 610, "020916", 158)


def calendar(i):
    k = S(i, 615, 633)
    q = S(i, 620, 649)
    y = 398 - 301 * (1 - k) + 28 * q
    tr(272 + 19 * (1 - k) - 13 * q, y, 0.82 + 0.17 * k + 0.14 * q, r=-7 + 5 * q)
    tr(-230, -278)
    glow(217, 404, 379, 231, "02050a", 218)
    box(-3, 4, 467, 470, "111823", 9)
    box(0, 0, 460, 457, grad(0, 460, "fff6e3", "e5dbc9"), 6)
    box(0, 0, 460, 95, linear(0, 0, 445, 100, "214960", "0b293f"), 5)
    box(0, 93, 460, 4, "c88953")
    text("АПРЕЛЬ", 128, 60, 29, GOLD, 580, "Unbounded", 1.8)
    text("2012", 380, 60, 22, MILK, 600, sp=2)
    for j in range(19):
        x = 24 + j * 23
        el(x, 21, 5, 5, "08131c")
        box(
            x - 2,
            -15,
            6,
            39,
            linear(x - 2, 0, x + 4, 0, "846345", "ffe2b7", "60452f"),
            3,
        )
    for j, day in enumerate("ПН ВТ СР ЧТ ПТ СБ ВС".split()):
        text(day, 50 + 60 * j, 126, 14, "425469" if j < 5 else "ab473f", 780)
    for j in range(1, 31):
        row, dow = divmod(j + 5, 7)
        x = 50 + 60 * dow
        yy = 167 + row * 49
        text(
            str(j), x, yy, 23 if j < 30 else 30, "213347" if dow < 5 else "a44337", 730
        )
        if j in range(16, 21):
            f = S(i, 619 + 2 * (j - 16), 623 + 2 * (j - 16))
            line(x - 17, yy + 11, x - 17 + 34 * f, yy + 11 - 22 * f, "c6ae3d2c", 2)
    text("ПЕНСИЯ ШЕФА", 272, 412, 21, "99241e", 750, sp=1)
    line(98, 412, 154, 412, "b2432a", 1.6)
    line(98, 412, 106, 407, "b2432a", 1.6)
    line(98, 412, 106, 417, "b2432a", 1.6)
    p = g.getTotalMatrix().mapXY(50, 412)
    val = S(i, 625, 639)
    for j in range(2):
        arc = sk.Path()
        for a in range(1 + round(val * 66)):
            ang = -2.1 + a * pi / 30
            pt = (
                50 + (32 + 2 * j) * cos(ang),
                412 + 25 * sin(ang) - cos(ang) * 3 + 2 * j,
            )
            if a:
                arc.lineTo(*pt)
            else:
                arc.moveTo(*pt)
        g.drawPath(arc, paint("b9bd3523", 3 - j))
    back()
    back()
    return p.x() / 2, p.y() / 2


def nib(x, y):
    tr(x, y, r=17)
    glow(112, 12, 182, 21, "182536", 117)
    seg(
        linear(0, -10, 0, 11, "765432", "fff7b6", "b0773e", "543423"),
        0,
        (0, 0),
        (41, -11),
        (60, -6),
        (60, 9),
        (42, 11),
    )
    line(0, 0, 33, 0, "644223", 1)
    box(43, -13, 430, 27, grad(-13, 15, "112032", "454967", "121b32", "080d19"), 6)
    for x in (47, 52, 141, 148):
        box(x, -14, 3, 28, grad(-15, 14, "ab754c", "fff1c1", "8f5a21"))
    back()


def sign(i):
    pts = [
        (0, 0),
        (6, -14),
        (38, -36),
        (8, -1),
        (54, -37),
        (43, -14),
        (33, 0),
        (80, -31),
        (66, -7),
        (84, -15),
        (74, 0),
        (101, -19),
        (99, -6),
        (119, -15),
        (145, -36),
        (113, -10),
        (157, -32),
        (187, -34),
        (153, -5),
        (205, -15),
        (18, 1),
    ]
    p = np.array(pts)
    u = S(i, 706, 746) * (len(pts) - 1)
    idx = int(u)
    v = u - idx
    tip = p[idx] * (1 - v) + p[min(idx + 1, len(p) - 1)] * v
    tr(79, 625)
    if idx or v:
        seg("223980", 3.3, *pts[: idx + 1], tuple(tip))
    if i >= 698 and i < 762:
        nib(
            tip[0] + 334 * (1 - S(i, 698, 707)) + 489 * S(i, 746, 761),
            tip[1] - 48 * (1 - S(i, 698, 706)) - 60 * S(i, 746, 761),
        )
    back()


def pages(i, foto, ruled=False, closeup=False):
    m = S(i, 676, 697)
    flip = S(i, 693, 713)
    ret = S(i, 772, 799)
    sel = flip * (1 - ret)
    sc = 1.0 - 0.20 * m + 0.154 * sel + 0.29 * ret + 0.056 * S(i, 717, 774)
    rot = -8 * sel + 4 * ret
    # One board hangs off the same binding as the loan, camera tracks between pages.
    if closeup:
        tr()
    else:
        tr(270, 442 + 38 * sel - 26 * ret, sc, r=rot)
    if closeup:
        tr()
    else:
        tr(-250 - 547 * sel, -351 - 26 * sel - 25 * ret)
    glow(515, 727, 921, 146, "020916", 241)
    box(-23, -19, 1090, 753, "2d1f24", 11)
    for x in [0, 542]:
        box(x, 7, 500, 700, "ad9b7f", 1)
        box(
            x,
            0,
            500,
            700,
            linear(x, 0, x + 500, 0, "c3baa9", "fff8e9", "f0eadc", "ebe4d9"),
        )
    for y in (95, 597):
        box(492, y, 58, 14, grad(y, y + 14, "80603c", "fff0cd", "906033"), 6)
    text("РАЙ МИЛЛИОНЕРОВ", 250, 58, 29, MID, 720, sp=0.7)
    line(28, 92, 472, 92, "645945")
    text("МОСКОВСКАЯ ОБЛАСТЬ    /    1 : 2 000", 250, 647, 13, MID, 670, sp=1.5)
    text("ГЕНЕРАЛЬНЫЙ ПЛАН", 250, 669, 10, "7e654a", 740, sp=2)
    tr(542, 0)
    text("МЕГАПОЛИС", 112, 52, 15, MID, 740, sp=1)
    text("МОСКВА   /   2012", 389, 52, 12, MID, 670, sp=1)
    line(34, 78, 466, 78, "4c5761")
    text("КРЕДИТНЫЙ ДОГОВОР", 250, 122, 24, MID, 740, "Unbounded")
    text("«Рай миллионеров»", 250, 159, 19, "48546a", 540)
    if ruled:
        for y in [217, 361]:
            line(42, y, 458, y, "88785f", 1.3)
            line(42, y + 3, 458, y + 3, "b4a590", 0.55)
        text("СУММА КРЕДИТА", 250, 249, 14, "6d463b", 740, sp=2)
        text("24 000 000 €", 250, 301, 43, "19263a", 680, "Unbounded")
        text("Двадцать четыре миллиона евро", 250, 339, 13, "4c5258", 560)
        glow(269, 295, 250, 146, "c58344", 18)
    else:
        box(32, 217, 436, 144, "d6e0db")
        box(32, 217, 4, 144, "8c263d")
        text("СУММА КРЕДИТА", 250, 251, 15, MID, 700, sp=2)
        text("24 000 000 €", 250, 307, 47, MID, 710, "Unbounded")
    text("Предмет залога", 116, 412, 16, MID, 510)
    text("Земельный участок", 375, 412, 16, MID, 750)
    for y in [437, 471, 505]:
        line(38, y, 461, y, "978f88", 0.8)
    text("Банк «Мегаполис»", 140, 565, 18, MID, 710)
    line(53, 627, 360, 627, MID, 1.3)
    text("П О Д П И С Ь", 209, 651, 12, MID, 660)
    sign(i)
    back()
    # The camera pulls back until the view is printed on the left leaf.
    tr(250, 349)
    g.save()
    w = 287 - (287 - 218) * m
    h = 532 - 282 * m
    clip(-w, -h, 2 * w, 2 * h)
    z = 1.326 - 0.326 * m + 0.07 * ret
    show(foto, -230 * z, (-390 + 8 * (1 - m)) * z, 460 * z, 818 * z)
    g.restore()
    if m == 1:
        box(-218, -250, 436, 500, "658093", 0, 1.4)
    back()
    back()
    back()


@lru_cache(1)
def estateStrip():
    return {j: cv2.imencode(".jpg", lake.at(j), [1, 96])[1] for j in range(267, 319)}


@lru_cache(1)
def reverseLake(ix):
    return img(cv2.imdecode(estateStrip()[ix], 1))


def loan(i, ruled=False):
    table()
    if i < 665:
        x, y = calendar(i)
    if i >= 643:
        # Source range is continuous 8.9–10.6 s of Daylight D. At the end,
        # match back to the uncluttered moving model, before the lot timer.
        ix = max(267, 318 - (i - 643))
        foto = reverseLake(ix)
        if i < 665:
            k = S(i, 645, 664)
            r = 36 + 618 * k * k
            a = x + (270 - x) * k * k
            b = y + (470 - y) * k * k
            g.save()
            p = sk.Path()
            p.addOval(rect(a - r, b - r * 0.84, 2 * r, 1.68 * r))
            g.clipPath(p, doAntiAlias=True)
            zoom = 0.2 + 0.93 * k
            tx = (
                min(a - r, max(0, a - 270 * zoom))
                if a - r > 0
                else min(0, a - 270 * zoom)
            )
            tx = max(tx, min(540, a + r) - 540 * zoom)
            ty = min(max(0, b - r * 0.84), b - 512 * zoom)
            ty = max(ty, min(960, b + r * 0.84) - 960 * zoom)
            show(foto, tx, ty, 540 * zoom, 960 * zoom, S(i, 643, 649))
            g.restore()
            el(a, b, r, 0.84 * r, "c43926", 4 * (1 - k) + 0.1)
        else:
            pages(i, foto, ruled)
    a = out()
    if i < 625:
        a = cv2.blur(a, (1, 1 + int(94 * (1 - S(i, 616, 625)))))
    if i >= 817:
        a = optics.soften(cv2.resize(a, (720, 1280)), 0.87 * sin(pi * (i - 817) / 18))
        a = cv2.resize(a, (1080, 1920))
    if 657 <= i <= 704:
        for k, s in enumerate(["ШЕФ ПОРУЧАЕТ ТЕБЕ", "«РАЙ МИЛЛИОНЕРОВ»"]):
            setline(
                a,
                s,
                916 + 54 * k,
                60,
                ivory if not k else amber,
                ramp(i, 657, 691),
                770,
            )
        return a
    return captions(i, a)


def frame(i):
    if i < 71:
        return window(i)
    if i < 825:
        return loan(i)
    if i < 1044:
        return lounge(i)
    return call(i)


def bartender(t, actor=None):
    # A small basement bar, warmed by backlit shelves. Negative space above the table.
    rng = random.Random(67)
    box(0, 0, 540, 960, grad(0, 580, "0a1221", "321823", "642c29"))
    tr(-67 * t, 0)
    for n in range(10):
        x = 100 * n - 200
        box(x, 0, 4, 511, "0a1922")
        box(x + 5, 0, 1.8, 511, "965833")
    for row in [235, 347, 458]:
        box(
            -10,
            row - 86,
            710,
            90,
            grad(row - 86, row, "00140e14", "a06e2930", "efeb8b38"),
        )
        for j in range(27):
            x = 25 * j + 4
            z = rng.uniform(0.52, 1.18)
            c = rng.choice(["104145", "582a24", "2d1f24", "503442", "863e1d"])
            tr(x, row, z)
            box(-5, -70, 10, 31, c, 3)
            box(-10, -50, 20, 50, c, 4)
            box(-8, -36, 16, 24, rng.choice(["81401d", "b49978", "723336"]), 1)
            line(7, -44, 7, -4, "96f6c580", 1.8)
            box(-4, -70, 9, 6, COPPER)
            back()
        box(-10, row, 740, 16, "1b101c")
        box(-10, row, 740, 1.5, "ffcd78")
        glow(400, row, 410, 19, "ff984d", 98)
    for x, y in [(98, 155), (523, 88), (410, 52)]:
        line(x, 0, x, y, "11121e", 4)
        glow(x, y, 146, 164, "ff9238", 173)
        el(x, y, 32, 32, grad(y - 32, y + 32, "ff9c49", "fff6c1", "ffc672"))
        box(x - 6, y - 41, 12, 12, "654534")
    for x in [285, 487]:
        # Arched velvet niches.
        box(x - 94, -6, 9, 490, "22151b")
    back()
    sky = img(soft(out(), 3.7))
    start()
    show(sky, 0, 0, 540, 960)
    glow(130, 192, 185, 235, "ffcf7e", 70)
    for x in range(-1, 15):
        y = 474 + 47 * sin(x * 0.13)
        box(
            x * 44 - 63 * t,
            y,
            43,
            229,
            linear(
                x * 44 - 63 * t,
                y,
                x * 44 - 63 * t + 42,
                y,
                "190d1d",
                "592034",
                "37172b",
            ),
            17,
        )
    # Two smaller patrons on the other side of the room.
    for x, dx in [(-66, 1), (580, -1)]:
        tr(x - 39 * t, 379, dx * 0.66, 0.66, r=dx * 7)
        el(0, -83, 51, 75, "1a1725")
        el(0, 104, 121, 161, "161825")
        back()
    if actor is not None:
        actor(t)
    else:
        # Misha, in profile, in the dark between the pendants. The invitation is in focus.
        tr(315 - 113 * t, 399 + 8 * sin(pi * t), 1.04 + 0.04 * t, r=-5 + 6 * t)
        seg(
            linear(-166, 41, 98, 143, "603339", "180f20", "0c1421"),
            0,
            (-161, 243),
            (-163, 93, -152, 42, -75, 18),
            (-47, -9),
            (29, -22),
            (118, 13, 170, 28, 187, 190),
            (190, 288),
        )
        seg(
            "321e2d",
            0,
            (-60, 11),
            (-109, 53),
            (-92, 63),
            (-124, 88),
            (-56, 191),
            (-45, 58),
        )
        seg(
            "241928", 0, (-51, 41), (-23, -53), (53, -49), (64, 3), (20, 61), (-42, 128)
        )
        seg(
            "241623",
            0,
            (-88, -78),
            (-72, -148, -14, -172, 44, -137),
            (86, -117, 82, -52, 48, -18),
            (13, -25, -30, 18, -65, -1),
            (-80, -9),
            (-81, -38),
            (-99, -43),
            (-84, -64),
        )
        seg("f29e59", 2.4, (-86, -76), (-71, -145, -8, -170, 42, -137))
        seg("9e513c", 1.6, (-86, -71), (-98, -43), (-81, -37))
        seg(
            "140f1b",
            0,
            (-81, -28),
            (-42, -18, -9, -32, 7, -70),
            (9, -28),
            (-34, 13, -59, 7, -73, -3),
        )
        seg("995736", 1.5, (-158, 131), (-157, 68, -121, 34, -75, 18))
        seg("e7a969", 2, (-66, 5), (-58, 129, -11, 110, 58, 4))
        seg("6c4141", 1, (-6, 172), (38, 90), (27, 91), (67, 32))
        back()
    glow(424, 316, 183, 192, "ff5d3d", 44)
    box(0, 570, 540, 390, grad(570, 960, "391f28", "110f20", "050e1d"))
    glow(113, 571, 366, 51, "fc9959", 102)
    for x in (74, 424):
        glow(x - t * 88, 679, 59, 208, "ffb858", 40)


def card(i, low=False):
    t = S(i, 825, 905)
    fly = S(i, 828, 846)
    pan = S(i, 865, 915)
    tr(
        265 - 32 * pan,
        (655 - 32 * fly - 90 * pan) if low else 635 - 81 * fly - 215 * pan,
        0.59 + 0.44 * fly + (0.12 if low else 0.38) * t,
        r=8 - 13 * fly + 3 * t,
    )
    glow(0, 66, 201, 57, "040712", 234)
    box(-148, -77, 296, 160, "503435", 4)
    box(
        -148, -81, 296, 159, linear(-122, -54, 130, 45, "42243a", "20162c", "111122"), 4
    )
    for j in [5, 9]:
        box(-148 + j, -81 + j, 296 - j * 2, 159 - j * 2, GOLD, 3, 0.7)
    for j in range(3):
        seg(COPPER, 1, (-33 + j * 6, -52), (-1, -30 - j * 4), (33 - j * 6, -52))
    text("МИША ВУДУ", 0, 0, 29, GOLD, 650, "Unbounded")
    line(-74, 27, 74, 27, "996a50", 0.7)
    text("МОСКВА", 0, 46, 9.5, MILK, 620, sp=4)
    back()


def chair(i):
    # Curved aubergine lounge seat. The brass rail and the pillow are separate contours.
    for x, y in [(-47, 24), (49, 24), (-36, 38), (31, 38)]:
        seg(
            linear(x - 3, y, x + 4, y, "8b5630", "f6d590", "995e40"),
            0,
            (x - 4, y),
            (x + 3, y),
            (x * 1.14 + 1, 77 - y * 0.3),
            (x * 1.14 - 2, 77 - y * 0.3),
        )
    seg(
        linear(-48, -65, 56, 52, "f0a476", "b65246", "86293b", "431628"),
        0,
        (-62, 19),
        (-76, -50, -65, -91, 3, -92),
        (59, -91, 75, -68, 64, 16),
        (55, 44, -41, 47, -62, 19),
    )
    seg(
        grad(-84, 21, "93353d", "611629", "43162b"),
        0,
        (-60, 11),
        (-63, -46, -41, -81, 5, -80),
        (65, -79, 62, -41, 58, 14),
        (0, 39),
    )
    for j in range(-4, 5):
        x = 12 * j
        seg("4bffb78b", 1, (x, -73 + 0.014 * x * x), (x * 0.98, -42), (x * 0.84, 9))
    el(0, 18, 59, 23, grad(-4, 40, "d87858", "82323a", "411329"))
    el(0, 12, 58, 18, grad(-7, 34, "fcaa75", "be5447", "822831"))
    seg("edaa77", 1.4, (-58, 12), (-53, 38, 53, 38, 58, 12))
    for side in (-1, 1):
        tr(0, 0, side, 1)
        seg(
            linear(44, 0, 71, 0, "b84539", "eb9163", "853037"),
            0,
            (46, 36),
            (51, 1, 49, -22, 64, -26),
            (87, -33, 65, 41, 46, 36),
        )
        seg("ffd093", 2, (49, 33), (54, -8, 54, -20, 63, -23), (75, -27, 69, 2, 63, 18))
        back()
    seg("e9b46b", 3, (-54, 23), (-51, 47, 51, 47, 54, 23))


def plan(i):
    u = S(i, 897, 923)
    z = 1 + 0.1 * S(i, 926, 971)
    tr(286 - 18 * u, 1177 - 742 * u, z, r=9 - 14 * u + 4 * S(i, 936, 1005))
    glow(0, 209, 452, 216, "090613", 240)
    box(-240, -315, 480, 643, "684631", 5)
    box(
        -240,
        -320,
        480,
        640,
        linear(-220, -290, 214, 317, "17475b", "092734", "11192d"),
        4,
    )
    for a in range(-12, 13):
        line(18 * a, -248, 18 * a, 272, "195fb5bf", 0.7)
    for a in range(-13, 16):
        line(-220, 18 * a, 220, 18 * a, "195fb5bf", 0.7)
    box(-221, -299, 442, 597, "70a1b7", 0, 1)
    text("VOODOO", 0, -249, 43, GOLD, 710, "Unbounded", 2)
    text("П Р О Е К Т     /     М О С К В А", 0, -206, 12, "b8d5d8", 680)
    line(-220, -177, 220, -177, "729fa6", 1)

    for j in range(20):
        tr(0, 23, r=18 * j)
        box(-11, -150, 22, 18, "74b1b8", 4, 0.8)
        for s in [-1, 1]:
            box(s * 8 - 2, -131, 4, 3, "b3dbdb")
        back()
    for rr in (54, 59, 120, 165, 171):
        el(0, 23, rr, rr, "e7b671" if rr < 60 else "b2dedc", 1)
    text("БАР", 0, 23, 18, GOLD, 610, "Unbounded", 2)
    for s in [-1, 1]:
        tr(0, 0, s, 1)
        for j in range(7):
            y = 44 * j - 119
            box(181, y, 20, 32, "75b7c1", 0, 1)
        back()
    for j in range(62):
        ang = j * pi / 31
        line(
            171 * cos(ang),
            23 + 171 * sin(ang),
            174 * cos(ang),
            23 + 174 * sin(ang),
            "a3ccca",
            1,
        )
    # A catalogue page slides out, leaving its chair in the booth on the plan.
    q = S(i, 957, 977)
    lift = S(i, 980, 997)
    land = S(i, 991, 1018)
    if q > 0:
        tr(564 * (1 - q) - 660 * lift, 5, 1, r=8 - 6 * q - 14 * lift)
        glow(3, 158, 283, 290, "050817", 225)
        box(-184, -219, 368, 445, "c49056", 4)
        box(-184, -223, 368, 445, grad(-223, 222, "efe2bf", "fffae5", "efddbd"), 4)
        text("MILANO", 0, -159, 34, "5a2731", 630, "Unbounded", 2)
        text("COLLEZIONE    /    2012", 0, -124, 10, MID, 610, sp=1)
        for j, c in enumerate(["12624b", "fffbef", "ae3033"]):
            box(-45 + 30 * j, 175, 30, 6, c)
        line(-146, 116, 146, 116, "994d3c", 1)
        text("POLTRONA   N° 08", 0, 145, 14, MID, 630, sp=2)
        back()
        tr(
            564 * (1 - q) - 137 * land,
            13 - 77 * land,
            1.34 + 0.42 * sin(pi * lift) - 1.12 * land,
            r=8 - 6 * q + 11 * sin(pi * land),
        )
        glow(4, 64 + 43 * sin(pi * lift), 95, 19, "210b12", 151)
        chair(i)
        back()
        for j in range(1, 12):
            k = S(i, 1008 + j, 1014 + j)
            ang = j * 18 * pi / 180
            if k:
                tr(
                    -137 * cos(ang) + 87 * sin(ang),
                    23 - 137 * sin(ang) - 87 * cos(ang),
                    0.22 * k,
                    r=18 * j,
                )
                chair(i)
                back()
    back()
    if i >= 1009:
        j = S(i, 1009, 1020)
        tr(268 + 473 * (1 - j), 460 - 86 * j, 0.97, r=8 - 12 * j)
        glow(0, 186, 313, 196, "020a15", 215)
        box(-200, -249, 400, 498, grad(-260, 259, "f5eddb", "e7dcc6"), 3)
        box(-185, -233, 370, 464, MID, 0, 0.9)
        text("VOODOO    /    МОСКВА", 0, -200, 12, MID, 730, sp=1)
        el(0, -82, 76, 76, "c03537")
        for n in range(5):
            el(0, -37 - n * 9, 108 + 10 * n, 24 + 4 * n, MID, 1.5)
        for n in range(-12, 13):
            x = n * 12
            line(x, -64 + 32 * cos(n * pi / 25), x, 43 - 11 * cos(n * 0.7), MID, 1.5)
        text("ДИЗАЙНЕР", 0, 103, 34, MID, 710, "Unbounded")
        text("ИЗ ЯПОНИИ", 0, 151, 35, "ae3033", 720, "Unbounded")
        text("СВЕТ    /    ЭСКИЗ", 0, 201, 10, MID, 640, sp=2)
        back()


def lounge(i, actor=None):
    t = S(i, 825, 912)
    if i < 916:
        bartender(t, actor)
        card(i, actor is not None)
    else:
        table(True)
    if 893 <= i < 916:
        y = 580 - 620 * S(i, 893, 916)
        g.save()
        clip(0, y, 540, 1070)
        table(True)
        line(0, y, 540, y, "c78b5c", 4)
        g.restore()
    if i >= 897:
        plan(i)
    a = out()
    if i < 835 or 898 <= i < 912:
        a = cv2.resize(optics.effects(cv2.resize(a, (720, 1280)), i), (1080, 1920))
    if 865 <= i < 903:
        for k, t in enumerate(["ЕГО УЖЕ ТОШНИТ", "ОТ НОЧНЫХ КЛУБОВ."]):
            setline(
                a,
                t,
                (1010 if actor else 949) + 54 * k,
                61,
                ivory,
                ramp(i, 865, 903),
                770,
            )
    elif 976 <= i <= 1012:
        setline(a, "МЕБЕЛЬ ИЗ ИТАЛИИ", 986, 58, ivory, ramp(i, 976, 1012), 770)
    else:
        captions(i, a)
    return a
