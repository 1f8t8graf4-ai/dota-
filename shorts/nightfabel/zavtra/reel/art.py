from stage import *
import skia as s


def C(c):
    return int(("ff" + c) if len(c) == 6 else c, 16)


def init(w=800, h=1000, bg="00000000", z=1):
    global surf, g
    surf = s.Surface(int(w * z), int(h * z))
    g = surf.getCanvas()
    g.clear(C(bg))
    g.scale(z, z)


def tex():
    a = surf.makeImageSnapshot().toarray(
        colorType=s.ColorType.kRGBA_8888_ColorType,
        alphaType=s.AlphaType.kUnpremul_AlphaType,
    )
    t = ctx.texture((a.shape[1], a.shape[0]), 4, a.tobytes())
    t.build_mipmaps()
    t.repeat_x = t.repeat_y = False
    return t


def paint(c, w=0):
    p = s.Paint(AntiAlias=True, Color=C(c))
    if w:
        p.setStyle(s.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap(s.Paint.kRound_Cap)
        p.setStrokeJoin(s.Paint.kRound_Join)
    return p


def R(x, y, w, h, c, r=0, b=0):
    g.drawRoundRect(s.Rect.MakeXYWH(x, y, w, h), r, r, paint(c, b))


def E(x, y, w, h, c, b=0):
    g.drawOval(s.Rect.MakeXYWH(x - w, y - h, 2 * w, 2 * h), paint(c, b))


def P(c, *pts, b=0):
    p = s.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        {2: p.lineTo, 4: p.quadTo, 6: p.cubicTo}[len(q)](*q)
    if not b:
        p.close()
    g.drawPath(p, paint(c, b))


@memo(None)
def font(name, size):
    return s.Font(s.Typeface.MakeFromFile("C:/Windows/Fonts/" + name + ".ttf"), size)


def T(t, x, y, size, c="182f49", align=0, name="arialbd", w=0):
    f = font(name, size)
    g.drawString(t, x - align * f.measureText(t), y, f, paint(c, w))


def center(t, y, size, c="182f49", x=400):
    T(t, x, y, size, c, 0.5)


@memo(None)
def face(k, blink, talk, mood):
    init(240, 290, z=3)
    v = k == "v"
    m = k == "m"
    boss = k == "b"
    hair = {"v": "ae6f32", "b": "a6a8ad", "x": "33222a", "m": "a45d43"}[k]
    skin = "f1b18a" if not m else "e6a079"
    shade = "bd725a"
    dark = "452b30"
    for x in (43, 197):
        E(x, 158, 13, 26, shade)
        E(x, 155, 11, 23, skin)
        E(x, 157, 6, 14, "ce896d")
    h = 266 + talk * 3
    P(
        skin,
        (42, 139),
        (37, 42, 73, 30, 122, 30),
        (196, 31, 204, 81, 197, 158),
        (195, 207, 181, 222, 159, h - 10),
        (149, h + 3, 100, h + 2, 83, h - 9),
        (53, 230, 41, 216, 42, 139),
    )
    P(
        "c37c64",
        (167, 61),
        (195, 89),
        (197, 151),
        (188, 208),
        (160, h - 13),
        (139, h - 2),
        (158, h - 26),
        (179, 196),
        (166, 171),
        (181, 164),
        (181, 120),
    )
    P("ffcea1", (53, 123), (71, 91), (135, 75), (143, 99), (79, 119))
    P("ffc89d", (53, 165), (67, 178), (92, 175), (69, 200))
    if not m:
        P(
            hair,
            (42, 151),
            (29, 100, 26, 65, 58, 39),
            (85, 6, 146, 7, 167, 28),
            (207, 29, 220, 86, 196, 151),
            (186, 129),
            (184, 102),
            (158, 74),
            (98, 108, 76, 88, 53, 128),
            (51, 159),
        )
        P(
            "520b0b16",
            (156, 70),
            (171, 44),
            (184, 41, 204, 67, 199, 136),
            (190, 122),
            (181, 99),
        )
        for i in range(6):
            P(
                "63ffedc8",
                (38, 100 - i * 6),
                (56, 66 - i * 9, 108, 80 - i * 10, 158, 45 - i * 3),
                b=2.6 if i % 2 else 4,
            )
        P(
            "58ffdeb3",
            (43, 111),
            (66, 88, 137, 88, 157, 55),
            (138, 83, 101, 87, 68, 105),
        )
    else:
        P("ffce9d", (50, 113), (63, 46, 89, 43, 142, 40), (89, 58, 82, 73, 70, 114))
    for j in (-1, 1):
        g.save()
        g.translate(120 + j * 34, 150)
        g.scale(j, 1)
        P("995c4b", (-22, -5), (-15, -18), (16, -20), (26, 0), (7, -7))
        y = 9 * mood
        P(
            hair if not m else dark,
            (-24, -17 + y),
            (-23, -24 + y),
            (11, -27 - y * 0.4),
            (26, -18),
            (12, -20),
            (-20, -14 + y),
        )
        if not blink:
            P("ffefda", (-19, 2), (-6, -11, 11, -8, 20, -1), (10, 9, -9, 9, -19, 2))
            E(-1, 0, 6.6, 6.7, "4b6677" if v else dark)
            E(-1, 0, 4.6, 5, "202034")
            E(-3, -2, 1.8, 1.8, "ffffff")
        P("422c30", (-20, 2), (0, (-13 if not blink else 5), 21, -1), b=2.6)
        P("ad7158", (-12, 10), (6, 15, 14, 9), b=1.3)
        g.restore()
    P("c7846b", (116, 150), (109, 182), (101, 189), (119, 194), (134, 187), (122, 184))
    P("ffcfaa", (116, 163), (110, 184), (124, 184))
    P("673834", (106, 189), (113, 189), (110, 186))
    P("673834", (127, 189), (135, 188), (131, 186))
    if talk:
        E(120, 217, 23, 5 + talk * 4, "662b31")
        P("fff6e3", (100, 213), (141, 212), (134, 217), (105, 218))
    else:
        P(
            "6b3230",
            (94, 218 - 4 * (not mood)),
            (117, 211 + mood * 2, 142, 217 - 5 * (not mood)),
            b=3,
        )
    P("bf795d", (107, 226 + talk * 3), (129, 225 + talk * 3), (121, 231 + talk * 3))
    return tex()


@memo(None)
def paper(k):
    navy = "193550"
    mut = "657689"
    red = "b03332"
    if k == "call":
        init(640, 960, "1b3148")
        for y in range(960):
            R(
                0,
                y,
                640,
                1,
                "{:02x}{:02x}{:02x}".format(33 - y // 50, 68 - y // 24, 96 - y // 25),
            )
        T("•••••   МТС    3G", 19, 31, 24, "ffffff")
        T("21:04", 316, 31, 24, "ffffff", 0.5)
        R(556, 11, 55, 22, "ffffff", 2, 2)
        R(560, 15, 42, 14, "ffffff")
        R(0, 49, 640, 176, "57000b16")
        center("Вадим", 140, 67, "ffffff", 320)
        center("вызов мобильного…", 191, 31, "c6e2fc", 320)
        for i, sn in enumerate(
            ["выкл. звук", "клавиши", "динамик", "добавить", "FaceTime", "контакты"]
        ):
            x = 133 + (i % 3) * 186
            y = 364 + i // 3 * 180
            R(x - 93, y - 90, 186, 180, "669bb9c8", 6, 2)
            center(sn, y + 58, 24, "ffffff", x)
            if i == 1:
                for j in range(9):
                    E(x + (j % 3 - 1) * 21, y - 20 + (j // 3 - 1) * 21, 6, 6, "ffffff")
            if i == 0:
                R(x - 12, y - 50, 24, 44, "ffffff", 12)
                P(
                    "ffffff",
                    (x - 22, y - 24),
                    (x - 22, y + 9, x + 22, y + 9, x + 22, y - 24),
                    b=5,
                )
                R(x - 3, y, 6, 15, "ffffff")
            if i == 2:
                P(
                    "ffffff",
                    (x - 34, y - 35),
                    (x - 19, y - 35),
                    (x, y - 50),
                    (x, y + 9),
                    (x - 19, y - 6),
                    (x - 34, y - 6),
                )
                P("ffffff", (x + 14, y - 44), (x + 40, y - 19, x + 14, y + 3), b=5)
            if i == 3:
                R(x - 28, y - 24, 56, 10, "ffffff")
                R(x - 5, y - 47, 10, 56, "ffffff")
            if i == 4:
                R(x - 40, y - 42, 54, 45, "ffffff", 7)
                P(
                    "ffffff",
                    (x + 19, y - 31),
                    (x + 42, y - 45),
                    (x + 42, y + 4),
                    (x + 19, y - 10),
                )
            if i == 5:
                E(x, y - 35, 17, 17, "ffffff")
                E(x, y - 3, 32, 12, "ffffff")
        R(53, 796, 534, 110, "cb3937", 15)
        center("Завершить", 865, 45, "ffffff", 320)
        return tex()
    if k == "sun":
        init(800, 560, "193351")
        E(426, 223, 164, 164, "ff9951")
        for i in range(5):
            P(
                ["99706b", "724959", "523c52", "292f48", "192337"][i],
                (0, 140 + 58 * i),
                (220, 310 + 31 * i),
                (510, 235 + 44 * i),
                (800, 100 + 72 * i),
                (800, 560),
                (0, 560),
            )
        center("V  O  O  D  O  O", 498, 36, "ffe1a0")
        return tex()
    if k == "note":
        init(800, 330, "bdc9a8")
        for i in range(10):
            R(16 + i * 3, 13 + i * 3, 768 - i * 6, 304 - i * 6, "50664d", i, 1)
        for x in (95, 705):
            for i in range(22):
                E(x, 163, 64 - i * 1.6, 119 - i * 3, "748468", 1.2)
            center("100", 184, 51, "253a34", x)
        E(363, 161, 96, 132, "486558")
        E(359, 143, 54, 74, "a7b59b")
        E(325, 142, 25, 72, "89997c")
        P("233f35", (285, 248), (362, 178), (441, 250))
        for i in range(57):
            R(486, 71 + i * 3, 105, 1, "728161")
        return tex()
    if k == "seal":
        init(240, 240)
        E(120, 120, 112, 112, "ca384a9a", 5)
        E(120, 120, 103, 103, "ca384a9a", 2)
        E(120, 120, 69, 69, "ca384a9a", 3)
        for y, t in [(39, "МЕГАПОЛИС"), (129, "ОДОБРЕНО"), (213, "МОСКВА")]:
            center(t, y, 19, "cb344087", 120)
        return tex()
    if k == "club":
        init(800, 1000, "0e2331")
        R(23, 23, 754, 954, "bb925a", 2, 3)
        center("V  O  O  D  O  O", 145, 67, "ffcf8a")
        center("ИНВЕСТИЦИОННОЕ  СОГЛАШЕНИЕ", 224, 29, "ede1bc")
        for j, (t, u) in enumerate(
            [
                ("Взнос партнёра", "600 000 $"),
                ("Статус", "ВОЗВРАЩЁН"),
                ("До открытия", "30 ДНЕЙ"),
            ]
        ):
            y = 370 + 136 * j
            T(t, 72, y, 33, "f1dfbf")
            T(u, 738, y, 37, "fb937c" if j == 1 else "ffcd7d", 1)
            R(70, y + 31, 670, 1, "a68250")
        center("ДОЛЯ СВОБОДНА", 864, 49, "f4dec6")
        return tex()
    init(800, 1000, "fffdf6")
    P("923630", (50, 79), (76, 35), (102, 79))
    T("МЕГАПОЛИС", 120, 74, 30)
    T("МОСКВА   /   2012", 740, 70, 20, mut, 1)
    R(48, 103, 704, 3, navy)
    title = {
        "file": "ЛИЧНОЕ  ДЕЛО",
        "sign": "КРЕДИТНЫЙ ДОГОВОР",
        "bank": "ВЫПИСКА ПО СЧЁТУ",
        "out": "ЗАЯВЛЕНИЕ",
        "no": "ЗАКЛЮЧЕНИЕ",
    }[k]
    T(title, 48, 185, 45)
    if k == "file":
        for j, (t, u) in enumerate(
            [
                ("Сотрудник", "Макс Андреев"),
                ("Возраст", "29 лет"),
                ("Должность", "Глава кредитного отдела"),
                ("Годовой доход", "500 000 €"),
            ]
        ):
            y = 264 + 157 * j
            T(t.upper(), 55, y, 20, mut)
            R(50, y + 19, 698, 96, "ebf0f3")
            T(u, 78, y + 86, 58 if j == 3 else 37)
    if k == "sign":
        T("01    /    СУММА КРЕДИТА", 50, 262, 23, mut)
        T("24 000 000 €", 46, 354, 73)
        T("02    /    ОБЪЕКТ", 50, 432, 23, mut)
        T("КП «Рай миллионеров»", 50, 492, 41)
        T("Залог  /  земельный участок", 50, 546, 28)
        for j in range(13):
            for i in range(2):
                R(50 + i * 361, 596 + 10 * j, 336 - (j % 6 == 5) * 108, 3, "b3b7b9")
        T("М. АНДРЕЕВ", 51, 814, 22)
        R(214, 850, 473, 2, navy)
        T("Подпись уполномоченного лица", 213, 891, 18, mut)
    if k == "bank":
        T("ВАДИМ    /    ••••   3820", 51, 266, 31)
        for j, (a, b) in enumerate(
            [
                ("01.03     Зачисление", "+ 120 000"),
                ("14.04     Перевод", "+ 165 000"),
                ("19.05     Начисление", "+ 15 000"),
            ]
        ):
            y = 383 + j * 84
            T(a, 54, y, 29)
            T(b, 740, y, 30, navy, 1)
            R(53, y + 24, 690, 2, "bac0c7")
        T("ОСТАТОК НА СЧЁТЕ", 52, 705, 25, mut)
        T("300 000 $", 46, 825, 99, red)
    if k in ["out", "no"]:
        center("Прошу уволить меня" if k == "out" else "Архитектурный проект", 389, 46)
        center("по собственному желанию" if k == "out" else "НЕ ЗАКАЗАН", 459, 43, red)
        for j in range(8):
            R(65, 565 + 14 * j, 670 - j % 3 * 65, 4, "a3aab3")
        R(430, 800, 308, 2, navy)
        T("Подпись", 431, 847, 23)
    R(46, 937, 702, 2, "98a6a9")
    T(
        "МБ   /   04–12                                        ДЛЯ СЛУЖЕБНОГО ПОЛЬЗОВАНИЯ",
        49,
        971,
        16,
        mut,
    )
    return tex()
