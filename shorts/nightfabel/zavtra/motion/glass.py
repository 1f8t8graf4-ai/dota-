"""Vadim A at the passenger window. Both hands remain below the sill."""

from palette import *


def window(i):
    n = min(i, 70)
    v.alley(n / 30, 150 + min(n, 72) * 0.67, 4)
    v.drizzle(n / 30, 200)
    d.g = v.c
    lean = S(n, 0, 15)
    out = S(n, 52, 77)
    hit = F.beat(n, 13, 2.4) + F.beat(n, 22, 2.2)
    x = 300 - 28 * lean - 37 * out + 3 * sin(n * 0.08)
    y = 322 + 28 * lean + 5 * hit
    # Collar and face share the same transform. Small head movements are about the neck.
    tr(x, y, 1.22 + 0.055 * lean, r=-4 + 3 * lean)
    with F.performance(
        n, F.callout, 0.08 + 0.67 * S(n, 44, 55), 0.55 + 0.28 * lean, F.beat(n, 32, 1.6)
    ):
        v.suit(1.20 + 0.005 * n, "A", 1)
    back()
    poly(
        grad(653, 960, "273447", "091120", "0c1421"),
        (-10, 656),
        (217, 673, 541, 648),
        (550, 965),
        (-10, 965),
    )
    seg("899eb3", 2, (0, 662), (232, 681, 540, 655))
    seg("384860", 6, (0, 779), (280, 770, 541, 701))
    poly("0a1120", (-1, -1), (541, -1), (541, 78), (175, 26, 0, 172))
    seg("667687", 2, (0, 172), (175, 26, 540, 78))
    seg("091020", 59, (556, 707), (407, 813, 443, 1021))
    v.drizzle(n / 30, 65, 620)
    for dx, h, b, k, f in F.optics.drops[:78]:
        if 0.25 < dx < 0.70:
            continue
        xx = dx * 540
        yy = (h * 630 + (0.07 + k * 0.28) * i) % 643
        el(xx, yy, 1 + k, 2.6 + k, "5abee7ff")
        line(xx, yy - 3, xx + 3, yy - 9 - 13 * f, "357d9dbc")
    v.glow(69, 145, 260, "ffbd6d", 62)
    if 3 <= i < 20:
        title("МАКС!")
    if 23 <= i < 66:
        title("ЭТО ТВОЙ", "ЛУЧШИЙ ДРУГ.")
    return cv2.cvtColor(v.grade(v.C.output()), cv2.COLOR_RGB2BGR)
