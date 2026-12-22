"""«А в банке у тебя было несколько недель и целый кредитный отдел»."""
from kit import *
import s1

# ------------------------------------------------------------ город за окном
SKY = {0: ["2f9fd0", "8fd6e6", "ffeec2"], 1: ["0a1238", "24377e", "6a64b4"]}


def glass(c, p, a, b, n, x0, x1, step_=16, lit=0.32, seed=1):
    """Башня: стекло, рёбра, ночные окна."""
    y0 = p.getBounds().top()
    c.drawPath(p, pt(sh=lin(x0, 0, x1, 0, [a, b])))
    with clip(c, p):
        c.drawPath(poly([(mix(x0, x1, 0.62), y0 - 10), (x1 + 80, y0 - 10), (x1 + 80, 20), (mix(x0, x1, 0.62), 20)]), pt("10204a", 0.30))
        for i in range(int((x1 - x0) / step_) + 3):
            x = x0 - 10 + i * step_
            c.drawLine(x, y0, x, 0, pt("ffffff", 0.16, 2))
        if n:
            q = rnd(seed, 3)
            y = y0 + 16
            while y < -8:
                for i in range(int((x1 - x0) / step_) + 2):
                    if q.random() < lit:
                        c.drawRect(skia.Rect.MakeXYWH(x0 - 8 + i * step_, y, step_ - 6, 9), pt("ffd978" if q.random() < 0.8 else "fff6cf", q.uniform(0.6, 1)))
                y += 21
        else:
            for k in range(3):
                x = mix(x0, x1, 0.1 + 0.3 * k)
                c.drawPath(poly([(x, 0), (x + 24, 0), (x + 190, y0), (x + 166, y0)]), pt("ffffff", 0.20))


def sky(c, n):
    c.drawRect(skia.Rect.MakeLTRB(-700, -1300, 700, 260), pt(sh=lin(0, -1250, 0, 0, SKY[n])))
    if n:
        q = rnd(9)
        for _ in range(90):
            c.drawCircle(q.uniform(-690, 690), q.uniform(-1290, -320), q.uniform(1.5, 4), pt("e6eeff", q.uniform(0.4, 1)))


def city(c, n):
    """Москва-Сити; земля y = 0, x от -640 до 640. n — ночь."""
    q = rnd(21)
    far = "3b4c96" if n else "8cc3dc"
    for i in range(26):
        w, h = q.uniform(44, 80), q.uniform(70, 250)
        x = -690 + i * 54
        c.drawRect(skia.Rect.MakeXYWH(x, -h, w, h), pt(far))
        if n:
            for _ in range(6):
                c.drawRect(skia.Rect.MakeXYWH(x + q.uniform(4, w - 12), -h + q.uniform(8, h * 0.8), 7, 7), pt("ffd978", 0.8))
    A = lambda d, e: e if n else d
    # ОКО
    glass(c, poly([(-560, 0), (-560, -560), (-500, -690), (-436, -610), (-436, 0)]), A("b9e6f2", "3a57a6"), A("5aa4cc", "1c2c68"), n, -560, -436, seed=1)
    glass(c, poly([(-430, 0), (-430, -400), (-352, -470), (-352, 0)]), A("9ad4ea", "324c98"), A("4a94c0", "1a2860"), n, -430, -352, seed=2)
    # «Эволюция»: витая
    L = [(-330 + 26 * sin(i * 0.42), -i * 40) for i in range(14)]
    R = [(-232 + 26 * sin(i * 0.42 + 0.9), -i * 40) for i in range(14)]
    e = poly(L + R[::-1])
    glass(c, e, A("d6f2f6", "5472c0"), A("7ab8d6", "24387c"), n, -356, -206, seed=3)
    with clip(c, e):
        for i in range(16):
            c.drawPath(curve([(-370, -i * 40 + 20), (-280, -i * 40 - 6), (-190, -i * 40 + 14)]), pt("ffffff", 0.45, 4))
    # «Федерация»: два паруса и шпиль
    c.drawLine(66, 0, 66, -960, pt(A("6fa9c8", "2a3f86"), 1, 13, cap=False))
    w = skia.Path()
    w.moveTo(-84, 0); w.lineTo(-84, -470); w.cubicTo(-40, -640, 20, -680, 56, -700); w.lineTo(56, 0); w.close()
    glass(c, w, A("a6dcef", "3f5fb4"), A("4f9cc8", "1c2f72"), n, -84, 56, seed=4)
    w = skia.Path()
    w.moveTo(76, 0); w.lineTo(76, -900); w.cubicTo(160, -860, 226, -700, 230, -480); w.lineTo(230, 0); w.close()
    glass(c, w, A("c6ecf6", "4c6ec4"), A("56a4ce", "1f337a"), n, 76, 230, seed=5)
    # «Меркурий»: медная, уступами
    glass(c, poly([(262, 0), (262, -520), (292, -560), (292, -640), (330, -720), (372, -690), (372, 0)]), A("ffcf94", "a8683c"), A("d0803e", "5a3040"), n, 262, 372, seed=6)
    glass(c, poly([(392, 0), (392, -430), (478, -430), (478, -470), (560, -470), (560, 0)]), A("e6f0f2", "56689e"), A("9ab8c6", "27346a"), n, 392, 560, seed=7)
    # набережная
    c.drawRect(skia.Rect.MakeLTRB(-700, -52, 700, 0), pt(A("4d8a8e", "141f4c")))
    for i in range(44):
        c.drawPath(ell(-690 + i * 33, -52, 24, 20), pt(A("5f9e78", "1a2a58")))
    c.drawRect(skia.Rect.MakeLTRB(-700, 0, 700, 260), pt(sh=lin(0, 0, 0, 240, [A("7cc6d6", "1c2c68"), A("bfe6e2", "3a4a98")])))
    for i in range(24):
        x, y = q.uniform(-680, 680), q.uniform(10, 120)
        c.drawLine(x, y, x + q.uniform(40, 120), y, pt(A("ffffff", "ffd978"), 0.5, 5))


WD = ("ВОСКРЕСЕНЬЕ", "ПОНЕДЕЛЬНИК", "ВТОРНИК", "СРЕДА", "ЧЕТВЕРГ", "ПЯТНИЦА", "СУББОТА")  # 1 апреля 2012 — воскресенье
CW, CH = 560, 560


def leaf(c, d):
    """Листок отрывного календаря; верхний край в y = 0."""
    P = rr(-CW / 2, 0, CW, CH, 8)
    red = (d - 1) % 7 in (0, 6)
    c.drawPath(P, pt(sh=lin(-CW / 2, 0, CW / 2, CH, ["fffdf5", "f3e6d6"])))
    k = "d8323c" if red else "24305c"
    text(c, "АПРЕЛЬ 2012", 0, 74, 46, RUBIK(700), pt("8a7f94"), 0.5, 0.05)
    text(c, str(d), 0, 412, 380, RUSSO(), pt(k))
    text(c, WD[(d - 1) % 7], 0, 502, 50, RUBIK(800), pt(k), 0.5, 0.04)
    c.drawPath(P, pt("c9b6ae", 1, 3))


def cup(c, x, y, s, f, seed=0):
    with at(c, x, y, s):
        c.drawPath(ell(12, 2, 84, 14), pt("1a0c20", 0.45))
        B = poly([(-66, -176), (66, -176), (50, 0), (-50, 0)])
        obj(c, B, lin(-66, 0, 66, 0, ["fff8ea", "f0dcc4"]), poly([(20, -180), (90, -180), (90, 10), (14, 10)]), "9a4a5a", 0.40)
        with clip(c, B):
            c.drawPath(poly([(-80, -128), (80, -128), (80, -48), (-80, -48)]), pt("1f7a6d"))
            c.drawPath(poly([(20, -128), (90, -128), (90, -48), (17, -48)]), pt("0c3f48", 0.5))
        c.drawPath(curve([(-24, -68), (-24, -106), (0, -84), (24, -106), (24, -68)], k=0.02), pt("ffffff", 1, 8))
        obj(c, rr(-74, -196, 148, 24, 9), lin(-74, 0, 74, 0, ["5a3a40", "2c1826"]), rim=[[(-62, -190), (40, -190)]], rc="c98a7a", rw=4)
        obj(c, rr(-60, -212, 120, 20, 8), lin(-60, 0, 60, 0, ["6d464a", "341d2a"]))
        c.drawPath(curve([(-56, -160), (-44, -20)]), pt("ffffff", 0.9, 5))
        for i in range(2):
            a = (f * 0.045 + 0.5 * i + seed * 0.3) % 1
            y0 = -222 - 120 * a
            c.drawPath(curve([(-14 + 30 * i + 12 * sin(a * 9 + i), y0), (-6 + 30 * i - 12 * sin(a * 9 + 1 + i), y0 - 34), (-14 + 30 * i + 12 * sin(a * 9 + 2 + i), y0 - 66)]), pt("ffffff", 0.55 * sin(pi * a), 9))


def note(c, x, y, s, r, lines, col="ffe04a"):
    with at(c, x, y, s, r):
        c.drawPath(rr(-86, -80, 184, 184, 3), pt("120a24", 0.35, blur=9))
        P = poly([(-92, -92), (92, -92), (92, 62), (62, 92), (-92, 92)])
        obj(c, P, lin(-92, -92, 92, 92, [cmix(col, "ffffff", 0.35), col]))
        c.drawPath(poly([(92, 62), (62, 92), (60, 58)]), pt(cmix(col, "a04a2a", 0.45)))
        for i, t in enumerate(lines):
            text(c, t, 0, (12 if len(lines) == 1 else -12) + i * 50, 58 if len(lines) == 1 else 50, HAND(), pt("5a2430"))


def frame(c, n, f):
    """Окно банка: рама та же, что у окошка домика."""
    k = 1060 / 62
    w = 7 * k
    x0, x1, y0, y1 = 540 - 31 * k, 540 + 31 * k, 960 - 55 * k, 1236
    for a in ((x0, y0, x1, y0), (x0, y0, x0, y1), (x1, y0, x1, y1)):
        c.drawLine(*a, pt("f4f2f6", 1, w, cap=False))
    for a in ((540, y0, 540, y1), (x0, 960 - 14 * k, x1, 960 - 14 * k)):
        c.drawLine(*a, pt("f4f2f6", 1, 4.4 * k, cap=False))
        d = (30, 0) if a[0] == a[2] else (0, 30)
        c.drawLine(a[0] + d[0], a[1] + d[1], a[2] + d[0], a[3] + d[1], pt("8f8fb4", 0.75, 15, cap=False))
    c.drawLine(x0 + w / 2, y0, x0 + w / 2, y1, pt("8f8fb4", 0.7, 12, cap=False))
    c.drawLine(x0, y0 + w / 2, x1, y0 + w / 2, pt("8f8fb4", 0.7, 12, cap=False))
    c.drawRect(skia.Rect.MakeWH(W, H), pt("1a1a5a", 0.26 * n))


PG0, PGD = 286.0, 3.35  # когда слетает первый листок и через сколько следующий


def weeks(c, f):
    z = 1.0 + 0.10 * (1 - out(f, 283, 291, 3)) + 0.05 * io_(f, 290, 364)
    c.save()
    c.translate(540, 900)
    c.scale(z, z)
    c.translate(-540, -900)
    ph = (f - 283) / 20.4
    n = 0.5 - 0.5 * cos(2 * pi * ph)
    n = io_(n, 0.22, 0.78)
    gy = 1070
    def town(key, fn):
        with at(c, 540, gy, 0.98):
            for i, a in ((0, 1.0), (1, n)):
                if a > 0.01:
                    p = skia.Paint(AntiAlias=True)
                    p.setAlphaf(a)
                    c.drawImage(cached(f"{key}{i}", 1400, 1560, lambda q: (q.translate(700, 1300), fn(q, i))), -700, -1300, SAMP, p)

    town("sky", sky)
    # солнце и луна идут за башнями
    for i in range(int(ph) - 1, int(ph) + 2):
        for s, o in ((0, -0.25), (1, 0.25)):
            u = (ph - i - o) / 0.5
            if 0 < u < 1:
                x, y = mix(-120, 1200, u), 660 - 560 * sin(pi * u)
                if s == 0:
                    for r, a in ((150, 0.18), (108, 0.3)):
                        c.drawCircle(x, y, r, pt("fff3c0", a))
                    c.drawCircle(x, y, 70, pt("fffbe0"))
                else:
                    c.drawCircle(x, y, 96, pt("cfe0ff", 0.16))
                    c.drawCircle(x, y, 56, pt("f4f8ff"))
                    c.drawCircle(x + 15, y + 9, 44, pt("cbd9f6"))
    town("city", city)
    y = 1 - io_(f, 283.5, 288)
    if y > 0:
        c.drawRect(skia.Rect.MakeLTRB(-60, -60, W + 60, H + 60), pt(sh=lin(0, 0, 0, 1700, ["ffe89a", "ffb648"]), a=y))
    frame(c, n, f)
    # записки на стекле
    N = [(170, 330, -8, ["проверить", "залог!"], "ffe04a"), (905, 560, 7, ["залог!!"], "ff9ac0"), (150, 760, 6, ["участок", "№ 2 ?"], "8fe0ff"), (930, 250, -6, ["съездить", "на место"], "ffe04a"), (915, 830, -9, ["танк?!"], "b8f08a"), (175, 545, 9, ["ПОТОМ"], "ff9ac0")]
    for i, (x, y, r, t, col) in enumerate(N):
        a = 290 + 11.5 * i
        if f > a:
            note(c, x, y, 1.02 * back(f, a, a + 4, 3), r + 10 * spring(f, a + 2, 0.9, 0.3), t, col)
    # стол
    up = 760 * (1 - back(f, 282.2, 287, 1.0))
    c.save()
    c.translate(0, up)
    T = poly([(-200, 1216), (W + 200, 1216), (W + 500, 2200), (-500, 2200)])
    c.drawPath(T, pt(sh=lin(0, 1216, 0, 1950, ["c07a4a", "93503a", "5a2a34"])))
    with clip(c, T):
        for i in range(9):
            y = 1240 + i * i * 9 + i * 22
            c.drawPath(curve([(-200, y), (260, y + 10), (760, y - 8), (W + 200, y + 6)]), pt("e8a468", 0.34, 4 + i * 0.7))
        c.drawPath(poly([(200 + 90 * sin(ph * 6), 1216), (520 + 90 * sin(ph * 6), 1216), (380 + 240 * sin(ph * 6), 2100), (-260 + 240 * sin(ph * 6), 2100)]), pt("ffe6b0", 0.20 * (1 - n)))
        c.drawRect(skia.Rect.MakeWH(W, 2200), pt("1a1050", 0.34 * n))
    c.drawLine(-200, 1217, W + 200, 1217, pt("ffd6a0", 0.95, 7))
    c.restore()
    # календарь на подставке: падает на стол сверху
    cx, cy = 540, 562 - 1300 * (1 - out(f, 281.5, 287, 1.6))
    hop = spring(f, 287, 1.2, 0.35)
    d = max(0, min(23, int((f - PG0) / PGD) + 1)) if f >= PG0 else 0
    j = 5 * sin(f * 2.1) if PG0 < f < PG0 + 23 * PGD else 0
    with at(c, cx, cy - 16 * abs(hop) * (f > 288), 1.0, 0.4 * j - 1.6 * hop):
        c.drawPath(poly([(-300, 640), (300, 640), (350, 690), (-250, 690)]), pt("1a0c20", 0.45))
        obj(c, rr(-318, -78, 636, 740, 22), lin(-318, 0, 318, 0, ["2fa08c", "1a6a68"]), rr(140, -78, 200, 740, 0), "0a3440", 0.45, rim=[[(-300, -58), (-300, 640)]], rc="b8ffe6", rw=6)
        for i in range(4):
            c.drawPath(rr(-CW / 2 + 5 * i, 6 + 7 * i, CW, CH, 8), pt("e2d2c6" if i % 2 else "f6eadc"))
            c.drawPath(rr(-CW / 2 + 5 * i, 6 + 7 * i, CW, CH, 8), pt("b9a49c", 0.8, 2))
        leaf(c, d + 1)
        c.drawRect(skia.Rect.MakeLTRB(-CW / 2, 0, CW / 2, 26), pt("2a1a3a", 0.28))
        obj(c, rr(-306, -62, 612, 74, 12), lin(0, -62, 0, 12, ["ff5a4a", "c4263c"]), rr(-306, -14, 612, 30, 0), "6a1236", 0.45, rim=[[(-290, -54), (290, -54)]], rc="ffc0a0", rw=5)
        for x in (-200, 200):
            c.drawCircle(x, -26, 15, pt("7a1a34"))
            c.drawCircle(x - 3, -29, 10, pt("ffe0b0"))
        text(c, "МЕГАПОЛИС", 0, -10, 40, RUBIK(800), pt("ffffff"), 0.5, 0.06)
    # чашки
    K = [(170, 1306, 0.92), (912, 1300, 0.90), (304, 1262, 0.74), (790, 1258, 0.74), (58, 1346, 1.04), (1024, 1342, 1.04), (112, 1748, 1.26), (984, 1756, 1.26)]
    o = sorted(range(len(K)), key=lambda i: K[i][1])
    for i in o:
        a = 288 + 9.0 * i
        if f > a:
            x, y, s = K[i]
            cup(c, x, y + 26 - 260 * (1 - out(f, a, a + 3, 2)), s * (1 + 0.10 * spring(f, a + 3, 1.2, 0.35)), f, i)
    # папка, к которой никто не притронулся
    with at(c, 540, 1722 + up, 1.0, -3):
        P = poly([(-250, -116), (250, -116), (296, 130), (-296, 130)])
        c.drawPath(poly([(-240, -96), (262, -96), (320, 156), (-290, 156)]), pt("1a0c20", 0.5, blur=8))
        c.drawPath(poly([(-262, 130), (270, 130), (268, 148), (-264, 148)]), pt("f6ead8"))
        obj(c, P, lin(-250, -116, 260, 130, ["f0453f", "b0243c"]), poly([(-300, 60), (300, 20), (300, 140), (-300, 140)]), "5a0c30", 0.40, rim=[[(-246, -110), (246, -110)]], rc="ffb49a", rw=6)
        c.drawPath(poly([(-150, -70), (150, -70), (166, 26), (-166, 26)]), pt("fff4e0"))
        c.save()
        c.concat(skia.Matrix.MakeAll(1, 0, 0, 0, 0.8, 0, 0, 0, 1))
        text(c, "КРЕДИТНОЕ ДЕЛО", 0, -36, 32, RUBIK(800), pt("24305c"))
        text(c, "«Рай миллионеров»", 0, 6, 28, SERIF(True), pt("8a2a3c"))
        c.restore()
        g = k01(f, 300, 356)
        if g > 0:  # паутина и пыль
            for i in range(5):
                a = -1.57 + i * 0.36
                c.drawLine(250, -116, 250 + 190 * g * cos(a) * 0.9, -116 + 190 * g * sin(a), pt("ffffff", 0.75, 3))
            for r in (60, 110, 160):
                if r < 190 * g:
                    c.drawPath(curve([(250 + r * cos(-1.57 + i * 0.36) * 0.9, -116 + r * sin(-1.57 + i * 0.36) * (0.93 if i % 2 else 1)) for i in range(5)]), pt("ffffff", 0.7, 3))
            if g > 0.8:
                sp = 40 + 26 * sin(f * 0.4)
                c.drawLine(330, -190, 330, -190 + sp, pt("ffffff", 0.8, 3))
                c.drawCircle(330, -190 + sp + 14, 15, pt("1a0c20"))
                for i in range(8):
                    a = (i % 4) * 0.5 - 0.75
                    g_ = 1 if i < 4 else -1
                    c.drawLine(330, -176 + sp, 330 + g_ * 34 * cos(a), -176 + sp + 28 * sin(a), pt("1a0c20", 1, 4))
    # листки летят
    for i in range(23):
        t = (f - PG0 - PGD * i) / 11.0
        if 0 <= t < 1:
            q = rnd(i, 4)
            g = 1 if i % 2 else -1
            k = t**1.25
            lift = out(t, 0, 0.35, 2)
            x = cx + g * (980 * k * q.uniform(0.8, 1.15)) + 40 * sin(t * 7)
            y = cy + 60 - 330 * sin(pi * min(1, t * 1.05)) * q.uniform(0.6, 1.15) + 900 * k * k * q.uniform(0.4, 1)
            s = 1 + 0.75 * k
            c.save()
            c.translate(x, y)
            c.rotate(g * (14 * lift + 120 * k * q.uniform(0.5, 1.1)))
            c.concat(skia.Matrix.MakeAll(cos(1.9 * k + 0.2) * s, 0.20 * lift, 0, 0.12 * g * lift, s * (1 - 0.35 * sin(pi * k)), 0, 0, 0, 1))
            c.drawPath(rr(-CW / 2 + 16, 26, CW, CH, 8), pt("140a20", 0.25 * (1 - k)))
            leaf(c, i + 1)
            c.drawPath(poly([(-CW / 2, CH), (CW / 2, CH), (CW / 2, CH - 190 * lift)]), pt("8a6a86", 0.30))
            c.restore()
    c.restore()


# ------------------------------------------------------------ отдел: разрез здания
RX_, RY_ = 660, 450
BEATS = (369, 376, 384, 392, 400, 408)
WALL = (("2a9a94", "17606c"), ("e8a04a", "b0603a"), ("7a6ad0", "45388e"), ("d8607a", "8e2f5c"), ("4a9ad8", "275a9c"), ("86b85a", "3f7a4c"))


def room(c, k):
    a, b = WALL[k]
    w, h = RX_, RY_
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, [a, b])))
    c.drawPath(poly([(w * 0.60, 0), (w, 0), (w, h), (w * 0.44, h)]), pt("12082a", 0.18))
    # окно или полка с делами
    if k % 2 == 0:
        for i, x in enumerate((398, 512)):
            c.drawRect(skia.Rect.MakeXYWH(x, 62, 96, 118), pt(sh=lin(0, 62, 0, 180, ["9fe0f0", "fff0c0"])))
            c.drawRect(skia.Rect.MakeXYWH(x, 62, 96, 118), pt("fff8ee", 1, 10))
            c.drawLine(x + 48, 62, x + 48, 180, pt("fff8ee", 1, 7))
    else:
        c.drawRect(skia.Rect.MakeXYWH(390, 168, 226, 14), pt("5a2a34"))
        q = rnd(k)
        x = 398
        while x < 596:
            ww, hh = q.uniform(18, 28), q.uniform(78, 104)
            col = ("ff6a4a", "ffd23c", "fff0dc", "4fc3c0", "ff9ac0")[int(q.integers(5))]
            c.drawPath(rr(x, 168 - hh, ww, hh, 3), pt(col))
            c.drawPath(rr(x + ww * 0.6, 168 - hh, ww * 0.4, hh, 3), pt("12082a", 0.25))
            c.drawCircle(x + ww / 2, 168 - 18, 4.5, pt("12082a", 0.5))
            x += ww + 3
    # лампа
    c.drawLine(250, 0, 250, 46, pt("1a1230", 1, 6))
    c.drawPath(poly([(222, 46), (278, 46), (318, 94), (182, 94)]), pt("1a1230"))
    c.drawPath(poly([(182, 94), (318, 94), (470, 372), (30, 372)]), pt("fff0b0", 0.26))
    c.drawPath(ell(250, 96, 40, 12), pt("fff6cf"))
    # стол
    c.drawRect(skia.Rect.MakeLTRB(0, 352, w, h), pt(sh=lin(0, 352, 0, h, ["b06a44", "5a2a34"])))
    c.drawRect(skia.Rect.MakeLTRB(0, 348, w, 366), pt("ffc890"))
    for i in range(7):  # стопка дел
        c.drawPath(rr(530 + (i % 2) * 5, 336 - i * 12, 104, 13, 3), pt(("fff4e0", "e8d2bc")[i % 2]))
    c.drawPath(rr(528, 252, 108, 13, 3), pt("e0453f"))


def dept(c, f):
    Z = [(364, 1.72), (369, 1.66), (376, 1.24), (384, 0.93), (392, 0.72), (400, 0.56), (409, 0.44)]
    z = Z[0][1]
    for (a, z0), (b, z1) in zip(Z, Z[1:]):
        if f >= a:
            z = mix(z0, z1, io_(f, a + 0.6, a + 5.4))
    b = max([0] + [spring(f, t, 1.8, 0.45) for t in BEATS if t <= f < t + 6])
    c.drawRect(skia.Rect.MakeWH(W, H), pt("1a1036"))
    c.save()
    c.translate(540, 900 + 15 * b)
    c.scale(z * (1 + 0.012 * b), z * (1 + 0.012 * b))
    c.translate(-RX_ * 0.5, -RY_ * 0.62)
    nx, ny = int(540 / z / RX_) + 2, int(960 / z / RY_) + 2
    for pas in (0, 1):
        for i in range(-nx, nx + 1):
            for j in range(-ny, ny + 2):
                x, y = i * RX_, j * RY_
                if (x - 330 + RX_) * z < -560 or (x - 330) * z > 560 or (y - 279 + RY_) * z < -930 or (y - 279) * z > 1050:
                    continue
                v = (i * 5 + j * 7) % 6
                u = (i * 3 + j * 11 + (i * j) % 4) % 6
                q = rnd(i + 20, j + 20)
                dt = 0 if i == 0 and j == 0 else q.uniform(-0.5, 0.9)
                g = f - dt
                if pas == 0:
                    with at(c, x, y):
                        with clip(c, skia.Rect.MakeWH(RX_, RY_)):
                            put(c, f"room{v}", RX_, RY_, lambda q_: room(q_, v), s=1.6)
                            last = max([t for t in BEATS if t <= g], default=None)
                            nxt = min([t for t in BEATS if t > g], default=416)
                            n = g - last if last is not None else 99
                            px = 0 if last is None else 460 * in_(n, 2.2, 5.6, 2)
                            # лист: старый уезжает, новый приезжает
                            for X, ok in ((px, last is not None), (px - 460, False)):
                                if -400 < X < 460 and (ok or last is None or n > 2.2):
                                    with at(c, 372 + X, 350):
                                        c.drawPath(poly([(-150, 0), (136, 0), (156, 13), (-172, 13)]), pt("fff8ea"))
                                        c.drawPath(poly([(-172, 13), (156, 13), (156, 19), (-172, 19)]), pt("c9a898"))
                                        if ok:
                                            c.drawPath(poly([(-88, 3), (72, 3), (80, 11), (-98, 11)]), pt("18a05a"))
                            # рука со штампом
                            up = 1.0
                            if last is not None and n < 1.2:
                                up = 0.0
                            elif last is not None:
                                up = out(n, 1.2, 4.2, 2)
                            up *= 1 - in_(g, nxt - 2.8, nxt, 2)
                            sy = 352 - 128 * up
                            c.drawPath(ell(372, 356, 90 - 20 * up, 8), pt("2a0a1c", 0.45 * (1 - 0.6 * up)))
                            hand(c, f"clerk{u}", 372, sy, 0.62, -7 * up)
                            if last is not None and n < 3.4 and last == max([t for t in BEATS if t <= f], default=0):
                                k = out(n, 0, 3.4, 2)
                                for t_ in range(9):
                                    a = pi + pi * (t_ + 0.5) / 9
                                    c.drawLine(372 + (110 + 60 * k) * cos(a), 350 + (30 + 50 * k) * sin(a), 372 + (130 + 110 * k) * cos(a), 350 + (46 + 90 * k) * sin(a), pt("fff3cf", 1 - k, 9))
                else:
                    c.drawRect(skia.Rect.MakeXYWH(x - 14, y - 16, RX_ + 28, 32), pt("2a1c4c"))
                    c.drawRect(skia.Rect.MakeXYWH(x - 14, y - 16, RX_ + 28, 8), pt("8a7ac8"))
                    c.drawRect(skia.Rect.MakeXYWH(x - 14, y - 16, 28, RY_ + 32), pt("2a1c4c"))
                    c.drawRect(skia.Rect.MakeXYWH(x - 14, y + 16, 7, RY_ - 32), pt("8a7ac8"))
    # «ОДОБРЕНО» крупно с каждым ударом
    c.restore()
    last = max([t for t in BEATS if t <= f], default=None)
    if last is not None:
        n = f - last
        i = BEATS.index(last)
        s = 1 + 0.55 * (1 - out(n, 0, 1.6, 2))
        X, Y, r = ((540, 420, -7), (420, 330, -11), (660, 560, 8), (420, 700, 7), (660, 300, -9), (540, 520, -6))[i]
        a = 1 - io_(n, 5.2, 7.6)
        if a > 0:
            with at(c, X, Y, s * (0.80 if i in (1, 2, 3, 4) else 1.05), r):
                c.saveLayerAlpha(skia.Rect.MakeLTRB(-520, -170, 520, 170), int(255 * a))
                c.drawPath(rr(-440, -108, 880, 216, 22), pt("f4fff2", 0.94))
                c.drawPath(rr(-440, -108, 880, 216, 22), pt("119a52", 1, 19))
                c.drawPath(rr(-412, -80, 824, 160, 12), pt("119a52", 1, 6))
                text(c, "ОДОБРЕНО", 0, 49, 140, RUSSO(), pt("119a52"), 0.5, 0.01)
                c.restore()


# ------------------------------------------------------------ папка летит на стол и открывается
def cover(c):
    P = rr(-70, -70, s1.PW + 150, s1.PH + 150, 26)
    obj(c, P, lin(0, 0, s1.PW, s1.PH, ["f2473f", "c42a3e", "8a1c3a"]), poly([(-70, 1500), (1500, 900), (1500, 2100), (-70, 2100)]), "4a0a2c", 0.35, rim=[[(-52, s1.PH + 40), (-52, -34), (-34, -52), (s1.PW + 40, -52)]], rc="ffb49a", rw=8)
    grain(c, P, "5a0c28", 0.20, 1.7, 5)
    c.drawPath(rr(-70, -70, 74, s1.PH + 150, 10), pt("7a1834", 0.75))
    c.drawPath(rr(230, 330, 900, 620, 16), pt("3a0c1c", 0.45))
    c.drawPath(rr(214, 312, 900, 620, 16), pt("fff6e4"))
    c.drawPath(rr(238, 336, 852, 572, 8), pt("1f7a6d", 1, 7))
    text(c, "МЕГАПОЛИС", 664, 452, 60, RUBIK(800), pt("1f7a6d"), 0.5, 0.08)
    text(c, "КРЕДИТНОЕ", 664, 584, 108, RUSSO(), pt("24305c"))
    text(c, "ДЕЛО", 664, 700, 108, RUSSO(), pt("24305c"))
    text(c, "посёлок «Рай миллионеров»", 664, 800, 52, SERIF(True), pt("8a2a3c"))
    text(c, "24.04.2012", 664, 868, 40, SERIF(), pt("7a7f98"))
    with at(c, 720, 1290, 1.22, -11):
        c.drawPath(rr(-440, -108, 880, 216, 22), pt("c9ffd2", 0.95, 18))
        c.drawPath(rr(-412, -80, 824, 160, 12), pt("c9ffd2", 0.95, 6))
        text(c, "ОДОБРЕНО", 0, 49, 140, RUSSO(), pt("c9ffd2", 0.95), 0.5, 0.01)


def desk_only(c):
    s1.desk(c)


def folder(c, f):
    HITF = 422
    if f < 411.5:
        dept(c, f)
    k = out(f, 411, HITF, 1.6) if f < HITF else 1.0
    q = spring(f, HITF, 1.5, 0.30)
    cx, cy, cs, cr = s1.cam_close(f)
    cam = (cx, cy + 10 * q, cs * (1 + 0.03 * q), cr + 1.4 * q)
    if f >= 411.5:
        c.save()
        c.translate(W / 2, 860)
        c.rotate(3)
        c.scale(0.86, 0.86)
        c.translate(-650, -1010)
        im = cached("desk", 3400, 3900, lambda q_: (q_.translate(1050, 950), s1.desk(q_)), 0.6)
        c.translate(-1050, -950)
        c.scale(1 / 0.6, 1 / 0.6)
        c.drawImage(im, 0, 0, SAMP)
        c.restore()
    if f < 411.5:  # летит из здания в камеру
        a = in_(f, 407.5, 411.5, 2)
        s, r, x, y = mix(0.03, 2.5, a), mix(-160, -26, a), 540, mix(900, 860, a)
        sh = 0
    else:
        s, r, x, y = mix(2.5, 0.86, k), mix(-26, 3, k), 540, 860
        sh = 1 - k
    if f < 407.5:
        return
    op = io_(f, 424.8, 432.4)
    if f >= HITF:
        s1.table(c, cam, f)
        s1.base(c)
        s1.tab(c)
        if f < 432:
            for i in range(10):
                g = rnd(i, 60)
                t = k01(f, HITF, HITF + 11 + g.uniform(-2, 3))
                if 0 < t < 1:
                    a = g.uniform(0, 2 * pi)
                    c.drawPath(ell(650 + 900 * out(t) * cos(a) * 0.9, 950 + 1250 * out(t) * sin(a), 120 * (1 - 0.4 * t)), pt("c98a78", 0.42 * (1 - t), blur=16))
        th = pi * 0.98 * op
        c.save()
        c.translate(-70, 0)
        c.concat(skia.Matrix.MakeAll(cos(th), 0, 0, 0.16 * sin(th), 1 + 0.10 * sin(th), 0, 0, 0, 1))
        c.translate(70, 0)
        if op < 1:
            if op > 0:
                c.drawPath(rr(-70, -70, s1.PW + 150, s1.PH + 150, 26), pt("1a0614", 0.30 * (1 - op), blur=30))
            if cos(th) > 0:
                put(c, "cover", 1700, 2300, lambda q_: (q_.translate(200, 150), cover(q_)), -200, -150, 0.8)
            else:
                c.drawPath(rr(-70, -70, s1.PW + 150, s1.PH + 150, 26), pt(sh=lin(0, 0, s1.PW, 0, ["6a1430", "a02440"])))
        c.restore()
        c.restore()
        return
    c.save()
    c.translate(x, y)
    c.rotate(r)
    c.scale(s, s)
    c.translate(-650, -1010)
    c.drawPath(rr(-70 + 130 * sh, -70 + 190 * sh, s1.PW + 150, s1.PH + 150, 40), pt("0c0510", 0.50, blur=18 + 60 * sh))
    put(c, "cover", 1700, 2300, lambda q_: (q_.translate(200, 150), cover(q_)), -200, -150, 0.8)
    c.restore()
