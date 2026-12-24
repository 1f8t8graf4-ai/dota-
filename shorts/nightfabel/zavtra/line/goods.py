"""Small-scale props. Project rim, edge bands and cast shadows independently."""

from room import *


def fountain(c):
    x, z = 134, -238 - 14 * c.turn
    thin = 0.54 if getattr(c, "arc", False) else 1
    a = 0.032
    c.table(x, 2, z, a)
    d.g.scale(thin, 0.84 if thin < 1 else 1)
    glow(7, -3, 25, 130, "090718", 212)
    box(-3, -93, 15, 184, "81080a17", 6)
    box(-4, -91, 10, 181, "be090715", 4)
    back()

    def pt(t, h, r):
        h *= thin
        r *= thin
        if thin < 1:
            t *= 0.84
        X = x + t * sin(a) + r * cos(a)
        Z = z + t * cos(a) - r * sin(a)
        X, Z = c.world(X, Z)
        return c.p(X, h, Z)

    def section(t, r):
        X, Z = c.world(x + t * sin(a), z + t * cos(a))
        # Tangent pair as seen by this eye.
        cross = (c.x - X) * cos(c.r + a) + (c.z + Z) * sin(c.r + a)
        phi = math.atan2(c.y - 10, cross)
        return [
            pt(t, 10 + r * sin(phi + k), r * cos(phi + k))
            for k in np.linspace(-pi / 2, pi / 2, 21)
        ]

    gold = ["674138", "c2884b", "fff1bd", "fdcd75", "744939", "542635", "d08e4e"]
    black = ["161425", "363852", "758393", "2e3851", "16172a", "0c1222", "17263a"]
    start = None
    for t, r, m in [
        (88, 0, gold),
        (86, 4, gold),
        (81, 6, black),
        (74, 6, black),
        (71, 6, gold),
        (66, 6, black),
        (-16, 7, black),
        (-17, 8, gold),
        (-20, 8, gold),
        (-22, 8, black),
        (-25, 8, gold),
        (-29, 8, gold),
        (-80, 8, black),
        (-83, 8, gold),
        (-87, 8, black),
        (-91, 7, black),
        (-93, 6, gold),
    ]:
        end = section(t, r)
        if start:
            u, v = start[0], start[-1]
            if math.dist(u, v) < 1:
                u, v = end[0], end[-1]
            poly = [*start, *end[::-1]]
            seg(linear(*u, *v, *m), 0, *poly)
            seg(linear(*end[0], *end[-1], *m), 0.72, *end)
        start = end
    cap = [pt(-93, 10 + 6 * sin(k), 6 * cos(k)) for k in np.linspace(0, 2 * pi, 41)]
    seg("b17748", 0, *cap)
    seg(
        "2b2030",
        0,
        *[
            pt(-93.3, 10 + 4.4 * sin(k), 4.4 * cos(k))
            for k in np.linspace(0, 2 * pi, 41)
        ]
    )
    for shift, w, color in [
        (1.4, 4, "66100a1b"),
        (0, 2.4, "e4a95c"),
        (-0.42, 0.84, "ffe9a8"),
    ]:
        u, v, w1 = pt(-86, 17, shift), pt(-77, 20, shift), pt(-41, 19, shift)
        seg(color, w, *[u, v, w1])


def humidor(c):
    # Low cedar box, sliding glass partly open, brass hardware and banded cigars.
    X, Z = c.world(121 + 175 * c.turn, -534 + 140 * c.turn)
    a = -0.086 + 0.416 * c.turn

    def layer(y):
        c.plane(X, y, Z, a)

    layer(2)
    glow(8, -6, 133, 117, "0c0914", 231)
    box(-91, -66, 185, 134, "c50c0914", 5)
    back()

    def xyz(x, h, z):
        return c.p(X + x * cos(a) + z * sin(a), h, Z - x * sin(a) + z * cos(a))

    for x1, z1, x2, z2 in [(-88, 61, -88, -61), (-88, -61, 88, -61)]:
        seg(
            grad(xyz(x1, 47, z1)[1], xyz(x1, 3, z1)[1], "65392c", "2c1821", "44252a"),
            0,
            xyz(x1, 3, z1),
            xyz(x2, 3, z2),
            xyz(x2, 47, z2),
            xyz(x1, 47, z1),
        )
        for j in (6, 34, 41):
            seg("a3734c" if j != 34 else "1c111b", 1.65, xyz(x1, j, z1), xyz(x2, j, z2))
    layer(47)
    box(-88, -61, 176, 122, linear(-90, 0, 85, 0, "905037", "5b2f26", "472635"), 4)
    box(-84, -57, 168, 114, "cea670", 3, 1)
    box(-78, -51, 156, 102, "170e19", 3)
    cedar = getattr(c, "arc", False)
    if cedar:
        for j in range(21):
            line(-77, j * 4.8 - 49, 77, j * 4.8 - 48, "63452622", 1)
    for i in range(5):
        if cedar:
            tr(
                [-6, 7, -4, 4, -2][i],
                37 - 18 * i,
                [0.89, 0.9, 0.95, 0.9, 0.98][i],
                0.85,
                r=[1, -1.7, 0, 1.3, -1][i],
            )
        else:
            tr([0, 2, -1, 4, 1][i], 39 - 19 * i, r=[-0.4, 0, 0.4, -0.25, 0][i])
        box(
            -72,
            -8.6,
            144,
            17.2,
            grad(-9, 9, "39222a", "b0653f", "7e4432", "492532", "1f1720"),
            8,
        )
        for j in range(12):
            x = j * 10 - 63
            line(x, -6, x + 6, 5, "49432123", 0.6)
        if cedar:
            rng = random.Random(i)
            for k in range(46):
                cx, cy = rng.uniform(-65, 59), rng.uniform(-7, 6)
                line(
                    cx,
                    cy,
                    cx + rng.uniform(1, 6),
                    cy + 1,
                    "66815437" if k % 2 else "598c4826",
                    0.65,
                )
            el(-68, 0, 3.8, 7.3, "371e1e")
            d.g.translate(3 * i, 0)
        box(-47, -8.8, 20, 17.6, grad(-9, 9, "533332", "ffdc83", "a56238", "462329"), 1)
        box(
            -44,
            -8.8,
            14,
            17.6,
            grad(-9, 9, "4f2030", "7c5134" if cedar else "ad3932", "5e2031"),
            1,
        )
        el(-37, 2, 5, 4, "ebbe73")
        el(-37, 2, 3, 2, "651e27")
        back()
    box(-10, -52, 88, 104, "56355e7b")
    line(-10, -51, -10, 52, "f5da99", 1.5)
    back()
    # Lock at front, facing the viewer.
    seg(
        "d19961",
        0,
        xyz(-13, 15, -62),
        xyz(13, 15, -62),
        xyz(13, 39, -62),
        xyz(-13, 39, -62),
    )
    el(*xyz(0, 26, -63), 2.1, 3.8, "251923")
