"""Midnight entrance. Reflections sampled from the animated lit facade."""

from design import *
import design as D


def outside(i):
    bg()
    u = E(i, 768, 837)
    gap = 140 * E(i, 790, 824)
    tr(270, 464, 0.91 + 0.31 * u)
    tr(-270, -434)
    rect(-190, -210, 920, 1000, gr(0, -35, 0, 688, "16233b", "442630", "100f1c"))
    for y in range(-95, 660, 22):
        ln("73090f1c", 1, (-150, y), (700, y))
    # Stone piers and sash windows in deep reveals
    for j in range(-2, 3):
        x = 270 + j * 164
        rect(x - 66, -74, 132, 260, "110f1c", 54)
        rect(
            x - 55,
            -74,
            110,
            249,
            gr(
                x - 54,
                0,
                x + 55,
                0,
                "71373b",
                "ffa85a" if j != 1 else "593c40",
                "4a2a3a",
            ),
            41,
        )
        for k in range(-2, 3):
            rect(x - 2 + 22 * k, -65, 4, 244, "1d1621")
        for y in [26, 101, 172, 184]:
            rect(x - 70, y, 140, 6, "181320")
            rect(x - 70, y, 140, 1, "bd7860")
        rect(
            x + 63,
            -100,
            38,
            306,
            gr(x + 63, 0, x + 101, 0, "372836", "795043", "241d2a", "161827"),
        )
        for k in range(9):
            b = x - 62 + 15 * k
            ln("141321", 3, (b, 177), (b, 116))
            ln("c0805b", 0.8, (b + 2, 177), (b + 2, 117))
        rect(x - 70, 113, 139, 6, "18121c")
        rect(x - 70, 113, 139, 1, "d68c57")
    for s in (-1, 1):
        for j in range(16):
            x = 270 + s * (151 + j * 12)
            rect(
                x - 5,
                290,
                11,
                325,
                gr(x - 5, 0, x + 5, 0, "613034", "b06341", "321c27", "110f20"),
            )
            if j in (2, 6, 12):
                rect(x - 1, 345, 2, 226, "ffdfa4")
                glow(x, 451, 31, "ff7929", 0.74, 207)
        tr(270, 0, s, 0, 1)
        for k in range(5):
            ln(
                "efa262",
                1,
                (164 + k * 12, 560),
                (230 + k * 12, 495),
                (230 + k * 12, 366),
            )
        pop()
    # Receding foyer, ribbed vault, lights and a runner up to the landing.
    rect(122, 294, 296, 319, "090c19")
    for j in range(6):
        w = 146 - 18 * j
        y = 301 + 29 * j
        r = sk.Rect.MakeXYWH(270 - w, y, w * 2, 362)
        rect(270 - w, y, w * 2, 344, "4d2730", w * 0.63, 8)
        rect(270 - w, y, w * 2, 344, "ffb968", w * 0.63, 1.8)
        for s in [-1, 1]:
            x = 270 + w * s
            glow(x, 451, 33, "f98432", 0.53, 153)
            el(x, 457, 5, 13, "fff0ba")
    for j in range(37):
        a = j * 2.4
        x = 270 + cos(a) * (22 + j * 0.88)
        y = 420 - abs(x - 270) * 0.72 + 6 * cos(3 * a)
        ln("ab7f58", 1, (x, 286), (x, y))
        el(x, y, 2, 6, "ffdea1")
        glow(x, y, 15, "ff9043", 0.63)
    glow(270, 475, 60, "d64529", 0.54)
    for j in range(-5, 6):
        x = 270 + j * 8
        h = 10 + 16 * cos(j * 0.43) ** 2
        rect(x, 493 - h, 2, h, "ce7943")
        glow(x, 493 - h, 7, gold, 0.42)
    for j in range(9):
        y = 493 + j * 13
        rect(126, y, 288, 14, gr(0, y, 0, y + 14, "bd7850", "191724", "291621"))
        w = 39 + j * 6
        rect(270 - w, y, w * 2, 14, gr(0, y, 0, y + 14, "bb3840", "571527"))
        for s in [-1, 1]:
            rect(270 + s * w, y, 3, 14, gold)
    for s in (-1, 1):
        tr(270, 0, s, 0, 1)
        D.c.clipRect(sk.Rect.MakeXYWH(0, 310, 149, 300))
        tr(gap, 0)
        rect(0, 310, 150, 310, gr(0, 320, 84, 626, "ff281827", "f6111c2b", "fa0a101d"))
        for x in (2, 10, 140):
            rect(x, 319, 2, 282, "f4b76e")
        for j in range(9):
            ln("ae7952", 1.8, (32, 465 + j * 7), (127, 390 + j * 7), (127, 356))
        rect(17, 451, 6, 82, gr(17, 0, 23, 0, "71403a", "ffdc95", "bc7640"), 3)
        pop()
        pop()
    # Marquee with a stepped crest and projecting soffit
    for y, w, c in [
        (197, 265, "090c18"),
        (206, 255, "753732"),
        (211, 250, "1c1120"),
        (218, 244, "eb9551"),
        (222, 240, "101322"),
    ]:
        rect(270 - w, y, 2 * w, 100, c, 12)
    path("231522", (5, 308), (535, 308), (479, 344), (61, 344))
    for j in range(19):
        x = 54 + j * 24
        el(x, 323, 3, 2, "ffedc3")
        glow(x, 324, 20, "ffc269", 0.54)
    for y in (209, 218, 305, 311):
        ln("ffc178", 2, (21, y), (519, y))
        glow(270, y, 348, "ff8438", 0.4, 17)
    for j in range(5):
        h = 26 - abs(j - 2) * 6
        rect(246 + j * 11, 205 - h, 5, h, "ffcf7e", 2)
    for j, ch in enumerate("VOODOO"):
        x = 85 + j * 74
        glow(x, 262, 68, "ff6633", 0.34)
        for b, c in [(4, "a94827"), (1.7, "ffb455"), (0, "fff1c1")]:
            txt(ch, x, 261, 64, c, b=b)
    # Steps, brass edge strips, wet stone and velvet rope
    for j in range(3):
        y = 606 + j * 16
        rect(-140, y, 820, 18, gr(0, y, 0, y + 15, "846054", "282335", "121522"))
        w = 101 + j * 12
        rect(270 - w, y, 2 * w, 17, gr(0, y, 0, y + 17, "cf4141", "551426"))
        ln("f7ad5d", 1.3, (270 - w, y), (270 + w, y))
    for s in (-1, 1):
        tr(270, 0, s, 0, 1)
        for j in range(3):
            x = 122 + j * 28
            y = 614 + j * 18
            if j < 2:
                ln("5f1024", 7, (x, y - 66), (x + 18, y - 5, x + 28, y - 48))
                ln("d84038", 2, (x, y - 67), (x + 18, y - 8, x + 28, y - 49))
            el(x, y + 2, 16, 5, "17111e")
            el(x, y, 15, 4, "a87248")
            rect(
                x - 4,
                y - 70,
                8,
                70,
                gr(x - 4, 0, x + 4, 0, "633133", "ffd282", "7b402f"),
            )
            el(
                x,
                y - 71,
                8,
                8,
                gr(x - 6, y - 78, x + 5, y - 64, "fff9ae", "dd8c45", "341523"),
            )
            glow(x - 4, y - 75, 14, gold, 0.57)
        pop()
    pop()
    a = out()
    edge = round(2 * (464 + 220 * (0.91 + 0.31 * u)))
    y, x = np.mgrid[: 1920 - edge, :1080].astype("f")
    rip = 2 * np.sin(0.18 * y + np.sin(0.02 * x)) + np.sin(0.68 * y + 0.014 * x)
    ref = cv2.remap(
        a,
        x + 3 * rip,
        edge - 1 - y * 1.77 + rip * 3,
        cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_REPLICATE,
    )
    a[edge:] = cv2.addWeighted(
        cv2.GaussianBlur(ref, (13, 27), 4, sigmaY=9),
        0.43,
        np.full_like(ref, [26, 16, 11]),
        0.88,
        0,
    )
    bg(a)
    for j in range(145):
        x = (j * 227 + i * 1.9) % 590
        y = (j * 79 + i * 26) % 1030
        ln("4599c3d7", 0.68, (x, y), (x + 2, y + 22))
    for j in range(14):
        t = ((i + 9 * j) % 22) / 22
        el(
            (j * 251) % 540,
            edge * 0.5 + 7 + (j * 147) % 103,
            t * 23,
            t * 4,
            tint("ffcd8e", 0.42 * (1 - t)),
            0.9,
        )
    glow(488, 615, 221, ice, 0.13)
