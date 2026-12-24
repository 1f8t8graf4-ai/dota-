"""Банк «Мегаполис» спереди: календарь из окон, за шторками — кредитный отдел, выше — цифры в окнах и герой."""
from base import *

CW, CH, X0 = 108, 104, -378  # окно-день; левый край сетки
TOP = -6 * CH  # верх календаря, низ — y = 0
FL = 52  # этаж
LVL = dict(cal=-312, head=-732, n29=-1350, n500=-1640, man=-1850, roof=-2070)
FACE = (-412, 412)
PANE = ("33509f", "3d62ba", "4a78d4", "5a8ce6", "2c4488")


def wall(c):
    """Весь фасад от подвала до крыши: стекло, этажи, рёбра."""
    x0, x1 = FACE
    y0, y1 = LVL["roof"], 900
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), pt(sh=lin(x0, 0, x1, 0, ["41579f", "2c3c80", "1c2760"])))
    q = rnd(77)
    y = y0 + 14
    while y < y1:
        for i in range(21):
            x = X0 + i * 36
            r = q.random()
            col = "ffcf66" if r < 0.10 else "ffe9b0" if r < 0.13 else "bfe2ff" if r < 0.17 else PANE[int(q.integers(5))]
            c.drawRect(skia.Rect.MakeXYWH(x + 3, y, 30, FL - 8), pt(col))
            if r < 0.13:
                c.drawRect(skia.Rect.MakeXYWH(x + 3, y + 30, 30, 14), pt("d98a3a", 0.55))
        y += FL
    # отражение заката косой полосой
    with clip(c, skia.Rect.MakeLTRB(x0, y0, x1, y1)):
        for a, w, al in ((-260, 190, 0.20), (120, 90, 0.14)):
            c.drawPath(poly([(a, y1), (a + w, y1), (a + w + 1500, y0), (a + 1500, y0)]), pt("ff9a7a", al, mode="Screen"))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), pt(sh=lin(0, y0, 0, y1, [C("ff7a6a", 0.0), C("2a1250", 0.10), C("1a0c40", 0.42)])))
        c.drawRect(skia.Rect.MakeLTRB(236, y0, x1, y1), pt("150c3c", 0.30))
    for i in range(8):
        x = X0 + i * CW
        c.drawRect(skia.Rect.MakeLTRB(x - 5, y0, x + 5, y1), pt("93acf0"))
        c.drawRect(skia.Rect.MakeLTRB(x + 1, y0, x + 5, y1), pt("4a5fae"))
    for x in (x0, x1 - 26):
        c.drawRect(skia.Rect.MakeLTRB(x, y0, x + 26, y1), pt(sh=lin(x, 0, x + 26, 0, ["a9c0ff", "5a70c0"] if x < 0 else ["5a6fc0", "2a3678"])))


def grid(c, y0, y1, a=0.34):
    """Переплёт поверх цифр: тонкий, чтобы число читалось."""
    i = math.floor((y0 - LVL["roof"] - 14) / FL)
    y = LVL["roof"] + 14 + i * FL
    while y < y1:
        c.drawRect(skia.Rect.MakeLTRB(X0, y - 5, -X0, y), pt("a0502a", a))
        y += FL
    for i in range(22):
        x = X0 + i * 36
        c.drawRect(skia.Rect.MakeLTRB(x - 2, y0, x + 2, y1), pt("a0502a", a))


def digits(c, s, y, h, k, gap=0.0):
    """Число загорается в окнах слева направо."""
    if k <= 0:
        return
    f = RUBIK(900 if len(s) < 4 else 760)
    m = abs(font(f, 100).getMetrics().fCapHeight) / 100
    size = h / m
    w = font(f, size).measureText(s)
    if w > 716:  # шире башни не бывает
        size, h, w = size * 716 / w, h * 716 / w, 716
    R = skia.Rect.MakeLTRB(X0, y - h / 2 - 30, -X0, y + h / 2 + 30)
    c.save()
    c.clipRect(R)
    c.drawRect(R, pt("131c52", 0.86 * min(1, k * 3)))
    e = -w / 2 - 80 + (w + 260) * k
    c.clipPath(poly([(-500, R.top()), (e + 60, R.top()), (e - 60, R.bottom()), (-500, R.bottom())]))
    q = h / 290
    p = pt("ff9a3c", 0.70, 8 + 16 * q, 9 + 9 * q)
    p.setStyle(skia.Paint.kStrokeAndFill_Style)
    text(c, s, 0, y + h / 2, size, f, p)
    text(c, s, 0, y + h / 2, size, f, pt(sh=lin(0, y - h / 2, 0, y + h / 2, ["fffbe0", "ffe27a", "ffb43c"])))
    c.saveLayer()
    text(c, s, 0, y + h / 2, size, f, pt("ffffff"))
    c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kSrcIn))
    grid(c, R.top(), R.bottom(), 0.12 + 0.20 * q)
    c.restore()
    c.restore()
    c.restore()


# ------------------------------------------------------------ люди за столами
SK = (("f6c79a", "e8a878"), ("ffd7b0", "f0b48c"), ("d99a6c", "b9784c"), ("f3bf96", "dd9a70"))
WALLS = (("2f9f98", "1b6c70"), ("e8a852", "bd6c40"), ("7d6ed4", "4a3d94"), ("dc6a80", "963464"), ("4f9edb", "2b62a4"), ("88b75e", "437f50"))
# волосы, кожа, пиджак, галстук, что делает
WHO = (
    ("short", "4a2c26", 0, "27346a", "d8433f", "paper"),
    ("bob", "8a3a2c", 1, "2a7f86", None, "pc"),
    ("bald", "8a8a96", 3, "4a4f6e", "e0a63c", "tea"),
    ("side", "e0a24a", 1, "3a3f58", "3f8f7a", "phone"),
    ("bun", "2c1f2e", 2, "9a3a56", None, "paper"),
    ("grey", "c9ccd8", 0, "2c2f44", "b0243c", "pc"),
    ("long", "e6b45c", 1, "6a4a8e", None, "tea"),
    ("short", "2a2230", 2, "8a6a3c", "2b639a", "sleep"),
)


def head(c, hair, hc, sk, eyes=1.0, mouth=0, s=1.0):
    """Простая голова: подбородок в (0, 0), рост 90, ширина 58."""
    a, b = SK[sk]
    ln = "8a3f3c"
    hd = cmix(hc, "1a0c2a", 0.45)
    if hair in ("bob", "long"):
        d = 14 if hair == "bob" else 46
        c.drawPath(curve([(-33, -60), (-30, -92), (0, -104), (30, -92), (33, -60), (37, d - 16), (24, d), (-24, d), (-37, d - 16)], True), pt(hd))
    if hair == "bun":
        c.drawCircle(0, -104, 16, pt(hc))
    for g in (-1, 1):
        c.drawPath(ell(g * 29, -42, 6, 10), pt(b))
    F = curve([(0, 0), (17, -6), (26, -22), (29, -46), (27, -74), (13, -90), (-13, -90), (-27, -74), (-29, -46), (-26, -22), (-17, -6)], True)
    c.drawPath(F, pt(sh=lin(-29, 0, 29, 0, [a, a, b])))
    with clip(c, F):
        c.drawPath(curve([(10, -100), (12, -62), (18, -40), (8, 6), (40, 6), (40, -100)], True), pt("a83e58", 0.30))
        if mouth != "beard":
            c.drawPath(ell(0, 2, 20, 9), pt("a83e58", 0.12))
    for g in (-1, 1):
        x = g * 11.5
        if eyes > 0.5:
            c.drawPath(ell(x, -43, 4.6, 3.6), pt("fffaf4"))
            c.drawCircle(x + 0.6, -42.6, 2.9, pt("2a1a30"))
        c.drawPath(curve([(x - 6, -44 + (3 if eyes <= 0.5 else 0)), (x, -47.5 + (6 if eyes <= 0.5 else 0)), (x + 6, -44 + (3 if eyes <= 0.5 else 0))]), pt("4a2430", 1, 2.2))
        c.drawPath(curve([(x - 7.5, -53), (x, -56), (x + 7, -53.5)]), pt(hd, 1, 3))
    c.drawPath(curve([(1, -42), (4, -29), (-2, -27)]), pt(ln, 0.75, 1.8))
    c.drawPath(curve([(-8, -14), (0, -13 + mouth), (8, -14)]), pt(ln, 1, 2.2))
    if hair in ("short", "side", "grey", "bun"):
        P = [(-31, -50), (-33, -78), (-20, -100), (4, -105), (26, -96), (33, -74), (31, -50), (27, -62), (22, -76), (-2, -80), (-18, -76), (-27, -62)]
        if hair == "side":
            P = [(-31, -50), (-33, -78), (-20, -101), (6, -106), (28, -96), (33, -74), (31, -50), (27, -64), (18, -80), (4, -88), (-10, -78), (-24, -70), (-28, -60)]
        c.drawPath(curve(P, True), pt(sh=lin(-30, -100, 30, -60, [cmix(hc, "ffffff", 0.18), hc, hd])))
        c.drawPath(curve([(-20, -92), (-4, -98), (12, -97)]), pt("ffffff", 0.45, 3))
    elif hair == "bald":
        for g in (-1, 1):
            c.drawPath(curve([(g * 27, -66), (g * 33, -60), (g * 32, -42), (g * 27, -44)], True), pt(hc))
        c.drawPath(curve([(-16, -82), (-6, -86)]), pt("ffffff", 0.7, 4))
        c.drawPath(curve([(-9, -20), (0, -23), (9, -20)]), pt(hc, 1, 5))
    elif hair in ("bob", "long"):
        c.drawPath(curve([(-32, -40), (-33, -76), (-18, -100), (6, -104), (28, -94), (33, -70), (32, -40), (25, -66), (10, -78), (-14, -74), (-26, -60)], True), pt(sh=lin(-30, -100, 30, -60, [cmix(hc, "ffffff", 0.18), hc, hd])))
        c.drawPath(curve([(-18, -92), (-2, -97), (12, -95)]), pt("ffffff", 0.45, 3))


def bust(c, k):
    hair, hc, sk, suit, tie, act = WHO[k]
    a, b = SK[sk]
    dn = 26 if act == "sleep" else 0
    c.drawPath(rr(-12, -66 + dn, 24, 40, 6), pt(cmix(b, "8a3050", 0.35)))
    B = curve([(-86, 24), (-80, -18), (-52, -36), (-16, -46), (16, -46), (52, -36), (80, -18), (86, 24)], k=0.13)
    B.close()
    obj(c, B, lin(-80, 0, 80, 0, [cmix(suit, "ffffff", 0.14), suit]), poly([(26, -60), (100, -60), (100, 40), (12, 40)]), "0c0628", 0.32, rim=[[(-76, -18), (-50, -33), (-20, -42)]], rc="ffffff", rw=2.5, ra=0.35)
    c.drawPath(poly([(-17, -47), (17, -47), (6, 10), (-6, 10)]), pt("fffaf0"))
    if tie:
        c.drawPath(poly([(-5, -42), (5, -42), (8, 24), (-8, 24)]), pt(tie))
    with at(c, 0, -50 + dn, 1, 8 if act == "sleep" else 0):
        head(c, hair, hc, sk, 0 if act == "sleep" else 1)


def room(c, k):
    """Кабинет 300 x 289 за окном."""
    w, h = 300, 289
    a, b = WALLS[k % 6]
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, [cmix(a, "fff0c0", 0.18), b])))
    # на стене
    if k % 3 == 0:
        c.drawRect(skia.Rect.MakeXYWH(196, 88, 94, 8), pt("4a2430"))
        q, x = rnd(k, 5), 200
        while x < 280:
            ww, hh = q.uniform(10, 16), q.uniform(40, 56)
            c.drawRect(skia.Rect.MakeXYWH(x, 88 - hh, ww, hh), pt(("ff6a4a", "ffd23c", "fff0dc", "4fc3c0", "ff9ac0")[int(q.integers(5))]))
            x += ww + 2
    elif k % 3 == 1:
        c.drawCircle(240, 64, 26, pt("fff6e6"))
        c.drawCircle(240, 64, 26, pt("4a2430", 1, 5))
        c.drawLine(240, 64, 240, 48, pt("4a2430", 1, 4))
        c.drawLine(240, 64, 252, 70, pt("4a2430", 1, 4))
    else:
        c.drawPath(rr(204, 38, 76, 58, 3), pt("fff6e6"))
        for i, col in enumerate(("6fc3b0", "f0a05a", "4a70c0")):
            c.drawRect(skia.Rect.MakeXYWH(211, 45 + i * 15, 62, 13), pt(col))
    c.drawLine(74, 0, 74, 26, pt("241536", 1, 4))
    c.drawPath(poly([(56, 26), (92, 26), (112, 52), (36, 52)]), pt("241536"))
    c.drawPath(poly([(36, 52), (112, 52), (210, 236), (-60, 236)]), pt("fff0b0", 0.22))
    act = WHO[k][5]
    with at(c, 150, 214, 1.06):
        bust(c, k)
    # стол
    c.drawRect(skia.Rect.MakeLTRB(0, 232, w, h), pt(sh=lin(0, 232, 0, h, ["b87048", "7a3c3c"])))
    c.drawRect(skia.Rect.MakeLTRB(0, 229, w, 239), pt("ffcf98"))
    for i in range(4):
        c.drawPath(rr(238 + (i % 2) * 3, 220 - i * 8, 52, 9, 2), pt(("fff4e0", "e8d2bc")[i % 2]))
    if act == "pc":
        c.drawPath(rr(14, 156, 92, 66, 6), pt("2a2f4a"))
        c.drawPath(rr(20, 162, 80, 54, 3), pt("3d4870"))
        c.drawPath(rr(52, 222, 18, 10, 2), pt("2a2f4a"))
    elif act == "tea":
        c.drawPath(rr(34, 204, 34, 28, 6), pt("ffffff"))
        c.drawPath(curve([(66, 210), (78, 214), (66, 224)]), pt("ffffff", 1, 5))
    elif act == "phone":
        c.drawPath(rr(18, 212, 74, 20, 6), pt("c42a44"))
        c.drawPath(curve([(10, 210), (18, 200), (54, 204), (90, 200), (98, 210)]), pt("e8485a", 1, 13))
    elif act == "sleep":
        text(c, "z", 204, 128, 34, RUBIK(800), pt("ffffff"))
        text(c, "z", 226, 106, 24, RUBIK(800), pt("ffffff"))
    else:
        c.drawPath(poly([(22, 226), (88, 226), (96, 236), (12, 236)]), pt("fffaf0"))


def card(c, k):
    """Листок «ОДОБРЕНО» поднимается из-за стола; k — доля подъёма. Подбородок остаётся виден."""
    if k <= 0:
        return
    y = 236 - 86 * k
    with clip(c, skia.Rect.MakeLTRB(0, 0, 300, 233)):
        c.drawPath(rr(52, y + 5, 206, 92, 6), pt("12082a", 0.35))
        c.drawPath(rr(47, y, 206, 92, 6), pt("f4fff2"))
        c.drawPath(rr(55, y + 8, 190, 76, 5), pt("119a52", 1, 5))
        text(c, "ОДОБРЕНО", 150, y + 57, 32, RUSSO(), pt("119a52"))


# ------------------------------------------------------------ календарь на шторках
def day(i, j):
    """1 апреля 2012 — воскресенье."""
    d = i * 7 + j - 5
    return d if 1 <= d <= 30 else 0


def blind(c, i, j):
    """Шторка с числом, 108 x 104."""
    d = day(i, j)
    we = j > 4
    c.drawRect(skia.Rect.MakeWH(CW, CH), pt(sh=lin(0, 0, 0, CH, ["fffaf0", "f3e2d0"] if d else ["d9d2e2", "b9b2cc"])))
    for k in range(1, 6):
        c.drawLine(0, k * CH / 6, CW, k * CH / 6, pt("b79a9a", 0.22, 1.5))
    if d:
        text(c, str(d), CW / 2, 74, 62, RUBIK(800), pt("d8323c" if we else "24305c"))
    c.drawRect(skia.Rect.MakeLTRB(76, 0, CW, CH), pt("5a2a5a", 0.10))


def blinds(c):
    for i in range(6):
        for j in range(7):
            with at(c, j * CW, i * CH):
                blind(c, i, j)


def lit(c, i, j, k):
    """За шторкой загорается окно: число остаётся, клетка становится золотой."""
    if k <= 0:
        return
    x, y = X0 + j * CW, TOP + i * CH
    c.save()
    c.translate(x, y)
    q = 1 + 0.10 * max(0.0, sin(pi * min(1, k)))
    c.translate(CW / 2, CH / 2)
    c.scale(q, q)
    c.translate(-CW / 2, -CH / 2)
    R = skia.Rect.MakeWH(CW, CH)
    a = min(1.0, k * 1.6)
    c.drawRect(R, pt(a=a, sh=rad(CW / 2, CH * 0.42, 86, ["fff7c2", "ffd84f", "ffb02e"], [0, 0.55, 1])))
    for m in range(1, 6):
        c.drawLine(0, m * CH / 6, CW, m * CH / 6, pt("c9702a", 0.30 * a, 1.5))
    text(c, str(day(i, j)), CW / 2, 74, 62, RUBIK(800), pt("b01f3a" if j > 4 else "3a1f5c", a))
    c.restore()


def plate(c, k):
    """Вывеска над окнами: «АПРЕЛЬ 2012» переворачивается в «КРЕДИТНЫЙ ОТДЕЛ»."""
    y0, y1 = TOP - 158, TOP - 48
    c.drawRect(skia.Rect.MakeLTRB(X0 - 14, y0 - 12, -X0 + 14, TOP), pt("22306e"))
    a = cos(pi * k)
    m = (y0 + y1) / 2
    with at(c, 0, m, 1, 0, max(0.02, abs(a))):
        P = rr(X0 - 4, -55, -2 * X0 + 8, 110, 10)
        A, B, D = ("ff5a48", "c82a40", "7a1236") if a > 0 else ("27a58e", "15706c", "0a3a44")
        obj(c, P, lin(0, -55, 0, 55, [A, B]), rr(X0 - 4, 26, -2 * X0 + 8, 40, 0), D, 0.4, rim=[[(X0 + 8, -49), (-X0 - 8, -49)]], rc="fff0d0", rw=5, ra=0.7)
        text(c, "АПРЕЛЬ 2012" if a > 0 else "КРЕДИТНЫЙ ОТДЕЛ", 0, 24, 68 if a > 0 else 62, RUBIK(850), pt("ffffff"), 0.5, 0.03)
    for j, s in enumerate(("ПН", "ВТ", "СР", "ЧТ", "ПТ", "СБ", "ВС")):
        text(c, s, X0 + (j + 0.5) * CW, TOP - 13, 27, RUBIK(700), pt("ff9a8a" if j > 4 else "c9d6ff"))


def name(c):
    """Полоса с названием банка над календарём."""
    y = TOP - 270
    obj(c, rr(X0 - 20, y, -2 * X0 + 40, 96, 6), lin(0, y, 0, y + 96, ["f4f0ff", "b9c0ea"]), rr(X0 - 20, y + 66, -2 * X0 + 40, 40, 0), "3a3a86", 0.35, rim=[[(X0 - 8, y + 7), (-X0 + 8, y + 7)]], rc="ffffff", rw=5)
    c.drawPath(rr(X0 + 14, y + 18, 60, 60, 10), pt("1f7a6d"))
    c.drawPath(curve([(X0 + 27, y + 62), (X0 + 27, y + 34), (X0 + 44, y + 52), (X0 + 61, y + 34), (X0 + 61, y + 62)], k=0.02), pt("ffffff", 1, 7))
    text(c, "БАНК «МЕГАПОЛИС»", 36, y + 67, 56, RUBIK(850), pt("24305c"), 0.5, 0.02)


def manroom(c):
    """Кабинет героя: свет, шкафы, человек стоит у стекла."""
    y0, y1 = LVL["man"] - 104, LVL["man"] + 104
    R = skia.Rect.MakeLTRB(-162, y0, 162, y1)
    c.drawRect(R, pt(sh=lin(0, y0, 0, y1, ["ffe9a0", "ffc25a", "e8863c"])))
    for x in (-150, 92):
        c.drawPath(rr(x, y0 + 36, 58, 172, 3), pt("a8542e"))
        for i in range(4):
            c.drawRect(skia.Rect.MakeXYWH(x + 6, y0 + 44 + i * 38, 46, 28), pt("ffd98a", 0.75))
    c.drawPath(ell(0, y0 + 4, 46, 8), pt("fffbe0"))
    c.drawPath(poly([(-46, y0 + 6), (46, y0 + 6), (110, y1), (-110, y1)]), pt("fff6c8", 0.45))
    with at(c, 0, y1 - 3, 168 / 720):
        import car

        car.stand(c, rim="ffe6a8", rim2="ffb070")
    c.drawRect(R, pt("f4f7ff", 1, 9))
    for x in (-54, 54):
        c.drawLine(x, y0, x, y1, pt("f4f7ff", 0.55, 4))


def suitman(c, hair="3a2030", rim="ffd98a", D="1a1638", M="2c2756", skin="d99a6c"):
    """Человек в костюме со спины, рост 168; ступни в (0, 0)."""
    c.drawPath(ell(0, 0, 52, 7), pt("5a1c1c", 0.45))
    for g in (-1, 1):
        c.drawPath(poly([(g * 3, -78), (g * 24, -80), (g * 21, -6), (g * 8, -6)]), pt(D))
        c.drawPath(rr(g * 15 - 11, -9, 22, 9, 4), pt("0e0a22"))
        A = curve([(g * 27, -132), (g * 38, -118), (g * 40, -92), (g * 31, -72), (g * 23, -78), (g * 27, -98), (g * 22, -118)], True)
        c.drawPath(A, pt(D if g > 0 else M))
    J = curve([(-12, -142), (12, -142), (30, -134), (29, -104), (27, -68), (-27, -68), (-29, -104), (-30, -134)], True, 0.12)
    c.drawPath(J, pt(sh=lin(-30, 0, 30, 0, [M, D])))
    c.drawLine(0, -84, 0, -68, pt("0e0a22", 1, 2))
    c.drawPath(rr(-7, -150, 14, 14, 3), pt(skin))
    c.drawPath(ell(0, -160, 13, 16), pt(skin))
    c.drawPath(curve([(-14, -156), (-15, -170), (0, -181), (15, -170), (14, -156), (8, -148), (-8, -148)], True), pt(hair))
    c.drawPath(curve([(-27, -132), (-29, -104), (-27, -72)]), pt(rim, 0.8, 3))


def roof(c, t=0.0, on=1.0):
    y = LVL["roof"]
    c.drawLine(236, y, 236, y - 420, pt("8a9ae0", 1, 9, cap=False))
    c.drawLine(236, y - 40, 206, y, pt("8a9ae0", 1, 5))
    c.drawLine(236, y - 40, 266, y, pt("8a9ae0", 1, 5))
    c.drawCircle(236, y - 426, 13, pt("ff4a4a"))
    glow(c, 236, y - 426, 90, "ff5a5a", 0.30 + 0.35 * (0.5 + 0.5 * sin(t * 0.2)))
    obj(c, rr(FACE[0] - 12, y - 26, FACE[1] - FACE[0] + 24, 46, 6), lin(0, y - 26, 0, y + 20, ["c9d6ff", "6a7cc8"]), rim=[[(FACE[0], y - 20), (FACE[1], y - 20)]], rc="ffffff", rw=5)
    s = "МЕГАПОЛИС"
    f = RUBIK(900)
    for i in range(9):
        c.drawLine(-300 + i * 75, y - 26, -300 + i * 75, y - 60, pt("5a6cb8", 1, 6))
    text(c, s, 0, y - 52 + 8, 118, f, pt("7a3a2a"), 0.5, 0.03)
    if on < 1:
        text(c, s, 0, y - 52, 118, f, pt("8f7fb8"), 0.5, 0.03)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(-460, y - 260, -460 + 920 * on, y + 40))
    p = pt("ffb43c", 0.55, 20, 18)
    text(c, s, 0, y - 52, 118, f, p, 0.5, 0.03)
    text(c, s, 0, y - 52, 118, f, pt(sh=lin(0, y - 140, 0, y - 52, ["fffbe6", "ffe08a"])), 0.5, 0.03)
    if on < 1:
        c.restore()


# ------------------------------------------------------------ небо и город за башней
def dusk(c):
    c.drawRect(skia.Rect.MakeWH(W, 2600), pt(sh=lin(0, 0, 0, 2600, ["241a5c", "5a2f86", "b8487e", "f77a5c", "ffb868", "ffd98a"], [0, 0.22, 0.45, 0.66, 0.82, 1])))
    q = rnd(4)
    for _ in range(70):
        c.drawCircle(q.uniform(0, W), q.uniform(0, 640), q.uniform(1.4, 3.6), pt("ffeccc", q.uniform(0.3, 0.95)))
    for i in range(26):
        x, y, w = q.uniform(-100, W), q.uniform(500, 2200), q.uniform(180, 520)
        col = cmix("ff9a8a", "ffe0a0", (y - 500) / 1700)
        for a, b, ww in ((0, 0, 1), (w * 0.2, -16, 0.55), (w * 0.12, 15, 0.7)):
            c.drawPath(rr(x + a, y + b, w * ww, 17, 9), pt(col, 0.42))


def skyline(c, dark, lit, seed, h0, h1):
    """Ряд домов: низ y = 0, x от -700 до 700."""
    q = rnd(seed)
    x = -720
    while x < 720:
        w, h = q.uniform(70, 150), q.uniform(h0, h1)
        c.drawRect(skia.Rect.MakeXYWH(x, -h, w - 6, h + 900), pt(sh=lin(0, -h, 0, 200, [dark, cmix(dark, "1a0c3c", 0.5)])))
        c.drawRect(skia.Rect.MakeXYWH(x, -h, 9, h + 900), pt("ff9a7a", 0.45))
        for yy in np.arange(-h + 18, 700, 30):
            for xx in np.arange(x + 18, x + w - 26, 24):
                if q.random() < lit:
                    c.drawRect(skia.Rect.MakeXYWH(xx, yy, 13, 16), pt("ffd978", 0.9))
        x += w


def bank(c, f, cam, cal=1.0, weeks=0.0, up=0.0, cards=0.0, k29=0.0, k500=0.0, flip=0.0, sign=1.0):
    """cam = (y, размер[, x, поворот]). up — подняты шторки, cards — подняты листки."""
    y, z, *r = cam
    x = r[0] if r else 0.0
    # небо стоит почти на месте, город чуть едет
    top = LVL["roof"] - 300
    u = cl((y - top) / (300 - top))
    im = cached("dusk", W, 2600, dusk, 0.5)
    c.save()
    c.translate(0, -680 * u)
    c.scale(2, 2)
    c.drawImage(im, 0, 0, SAMP)
    c.restore()
    g = 0.55 + 0.45 * z
    for key, dk, l, sd, h0, h1, sp, yy in (("sky1", "8a3f7c", 0.12, 5, 160, 520, 0.16, 1500), ("sky2", "4a2560", 0.26, 6, 120, 380, 0.30, 1640)):
        with at(c, W / 2 - x * sp, yy - 1300 * sp * (u - 0.2) * 1.4 + 260 * (1 - u), 1 + 0.12 * (g - 1)):
            put(c, key, 1440, 1500, lambda q: (q.translate(720, 560), skyline(q, dk, l, sd, h0, h1)), -720, -560, 0.8)
    c.save()
    c.translate(W / 2, 960)
    if len(r) > 1:
        c.rotate(r[1])
    c.scale(z, z)
    c.translate(-x, -y)
    put(c, "wall", 824, 2980, lambda q: (q.translate(412, 2075), wall(q)), -412, -2075, 1.3)
    roof(c, f, sign)
    if cal > 0:
        # окна календаря
        c.drawRect(skia.Rect.MakeLTRB(X0 - 14, TOP - 12, -X0 + 14, 14), pt("22306e"))
        if up > 0:
            for i in range(6):
                for j in range(7):
                    k = (i * 3 + j * 5 + (i * j) % 3) % 8
                    yy = TOP + i * CH
                    if abs((yy + CH / 2 - y) * z) > 1040:
                        continue
                    s = CW / 300
                    with at(c, X0 + j * CW, yy, s):
                        put(c, f"room{k}", 300, 289, lambda q: room(q, k), 0, 0, 1.0)
                        card(c, back(cards, 0.05 * ((i + 2 * j) % 5), 0.05 * ((i + 2 * j) % 5) + 0.7, 1.2) if cards > 0 else 0)
        if up < 1.35:
            for i in range(6):
                for j in range(7):
                    d = 0.05 * (abs(i - 2.5) + abs(j - 3))
                    k = io_(up, d, d + 0.7)
                    if k < 1:
                        h = CH * (1 - k)
                        with clip(c, skia.Rect.MakeXYWH(X0 + j * CW, TOP + i * CH, CW, h)):
                            im = cached("blinds", 756, 624, blinds, 1.6)
                            c.save()
                            c.translate(X0, TOP - CH * k)
                            c.scale(1 / 1.6, 1 / 1.6)
                            c.drawImage(im, 0, 0, SAMP)
                            c.restore()
                            if weeks > 0 and 1 <= i <= 3:
                                with at(c, 0, -CH * k):
                                    lit(c, i, j, cl((weeks - ((i - 1) * 7 + j)) / 1.5))
                        if k > 0:
                            c.drawRect(skia.Rect.MakeXYWH(X0 + j * CW, TOP + i * CH + h - 5, CW, 6), pt("b79a9a"))
        for i in range(7):
            c.drawRect(skia.Rect.MakeLTRB(X0 - 8, TOP + i * CH - 5, -X0 + 8, TOP + i * CH + 5), pt("e6ecff"))
            c.drawRect(skia.Rect.MakeLTRB(X0 - 8, TOP + i * CH + 1, -X0 + 8, TOP + i * CH + 5), pt("8a9ad8"))
        for j in range(8):
            c.drawRect(skia.Rect.MakeLTRB(X0 + j * CW - 5, TOP - 5, X0 + j * CW + 5, 5), pt("e6ecff"))
            c.drawRect(skia.Rect.MakeLTRB(X0 + j * CW + 1, TOP - 5, X0 + j * CW + 5, 5), pt("8a9ad8"))
        plate(c, flip)
    name(c)
    digits(c, "29", LVL["n29"], 290, k29)
    digits(c, "500 000 €", LVL["n500"], 122, k500)
    put(c, "manroom", 344, 228, lambda q: (q.translate(172, 114 - LVL["man"]), manroom(q)), -172, LVL["man"] - 114, 5.0)
    c.restore()
