"""Objects for the desk, executed in the namespace of office.py."""

@lru_cache(None)
def fontname(n):
    return b.data.fonts.load("C:/Windows/Fonts/" + n + ".ttf", check_existing=True)


def lettering(t, p, size, mt, parent=None, font="arialbd", align="LEFT", a=0):
    c = b.data.curves.new("Print", "FONT")
    c.body = t
    c.font = fontname(font)
    c.size = size
    c.align_x = align
    c.resolution_u = 4
    o = obj("Imprint", c, p, mt, parent)
    o.rotation_euler.z = a
    return o


def ring(radius, h, thick, mt, parent):
    path(
        [(radius * cos(a * pi / 24), radius * sin(a * pi / 24), h) for a in range(48)],
        thick,
        mt,
        parent,
        True,
    )


def bankers(w):
    bronze = mat("a66532", 0.27, 0.87)
    gold = mat("ffa750", 0.24, 0.75)
    enamel = mat("085039", 0.234, 0.18)
    foot = group((-0.264, 0.178, 0.747), parent=w, name="Bankers lamp")
    turn(
        (0, 0, 0.029),
        (0.102, 0.102, 0.029),
        bronze,
        [
            (-1, 0),
            (-1, 0.94),
            (-0.86, 1),
            (-0.55, 1),
            (-0.53, 0.92),
            (-0.34, 0.88),
            (-0.27, 0.78),
            (-0.06, 0.75),
            (0.1, 0.68),
            (0.42, 0.55),
            (0.8, 0.33),
            (1, 0.215),
            (1, 0),
        ],
        foot,
        80,
    )
    for i in (0.009, 0.014, 0.028, 0.034):
        ring(0.1 if i < 0.02 else 0.074, i, 0.0021, gold, foot)
    for i in range(52):
        a = i * pi / 26
        stick(
            (0.101 * cos(a), 0.101 * sin(a), 0.004),
            (0.101 * cos(a), 0.101 * sin(a), 0.014),
            0.001,
            bronze,
            foot,
            n=7,
        )
    stick((0, 0, 0.04), (0, 0, 0.422), 0.012, brass, foot)
    for h in [0.051, 0.236, 0.297, 0.372]:
        for j, k in enumerate([0.017, 0.021, 0.022, 0.021, 0.018, 0.016, 0.018, 0.019]):
            stick(
                (0, 0, h + j * 0.004),
                (0, 0, h + j * 0.004 + 0.004),
                k,
                brass if j % 2 else bronze,
                foot,
                n=40,
            )
    for i in (-1, 1):
        path(
            [
                (0, 0, 0.212),
                (0.037 * i, 0, 0.261),
                (0.156 * i, 0, 0.286),
                (0.174 * i, 0, 0.359),
                (0.174 * i, 0, 0.407),
            ],
            0.0065,
            brass,
            foot,
        )
        stick((0.12 * i, 0, 0.404), (0.184 * i, 0, 0.404), 0.015, brass, foot, n=40)
        stick((0.178 * i, 0, 0.404), (0.194 * i, 0, 0.404), 0.008, bronze, foot, n=12)
        turn((0.177 * i, 0, 0.404), (0.006, 0.019, 0.019), brass, parent=foot)
    withshade = group((0, -0.013, 0.406), (0.07, 0, 0), foot)
    turn(
        (0, 0, 0),
        (0.149, 0.091, 0.070),
        enamel,
        [
            (-1, 0),
            (-1, 0.993),
            (-0.94, 1),
            (-0.68, 1),
            (-0.23, 0.99),
            (0.05, 0.98),
            (0.48, 0.924),
            (0.78, 0.845),
            (0.94, 0.735),
            (0.98, 0.596),
            (1, 0),
        ],
        withshade,
        96,
        shape=0.205,
    )
    block((0, 0, -0.066), (0.301, 0.187, 0.016), bronze, 0.007, withshade)
    block((0, 0, -0.074), (0.29, 0.181, 0.009), light("ffcd84", 8.4), 0.004, withshade)
    for i in range(28):
        turn(
            (0.096, -0.043, -0.078 - i * 0.0068),
            (0.0023,) * 3,
            brass,
            parent=withshade,
            n=9,
        )
    stick((0.096, -0.043, -0.095), (0.096, -0.043, -0.268), 0.0008, brass, withshade)
    turn((0.096, -0.043, -0.277), (0.007, 0.007, 0.015), brass, parent=withshade)
    path(
        [
            (-0.012, 0.05, 0.01),
            (-0.155, 0.096, 0.009),
            (-0.238, 0.146, 0.008),
            (-0.24, 0.21, -0.013),
            (-0.228, 0.223, -0.48),
        ],
        0.003,
        suede,
        foot,
    )
    b.context.view_layer.update()
    lamp(
        foot.matrix_world @ Vector((0, -0.024, 0.306)),
        foot.matrix_world @ Vector((0.08, -0.13, 0)),
        "ffbd71",
        2.1,
        0.19,
    )
    lamp(
        foot.matrix_world @ Vector((-0.424, -0.27, 0.79)),
        foot.matrix_world @ Vector((0, 0, 0.36)),
        "feebc2",
        4,
        0.31,
    )


def desk_detail(w):
    bankers(w)
    inkblue = "091631"
    ruby = "87171f"
    block(
        (0.126, -0.034, 0.754),
        (0.562, 0.54, 0.014),
        mat("183536", 0.46, kind="grain"),
        0.005,
        w,
    )
    for l in (-1, 1):
        for j in range(72):
            x = -0.136 + j * 0.0074
            block(
                (x, -0.034 + l * 0.252, 0.76142),
                (0.004, 0.00082, 0.0008),
                "b29368",
                0.00026,
                w,
            )
    for x in (-0.148, 0.399):
        block((x, -0.034, 0.761), (0.001, 0.504, 0.0005), "b28c56", parent=w)
    for y in (-0.296, 0.228):
        block((0.126, y, 0.761), (0.54, 0.001, 0.0005), "b28c56", parent=w)
    folio = group((0.066, -0.093, 0.762), (0, 0, 0.043), w, "Loan folder")
    block(
        (0, 0, 0.005),
        (0.249, 0.337, 0.009),
        mat("69281d", 0.48, kind="grain"),
        0.003,
        folio,
    )
    for l in (-1, 1):
        for j in (-1, 1):
            block(
                (l * 0.113, j * 0.16, 0.0098),
                (0.022, 0.016, 0.0015),
                brass,
                0.0006,
                folio,
            )
    for j in range(11):
        block(
            (0, 0, 0.010 + 0.00043 * j),
            (0.208, 0.294, 0.000405),
            mat("f4ead6", 0.79, kind="paper"),
            0.00013,
            folio,
            (0, 0, 0.016 * sin(j * 0.81)),
        )
    page = group((0, 0, 0.01483), parent=folio)

    def rule(x, y, z=0.00003, length=0.176, h=0.00048, col=inkblue):
        block((x, y, z), (length, h, 0.00004), col, parent=page)

    lettering("МЕГАПОЛИС", (-0.069, 0.123, 0.00014), 0.009, inkblue, page)
    poly(
        [(-0.089, 0.123, 0.0001), (-0.083, 0.132, 0.0001), (-0.077, 0.123, 0.0001)],
        ruby,
        page,
        0.00002,
    )
    lettering(
        "МОСКВА   /   2012", (0.088, 0.123, 0.0001), 0.005, inkblue, page, align="RIGHT"
    )
    rule(0, 0.115)
    lettering(
        "КРЕДИТНЫЙ ДОГОВОР",
        (0, 0.087, 0.0001),
        0.0153,
        inkblue,
        page,
        "georgiab",
        "CENTER",
    )
    lettering(
        "№  122 / К    •    ЗАГОРОДНАЯ НЕДВИЖИМОСТЬ",
        (0, 0.074, 0.0001),
        0.0048,
        inkblue,
        page,
        align="CENTER",
    )
    lettering("КП «Рай миллионеров»", (-0.087, 0.049, 0.0001), 0.009, inkblue, page)
    lettering("СУММА КРЕДИТА", (-0.087, 0.03, 0.0001), 0.0048, inkblue, page)
    lettering("24 000 000 €", (-0.089, 0.009, 0.0001), 0.025, ruby, page)
    rule(0, -0.003)
    for k in range(2):
        for j in range(12):
            length = U(0.066, 0.082) if j % 6 != 5 else 0.046
            rule(
                -0.087 + length / 2 + 0.092 * k,
                -0.015 - 0.0043 * j,
                length=length,
                h=0.00056,
                col="776c62",
            )
    rule(0, -0.097)
    lettering("М. АНДРЕЕВ", (-0.087, -0.092, 0.0001), 0.0058, inkblue, page)
    lettering(
        "Подпись уполномоченного лица",
        (-0.087, -0.113, 0.0001),
        0.0047,
        inkblue,
        page,
        "arial",
    )
    mark = group((0.049, -0.093, 0.0002), (0, 0, -0.184), page)
    for rad in (0.021, 0.0198, 0.013):
        ring(rad, 0, 0.00034, "334d92", mark)
    lettering("ОДОБРЕНО", (0, -0.0017, 0.00009), 0.0046, "334d92", mark, align="CENTER")
    for j in range(52):
        a = j * 2 * pi / 52
        block(
            (0.01652 * cos(a), 0.01652 * sin(a), 0.000015),
            (0.0023, 0.00044, 0.00004),
            "334d92",
            parent=mark,
            rot=(0, 0, a),
        )
    path(
        [
            (-0.034, -0.094, 0.00014),
            (-0.019, -0.084, 0.00014),
            (-0.026, -0.096, 0.00014),
            (-0.014, -0.089, 0.00014),
            (-0.017, -0.094, 0.00014),
            (0.012, -0.086, 0.00014),
            (-0.023, -0.1, 0.00014),
            (0.028, -0.089, 0.00014),
        ],
        0.00052,
        "172760",
        page,
    )
    # Fountain pen with clip, section, breather hole, cap rings
    pen = group((0.249, -0.124, 0.771), (0, -0.014, -0.325), w, "Nib")

    def part(y, u, rad, c):
        stick((0, y, 0), (0, u, 0), rad, c, pen, n=28)

    part(-0.069, 0.089, 0.009, ink)
    part(-0.071, -0.046, 0.007, brass)
    part(0.022, 0.094, 0.0104, mat("0e162a", 0.19, 0.25))
    for j in [0.022, 0.026, 0.084, 0.093]:
        part(j, j + 0.002, 0.0108, brass)
    path([(0, 0.087, 0.009), (0, 0.08, 0.012), (0, 0.037, 0.011)], 0.00169, brass, pen)
    part(-0.08, -0.067, 0.005, ink)
    poly(
        [
            (0, -0.101, 0.001),
            (-0.0058, -0.086, 0.003),
            (-0.004, -0.078, 0.003),
            (0.004, -0.078, 0.003),
            (0.0058, -0.086, 0.003),
        ],
        brass,
        pen,
        0.0006,
    )
    stick((0, -0.09, 0.003), (0, -0.099, 0.001), 0.00024, ink, pen)
    turn((0, -0.087, 0.003), (0.0009,) * 3, ink, parent=pen)
    # Turned rubber stamp, brass threaded collar, inkpad and detached lid
    holder = group((0.215, 0.043, 0.761), parent=w, name="Stamp")
    stampwood = mat("75331e", 0.27, kind="wall")
    for z1, z2, rad, c in [
        (0, 0.006, 0.040, ink),
        (0.006, 0.012, 0.042, brass),
        (0.012, 0.024, 0.041, stampwood),
        (0.024, 0.027, 0.039, brass),
        (0.026, 0.039, 0.025, brass),
    ]:
        stick((0, 0, z1), (0, 0, z2), rad, c, holder, n=56)
    turn(
        (0, 0, 0.084),
        (0.035, 0.035, 0.057),
        stampwood,
        [
            (-1, 0),
            (-1, 0.61),
            (-0.84, 0.58),
            (-0.69, 0.485),
            (-0.4, 0.443),
            (-0.1, 0.56),
            (0.11, 0.76),
            (0.39, 0.964),
            (0.6, 1),
            (0.81, 0.88),
            (0.954, 0.6),
            (1, 0),
        ],
        holder,
        64,
    )
    ring(0.018, 0.049, 0.0021, brass, holder)
    ring(0.020, 0.042, 0.0011, brass, holder)
    block((0.105, 0.155, 0.776), (0.155, 0.107, 0.026), steel, 0.009, w)
    block((0.105, 0.155, 0.789), (0.144, 0.097, 0.003), brass, 0.001, w)
    block((0.105, 0.155, 0.791), (0.14, 0.093, 0.003), "39314a", 0.001, w)
    withlid = group((0.105, 0.214, 0.787), (1.32, 0, 0), w)
    block((0, 0.052, 0), (0.155, 0.108, 0.009), steel, 0.004, withlid)
    block((0, 0.052, 0.005), (0.136, 0.088, 0.003), suede, 0.001, withlid)
    for j in [-1, 1]:
        stick((j * 0.042, 0, 0), (j * 0.066, 0, 0), 0.005, brass, withlid)
    for j in range(4):
        item = group((-0.31, -0.131, 0.765 + j * 0.039), (0, 0, 0.019 + 0.075 * j), w)
        block(
            (0, 0, 0),
            (0.191, 0.237, 0.034),
            [suede, navy, ink, "204730"][j],
            0.004,
            item,
        )
        block((0.003, -0.003, 0), (0.189, 0.229, 0.027), "dac8a3", 0.001, item)
        for k in range(6):
            block(
                (0.0979, 0, -0.011 + 0.004 * k),
                (0.0004, 0.223, 0.0005),
                "a79075",
                parent=item,
            )
        lettering(
            "МЕГАПОЛИС", (0, 0.039, 0.0173), 0.015, brass, item, "georgiab", "CENTER"
        )


def clockface(bcase):
    p = group((0.362, -0.046, 1.746), (pi / 2, 0, 0), bcase, "Carriage clock")
    for z, rad, material in (
        (0.0, 0.141, suede),
        (0.034, 0.144, brass),
        (0.040, 0.133, ink),
        (0.042, 0.128, "f3dcc0"),
    ):
        stick((0, 0, z - 0.046), (0, 0, z), rad, material, p, n=64)
    ring(0.121, 0.042, 0.0015, brass, p)
    for i in range(60):
        a = i * pi / 30
        block(
            (0.109 * sin(a), 0.109 * cos(a), 0.043),
            (0.004 if i % 5 == 0 else 0.0012, 0.017 if i % 5 == 0 else 0.007, 0.001),
            ink,
            parent=p,
            rot=(0, 0, -a),
        )
    for j in [3, 6, 9, 12]:
        lettering(
            str(j),
            (0.084 * sin(j * pi / 6), 0.084 * cos(j * pi / 6) - 0.009, 0.044),
            0.034,
            ink,
            p,
            "georgiab",
            "CENTER",
        )
    stick((0, 0, 0.048), (-0.082, 0.04, 0.048), 0.0032, ink, p)
    stick((0, 0, 0.054), (0.049, 0.042, 0.054), 0.0042, ink, p)
    stick((0, 0, 0.056), (0.016, -0.086, 0.056), 0.0014, "9c2413", p)
    stick((0, 0, 0.052), (0, 0, 0.063), 0.008, brass, p)
    for x in [-0.087, 0.087]:
        stick((x, -0.09, 0), (x, -0.19, 0), 0.014, brass, p)
    block((0, -0.191, 0), (0.265, 0.024, 0.094), suede, 0.012, p)
    for i in range(6):
        block(
            (0.034 + 0.079 * i, -0.028, 2.232),
            (0.07, 0.238, 0.401),
            fabric("234335" if i % 2 else "2b353d"),
            0.005,
            bcase,
        )
        block(
            (0.034 + 0.079 * i, -0.152, 2.31),
            (0.054, 0.008, 0.135),
            "c8ac73",
            0.002,
            bcase,
        )
        for k in range(4):
            block(
                (0.034 + 0.079 * i, -0.157, 2.343 - 0.013 * k),
                (0.035, 0.002, 0.003),
                "503222",
                parent=bcase,
            )
        stick(
            (0.034 + 0.079 * i, -0.148, 2.152),
            (0.034 + 0.079 * i, -0.158, 2.152),
            0.012,
            brass,
            bcase,
            n=24,
        )
