"""Весы: торговые с двумя чашами и веером, уличный автомат «Узнай себе цену», лист договора и жизнь в миниатюре."""
from base import *
import car, cast, office
import s1

TABLE = 1392  # край стола
PX, PY = 300, 330  # чаши: от середины и над столом
PIV = (0, -470)  # ось стрелки
R1, R0 = 540, 236  # веер: снаружи и внутри
DEG = 8.0  # градусов на килограмм


def ang(v):
    return math.radians(-40 + DEG * v)


def ray(v, r):
    a = ang(v)
    return PIV[0] + r * sin(a), PIV[1] - r * cos(a)


def sector(r0, r1, a0, a1, n=40):
    A = np.radians(np.linspace(a0, a1, n))
    P = [(PIV[0] + r1 * math.sin(a), PIV[1] - r1 * math.cos(a)) for a in A] + [(PIV[0] + r0 * math.sin(a), PIV[1] - r0 * math.cos(a)) for a in A[::-1]]
    return poly(P)


# ------------------------------------------------------------ фон
def day(c):
    """Бирюзовый зал с кругами света и фиолетовым столом."""
    c.drawRect(skia.Rect.MakeLTRB(-900, -900, W + 900, TABLE), pt(sh=lin(0, -400, 0, TABLE, ["0b3a5c", "12657a", "2b9a94", "8fd8b4"], [0, 0.35, 0.68, 1])))
    for r, a in ((980, 0.10), (760, 0.12), (560, 0.15), (380, 0.20)):
        c.drawCircle(W / 2, 780, r, pt("d8ffd0", a))
    table(c, ["5a3a9a", "2a1a5c"], "b79af0")


def dusk(c):
    """Тот же стол вечером: с этого всё началось."""
    c.drawRect(skia.Rect.MakeLTRB(-900, -900, W + 900, TABLE), pt(sh=lin(0, -400, 0, TABLE, ["231a66", "5a2a8e", "b0428e", "ff8a6e"], [0, 0.32, 0.68, 1])))
    for r, a in ((980, 0.09), (760, 0.10), (560, 0.13), (380, 0.18)):
        c.drawCircle(W / 2, 780, r, pt("ffe0a8", a))
    table(c, ["3a2a86", "1a1450"], "ffb48a")


def table(c, cs, hi):
    c.drawRect(skia.Rect.MakeLTRB(-900, TABLE, W + 900, 3000), pt(sh=lin(0, TABLE, 0, 1920, cs)))
    c.drawRect(skia.Rect.MakeLTRB(-900, TABLE, W + 900, TABLE + 12), pt(hi, 0.9))
    for i in range(9):
        y = TABLE + 40 + i * i * 9
        c.drawLine(-900, y, W + 900, y, pt("0c0830", 0.22, 5))


# ------------------------------------------------------------ весы
def dial_face(c):
    """Стекло веера: деления и цифры."""
    c.drawPath(sector(R0, R1, -46, 46), pt(sh=lin(-300, -1000, 300, -640, ["fffdf2", "fbeed4", "ecd2bc"])))
    c.drawPath(sector(R0 + 8, R0 + 74, -46, 46), pt("d8443c"))
    f = RUBIK(900)
    for i in range(101):
        v = i / 10
        big, mid = i % 10 == 0, i % 5 == 0
        x0, y0 = ray(v, R1 - 16)
        x1, y1 = ray(v, R1 - (62 if big else 46 if mid else 34))
        c.drawLine(x0, y0, x1, y1, pt("2a2348", 1 if big else 0.75, 8 if big else 5 if mid else 3, cap=False))
    for v in range(0, 11, 2):
        x, y = ray(v, R1 - 118)
        with at(c, x, y, 1, math.degrees(ang(v))):
            text(c, str(v), 0, 27, 78, f, pt("2a2348"))
    with at(c, 0, PIV[1] - R0 - 26, 1):
        text(c, "КИЛОГРАММЫ", 0, 0, 34, RUBIK(800), pt("fff2dc"), 0.5, 0.08)
    c.drawPath(poly([(-420, -1040), (-250, -1040), (-60, -560), (-200, -560)]), pt("ffffff", 0.22))


def housing(c):
    """Корпус: шея и голова веера, подставка."""
    # подставка
    c.drawPath(ell(0, 6, 470, 26), pt("100830", 0.45, blur=12))
    for g in (-1, 1):
        c.drawPath(rr(g * 300 - 44, -26, 88, 30, 8), pt("1a1440"))
    P = curve([(-392, -30), (-372, -128), (-318, -176), (318, -176), (372, -128), (392, -30), (330, -18), (-330, -18)], True, 0.09)
    obj(c, P, lin(-392, -176, 392, -20, ["fff6e4", "f0dcc4", "c9a4a4"], [0, 0.6, 1]), poly([(150, -200), (420, -200), (420, 0), (60, 0)]), "5a1f4a", 0.26, rim=[[(-360, -122), (-312, -166), (312, -166)]], rc="ffffff", rw=8)
    c.drawPath(rr(-352, -62, 704, 20, 8), pt("d8443c"))
    # шея и голова
    H_ = sector(150, R1 + 46, -53, 53)
    N = curve([(-150, -170), (-112, -330), (-150, -520), (150, -520), (112, -330), (150, -170)], True, 0.10)
    H_ = skia.Op(H_, N, skia.PathOp.kUnion_PathOp)
    c.drawPath(H_, pt("1a0f40", 0.35, blur=16))
    obj(c, H_, lin(-460, -1060, 460, -200, ["fff6e4", "f3e0c8", "cda8a8"], [0, 0.55, 1]), poly([(170, -1200), (700, -1200), (700, 0), (40, 0)]), "5a1f4a", 0.24)
    c.drawPath(sector(R1 + 30, R1 + 38, -50, 20), pt("ffffff", 0.9))
    c.drawPath(sector(R0 - 14, R1 + 14, -48, 48), pt("8a2a44"))
    dial_face(c)


def needle(c, v):
    """Стрелка: v — килограммы."""
    with at(c, PIV[0], PIV[1], 1, math.degrees(ang(v))):
        for dx, dy, col, a in ((7, 9, "2a1040", 0.30), (0, 0, "e0243c", 1)):
            c.drawPath(poly([(-9 + dx, 30 + dy), (9 + dx, 30 + dy), (3 + dx, -R1 + 22 + dy), (-3 + dx, -R1 + 22 + dy)]), pt(col, a))
        c.drawLine(-3, -R0, -1, -R1 + 40, pt("ff9a8a", 0.9, 3))
    c.drawCircle(*PIV, 46, pt("2a2348"))
    c.drawCircle(*PIV, 34, pt(sh=lin(-30, -500, 30, -440, ["ffe9b0", "c8862e"])))
    c.drawCircle(PIV[0] - 9, PIV[1] - 10, 9, pt("fffbe0"))


def pan_y(d):
    return -PY + d


def pan(c, g, d):
    """Чаша: g — сторона, d — на сколько опустилась."""
    x, y = g * PX, pan_y(d)
    for a in (-1, 1):  # крест под чашей
        c.drawLine(x + a * 92, y + 34, x - a * 60, -172, pt("6a5a8a", 1, 17))
        c.drawLine(x + a * 92, y + 30, x - a * 60, -176, pt("c9c4e4", 1, 9))
    c.drawPath(rr(x - 22, y + 24, 44, 150 - d + 6, 6), pt(sh=lin(x - 22, 0, x + 22, 0, ["f4f4ff", "9a94c4", "5a5288"])))
    P = curve([(x - 214, y - 8), (x - 176, y + 30), (x, y + 42), (x + 176, y + 30), (x + 214, y - 8)], k=0.14)
    P.close()
    obj(c, P, lin(x - 214, 0, x + 214, 0, ["ffffff", "cfd0ea", "8a86ba"]), rim=[[(x - 190, y + 10), (x - 150, y + 28), (x - 40, y + 38)]], rc="ffffff", rw=5)
    c.drawPath(ell(x, y - 8, 214, 20), pt("7a76ae"))
    c.drawPath(ell(x, y - 6, 200, 14), pt(sh=lin(x - 200, 0, x + 200, 0, ["f8f8ff", "b8b6dc"])))


def body(c):
    put(c, "scale", 1040, 1160, lambda q: (q.translate(520, 1120), housing(q)), -520, -1120, 1.6)


# ------------------------------------------------------------ лист договора
SW, SH = 760, 1000
SUM = (380, 640)  # середина строки с суммой


def odo(c, s, x, y, size, f, col, k, seed=3, h=1.15):
    """Число крутится: каждая цифра останавливается по очереди. k 0…1."""
    F_ = font(f, size)
    w = [F_.measureText(ch) for ch in s]
    x0 = x - sum(w) / 2
    n = sum(ch.isdigit() for ch in s)
    j = 0
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(x0 - 20, y - size * 0.80, x0 + sum(w) + 20, y + size * 0.10))
    for ch, d in zip(s, w):
        if ch.isdigit():
            u = cl((k * 1.35 - 0.35 * j / max(1, n - 1)) / 1.0)
            u = 1 - (1 - u) ** 3
            turn = (1 - u) * (7 + 3 * ((j * seed) % 4))
            i0 = int(math.floor(turn))
            fr = turn - i0
            for m in (0, 1):
                g = (int(ch) + i0 + m) % 10 if (i0 + m) else int(ch)
                yy = y - size * h * (m - fr)
                text(c, str(g), x0 + d / 2, yy, size, f, pt(col))
            j += 1
        else:
            text(c, ch, x0 + d / 2, y, size, f, pt(col, cl(k * 4 - 2.6) if ch == "€" else 1))
        x0 += d
    c.restore()


def sheet(c, k=1.0, mark=0.0):
    """Договор на одной странице 760 x 1000. k — крутится сумма, mark — маркер под ней."""
    c.drawPath(rr(14, 18, SW, SH, 6), pt("140a3a", 0.40, blur=12))
    R = rr(0, 0, SW, SH, 5)
    c.drawPath(R, pt(sh=lin(0, 0, SW, SH, ["fffaf0", "f9eedb", "ecd8c8"], [0, 0.55, 1])))
    I = "2b3252"
    c.drawPath(rr(60, 56, 58, 58, 10), pt("1f7a6d"))
    c.drawPath(curve([(73, 100), (73, 73), (89, 91), (105, 73), (105, 100)], k=0.02), pt("ffffff", 1, 6))
    text(c, "МЕГАПОЛИС", 134, 86, 34, RUBIK(800), pt(I), 0)
    text(c, "КОММЕРЧЕСКИЙ БАНК", 135, 111, 16, RUBIK(500), pt("7a7f98"), 0, 0.06)
    c.drawLine(60, 138, SW - 60, 138, pt("1f7a6d", 1, 5))
    text(c, "КРЕДИТНЫЙ ДОГОВОР", SW / 2, 224, 58, SERIF(True), pt(I))
    text(c, "посёлок «Рай миллионеров»", SW / 2, 268, 30, SERIF(), pt("6b7090"))
    y = 330
    y = s1.para(c, 60, y, SW - 120, "Банк «Мегаполис» выдаёт кредит на строительство посёлка. Земля проверена, замечаний нет.", 29, first="1. Предмет договора") + 18
    s1.para(c, 60, y, SW - 120, "За проверку отвечает сотрудник банка, который подписал договор.", 29, first="2. Ответственность")
    B = rr(36, SUM[1] - 74, SW - 72, 148, 12)
    c.drawPath(B, pt("dcefe4"))
    c.drawPath(B, pt("1f7a6d", 1, 5))
    if k <= 0:
        text(c, "СУММА КРЕДИТА", SUM[0], SUM[1] + 17, 50, RUBIK(800), pt("1f7a6d", 0.75), 0.5, 0.05)
    else:
        odo(c, "24 000 000 €", SUM[0], SUM[1] + 33, 92, RUBIK(900), "17335a", k)
    if mark > 0:
        P = curve([(70, SUM[1] + 92), (230, SUM[1] + 100), (430, SUM[1] + 90), (690, SUM[1] + 98)])
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(0, 0, mix(50, 720, mark), SH))
        c.drawPath(P, pt("ff4a4a", 0.95, 13))
        c.restore()
    text(c, "подпись", 240, 962, 25, SERIF(), pt("6b7090"))
    c.drawLine(60, 930, 420, 930, pt(I, 1, 3))
    with at(c, 82, 916, 0.60):
        c.translate(-s1.SX, -s1.SY)
        s1.ink(c, 1.0)
    s1.seal(c, 610, 868, 88)


# ------------------------------------------------------------ жизнь в миниатюре
def small_tower(c):
    """Башня «Мегаполис», низ (0, 0), 150 x 330."""
    c.drawPath(poly([(75, 0), (108, -14), (108, -312), (75, -330)]), pt("1a2466"))
    c.drawRect(skia.Rect.MakeLTRB(-75, -330, 75, 0), pt(sh=lin(-75, 0, 75, 0, ["5a86e8", "3a56b8"])))
    q = rnd(4)
    for i in range(15):
        for j in range(6):
            v = q.random()
            c.drawRect(skia.Rect.MakeXYWH(-67 + j * 22.6, -318 + i * 19.6, 17, 13), pt("ffd35a" if v < 0.34 else "bfe0ff" if v < 0.5 else "2a4498"))
    c.drawPath(rr(-86, -344, 200, 18, 3), pt("dfe6ff"))
    c.drawPath(rr(-34, -34, 68, 34, 3), pt("1a1a4a"))
    c.drawRect(skia.Rect.MakeLTRB(-27, -28, 27, 0), pt("ffd35a"))
    f = RUBIK(900)
    p = pt("5a2a8e", 1, 9)
    p.setStyle(skia.Paint.kStrokeAndFill_Style)
    text(c, "МЕГАПОЛИС", 10, -356, 36, f, p)
    text(c, "МЕГАПОЛИС", 10, -356, 36, f, pt("ffe9a0"))


def life(c, f, j=0.0):
    """Вся жизнь на чаше: банк, машина, кресло, бутылка. (0, 0) — середина чаши; j — подпрыгивают."""
    with at(c, -52, -6 - 20 * j, 0.90, -2 * j):
        put(c, "tower_s", 240, 420, lambda q: (q.translate(110, 405), small_tower(q)), -110, -405, 3.0)
    with at(c, 112, -8 - 46 * j, 0.29, 5 * j):
        office.throne(c, 0, 0, False)
    with at(c, 26, 2 - 62 * j, 0.46, -7 * j):
        import moscow

        moscow.coupe(c, 0, 0, 1.0, 0.8)
    with at(c, -152, 0 - 34 * j, 1, -10 * j):
        bottle(c)


def bottle(c):
    """Шампанское и бокал. Низ (0, 0)."""
    P = curve([(-20, 0), (-21, -62), (-9, -88), (-8, -126), (8, -126), (9, -88), (21, -62), (20, 0)], True, 0.08)
    obj(c, P, lin(-21, 0, 21, 0, ["4aa06a", "1f6a4e", "0f3a3a"]), rim=[[(-14, -8), (-15, -58), (-6, -84)]], rc="d8ffd0", rw=3)
    c.drawPath(rr(-9, -130, 18, 40, 4), pt("ffd35a"))
    c.drawPath(rr(-19, -52, 38, 28, 2), pt("fff2dc"))
    c.drawRect(skia.Rect.MakeLTRB(-13, -42, 13, -38), pt("d8443c"))


# ------------------------------------------------------------ автомат «Узнай себе цену»
DX, DY, DR = 540, 612, 262


def booth(c):
    """Фон: тёмно-вишнёвый зал с лучом и рядами огней."""
    c.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, 2300), pt(sh=lin(0, 0, 0, H, ["3a0f4e", "7a1f5a", "c23a5a", "5a1a4e"], [0, 0.34, 0.66, 1])))
    for i in range(24):  # лучи
        a = i * pi / 12
        c.drawPath(poly([(DX, DY), (DX + 1900 * cos(a), DY + 1900 * sin(a)), (DX + 1900 * cos(a + pi / 24), DY + 1900 * sin(a + pi / 24))]), pt("ffb06a", 0.13))
    for r, a in ((760, 0.10), (560, 0.13)):
        c.drawCircle(DX, DY, r, pt("ffd98a", a))


def machine(c):
    """Корпус автомата: колонна, вывеска, рамка счётчика, круглая шкала."""
    # колонна
    P = rr(DX - 210, 760, 420, 1500, 30)
    obj(c, P, lin(DX - 210, 0, DX + 210, 0, ["ff7a5e", "d8364a", "8a1440"]), poly([(DX + 70, 700), (DX + 400, 700), (DX + 400, 2300), (DX + 20, 2300)]), "3a0838", 0.30, rim=[[(DX - 196, 800), (DX - 196, 2200)]], rc="ffd0a0", rw=8)
    for x in (DX - 150, DX + 150):
        c.drawRect(skia.Rect.MakeLTRB(x - 6, 800, x + 6, 2300), pt("ffd07a"))
    # голова со счётчиком
    P = rr(70, 96, 940, 268, 46)
    c.drawPath(P, pt("1a0630", 0.45, blur=16))
    obj(c, P, lin(70, 96, 1010, 364, ["ff7a5e", "d8364a", "8a1440"]), poly([(760, 60), (1100, 60), (1100, 400), (660, 400)]), "3a0838", 0.28, rim=[[(100, 128), (140, 106), (900, 106)]], rc="ffe0b0", rw=8)
    c.drawPath(rr(92, 118, 896, 224, 32), pt("ffd07a", 1, 7))
    c.drawPath(rr(118, 206, 844, 122, 16), pt("1a0f34"))
    text(c, "УЗНАЙ СЕБЕ ЦЕНУ", DX, 180, 46, RUBIK(900), pt("fff2dc"), 0.5, 0.10)
    c.drawPath(rr(DX - 130, 356, 260, 40, 6), pt("8a1440"))
    # шкала
    c.drawCircle(DX, DY + 10, DR + 50, pt("1a0630", 0.45, blur=18))
    c.drawCircle(DX, DY, DR + 46, pt(sh=lin(DX - 260, DY - 260, DX + 260, DY + 260, ["ffe9b0", "e8a648", "9a4a2a"])))
    c.drawCircle(DX, DY, DR + 20, pt("7a1238"))
    c.drawCircle(DX, DY, DR, pt(sh=lin(DX - 200, DY - 240, DX + 200, DY + 240, ["fffdf2", "fbeed4", "e6c8b4"])))
    for i in range(0, 61):
        a = math.radians(-130 + 260 * i / 60)
        big = i % 10 == 0
        r0, r1 = DR - 12, DR - (52 if big else 34)
        c.drawLine(DX + r0 * math.sin(a), DY - r0 * math.cos(a), DX + r1 * math.sin(a), DY - r1 * math.cos(a), pt("2a2348", 1 if big else 0.6, 8 if big else 4, cap=False))
        if big:
            text(c, str(i), DX + (DR - 84) * math.sin(a), DY - (DR - 84) * math.cos(a) + 14, 42, RUBIK(800), pt("2a2348"))


def bulbs(c, f, on=1.0):
    """Лампочки по кругу и вокруг счётчика, бегут."""
    n = 26
    for i in range(n):
        a = 2 * pi * i / n
        x, y = DX + (DR + 33) * sin(a), DY - (DR + 33) * cos(a)
        k = 1 if (i + int(f / 5)) % 2 else 0.35
        c.drawCircle(x, y, 11, pt(cmix("a8562e", "fffbe0", k)))
        if k > 0.9:
            glow(c, x, y, 40, "ffd98a", 0.75)


def weigher(c, f, v, k29, cash, year, sink):
    """v — стрелка 0…60, k29 — выросло «29», cash — крутится счётчик, year — «в год», sink — площадка просела."""
    put(c, "booth", 1680, 2600, lambda q: (q.translate(300, 300), booth(q)), -300, -300, 0.5)
    with at(c, 0, 0):
        put(c, "machine", W, 2300, machine, 0, 0, 1.25)
        bulbs(c, f)
        # счётчик
        if cash > 0:
            odo(c, "500 000 €", DX, 300, 112, RUBIK(900), "ffd35a", cash, 5)
        else:
            text(c, "000 000 €", DX, 300, 112, RUBIK(900), pt("5a3a5e"))
        if year > 0:
            with at(c, DX + 344, 372, year, 5):
                obj(c, rr(-124, -36, 248, 72, 12), lin(0, -36, 0, 36, ["ffe48a", "ffb83c"]), line="5a1f3a", lw=6)
                text(c, "В ГОД", 0, 19, 54, RUBIK(900), pt("5a1f3a"))
        # стрелка и «29»
        a = math.radians(-130 + 260 * v / 60)
        with at(c, DX, DY, 1, math.degrees(a)):
            c.drawPath(poly([(-3 + 5, -DR + 18 + 8), (3 + 5, -DR + 18 + 8), (12 + 5, -96 + 8), (-12 + 5, -96 + 8)]), pt("2a1040", 0.28))
            c.drawPath(poly([(-3, -DR + 18), (3, -DR + 18), (13, -92), (-13, -92)]), pt("e0243c"))
        c.drawCircle(DX, DY, 122, pt("2a1840"))
        c.drawCircle(DX, DY, 112, pt(sh=lin(DX - 90, DY - 110, DX + 90, DY + 110, ["ff6a5a", "c22a4a"])))
        s = mix(1.0, 1.12, max(0, 1 - abs(k29 - 0.55) / 0.45)) if 0 < k29 < 1 else 1
        with at(c, DX, DY, s):
            text(c, str(int(round(min(29, v)))) if v < 28.6 else "29", 0, 38, 136, RUBIK(900), pt("fff6dc"))
            text(c, "ЛЕТ", 0, 80, 34, RUBIK(800), pt("ffd98a"), 0.5, 0.06)
        # ты стоишь на площадке
        with at(c, DX, 2330 + sink, 1.98):
            car.stand(c, rim="ffd98a", rim2="ff9a8a")
