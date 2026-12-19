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
    # Asymmetric folded copper roof, rooflights, projecting bay, planted terrace.
    for sign in (-1, 1):
        w = 1.49 + sign * 0.25
        rise = 0.55 + 0.23 * kind
        mid = -0.08 + sign * w * 0.5
        R = rz(-sign * math.atan(rise / w))
        for j in range(19):
            a.box(
                (mid, 1.77 + rise * 0.5, -1.34 + 0.174 * j + 0.21 * kind),
                (sqrt(w * w + rise * rise), 0.072, 0.176),
                ["33313a", "373845", "30333e"][j % 3],
                0.005,
                0.14,
                R,
            )
            a.box(
                (mid, 1.82 + rise * 0.5, -1.34 + 0.174 * j + 0.21 * kind),
                (sqrt(w * w + rise * rise), 0.025, 0.018),
                "625248",
                R=R,
            )
        for j in range(14):
            h = rise * (1 - (j + 0.5) / 14)
            a.box(
                (-0.08 + sign * (j + 0.5) * w / 14, 1.69 + h * 0.5, 0.15),
                (w / 14, 0.13 + h, 2.52),
                "6b4030" if j % 3 else "935f3e",
            )
    a.box((1.12, 1.68, -0.45), (0.32, 1.47, 0.54), "776358", 0.016)
    a.box((1.12, 2.43, -0.45), (0.45, 0.09, 0.63), "2b2a34")
    for j in range(14):
        a.box((-1.26, 0.94, j * 0.18 - 1.11), (0.02, 0.36, 0.02), "413633")
    a.box((-1.26, 1.13, 0.061), (0.04, 0.04, 2.57), "b78960")
    return a


@memo(None)
def site():
    m = Model()
    for side in (-1, 1):
        for j in range(9):
            z = -6 + j * 1.52
            m.cyl(1.95 * side, 0.61, z, 0.026, 0.87, "694737")
            for h in (0.5, 0.74, 0.96):
                m.tube((1.95 * side, h, z), (1.95 * side, h, z + 1.52), 0.009, "857158", N=5)
        for j in range(4):
            for k in range(3):
                x = side * (2.19 + k * 0.256)
                z = 4.32 - j * 0.327
                m.cyl(x, 0.54, z, 0.109, 0.34, "954a31", N=12)
                for h in (0.39, 0.45, 0.64, 0.706):
                    m.cyl(x, h, z, 0.112, 0.016, "392e30", N=12)
                m.box((x, 0.55, z + 0.11), (0.084, 0.092, 0.008), "e0b84c", R=rz(0.79))
    # A shuttered decontamination shed, bridge and weathered surveillance mast.
    for j in range(9):
        m.box((0, 0.242, 2.66 + j * 0.093), (4.5, 0.08, 0.08), "725f4c")
    for j in range(3):
        m.box((-2.96, 0.68, 2.6 - j * 0.89), (1.12, 0.77, 0.83), "645542")
        m.box((-2.96, 1.09, 2.6 - j * 0.89), (1.21, 0.12, 0.87), "544638", R=rz(0.08))
    for x in (2.1, 2.38):
        m.cyl(x, 1.09, 2.49, 0.033, 1.8, "563e33")
    m.box((2.24, 2.08, 2.49), (0.75, 0.55, 0.72), "3f4340")
    m.box((2.24, 2.12, 2.87), (0.58, 0.14, 0.01), "ba7842", m=5.1)
    m.box((2.24, 2.41, 2.49), (0.96, 0.119, 0.89), "5a4034")
    m.cyl(2.24, 2.65, 2.49, 0.022, 0.49, "553832")
    m.ball((2.24, 2.93, 2.49), 0.054, "ff382b", 7)
    return m


def land(i):
    first = i < 825
    u = E(i, 764, 825) if first else E(i, 1485, 1638)
    sick = E(i, 1531, 1581)
    run = ramp(i, 1487, 1508)
    if first:
        eye = [-6.2 + 11 * u, 9 - 5 * u, 17 - 4 * u]
        look = [0, 0.67, -0.37 + 1.4 * u]
    else:
        eye = [-2.1 + 3.36 * u, 6 + 5 * run - 7.24 * u, 10 + 5 * run - 4.91 * u]
        look = [2.1 * u, 0.58 + 0.46 * u, 3.32 * u]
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
        h = E(i, 766 + j * 1.5, 780 + j * 1.5) if first else 1 - E(i, 1528 + 3 * j, 1579 + j)
        if h > 0:
            draw(
                villa(j % 2),
                [3.51 * side, 0.35 - 0.33 * sick, (j // 2 - 1) * 4.13],
                ry(0.5 if side == -1 else -0.26) @ np.diag([side, h, 1]),
            )
    if not first:
        draw(site(), [0, -3.1 * (1 - E(i, 1537, 1578)), 0])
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
        glow(249, 441, 608, gold, 0.13 * E(i, 817, 825))
    else:
        if sick:
            rect(0, 0, 540, 960, tint("716635", 0.14 * sick))
            if i < 1586:
                fade(1 - E(i, 1571, 1586))
                y = 188 + 497 * E(i, 1531, 1579)
                rect(
                    0,
                    y - 27,
                    540,
                    51,
                    gr(0, y - 27, 0, y + 23, "00141816", "50ffdc95", "00141816"),
                )
                ln("91ffdd88", 1, (0, y), (540, y))
                pop()
            glow(0, 500, 451, red, sick * (0.19 + 0.13 * sin(i * 0.36)))
            particles(i)
        if i >= 1563:
            fade(E(i, 1562, 1568))
            txt("УЧАСТОК 07    /    АКТ ОСМОТРА", 270, 192, 15, gold)
            txt("ХИМИЧЕСКИЙ ПОЛИГОН", 270, 235, 32, white)
            ln(red, 2, (67, 264), (474, 264))
            pop()
        if i >= 1595:
            fade(E(i, 1594, 1599))
            stamp(
                "СТРОИТЬ ЗАПРЕЩЕНО",
                414 - 88 * (1 - ramp(i, 1595, 1600)),
                1 + -0.2 * (1 - ramp(i, 1595, 1600)) - 0.08 * E(i, 1629, 1635),
            )
            pop()
