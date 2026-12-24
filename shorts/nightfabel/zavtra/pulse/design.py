import sys, os, skia as sk, cv2, numpy as np, math, random, subprocess as sp
from math import sin, cos, pi, sqrt
from pathlib import Path
from functools import lru_cache as memo

here = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
sys.path.insert(1, str(here.parent / "motion"))
from stage import *
from movie import get

dummy = texture(Image.new("RGB", (8, 8)))
gold = "ffca72"
red = "ff534e"
ice = "9ce8ff"
white = "fff6e5"
ink = "080d18"
E = ease


def hit(i, x, w=3):
    return math.exp(-(((i - x) / w) ** 2))


def ramp(i, a, b):
    return 1 - (1 - max(0, min(1, (i - a) / (b - a)))) ** 3


def num(n):
    return f"{round(n):,}".replace(",", " ")


def bg(im=None):
    global rgba, c
    rgba = (
        cv2.cvtColor(im, cv2.COLOR_BGR2BGRA) if im is not None else np.zeros((H, W, 4), "uint8")
    )
    c = sk.Canvas(rgba)
    c.scale(2, 2)
    if im is None:
        c.clear(0xFF080C16)


def out():
    return cv2.cvtColor(rgba, cv2.COLOR_BGRA2BGR)


def tr(x=0, y=0, z=1, a=0, sy=None):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.scale(z, z if sy is None else sy)


def pop():
    c.restore()


def fade(k):
    c.saveLayerAlpha(None, int(255 * min(1, max(k, 0))))


def tint(col, k):
    return "%02x" % int(255 * min(1, max(k, 0))) + col[-6:]


def col(s):
    return int(s, 16) + (0xFF000000 if len(s) == 6 else 0)


def gr(x, y, u, v, *colors):
    return sk.GradientShader.MakeLinear([(x, y), (u, v)], list(map(col, colors)))


def paint(k, w=0):
    p = sk.Paint(AntiAlias=True)
    if type(k) == str:
        p.setColor(col(k))
    else:
        p.setShader(k)
    if w:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap(sk.Paint.kRound_Cap)
        p.setStrokeJoin(sk.Paint.kRound_Join)
    return p


def rect(x, y, w, h, k, r=0, b=0):
    c.drawRoundRect(sk.Rect.MakeXYWH(x, y, w, h), r, r, paint(k, b))


def el(x, y, r, h, k, b=0):
    c.drawOval(sk.Rect.MakeXYWH(x - r, y - h, 2 * r, 2 * h), paint(k, b))


def path(k, *pts, w=0):
    p = sk.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        {2: p.lineTo, 4: p.quadTo, 6: p.cubicTo}[len(q)](*q)
    if not w:
        p.close()
    c.drawPath(p, paint(k, w))


def ln(k, w, *pts):
    path(k, *pts, w=w)


def glow(x, y, r, k, alpha=0.4, h=None):
    tr(x, y, 1, 0, (h or r) / r)
    p = paint(
        sk.GradientShader.MakeRadial(
            (0, 0), r, [col(tint(k, alpha * a)) for a in [1, 0.38, 0.14, 0.035, 0]]
        )
    )
    p.setBlendMode(sk.BlendMode.kPlus)
    c.drawCircle(0, 0, r, p)
    pop()


family = [
    sk.Typeface.MakeFromFile(str(fontpath.parent / file))
    for file in ["Montserrat-700.ttf", "JetBrainsMono[wght].ttf", "Oswald[wght].ttf"]
]


@memo(None)
def face(s, f):
    a = sk.Font(family[f], float(s))
    a.setSubpixel(True)
    a.setHinting(sk.FontHinting.kNone)
    return a


def txt(s, x, y, size, k=white, maxw=480, align=0.5, f=0, b=0):
    a = face(size, f)
    width = a.measureText(s)
    tr(x, y, min(1, maxw / max(1, width)), 0, 1)
    c.drawString(s, -width * align, 0.346 * size, a, paint(k, b))
    pop()


def particles(i, x=270, y=450, r=290, n=88):
    for j in range(n):
        a = (j * 237 + i * 0.32) % 790 - 397
        b = (j * 73 - i * (0.31 + 0.25 * cos(j))) % 1160 - 580
        u = 1 + 0.8 * sin(j)
        el(
            x + a,
            y + b,
            u,
            u,
            tint(
                "fff6b8", 0.52 * hit(a, 0, r) * hit(b, 0, 350) * (0.6 + 0.4 * sin(j + i * 0.05))
            ),
        )


def callout(x, y, u, v, s, k=gold):
    ln(k, 1, (x, y), (u, v), (u + math.copysign(15, u - x), v))
    el(x, y, 4, 4, k)
    el(x, y, 8, 8, k, 1)
    txt(s, u, v - 18, 15, k, 197, 1 if u < x else 0)


def stamp(s, y, scale, k=red, x=270):
    tr(x, y, scale, -7)
    rect(-217, -40, 434, 80, "dd180e14", 4)
    rect(-217, -40, 434, 80, k, 4, 4)
    rect(-210, -33, 420, 66, k, 1, 1)
    txt(s, 0, 0, 34, k, 399)
    pop()


def sil(x, y, z, grey=False, turn=1):
    tr(x, y, z * turn, 0, z)
    path(
        gr(-100, 0, 108, 0, "355069", "111722", "070c19", "1e2330", "905441"),
        (-106, 580 if grey or 0.65 < z < 1.6 else 345),
        (-100, 148, -91, 100, -77, 93),
        (-33, 74),
        (-28, 39),
        (26, 39),
        (33, 73),
        (75, 90),
        (102, 100, 103, 212, 105, 580 if grey or 0.65 < z < 1.6 else 334),
    )
    path(
        "171622",
        (-31, 11),
        (-41, -58, 30, -59, 32, -1),
        (37, 15, 28, 21),
        (21, 54),
        (-5, 58),
        (-24, 43),
    )
    path(
        gr(
            -29,
            -28,
            32,
            14,
            *(["c5bfac", "7e7780", "4a4350"] if grey else ["685043", "291f22", "15121b"]),
        ),
        (-31, 19),
        (-44, -43, -15, -44, 5, -45),
        (35, -43, 37, -20, 32, 7),
        (27, 1, 21, 19, 21, 30),
        (10, 22, -18, 23, -22, 35),
    )
    ln("edb16f", 1.8, (9, -44), (35, -41, 35, -12, 32, -3))
    path(
        "333744",
        (-27, 62),
        (-55, 79),
        (-68, 107),
        (0, 81),
        (64, 98),
        (49, 81),
        (28, 62),
        (0, 73, -27, 62),
    )
    ln("f8bb81", 2, (30, 65), (77, 92), (96, 106, 96, 152))
    pop()
