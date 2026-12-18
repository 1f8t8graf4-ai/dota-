"""Shared executive desk and printed props. A sheet is four by 5.6 units."""

from hall import *

flat = rx(-pi / 2)
navy = "#10273a"
wine = "#992e24"
cream = "#f8efd9"


def page(title, sub="", head="МЕГАПОЛИС    /    ЧАСТНЫЙ БАНК", bg=cream):
    im = Image.new("RGB", (1000, 1400), bg)
    d = ImageDraw.Draw(im)
    d.rectangle((33, 33, 967, 1367), outline="#be9a65", width=3)
    d.polygon([(76, 120), (109, 62), (142, 120)], wine)
    label(d, (161, 97), head, 22, navy, "lm")
    label(d, (919, 97), "2012", 24, navy, "rm")
    d.line((78, 154, 922, 154), "#b78d5a", 3)
    label(d, (500, 266), title, 53, navy)
    label(d, (500, 353), sub, 36, wine)
    return im, d


def lines(d, y, rows, h=70, size=27):
    for a, b in rows:
        label(d, (85, y), a, size, navy, "lm")
        label(d, (915, y), b, size, navy, "rm")
        d.line((85, y + int(0.55 * h), 915, y + int(0.55 * h)), "#bba679", 2)
        y += h


def signature(d, y=1150):
    d.line((106, y + 16, 562, y + 16), "#857064", 3)
    label(d, (325, y + 48), "ПОДПИСЬ", 19, navy)
    d.line(
        [
            (126 + x, y + b)
            for x, b in [
                (0, 2),
                (74, -88),
                (31, -6),
                (129, -93),
                (68, -9),
                (163, -39),
                (115, 1),
                (182, -33),
                (201, -14),
                (228, -25),
                (250, -16),
                (321, -48),
                (272, -16),
                (406, -18),
            ]
        ],
        "#203d79",
        8,
        joint="curve",
    )


def seal(d, x, y):
    for r in [114, 106, 82]:
        d.ellipse((x - r, y - r, x + r, y + r), outline="#557684", width=3)
    label(d, (x, y - 12), "БАНК", 32, "#557684")
    label(d, (x, y + 24), "МОСКВА", 16, "#557684")


def loan(signed=True):
    im, d = page("КРЕДИТНЫЙ ДОГОВОР", "«Рай миллионеров»")
    lines(d, 449, [("Заёмщик", "Застройщик"), ("Цель кредита", "Строительство посёлка")])
    label(d, (500, 657), "СУММА КРЕДИТА", 26, navy)
    label(d, (500, 747), "24 000 000 €", 93, navy)
    lines(d, 876, [("Обеспечение", "Земельный участок"), ("Приложение  № 1", "План территории")])
    label(d, (92, 1042), "ОТ БАНКА", 24, navy, "lm")
    seal(d, 788, 1155)
    if signed:
        signature(d)
    return im


def slip(kind):
    if kind == "loan":
        return loan()
    if kind == "half":
        im, d = page("ДВА ВЗНОСА", "", "VOODOO    /    МОСКВА")
        label(d, (500, 454), "ТВОЯ ПОЛОВИНА", 34, navy)
        label(d, (500, 570), "300 000 $", 113, navy)
        d.line((119, 698, 881, 698), "#a78049", 4)
        label(d, (500, 822), "НЕ ХВАТАЕТ", 34, wine)
        label(d, (500, 955), "300 000 $", 113, wine)
        label(d, (500, 1217), "ИТОГО     /     600 000 $", 36, navy)
    elif kind == "plan":
        im, d = page("РАЙ МИЛЛИОНЕРОВ", "Генеральный план")
        d.rounded_rectangle((63, 418, 937, 1267), 45, "#c7c795")
        for k in range(3):
            d.rounded_rectangle(
                (92 + 12 * k, 450 + 12 * k, 908 - 12 * k, 1235 - 12 * k),
                150,
                outline="#fff4db",
                width=12,
            )
        for k in range(1, 6):
            d.line((100, 450 + 125 * k, 900, 450 + 125 * k), "#e9dcb6", 6)
        for k in range(1, 5):
            d.line((105 + k * 157, 477, 105 + k * 157, 1206), "#e9dcb6", 5)
        for x, y, w, h in [(438, 790, 228, 203), (595, 906, 194, 163)]:
            d.ellipse((x - w, y - h, x + w, y + h), "#50a5b2")
        label(d, (500, 1310), "МОСКОВСКАЯ ОБЛАСТЬ     •     УЧАСТОК  07", 23, navy)
    elif kind == "fee":
        im, d = page("", "", "VOODOO    /    МОСКВА")
        im.paste(art.resize((790, 519)), (105, 176))
        label(d, (500, 778), "ДОГОВОР О ПЕРЕДАЧЕ ДОЛИ", 42, navy)
        label(d, (500, 888), "ВЗНОС ПАРТНЁРА", 27, navy)
        label(d, (500, 987), "600 000 $", 113, wine)
        lines(d, 1149, [("Клуб VOODOO", "Москва"), ("Доля партнёра", "Свободна")])
    elif kind == "balance":
        im, d = page("ВЫПИСКА ПО СЧЁТУ", "Вадим     /     ••••   3820")
        lines(
            d,
            466,
            [
                ("01.03     Зачисление", "+ 120 000"),
                ("14.04     Перевод", "+ 165 000"),
                ("19.05     Начисление", "+ 15 000"),
            ],
            78,
        )
        label(d, (500, 821), "ОСТАТОК НА СЧЁТЕ", 33, navy)
        label(d, (500, 940), "300 000 $", 112, wine)
        seal(d, 760, 1193)
    elif kind == "empty":
        im, d = page("ПРОЕКТ", "«Рай миллионеров»")
        d.rectangle((77, 501, 923, 1084), outline="#b7a688", width=3)
        label(d, (500, 632), "В ПАПКЕ", 33, navy)
        label(d, (500, 809), "0 ЛИСТОВ", 117, wine)
        label(d, (500, 961), "ПРОЕКТ НЕ ЗАКАЗАН", 43, navy)
        label(d, (500, 1235), "ОПИСЬ   /   ПРИЛОЖЕНИЕ   № 2", 22, navy)
    elif kind == "quit":
        im, d = page("", "", "МЕГАПОЛИС    /    ОТДЕЛ КАДРОВ")
        label(d, (903, 250), "Директору банка «Мегаполис»", 29, navy, "rm")
        label(d, (903, 304), "от вице-президента", 29, navy, "rm")
        label(d, (500, 547), "ЗАЯВЛЕНИЕ", 83, navy)
        label(d, (500, 652), "ОБ УВОЛЬНЕНИИ", 61, wine)
        label(d, (500, 830), "Прошу уволить меня с занимаемой", 35, navy)
        label(d, (500, 891), "должности по собственному желанию.", 35, navy)
        lines(d, 1168, [("Дата  __________", "Подпись  ______________")])
    elif kind == "club":
        im = Image.new("RGB", (1000, 1400), "#0a3846")
        d = ImageDraw.Draw(im)
        for k in range(50, 960, 45):
            d.line((k, 60, k, 1340), "#174c54", 1)
            d.line((42, k + 240, 958, k + 240), "#174c54", 2)
        d.rectangle((30, 30, 970, 1370), outline="#e5c494", width=3)
        label(d, (500, 180), "VOODOO", 130, "#ffdea4")
        label(d, (500, 312), "НОЧНОЙ КЛУБ    /    МОСКВА", 32, cream)
        for r in [192, 208, 355, 393]:
            d.ellipse((500 - r, 790 - r, 500 + r, 790 + r), outline="#dcb57d", width=5)
        for k in range(24):
            x = 500 + 282 * cos(k * pi / 12)
            y = 790 + 282 * sin(k * pi / 12)
            d.rounded_rectangle((x - 24, y - 26, x + 24, y + 26), 9, outline="#f4ddba", width=4)
        label(d, (500, 790), "ТАНЦПОЛ", 43, cream)
        label(d, (500, 1288), "АРХИТЕКТУРНЫЙ ПЛАН     •    01", 25, cream)
    elif kind == "risk":
        im = Image.new("RGB", (1000, 460), "#f3c477")
        d = ImageDraw.Draw(im)
        d.rectangle((13, 13, 987, 447), outline="#381a15", width=14)
        label(d, (500, 93), "БЫВШИЙ ПОЛИГОН", 81, "#271b1c")
        label(d, (500, 208), "ХИМИЧЕСКОГО ОРУЖИЯ", 68, "#271b1c")
        d.rectangle((29, 291, 970, 431), wine)
        label(d, (500, 360), "СТРОИТЬ НЕЛЬЗЯ", 76, cream)
    elif kind == "phone":
        im = Image.new("RGB", (700, 1420), "#163943")
        d = ImageDraw.Draw(im)
        label(d, (350, 327), "ВАДИМ", 120, cream)
        label(d, (350, 468), "Вызов…", 52, cream)
        d.ellipse((236, 1040, 464, 1268), wine)
        d.arc((275, 1120, 425, 1260), 195, 345, cream, 29)
    elif kind == "office":
        im, d = page("ЛИЧНОЕ ДЕЛО", "Москва    /    2012")
        label(d, (500, 609), "ВИЦЕ-ПРЕЗИДЕНТ", 78, navy)
        lines(d, 787, [("Возраст", "29 лет"), ("Годовой доход", "500 000 €")], 112, 41)
        seal(d, 719, 1192)
    return im


@functools.lru_cache(None)
def sheet(kind):
    o = Model()
    o.box(
        (0, 0.042, 0),
        (4.23, 0.084, 5.87),
        {"club": "452022", "plan": "153142", "empty": "144339"}.get(kind, "6b1921"),
        0.035,
    )
    if kind == "empty":
        o.box((-4.33, 0.039, 0), (4.34, 0.075, 5.87), "184539", 0.033)
        o.box((-2.13, 0.098, 0), (0.31, 0.125, 5.72), "9d784f", 0.06, 1)
        for z in [-2.26, -1.84, -0.23, 0.23, 1.84, 2.26]:
            for k in range(12):
                a = k * pi / 12
                b = (k + 1) * pi / 12
                o.tube(
                    (-2.14 + 0.291 * cos(a), 0.095 + 0.28 * sin(a), z),
                    (-2.14 + 0.291 * cos(b), 0.095 + 0.28 * sin(b), z),
                    0.037,
                    "ccb995",
                    1,
                    N=8,
                )
        o.box((0.08, 0.129, -0.65), (3.62, 0.052, 4.35), "d8cbb1", 0.016)
        o.panel((0.08, 0.157, -0.65), 3.58, 4.32, texture(slip(kind)), flat)
        o.box((0.023, 0.211, 1.984), (4.11, 0.104, 1.794), "215345", 0.042)
        o.box((0.023, 0.263, 1.173), (4.06, 0.023, 0.023), gold, 0, 1)
        plate = Image.new("RGB", (960, 180), "#f3d9ac")
        label(ImageDraw.Draw(plate), (480, 90), "ПРИЛОЖЕНИЕ   № 2", 73, navy)
        o.box((0.06, 0.266, 1.91), (2.81, 0.046, 0.64), gold, 0.022, 1)
        o.panel((0.06, 0.292, 1.91), 2.68, 0.514, texture(plate), flat)
        return o
    o.box((0, 0.112, 0), (4.04, 0.06, 5.63), "d8cbb1", 0.014)
    o.panel((0, 0.145, 0), 4, 5.6, texture(slip(kind)), flat, 2 if kind == "loan" else 0)
    for x in [-2, 2]:
        o.box((x, 0.093, 2.875), (0.21, 0.02, 0.08), gold, 0.007, 1)
    return o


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


def phone(active=False):
    o = Model()
    o.box((0, 0.14, 0), (2.15, 0.28, 4.3), "17182c", 0.125, 1)
    o.box((0, 0.18, 0), (2.17, 0.085, 4.3), "caa871", 0.039, 1)
    im = slip("phone")
    if active:
        d = ImageDraw.Draw(im)
        d.rectangle((6, 406, 694, 545), "#163943")
        label(d, (350, 469), "На связи", 48, "#83ecb4")
    o.panel((0, 0.287, 0), 1.96, 3.66, texture(im), flat, 5.2)
    return o


table = desk()
pen = fountain()
cell = phone()
call = phone(True)
pixel = Model()
pixel.box((0, 0, 0), (0.041, 0.02, 1), "69d5b6", 0.008, 5.14)


def estate():
    village = Model()
    waste = Model()
    sign = Model()
    for j, (x, z) in enumerate(
        [
            (0, -0.565),
            (-1.04, -0.48),
            (1.0, -0.43),
            (-1.32, 0.42),
            (1.29, 0.19),
            (-1.16, 1.35),
            (-0.42, 1.66),
            (0.86, 1.86),
        ]
    ):
        h = 0.463 if j == 0 else 0.252
        w = 0.85 if j == 0 else 0.595
        roof = "cc5329" if j in (0, 3, 7) else "495568"
        village.box((x, h / 2, z), (w, h, 0.348), "ecc692", 0.009)
        for floor in range(1 + (j == 0)):
            for k in range(-2, 3):
                village.box(
                    (x + w * 0.183 * k, 0.117 + floor * 0.209, z + 0.176),
                    (w * 0.151, 0.156, 0.014),
                    "315061",
                    0.003,
                    1,
                )
            village.box(
                (x, 0.212 + floor * 0.209, z + 0.074), (w + 0.064, 0.03, 0.53), "fff3d4", 0.006
            )
        for s in [-1, 1]:
            village.box(
                (x, h + 0.044, z + 0.117 * s),
                (w + 0.083, 0.033, 0.295),
                roof,
                0.005,
                0,
                rx(0.43 * s),
            )
        village.box((x + w * 0.31, h + 0.107, z), (0.066, 0.159, 0.059), "ffefcd")
        for s in [-1, 1]:
            xx = x + (w * 0.5 + 0.118) * s
            for k in range(2):
                village.tube((xx, 0.01, z + k * 0.16), (xx, 0.26, z + k * 0.16), 0.017, oak, N=7)
                village.ball(
                    (xx, 0.23, z + k * 0.16), (0.086, 0.192, 0.086), ["246051", "799043"][k], N=10
                )
        # Contaminated plots occupy the exact same lots as the villas.
        waste.cyl(x, 0.012, z, 0.31, 0.02, "6a5a36")
        for k in range(3):
            xx = x - 0.174 + 0.163 * k
            zz = z + 0.067 * cos(k * 4)
            waste.cyl(xx, 0.128, zz, 0.083, 0.244, "99432a", N=14)
            for y in [0.023, 0.132, 0.231]:
                waste.cyl(
                    xx,
                    y,
                    zz,
                    0.087,
                    0.019 if y != 0.132 else 0.072,
                    "403533" if y != 0.132 else "e4a834",
                    N=14,
                )
        waste.ball((x + 0.227, 0.013, z + 0.175), (0.185, 0.013, 0.087), "989832")
    for j in range(12):
        village.box((-0.145, 0.024, -0.216 + j * 0.04), (0.13, 0.027, 0.037), "bd7a3d")
    for k in [-1, 1]:
        village.tube((k * 0.72, 0.019, -0.895), (k * 0.72, 0.019, -0.344), 0.009, "cf4216")
        waste.box((k * 1.41, 0.295, 0.06), (0.044, 0.593, 0.044), "584538")
        for y in [0.315, 0.414, 0.516]:
            waste.tube((-1.4, y, 0.06), (1.4, y, 0.06), 0.007, "332d2c", N=7)
    for k in range(72):
        a, b = k * pi / 36, (k + 1) * pi / 36
        village.tube(
            (0.738 * cos(a), 0.017, -0.5 + 0.502 * sin(a)),
            (0.738 * cos(b), 0.017, -0.5 + 0.502 * sin(b)),
            0.014,
            "cf4d29",
            N=7,
        )
    village.cyl(0.46, 0.382, -0.42, 0.012, 0.755, "95321a", 1)
    badge = Image.new("RGB", (480, 480), "#aa301a")
    bd = ImageDraw.Draw(badge)
    label(bd, (240, 240), "07", 292, cream)
    village.panel((0.46, 0.74, -0.41), 0.284, 0.284, texture(badge))
    for k in [-1, 1]:
        sign.box((0.63 * k, 0.395, 0.06), (0.046, 0.794, 0.046), "4a3828")
    sign.box((0, 0.74, 0.06), (1.971, 0.958, 0.068), "612d16", 0.029)
    sign.panel((0, 0.74, 0.099), 1.919, 0.904, texture(slip("risk")))
    burnt = slip("plan")
    a = np.asarray(burnt).copy()
    v = a[418:1268, 63:937].astype(float)
    v = v * np.array([0.708, 0.59, 0.48])
    a[418:1268, 63:937] = v.clip(0, 255)
    dirty = Model()
    dirty.panel((0, 0.149, 0), 4, 5.6, texture(Image.fromarray(a)), flat)
    return village, waste, sign, dirty


vill, dump, warning, dirt = estate()
for name in ["loan", "plan", "empty", "quit", "fee", "club", "balance", "half"]:
    sheet(name)


def put(kind, x, z, a=0, y=0):
    draw(sheet(kind), (x, y, z), ry(a))


def shore(i):
    first = i < 900
    t = ease(i, 749, 824) if first else 1 - ease(i, 1487, 1544) * 0.68
    fall = ease(i, 1537, 1567)
    u = 0 if first else ease(i, 1545, 1629)
    ang = -0.12 + 0.19 * t
    eye = mix([-0.39, 7.56, 4.76], [0.55, 1.57, 2.4], t)
    target = mix([0, 0.1, 0.02], [0, 0.27, -0.28], t)
    eye = mix(eye, [-0.49, 2.64, 4.14], u)
    target = mix(target, [0, 0.3, 0.04], u)
    begin(eye, target, 49, roll=0.03 * (1 - t))
    draw(table)
    put("loan", -4.68, 0.37, -0.048)
    put("plan", 0, 0, ang)
    grow = ease(i, 756, 795) if first else 1 - fall

    def pop(obj, k):
        if k > 0.012:
            draw(obj, [0, 0.153, 0], ry(ang) @ np.diag([1, k, 1]))

    pop(vill, grow)
    if fall > 0.01:
        draw(dirt, [0, 0.0001, 0], ry(ang))
        pop(dump, fall)
        pop(warning, ease(i, 1550, 1583))
    draw(pen, (-3.64, 0.15, 3.23), ry(0.06))
    return finish(10)


def props(i):
    if 757 <= i < 825 or 1487 <= i < 1635:
        return shore(i)
    if i < 757:
        t = ease(i, 651, 708)
        u = ease(i, 724, 770)
        eye = mix([2.62, 9.12, 7.54], [0.74, 7.72, 4.33], t)
        look = mix([1.54, 0.12, -0.05], [0.06, 0, 0.49], t)
        begin(eye, look, 51, roll=0.062 - 0.092 * t)
        draw(table)
        put("loan", 0, 0, 0)
        put("plan", 4.72, -0.03, 0.057)
        ink_progress = ease(i, 705, 746)
        main["signedUntil"].value = ink_progress
        x = -1.52 + 1.72 * ink_progress + 6.2 * (1 - ease(i, 676, 705)) + 2.95 * ease(i, 748, 760)
        lift = 0.44 * (1 - ease(i, 678, 704)) + 0.53 * ease(i, 749, 759)
        z = np.interp(
            ink_progress,
            [0, 0.15, 0.31, 0.43, 0.58, 0.68, 0.82, 1],
            [1.8, 1.48, 1.75, 1.644, 1.71, 1.66, 1.73, 1.73],
        )
        draw(
            pen,
            (x, 0.147 + lift, z + 0.42 * (1 - ease(i, 670, 701))),
            ry(0.19) @ rz(0.45) @ np.diag([1.37, 1, 1]),
        )
    elif i < 951:
        t = ease(i, 897, 952)
        begin(
            [1.89 - 1.72 * t, 9.71 - 2.27 * t, 6.6 - 5.8 * t],
            [0, 0.01, 0],
            49,
            roll=-0.104 + 0.104 * t,
        )
        draw(table)
        put("club", 0, 0, 0.09 * (1 - t))
        put("fee", -4.72, 0.4, -0.08)
        draw(pen, (2.86, 0.15, 1.46), ry(1.34))
    elif i < 1351:
        # Project the framed print onto the exact rectangle printed on the deed.
        t = ease(i, 1116, 1153)
        u = ease(i, 1248, 1308)
        drift = ease(i, 1153, 1251)
        x = 0.112 * sin(pi * t) + 3.32 * u - 0.19 * ease(i, 1311, 1351) - 0.37 * drift * (1 - u)
        eye = [
            x + 0.17 * t * t - 0.81 * drift,
            2.115 + 7.86 * t - 2.69 * u - 1.11 * ease(i, 1152, 1219) + 1.08 * ease(i, 1222, 1261),
            -1.035 + 4.49 * t - 1.38 * u,
        ]
        look = [x, 0.304, -1.058 + 1.31 * t + 0.28 * u]
        begin(eye, look, 51, roll=-0.045 * t + 0.118 * u)
        draw(table)
        put("club", -3.114, -0.71, -0.213)
        put("fee", 0, 0, 0, 0.159)
        if i >= 1214:
            g = ease(i, 1214, 1239)
            put(
                "half",
                -0.46 - 6.2 * (1 - g),
                0.12,
                -0.07 - 0.14 * (1 - g),
                0.326 + 0.24 * (1 - g),
            )
        draw(cell if i < 1310 else call, (3.47, 0.007, 0.59), ry(0.109))
        if i >= 1310:
            for j in range(-9, 10):
                length = 0.036 + (0.3 + 0.23 * sin(i * 0.65 + j * 0.9)) * (
                    0.36 + 0.64 * abs(cos(j))
                ) * (1 - ease(i, 1338, 1348))
                draw(
                    pixel,
                    np.array([3.47, 0.304, 0.59]) + ry(0.109) @ np.array([j * 0.073, 0, 0.2]),
                    ry(0.109) @ np.diag([1, 1, length]),
                )
        draw(pen, (-2.83, 0.148, 3.39), ry(-0.035))
    elif i < 1487:
        u = ease(i, 1351, 1487)
        begin([1.35 - 1.94 * u, 9.27 - 2.13 * u, 4.6 - 0.61 * u], [0, 0.15, 0.61], 51, roll=0.051)
        draw(table)
        put("balance", 0, 0, -0.027)
        draw(cell, (-3.72, 0, -0.5), ry(0.18))
        draw(pen, (2.77, 0.16, 2.17), ry(1.44))
    else:
        t = ease(i, 1703, 1728)
        u = ease(i, 1755, 1778)
        x = 4.61 * t
        begin(
            [x + 0.665, 9.61 - 1.47 * t + 1.92 * u, 5.08 - 0.41 * t + 1.36 * u],
            [x, 0.15, 0.24 + 1.06 * t - 1.44 * u],
            50,
            roll=0.026 - 0.097 * t + 0.121 * u,
        )
        draw(table, (2.31, 0, 0))
        put(
            "empty",
            -0.23 * (1 - ease(i, 1635, 1700)),
            0.38 * (1 - ease(i, 1635, 1700)),
            -0.079 + 0.074 * ease(i, 1635, 1700),
        )
        put("loan", 4.62, 0.02, 0.025)
        if i >= 1755:
            put(
                "quit",
                4.53 + 1.47 * (1 - u),
                -9.71 * (1 - u),
                -0.103 + 0.142 * u,
                0.16 + 0.51 * (1 - u),
            )
        draw(pen, (2.66, 0.15, 3.39), ry(-0.105))
    return finish(13)
