"""Insert. Misha's art card, his proposal, the call. Coordinates match Vadim A2."""

from stage import *
import vadim_run as run
from types import SimpleNamespace
from functools import lru_cache


def rr(x, y, w, h, r, c):
    v.c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, v.C.paint(c))


def label(t, x, y, size, c, font=0, center=True):
    ff = skia.Font(
        skia.Typeface.MakeFromFile(
            str(
                Path(os.environ["FONTS"])
                / ["Montserrat-700.ttf", "Oswald[wght].ttf", "JetBrainsMono[wght].ttf"][
                    font
                ]
            )
        ),
        size,
    )
    v.c.drawString(
        t, x - (ff.measureText(t) * 0.5 if center else 0), y, ff, v.C.paint(c)
    )


def blur(a, r):
    return cv2.resize(
        cv2.GaussianBlur(
            cv2.resize(a, (240, 427), interpolation=cv2.INTER_AREA), (0, 0), r / 3
        ),
        (720, 1280),
    )


def top(f):
    # short push from the balcony to its table, rack focus onto the investment sheet
    u = s(f, 1055, 1156)
    q = s(f, 1118, 1198)
    t = (f - 1064) / 30
    bg = blur(img(923 + int((f - 1064) * 0.36)), 14 + 19 * u)
    v.start(cv2.convertScaleAbs(bg, alpha=0.61))
    v.tr(244 + 82 * q, 514 - 37 * u, 1.02 + 0.27 * u + 0.16 * q, -12 + 9 * u + 9 * q)
    v.c.scale(1, 0.741 + 0.201 * u)
    P(
        G(-331, 530, "301b28", "1c1624", "181525"),
        (-614, -348),
        (621, -348),
        (681, 937),
        (-597, 922),
    )
    L("b67550", 4, (-614, -348), (616, -348))
    v.glow(-209, -256, 352, "ff9439", 87)
    v.glow(212, -318, 232, "5c91d4", 55)
    for i in range(-9, 6):
        L("37644445", 0.68, (-673, i * 97), (611, i * 97))
    v.tr(13, 0, 1.02, -4)
    rr(-239, -267, 467, 572, 2, "a00b0b17")
    rr(-233, -273, 467, 571, 3, G(-261, 309, "225267", "14354b", "0e293e"))
    for i in range(-20, 21):
        if -16 < i < 16:
            L("304688a4", 0.77, (i * 15, -269), (i * 15, 291))
        if -18 < i < 20:
            L("37418aa2", 0.77, (-229, i * 15), (228, i * 15))
    for i in [0, 1]:
        P(
            "82c8e1",
            (-219 + i * 4, -257 + i * 4),
            (219 - i * 4, -257 + i * 4),
            (219 - i * 4, 283 - i * 4),
            (-219 + i * 4, 283 - i * 4),
            (-219 + i * 4, -257 + i * 4),
            w=0.7,
        )
    label("V O O D O O", -108, -217, 20, "f2d69f")
    label("МОСКВА   /   01", 120, -219, 11, "c3e2e4", 2)
    L("9bc6ce", 1, (-212, -201), (211, -201))
    for y in range(-145, 140, 51):
        for i in [-1, 1]:
            x = 173 * i
            rr(x - 18, y, 35, 34, 2, "76588d9a")
            P(
                "c1e1dc",
                (x - 16 * i, y + 1),
                (x + 18 * i, y + 1),
                (x + 18 * i, y + 34),
                (x - 16 * i, y + 34),
                w=1,
            )
    for w in [63, 70, 83, 115, 131, 135]:
        v.c.drawCircle(
            0,
            -29,
            w,
            v.C.paint("efc887" if w < 86 else "6cb6c5", 1.64 if w == 70 else 1),
        )
    for i in range(24):
        x = 94 * cos(i * pi / 12)
        y = 94 * sin(i * pi / 12) - 29
        v.c.drawCircle(x, y, 6, v.C.paint("8ad0d4", 0.9))
    label("Б А Р", 0, -24, 14, "f9d79c")
    for i in range(6):
        y = 159 + i * 19
        L("558899", 0.71, (-204, y), (204, y))
    label("СУММА ВЛОЖЕНИЙ", -191, 185, 12, "9dccd0", 2, False)
    label("600 000 $", -191, 226, 32, "ffde95", 0, False)
    label("1 : 100", 148, 228, 13, "c1d9e3", 2)
    # Misha's card moves with the paper
    v.tr(-114 - 29 * q, -115 + 148 * q, 1, -9)
    rr(-104, -57, 212, 131, 6, "9807161e")
    rr(-102, -63, 204, 121, 3, G(-63, 73, "2c2430", "121222"))
    for n in [0, 4]:
        P(
            "c99a61",
            (-96 + n, -57 + n),
            (96 - n, -57 + n),
            (96 - n, 52 - n),
            (-96 + n, 52 - n),
            (-96 + n, -57 + n),
            w=0.85,
        )
    for j in range(4):
        L("eebb76", 1.3, (-24 + j * 5, -43), (0, -26 - j * 3), (24 - j * 5, -43))
    label("VOODOO", 0, 2, 24, "ffd997")
    label("M O S C O W", 0, 15, 8, "e8e4de")
    label("М И Ш А   В У Д У", 0, 35, 8, "f9c57b")
    pop()
    # investor allocation animates in the plan itself
    a = s(f, 1086, 1121)
    if a > 0:
        v.c.drawArc(
            skia.Rect.MakeLTRB(-63, -92, 63, 34),
            -90,
            360 * a,
            False,
            v.C.paint("ffac51", 5),
        )
    if f >= 1129:
        u2 = s(f, 1129, 1161)
        v.c.drawArc(
            skia.Rect.MakeLTRB(-63, -92, 63, 34),
            -90,
            180 * u2,
            False,
            v.C.paint("6eebdf", 6),
        )
        if u2 > 0.65:
            label("50 %", 90, 110, 23, "92f8ec")
    pop()
    pop()
    a = v.C.output()
    glow(a, 61, 443 + 49 * sin(t), [30, 9, 4], 306)
    return a


def phone(f):
    u = s(f, 1173, 1214)
    tilt = s(f, 1226, 1249)
    a = top(min(f, 1184))
    # the plane of focus leaves the plan
    v.start(blur(a, 2 + 14 * u))
    v.tr(
        244 - 15 * u + 28 * tilt,
        531 + 426 * (1 - u) - 103 * tilt,
        0.86 + u * 0.36 + tilt * 0.35,
        14 - 23 * u + 8 * tilt,
    )
    P(
        [55, 169, 221, 281, ["663841", "a55e55", "643340"]],
        (-74, 114),
        (-43, 218, 14, 235, 84, 262),
        (132, 364),
        (265, 286),
        (154, 137),
        (163, 57, 148, 1, 111, -32),
        (92, -24),
        (80, 119),
    )
    P(G(235, 386, "d4cacc", "718198"), (67, 261), (186, 187), (232, 274), (126, 326))
    P(
        [97, 273, 261, 223, ["253045", "19233a", "101423"]],
        (76, 288),
        (206, 206),
        (540, 620),
        (362, 831),
    )
    L("5e6483", 2, (80, 288), (201, 208))
    for i in range(4):
        x = -85 + i * 3
        y = -84 + i * 50
        rr(x - 30, y, 71, 44, 21, G(y, y + 44, "ffc086", "cc805b", "814448"))
        L("ffcf9c", 1, (x - 24, y + 9), (x - 18, y + 3, x, y + 3))
    rr(-91, -208, 191, 376, 25, G(-203, 151, "566072", "bbc9cb", "302d43", "9da6ac"))
    rr(-89, -207, 185, 371, 25, "0a0c1a")
    rr(-83, -169, 171, 287, 3, G(-169, 129, "347089", "183a56", "0a203d"))
    rr(-17, -191, 38, 5, 2, "515463")
    v.c.drawCircle(-32, -188, 3, v.C.paint("233b54"))
    for j in range(4):
        v.R("f9eddb", -73 + j * 4, -152 - 2 * j, -71 + j * 4, -149)
    label("22:14", 1, -147, 8, "ffffff", 2)
    label("Вадим", 2, -87, 27, "ffffff")
    label("вызов" + "." * (1 + (f // 7) % 3), 1, -66, 12, "b1d6db")
    for j in range(23):
        x = -54 + j * 5
        h = 2 + sin(pi * j / 22) ** 2 * (8 + 10 * sin(j * 5 + f * 0.42))
        L("85c7de", 1.4, (x, -3 + h), (x, -3 - h))
    rr(-60, 66, 128, 34, 7, G(66, 100, "c24949", "9e2838"))
    label("Завершить", 3, 88, 13, "fff3ee")
    v.c.drawCircle(2, 142, 14, v.C.paint("576374", 1.2))
    rr(-2, 138, 8, 8, 2, "53617d")
    P("12ffffff", (-85, -169), (87, -169), (87, -138), (-85, -39))
    # thumb wraps over the right bezel, away from hang-up
    v.tr(0, 0, 1, -3 * sin(f * 0.14))
    P(
        [83, 1, 153, 42, ["e9ad85", "cc805f", "874447"]],
        (135, 148),
        (104, 124, 97, 96, 98, 63),
        (100, 35, 83, 16, 80, -7),
        (74, -27, 62, -57, 73, -68),
        (84, -79, 101, -70, 109, -50),
        (129, -8),
        (155, 13, 159, 61, 157, 94),
    )
    P(
        "f6c6a9",
        (76, -63),
        (87, -69, 95, -63, 99, -53),
        (104, -41),
        (85, -33),
        (77, -44),
    )
    L("9a5453", 1.4, (95, -9), (99, -6, 111, -11, 116, -16))
    L("b6ecfc", 2, (79, -69), (60, -61, 81, -17, 82, -3), (85, 19, 104, 28, 101, 71))
    pop()
    v.glow(35, -97, 192, "5fc9ec", 38)
    pop()
    return v.C.output()


def answer(f):
    t = (f - 1243) / 30
    u = s(f, 1231, 1370)
    lean = s(f, 1259, 1301) - 0.37 * s(f, 1324, 1356)
    a = img(446 + int(30 * u))
    a = cv2.flip(a, 1)
    a = blur(a, 4.7)
    v.start(cv2.convertScaleAbs(a, alpha=0.72))
    for i in range(4):
        x = i * 211 - 184 + u * 50
        v.R("0c162a", x, 0, x + 13, 801)
        v.R("634854", x + 13, 0, x + 15, 801)
    for i in range(14):
        y = 26 * i - 12
        P("88202032", (0, y - 6), (540, y - 45), (540, y - 33), (0, y + 6))
    P(G(713, 956, "28304a", "060b18"), (-10, 718), (540, 685), (540, 966), (-10, 966))
    v.glow(358, 350, 357, "ffb668", 185)
    bg = blur(v.C.output(), 3)
    v.start(np.zeros_like(bg))
    # Same profile and hair silhouette as the run. Forearm and handset follow head rotation.
    v.tr(234 + 17 * lean + 17 * u, 346 + 18 * lean + 21 * u, 2.62 + 1.22 * u)
    P(
        [-64, 50, 37, 96, ["161e33", "32435b", "1a263b"]],
        (-86, 295),
        (-83, 141, -91, 69, -55, 54),
        (-19, 32),
        (13, 42),
        (39, 81),
        (54, 251),
    )
    L("ad795e", 0.86, (-87, 158), (-90, 64, -68, 59, -24, 35))
    P("1c2335", (8, 38), (19, 38), (40, 82), (59, 243), (35, 208), (23, 98))
    P("363e52", (13, 39), (23, 48), (21, 54), (27, 58), (29, 102), (9, 63))
    P("dbd5cc", (-29, 36), (9, 40), (24, 94), (20, 105))
    P("713441", (-2, 51), (14, 46), (17, 53), (14, 61), (24, 93), (21, 101), (9, 61))
    P("334058", (-38, 49), (-25, 38), (25, 107), (-26, 76), (-16, 67), (-34, 65))
    P("c6c1bd", (-31, 40), (-19, 27), (13, 44), (4, 57))
    L("f7b371", 1.46, (13, 42), (39, 81), (44, 136))
    ang = 2 + 11 * lean + 1.3 * sin(3 * t)
    run.head(SimpleNamespace(head=(0, 0), pitch=ang), 4.77 + t * 0.386)
    v.tr(0, 0, 0.94, ang)
    talk = sum(
        v.beat(f, i, width)
        for i, width in [
            (1257, 3),
            (1262, 2),
            (1268, 2),
            (1275, 3),
            (1282, 3),
            (1304, 3),
            (1310, 3),
            (1318, 2),
            (1324, 3),
            (1331, 2),
        ]
    )
    P("6a3033", (19, 18), (30, 14), (30, 16), (27, 17 + talk * 3), (24, 18 + talk * 2))
    L("ffcda1", 0.84, (20, 19), (23, 19 + talk * 3), (26, 19 + talk * 3))
    L("ffdf99", 1.04, (33, -23), (31, -5), (35, 7), (30, 9), (28, 19), (26, 36, 17, 34))
    # earpiece sits against his near ear. Body of the phone follows the jaw.
    v.tr(-15, 8, 1, -34)
    rr(-8, -9, 16, 58, 3, "091122")
    rr(-7, -8, 2, 56, 1, "6f8ba6")
    rr(5, -6, 1.24, 51, 0.44, "69bad7")
    rr(-3, -4, 5, 6, 1, "2f4257")
    pop()
    P(
        [-34, 16, 8, 19, ["ab654e", "df9163", "f1ba8c"]],
        (-20, 52),
        (-28, 44, -32, 37, -33, 25),
        (-34, 13, -34, 3, -30, -1),
        (-26, -6, -22, -9, -18, -9),
        (-14, -9, -13, -5, -16, -3),
        (-24, 5),
        (-19, 2, -14, 0, -10, 0),
        (-5, 0, -4, 4, -7, 6),
        (-16, 10),
        (-13, 10, -10, 8, -6, 9),
        (-1, 9, 0, 13, -4, 15),
        (-11, 18),
        (-5, 17, -2, 18, -2, 21),
        (-3, 24, -13, 28, -10, 31),
        (-6, 37, -2, 42, 0, 48),
    )
    for jj, pts in enumerate(
        [
            [(-29, 15), (-26, 8, -24, 6, -21, 4)],
            [(-26, 21), (-22, 13, -20, 12, -16, 10)],
            [(-21, 25), (-17, 20, -14, 19, -9, 17)],
        ]
    ):
        L("975148", 0.67, *pts)
    L("fbcc91", 0.7, (-32, 21), (-35, 8, -30, -1, -18, -9))
    # cuff, sleeve and shoulder
    P("d4d7d6", (-24, 47), (-1, 39), (4, 57), (-20, 63))
    P(
        [-37, 81, -1, 88, ["273854", "425570", "1d293f"]],
        (-26, 57),
        (3, 50),
        (12, 128),
        (16, 147, 1, 154, -16, 151),
        (-35, 124),
    )
    L("7495af", 0.84, (3, 50), (12, 128), (14, 139, 8, 144))
    P(
        [-77, 98, -29, 72, ["101c33", "23304d", "34435a"]],
        (-77, 74),
        (-70, 40, -43, 49, -36, 65),
        (-19, 114),
        (-12, 135, -7, 144, 6, 145),
        (-6, 158, -25, 155, -35, 148),
        (-74, 96),
    )
    L("121c2f", 1.22, (-36, 70), (-23, 110, -20, 120, -16, 127))
    L("596a85", 0.75, (-76, 70), (-69, 41, -42, 49, -36, 66))
    pop()
    pop()
    chara = v.C.output()
    alpha = (chara.max(axis=2) > 0).astype("uint8") * 255
    matte = cv2.GaussianBlur(alpha, (3, 3), 0.54)
    c = cv2.transform(chara, np.diag([0.695, 0.68, 0.745]).astype("f"))
    rim = cv2.subtract(
        alpha, cv2.warpAffine(alpha, np.float32([[1, 0, -4], [0, 1, 2]]), (W, H))
    )
    c = cv2.add(c, cv2.cvtColor((rim * 0.32).astype("uint8"), cv2.COLOR_GRAY2RGB))
    a = bg.copy()
    cv2.copyTo(c, matte, a)
    glow(a, 473, 410, [38, 19, 6], 245)
    glow(a, 281, 546, [4, 13, 21], 117)
    return lens(a, 0.45)


if __name__ == "__main__":
    render(1064, 1174, top)
    render(1174, 1243, phone)
    render(1243, 1360, answer)
