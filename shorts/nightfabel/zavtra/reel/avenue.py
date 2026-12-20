"""Night street exteriors. All dimensions in drawing units."""

from functools import lru_cache
from math import sin, cos, pi
from random import Random

import skia as sk


@lru_cache(None)
def color(h):
    return int(h, 16) | (0xFF000000 if len(h) == 6 else 0)


@lru_cache(512)
def ink(h, w=0):
    p = sk.Paint(Color=color(h), AntiAlias=True)
    if w:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap(sk.Paint.kRound_Cap)
    return p


def paint(h):
    return ink(h) if isinstance(h, str) else h


def grad(x, y, X, Y, *colors):
    return sk.Paint(
        Shader=sk.GradientShader.MakeLinear([(x, y), (X, Y)], list(map(color, colors))),
        AntiAlias=True,
    )


def rect(c, x, y, w, h, fill):
    c.drawRect(sk.Rect.MakeXYWH(x, y, w, h), paint(fill))


def oval(c, x, y, a, b, fill):
    c.drawOval(sk.Rect.MakeLTRB(x - a, y - b, x + a, y + b), paint(fill))


def line(c, x, y, X, Y, h, w=1):
    c.drawLine(x, y, X, Y, ink(h, w))


def poly(c, fill, *xy):
    p = sk.Path()
    p.moveTo(*xy[:2])
    for i in range(2, len(xy), 2):
        p.lineTo(*xy[i : i + 2])
    c.drawPath(p.close(), paint(fill))


def glow(c, x, y, r, h, alpha=110, aspect=1):
    c.save()
    c.translate(x, y)
    c.scale(1, aspect)
    shader = sk.GradientShader.MakeRadial(
        (0, 0),
        r,
        [(a << 24) | int(h, 16) for a in (alpha, alpha // 3, 0)],
        [0, 0.35, 1],
    )
    c.drawCircle(0, 0, r, sk.Paint(Shader=shader))
    c.restore()


def light(c, x, y, r, h):
    glow(c, x, y, r * 10, h, 165)
    oval(c, x, y, r, r * 0.8, "fff7d9")
    line(c, x - 6 * r, y, x + 6 * r, y, "77fffac6", r * 0.3)


def reflection(c, x, y, w, length, h):
    rng = Random(int(x * 37))
    glow(c, x, y + length * 0.28, w, h, 72, length * 0.64 / w)
    for i in range(34):
        t = rng.random()
        a = x + w * rng.uniform(-0.8, 0.45) * (0.45 + t)
        line(
            c,
            a,
            y + t * length,
            a + w * rng.uniform(0.1, 0.6),
            y + t * length,
            ("72" if t < 0.45 else "35") + h,
            rng.uniform(0.7, 3),
        )


def city(c, t, day):
    rect(c, 0, 0, 540, 960, grad(0, 0, 0, 520, "080e27", "243566", "bb6376"))
    rng = Random(23)
    if day:
        rect(c, 0, 0, 540, 960, grad(0, 0, 0, 400, "ad5266", "ff9860", "ffe593"))
        oval(c, 90 - 30 * t, 139, 56, 56, "fff3b7")
        for i in range(18):
            y = rng.randrange(15, 240)
            x = rng.randrange(-100, 500)
            poly(c, "88ffe3a2", x, y, x + 85, y - 7, x + 160, y - 6, x + 97, y)
    for i in range(85):
        oval(c, rng.random() * 540, rng.random() * 320, 0.65, 0.65, "80d6fcff")
    for j in range(2):
        c.save()
        c.translate(-t * (16 + 36 * j), 0)
        for x in range(-50, 710, 53):
            y = rng.randrange(110, 315) + j * 68
            h = ("24335a", "111d39")[j]
            if day:
                h = ("996077", "513958")[j]
                rect(c, x - 2, y - 2, 55, 575, "301f38")
            rect(c, x, y, 51, 570, h)
            rect(c, x + 7, y - 11, 23, 12, h)
            line(c, x + 14, y, x + 14, y - 38, h, 2)
            light(c, x + 14, y - 38, 1, "ff3753")
            for Y in range(y + 8, 530, 11):
                for X in range(x + 4, x + 47, 8):
                    if rng.random() < 0.39:
                        rect(c, X, Y, 4, 5, rng.choice(("6386ac", "ecac78", "395678")))
        c.restore()


def sedan(c, x, y, size, body):
    c.save()
    c.translate(x, y)
    c.scale(size, abs(size))
    oval(c, 0, -3, 145, 12, "aa040818")
    poly(c, "6209142c", -126, 8, 129, 8, 131, 41, 53, 62, -104, 51)
    for a, h in ((-126, "ff2236"), (128, "91e6ff")):
        glow(c, a, 40, 26, h, 86, 2.4)
        for j in range(8):
            line(
                c,
                a + 8 * sin(j),
                j * 7 + 9,
                a - 16 + 7 * cos(j),
                j * 7 + 9,
                "74" + h,
                2,
            )
    glow(c, 131, 7, 112, "8bdfff", 135, 0.12)
    poly(c, "4789dfff", 127, -31, 254, -5, 194, 4, 128, -23)
    poly(
        c,
        grad(0, -79, 0, 0, "abb5d5", body, "070a19", "293754"),
        -132,
        -16,
        -130,
        -48,
        -94,
        -54,
        -53,
        -79,
        27,
        -80,
        79,
        -54,
        122,
        -47,
        135,
        -35,
        135,
        -14,
        103,
        -10,
        -106,
        -9,
    )
    poly(
        c,
        grad(-75, -74, 55, -48, "385474", "090d21", "1d344e"),
        -82,
        -55,
        -52,
        -75,
        25,
        -76,
        67,
        -54,
    )
    line(c, -7, -75, -7, -53, "080e1e", 6)
    line(c, 25, -77, 73, -54, "fecca1", 2)
    line(c, -115, -50, 118, -48, "cea1bf", 1.8)
    line(c, -56, -16, 56, -16, "697089", 2)
    poly(c, "42b1ddff", -71, -56, -48, -74, -22, -74, -50, -56)
    poly(c, "46ffdbad", -40, -56, -15, -74, -11, -74, -35, -56)
    poly(c, "5a74a7eb", -63, -46, 70, -46, 60, -38, -53, -31)
    line(c, -109, -47, -35, -47, "ffd4b0", 1)
    for a in (-87, 84):
        oval(c, a, 3, 27, 5, "cf050713")
        oval(c, a, -19, 23, 23, "070918")
        oval(c, a, -19, 15, 15, "64718a")
        for k in range(7):
            line(
                c,
                a,
                -19,
                a + 11 * cos(k * 0.898),
                -19 + 11 * sin(k * 0.898),
                "111529",
                5,
            )
        oval(c, a, -19, 4, 4, "aab8cf")
    for a in (-59, 5):
        line(c, a, -44, a + 11, -44, "e7c7ba", 2)
        line(c, a - 6, -43, a - 4, -23, "99030716")
    for a, h, dx in ((-126, "ff2443", 16), (128, "8efbff", -18)):
        line(c, a, -39, a + dx, -37, h, 6)
        light(c, a, -39, 4, h)
        glow(c, a, 14, 34, h, 90, 1.3)
    c.restore()


def street(c, u, day):
    rect(
        c,
        -2600,
        590,
        5000,
        1800,
        grad(0, 590, 0, 1200, "694262", "303454", "080f27", "34476d", "0a122d"),
    )
    if day:
        rect(
            c,
            -2000,
            590,
            3800,
            1800,
            grad(0, 590, 0, 1200, "b97462", "f9b870", "70425a", "30263d"),
        )
        poly(c, "89482647", -560, 600, 1300, 600, 1350, 800, -380, 800)
    for y in (612, 632, 659, 694, 739, 795):
        line(c, -2400, y, 2200, y, "85081024", 2)
    for x in range(-2000, 1900, 95):
        line(c, x, 600, x * 1.35, 800, "77091022", 2)
    rect(c, -2100, 796, 4000, 13, "121126")
    rect(c, -2100, 796, 4000, 3, "97829c")
    for x in range(-1600, 1700, 220):
        line(c, x, 997, x + 113, 997, "70f3ce97", 6)
    for x in range(-1000, 900, 96):
        h = "ff2168" if x % 192 else "58cfff"
        reflection(c, x, 602, 35, 194, h)
        reflection(c, x * 1.14, 814, 61, 535, h)
    rng = Random(44)
    for _ in range(530):
        x, y = rng.randrange(-970, 1480), rng.randrange(610, 1540)
        line(
            c,
            x,
            y,
            x + rng.randrange(3, 76),
            y,
            rng.choice(("4f010722", "38b9bdea")),
            rng.uniform(0.5, 3),
        )
    for x in range(-1000, 900, 69):
        line(c, x, 796, x + 2, 807, "0b0b1c", 2)
        line(c, x + 3, 797, x + 4, 803, "ffb994", 0.9)
    for i in range(38):
        x = rng.uniform(-850, 500)
        y = rng.uniform(816, 1360)
        poly(
            c,
            "553c4a6f",
            x,
            y,
            x + 110,
            y - 5,
            x + 172,
            y,
            x + 152,
            y + 6,
            x + 22,
            y + 3,
        )
        line(c, x + 13, y + 1, x + 51, y + 2, "88a2bdd7", 1)
    if c.quickReject(sk.Rect.MakeLTRB(-1800, 801, 1800, 1400)):
        return
    speed = 1080
    for j in range(2):
        for i in range(-6, 6):
            x = i * 520 + u * speed * (1 + j * 0.41) + 160 + j * 280
            if abs(x) < 1700:
                sedan(
                    c,
                    x if j else -x,
                    935 + j * 205,
                    1.4 if j else -1.13,
                    ("314870", "923344", "19243f", "bb7d39")[i % 4],
                )


def lamp(c, x, y, s):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    oval(c, 0, 1, 29, 6, "a3090d21")
    for y in (-7, -18, -77, -90, -260):
        rect(c, -10, y, 20, 6, "130f22")
        line(c, -10, y, 10, y, "d49062", 1.8)
    poly(c, "09132a", -12, 0, -5, -85, -3, -332, 3, -332, 6, -85, 12, 0)
    line(c, -4, -30, -2, -324, "bd8a75", 2)
    for d in (-1, 1):
        line(c, 0, -280, d * 40, -324, "0b1129", 5)
        line(c, 0, -320, d * 42, -320, "0b1129", 6)
        a = d * 41
        poly(c, "ffe6a3", a - 8, -322, a - 14, -363, a + 14, -363, a + 8, -322)
        poly(c, "0d1329", a - 18, -363, a, -383, a + 18, -363)
        line(c, a, -363, a, -320, "845152", 2)
        glow(c, a, -342, 103, "ffad46", 155)
        light(c, a, -342, 6, "ffaf47")
    c.restore()


def glass(c, t, day):
    c.save()
    c.clipRect(sk.Rect.MakeLTRB(-122, 366, 122, 600))
    rect(
        c,
        -122,
        366,
        244,
        234,
        grad(0, 366, 0, 600, "180e2b", "8e203f", "ff8c43", "320c2b"),
    )
    for i in range(-10, 11):
        x = i * 10
        y = 453 - abs(i) * 6 + 5 * sin(i * 2)
        line(c, x, 368, x, y, "673149", 1.3)
        poly(c, "ffe195", x - 2, y, x, y - 10, x + 2, y, x, y + 7)
        light(c, x, y, 2, "ffad4a")
    rect(
        c, -122, 366, 244, 234, grad(0, 370, 0, 600, "b4081128", "352b2652", "ce091227")
    )
    rng = Random(58)
    for i in range(-9, 10):
        x = i * 24 - 72 * (1 - t)
        y = rng.randrange(444, 522)
        rect(c, x, y, 23, 585 - y, "85121b35")
        rect(c, x + 3, y - 5, 10, 5, "80121b35")
        for a in range(3):
            for b in range(y + 5, 569, 9):
                if rng.random() < 0.36:
                    rect(
                        c,
                        x + a * 6 + 3,
                        b,
                        3,
                        4,
                        rng.choice(("87ffb962", "88689ac4", "7fe69490")),
                    )
    for j in range(3):
        x = ((t * 470 + j * 138) % 420) - 220
        line(c, x, 557 + j * 5, x + 51, 557 + j * 5, "85ff5837", 2)
        light(c, x, 557 + j * 5, 1.8, "ff3525")
    for x, w in ((-240, 48), (-181, 6), (-118, 20), (-88, 3), (10, 66), (85, 6)):
        a = x + 69 * (1 - t)
        poly(
            c,
            grad(0, 390, 0, 590, "88fff0c1" if day else "657abcff", "09c0f1ff"),
            a,
            595,
            a + 134,
            365,
            a + 134 + w,
            365,
            a + w,
            595,
        )
    if day:
        poly(c, "67ffc05e", -122, 382, 122, 382, 122, 562, -122, 470)
        poly(c, "fff2ab", -122, 431, -50, 384, -42, 384, -122, 451)
        for i in range(23):
            x = -121 + i * 11
            line(c, x, 583, x + 27, 538, "991c1734", 1.7)
            line(c, x, 399, x + 18, 380, "80282034", 1.3)
    else:
        glow(c, -81, 481, 90, "466fff", 100, 1.9)
        glow(c, 65, 451, 69, "ff702d", 105, 1.4)
    for j in range(4):
        x = j * 60 - 120
        rect(
            c,
            x,
            382,
            60,
            215,
            grad(x, 0, x + 60, 0, "dc100b1b", "04102343", "09123366", "75081532"),
        )
        line(c, x + 6, 387, x + 6, 583, "8bffcc82", 0.9)
        line(c, x + 54, 390, x + 54, 584, "688ebfff", 0.8)
        line(c, x + 5, 585, x + 55, 585, "ccffa97c", 1)
        for y in (468, 472):
            rect(c, x + 4, y, 52, 1.5, "78ffe6b4")
        poly(c, "9fffcf87", x + 21, 470, x + 30, 464, x + 39, 470, x + 30, 476)
        if day:
            line(c, x + 4, 387, x + 4, 589, "20162a", 3)
            line(c, x + 54, 386, x + 54, 584, "ffdb85", 2)
    c.restore()


def portal(c, t, day):
    gold = "ffc066" if day else "ff477c"
    rect(c, -151, 338, 302, 262, "09091b")
    glass(c, t, day)
    brass = ("371624", "ffc06f", "fff6c1", "ad572e", "522032")
    for x in range(-120, 121, 60):
        rect(
            c,
            x - 4,
            365,
            8,
            235,
            grad(x - 4, 0, x + 4, 0, "a05c4b", "392031", "0e0e21", "e2a56b"),
        )
        line(c, x - 3, 383, x - 3, 591, "efc395", 0.8)
        for y in (405, 568):
            rect(c, x - 3, y, 6, 12, grad(x - 3, 0, x + 3, 0, *brass))
    rect(c, -124, 589, 248, 11, grad(0, 589, 0, 600, *brass))
    rect(c, -124, 596, 248, 4, "150e20")
    for d in (-1, 1):
        c.save()
        c.scale(d, 1)
        rect(
            c,
            124,
            374,
            27,
            226,
            grad(124, 0, 151, 0, "100913", "713547", "251728", "0f1020"),
        )
        for y in range(404, 600, 38):
            line(c, 124, y, 151, y + 3, "100c19", 1.5)
            line(c, 124, y + 1, 151, y + 4, "99545b", 0.65)
        line(c, 148, 384, 148, 598, "ffad68", 2)
        glow(c, 147, 488, 23, "ff6623", 131, 6)
        for y in (493, 536):
            oval(c, 13, y + 1, 7, 5, "cd100a19")
            oval(c, 11, y, 5, 4, grad(6, 0, 16, 0, *brass))
        rect(c, 10, 484, 6, 62, "a70c0914")
        c.drawRoundRect(
            sk.Rect.MakeXYWH(7, 483, 6, 61), 2, 2, grad(7, 0, 13, 0, *brass)
        )
        light(c, 9, 487 + 48 * t, 1.35, "ffbc69")
        reflection(c, 138, 601, 21, 145, gold)
        c.restore()
    poly(c, "750c0813", -107, 600, 107, 600, 198, 795, -198, 795)
    poly(
        c,
        grad(0, 600, 0, 790, "230e21", "9c2637", "64192e", "451426"),
        -104,
        600,
        104,
        600,
        192,
        791,
        -192,
        791,
    )
    if day:
        poly(c, "b7d5492e", -104, 600, -78, 600, 57, 790, -192, 790)
        poly(c, "63201526", -40, 600, 104, 600, 192, 791, 156, 791)
        for j in range(18):
            y = 605 + j * 10
            a = 100 + j * 4.4
            line(c, a - 3, y, a - 19, y + 6, "86220e28", 1.4)
    glow(c, 0, 650, 151, "fd4b25", 71, 0.36)
    rng = Random(7)
    for i in range(150):
        y = rng.uniform(607, 791)
        x = rng.uniform(-1, 1) * (94 + (y - 600) * 0.43)
        line(c, x, y, x + 5, y, "28ffaf81" if i % 2 else "3609031b", 0.8)
    for d in (-1, 1):
        for a in (0, 5):
            line(c, d * (98 - a), 602, d * (180 - a * 1.6), 790, "db8460", 1.4)
    dx = 52 * (1 - t) ** 2
    poly(c, "9409091c", -149, 350, 149, 350, 149, 426, -149, 399)
    poly(
        c,
        grad(0, 340, 0, 389, "120e21", "682638", "1b0e21"),
        -198 + dx,
        340,
        198 + dx,
        340,
        149,
        389,
        -149,
        389,
    )
    for i in range(4):
        y = 347 + i * 11
        a = 186 - i * 11
        x = dx * (1 - i * 0.25)
        line(c, x - a, y + 4, x + a, y + 4, "9cfa9458", 0.8)
        for j in range(-8, 9):
            X = x + j * (a - 5) / 8
            oval(c, X, y, 5, 3, "200e21")
            light(c, X, y, 2.1, "ffab53")
    c.save()
    poly(c, "211123", -199 + dx, 304, -199 + dx, 343, -188, 364, -188, 327)
    for y in (304, 311, 337, 343):
        line(c, -199 + dx, y, -188, y + 21, "ed855d", 1.8)
    c.translate(dx, 0)
    rect(
        c,
        -199,
        304,
        398,
        39,
        grad(0, 304, 0, 343, "ca7651", "30152a", "100e20", "782b3c"),
    )
    for i in range(-6, 7):
        x = i * 30
        rect(
            c,
            x - 14,
            313,
            28,
            21,
            grad(x - 14, 0, x + 14, 0, "49314a", "121325", "251526"),
        )
        for d in (-1, 1):
            line(c, x + d * 14, 314, x, 330, "91515a", 0.9)
            oval(c, x + d * 12, 331, 1, 1, "c58e73")
        light(c, x, 321, 1.55, "ff9a42")
    for y in (304, 310, 337, 343):
        line(c, -199, y, 199, y, gold, 2.6)
        line(c, -199, y - 1, 199, y - 1, "fff4bf", 0.85)
    glow(c, 0, 342, 260, gold, 85, 0.21)
    light(c, 320 * t - 163, 310, 2.2, "ffc75c")
    c.restore()


def club(c, u, day):
    rect(c, -562, 22, 2080, 578, grad(0, 20, 0, 600, "141834", "422041", "130f29"))
    if day:
        rect(c, -562, 22, 2080, 578, grad(0, 22, 0, 600, "fbbe75", "cc6d51", "713649"))
    for y in (23, 30, 44, 74, 563, 576):
        rect(c, -565, y, 2085, 5, "070c22")
        line(c, -565, y, 1518, y, "996079", 1.6)
    # Receding shop windows at the corner across the side street.
    rect(c, -1480, 470, 918, 130, "11182e")
    for x in range(-1225, -570, 83):
        rect(c, x, 491, 75, 92, grad(0, 491, 0, 583, "ffb866", "d55445", "291932"))
        for dx in (5, 22, 45, 63):
            line(c, x + dx, 508, x + dx, 581, "24172d", 4)
        rect(c, x, 495, 75, 13, "251830")
        line(c, x, 493, x + 75, 493, "fff098", 3)
        light(c, x + 32, 491, 3, "ff9c34")
        reflection(c, x + 27, 603, 26, 121, "ffb648")
    for y in (468, 474, 585):
        line(c, -1280, y, -562, y, "965663", 4)
    for x in range(-560, 900, 56):
        for y in (47, 564, 580):
            line(c, x, y, x, y + 13, "0e1020", 1.6)
            line(c, x + 1, y, x + 1, y + 13, "a87c76", 0.8)
    poly(c, "78080717", -561, 600, 665, 600, 685, 620, -582, 605)
    for x in range(-504, 900, 112):
        if abs(x) < 190:
            continue
        rect(
            c,
            x - 47,
            85,
            94,
            459,
            grad(x - 47, 0, x + 47, 0, "090b22", "38305a", "0c1027"),
        )
        if day:
            rect(c, x - 47, 85, 94, 459, "73364b")
            poly(c, "ed935d", x - 47, 85, x + 47, 85, x + 47, 440, x - 47, 527)
        for dx in (-39, -32, 32, 39):
            line(c, x + dx, 95, x + dx, 540, "a2708e", 1.6)
        rect(
            c,
            x - 25,
            108,
            50,
            418,
            grad(0, 110, 0, 530, "351f53", "c22668", "ff8c70", "391953"),
        )
        for y in range(119, 500, 78):
            poly(c, "411536", x, y, x + 25, y + 37, x, y + 76, x - 25, y + 37)
            line(c, x, y, x, y + 76, "fe5984", 2)
        for d in (-1, 1):
            line(c, x + d * 25, 108, x + d * 25, 524, "ffae86", 2)
        for y in (96, 538):
            glow(c, x, y, 72, "ff346c", 117, 2)
            light(c, x, y, 3, "ff5777")
        rect(c, x + 49, 48, 13, 545, "0b122c")
        line(c, x + 49, 52, x + 49, 590, "629fd2", 2)
    # Cast shadow and exposed side of the entrance pavilion.
    offset = 53 * (1 - u)
    poly(c, "7a110817", -205 - offset, 42, -195, 32, -190, 599, -236 - offset, 600)
    poly(
        c,
        grad(-260, 0, -204, 0, "130e26", "61354a", "0c0c1b"),
        -206 - offset,
        23,
        -204,
        9,
        -204,
        600,
        -206 - offset,
        596,
    )
    for y in range(60, 600, 48):
        line(c, -206 - offset, y + 5, -205, y, "917082", 1)
    rect(c, -206, 9, 412, 591, "0c1026")
    for j in range(5):
        a = 205 - 9 * j
        rect(c, -a, 11 - j * 9, 2 * a, 16, "e79257" if day else "221632")
    if day:
        rect(c, -206, 9, 412, 591, "eb9658")
        poly(c, "954751", -206, 9, 206, 9, 206, 591, 130, 591)
    else:
        rect(
            c, -165, 0, 330, 304, grad(-165, 0, 165, 170, "38416c", "110c23", "3a172e")
        )
    for x in range(-160, 161, 40):
        line(c, x, 0, x, 302, "66070a19", 1.5)
        line(c, x + 1, 0, x + 1, 302, "44ffdfad", 0.8)
    for y in (56, 113, 170, 213, 286, 296):
        line(c, -163, y, 163, y, "87140e20", 2)
        line(c, -163, y + 1, 163, y + 1, "8adf8461", 1)
        for x in range(-156, 161, 40):
            oval(c, x, y + 5, 1.4, 1.4, "1a1025")
            oval(c, x, y + 4.5, 0.7, 0.5, "ffcd88")
    for d in (-1, 1):
        for j in range(5):
            x = d * (205 - 9 * j)
            y = 11 - j * 9
            line(c, x, 594, x, y, "824564", 5)
            line(c, x, y, -x, y, "6f405a", 4)
            line(c, x, 590, x, y, "ffb675", 1)
        glow(c, d * 175, 544, 65, "ff2356", 151, 3)
    if day:
        for i in range(60):
            x = -158 + i * 5.2
            line(c, x, 295, x + 9, 281, "832a1830", 1.1)
            line(c, x, 30, x + 10, 8, "8f2f182e", 1.3)
        for d in (-1, 1):
            for i in range(29):
                y = 372 + i * 8
                line(c, d * 155, y, d * 201, y - 26, "9a291c32", 1.4)
    for j in range(-15, 16):
        a = j * 0.099
        line(
            c,
            0,
            167,
            155 * sin(a),
            167 - 164 * cos(a),
            "452435" if day else "b76a65",
            2 if j % 3 else 5,
        )
    glow(c, 0, 146, 183, "ed115d", 155)
    for b, h in ((69, "f34676"), (64, "210e29"), (47, "ffca87"), (41, "250f2b")):
        poly(c, h, -b * 1.7, 140, 0, 140 - b, b * 1.7, 140, 0, 140 + b)
    for d in (-1, 1):
        poly(c, "77350b21", 0, 209, d * 116, 140, d * 110, 154, 0, 216)
        line(c, 0, 71, d * 116, 140, "ffe6a3", 1.6)
    oval(c, 0, 140, 31, 31, "ff517b")
    oval(c, 0, 140, 14, 30, "240d27")
    light(c, 6, 127, 4, "fff69d")
    if not day:
        glow(c, 0, 249, 249, "ff1965", 174, 0.36)
    else:
        poly(c, "80461f35", -205, 302, 206, 302, 206, 436, -154, 375)
    # Bespoke double-tube lettering.
    for j, ch in enumerate("VOODOO"):
        x = -160 + j * 55
        p = sk.Path()
        if ch == "V":
            p.moveTo(x, 221).lineTo(x + 20, 278).lineTo(x + 40, 221)
        elif ch == "D":
            p.moveTo(x, 278).lineTo(x, 221).cubicTo(
                x + 54, 212, x + 54, 287, x, 278
            ).close()
        else:
            p.addOval(sk.Rect.MakeXYWH(x, 221, 40, 57))
        c.save()
        c.translate(4 + 3 * (1 - u), 7)
        c.drawPath(p, ink("99150818", 15))
        c.translate(-2, -3)
        c.drawPath(p, ink("290e25", 13))
        c.restore()
        tubes = (
            ((14, "27162a"), (10, "ab3031"), (6, "ffeb9a"))
            if day
            else ((16, "68ff1255"), (10, "fa2659"), (6, "fff2c9"), (2, "ff6690"))
        )
        for w, h in tubes:
            c.drawPath(p, ink(h, w))
        if ch == "O":
            line(c, x + 9, 228, x + 12, 225, "fffde1", 2)
        for y in (216, 283):
            oval(c, x + 20, y, 1.3, 1.3, "ffbe78")
    if not day:
        glow(c, -82, 254, 134, "ff304a", 64 + int(15 * sin(u * 6)), 0.48)
        light(c, -96, 221, 2.2, "ff9675")
        light(c, 142, 276, 1.7, "ff695e")
    portal(c, u, day)
    for d in (-1, 1):
        for j in range(3):
            x, y = d * (113 + j * 35), 621 + j * 60
            oval(c, x, y, 18, 4, "81080919")
            poly(
                c,
                "6b10091b",
                x - 6,
                y,
                x + 5,
                y,
                x + d * 30,
                y + 32,
                x + d * 24,
                y + 31,
            )
            if j < 2:
                p = (
                    sk.Path()
                    .moveTo(x, y - 48)
                    .quadTo(x + d * 20, y + 7, x + d * 35, y + 12)
                )
                c.drawPath(p, ink("37091c", 7))
                c.drawPath(p, ink("ab1939", 5))
                c.drawPath(p, ink("ea6456", 1))
            rect(c, x - 3, y - 51, 6, 51, "25182a")
            line(c, x - 2, y - 50, x - 2, y, "ffd170", 2)
            oval(c, x, y, 10, 3, "171124")
            light(c, x, y - 52, 3, "ff9746")


def draw(c, kind, u):
    """Draw the 1.7 second approach in neon (club) or sunset ink (clubInk)."""
    sunset = kind == "clubInk"
    u = max(0.0, min(1.0, u))
    t = u + 0.19 * sin(pi * u)
    c.save()
    c.clipRect(sk.Rect.MakeWH(540, 960))
    city(c, t, sunset)
    if sunset:
        for i in range(5):
            x = 25 + i * 29 + t * 103
            y = 84 + 19 * sin(i * 2) - 30 * t
            for d in (-1, 1):
                line(c, x, y, x + d * 7, y - 3 - 3 * sin(13 * u + i), "34203b", 1.6)
    c.save()
    z = 0.72 + 0.81 * (0.24 * t + 0.76 * t * t)
    k = 0.00055 * (1 - t)
    c.translate(270 + 103 * (1 - t) ** 2, 480 + (430 - 488 + 76 * t) * z)
    c.scale(z, z)
    c.concat(sk.Matrix.MakeAll(1 - 0.17 * (1 - t), 0, 0, 0, 1, -430, -k, 0, 1))
    if not sunset:
        for x, d in ((-301, -1), (260, 1), (-258, 1)):
            a = x + d * (240 + 180 * sin(4 * u + x))
            poly(
                c,
                grad(0, 35, 0, -390, "913acbff", "003249fc"),
                x - 4,
                38,
                x + 4,
                38,
                a + 83,
                -390,
                a - 83,
                -390,
            )
            glow(c, x, 19, 86, "49bdff", 139)
    street(c, u, sunset)
    club(c, t, sunset)
    lamp(c, -313 - 62 * t, 784, 1.27)
    lamp(c, 333 + 62 * t, 784, 1.27)
    c.restore()
    if sunset:
        glow(c, 86 - 180 * t, 140, 260, "ffbd43", 136)
    else:
        glow(c, 42 - 98 * t, 275, 166, "4477ff", 61)
        rect(
            c,
            0,
            0,
            540,
            960,
            grad(0, 0, 0, 960, "45030a20", "00040a21", "00040a21", "60030918"),
        )
    c.restore()
