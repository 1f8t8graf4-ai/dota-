from design import *


@memo(None)
def facade():
    m = Model()
    rng = random.Random(277)
    for k in range(41):
        for j in range(-5, 6):
            x = j * 2.08
            y = k * 2.6
            m.box(
                (x, y, 0),
                (2.07, 2.52, 0.23),
                rng.choice(["243550", "283754", "172338", "443f49", "253251"]),
            )
            m.box((x, y + 1.23, 0.23), (2.08, 0.16, 0.48), "0f131c")
            m.box((x - 1.026, y, 0.17), (0.062, 2.6, 0.33), "536071", m=0.64)
            if rng.random() < 0.39:
                m.box(
                    (x, y, 0.13),
                    (1.93, 2.17, 0.03),
                    rng.choice(["7f6957", "96715b", "97836d", "3d5069", "4b5972"]),
                )
                m.box((x, y + 0.91, 0.16), (1.72, 0.035, 0.01), "ffd785", m=6)
                m.box((x, y - 0.78, 0.19), (1.88, 0.5, 0.027), "212130")
                if rng.random() < 0.45:
                    m.ball((x + 0.37, y + 0.24, 0.18), (0.12, 0.154, 0.026), "1b1922", N=8)
                    m.box((x + 0.37, y - 0.2, 0.18), (0.38, 0.68, 0.054), "1a1923")
    return m


@memo(None)
def city(director):
    rng = random.Random(515 + int(director))
    im = Image.new("RGB", (1690, 1280))
    p = ImageDraw.Draw(im)
    for j in range(1280):
        a = math.exp(-(((j - 583) / 207) ** 2))
        p.line(
            (0, j, 1690, j),
            tuple(
                int(q)
                for q in mix([9, 18, 42], [135, 81, 91] if not director else [32, 94, 136], a)
            ),
        )
    for z in range(3):
        for j in range(45):
            x = rng.randint(0, 1690)
            y = rng.randint(485, 605) + z * 65
            w = rng.randint(42, 122)
            p.rectangle((x, y, x + w, 955), fill=rng.choice(["#1b2439", "#111831", "#1c2633"]))
            for xx in range(x + 4, x + w - 5, 10):
                for yy in range(y + 5, 909, 13):
                    if rng.random() < 0.42:
                        p.rectangle(
                            (xx, yy, xx + 4, yy + 4),
                            rng.choice(["#eec788", "#f89765", "#688ba0"]),
                        )
        if z == 1:
            if not director:
                for m in range(4):
                    x = 592 + 77 * m
                    y = [384, 285, 367, 429][m]
                    w = [72, 86, 74, 97][m]
                    p.rectangle((x, y, x + w, 776), "#16223c")
                    for j in range(y, 726, 11):
                        p.line((x, j, x + w, j), rng.choice(["#4678ab", "#d6ae88", "#253557"]), 3)
                    p.line((x, y, x, 755), "#8dd7fc", 4)
                    p.line((x + w, y, x + w, 755), "#faa35b", 3)
            else:
                for k in range(5):
                    x = 421 + 190 * k
                    y = 578 - (k == 3) * 102
                    p.rectangle((x, y, x + 191, 707), "#773d2c")
                    p.rectangle((x, y - 107, x + 79, 623), "#8e4835")
                    p.polygon(
                        [(x - 11, y - 104), (x + 40, y - 247), (x + 90, y - 104)], "#253e4a"
                    )
                    p.line((x + 38, y - 236, x + 38, y - 278), "#ffb346", 4)
                    for h in range(12):
                        p.rectangle((x + 16 * h, y - 17, x + 16 * h + 7, y + 6), "#b56538")
                    for h in range(6):
                        p.rectangle((x + 7 + 12 * h, y - 98, x + 11 + 12 * h, y - 88), "#ffbd67")
                    for h in range(4):
                        p.line((x + 4, y - 105 - 8 * h, x + 75, y - 105 - 8 * h), "#dfa577", 3)
                    if k != 3:
                        for h in range(3):
                            p.rectangle(
                                (x + 10 + h * 23, y - 72, x + 17 + h * 23, y - 26), "#391b22"
                            )
                        continue
                    p.ellipse((x + 13, y - 86, x + 65, y - 34), "#ffbc5f")
                    p.ellipse((x + 18, y - 81, x + 60, y - 39), "#2d1f24")
                    p.line((x + 40, y - 78, x + 40, y - 60, x + 53, y - 54), "#ffe4b2", 3)
    p.polygon([(0, 829), (1690, 739), (1690, 1280), (0, 1280)], "#102237")
    for j in range(1700):
        x = rng.randrange(1680)
        y = rng.randrange(824, 1034)
        p.line((x, y, x + 11, y), rng.choice(["#705348", "#32547a", "#1f3853"]))
    return texture(im)


@memo(None)
def room(b):
    m = Model()
    m.panel((0, 3, -11), 30, 22, city(b), m=5.28)
    for x in [-5.4, -2.35, 0.96, 4.52]:
        m.box((x, 3, -3.5), (0.1, 10, 0.21), "0c111d")
        m.box((x + 0.061, 3, -3.45), (0.018, 10, 0.12), "93716c")
    m.box((0, 1.31, -3.5), (19, 0.071, 0.15), "1a1e2d")
    m.box((0, 0.84, 1.82), (10, 0.31, 2.35), "422c2a" if b else "293344", 0.056, 3)
    m.box((0, 0.762, 2.993), (10, 0.015, 0.006), "ffcb66", m=5.4)
    m.box((-1.4, 1.036, 1.48), (0.82, 0.09, 0.55), "151621", 0.04)
    for x in [-1.6, 1.93]:
        m.cyl(x, 1.06, 2.19, 0.295, 0.12, "28242c", 1)
        m.cyl(x, 1.72, 2.19, 0.022, 1.23, "b68d5d", 1)
        m.tube([x, 2.16, 2.19], [x, 2.69, 2.19], 0.54, "0a1220", end=0.32)
        m.cyl(x, 2.16, 2.19, 0.525, 0.023, "ffcb6b", 6.9)
    return m


@memo(None)
def chair():
    m = Model()
    for x in [-0.67, 0.67]:
        m.box((x, 1.19, 0.07), (0.13, 0.41, 1.21), "211d26", 0.06)
        m.box((x, 1.44, 0.07), (0.14, 0.08, 1.18), "a77f48", 0.035, 1)
    m.box((0, 1.77, -0.37), (1.32, 2.11, 0.292), "171c26", 0.127, R=rx(-0.09))
    for j in range(6):
        m.box((0, 1.22 + j * 0.248, -0.17 - j * 0.024), (1.18, 0.246, 0.235), "293142", 0.086)
    m.box((0, 0.89, 0), (1.32, 0.27, 1.21), "202332", 0.121)
    return m


def bank(i):
    if i < 455:
        u = E(i, 325, 454)
        k = E(i, 325, 341) * 5 + E(i, 351, 370) * 10 + E(i, 402, 422) * 10 + 5
        y = k * 2.6 + (i - 325) * 0.025
        start = E(i, 325, 356)
        end = E(i, 443, 456)
        begin(
            [3.56 - 6.92 * u, y - 2.49 + 2 * end, 10.06 - 4 * start - 5.73 * end],
            [0, y, 0],
            64,
            roll=0.087 - 0.16 * u,
        )
        draw(facade())
        bg(finish(6))
        rect(0, 181, 540, 554, gr(0, 181, 0, 735, "00131523", "be091022", "00131523"))
        glow(120 + 240 * u, 274, 349, "37b8ff", 0.21)
        a, b, s, t = [
            (325, 359, "29 ЛЕТ", "10   /   МОСКВА"),
            (359, 414, "ВИЦЕ-ПРЕЗИДЕНТ", "20   /   КРУПНЫЙ БАНК"),
            (414, 455, num(round(500 * ramp(i, 415, 439)) * 1000) + " €", "30   /   ДОХОД В ГОД"),
        ][int(i >= 359) + int(i >= 414)]
        r = 1 - ramp(i, a, a + 9)
        v = E(i, b - 5, b)
        fade((1 - r) * (1 - v))
        tr(
            270,
            441 - 251 * r + 288 * v + 9 * sin(i * 0.14),
            1 + 0.051 * hit(i, a + 10, 5),
            4 - 8 * u,
        )
        txt(t, 0, -66, 18, ice)
        txt(s, 0, 0, 74, gold, 472)
        ln(gold, 1, (-218, 55), (218, 55))
        pop()
        if i > 414:
            ln(
                gold,
                2,
                *[
                    (52 + j * 21, 652 - 5 * j + 14 * sin(j * 1.72))
                    for j in range(2 + round(ramp(i, 415, 442) * 19))
                ]
            )
        pop()
        return
    b = i >= 511
    obj = room(b)
    u = E(i, 455, 511)
    w = E(i, 511, 558)
    leave = E(i, 554, 589)
    throne = E(i, 584, 619)
    eye = (
        [-0.78 + 1.66 * u, 2.02, 6.43 - 1.76 * u]
        if not b
        else [
            1.32 - 1.73 * w + 1.66 * throne,
            2.29 + 0.48 * throne,
            7.18 - 1.77 * w - 1.51 * throne,
        ]
    )
    begin(eye, [0, 1.96 - 0.29 * throne, -0.36], 57, roll=0.053 * sin(i * 0.083))
    draw(obj)
    draw(chair(), [0 if b else -1.39, 0, 0], ry(-0.34 + 0.42 * leave + 0.49 * throne))
    bg(finish(11))
    if not b:
        sil(345 - 128 * u, 339 + 13 * cos(i * 0.12), 1.04 + 0.15 * u)
        rect(0, 589, 540, 380, gr(0, 589, 0, 735, "283241", "091325", "040715"))
        ln("7192a6", 1.8, (0, 589), (540, 589))
    else:
        if i < 589:
            import design as D

            D.c.save()
            D.c.clipRect(sk.Rect.MakeXYWH(0, 0, 540, 578))
            fade(1 - E(i, 579, 589))
            sil(
                283 + 381 * E(i, 566, 591),
                366 - 168 * E(i, 551, 569) + 7 * sin(i * 0.57),
                1.02,
                True,
            )
            pop()
            D.c.restore()
        rect(0, 577, 540, 400, gr(0, 577, 0, 723, "482f28", "241b1f", "07101b"))
        ln("b3815c", 1.8, (0, 578), (540, 578))
        if i >= 560:
            tr(
                399 - 48 * ramp(i, 564, 573) + 300 * (1 - ramp(i, 560, 565)),
                345 + 253 * ramp(i, 564, 573) + 104 * throne,
                0.92,
                22 + 152 * ramp(i, 564, 574),
                0.43,
            )
            rect(-61, -35, 122, 70, "96adbb", 6)
            rect(-61, -13, 122, 15, "16212b")
            pop()
            if i < 581:
                from legal import touch

                touch(
                    358
                    + 300 * (1 - ramp(i, 560, 565))
                    - 48 * ramp(i, 564, 573)
                    + 404 * E(i, 573, 581),
                    336 + 257 * ramp(i, 564, 573),
                    0.56,
                    -24,
                )
    if i < 518:
        x = 270 + (511 - i) * 143
        rect(
            x - 267,
            0,
            314,
            960,
            gr(x - 267, 0, x + 47, 0, "00112642", "a1264558", "0a1220", "00162935"),
        )
    if i >= 616:
        rect(0, 0, 540, 960, tint("144b84", 0.35 * E(i, 616, 632)))
    glow(50, 511, 382, "ffac44", 0.58 * (1 - E(i, 616, 629)))
    particles(i, n=37)
    tr(
        247 + 19 * sin(0.047 * i),
        631 + 31 * throne,
        1,
        2.3 * sin(i * 0.083),
        1 - 0.91 * hit(i, 596, 2),
    )
    rect(-161, -30, 322, 60, gr(-160, -22, 141, 34, "956541", "f5db9d", "936234"), 5)
    rect(-157, -27, 314, 54, "141928", 4)
    txt("ДИРЕКТОР" if b else "ВИЦЕ-ПРЕЗИДЕНТ", 0, 0, 23, gold, 289)
    if b:
        glow(0, 0, 243, gold, 0.52 * hit(i, 605, 10), 92)
    pop()
