"""Три участка плоско: теплицы утром, воинская часть ночью, ферма на закате. Земля — y = 0, вверх — минус."""
from kit import *

RX = skia.Rect.MakeLTRB(-820, -1300, 820, 1000)


def cloud(c, x, y, s, a, b=None):
    P = skia.Path()
    for dx, dy, r in ((-120, -18, 44), (-62, -48, 62), (12, -66, 74), (84, -40, 56), (136, -16, 40)):
        P.addCircle(x + dx * s, y + dy * s, r * s)
    P.addRoundRect(skia.Rect.MakeLTRB(x - 170 * s, y - 40 * s, x + 182 * s, y + 6 * s), 22 * s, 22 * s)
    with clip(c, skia.Rect.MakeLTRB(x - 400 * s, y - 300 * s, x + 400 * s, y + 6 * s)):
        c.drawPath(P, pt(a))
        if b:
            with clip(c, P):
                c.drawPath(ell(x - 20 * s, y + 30 * s, 210 * s, 46 * s), pt(b))


def hill(c, pts, a, b=None, line=None):
    q = [(-900, 1100)] + pts + [(900, 1100)]
    p = curve(pts)
    p.lineTo(900, 1100)
    p.lineTo(-900, 1100)
    p.close()
    c.drawPath(p, pt(sh=lin(0, min(y for _, y in pts), 0, 60, [a, b or a])))
    if line:
        c.drawPath(curve(pts), pt(line, 0.8, 5))


# ------------------------------------------------------------ домик
def house(c, soot=0.0, lit=1.0):
    """Домик-макет: низ в (0, 0), ширина 410, конёк на -352."""
    B = rr(-212, -20, 424, 34, 12)
    obj(c, B, lin(0, -20, 0, 14, ["8be06e", "2f8f55"]), rr(-212, 2, 424, 20, 6), "14473c", 0.6, rim=[[(-198, -15), (198, -15)]], rc="e6ffc0", rw=4)
    c.drawPath(rr(60, -330, 52, 130, 4), pt(sh=lin(60, 0, 112, 0, ["e0785a", "a8433f"])))
    c.drawPath(rr(52, -346, 68, 22, 5), pt("7c2c36"))
    for i in range(5):
        c.drawLine(60, -318 + i * 18, 112, -318 + i * 18, pt("7c2c36", 0.6, 3))
    w = poly([(-150, -18), (-150, -196), (0, -322), (150, -196), (150, -18)])
    sh = poly([(74, -340), (180, -340), (180, 0), (74, 0)])
    obj(c, w, lin(-150, -300, 150, 0, ["fffaf0", "f6e2c0"]), [sh, poly([(-170, -200), (0, -342), (170, -200), (170, -166), (0, -306), (-170, -166)])], "9a4a62", 0.42)
    with clip(c, w):
        for i in range(8):
            c.drawLine(-150, -44 - i * 24, 150, -44 - i * 24, pt("c58f76", 0.45, 2.5))
    # дверь
    D = rr(-31, -118, 62, 100, 8)
    obj(c, D, lin(-31, 0, 31, 0, ["2fa49a", "1c6f74"]), rr(6, -118, 26, 100, 0), "0c3a48", 0.5, "123c48", 4)
    c.drawPath(rr(-20, -106, 17, 34, 4), pt("bff3e6"))
    c.drawPath(rr(3, -106, 17, 34, 4), pt("bff3e6"))
    c.drawCircle(19, -62, 5, pt("ffd23c"))
    c.drawPath(rr(-44, -24, 88, 10, 3), pt("d9c4b0"))
    for x in (-96, 96):
        W = rr(x - 31, -136, 62, 66, 5)
        obj(c, W, lin(x - 31, -136, x + 31, -70, ["fff0a0", "ffb648"]), None, "ffffff", 1, "ffffff", 9)
        c.drawLine(x, -136, x, -70, pt("ffffff", 1, 6))
        c.drawLine(x - 31, -104, x + 31, -104, pt("ffffff", 1, 6))
        c.drawPath(rr(x - 40, -70, 80, 15, 4), pt("b9583f"))
        for i in range(5):
            c.drawCircle(x - 30 + i * 15, -76, 8, pt("3fa25c"))
            c.drawCircle(x - 30 + i * 15, -81, 5, pt("ff5f7a" if i % 2 else "ffffff"))
    O = ell(0, -222, 28)
    obj(c, O, lin(-28, -250, 28, -194, ["fff0a0", "ffb648"]), None, "ffffff", 1, "ffffff", 8)
    c.drawLine(0, -250, 0, -194, pt("ffffff", 1, 5))
    c.drawLine(-28, -222, 28, -222, pt("ffffff", 1, 5))
    # скаты с черепицей
    for g in (-1, 1):
        r = poly([(0, -356), (g * 208, -181), (g * 186, -152), (0, -309)])
        obj(c, r, lin(0, -356, g * 200, -160, ["ff6a4a", "d8343f"] if g < 0 else ["d8343f", "97223c"]), None, line="6d1a34", lw=3)
        with clip(c, r):
            for i in range(11):
                k = i / 10
                x, y = g * 208 * k, -356 + 175 * k
                c.drawPath(ell(x - g * 9, y + 38, 13, 11), pt("7d1c36", 0.55, 3.5))
        if g < 0:
            c.drawPath(curve([(-6, -347), (-196, -187)], k=0), pt("ffc09a", 0.95, 5))
    if soot > 0:
        q = rnd(5)
        S = poly([(-208, -181), (0, -356), (208, -181), (186, -152), (150, -182), (150, -18), (-150, -18), (-150, -182), (-186, -152)])
        with clip(c, S):
            for _ in range(20):
                c.drawPath(ell(q.uniform(-170, 170), q.uniform(-310, -30), q.uniform(18, 52), q.uniform(13, 36)), pt("1a1420", 0.66 * soot, blur=6))


def carry(c, x, y, s=1.0, sw=0.0, r=0.0, soot=0.0, sprite="house", hs=0.62, hx=0, hy=0, sh=None):
    """Рука держит домик за конёк; (x, y) — где пальцы. sw — как качнулся домик, r — наклон руки."""
    if sprite == "house":
        with at(c, x, y, s, sw):
            c.translate(0, 314)
            house(c, soot)
    hand(c, sprite, x + hx * s, y + hy * s, hs * s, r, shadow=sh)


def badge(c, n, x, y, s=1.0, r=0.0, col="ffd23c", ink="1a1230"):
    with at(c, x, y, s, r):
        c.drawPath(ell(8, 12, 86), pt("120a24", 0.45))
        c.drawPath(ell(0, 0, 86), pt("ffffff"))
        c.drawPath(ell(0, 0, 73), pt(col))
        with clip(c, ell(0, 0, 73)):
            c.drawPath(ell(26, 34, 86), pt(cmix(col, "ff5a3c", 0.45)))
        text(c, str(n), 0, 41, 118, RUSSO(), pt(ink))


# ------------------------------------------------------------ участок 1: теплицы
def w1_far(c):
    c.drawRect(RX, pt(sh=lin(0, -1250, 0, 20, ["1f8fb0", "4fc3c0", "bfeccb", "fff3bd"], [0, 0.45, 0.8, 1])))
    for r, a in ((330, 0.16), (235, 0.22), (150, 0.35)):
        c.drawCircle(300, -300, r, pt("fff6c9", a))
    c.drawCircle(300, -300, 86, pt("fffbe6"))
    hill(c, [(-900, -150), (-620, -210), (-330, -150), (-40, -205), (260, -140), (560, -215), (900, -150)], "8ed6b0", "6cc49c")
    q = rnd(11)
    for i in range(26):
        x = -880 + i * 70 + q.uniform(-20, 20)
        h = q.uniform(40, 90)
        c.drawPath(ell(x, -118 - h * 0.35, 20 + h * 0.12, h * 0.6), pt("4fb088"))
    hill(c, [(-900, -96), (-500, -140), (-120, -92), (300, -132), (700, -88), (900, -110)], "4fb088", "3a9474")


def arch(x, y, w, h):
    p = skia.Path()
    p.moveTo(x - w / 2, y)
    p.lineTo(x - w / 2, y - h * 0.40)
    p.cubicTo(x - w / 2, y - h * 0.84, x - w * 0.27, y - h, x, y - h)
    p.cubicTo(x + w * 0.27, y - h, x + w / 2, y - h * 0.84, x + w / 2, y - h * 0.40)
    p.lineTo(x + w / 2, y)
    p.close()
    return p


def greenhouse(c, x, w=372, h=318, seed=1):
    A = arch(x, 0, w, h)
    q = rnd(seed)
    c.drawPath(A, pt(sh=lin(0, -h, 0, 0, ["f2fff4", "b9efdc", "7fd2c2"])))
    with clip(c, A):
        for col, y0, n, r in (("8fdcae", -150, 15, 46), ("4fb877", -96, 15, 44), ("23875a", -40, 15, 42)):
            for i in range(n):
                xx = x - w / 2 + i * w / (n - 1) + q.uniform(-9, 9)
                c.drawPath(ell(xx, y0 + q.uniform(-22, 16), r * 0.62, r), pt(col))
                if col != "8fdcae" and q.random() < 0.75:
                    c.drawCircle(xx + q.uniform(-14, 14), y0 + q.uniform(-20, 14), 9, pt("ff4f3f"))
                    c.drawCircle(xx - 3, y0 - 3, 2.4, pt("ffd0b0"))
        c.drawPath(poly([(x + w * 0.16, -h - 10), (x + w, -h - 10), (x + w, 10), (x + w * 0.16, 10)]), pt("0f5f74", 0.34))
        for a in (-0.42, -0.10):
            c.drawPath(poly([(x + w * a, 0), (x + w * a + 34, 0), (x + w * a + 160, -h), (x + w * a + 126, -h)]), pt("ffffff", 0.42))
        for k in (-0.33, -0.165, 0.165, 0.33):
            c.drawLine(x + w * k, 0, x + w * k, -h, pt("f7fffb", 0.95, 6))
        for k in (0.40, 0.70):
            c.drawLine(x - w / 2, -h * k, x + w / 2, -h * k, pt("f7fffb", 0.95, 6))
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2, -20, x + w / 2, 0), pt("d9c6b0"))
    c.drawPath(A, pt("f7fffb", 1, 10))
    D = rr(x - 45, -132, 90, 132, 4)
    c.drawPath(D, pt("a7e6d2", 0.9))
    c.drawPath(D, pt("ffffff", 1, 8))
    c.drawLine(x - 45, -66, x + 45, -66, pt("ffffff", 1, 6))
    c.drawPath(rr(x + 22, -80, 8, 22, 4), pt("2b6a78"))
    c.drawPath(curve([(x - w / 2 + 5, -h * 0.30), (x - w * 0.42, -h * 0.72), (x - w * 0.2, -h * 0.95)]), pt("ffffff", 1, 7))
    c.drawPath(curve([(x + w * 0.2, -h * 0.96), (x + w * 0.43, -h * 0.72), (x + w / 2, -h * 0.36), (x + w / 2, 0)]), pt("4aa0a0", 0.9, 5))


def w1_mid(c):
    for i, x in enumerate((-600, -205, 190, 585)):
        greenhouse(c, x, seed=20 + i)
    q = rnd(3)
    for i in range(40):
        c.drawPath(ell(-820 + i * 42, 4, 30, 16 + q.uniform(0, 12)), pt("2f8a55" if i % 2 else "46a862"))


def w1_near(c):
    G = skia.Rect.MakeLTRB(-820, 6, 820, 1000)
    c.drawRect(G, pt(sh=lin(0, 0, 0, 900, ["c98046", "9a5338", "5a2c33"])))
    vy = -150
    with clip(c, G):
        for i in range(-24, 25):
            f = lambda k, y: (k * 118) * (y - vy) / (900 - vy)
            c.drawPath(poly([(f(i, 6), 6), (f(i + 0.42, 6), 6), (f(i + 0.42, 1000), 1000), (f(i, 1000), 1000)]), pt("e39a56", 0.55))
            c.drawPath(poly([(f(i + 0.42, 6), 6), (f(i + 0.62, 6), 6), (f(i + 0.62, 1000), 1000), (f(i + 0.42, 1000), 1000)]), pt("4a2230", 0.40))
        for j in range(11):
            y = 26 + 900 * (j / 10) ** 1.7
            k = (y - vy) / (900 - vy)
            for i in range(-23, 24, 2):
                x = (i + 0.2) * 118 * k
                if abs(x) > 860:
                    continue
                r = 78 * k
                c.drawPath(ell(x + r * 0.35, y + r * 0.30, r * 1.0, r * 0.36), pt("3a1a2a", 0.5))
                c.drawPath(ell(x, y, r * 0.95, r * 0.62), pt("23754d"))
                for a, b, d, col in ((-0.42, -0.10, 0.52, "3d9a58"), (0.42, -0.08, 0.52, "2f8a55"), (0, -0.24, 0.56, "6cc566"), (-0.10, -0.34, 0.34, "b8ea80")):
                    c.drawPath(ell(x + a * r, y + b * r, d * r, d * r * 0.72), pt(col))
        c.drawRect(G, pt(sh=lin(0, 300, 0, 1000, [C("2a1030", 0), C("2a1030", 0.55)])))


def tractor(c, x, y, s, f, puff=1.0, lean=0.0):
    """Сбоку, едет влево; низ колёс в (x, y)."""
    with at(c, x, y, s, lean):
        c.drawPath(ell(6, 4, 250, 20), pt("2a1026", 0.5))
        b = 3 * sin(f * 1.9)
        with at(c, 0, b):
            c.drawPath(rr(-172, -108, 210, 48, 8), pt("33263a"))
            c.drawPath(rr(-108, -300, 17, 104, 5), pt("3a2c40"))
            c.drawPath(rr(-115, -312, 31, 18, 5), pt("5a4658"))
            H = rr(-214, -206, 232, 112, 22)
            obj(c, H, lin(0, -206, 0, -94, ["ff6a48", "e23a3e", "b3233f"]), rr(-214, -124, 240, 40, 0), "6a1236", 0.55, rim=[[(-196, -198), (4, -198)]], rc="ffd0a8", rw=6)
            c.drawPath(rr(-206, -160, 222, 13, 3), pt("fff1dc"))
            for i in range(5):
                c.drawLine(-207 + i * 9, -190, -207 + i * 9, -168, pt("4a1230", 1, 4))
            c.drawPath(ell(-206, -176, 13, 17), pt("fff3b0"))
            cab = poly([(-6, -200), (18, -352), (166, -352), (186, -118), (-6, -118)])
            obj(c, cab, lin(0, -352, 0, -118, ["e8433f", "a8213c"]))
            win = poly([(18, -206), (36, -334), (150, -334), (162, -206)])
            obj(c, win, lin(18, -334, 162, -206, ["d9fff4", "6fc3cc", "2f7f96"]), None)
            with clip(c, win):
                c.drawPath(poly([(54, -200), (86, -200), (138, -340), (106, -340)]), pt("ffffff", 0.5))
                c.drawPath(ell(66, -196, 40, 34), pt("20304a", 0.85))
                c.drawPath(curve([(40, -212), (52, -236), (66, -240)]), pt("20304a", 0.85, 7))
            obj(c, rr(6, -372, 176, 28, 10), lin(0, -372, 0, -344, ["ffe08a", "f0a63c"]), rim=[[(18, -366), (168, -366)]], rc="fffbe0", rw=4)
            fen = skia.Path()
            fen.addArc(skia.Rect.MakeXYWH(6, -204, 214, 214), 190, 150)
            c.drawPath(fen, pt("b3233f", 1, 26, cap=False))
            c.drawPath(fen, pt("ff8a62", 1, 6))
        for wx, r in ((112, 92), (-142, 58)):
            c.save()
            c.translate(wx, -r)
            c.drawCircle(0, 0, r, pt("2b2238"))
            c.rotate(-f * 420 / r)
            n = 14 if r > 70 else 11
            for i in range(n):
                c.save()
                c.rotate(360 * i / n)
                c.drawPath(poly([(-9, -r - 7), (9, -r - 7), (13, -r + 12), (-13, -r + 12)]), pt("2b2238"))
                c.drawPath(rr(-5, -r + 5, 10, r * 0.24, 3), pt("4a3c5a"))
                c.restore()
            c.drawCircle(0, 0, r * 0.60, pt("ffc93a"))
            with clip(c, ell(0, 0, r * 0.60)):
                c.drawCircle(r * 0.16, r * 0.2, r * 0.6, pt("e8902c"))
            c.drawCircle(0, 0, r * 0.44, pt("ffd968", 1, 5))
            for i in range(6):
                c.save()
                c.rotate(60 * i)
                c.drawCircle(0, -r * 0.30, r * 0.065, pt("8a4a22"))
                c.restore()
            c.drawCircle(0, 0, r * 0.15, pt("8a4a22"))
            c.restore()
        for i in range(5):
            a = (f * 0.09 + i / 5) % 1
            c.drawPath(ell(-100 + 190 * a + 16 * sin(i * 2 + f * 0.2), -326 - 170 * a, 20 + 62 * a, 18 + 52 * a), pt("4a3c5a", 0.62 * (1 - a) * puff))


def birds(c, f, x, y, col, n=5, sp=6.0):
    for i in range(n):
        bx, by = x - f * sp + i * 74 + 18 * sin(i * 3), y + 34 * abs(i - n // 2) + 8 * sin(f * 0.12 + i)
        w = 17 + 13 * sin(f * 0.75 + i * 1.3)
        c.drawPath(curve([(bx - 34, by - w), (bx - 14, by - 5), (bx, by), (bx + 14, by - 5), (bx + 34, by - w)]), pt(col, 0.9, 6))


# ------------------------------------------------------------ участок 2: воинская часть
def fir(c, x, y, h, col):
    p = [(x, y - h)]
    for i in range(1, 5):
        k = i / 4
        p += [(x + h * 0.24 * k, y - h + h * k * 0.92), (x + h * 0.11 * k, y - h + h * k * 0.90)]
    q = [(2 * x - a, b) for a, b in reversed(p[1:])]
    c.drawPath(poly(p + q), pt(col))


def w2_far(c):
    c.drawRect(RX, pt(sh=lin(0, -1250, 0, 0, ["070d2c", "14255e", "2f57a0", "6fa6d6"], [0, 0.45, 0.82, 1])))
    q = rnd(8)
    for _ in range(150):
        x, y, r = q.uniform(-820, 820), -1260 + 1060 * q.random() ** 1.2, q.uniform(1.5, 4)
        c.drawCircle(x, y, r, pt("dbe9ff", q.uniform(0.4, 1)))
    for r, a in ((190, 0.10), (130, 0.16)):
        c.drawCircle(-250, -430, r, pt("cfe2ff", a))
    c.drawCircle(-250, -430, 78, pt("f4f8ff"))
    with clip(c, ell(-250, -430, 78)):
        c.drawCircle(-216, -412, 78, pt("b9cdf0"))
        for x, y, r in ((-280, -450, 13), (-262, -408, 9), (-296, -418, 7)):
            c.drawCircle(x, y, r, pt("d4e0f6"))
    for i in range(30):
        fir(c, -850 + i * 58 + q.uniform(-14, 14), -60, q.uniform(170, 290), "234a88")
    for i in range(24):
        fir(c, -860 + i * 74 + q.uniform(-14, 14), -20, q.uniform(200, 330), "152f66")


def fence(c, x, w=242, h=196):
    obj(c, rr(x, -h, w, h, 3), lin(0, -h, 0, 0, ["8fa6cf", "6a80ad"]))
    n, m, g = 4, 3, 16
    cw, ch = (w - 2 * g) / n, (h - 2 * g) / m
    for i in range(n):
        for j in range(m):
            a, b = x + g + i * cw, -h + g + j * ch
            o = (a + cw / 2, b + ch / 2)
            P = [(a, b + ch / 2), (a + cw / 2, b), (a + cw, b + ch / 2), (a + cw / 2, b + ch)]
            for k, col in enumerate(("b8cbec", "7f96c2", "3c5080", "566c9c")):
                c.drawPath(poly([P[k], P[(k + 1) % 4], o]), pt(col))
    c.drawLine(x + 3, -h + 4, x + w - 3, -h + 4, pt("e2ecff", 0.9, 5))
    c.drawRect(skia.Rect.MakeLTRB(x + w - 7, -h, x + w + 2, 0), pt("1a2a55"))


def w2_mid(c):
    for i in range(7):
        fence(c, -840 + i * 244)
    for i in range(70):
        c.drawOval(skia.Rect.MakeXYWH(-840 + i * 24, -246, 46, 54), pt("c4d5f5", 0.8, 3))
    for i in range(24):
        c.drawLine(-830 + i * 72, -196, -818 + i * 72, -250, pt("8fa6cf", 1, 6))
    # вышка
    X = 470
    for a, b in ((-92, -64), (92, 64)):
        c.drawLine(X + a, 0, X + b, -330, pt("101d45", 1, 17))
    for i in range(3):
        y0, y1 = -i * 106, -(i + 1) * 106
        w0, w1 = 92 - 9 * i, 92 - 9 * (i + 1)
        c.drawLine(X - w0, y0, X + w1, y1, pt("101d45", 1, 8))
        c.drawLine(X + w0, y0, X - w1, y1, pt("101d45", 1, 8))
    obj(c, rr(X - 104, -452, 208, 130, 6), lin(X - 104, 0, X + 104, 0, ["33508c", "15244f"]))
    c.drawRect(skia.Rect.MakeLTRB(X - 88, -440, X + 88, -384), pt("ffd978"))
    c.drawPath(ell(X + 30, -384, 26, 40), pt("101d45"))
    for x in (X - 30, X + 30):
        c.drawLine(x, -440, x, -384, pt("15244f", 1, 7))
    obj(c, poly([(X - 134, -450), (X - 80, -516), (X + 80, -516), (X + 134, -450)]), lin(0, -516, 0, -450, ["4a6db0", "1d3268"]), rim=[[(X - 78, -511), (X + 74, -511)]], rc="cfe0ff", rw=5)
    # знак на заборе
    with at(c, -432, -112, 1, -3):
        c.drawPath(rr(-134, -56, 276, 124, 8), pt("0a1230", 0.5))
        c.drawPath(rr(-140, -64, 276, 124, 8), pt("fff6e6"))
        c.drawPath(rr(-131, -55, 258, 106, 5), pt("d8323c", 1, 6))
        text(c, "СТОЙ!", 0, -6, 54, RUSSO(), pt("d8323c"))
        text(c, "ЗАПРЕТНАЯ ЗОНА", 0, 33, 27, RUBIK(800), pt("1a2448"))


def w2_near(c):
    G = skia.Rect.MakeLTRB(-820, 0, 820, 1000)
    c.drawRect(G, pt(sh=lin(0, 0, 0, 900, ["3a5a98", "203768", "0c1638"])))
    c.drawPath(poly([(-360, 0), (300, 0), (980, 1000), (-1040, 1000)]), pt(sh=lin(0, 0, 0, 1000, ["2b3f70", "141f48"])))
    for k in range(7):
        y0 = 30 + 900 * (k / 7) ** 1.6
        y1 = y0 + 18 + 66 * (k / 7)
        g = lambda y: 0.018 * (y + 160)
        c.drawPath(poly([(-30 - g(y0), y0), (-30 + g(y0), y0), (-30 + g(y1), y1), (-30 - g(y1), y1)]), pt("cfdcf5", 0.75))
    q = rnd(6)
    for _ in range(26):
        x, y = q.uniform(-800, 800), 40 + 900 * q.random()
        s = 0.4 + y / 700
        c.drawPath(ell(x, y, 60 * s, 9 * s), pt("6f93cf", 0.25))
    for x, y, s in ((-640, 250, 0.95), (660, 330, 1.1)):  # ежи
        with at(c, x, y, s):
            c.drawPath(ell(0, 6, 150, 20), pt("060c26", 0.6))
            for a, b, d, e in ((-112, 0, 96, -170), (112, 0, -96, -170), (-20, 8, 26, -200)):
                c.drawLine(a, b, d, e, pt("0b1535", 1, 32, cap=False))
                c.drawLine(a - 4, b, d - 4, e, pt("4f73b4", 1, 20, cap=False))
                c.drawLine(a - 10, b, d - 10, e, pt("a9c4f0", 1, 4, cap=False))


def beam(c, x, y, ang, L=1900, w=0.10):
    p = poly([(x, y), (x + L * cos(ang - w), y + L * sin(ang - w)), (x + L * cos(ang + w), y + L * sin(ang + w))])
    c.drawPath(p, pt(sh=rad(x, y, L, [C("fff6c8", 0.85), C("fff0b0", 0.42), C("ffe9a0", 0)], [0, 0.45, 1]), mode="Screen"))
    c.drawCircle(x, y, 30, pt("fffbe2"))
    glow(c, x, y, 130, "fff2b0", 0.7)


def barrier(c, x, y, a, s=1.0):
    """Шлагбаум: стойка справа, стрела влево; a — подъём в градусах."""
    with at(c, x, y, s):
        c.drawPath(ell(0, 6, 90, 16), pt("060c26", 0.55))
        with at(c, 0, -118, 1, a):
            B = rr(-760, -17, 780, 34, 6)
            c.drawPath(B, pt("fff4ea"))
            with clip(c, B):
                for i in range(8):
                    X = -760 + i * 106
                    c.drawPath(poly([(X, -20), (X + 53, -20), (X + 33, 20), (X - 20, 20)]), pt("e8323f"))
                c.drawRect(skia.Rect.MakeLTRB(-770, 6, 30, 20), pt("3a1440", 0.35))
            c.drawPath(rr(26, -40, 76, 80, 8), pt("d9a93a"))
            c.drawPath(ell(-748, 0, 25), pt("fff4ea"))
            c.drawPath(ell(-748, 0, 18), pt("e8323f"))
        obj(c, rr(-36, -150, 72, 152, 8), lin(-36, 0, 36, 0, ["f2b53c", "a86a2c"]), rim=[[(-27, -140), (-27, -10)]], rc="ffeaa8", rw=5)
        c.drawCircle(0, -118, 15, pt("3a2440"))


def tank(c, x, y, s, f, gun=0.0, rec=0.0, lean=0.0, roll=0.0):
    """Сбоку, дулом влево; низ гусениц в (x, y). rec — откат 0..1."""
    with at(c, x, y, s, lean):
        c.drawPath(ell(0, 6, 330, 24), pt("060c26", 0.6))
        # пушка и башня
        with at(c, -92, -222, 1, gun):
            c.translate(70 * rec, 0)
            c.drawPath(rr(-392, -15, 400, 30, 6), pt(sh=lin(0, -15, 0, 15, ["a8bd86", "5a7358", "26403f"])))
            c.drawPath(rr(-420, -22, 66, 44, 8), pt(sh=lin(0, -22, 0, 22, ["b8cc90", "4f6a54", "20363c"])))
            c.drawPath(rr(-214, -20, 60, 40, 6), pt(sh=lin(0, -20, 0, 20, ["a8bd86", "4f6a54", "20363c"])))
        T = curve([(-150, -166), (-132, -236), (-60, -272), (60, -276), (142, -240), (172, -166)], k=0.12)
        T.close()
        obj(c, T, lin(0, -276, 0, -166, ["9fb67c", "64805c", "38554c"]), poly([(40, -290), (200, -290), (200, -150), (90, -150)]), "142a34", 0.5, rim=[[(-126, -236), (-60, -266), (56, -270)]], rc="e6f2b8", rw=6)
        c.drawPath(rr(-10, -300, 86, 30, 10), pt("56704f"))
        c.drawPath(rr(-10, -300, 86, 10, 5), pt("b8cc90"))
        c.drawLine(120, -250, 160, -430, pt("26403f", 1, 5))
        star5(c, 16, -218, 27, "e23a3e")
        # корпус
        H = poly([(-292, -104), (-244, -172), (232, -172), (286, -128), (286, -92), (-280, -92)])
        obj(c, H, lin(0, -172, 0, -92, ["8aa470", "4f6c55", "2c4743"]), poly([(-300, -118), (300, -118), (300, -80), (-300, -80)]), "10242e", 0.5, rim=[[(-240, -167), (228, -167)]], rc="e6f2b8", rw=6)
        text(c, "24", 150, -128, 42, RUSSO(), pt("f2f6e2"))
        # гусеницы
        R = rr(-298, -104, 590, 108, 54)
        c.drawPath(R, pt("141c38"))
        c.drawPath(R, pt("5d6f9c", 1, 9))
        per = 26
        with clip(c, R):
            for i in range(26):
                X = -310 + ((i * per + roll) % (26 * per))
                c.drawLine(X, -106, X, -92, pt("141c38", 1, 7, cap=False))
                X2 = 310 - ((i * per + roll) % (26 * per))
                c.drawLine(X2, -8, X2, 6, pt("141c38", 1, 7, cap=False))
        for i in range(6):
            X = -218 + i * 87
            c.drawCircle(X, -46, 39, pt("33507a"))
            c.drawCircle(X, -46, 39, pt("0e1734", 1, 5))
            c.drawCircle(X - 3, -49, 25, pt("6f92b8"))
            c.drawCircle(X, -46, 9, pt("141c38"))
            for j in range(5):
                a = j * 1.257 + roll / 39
                c.drawCircle(X + 17 * cos(a), -46 + 17 * sin(a), 3.6, pt("141c38"))


def star5(c, x, y, r, col):
    c.drawPath(poly([(x + (r if i % 2 == 0 else r * 0.42) * sin(i * pi / 5), y - (r if i % 2 == 0 else r * 0.42) * cos(i * pi / 5)) for i in range(10)]), pt(col))


# ------------------------------------------------------------ участок 3: ферма
def w3_far(c):
    c.drawRect(RX, pt(sh=lin(0, -1250, 0, 0, ["3a1a6a", "8a2f86", "f0567a", "ff9a5c", "ffd985"], [0, 0.35, 0.68, 0.88, 1])))
    for r, a in ((400, 0.16), (300, 0.20), (215, 0.28)):
        c.drawCircle(-170, -90, r, pt("ffe6a0", a))
    c.drawCircle(-170, -90, 142, pt("fff6cf"))
    for x, y, s, w in ((-420, -330, 1, 330), (120, -250, 1, 420), (420, -420, 1, 300), (-60, -520, 1, 380), (-560, -720, 1, 420), (300, -860, 1, 460), (-200, -1010, 1, 360)):
        c.drawPath(rr(x - w / 2, y, w, 22, 11), pt("ffb98a", 0.55))
        c.drawPath(rr(x - w / 2 + 60, y - 20, w * 0.55, 24, 12), pt("ffb98a", 0.55))
        c.drawPath(rr(x - w / 2 + 90, y + 18, w * 0.62, 16, 8), pt("ffb98a", 0.40))
    hill(c, [(-900, -70), (-560, -122), (-240, -60), (120, -112), (480, -58), (900, -100)], "c94f7c", "9a3a74")
    q = rnd(17)
    for i in range(20):
        x = -860 + i * 92 + q.uniform(-24, 24)
        c.drawPath(ell(x, -56 - q.uniform(0, 26), 34, 30), pt("7d2f68"))


def w3_mid(c):
    # силос и сарай
    obj(c, rr(446, -430, 128, 440, 12), lin(446, 0, 574, 0, ["ffd9c4", "c98aa0", "7a3f74"]), rr(532, -430, 50, 440, 0), "4a1a52", 0.4)
    dome = skia.Path()
    dome.addArc(skia.Rect.MakeXYWH(446, -494, 128, 128), 180, 180)
    dome.close()
    c.drawPath(dome, pt(sh=lin(446, 0, 574, 0, ["ff8a6a", "a83a62"])))
    for i in range(6):
        c.drawLine(446, -370 + i * 66, 574, -370 + i * 66, pt("8a4a78", 0.7, 5))
    X = 232
    W = poly([(X - 186, 0), (X - 186, -214), (X - 142, -314), (X, -398), (X + 142, -314), (X + 186, -214), (X + 186, 0)])
    obj(c, W, lin(X - 186, -300, X + 186, 0, ["f0483e", "c42a44", "8a1a48"]), poly([(X + 84, -420), (X + 220, -420), (X + 220, 10), (X + 84, 10)]), "3a0a3c", 0.42)
    with clip(c, W):
        for i in range(19):
            c.drawLine(X - 186 + i * 21, 0, X - 186 + i * 21, -400, pt("7a1440", 0.45, 3))
    for a, b in (((X - 214, -196), (X - 154, -328)), ((X - 154, -328), (X, -422)), ((X, -422), (X + 154, -328)), ((X + 154, -328), (X + 214, -196))):
        c.drawLine(*a, *b, pt("5a1448", 1, 27))
        c.drawLine(a[0], a[1] - 8, b[0], b[1] - 8, pt("ffb48a", 1, 7))
    D = skia.Rect.MakeLTRB(X - 86, -182, X + 86, 0)
    c.drawRect(D, pt("a82248"))
    for a in ((X - 86, -182, X + 86, 0), (X + 86, -182, X - 86, 0)):
        c.drawLine(*a, pt("ffe9d6", 1, 13, cap=False))
    c.drawRect(D, pt("ffe9d6", 1, 14, cap=False))
    c.drawLine(X, -182, X, 0, pt("ffe9d6", 1, 12, cap=False))
    L = skia.Rect.MakeLTRB(X - 44, -312, X + 44, -232)
    c.drawRect(L, pt("4a1038"))
    c.drawPath(ell(X, -236, 40, 26), pt("ffc65a"))
    c.drawRect(L, pt("ffe9d6", 1, 11, cap=False))
    # рулоны сена
    for x, y, r in ((-700, 0, 84), (-560, 6, 72)):
        obj(c, ell(x, y - r, r), lin(x - r, y - 2 * r, x + r, y, ["ffd978", "e08a4a"]), ell(x + r * 0.5, y - r * 0.6, r), "7a2a5a", 0.4)
        for k in (0.76, 0.52, 0.28):
            c.drawPath(ell(x, y - r, r * k), pt("b05a3c", 0.75, 5))
    for i in range(15):  # забор
        x = -840 + i * 122
        c.drawPath(rr(x, -96, 24, 104, 5), pt("7a2f5c"))
        c.drawPath(rr(x, -96, 9, 104, 4), pt("ff9a72"))
    for y in (-78, -38):
        c.drawRect(skia.Rect.MakeLTRB(-840, y, 860, y + 17), pt("8f3a60"))
        c.drawRect(skia.Rect.MakeLTRB(-840, y, 860, y + 6), pt("ff9a72"))


def w3_near(c):
    G = skia.Rect.MakeLTRB(-820, 0, 820, 1000)
    c.drawRect(G, pt(sh=lin(0, 0, 0, 900, ["b8b04a", "6a8a48", "2f5a4a", "1a2f40"], [0, 0.2, 0.62, 1])))
    q = rnd(23)
    for i in range(260):
        y = 10 + 960 * q.random() ** 1.25
        x = q.uniform(-820, 820)
        s = 0.5 + y / 420
        col = cmix("e0d060", "3f7a50", min(1, y / 700))
        for d in (-1, 0, 1):
            c.drawPath(curve([(x + d * 7 * s, y), (x + d * 10 * s, y - 13 * s), (x + d * 17 * s, y - 25 * s)]), pt(col, 0.85, 4 * s**0.5))
    for i in range(34):
        y = 40 + 900 * q.random()
        x = q.uniform(-800, 800)
        s = 0.5 + y / 500
        for k in range(5):
            c.drawCircle(x + 7 * s * cos(k * 1.257), y + 7 * s * sin(k * 1.257), 5 * s, pt("fff2dc"))
        c.drawCircle(x, y, 4 * s, pt("ffb52e"))


def cow(c, x, y, s, f, seed=0, down=0.0, flip=False):
    """Сбоку, мордой влево; копыта в (x, y). down — опустила голову к траве."""
    c.save()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    W1, W2, SH, BR = "fff6ec", "f6cdbb", "a0446a", "5a2438"
    c.drawPath(ell(10, 2, 240, 18), pt("2a0f38", 0.5))
    for lx, col in ((-104, "b56a80"), (128, "b56a80")):
        c.drawPath(poly([(lx - 20, -110), (lx + 20, -110), (lx + 14, -40), (lx + 15, 0), (lx - 15, 0), (lx - 13, -40)]), pt(col))
        c.drawPath(rr(lx - 17, -16, 34, 18, 5), pt("3a1430"))
    t = 9 * sin(f * 0.16 + seed)
    c.drawPath(curve([(186, -212), (218, -190), (224 + t, -130), (214 + 1.6 * t, -84)]), pt(W2, 1, 11))
    c.drawPath(ell(213 + 1.7 * t, -70, 13, 24), pt(BR))
    B = curve([(-158, -206), (-110, -240), (20, -236), (150, -246), (192, -214), (196, -150), (160, -104), (40, -84), (-90, -88), (-150, -120)], True)
    obj(c, B, lin(0, -246, 0, -84, [W1, W2]), [curve([(-190, -118), (-60, -122), (80, -112), (220, -148), (220, -60), (-190, -60)], True)], SH, 0.55, rim=[[(-120, -232), (20, -230), (146, -239)]], rc="ffffff", rw=6)
    with clip(c, B):
        for q in ([(-70, -250), (10, -262), (34, -196), (-20, -160), (-72, -190)], [(96, -200), (150, -262), (220, -230), (206, -150), (130, -140)], [(-30, -118), (40, -140), (70, -90), (0, -70)]):
            c.drawPath(curve(q, True), pt(BR))
    c.drawPath(ell(74, -84, 40, 20), pt("ff9aa0"))
    for i in range(3):
        c.drawPath(rr(48 + i * 20, -74, 10, 20, 5), pt("f27a8c"))
    for lx in (-76, 162):
        L = poly([(lx - 27, -130), (lx + 24, -130), (lx + 16, -44), (lx + 17, 0), (lx - 17, 0), (lx - 15, -44)])
        obj(c, L, lin(lx - 24, 0, lx + 24, 0, [W1, W2]), poly([(lx + 4, -130), (lx + 30, -130), (lx + 30, 0), (lx + 4, 0)]), SH, 0.5)
        c.drawPath(rr(lx - 20, -20, 40, 22, 6), pt("3a1430"))
    a = -52 * down + 3 * sin(f * 0.11 + seed)
    with at(c, -132, -196, 1, a):
        N = curve([(38, -34), (-40, -92), (-108, -124), (-126, -66), (-60, 6), (20, 58)], True)
        obj(c, N, lin(0, -110, 0, 40, [W1, W2]), poly([(-120, -40), (60, 20), (60, 90), (-120, 40)]), SH, 0.5)
        with at(c, -112, -100, 1, 40 * down):
            for g in (1, -1):
                c.drawPath(curve([(12, -44), (26 * g + 10, -78), (30 * g + 4, -96)]), pt("fff0d0", 1, 13))
            Hd = curve([(26, -46), (-16, -58), (-66, -18), (-116, 14), (-122, 44), (-88, 58), (-30, 42), (24, 22), (40, -14)], True)
            obj(c, Hd, lin(0, -58, 0, 58, [W1, W2]), None)
            with clip(c, Hd):
                c.drawPath(curve([(-30, -70), (50, -70), (50, 40), (0, 24), (-26, -20)], True), pt(BR))
                j = 3 * sin(f * 0.55 + seed)
                c.drawPath(ell(-106, 38 + j * 0.4, 40, 32), pt("ff9aa0"))
            c.drawPath(ell(-112, 28, 6, 8), pt("8a2f58"))
            c.drawPath(curve([(-116, 48 + j), (-96, 52 + j), (-76, 47 + j)]), pt("8a2f58", 1, 4))
            c.drawPath(ell(-26, -14, 10, 12), pt("ffffff"))
            c.drawPath(ell(-29, -12, 7, 9), pt("24102a"))
            c.drawPath(curve([(-38, -22), (-26, -29), (-12, -22)]), pt("24102a", 1, 5))
            c.drawPath(curve([(28, -40), (74, -56), (88, -36), (62, -20), (32, -22)], True), pt("e09aa0"))
            c.drawPath(rr(60, -40, 22, 26, 4), pt("ffd23c"))
    c.restore()


WORLDS = {1: (w1_far, w1_mid, w1_near), 2: (w2_far, w2_mid, w2_near), 3: (w3_far, w3_mid, w3_near)}


def layer(c, n, i, dx=0.0, dy=0.0):
    c.save()
    c.translate(dx, dy)
    im = cached(f"land{n}{i}", 1640, 2300, lambda q: (q.translate(820, 1300), WORLDS[n][i](q)), 1.3)
    c.translate(-820, -1300)
    c.scale(1 / 1.3, 1 / 1.3)
    c.drawImage(im, 0, 0, SAMP)
    c.restore()


def life(c, n, f):
    """Что живёт на участке само: облака, птицы, прожектор."""
    if n == 1:
        cloud(c, -430 + f * 1.1, -380, 0.9, "ffffff", "cdeee4")
        cloud(c, 520 - f * 0.9, -760, 1.5, "eafff4", "a9e2d8")
        cloud(c, -300 + f * 0.7, -960, 1.2, "d5f7ee", "93d6d2")
        birds(c, f, 420, -520, "1f6f86")
    elif n == 2:
        pass
    else:
        birds(c, f, 620, -430, "5a1a62", 6, 5)


def land(c, n, f, px=0.0, act=None):
    """Участок целиком: слои с параллаксом, между ними живое."""
    layer(c, n, 0, -0.15 * px)
    life(c, n, f)
    layer(c, n, 1, -0.45 * px)
    if act and act.get("mid"):
        c.save()
        c.translate(-0.45 * px, 0)
        act["mid"](c)
        c.restore()
    layer(c, n, 2, -px)
    if act and act.get("near"):
        c.save()
        c.translate(-px, 0)
        act["near"](c)
        c.restore()
