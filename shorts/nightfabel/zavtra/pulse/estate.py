from design import *


@memo(None)
def terrain():
    rng = random.Random(778)
    earth, grove, lines, water, sludge = [Model() for _ in range(5)]
    earth.box((0, -0.52, 0), (12, 1, 14), "40322e", 0.19)
    for y in [-0.46, -0.64, -0.83]:
        earth.box((0, y, 0), (12.02, 0.08, 14.01), "261b21", 0.035)
    x, z = np.meshgrid(np.linspace(-5.99, 5.99, 131), np.linspace(-6.99, 6.99, 161))
    y = np.clip(
        (abs(x - 0.55 * np.sin(z * 0.84)) - 1.46 - 0.31 * np.cos(1.7 * z)) * 0.62, -0.3, 0.28
    )
    y += 0.046 * np.sin(7 * x) * np.sin(5 * z) + 0.02 * np.sin(20 * x + z * 4) + 0.04
    p = np.stack([x, y, z], 2)
    earth.add(p, unit(np.cross(np.gradient(p, axis=0), np.gradient(p, axis=1))), "304339")
    for side in (-1, 1):
        lines.tube((6 * side, 0.38, -7), (6 * side, 0.38, 7), 0.033, "ffa634", 6.6)
        lines.tube((-6, 0.38, 7 * side), (6, 0.38, 7 * side), 0.033, "ffad4d", 6.5)
        for j in range(53):
            xx = side * rng.uniform(4.96, 5.88)
            zz = rng.uniform(-6.8, 6.8)
            if j < 17:
                xx = side * rng.uniform(2.35, 5.15)
                zz = rng.choice([-6.45, -2.02, 2.13, 6.18]) + rng.uniform(-0.45, 0.45)
            h = rng.uniform(0.77, 2.12)
            grove.cyl(xx, h * 0.4 + 0.18, zz, 0.049, h * 0.78, "533324", N=6)
            for k in range(5):
                ang = np.linspace(0, pi * 2, 19)
                u = np.arange(19) % 2
                r = h * (0.23 - 0.031 * k) * (0.51 + u * 0.49)
                bottom = np.stack(
                    (r * np.cos(ang), (0.17 + k * 0.144 + 0.063 * (1 - u)) * h, r * np.sin(ang)),
                    1,
                )
                pts = np.array(
                    [bottom, np.broadcast_to([0, (0.58 + k * 0.13) * h, 0], bottom.shape)]
                )
                grove.add(
                    pts + [xx, 0.25, zz],
                    unit(bottom + [0, 0.08, 0]),
                    ["12292b", "193333", "19443e", "29534b", "416358"][k],
                )
    for w, toxic in [(water, False), (sludge, True)]:
        w.box((0, 0.112, 0), (5.15, 0.048, 13.97), "15201c" if toxic else "133952", 0.01)
        for j in range(1100):
            x0 = rng.uniform(-2.2, 2.2)
            z0 = rng.uniform(-6.97, 6.97)
            bright = abs(x0 - 0.6 * sin(z0)) > 0.77 and cos(z0 * 1.52) < 0.1 and not toxic
            w.box(
                (x0, 0.14, z0),
                (rng.uniform(0.02, 0.26), 0.003, rng.uniform(0.006, 0.026)),
                (
                    rng.choice(["a36a38", "ffbe6e", "674839"])
                    if bright
                    else ("4a4921" if toxic else "39677d")
                ),
                m=5.1 if bright else 0,
            )
    for j in range(12):
        earth.box((0, 0.07, 6.99 - j * 1.27), (11.95, 0.01, 0.009), "60808a")
    return earth, grove, lines, water, sludge


@memo(None)
def villa(kind):
    a = Model()
    for n in range(2):
        x = n * 0.24
        z = n * (0.29 - kind * 0.24)
        y = n * 0.85
        for h in [0, 0.83]:
            a.box((x, y + h, z), (2.72, 0.114, 2.81), "86776b" if h else "5f5145", 0.022)
            a.box((x, y + h - 0.062, z), (2.66, 0.018, 2.73), "543c32")
        a.box((x + 0.38, y + 0.41, z), (1.4, 0.74, 2.46), "594739", m=3)
        a.box((x - 0.51, y + 0.42, z), (1.16, 0.71, 2.31), "302623")
        for j in range(8):
            a.box(
                (x - 1.11, y + 0.414, z - 1 + j * 0.29),
                (0.046, 0.71, 0.28),
                ["ffbe75", "f7a545", "6a3d1a", "ffca80"][(j + n + kind) % 4],
                m=5.94,
            )
            a.box((x - 1.16, y + 0.42, z - 1.15 + j * 0.29), (0.057, 0.74, 0.032), "2c2223")
        for j in range(5):
            a.box(
                (x - 1 + j * 0.31, y + 0.411, z + 1.172),
                (0.293, 0.707, 0.067),
                ["ffdc9b", "ff9a4c", "824623", "fcaf47", "ffdc90"][j],
                m=5.82,
            )
        for j in range(10):
            a.box((x + 0.482 + 0.067 * j, y + 0.402, z + 1.26), (0.034, 0.734, 0.093), "c18b60")
        a.box((x - 1.251, y + 0.734, z), (0.028, 0.019, 2.39), "ffc45d", m=6.4)
    for j in range(5):
        a.box((-1.37 - j * 0.131, -0.027 * j, 0), (0.16, 0.055, 1.24), "937a65")
    a.box((0.68, 1.78, -0.56), (0.52, 0.3, 0.67), "665c58", 0.024)
    return a


@memo(None)
def barrels():
    a = Model()
    for j in range(3):
        b = Model()
        b.cyl(0, 0.69, 0, 0.49, 1.38, ["ab4e27", "844026", "a45b21"][j])
        for h in [0.014, 0.32, 1.04, 1.38]:
            b.cyl(0, h, 0, 0.514, 0.064, "433831", 0.65)
        b.cyl(0.17, 1.423, 0.18, 0.097, 0.038, "171819")
        b.box((0, 0.69, 0.495), (0.48, 0.48, 0.02), "ffd65a", 0.01, R=rz(0.785))
        b.ball((0, 0.75, 0.516), (0.137, 0.11, 0.015), "201717")
        b.box((0, 0.65, 0.518), (0.134, 0.068, 0.024), "251916")
        for s in [-1, 1]:
            b.ball((s * 0.054, 0.74, 0.536), 0.03, "ffd25a")
            b.tube((s * 0.127, 0.59, 0.53), (-s * 0.116, 0.495, 0.53), 0.016, "1e1713")
        for k in range(16):
            r = 1.27 * sin(k * 2.7)
            b.box(
                (0.49 * sin(r), 1.24, 0.49 * cos(r)),
                (0.022, 0.23 + 0.16 * sin(k), 0.008),
                "612512",
                R=ry(r),
            )
        a.copy(
            b,
            [(j - 1) * 1.13, 0.01 + (0.2 if j == 2 else 0), 0.32 - abs(j - 1) * 0.52],
            rz([0.18, -0.08, -0.32][j]) @ ry(0.22),
        )
    return a


def land(i):
    first = i < 825
    u = E(i, 764, 825) if first else E(i, 1485, 1638)
    sick = E(i, 1535, 1587)
    run = ramp(i, 1487, 1508)
    if first:
        eye = [-6.2 + 11 * u, 9 - 5 * u, 17 - 4 * u]
        look = [0, 0.67, -0.37 + 1.4 * u]
    else:
        eye = [-2.1 + 3.36 * u, 6 + 6 * run - 9.61 * u, 8 + 5 * run - 4.74 * u]
        look = [0, 0.58 + 0.35 * u, 3.8 * u]
    a, g, l, w, s = terrain()
    begin(eye, look, 50, roll=-0.067 + 0.121 * u)
    draw(a)
    draw(w, [0, -0.045 * sick, 0])
    draw(s, [0, -0.045 + 0.045 * sick, 0])
    size = E(i, 763, 780) if first else 1
    draw(g, [0, 0, 0], np.diag([1, 0.01 + size * (1 - 0.59 * sick), 1]))
    if sick < 0.68:
        draw(l, [0, 0, 0], np.diag([1, max(0.02, 1 - sick * 1.54), 1]))
    for j in range(6):
        side = (-1) ** j
        h = E(i, 766 + j * 1.5, 780 + j * 1.5) if first else 1 - E(i, 1534 + 2 * j, 1573 + j)
        if h > 0:
            draw(
                villa(j % 2),
                [3.51 * side, 0.35 - 1.13 * sick, (j // 2 - 1) * 4.13],
                ry(0.5 if side == -1 else -0.26) @ np.diag([side, h, 1]),
            )
    if not first:
        for z in [4.1, -0.48]:
            draw(barrels(), [0, -1.7 + 1.95 * E(i, 1545, 1578), z], ry(0.19 * sin(z)))
    bg(finish(12))
    rect(0, 0, 540, 960, gr(0, 0, 0, 930, "77101b35", "20061429", "50050d24"))
    for j in range(3):
        glow(273 + 94 * sin(i * 0.013 + j * 3), 413 + j * 39, 84, gold, 0.19 * (1 - sick), 209)
    if first:
        fade(1 - E(i, 767, 782))
        for j in range(22):
            ln("767ac6ef", 1, (0, 43 * j), (540, 43 * j))
            ln("767ac6ef", 1, (29 * j, 0), (29 * j, 960))
        pop()
        fade(E(i, 783, 790))
        tr(266, 225 - 267 * (1 - ramp(i, 783, 799)), 1 + 0.08 * hit(i, 799))
        ln(gold, 1, (0, 50), (0, 147))
        el(0, 147, 4, 4, gold)
        rect(-173, -49, 346, 97, "ef121b25", 4)
        rect(-173, -49, 346, 97, gold, 4, 1.4)
        txt("УЧАСТОК   07", 0, -20, 15, white)
        txt("ЗАЛОГ · 24 МЛН €", 0, 14, 30, gold, 313)
        pop()
        pop()
        glow(249, 441, 608, gold, 0.99 * E(i, 817, 825))
    else:
        if sick:
            for j in range(44):
                glow(
                    270 + 283 * sin(j * 9 + 0.024 * i),
                    511 + 180 * sin(j * 14 + i * 0.018) - sick * 100,
                    107 + 75 * sin(j * 0.76),
                    "b4cb38",
                    (0.23 * hit(i, 1565, 16) + 0.078) * sick,
                    56 + 25 * sin(j),
                )
            glow(0, 500, 451, red, sick * (0.19 + 0.13 * sin(i * 0.36)))
            particles(i)
        if i > 1551:
            fade(E(i, 1551, 1562))
            txt("АРХИВ   /   УЧАСТОК 07", 270, 192, 15, gold)
            txt("ОБЪЕКТ: ХИМПОЛИГОН", 270, 235, 32, white)
            ln(red, 2, (67, 264), (474, 264))
            pop()
        if i >= 1595:
            fade(E(i, 1594, 1599))
            stamp(
                "СТРОИТЬ ЗАПРЕЩЕНО",
                604 - 172 * (1 - ramp(i, 1595, 1600)),
                1 + 1.2 * (1 - ramp(i, 1595, 1600)) + 2 * E(i, 1629, 1635),
            )
            pop()
