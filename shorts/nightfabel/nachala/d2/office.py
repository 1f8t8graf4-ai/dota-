"""Два кабинета в разрезе: стена между ними делит Москву ровно пополам. Мир шириной 3000, пол y = 1560."""
from base import *
import moscow as M
import car, cast

WX = 1080  # середина стены, она же ось высотки
TH = 34  # полтолщины стены
FLOOR = 1560
SILL = 1330  # низ окна


def sky(c):
    """Закат, река, Кремль слева, высотка на оси, Сити справа. 3000 x 1400."""
    c.drawRect(skia.Rect.MakeWH(3000, 1500), pt(sh=lin(0, 0, 0, 1240, ["2b1f6e", "6a2f8e", "c84a86", "ff7a5e", "ffc07a", "ffe9ae"], [0, 0.26, 0.50, 0.70, 0.88, 1])))
    q = rnd(21)
    for _ in range(90):
        c.drawCircle(q.uniform(0, 3000), q.uniform(0, 420), q.uniform(1.6, 3.6), pt("ffeccc", q.uniform(0.3, 0.9)))
    for i in range(46):
        x, y, w = q.uniform(-100, 3000), q.uniform(300, 1080), q.uniform(180, 520)
        col = cmix("ff9ab0", "fff0b8", cl((y - 200) / 900))
        for a, b, k in ((0, 0, 1), (w * 0.2, -15, 0.55), (w * 0.1, 15, 0.7)):
            c.drawPath(rr(x + a, y + b, w * k, 16, 8), pt(col, 0.42))
    for r, a in ((620, 0.13), (470, 0.17), (330, 0.24), (210, 0.55)):  # солнце за высоткой
        c.drawCircle(WX, 960, r, pt("fff0b0", a))
    c.drawCircle(WX, 960, 210, pt(sh=lin(0, 760, 0, 1170, ["fff8d0", "ffd070"])))

    def row(sd, h0, h1, y, dk, lt, lit):
        q = rnd(sd)
        x = -40
        while x < 3040:
            w, h = q.uniform(60, 130), q.uniform(h0, h1)
            c.drawRect(skia.Rect.MakeLTRB(x, y - h, x + w - 5, 1500), pt(sh=lin(0, y - h, 0, y + 140, [dk, cmix(dk, "ff9a7a", 0.35)])))
            c.drawRect(skia.Rect.MakeLTRB(x if x < WX else x + w - 13, y - h, x + 8 if x < WX else x + w - 5, 1500), pt(lt, 0.0))
            c.drawRect(skia.Rect.MakeLTRB(x + w - 13 if x < WX else x, y - h, x + w - 5 if x < WX else x + 8, 1500), pt(lt, 0.7))
            for yy in np.arange(y - h + 16, y + 120, 26):
                for xx in np.arange(x + 14, x + w - 24, 21):
                    if q.random() < lit:
                        c.drawRect(skia.Rect.MakeXYWH(xx, yy, 11, 14), pt("ffe08a", 0.9))
            x += w

    row(3, 90, 260, 1120, "b0528c", "ffc08a", 0.10)
    # Сити вдали справа
    with at(c, 2380, 1200, 1.42):
        M.siti(c)
    with at(c, 520, 1232, 1.36):
        M.kremlin(c)
    row(5, 40, 130, 1210, "7a3a86", "ffb07a", 0.22)
    # высотка ровно на оси стены
    with at(c, WX, 1290, 0.80):
        glow(c, 0, -760, 1000, "ffe0a0", 0.35)
        M.vysotka(c)
    row(8, 26, 84, 1290, "4a2468", "ff9a7a", 0.30)
    # река
    c.drawRect(skia.Rect.MakeLTRB(0, 1290, 3000, 1500), pt(sh=lin(0, 1290, 0, 1500, ["ff9a7a", "a04a86", "4a2a72"])))
    for i in range(60):
        x, y, w = q.uniform(0, 3000), q.uniform(1300, 1480), q.uniform(30, 160)
        c.drawPath(rr(x, y, w, 5, 2), pt("ffe0b0", 0.5))


def frame_(c, x0, x1, y0, y1, n, a, b):
    """Переплёт окна: n створок."""
    for i in range(n + 1):
        x = mix(x0, x1, i / n)
        c.drawRect(skia.Rect.MakeLTRB(x - 9, y0, x + 9, y1), pt(a))
        c.drawRect(skia.Rect.MakeLTRB(x + 3, y0, x + 9, y1), pt(b))
    c.drawRect(skia.Rect.MakeLTRB(x0 - 9, y0 - 8, x1 + 9, y0 + 12), pt(a))
    c.drawRect(skia.Rect.MakeLTRB(x0 - 9, y1 - 6, x1 + 9, y1 + 26), pt(a))
    c.drawRect(skia.Rect.MakeLTRB(x0 - 9, y1 + 14, x1 + 9, y1 + 26), pt(b))


def mine(c):
    """Твой кабинет: узкий, стол, монитор, стопки дел, лампа. x 0…WX."""
    x1 = WX - TH
    c.drawRect(skia.Rect.MakeLTRB(-400, -420, x1, 250), pt(sh=lin(0, -420, 0, 250, ["1f6a74", "3aa5a0"])))
    c.drawRect(skia.Rect.MakeLTRB(-400, -420, x1, -130), pt(sh=lin(0, -420, 0, -130, ["17505e", "26787e"])))
    c.drawRect(skia.Rect.MakeLTRB(-400, -138, x1, -124), pt("8fe0d0", 0.55))
    for i in range(3):  # плоские лампы
        c.drawPath(poly([(90 + i * 350, -250), (330 + i * 350, -250), (350 + i * 350, -190), (70 + i * 350, -190)]), pt("fffbe6"))
        c.drawPath(poly([(70 + i * 350, -190), (350 + i * 350, -190), (430 + i * 350, 250), (-10 + i * 350, 250)]), pt("ffffff", 0.10))
    # часы и кондиционер
    c.drawCircle(250, 56, 78, pt("15404e"))
    c.drawCircle(250, 52, 74, pt("fff6ea"))
    for i in range(12):
        a = i * pi / 6
        c.drawLine(250 + 58 * cos(a), 52 + 58 * sin(a), 250 + 66 * cos(a), 52 + 66 * sin(a), pt("24305c", 1, 6))
    c.drawLine(250, 52, 250, 8, pt("24305c", 1, 8))
    c.drawLine(250, 52, 284, 72, pt("24305c", 1, 8))
    c.drawCircle(250, 52, 8, pt("e0503c"))
    obj(c, rr(640, -4, 330, 116, 18), lin(0, -4, 0, 112, ["ffffff", "cfe0e6"]), rim=[[(660, 4), (950, 4)]])
    for i in range(3):
        c.drawPath(rr(664, 64 + i * 13, 282, 6, 3), pt("7a9aa8", 0.8))
    c.drawCircle(936, 34, 7, pt("3fd08a"))
    c.drawRect(skia.Rect.MakeLTRB(-400, 234, x1, 250), pt("1c5a66", 0.5))
    c.drawRect(skia.Rect.MakeLTRB(-400, SILL + 20, x1, FLOOR), pt(sh=lin(0, SILL, 0, FLOOR, ["2f9a98", "1c6470"])))
    c.drawRect(skia.Rect.MakeLTRB(-400, FLOOR - 26, x1, FLOOR), pt("fff0dc"))
    c.drawRect(skia.Rect.MakeLTRB(-400, FLOOR, x1, 2300), pt(sh=lin(0, FLOOR, 0, 2100, ["c87a4a", "7a3c3c"])))
    for i in range(9):
        c.drawLine(-400, FLOOR + 30 + i * i * 7, x1, FLOOR + 30 + i * i * 7, pt("5a2430", 0.35, 4))


def desk(c):
    """Стол в твоём кабинете: монитор, дела, кружка. (0, 0) — левый край столешницы, длина 470."""
    c.drawPath(ell(230, 300, 290, 24), pt("2a0f24", 0.4, blur=10))
    for x in (24, 410):
        c.drawPath(rr(x, 20, 36, 280, 4), pt("5a3040"))
    obj(c, rr(-20, 0, 510, 34, 6), lin(0, 0, 0, 34, ["f0b070", "b06a44"]), rim=[[(-12, 5), (482, 5)]])
    c.drawPath(rr(230, 34, 150, 170, 4), pt("8a4a3c"))
    for i in range(2):
        c.drawPath(rr(242, 46 + i * 78, 126, 66, 3), pt("c07a50"))
        c.drawPath(rr(288, 72 + i * 78, 34, 9, 4), pt("5a2a2c"))
    c.drawPath(rr(94, -62, 26, 62, 3), pt("2a2f4a"))
    c.drawPath(rr(60, -8, 94, 10, 4), pt("2a2f4a"))
    obj(c, rr(6, -214, 202, 156, 10), lin(6, -214, 208, -58, ["3a4270", "1e2344"]))
    c.drawPath(rr(18, -202, 178, 122, 4), pt(sh=lin(18, -202, 196, -80, ["7ad0e8", "3a7ac0"])))
    c.drawPath(curve([(30, -110), (70, -132), (110, -124), (150, -160), (184, -178)], k=0.05), pt("ffffff", 1, 7))
    for i in range(7):
        c.drawPath(rr(262 + (i * 7) % 11, -18 - i * 17, 150, 16, 3), pt(("e0503c", "fff0dc", "2fa08a", "fff0dc", "ffc23c", "fff0dc", "4a70c0")[i]))
        c.drawRect(skia.Rect.MakeXYWH(268 + (i * 7) % 11, -8 - i * 17, 138, 4), pt("5a2430", 0.35))
    c.drawPath(rr(436, -46, 38, 46, 7), pt("ffffff"))
    c.drawPath(curve([(472, -36), (490, -28), (472, -12)]), pt("ffffff", 1, 7))


def boss(c):
    """Кабинет шефа: дерево, колонны, люстра, ковёр. x WX…2960."""
    x0 = WX + TH
    c.drawRect(skia.Rect.MakeLTRB(x0, -420, 3300, 250), pt(sh=lin(0, -420, 0, 250, ["5a1438", "b03a4a"])))
    c.drawRect(skia.Rect.MakeLTRB(x0, -420, 3300, -130), pt(sh=lin(0, -420, 0, -130, ["4a1034", "7a2040"])))
    c.drawRect(skia.Rect.MakeLTRB(x0, -146, 3300, -116), pt(sh=lin(0, -146, 0, -116, ["ffe9b0", "c8863c"])))
    for i in range(5):  # лепные рамки
        c.drawPath(rr(x0 + 60 + i * 380, -70, 320, 206, 10), pt("ffcf7a", 0.75, 8))
    c.drawRect(skia.Rect.MakeLTRB(x0, 176, 3300, 250), pt(sh=lin(0, 176, 0, 250, ["ffd98a", "c8863c"])))
    for i in range(60):
        c.drawPath(ell(x0 + 24 + i * 44, 214, 13, 20), pt("fff0c0" if i % 2 else "a8642c"))
    c.drawRect(skia.Rect.MakeLTRB(x0, SILL + 20, 3300, FLOOR), pt(sh=lin(0, SILL, 0, FLOOR, ["9a4a34", "5e2830"])))
    for i in range(14):
        c.drawPath(rr(x0 + 26 + i * 176, SILL + 56, 140, 120, 4), pt("c8703f", 1, 7))
    c.drawRect(skia.Rect.MakeLTRB(x0, FLOOR - 26, 3300, FLOOR), pt("ffcf7a"))
    c.drawRect(skia.Rect.MakeLTRB(x0, FLOOR, 3300, 2300), pt(sh=lin(0, FLOOR, 0, 2100, ["8a3040", "4a1836"])))
    # ковёр
    c.drawPath(poly([(x0 + 160, FLOOR + 70), (2560, FLOOR + 70), (2760, 2100), (x0 + 20, 2100)]), pt("c23a4a"))
    c.drawPath(poly([(x0 + 200, FLOOR + 92), (2520, FLOOR + 92), (2700, 2100), (x0 + 70, 2100)]), pt("ffd07a", 1, 9))


def chandelier(c, f):
    """Хрустальная люстра. (0, 0) — крепление на потолке."""
    glow(c, 0, 330, 330, "ffd98a", 0.45)
    c.drawLine(0, -300, 0, 250, pt("ffd98a", 1, 9))
    for y in range(-280, 240, 34):
        c.drawPath(ell(0, y, 9, 14), pt("a8642c", 1, 5))
    for w, y in ((210, 330), (128, 236)):
        c.drawPath(curve([(-w, y - 26), (-w * 0.7, y + 40), (0, y + 62), (w * 0.7, y + 40), (w, y - 26)]), pt("8a4a24", 1, 20))
        c.drawPath(curve([(-w, y - 26), (-w * 0.7, y + 40), (0, y + 62), (w * 0.7, y + 40), (w, y - 26)]), pt("ffd070", 1, 12))
        n = 7 if w > 200 else 5
        for i in range(n):
            u = -1 + 2 * i / (n - 1)
            x, yy = w * u, y - 26 + 88 * (1 - abs(u) ** 2.2)
            c.drawPath(rr(x - 8, yy - 62, 16, 60, 4), pt("fff6e0"))
            c.drawPath(curve([(x - 10, yy - 66), (x, yy - 104), (x + 10, yy - 66), (x, yy - 58)], True), pt("fff3b0"))
            glow(c, x, yy - 80, 54, "ffe08a", 0.8)
            for j in range(3):
                h = yy + 14 + j * 25
                s = 0.6 + 0.4 * sin(f * 0.16 + i * 1.7 + j)
                c.drawPath(poly([(x, h), (x + 7, h + 10), (x, h + 23), (x - 7, h + 10)]), pt(cmix("a8d0ff", "ffffff", s)))
    c.drawCircle(0, 410, 22, pt("ffd070"))
    c.drawPath(poly([(0, 430), (13, 452), (0, 486), (-13, 452)]), pt("e8f4ff"))


def curtain(c, x, w, k, y0=236, y1=FLOOR + 8, a="d83a4a", b="8a1434", flip=False):
    """Тяжёлая штора; k — собрана к краю."""
    n = 13
    ww = mix(w, w * 0.20, k)
    for i in range(n):
        u0, u1 = i / n, (i + 1) / n
        X0 = x + (w - ww if flip else 0) + ww * u0
        X1 = x + (w - ww if flip else 0) + ww * u1
        P = curve([(X0, y0), (X1, y0), (X1 + 6 * sin(i), (y0 + y1) / 2), (X1, y1), ((X0 + X1) / 2, y1 + 12), (X0, y1), (X0 + 6 * sin(i - 1), (y0 + y1) / 2)], True, 0.05)
        c.drawPath(P, pt(sh=lin(X0, 0, X1, 0, [cmix(a, "ff9a7a", 0.35), a, b])))
    c.drawPath(rr(x + (w - ww if flip else 0) - 10, y0 - 18, ww + 20, 34, 12), pt("ffd07a"))


def throne(c, f, puff=1.0, boss=True):
    """Кресло шефа спинкой к нам, над ним седая макушка, рядом дым сигары. (0, 0) — пол."""
    c.drawPath(ell(0, 0, 290, 34), pt("200818", 0.55, blur=12))
    for a in (-200, -96, 96, 200):
        c.drawPath(poly([(-12, -96), (12, -96), (a + 14, -14), (a - 14, -14)]), pt("c8863c"))
        c.drawCircle(a, -14, 20, pt("1a0c20"))
    c.drawRect(skia.Rect.MakeLTRB(-18, -170, 18, -90), pt("8a5a34"))
    # голова шефа над спинкой
    if boss:
        with at(c, 0, -1104 + 4 * sin(f * 0.07), 0.80):
            car.nape(c, "grey", "ffe9c0", "ffb07a")
    # подлокотники и рука с сигарой
    for g in (-1, 1):
        obj(c, rr(g * 236 - 38, -420, 76, 190, 30), lin(g * 236 - 38, 0, g * 236 + 38, 0, ["3a2a4a", "150c20"]), rim=[[(g * 236 - 30, -396), (g * 236 - 10, -412), (g * 236 + 20, -412)]], rc="ff9a7a", rw=5)
    # рукав, кисть и сигара на правом подлокотнике
    if boss:
        c.drawPath(curve([(170, -500), (236, -486), (300, -456), (306, -424), (252, -412), (170, -416)], True), pt(sh=lin(200, 0, 310, 0, ["34406e", "1a2046"])))
        c.drawPath(rr(292, -458, 18, 40, 6), pt("fff4e6"))
        c.drawPath(curve([(304, -454), (336, -460), (360, -444), (358, -424), (330, -416), (304, -420)], True), pt(sh=lin(300, -460, 360, -416, ["ffcfa6", "d08a68"])))
        with at(c, 352, -452, 1, -28):
            c.drawPath(rr(-6, -9, 86, 18, 8), pt(sh=lin(0, -9, 0, 9, ["a8623c", "6a3424"])))
            c.drawRect(skia.Rect.MakeXYWH(12, -9, 12, 18), pt("ffd07a"))
            c.drawPath(rr(72, -9, 14, 18, 6), pt("ff7a3a"))
            glow(c, 80, 0, 46, "ff8a3a", 0.7)
    B = curve([(-206, -170), (-226, -420), (-206, -640), (-120, -704), (0, -716), (120, -704), (206, -640), (226, -420), (206, -170), (0, -150)], True, 0.13)
    obj(c, B, lin(-226, -640, 226, -200, ["4a3458", "241530", "120a1c"]), rim=[[(-214, -430), (-196, -632), (-116, -692), (0, -704)]], rc="ffb07a", rw=9)
    with clip(c, B):
        for i in range(5):
            for j in range(4):
                x, yy = -150 + j * 100 + (50 if i % 2 else 0) - 25, -610 + i * 92
                for g in (-1, 1):
                    c.drawLine(x, yy, x + g * 50, yy + 92, pt("0a0512", 0.8, 7))
                    c.drawLine(x, yy - 5, x + g * 50, yy + 87, pt("8a6a98", 0.35, 3))
                c.drawCircle(x, yy, 9, pt("d8a050"))
                c.drawCircle(x - 2, yy - 3, 3.5, pt("fff0c0"))
    for i in range(6):
        u = (f * 0.012 + i / 6) % 1
        c.drawPath(ell(424 + 26 * sin(u * 6 + i), -500 - 330 * u, 14 + 46 * u, 10 + 34 * u), pt("fff4e6", 0.34 * (1 - u) * puff, blur=6))


def wall(c):
    """Стена между кабинетами в разрезе."""
    x0, x1 = WX - TH, WX + TH
    c.drawRect(skia.Rect.MakeLTRB(x0 - 46, -900, x0, 2300), pt("1a0c34", 0.16))
    c.drawRect(skia.Rect.MakeLTRB(x1, -900, x1 + 60, 2300), pt("1a0c34", 0.26))
    c.drawRect(skia.Rect.MakeLTRB(x0, -900, x1, 2300), pt(sh=lin(x0, 0, x1, 0, ["fff4e0", "e8cfc0"])))
    for i in range(96):  # кирпич в срезе
        y = -906 + i * 34
        c.drawRect(skia.Rect.MakeLTRB(x0 + 12, y, x1 - 12, y + 28), pt(("d9705a", "c85a50")[i % 2]))
        c.drawRect(skia.Rect.MakeLTRB(x0 + (28 if i % 2 else 40), y, x0 + (33 if i % 2 else 45), y + 28), pt("fff0dc"))
    c.drawRect(skia.Rect.MakeLTRB(x0, -900, x0 + 7, 2300), pt("2fa09a"))
    c.drawRect(skia.Rect.MakeLTRB(x1 - 7, -900, x1, 2300), pt("a83044"))


def both(c, f, cam, blind, drape):
    """cam = (x, y, размер). blind — твоя штора поднята, drape — шторы шефа раздвинуты."""
    x, y, z = cam
    c.save()
    c.translate(W / 2, 960)
    c.scale(z, z)
    c.translate(-x, -y)
    # город за окнами, чуть отстаёт от комнаты
    px = 0.0
    with clip(c, skia.Rect.MakeLTRB(-400, 230, 3300, SILL + 30), False):
        put(c, "osky", 3000, 1500, lambda q: sky(q), px, 0, 1.0)
        c.drawRect(skia.Rect.MakeLTRB(-400, 0, 2, 1500), pt("6a2f8e"))
    c.drawRect(skia.Rect.MakeLTRB(-400, -900, WX, -410), pt("17505e"))
    c.drawRect(skia.Rect.MakeLTRB(WX, -900, 3300, -410), pt("4a1034"))
    put(c, "mine", 1500, 2720, lambda q: (q.translate(400, 420), mine(q)), -400, -420, 0.8)
    put(c, "boss", 2300, 2720, lambda q: (q.translate(-WX, 420), boss(q)), WX, -420, 0.8)
    frame_(c, 20, WX - TH - 12, 250, SILL, 3, "fff6ea", "d8c0c0")
    frame_(c, WX + TH + 12, 2940, 250, SILL, 4, "ffd98a", "a8642c")
    # рулонная штора
    if blind < 1:
        yb = mix(SILL + 8, 262, blind)
        c.drawRect(skia.Rect.MakeLTRB(24, 252, WX - TH - 16, yb), pt(sh=lin(0, 252, 0, yb, ["fff2dc", "f0d8c0"])))
        for i in range(int((yb - 252) / 60) + 1):
            c.drawLine(24, yb - i * 60, WX - TH - 16, yb - i * 60, pt("c8a08a", 0.35, 3))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(24, 252, WX - TH - 16, yb))
        c.drawRect(skia.Rect.MakeLTRB(24, 252, WX - TH - 16, yb), pt(sh=rad(1000, 960, 900, [C("ffb060", 0.55), C("ff9a7a", 0.0)])))
        for i in range(1, 3):  # тени переплёта
            x = mix(20, WX - TH - 12, i / 3)
            c.drawRect(skia.Rect.MakeLTRB(x - 12, 252, x + 12, yb), pt("a8604e", 0.20, blur=5))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(24, yb - 16, WX - TH - 16, yb), pt("c8906a"))
        c.drawCircle((WX - TH) / 2, yb + 22, 10, pt("e0503c"))
    c.drawPath(rr(8, 232, WX - TH - 16, 34, 14), pt("fff6ea"))
    # штора шефа уезжает от стены вправо
    curtain(c, WX + TH + 6, 1830, drape, flip=True)
    c.drawRect(skia.Rect.MakeLTRB(WX + TH, 206, 3300, 236), pt("ffd07a"))
    with at(c, 1580, -130, 0.92):
        chandelier(c, f)
    wall(c)
    # мебель и люди
    with at(c, 650, FLOOR + 40, 0.80):
        desk_y = -296
        c.translate(0, desk_y)
        put(c, "desk", 640, 620, lambda q: (q.translate(60, 260), desk(q)), -60, -260, 1.4)
    with at(c, 462, FLOOR + 74, 1.06):
        car.stand(c)
    with at(c, 1590, FLOOR + 90, 0.98):
        c.scale(-1, 1)
        throne(c, f)
    c.restore()
