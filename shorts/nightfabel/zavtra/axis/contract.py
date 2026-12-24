"""Original Motion desk and pen. The signature is a live strip on the paper."""

from design import *

flat = rx(-pi / 2)
navy = "#17273a"
wine = "#9b3024"
cream = "#ece4ce"
ink = "151526"


def desk():
    o = Model()
    o.box((0, -0.52, 0), (28, 0.84, 17), "a46649", 0.21, 3)
    o.box((0, -0.054, 0), (13, 0.109, 8.52), "25404a", 0.046)
    for k in [0, 0.084]:
        for s in [-1, 1]:
            o.box((0, 0.001, s * (4.05 - k)), (12.58 - k * 2, 0.008, 0.015), gold, 0, 1)
            o.box((s * (6.29 - k), 0.002, 0), (0.015, 0.008, 8.11 - 2 * k), gold, 0, 1)
    o.box((0, -3.6, -12), (50, 0.6, 50), "834327", 0, 3)
    o.box((0.13, 1.76, -8.9), (5.84, 7.2, 1.03), "203043", 0.47)
    for k in range(-4, 5):
        o.box((0.13 + k * 0.56, 2.0, -8.32), (0.59, 6.37, 0.35), "27374a", 0.155)
    for s in [-1, 1]:
        o.box((s * 2.85, 1.1, -7.54), (0.53, 0.71, 2.52), "193246", 0.223)
        o.box((s * 2.85, 0.61, -7.49), (0.41, 0.19, 2.27), gold, 0.08, 1)
        o.cyl(s * 2.85, -0.44, -6.77, 0.124, 1.98, gold, 1)
    o.box((0.13, 4.35, -8.04), (4.94, 1.22, 0.55), "203546", 0.266)
    o.box((0.13, 3.54, -8.06), (4.77, 0.034, 0.084), gold, 0.014, 1)
    for x in [-6, 6]:
        o.cyl(x, 0.012, -3.16, 1.23, 0.057, "e9dfcd", 0, 56)
        o.cyl(x, 0.051, -3.16, 1.16, 0.031, gold, 1, 56)
        o.cyl(x, 0.087, -3.16, 1.13, 0.052, "ede6d9", 0, 56)
        o.tube((x, 0.09, -3.16), (x, 1.13, -3.16), 0.49, "fff2de", 0, 0.76, 56)
        o.cyl(x, 1.155, -3.16, 0.761, 0.061, gold, 1, 56)
        o.cyl(x, 1.19, -3.16, 0.72, 0.036, "fcebd4", 0, 56)
        o.cyl(x, 1.212, -3.16, 0.64, 0.016, "41251c", 0, 56)
        for j in range(20):
            a = j * pi / 20
            b = (j + 1) * pi / 20
            o.tube(
                (x + 0.61 + 0.47 * sin(a), 0.68 + 0.34 * cos(a), -3.16),
                (x + 0.61 + 0.47 * sin(b), 0.68 + 0.34 * cos(b), -3.16),
                0.082,
                "fff3db",
                0,
                N=8,
            )
    return o


def fountain():
    o = Model()
    for a, b, r, s, c in [
        (0, 0.33, 0.001, 0.108, gold),
        (0.33, 0.51, 0.108, 0.107, ink),
        (0.51, 0.55, 0.109, 0.11, gold),
        (0.55, 2.7, 0.106, 0.133, "111823"),
        (2.7, 2.8, 0.145, 0.145, gold),
        (2.8, 3.98, 0.146, 0.14, "101725"),
        (3.98, 4.06, 0.14, 0.118, gold),
    ]:
        o.tube((a, 0, 0), (b, 0, 0), r, c, 1, s)
    o.tube((2.94, 0.165, 0), (4, 0.155, 0), 0.029, gold, 1)
    return o


def flourish():
    points = [
        (38, 358),
        (46, 348),
        (57, 359),
        (83, 333),
        (64, 368),
        (107, 319),
        (79, 361),
        (119, 340),
        (127, 351),
        (106, 360),
        (143, 353),
        (154, 342),
        (139, 370),
        (135, 379),
        (131, 374),
        (152, 355),
        (166, 347),
        (174, 353),
        (195, 341),
        (204, 343),
        (184, 356),
        (131, 361),
        (73, 360),
        (146, 354),
        (231, 341),
    ]
    from scipy.interpolate import CubicSpline

    arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]
    return [tuple(x) for x in CubicSpline(arc, points)(np.linspace(0, arc[-1], 211))]


sigs = flourish()


def document(appendix, stamped):
    im = Image.new("RGB", (1000, 1400), cream)
    d = ImageDraw.Draw(im)

    def write(u, v, t, s=25, k=navy, anchor="lm"):
        label(d, (u, v), t, s, k, anchor)

    def rule(y, w=2):
        d.line((71, y, 928, y), "#ad9876", w)

    for k in range(3):
        x = 72 + 21 * k
        d.polygon([(x, 126), (x + 18, 126), (x + 18, 86 - 13 * k), (x, 93 - 13 * k)], wine)
    write(153, 89, "МЕГАПОЛИС", 28)
    write(153, 121, "КОРПОРАТИВНЫЙ БАНК", 15)
    write(930, 91, "МОСКВА    /    17.04.2012", 19, navy, "rm")
    write(930, 119, "КРЕДИТНОЕ ДЕЛО   № 0417-07", 17, wine, "rm")
    rule(158, 4)
    if appendix:
        write(72, 218, "ПРИЛОЖЕНИЕ № 2", 32, wine)
        write(72, 301, "АРХИТЕКТУРНЫЙ ПРОЕКТ", 52)
        write(72, 380, "Заказчик     /     ООО «Рай миллионеров»", 25)
        rule(435)
        for x in range(87, 921, 32):
            for y in [520, 1172]:
                d.line((x, y, x + 18, y), "#a18c75", 3)
        for y in range(520, 1155, 32):
            for x in [87, 918]:
                d.line((x, y, x, y + 18), "#a18c75", 3)
        write(500, 850, "НЕ ЗАКАЗАН", 81, wine, "mm")
    else:
        write(71, 256, "КРЕДИТНЫЙ ДОГОВОР", 63)
        write(76, 335, "Финансирование строительства   /   «Рай миллионеров»", 26, wine)
        for j, (a, b) in enumerate(
            [
                ("01    Заёмщик", "ООО «Рай миллионеров»"),
                ("02    Предмет", "Коттеджный посёлок"),
                ("03    Залог", "Земельный участок № 07"),
            ]
        ):
            y = 433 + j * 78
            rule(y - 39)
            write(76, y, a, 25)
            write(921, y, b, 26, navy, "rm")
        rule(630)
        write(76, 701, "СУММА КРЕДИТА", 22, wine)
        write(76, 803, "24 000 000 €", 101)
        rule(899, 4)
        write(76, 945, "04    Документы      План территории  /  Архитектурный проект", 23)
        rule(982)
        write(76, 1024, "ОТ БАНКА     /     ВИЦЕ-ПРЕЗИДЕНТ", 19)
        d.line((79, 1208, 546, 1208), navy, 2)
        write(79, 1242, "Подпись", 18)
        write(531, 1242, "М. Андреев", 21, navy, "rm")
        if stamped:
            for r in (128, 118, 92):
                d.ellipse((773 - r, 1120 - r, 773 + r, 1120 + r), outline=wine, width=3)
            d.rectangle((631, 1089, 918, 1152), fill=cream, outline=wine, width=3)
            write(774, 1121, "ОДОБРЕНО", 40, wine, "mm")
            write(774, 1056, "БАНК", 22, wine, "mm")
            write(774, 1183, "17.04.12", 22, wine, "mm")
    rule(1290)
    write(71, 1325, "Экземпляр банка     •     Кредитный комитет", 18)
    write(929, 1325, "02   /   02" if appendix else "01   /   02", 19, navy, "rm")
    m = Model()
    m.box((0, -0.013, 0), (4, 0.024, 5.6), "f1e7d0", 0.009)
    m.panel((0, 0.003, 0), 4, 5.6, texture(im), flat)
    return m


@memo(None)
def props():
    d = desk()
    d.box((0, 0.046, 0), (4.34, 0.08, 5.95), "521c23", 0.036)
    for x in [-2.08, 2.08]:
        for z in [-2.844, 2.844]:
            d.box((x, 0.093, z), (0.16, 0.019, 0.263), "c6954f", 0.009, 1)
    stamp = Model()
    for y, r, h, c in [
        (0.051, 0.62, 0.094, "211b26"),
        (0.13, 0.592, 0.073, "c1884b"),
        (0.24, 0.47, 0.16, "452625"),
        (0.56, 0.174, 0.62, "5d2f21"),
        (0.93, 0.324, 0.11, "b77d43"),
    ]:
        stamp.cyl(0, y, 0, r, h, c, 0.6)
    stamp.ball((0, 1.08, 0), (0.341, 0.26, 0.341), "542421", 0.6)
    return (
        d,
        fountain(),
        stamp,
        document(False, False),
        document(False, True),
        document(True, False),
    )


def stroke(points, r, c):
    o = Model()
    for a, b in zip(points, points[1:]):
        if np.linalg.norm(np.subtract(a, b)) > 0.0001:
            o.tube(a, b, r, c, N=6)
    if o.mesh:
        draw(o)


def paper(i):
    late = i >= 1635
    desk0, pen, stamp0, plain, signed, app = props()
    if late:
        t = E(i, 1634, 1684)
        u = E(i, 1702, 1742)
        eye = mix([0.99, 9.43, 3.8], [-0.62, 7.99, 3.21], t)
        look = mix([0, 0.13, -0.86], [0, 0.13, 0.43], t)
        eye = mix(eye, [-0.245, 7.36, 3.22], u)
        look = mix(look, [-0.09, 0.14, 1.39], u)
        roll = 0.085 - 0.178 * t + 0.209 * u
    else:
        t = E(i, 649, 694)
        u = E(i, 691, 718)
        v = E(i, 723, 751)
        eye = mix([2.62, 10.54, 6.1], [-0.95, 8.17, 4.27], t)
        look = mix([0.04, 0.12, -0.57], [0, 0.14, 0.23], t)
        eye = mix(eye, [0.1, 6.58, 3.8], u)
        look = mix(look, [-0.12, 0.15, 1.1], u)
        eye = mix(eye, [1, 7.67, 4.6], v)
        look = mix(look, [0.18, 0.15, 0.65], v)
        roll = -0.149 + 0.21 * t + 0.061 * v
    begin(eye, look, 51, roll=roll)
    draw(desk0)
    draw(signed if i >= 744 else plain, [0, 0.124, 0])
    uu = E(i, 693, 733)
    pts = [((x - 38) * 0.0085 - 1.6, 0.137, (y - 350) * 0.0069 + 1.733) for x, y in sigs]
    n = int(uu * (len(pts) - 1))
    stroke(pts[: n + 1], 0.012, "193a72")
    if not late:
        if i < 743:
            b = 1 - E(i, 674, 693) + E(i, 733, 743)
            draw(
                pen,
                np.array(pts[n]) + [3.85 * b, 1.44 * b, -0.48 * b],
                ry(0.24 + 0.09 * sin(i * 0.27)) @ rz(0.58 + 0.12 * b),
            )
        if i >= 734:
            h = 1 - E(i, 734, 743) + E(i, 746, 761)
            draw(stamp0, (1.1 + 2.6 * h, 0.13 + h * 4.44, 1.68), rz(-0.1 * h))
    else:
        t = E(i, 1701, 1719)
        if t < 1:
            draw(app, (-5.41 * t, 0.174 + 0.11 * sin(pi * t), -0.14 * t), ry(0.06 - 0.26 * t))
        draw(pen, [2.65, 0.16, 2.13], ry(1.37))
        if i > 1719:
            a = np.linspace(-0.97, -0.97 + 6.57 * E(i, 1719, 1746), 128)
            stroke(
                [
                    (-0.814 + 1.024 * cos(t), 0.163, 1.755 + 0.343 * sin(t) - 0.038 * cos(t))
                    for t in a
                ],
                0.026,
                "dd2822",
            )
    bg(finish(6))
