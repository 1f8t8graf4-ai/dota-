"""Бумаги банка: заявка, смета, отчёт, письмо, кадастровый план, акт осмотра, таблица, снимки, конверт — подробно, в сантиметрах (21 × 29,7)."""
from forma import *
import yaz
import r01

PW, PH = 21.0, 29.7
INKC, BLUE, RED = "262a44", "24428c", "b8303c"
F_, FB, SA, SB = kit.SERIF(), kit.SERIF(True), kit.SANS(), kit.SANS(True)
TEXT = yaz.T("""Настоящим подтверждаем получение пакета документов по объекту «Посёлок для миллионеров». Просим рассмотреть заявку в срок, указанный в договоре. Стоимость земельных участков определена независимым оценщиком и действительна в течение шести месяцев. Заёмщик обязуется использовать кредит только на покупку участков и строительство жилых домов. Проверка участков проводится до выдачи кредита, с выездом на место и осмотром каждого из них. Результаты осмотра вносятся в акт, который подписывает начальник кредитного отдела. Без акта осмотра заявка считается неполной и к рассмотрению не принимается. Проценты начисляются ежемесячно на остаток основного долга. Обеспечением по кредиту служат сами участки и постройки на них. Банк вправе потребовать досрочного возврата, если сведения об участках окажутся неверными. Все споры решаются в суде по месту нахождения банка. Приложения являются неотъемлемой частью договора. Копии документов заверены подписью и печатью организации. Срок действия лимита заканчивается в последний день квартала.""").split()


def lines(c, x, y, w, n, h=0.24, gap=0.62, seed=0, col=INKC, f=None, last=0.55, al=0.92):
    """n строк настоящего текста шириной w; возвращает, где кончились."""
    f = f or F_
    i = (seed * 17) % len(TEXT)
    fn = kit.font(f, 100)
    k = h / (abs(fn.getMetrics().fCapHeight) / 100)
    sp = fn.measureText(" ") * k / 100
    for r in range(n):
        W_, L, tot = w if r < n - 1 else w * last, [], 0.0
        while True:
            s = TEXT[i % len(TEXT)]
            a = fn.measureText(s) * k / 100
            if L and tot + a + sp * len(L) > W_:
                break
            L.append((s, a))
            tot += a
            i += 1
        g = (W_ - tot) / max(1, len(L) - 1) if r < n - 1 else sp
        X = x
        for s, a in L:
            lab(c, s, X, y, h, f, pt(col, al), 0)
            X += a + g
        y += gap
    return y


def blank(c, col="fbf7ee", col2="efe8da"):
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt(sh=lin(0, 0, PW, PH, [col, col2])))


def head(c, t="Кредитный отдел", no="Экземпляр банка"):
    c.drawPath(poly([(1.7, 2.0), (2.4, 1.3), (3.1, 2.0), (2.4, 2.7)]), pt(BLUE)), c.drawPath(poly([(2.1, 2.0), (2.4, 1.7), (2.7, 2.0), (2.4, 2.3)]), pt("fbf7ee"))
    lab(c, "БАНК «МЕГАПОЛИС»", 3.5, 1.75, 0.46, SB, pt(BLUE), 0)
    lab(c, t, 3.5, 2.38, 0.27, SA, pt(BLUE, 0.9), 0)
    lab(c, no, PW - 1.7, 1.8, 0.27, SA, pt(INKC, 0.75), 1)
    c.drawLine(1.6, 3.1, PW - 1.6, 3.1, pt(BLUE, 1, 0.06))


def fitl(c, s, x, y, h, w, f, p, al=0.5):
    lab(c, s, x, y, h * min(1, w / lwid(s, h, f)), f, p, al)


def sign(c, x, y, k=1.0, col="2a43a8", seed=0):
    """Живая подпись."""
    q = rnd(seed + 50)
    P = [(0, 0), (0.35, -1.1), (0.6, -1.5), (0.55, -0.6), (0.5, 0.2), (0.9, -0.4), (1.25, -0.6), (1.2, 0.0), (1.6, -0.35), (1.9, -0.45), (1.9, 0.0), (2.4, -0.4), (2.7, -0.1), (3.3, -0.5), (4.2, -0.7)]
    P = [(x + a * k + q.normal(0, 0.10) * k, y + b * k + q.normal(0, 0.10) * k) for a, b in P]
    c.drawPath(kit.curve(P), pt(col, 0.95, 0.075 * k))


def seal(c, x, y, r=1.7, col="3a55b4", s="БАНК «МЕГАПОЛИС» · КРЕДИТНЫЙ ОТДЕЛ · ", a0=-90.0):
    """Круглая печать с надписью по кругу."""
    c.save()
    c.translate(x, y)
    for q, w in ((1.0, 0.075), (0.92, 0.03), (0.58, 0.035)):
        c.drawCircle(0, 0, r * q, pt(col, 0.72, w))
    s = yaz.T(s)
    fn = kit.font(SB, 100)
    k = 0.155 * r / abs(fn.getMetrics().fCapHeight)
    tw = fn.measureText(s) * k
    R = r * 0.75
    a = a0
    for ch in s:
        w = fn.measureText(ch) * k * (2 * pi * R) / tw
        c.save()
        c.rotate(a + math.degrees(w / 2 / R) + 90)
        c.translate(0, -R + 0.078 * r)
        c.scale(k, k)
        c.drawString(ch, -fn.measureText(ch) / 2, 0, fn, pt(col, 0.8))
        c.restore()
        a += math.degrees(w / R)
    c.drawPath(poly([(-0.32 * r, 0), (0, -0.32 * r), (0.32 * r, 0), (0, 0.32 * r)]), pt(col, 0.75))
    c.drawPath(poly([(-0.14 * r, 0), (0, -0.14 * r), (0.14 * r, 0), (0, 0.14 * r)]), pt("f6f1e6"))
    c.restore()


def mark(c, s, x, y, w, h, rot, col=RED, al=0.85):
    """Прямоугольный оттиск."""
    q = rnd(len(s))
    c.save()
    c.translate(x, y), c.rotate(rot)
    P = skia.Path()
    for _ in range(80):
        k = q.uniform(0.02, 0.06)
        P.addPath(ell(q.uniform(-w / 2, w / 2), q.uniform(-h / 2, h / 2), k * q.uniform(1, 2), k))
    c.clipPath(P, skia.ClipOp.kDifference, True)
    c.drawPath(rr(-w / 2, -h / 2, w, h, 0.18), pt(col, al, 0.13))
    fitl(c, s, 0, 0, h * 0.52, w - 0.6, BLACK(), pt(col, al))
    c.restore()


def house(c, x, y, w, h, v=0):
    """Снимок будущей виллы."""
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    c.translate(x, y), c.scale(w, h)
    c.drawRect(skia.Rect.MakeWH(1, 1), pt(sh=lin(0, 0, 0, 1, (["6fb4ec", "cfe8f8"], ["f0a070", "fbe0b0"], ["4a62b0", "b8a0d0"])[v % 3])))
    c.drawPath(ell(0.2, 0.62, 0.35, 0.16), pt("5a9a6a")), c.drawPath(ell(0.8, 0.66, 0.4, 0.18), pt("4a8a60"))
    c.drawRect(skia.Rect.MakeXYWH(0, 0.70, 1, 0.3), pt("6cb060")), c.drawPath(poly([(0.42, 0.72), (0.58, 0.72), (0.80, 1.0), (0.22, 1.0)]), pt("d8ccb8"))
    c.drawRect(skia.Rect.MakeXYWH(0.24, 0.40, 0.52, 0.34), pt("f4ead8")), c.drawRect(skia.Rect.MakeXYWH(0.56, 0.40, 0.20, 0.34), pt("d8c8b4"))
    c.drawPath(poly([(0.18, 0.42), (0.36, 0.20), (0.66, 0.20), (0.82, 0.42)]), pt("b8503c")), c.drawPath(poly([(0.60, 0.42), (0.70, 0.26), (0.84, 0.42)]), pt("98402f"))
    for i in range(4):
        c.drawRect(skia.Rect.MakeXYWH(0.28 + 0.115 * i, 0.47, 0.07, 0.09), pt("5a88b8" if v != 1 else "ffd880"))
        c.drawRect(skia.Rect.MakeXYWH(0.28 + 0.115 * i, 0.60, 0.07, 0.11), pt("5a88b8" if v != 1 else "ffd880"))
    for a, b, r in ((0.10, 0.62, 0.09), (0.90, 0.60, 0.11), (0.16, 0.70, 0.06)):
        c.drawPath(ell(a, b, r * 0.8, r), pt("3c7a4c")), c.drawPath(ell(a - 0.02, b - 0.03, r * 0.4, r * 0.5), pt("6cb070", 0.8))
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), pt("ffffff", 1, 0.16)), c.drawRect(skia.Rect.MakeXYWH(x - 0.08, y - 0.08, w + 0.16, h + 0.16), pt("8a8a9c", 0.8, 0.03))


def zayavka(c):
    """Заявка на кредит: таблица, снимок виллы, оттиск."""
    blank(c), head(c)
    lab(c, "ЗАЯВКА НА КРЕДИТ", PW / 2, 4.5, 0.86, FB, pt(INKC))
    house(c, 13.0, 6.0, 6.2, 4.6, 0)
    for i, (a, b) in enumerate((("Заёмщик", "ООО «Посёлок»"), ("Сумма", "24 000 000 €"), ("Срок", "36 месяцев"), ("Объект", "3 участка"), ("Домов", "24 виллы"))):
        y = 6.4 + i * 0.95
        lab(c, a, 1.7, y, 0.28, SA, pt(INKC, 0.8), 0), lab(c, b, 5.2, y, 0.32, SB, pt(INKC), 0)
        c.drawLine(1.6, y + 0.45, 12.2, y + 0.45, pt(INKC, 0.35, 0.02))
    y = lines(c, 1.7, 12.3, PW - 3.4, 9, seed=1)
    for i, s in enumerate(("Паспорт заёмщика", "Выписка по счёту", "План участков", "Акт осмотра участков")):
        y0 = 18.9 + i * 0.95
        c.drawRect(skia.Rect.MakeXYWH(1.7, y0 - 0.25, 0.5, 0.5), pt(INKC, 0.9, 0.05))
        lab(c, s, 2.6, y0, 0.30, SA, pt(INKC), 0)
        if i < 3:
            c.drawPath(poly([(1.8, y0 - 0.02), (1.98, y0 + 0.20), (2.36, y0 - 0.34)], False), pt("2a43a8", 1, 0.10))
    c.drawPath(rr(1.4, 21.32, 8.6, 0.92, 0.3), pt(RED, 0.9, 0.09))  # не отмечен
    lab(c, "Дата ______________", 1.7, 25.6, 0.3, F_, pt(INKC), 0), lab(c, "Подпись", 9.4, 25.6, 0.3, F_, pt(INKC), 0)
    c.drawLine(11.6, 25.8, 18.6, 25.8, pt(INKC, 0.8, 0.03)), sign(c, 12.4, 25.7, 1.1, seed=1)
    mark(c, "СРОЧНО", 15.2, 20.6, 6.4, 1.9, -9)


def smeta(c):
    """Смета: таблица с цифрами."""
    blank(c, "f8f5ee", "ebe6dc"), head(c, "Отдел смет", "Приложение 2")
    lab(c, "СМЕТА СТРОИТЕЛЬСТВА", PW / 2, 4.4, 0.78, FB, pt(INKC))
    q = rnd(8)
    X = (1.6, 3.0, 11.6, 14.6, 19.4)
    c.drawRect(skia.Rect.MakeLTRB(X[0], 5.6, X[-1], 6.6), pt(BLUE, 0.9))
    for x, s in ((2.3, "№"), (7.3, "Работы"), (13.1, "Домов"), (17.0, "Сумма, €")):
        lab(c, s, x, 6.1, 0.32, SB, pt("ffffff"))
    W_ = ("Подготовка участков", "Дороги и освещение", "Фундаменты", "Стены и крыши", "Вода и канализация", "Электричество", "Окна и двери", "Отделка", "Бассейны", "Озеленение", "Забор и охрана", "Ворота посёлка", "Проверка участков")
    for i, s in enumerate(W_):
        y = 7.15 + i * 1.02
        if i % 2:
            c.drawRect(skia.Rect.MakeLTRB(X[0], y - 0.51, X[-1], y + 0.51), pt("b8c4e4", 0.35))
        lab(c, str(i + 1), 2.3, y, 0.30, SA, pt(INKC)), lab(c, s, 3.3, y, 0.30, SA, pt(INKC), 0)
        lab(c, "24" if i < 12 else "—", 13.1, y, 0.30, SA, pt(INKC))
        lab(c, f"{int(q.integers(200, 3900)) * 1000:,}".replace(",", " ") if i < 12 else "не проведена", 19.1, y, 0.30, SB, pt(INKC if i < 12 else RED), 1)
    for x in X:
        c.drawLine(x, 5.6, x, 7.15 + 12.5 * 1.02, pt(INKC, 0.6, 0.035))
    for i in range(14):
        c.drawLine(X[0], 6.64 + i * 1.02, X[-1], 6.64 + i * 1.02, pt(INKC, 0.35, 0.02))
    lab(c, "ИТОГО", 3.3, 20.9, 0.42, SB, pt(INKC), 0), lab(c, "24 000 000", 19.1, 20.9, 0.52, SB, pt(INKC), 1)
    lines(c, 1.7, 22.3, PW - 3.4, 4, seed=4)
    sign(c, 3.0, 26.8, 1.0, seed=2), seal(c, 15.6, 25.9, 1.75)


def otchet(c):
    """Отчёт: столбики, круг, выводы."""
    blank(c, "fafaf8", "eceaf0"), head(c, "Аналитика", "Стр. 4 из 31")
    lab(c, "ОТЧЁТ ПО КРЕДИТАМ", 1.7, 4.3, 0.74, SB, pt(INKC), 0)
    V = (0.35, 0.52, 0.47, 0.66, 0.78, 0.72, 0.95)
    c.drawRect(skia.Rect.MakeXYWH(1.6, 5.4, 11.4, 7.2), pt("e4e8f6"))
    for i in range(6):
        c.drawLine(1.9, 11.9 - i * 1.05, 12.7, 11.9 - i * 1.05, pt("8a94c0", 0.5, 0.02))
    for i, v in enumerate(V):
        x = 2.5 + i * 1.48
        c.drawRect(skia.Rect.MakeXYWH(x, 11.9 - 5.6 * v, 0.92, 5.6 * v), pt(sh=lin(0, 11.9 - 5.6 * v, 0, 11.9, ["ff9a4a" if i == 6 else "5a86e0", "e06a30" if i == 6 else "2c4ea8"])))
        lab(c, str(2008 + i)[2:], x + 0.46, 12.25, 0.22, SA, pt(INKC))
    a = -90
    for v, col in ((0.42, "2c4ea8"), (0.27, "ff8a3c"), (0.18, "3aa880"), (0.13, "b8c0dc")):
        P = skia.Path()
        P.moveTo(16.4, 8.6), P.arcTo(skia.Rect.MakeLTRB(13.9, 6.1, 18.9, 11.1), a, 360 * v, False), P.close()
        c.drawPath(P, pt(col)), c.drawPath(P, pt("ffffff", 1, 0.06))
        a += 360 * v
    c.drawCircle(16.4, 8.6, 1.05, pt("f4f3f4")), lab(c, "42 %", 16.4, 8.6, 0.42, SB, pt(INKC))
    y = lines(c, 1.7, 13.9, PW - 3.4, 6, seed=2, f=SA, h=0.25)
    c.drawPath(kit.curve([(1.8 + i * 1.38, 20.6 - 1.9 * v - 0.3 * sin(i)) for i, v in enumerate(np.linspace(0, 1, 13))]), pt("ff7a30", 1, 0.13))
    c.drawLine(1.7, 21.2, 19.2, 21.2, pt(INKC, 0.8, 0.04)), c.drawLine(1.7, 17.8, 1.7, 21.2, pt(INKC, 0.8, 0.04))
    lines(c, 1.7, 22.6, PW - 3.4, 7, seed=5, f=SA, h=0.25)


def pismo(c):
    """Деловое письмо с подписью и печатью."""
    blank(c, "fdf9f0", "f2eadc"), head(c, "Секретариат", "Исх. № 1184")
    lab(c, "Начальнику кредитного отдела", PW - 1.7, 4.4, 0.32, F_, pt(INKC), 1), lab(c, "М. Андрееву", PW - 1.7, 5.05, 0.36, FB, pt(INKC), 1)
    lab(c, "Уважаемый коллега!", 1.7, 6.9, 0.38, FB, pt(INKC), 0)
    y = 8.0
    for i in range(4):
        y = lines(c, 1.7, y, PW - 3.4, 4 + i % 2, seed=7 + i * 3) + 0.35
    lab(c, "Напоминаем третий раз:", 1.7, 21.3, 0.36, FB, pt(RED), 0), lab(c, "участки до сих пор никто не осмотрел.", 1.7, 22.0, 0.36, FB, pt(RED), 0)
    c.drawLine(1.7, 22.35, 13.4, 22.35, pt(RED, 0.9, 0.07))
    lab(c, "С уважением,", 1.7, 24.2, 0.32, F_, pt(INKC), 0)
    sign(c, 5.4, 25.8, 1.2, seed=3), seal(c, 15.2, 25.0, 1.9)


def kadastr(c):
    """Кадастровый план: участки, дороги, река, номера."""
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt("eef0dc"))
    q = rnd(6)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(1.2, 3.6, 18.6, 20.6))
    c.drawRect(skia.Rect.MakeXYWH(1.2, 3.6, 18.6, 20.6), pt("dfe6bc"))
    for i in range(30):
        c.drawPath(ell(q.uniform(1, 20), q.uniform(3, 24), q.uniform(0.8, 2.6), q.uniform(0.5, 1.6)), pt("b8d090", 0.6))
    c.drawPath(kit.curve([(0, 20), (5, 17.5), (9, 19), (14, 15.5), (21, 17)]), pt("7ab8e0", 1, 1.3)), c.drawPath(kit.curve([(0, 20), (5, 17.5), (9, 19), (14, 15.5), (21, 17)]), pt("b8e0f4", 0.9, 0.5))
    for P in ([(0, 9), (7, 10.5), (13, 9.0), (21, 10.4)], [(9, 3), (8.6, 10.6), (10.4, 17), (10, 25)]):
        c.drawPath(kit.curve(P), pt("8a8478", 1, 0.62)), c.drawPath(kit.curve(P), pt("fffbe8", 1, 0.44))
    for i, (P, col, n) in enumerate((([(1.8, 4.4), (7.8, 4.2), (7.6, 9.4), (2.2, 8.6)], "e8b060", "1"), ([(11.2, 11.2), (18.8, 11.6), (18.2, 14.4), (12.4, 14.9)], "e88a70", "2"), ([(2.2, 11.6), (8.4, 12.2), (8.8, 16.6), (2.6, 16.4)], "a890d0", "3"))):
        c.drawPath(poly(P), pt(col, 0.75)), c.drawPath(poly(P), pt("5a3a2c", 1, 0.09))
        x, y = np.mean(P, 0)
        c.drawCircle(x, y, 0.95, pt("fffbe8")), c.drawCircle(x, y, 0.95, pt("5a3a2c", 1, 0.07)), lab(c, n, x, y, 0.95, BLACK(), pt("5a3a2c"))
    for _ in range(26):
        x, y = q.uniform(11, 19), q.uniform(19, 23.6)
        c.drawRect(skia.Rect.MakeXYWH(x, y, 0.5, 0.4), pt("c07058")), c.drawRect(skia.Rect.MakeXYWH(x, y, 0.5, 0.4), pt("6a3428", 1, 0.04))
    c.restore()
    for i in range(20):
        c.drawLine(1.2 + i * 0.98, 3.6, 1.2 + i * 0.98, 24.2, pt("6a7a58", 0.25, 0.02))
    for i in range(22):
        c.drawLine(1.2, 3.6 + i * 0.98, 19.8, 3.6 + i * 0.98, pt("6a7a58", 0.25, 0.02))
    c.drawRect(skia.Rect.MakeXYWH(1.2, 3.6, 18.6, 20.6), pt("3a3a34", 1, 0.09))
    lab(c, "КАДАСТРОВЫЙ ПЛАН", PW / 2, 2.2, 0.80, SB, pt("3a3a34"))
    for i, s in enumerate(("1 — поле, 12 га", "2 — ферма, 9 га", "3 — воинская часть, 21 га")):
        lab(c, s, 1.6, 25.3 + i * 0.75, 0.34, SA, pt("3a3a34"), 0)
    seal(c, 16.6, 26.6, 1.7, "3a55b4")


def akt(c):
    """Акт осмотра: пустые строки, осмотра не было."""
    blank(c, "f6f2e8", "e8e0d2"), head(c, "Служба проверки", "Форма 17")
    lab(c, "АКТ ОСМОТРА УЧАСТКОВ", PW / 2, 4.6, 0.80, FB, pt(INKC))
    for i, s in enumerate(("Участок 1, поле", "Участок 2, ферма", "Участок 3, воинская часть")):
        y = 6.6 + i * 4.2
        lab(c, s, 1.7, y, 0.38, SB, pt(INKC), 0)
        for j, w in enumerate(("Дата выезда", "Состояние земли", "Кто осмотрел")):
            lab(c, w, 1.7, y + 0.95 + j * 0.92, 0.29, SA, pt(INKC, 0.85), 0), c.drawLine(6.6, y + 1.12 + j * 0.92, 19.2, y + 1.12 + j * 0.92, pt(INKC, 0.7, 0.03))
        lab(c, "?", 13.0, y + 1.75, 2.0, BLACK(), pt(RED, 0.28))
    mark(c, "НЕ ЗАПОЛНЕН", 10.6, 21.2, 12.6, 2.6, -6)
    lines(c, 1.7, 24.4, PW - 3.4, 3, seed=9)
    lab(c, "Подпись проверяющего", 1.7, 27.4, 0.3, F_, pt(INKC), 0), c.drawLine(7.2, 27.6, 14.6, 27.6, pt(INKC, 0.8, 0.03))


def snimki(c):
    """Лист со снимками трёх участков."""
    blank(c, "f4f0e6", "e4dccc")
    lab(c, "Снимки участков", 1.6, 1.9, 0.66, FB, pt(INKC), 0)
    for i in range(2):
        for j in range(3):
            house(c, 1.7 + 9.2 * i, 3.4 + 7.6 * j, 8.2, 5.8, i + j)
            lab(c, f"Дом {i + 2 * j + 1}, {(240, 310, 420)[j]} м²", 1.9 + 9.2 * i, 9.85 + 7.6 * j, 0.32, SA, pt(INKC), 0)
    lines(c, 1.7, 27.0, PW - 3.4, 3, seed=11, f=SA)


def tablica(c):
    """Распечатка: сплошные цифры на листе в полоску."""
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt("f4f6ee"))
    q = rnd(14)
    for i in range(34):
        y = 2.6 + i * 0.78
        if i % 2:
            c.drawRect(skia.Rect.MakeXYWH(0.9, y - 0.39, PW - 1.8, 0.78), pt("bfe0c8", 0.6))
        lab(c, f"{int(q.integers(1000, 9999))}-{int(q.integers(10, 99))}", 1.3, y, 0.25, kit.SANS(), pt("2c3a34"), 0)
        for k in range(5):
            lab(c, f"{int(q.integers(100, 99999)):,}".replace(",", " "), 7.6 + k * 2.95, y, 0.25, kit.SANS(), pt(RED if q.random() < 0.10 else "2c3a34"), 1)
    for i in range(27):
        for x in (0.45, PW - 0.45):
            c.drawCircle(x, 1.0 + i * 1.07, 0.17, pt("8a9484", 0.8))
    lab(c, "ОСТАТКИ ПО КРЕДИТАМ", 1.3, 1.4, 0.40, SB, pt("2c3a34"), 0)
    c.drawPath(ell(14.6, 11.8, 2.2, 0.62), pt(RED, 0.9, 0.10))


DOCS = dict(заявка=zayavka, смета=smeta, отчёт=otchet, письмо=pismo, кадастр=kadastr, акт=akt, снимки=snimki, таблица=tablica, договор=r01.page)
NAMES = list(DOCS)


def fill(tx, k=34):
    for n, f in DOCS.items():
        tx.add("д_" + n, PW, PH, f, k)


LIST = mat2("f6efe2", "e2d8c8", "77719a", "3a3454", "ffffff", "b0a0b4", tex=1, hiw=0, line=0.55, hard=0)
KRAI = mat2("efe8da", "d2c8bc", "6c6690", "3a3454", "ffffff", "a89cb4", hiw=0, line=0.75, hard=0)
SKREP = mat2("eef2ff", "a8b2d8", "4c5690", "1a2048", "ffffff", "90a0dc", hard=0, hiw=1.0, line=0.4)
ZAZH = mat2("454c6c", "23283e", "0c0f1c", "05060c", "aab4dc", "444e78", hard=0, hiw=1.0, line=0.5)
LEN = [mat2(a, b, d, "1a1024", "ffffff", b, hiw=0.3, line=0.5, hard=0) for a, b, d in (("ff7a5a", "e04a3c", "6a1c34"), ("ffd84a", "eab02c", "7a4c2c"), ("6ad0a0", "36a478", "144a48"), ("6aa8f4", "3a74cc", "18305c"))]
KART = [mat2(a, b, "241a38", "0e0a1c", h, "6a628c", hiw=0.35, line=0.7, hard=0, tex=1) for a, b, h in (("c84a4c", "9a3040", "ffb0a0"), ("4f7cc4", "365a9a", "bcd4ff"), ("44937e", "2e6a60", "a8ecd4"), ("d09a54", "a47446", "ffe4a8"), ("7866b0", "564a8a", "ccc0ff"))]


def cover(c, i=0, s="ДЕЛО", n=""):
    """Обложка картонной папки: тиснение, ярлык, завязки."""
    a, b = (("c84a4c", "9a3040"), ("4f7cc4", "365a9a"), ("44937e", "2e6a60"), ("d09a54", "a47446"), ("7866b0", "564a8a"))[i]
    w, h = 23.0, 31.0
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, w, h, [cmix(a, "ffffff", 0.08), b])))
    q = rnd(i)
    for _ in range(520):
        x, y = q.uniform(0, w), q.uniform(0, h)
        c.drawLine(x, y, x + q.uniform(0.1, 0.7), y + q.uniform(-0.15, 0.15), pt("000000" if q.random() < 0.6 else "ffffff", q.uniform(0.05, 0.16), 0.04))
    c.drawPath(rr(0.5, 0.5, w - 1, h - 1, 0.4), pt("000000", 0.25, 0.08))
    c.drawPath(rr(3.2, 5.2, w - 6.4, 7.6, 0.25), pt("000000", 0.25, blur=0.2)), c.drawPath(rr(3.2, 5.0, w - 6.4, 7.6, 0.25), pt("f8f0dc")), c.drawPath(rr(3.55, 5.35, w - 7.1, 6.9, 0.15), pt(b, 0.9, 0.08))
    fitl(c, s, w / 2, 7.6, 1.7, w - 8.6, BLACK(), pt("2a2440"))
    if n:
        fitl(c, n, w / 2, 10.4, 0.72, w - 8.6, SB, pt(b))
    for x in (4.6, w - 4.6):
        c.drawCircle(x, 27.6, 0.34, pt("e8d8b0")), c.drawCircle(x, 27.6, 0.16, pt("2a1a24"))


PAPKI = (("ДЕЛО № 214", "загородный клуб"), ("ДЕЛО № 377", "торговый центр"), ("ДЕЛО № 402", "автосалон"), ("ДЕЛО № 415", "гостиница"), ("ДЕЛО № 288", "жилой дом"))


def fillc(tx, k=26):
    for i, (s, n) in enumerate(PAPKI):
        tx.add(f"п_{i}", 23, 31, lambda c, i=i, s=s, n=n: cover(c, i, s, n), k)


def listok(tx, name, u, n=1, m=None, t=0.05):
    """Пачка в t толщиной с документом сверху; u — единиц на сантиметр. Низ в нуле."""
    g = Geo()
    w, h = PW * u, PH * u
    m = LIST if m is None else m
    g.box((0, 0, t / 2), (w, h, t), KRAI)
    g.face([(-w / 2, -h / 2, t + 0.002), (w / 2, -h / 2, t + 0.002), (w / 2, h / 2, t + 0.002), (-w / 2, h / 2, t + 0.002)], m, tx.full("д_" + name))
    return g.done()


def skrepka(u):
    """Канцелярская скрепка; середина в нуле, лежит на листе."""
    P = [(-0.30, 0.9), (-0.30, -1.2), (-0.1, -1.6), (0.18, -1.6), (0.38, -1.2), (0.38, 1.1), (0.16, 1.5), (-0.08, 1.5), (-0.22, 1.2)]
    Q = [(x * u, y * u) for x, y in P]
    import desk

    S = desk.smooth(Q, 5)
    g = Geo()
    g.tube([(x, y, 0.05 * u) for x, y in S], 0.055 * u, SKREP, 6)
    return g.done()


def zazhim(u):
    """Чёрный зажим на краю пачки."""
    g = Geo()
    a = [(-0.9, 0.0), (0.9, 0.0), (0.9, 0.42), (-0.9, 0.42)]
    g.box((0, 0, 0), (2.6 * u, 1.1 * u, 0.75 * u), ZAZH, ch=0.12 * u)
    for s in (-1, 1):
        P = [(-0.7, 0.5), (-0.6, 1.9), (-0.25, 2.3), (0.25, 2.3), (0.6, 1.9), (0.7, 0.5)]
        import desk

        S = desk.smooth([(x * u, y * u) for x, y in P], 5)
        g.tube([(x, y - 0.6 * u, s * (0.30 + 0.05) * u) for x, y in S], 0.075 * u, SKREP, 6)
    return g.done()


def papka(tx, i, u, T, seed=0):
    """Картонная папка с бумагами: листы торчат, цветные закладки. Низ в нуле."""
    q = rnd(seed + 7 * i)
    g = Geo()
    w, h = 23.0 * u, 31.0 * u
    c = KART[i]
    F0 = tx.uv(f"п_{i}", (0.2, 0.2))[0]
    rbox(g, (0, 0, 0.03), (w, h, 0.06), 0.028, c, n=2)
    z = 0.06
    while z < T - 0.10:
        t = min(q.uniform(0.05, 0.10), T - 0.06 - z)
        g.box((q.uniform(-0.05, 0.12), q.uniform(-0.08, 0.08), z + t / 2), (PW * u * 1.02, PH * u * 1.0, t * 0.9), KRAI, R_("z", q.normal(0, 0.9)))
        z += t
    for k in range(4):
        g.box((w / 2 + 0.02, h * (0.32 - 0.19 * k) + q.uniform(-0.1, 0.1), T * q.uniform(0.3, 0.8)), (0.42, 0.62, 0.03), LEN[int(q.integers(4))])
    rbox(g, (0, 0, T - 0.03), (w, h, 0.06), 0.028, c, n=2, uv=rect(tx, f"п_{i}"))
    rbox(g, (-w / 2 + 0.02, 0, T / 2), (0.10, h, T), 0.045, c, n=2)
    for a in g.U:  # у гладких мест обложки — цвет картона
        a[a[:, 0] < 0] = F0
    n = g.done()
    # листам и закладкам рисунок не нужен
    k = np.isin(n["G"], [KRAI, *LEN])
    idx = np.unique(n["T"][k])
    n["U"][idx] = -1.0
    return n


def polet(tx, name, u, bend, tw=0.0, m=None):
    """Летящий лист: прогнут на bend, скручен на tw. Середина в нуле."""
    g = Geo()
    w, h = PW * u, PH * u

    def f(a, b):
        x, y = (a - 0.5) * w, (0.5 - b) * h
        z = bend * np.cos((b - 0.5) * pi * 1.6) + tw * (a - 0.5) * (b - 0.5) * 4
        return x, y, z

    grid(g, f, 6, 10, LIST if m is None else m, rect(tx, "д_" + name), flip=True)
    return g.done()


if __name__ == "__main__":
    import sys

    tx = Tex(4096, 3200)
    fill(tx, 34), fillc(tx, 20)
    a = tx.done()
    cv2.imwrite(sys.argv[1], cv2.resize(a[..., 2::-1], None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), [1, 90])
