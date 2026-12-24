"""«Тебя уволят за эту подпись»: роспись, печать сбоку, оттиск, круг маркером."""
from kit import *

SIGN = [(0.2, 0.3), (0.5, 1.2), (0.95, 2.35), (1.12, 2.5), (1.15, 1.6), (1.22, 0.75), (1.45, 0.75), (1.9, 1.7), (2.25, 2.45), (2.4, 2.35), (2.35, 1.3), (2.42, 0.35), (2.7, 0.2), (3.0, 0.7), (3.3, 1.15), (3.05, 1.2), (2.95, 0.65), (3.2, 0.3), (3.5, 0.65), (3.65, 1.05), (3.62, 0.5), (3.85, 0.3), (4.15, 0.8), (4.3, 1.15), (4.12, 0.7), (4.35, 0.3), (4.65, 0.7), (4.8, 1.0), (4.85, 0.45), (5.2, 0.35), (5.6, 0.95), (5.75, 1.25), (5.62, 0.6), (5.9, 0.3), (6.5, 0.75), (7.4, 1.35), (8.1, 1.15), (7.6, 0.35), (6.0, -0.35), (3.8, -0.55), (1.9, -0.25), (1.6, 0.05), (2.6, 0.1), (5.0, -0.25), (8.6, -0.15)]
PW, PH = 1300, 1900  # лист договора в своих единицах
SX, SY, SK = 205, 1262, 64.0  # где стоит роспись и её размер


def _spline(q, n=10):
    q = np.array(q, "f8")
    p = np.vstack([2 * q[0] - q[1], q, 2 * q[-1] - q[-2]])
    o = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1 : i + 3]
        for t in np.arange(n) / n:
            o.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t**3))
    o.append(p[-2])
    return np.array(o)


SG = _spline(SIGN)
SG = np.stack([SX + SG[:, 0] * SK, SY - SG[:, 1] * SK], 1)
_d = np.hypot(*np.diff(SG, axis=0).T)
# перо замедляется на поворотах
_a = np.abs(np.diff(np.unwrap(np.arctan2(*np.diff(SG, axis=0).T[::-1]))))
_tm = np.r_[0, np.cumsum(_d * (1 + 1.4 * np.r_[_a, 0]))]
_tm /= _tm[-1]
_wd = np.interp(np.arange(len(SG)), np.arange(len(_d)), cv2.GaussianBlur((1 / (0.5 + _d / _d.mean())).astype("f4")[None], (0, 0), 3)[0])


def nib(k):
    return float(np.interp(k, _tm, SG[:, 0])), float(np.interp(k, _tm, SG[:, 1]))


def ink(c, k, col="1f3aa8"):
    """Роспись, дописанная до доли k: толще на медленных местах."""
    n = int(np.searchsorted(_tm, k))
    if n < 1:
        return
    q = np.vstack([SG[:n], [nib(k)]])
    p = pt(col, 1, 5)
    for i in range(len(q) - 1):
        p.setStrokeWidth(float(4.2 + 5.2 * (_wd[min(i, len(_wd) - 1)] - 0.55)))
        c.drawLine(*map(float, q[i]), *map(float, q[i + 1]), p)


def para(c, x, y, w, s, size, col="3a4260", lead=1.42, first=None):
    f, fb = font(SERIF(), size), font(SERIF(True), size)
    p = pt(col)
    if first:
        c.drawString(first, x, y, fb, p)
        y += size * lead
    line = []
    for word in s.split() + [None]:
        t = " ".join(line + [word]) if word else None
        if word is None or f.measureText(t) > w:
            gap = (w - sum(f.measureText(z) for z in line)) / max(1, len(line) - 1) if word else size * 0.27
            cx = x
            for z in line:
                c.drawString(z, cx, y, f, p)
                cx += f.measureText(z) + min(gap, size * 0.9)
            y += size * lead
            line = [word]
        else:
            line.append(word)
    return y


def seal(c, x, y, r, col="2b4fb8", a=0.8):
    """Круглая синяя печать заёмщика."""
    c.save()
    c.translate(x, y)
    c.rotate(-14)
    p = pt(col, a, 4)
    c.drawCircle(0, 0, r, p)
    c.drawCircle(0, 0, r * 0.93, pt(col, a, 1.6))
    c.drawCircle(0, 0, r * 0.60, pt(col, a, 2.4))
    f = font(SANS(True), r * 0.215)
    s = "ООО «РАЙ МИЛЛИОНЕРОВ» ✶ МОСКВА ✶ 2012 ✶ ".replace("✶", "•")
    for i, ch in enumerate(s):
        c.save()
        c.rotate(360 * i / len(s))
        c.drawString(ch, -f.measureText(ch) / 2, -r * 0.69, f, pt(col, a))
        c.restore()
    text(c, "ДЛЯ", 0, -r * 0.16, r * 0.22, SANS(True), pt(col, a))
    text(c, "ДОКУМЕНТОВ", 0, r * 0.08, r * 0.165, SANS(True), pt(col, a))
    text(c, "№ 3", 0, r * 0.34, r * 0.22, SANS(True), pt(col, a))
    c.restore()


def contract(c):
    R = rr(0, 0, PW, PH, 6)
    c.drawPath(R, pt(sh=lin(0, 0, PW, PH, ["fffaf0", "f7ecd8", "ead7c4"], [0, 0.55, 1])))
    grain(c, R, "b08a68", 0.13, 1.3, 3, 0.9)
    grain(c, R, "ffffff", 0.45, 1.0, 4, 0.8)
    I = "2b3252"
    # шапка банка
    c.drawPath(rr(110, 92, 64, 64, 10), pt("1f7a6d"))
    c.drawPath(curve([(124, 140), (124, 110), (142, 130), (160, 110), (160, 140)], k=0.02), pt("ffffff", 1, 7))
    text(c, "МЕГАПОЛИС", 194, 124, 36, RUBIK(800), pt(I), 0)
    text(c, "КОММЕРЧЕСКИЙ БАНК", 195, 151, 18, RUBIK(500), pt("7a7f98"), 0, 0.06)
    text(c, "Экз. № 1", 1190, 122, 24, SERIF(), pt("7a7f98"), 1)
    c.drawLine(110, 186, 1190, 186, pt("1f7a6d", 1, 4))
    text(c, "КРЕДИТНЫЙ ДОГОВОР", 650, 278, 64, SERIF(True), pt(I))
    text(c, "№ 24/04-РМ · посёлок «Рай миллионеров»", 650, 326, 30, SERIF(), pt("6b7090"))
    y = 402
    y = para(c, 110, y, 1080, "Банк «Мегаполис» выдаёт Заёмщику кредит на строительство коттеджного посёлка «Рай миллионеров».", 27, first="1. Предмет договора") + 22
    y = para(c, 110, y, 1080, "Деньги перечисляются Заёмщику в полном объёме в день подписания настоящего договора.", 27, first="2. Сумма") + 22
    y = para(c, 110, y, 1080, "В залог Банку передаются три земельных участка. Документы на землю проверены, замечаний у кредитного отдела нет.", 27, first="3. Залог") + 22
    y = para(c, 110, y, 1080, "За проверку залога отвечает сотрудник Банка, подписавший договор.", 27, first="4. Ответственность") + 10
    # сумма
    B = rr(110, 912, 1080, 104, 8)
    c.drawPath(B, pt("dfeee6"))
    c.drawPath(B, pt("1f7a6d", 1, 3))
    c.drawPath(rr(110, 912, 14, 104, 0), pt("1f7a6d"))
    text(c, "ИТОГО", 158, 978, 36, RUBIK(700), pt("1f7a6d"), 0, 0.04)
    text(c, "24 000 000 €", 1160, 983, 58, RUBIK(800), pt(I), 1)
    # подписи
    text(c, "От банка", 160, 1096, 34, SERIF(True), pt(I), 0)
    text(c, "Андреев М. А., кредитный отдел", 160, 1132, 23, SERIF(), pt("6b7090"), 0)
    c.drawLine(160, 1300, 790, 1300, pt(I, 1, 3))
    text(c, "подпись", 160, 1330, 21, SERIF(), pt("8d91a8"), 0)
    text(c, "Заёмщик", 880, 1096, 34, SERIF(True), pt(I), 0)
    c.drawLine(880, 1300, 1190, 1300, pt(I, 1, 3))
    c.drawPath(curve([(905, 1290), (930, 1215), (950, 1290), (975, 1230), (1000, 1285), (1050, 1240), (1090, 1280), (1165, 1250)]), pt("2b4fb8", 0.9, 5))
    seal(c, 1060, 1245, 118)
    text(c, "Дата: 24 апреля 2012 г.", 160, 1420, 25, SERIF(), pt("6b7090"), 0)
    y = para(c, 110, 1520, 1080, "Приложения: план посёлка, выписки по участкам № 1, № 2 и № 3, фотографии земли, справка о доходах Заёмщика.", 25, "6b7090")
    text(c, "Страница 12 из 12", 650, 1840, 22, SERIF(), pt("8d91a8"))


def tab(c, k=1.0):
    """Наклейка «подписать здесь»."""
    with at(c, -34, 1256, 1, -3):
        c.drawPath(rr(6, -30, 176, 74, 3), pt("6b4a30", 0.35, blur=7))
        p = poly([(0, -38), (140, -38), (186, 0), (140, 38), (0, 38)])
        obj(c, p, lin(0, -38, 0, 38, ["ffd84a", "ffb52e"]), poly([(0, 14), (170, 14), (140, 38), (0, 38)]), "e0702a", 0.35, rim=[[(8, -31), (134, -31)]], rc="fff6c0", rw=4)
        text(c, "ПОДПИСАТЬ", 74, -4, 21, RUBIK(800), pt("5a2412"))
        text(c, "ЗДЕСЬ", 74, 21, 21, RUBIK(800), pt("5a2412"))


def desk(c):
    """Тёмный стол, на нём красная папка."""
    c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2300, 2900), pt(sh=lin(0, 0, 1300, 1900, ["5b2a2c", "3a1826", "210f1e"])))
    q = rnd(4)
    for i in range(26):
        y = -900 + i * 150
        c.drawLine(-900, y, 2300, y + 30, pt("1a0a16", 0.55, 5))
        for _ in range(5):
            x = q.uniform(-900, 2100)
            c.drawPath(curve([(x, y + 40), (x + 180, y + 52 + q.uniform(-14, 14)), (x + 420, y + 60)]), pt("8a4638", 0.22, 4))


def folder_back(c):
    P = rr(-70, -70, PW + 150, PH + 150, 26)
    c.drawPath(rr(-60, -40, PW + 190, PH + 190, 30), pt("0c0510", 0.55, blur=34))
    obj(c, P, lin(0, 0, PW, PH, ["d8383a", "b0263a", "7c1a36"]), rim=[[(-58, PH + 40), (-58, -40), (-40, -58), (PW + 40, -58)]], rc="ff9a7a", rw=6)
    grain(c, P, "4a0a20", 0.16, 1.6, 5)


def paper(c):
    desk(c)
    folder_back(c)
    c.drawPath(rr(14, 20, PW, PH, 8), pt("3a0c1c", 0.55, blur=16))
    with at(c, 10, 8, 1, 0.7):  # второй экземпляр снизу
        c.drawPath(rr(0, 0, PW, PH, 6), pt("d9c7b6"))
    contract(c)
    # свет из окна косыми полосами
    for a, w in ((-260, 330), (190, 420), (760, 250)):
        c.drawPath(poly([(a, -100), (a + w, -100), (a + w - 900, 2100), (a - 900, 2100)]), pt("ffd9a0", 0.16, mode="Screen"))
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt(sh=lin(0, 300, PW, PH, [C("40205a", 0), C("40205a", 0.0), C("3a1a50", 0.42)], [0, 0.45, 1])))


BK = 1.25


def table(c, cam, f):
    """cam = (x, y, размер, поворот): какая точка листа в середине кадра."""
    x, y, s, r = cam
    c.save()
    c.translate(W / 2, 860)
    c.rotate(r)
    c.scale(s, s)
    c.translate(-x, -y)


def base(c):
    im = cached("paper", 1700, 2300, lambda q: (q.translate(200, 150), paper(q)), BK)
    c.save()
    c.translate(-200, -150)
    c.scale(1 / BK, 1 / BK)
    c.drawImage(im, 0, 0, SAMP)
    c.restore()


def fired(c, seed=3, a=1.0):
    """Оттиск «УВОЛЕН»: неровная краска, двойная рамка."""
    with at(c, 480, 1204, 1.0, -8):
        c.saveLayerAlpha(skia.Rect.MakeLTRB(-420, -170, 420, 170), int(255 * a))
        col = "e01f2d"
        c.drawPath(rr(-352, -112, 704, 224, 20), pt(col, 0.97, 17))
        c.drawPath(rr(-326, -86, 652, 172, 10), pt(col, 0.97, 5))
        text(c, "УВОЛЕН", 0, 57, 164, RUSSO(), pt(col, 0.97), 0.5, 0.012)
        # непрокрас
        k = "worn"
        if k not in _I:
            z = _noise(9, 1024)
            b = cv2.GaussianBlur(z, (0, 0), 9)
            b /= b.std()
            m = np.clip((z * 0.55 + b * 1.0 - 1.25) * 160, 0, 255).astype("u1")
            _I[k] = skia.Image.fromarray(np.dstack([m] * 4).copy(), colorType=skia.kBGRA_8888_ColorType, copy=True)
        c.drawRect(skia.Rect.MakeLTRB(-420, -170, 420, 170), pt(sh=_I[k].makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, SAMP), mode="DstOut"))
        c.restore()


from kit import _I, _noise  # noqa: E402


def splash(c, x, y, f, f0, n=30, seed=1, col="e01f2d", r0=250, r1=640, life=9, hold=True):
    """Капли краски от удара: вылетают и остаются."""
    q = rnd(seed)
    k = out(f, f0, f0 + life, 3)
    if f < f0:
        return
    for i in range(n):
        t = q.uniform(0, 2 * pi)
        R0, R = q.uniform(0.7, 1) * r0, q.uniform(0.35, 1) ** 1.4 * r1
        d = R0 + (R - R0 * 0.6) * k
        s = q.uniform(4, 17) * (1.2 - 0.6 * R / r1)
        px, py = x + d * cos(t) * 1.25, y + d * sin(t) * 0.75
        L = (1 - k) * 90 + s * 0.8
        c.save()
        c.translate(px, py)
        c.rotate(math.degrees(math.atan2(0.75 * sin(t), 1.25 * cos(t))))
        c.drawPath(ell(-L * 0.3, 0, L, s * 0.62), pt(col, 0.95))
        c.restore()
        if hold and i % 3 == 0:
            c.drawCircle(px + 26 * cos(t + 1), py + 20 * sin(t + 1), s * 0.3, pt(col, 0.9))


def write(c, f):
    """0–12: рука пишет, камера едет за пером."""
    g = cl(f / 13.0)
    k = g * 0.93
    x, y = nib(k)
    # камера плывёт вдоль строки ровно, а не прыгает за каждым росчерком
    (xa, ya), xb = nib(0), nib(0.93)[0]
    e = g * g * (2.2 - 1.2 * g)
    cam = (mix(430, mix(xa, xb, e) + 95, 0.55), mix(1130, ya - 40 * e - 70, 0.35), 1.22 + 0.10 * e, -5 + 2 * e)
    table(c, cam, f)
    base(c)
    tab(c)
    ink(c, k)
    hand(c, "pen", x, y, 0.60, -3 + 5 * sin(f * 1.1) * 0.6 + 3 * k, shadow=(36, 46, 20, 0.38))
    c.restore()


def slam(c, f):
    """12–21: печать сбоку, во весь кадр."""
    H0 = 17
    n = f - H0
    q = spring(f, H0, 1.9, 0.34)
    c.save()
    c.translate(W / 2 + 16 * q * sin(f * 9), 960 + 26 * q)
    z = 1.0 + 0.05 * out(f, 12, 17) + 0.10 * (n >= 0) * exp(-max(n, 0) / 3)
    c.rotate(1.6 * q)
    c.scale(z, z)
    c.translate(-W / 2, -960)
    R = skia.Rect.MakeLTRB(-120, -120, W + 120, H + 120)
    c.drawRect(R, pt(sh=rad(620, 1130, 1250, ["ff6a3c", "d92f3a", "7d1236", "3a0a2a"], [0, 0.28, 0.66, 1])))
    lines_burst(c, 620, 1250, 330, 2100, 34, "ff9a5a" if n < 1 else "ffe0a0", 0.30, 5, 0.035, f * 0.02)
    lines_burst(c, 620, 1250, 420, 2200, 26, "5a0c2c", 0.55, 6, 0.030, -f * 0.015)
    # край стола и лист
    c.drawPath(poly([(-150, 1290), (W + 150, 1290), (W + 150, 2100), (-150, 2100)]), pt(sh=lin(0, 1290, 0, 1950, ["6b2a34", "3a1428", "1c0a1c"])))
    c.drawLine(-150, 1292, W + 150, 1292, pt("ff9a7a", 0.8, 5))
    lift = 46 * max(0, spring(f, H0, 0.55, 0.22)) if n >= 0 else 0
    L = [(70, 1330 - lift), (1010, 1330 - lift * 0.7), (1190, 1700), (-110, 1700)]
    pp = curve([L[0], (540, 1342), L[1], (1105, 1510), L[3 - 1], (540, 1706), L[3], (-18, 1510)], True, 0.02)
    c.drawPath(poly([(x + 10, y + 22) for x, y in L]), pt("1a0614", 0.5, blur=14))
    obj(c, pp, lin(0, 1330, 0, 1700, ["fff6e6", "f0dcc6"]), rim=[[L[0], (540, 1342), L[1]]], rc="ffffff", rw=5)
    with clip(c, pp):
        for i in range(9):
            y = 1375 + 7 * i + i * i * 3.6
            w = 380 + i * 34
            c.drawLine(540 - w, y, 540 + w * (0.95 if i % 3 else 0.3), y, pt("a0909c", 0.75, 3 + 0.5 * i))
    # тень летит навстречу печати
    d = in_(f, 11.4, H0, 2.2)
    yy = mix(-1500, 0, d) if n < 0 else -6 * abs(q)
    c.drawPath(ell(620, 1398, mix(560, 270, d), mix(90, 30, d)), pt("2a0a1c", 0.25 + 0.45 * d, blur=18 - 10 * d))
    if n >= 0:
        # удар: кольцо и рваная вспышка за печатью
        c.drawPath(star(620, 1360, 250 + 620 * out(n, 0, 3.2), 18, 3, 0.42), pt("fff3cf", 1 - k01(n, 0.8, 4)))
        for w, a, r in ((26, 0.9, 1.0), (9, 0.8, 1.18)):
            k = out(n, 0, 5.5)
            c.drawPath(ell(620, 1385, (260 + 700 * k) * r, (70 + 210 * k) * r), pt("ffe7b0", a * (1 - k), w * (1 - k * 0.7)))
    sq = 1 + 0.07 * max(0, q) if n >= 0 else 1 - 0.03
    c.save()
    c.translate(620, 1392 + yy)
    c.rotate(-9 * (1 - d))
    c.scale(sq, 2 - sq if n >= 0 else 1.06)
    hand(c, "stamp", 0, 0, 0.74, 0)
    c.restore()
    if n >= 0:
        splash(c, 620, 1380, f, H0, 34, 8, "ff2a34", 200, 900, 6, False)
        g = rnd(12)
        for i in range(7):  # скрепки и клочки
            a = -pi / 2 + g.uniform(-1.25, 1.25)
            v = g.uniform(110, 210)
            x, y = 620 + v * n * cos(a) * 1.0, 1380 + v * n * sin(a) + 12 * n * n
            with at(c, x, y, g.uniform(0.8, 1.4), 60 * n + i * 50):
                if i % 2:
                    c.drawPath(curve([(-26, 8), (26, 8), (34, 0), (26, -8), (-18, -8), (-24, 0), (-16, 4), (18, 4)], k=0.12), pt("ffd06a", 1, 5))
                else:
                    c.drawPath(poly([(-16, -12), (18, -8), (10, 16), (-20, 10)]), pt("fff3df"))
    c.restore()
    if 0 <= n < 1:
        c.drawRect(skia.Rect.MakeWH(W, H), pt("fff6e0", 0.72))


def printed(c, f):
    """21–55: оттиск, рывки камеры на слова, круг маркером, лист уносят."""
    f0 = 21
    st = [(f0, 1.10, (520, 1180), -4), (27.6, 1.20, (485, 1190), 4), (34.8, 1.27, (480, 1200), -2)]
    s, xy, r = st[0][1:]
    for t, s1, p1, r1 in st[1:]:
        k = out(f, t - 0.8, t + 3.2, 4)
        s, xy, r = mix(s, s1, k), mix(xy, p1, k), mix(r, r1, k)
    s *= 1 + 0.006 * (f - f0) * 0.6
    q = spring(f, f0 - 2, 1.6, 0.26)
    cam = (xy[0] + 14 * q, xy[1] + 18 * q, s * (1 + 0.05 * max(q, 0)), r + 1.6 * q)
    away = in_(f, 45.5, 57, 2.6)
    c.save()
    c.translate(-300 * away, 2350 * away)
    c.rotate(-16 * away)
    table(c, cam, f)
    base(c)
    tab(c)
    ink(c, 0.93)
    fired(c)
    splash(c, 480, 1204, f, 17, 40, 21)
    # рука отдёргивается вправо
    k = out(f, 19, 31, 3)
    x, y = nib(0.93)
    if k < 1:
        hand(c, "pen", x + 60 + 900 * k, y + 120 * k - 40 * sin(pi * k), 0.60, 6 + 22 * k, shadow=(40, 60, 24, 0.32))
    # шеф обводит роспись маркером
    ring = lambda k: (480 + (384 + 14 * k) * cos(-2.2 + 6.9115 * k) + 8 * sin(3 * (-2.2 + 6.9115 * k)), 1206 + (206 + 14 * k) * sin(-2.2 + 6.9115 * k))
    m = k01(f, 34, 42) ** 0.8
    if f > 34:
        e = [ring(m * i / 59) for i in range(60)]
        c.drawPath(curve(e), pt("7a1030", 0.35, 26, blur=5))
        c.drawPath(curve(e), pt("ffcf2e", 1, 19))
        c.drawPath(curve([(x_ - 3, y_ - 5) for x_, y_ in e]), pt("fff3b0", 0.9, 5))
    if 27 < f < 50:
        x, y = ring(m)
        i, o = 1 - out(f, 27.5, 34, 2.4), in_(f, 42, 47.5, 1.8)
        hand(c, "mark", x + 1000 * i + 1050 * o, y - 260 * i + 90 * o - 50 * sin(pi * i) - 60 * sin(pi * min(1, o * 1.6)), 0.62, 10 * i + 14 * o - 4 * sin(6.9 * m), shadow=(36 + 60 * (i + o), 46 + 80 * (i + o), 22, 0.36))
    c.restore()
    c.restore()
    if f > 48:  # первая полоса с участком уже летит поверх
        import s2

        s2.strips(c, f, s2.look_off(f))


def cam_close(f):
    x, y = nib(0)
    k = io_(f, 429.5, 448)
    return mix(650, mix(430, x + 95, 0.55), k), mix(1010, mix(1130, y - 70, 0.35), k), mix(0.86, 1.22, k), mix(3, -5, k)


def close(c, f):
    """433–450: папка раскрыта, перо летит к той же строке."""
    x, y = nib(0)
    table(c, cam_close(f), f)
    base(c)
    tab(c)
    h = out(f, 434, 449.2, 2.4)
    hand(c, "pen", x + 860 * (1 - h), y + 70 * (1 - h) - 150 * sin(pi * h), 0.60, -3 + 18 * (1 - h), shadow=(36 + 70 * (1 - h), 46 + 100 * (1 - h), 20, 0.38))
    c.restore()
