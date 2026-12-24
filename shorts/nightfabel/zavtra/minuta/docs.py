"""Бумаги, экраны и план клуба: печатаются картинкой на листах и стекле реквизита."""
import os, math, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

A = Path(os.environ["NF_ASSETS"])
P = A / "P"
F = A / "fonts"
TT = Path(__file__).resolve().parents[4] / "tools/tt_demo_fonts"


def f(n, s, w=None):
    q = F / n if (F / n).exists() else TT / n
    t = ImageFont.truetype(str(q), s)
    if w:
        try:
            t.set_variation_by_axes([w])
        except Exception:
            pass
    return t


SB, SR, OR = "PT_Serif-Web-Bold.ttf", "PT_Serif-Web-Regular.ttf", "Oranienbaum-Regular.ttf"
NB, NR = "PT_Sans-Web-Bold.ttf", "PT_Sans-Web-Regular.ttf"


def mid(d, x, y, t, font, c, sp=0):
    if sp:
        w = sum(font.getlength(k) + sp for k in t) - sp
        q = x - w / 2
        for k in t:
            d.text((q, y), k, c, font, anchor="lm")
            q += font.getlength(k) + sp
    else:
        d.text((x, y), t, c, font, anchor="mm")


def para(d, x, y, w, t, font, c, lh):
    line = ""
    for k in t.split():
        q = (line + " " + k).strip()
        if font.getlength(q) > w:
            ws = line.split()
            gap = (w - sum(font.getlength(z) for z in ws)) / max(1, len(ws) - 1)
            px = x
            for z in ws:
                d.text((px, y), z, c, font)
                px += font.getlength(z) + gap
            y += lh
            line = k
        else:
            line = q
    d.text((x, y), line, c, font)
    return y + lh


INK, RED, GOLD, GREY = (24, 26, 36), (134, 22, 36), (150, 104, 44), (92, 92, 102)


def head(d, W, y=190):
    # Знак банка: ромб с окнами-этажами.
    x = W / 2
    d.polygon([(x, y - 74), (x + 58, y), (x, y + 74), (x - 58, y)], outline=GOLD, width=7)
    for i, k in enumerate((-26, 0, 26)):
        h = (34, 52, 34)[i]
        d.rectangle((x + k - 8, y + 26 - h, x + k + 8, y + 26), fill=GOLD)
    mid(d, x, y + 122, "МЕГАПОЛИС", f(OR, 64), INK, 22)
    mid(d, x, y + 172, "МЕЖДУНАРОДНЫЙ КОММЕРЧЕСКИЙ БАНК · МОСКВА", f(NB, 24), GREY, 5)
    d.line((150, y + 214, W - 150, y + 214), GOLD, 4)
    d.line((150, y + 223, W - 150, y + 223), GOLD, 1)


def contract():
    W, H = 2480, 3508
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    s = 1.42
    head2 = Image.new("RGB", (1746, 460), "white")
    head(ImageDraw.Draw(head2), 1746)
    im.paste(head2.resize((2480, 653), Image.LANCZOS), (0, 0))
    d = ImageDraw.Draw(im)
    mid(d, W / 2, 800, "КРЕДИТНЫЙ ДОГОВОР", f(SB, 150), INK, 6)
    mid(d, W / 2, 930, "№ 421 / 12", f(SR, 66), GREY)
    d.text((220, 1010), "г. Москва", INK, f(SR, 56))
    d.text((W - 220, 1010), "2012 год", INK, f(SR, 56), anchor="ra")
    y = 1130
    t = f(SR, 50)
    y = para(d, 220, y, W - 440, "Банк «Мегаполис», именуемый в дальнейшем «Кредитор», и компания-застройщик, именуемая в дальнейшем «Заёмщик», заключили настоящий договор о нижеследующем. Кредитор предоставляет Заёмщику денежные средства на строительство жилого посёлка", t, INK, 72)
    mid(d, W / 2, y + 60, "«РАЙ МИЛЛИОНЕРОВ»", f(OR, 128), INK, 8)
    y += 170
    d.rectangle((220, y, W - 220, y + 330), outline=RED, width=9)
    d.rectangle((238, y + 18, W - 238, y + 312), outline=RED, width=2)
    mid(d, W / 2, y + 70, "СУММА КРЕДИТА", f(NB, 44), RED, 14)
    mid(d, W / 2, y + 200, "24 000 000 €", f(SB, 210), RED, 6)
    y += 400
    for a, b in (("ОБЕСПЕЧЕНИЕ", "залог земельного участка под посёлок"), ("ОБСЛЕДОВАНИЕ УЧАСТКА", "не проводилось")):
        d.text((220, y), a, GREY, f(NB, 46))
        w = f(NB, 46).getlength(a)
        d.text((W - 220, y), b, INK, f(SB if "не" in b else SR, 54), anchor="ra")
        for x in range(int(240 + w), int(W - 240 - f(SR, 54).getlength(b)), 16):
            d.ellipse((x, y + 48, x + 3, y + 51), GREY)
        y += 96
    y += 26
    y = para(d, 220, y, W - 440, "Заёмщик обязуется возвратить полученную сумму и уплатить проценты в сроки, указанные в приложении. Ответственность за проверку предмета залога несёт руководитель кредитного отдела, подписавший настоящий договор.", t, INK, 72)
    y += 60
    d.text((220, y), "ОТ БАНКА", GREY, f(NB, 46))
    d.text((220, y + 62), "Глава кредитного отдела", INK, f(SR, 56))
    d.line((220, y + 330, 1430, y + 330), INK, 4)
    d.text((220, y + 350), "М. АНДРЕЕВ", INK, f(NB, 50))
    d.text((1430, y + 350), "подпись", GREY, f(NR, 42), anchor="ra")
    print("sign line", 220, y + 330, 1430, "of", W, H)
    im.save(P / "contract.png")


def credit():
    W, H = 1240, 1754
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    head(d, W, 150)
    mid(d, W / 2, 450, "КРЕДИТНЫЙ КОМИТЕТ", f(SB, 66), INK, 3)
    r = random.Random(3)
    y = 540
    for i, (a, b) in enumerate((("Торговый центр, Химки", "ОДОБРЕНО"), ("Бизнес-парк, Дубровка", "ОДОБРЕНО"), ("Гостиница, Сочи", "ОТКАЗ"), ("Склад, Подольск", "ОДОБРЕНО"), ("Посёлок «Рай миллионеров»", "НА ПОДПИСЬ"))):
        d.text((110, y), a, INK, f(SR, 38))
        d.text((W - 110, y), b, RED if b != "ОДОБРЕНО" else (30, 86, 62), f(NB, 34), anchor="ra")
        d.line((110, y + 62, W - 110, y + 62), (190, 188, 184), 2)
        y += 92
    y += 40
    para(d, 110, y, W - 220, "Решения подписывает глава кредитного отдела. Проверка залога проводится до выдачи средств. Сведения о заёмщиках не подлежат разглашению.", f(SR, 32), INK, 50)
    d.line((110, 1560, 660, 1560), INK, 3)
    d.text((110, 1575), "М. Андреев", INK, f(NB, 32))
    im.save(P / "doc_credit.png")


def dismissal():
    W, H = 1654, 2339
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    head(d, W, 190)
    mid(d, W / 2, 760, "ЗАЯВЛЕНИЕ", f(SB, 170), RED, 8)
    mid(d, W / 2, 900, "об увольнении", f(SR, 84), INK)
    y = 1060
    y = para(d, 190, y, W - 380, "Я, Макс Андреев, глава кредитного отдела, прошу уволить меня по собственному желанию.", f(SR, 64), INK, 98)
    d.line((190, 1800, 980, 1800), INK, 4)
    d.text((190, 1822), "подпись", GREY, f(NR, 44))
    d.text((W - 190, 1740), "2012", INK, f(SR, 60), anchor="ra")
    im.save(P / "dismissal.png")


def survey():
    """Акт осмотра участка: архивная машинопись со штампом."""
    W, H = 1654, 2339
    im = Image.new("RGB", (W, H), (226, 211, 178))
    d = ImageDraw.Draw(im)
    m = "PTM55FT.ttf"
    mid(d, W / 2, 240, "СОВЕРШЕННО СЕКРЕТНО", f(m, 62), RED, 6)
    mid(d, W / 2, 420, "АКТ ОСМОТРА УЧАСТКА", f(m, 84), INK, 2)
    y = 560
    for t in ("Объект: военный полигон.", "Назначение: химические боеприпасы.", "Захоронено: бочки.", "Годы: 1930-е.", "", "Строительство на участке", "ЗАПРЕЩЕНО."):
        d.text((190, y), t, RED if "ЗАПР" in t else INK, f(m, 66))
        y += 112
    im.save(P / "survey.png")


def screen(name, mode):
    """Экран iPhone, iOS 5: звонок."""
    W, H = 640, 960
    im = Image.new("RGB", (W, H), "black")
    d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H
        d.line((0, y, W, y), (int(22 + 26 * k), int(34 + 40 * k), int(52 + 48 * k)))
    # Мягкое пятно фото: силуэт контакта.
    b = Image.new("RGB", (W, H), "black")
    q = ImageDraw.Draw(b)
    d.rectangle((0, 0, W, 40), (0, 0, 0))
    d.text((14, 20), "RUS  3G", (230, 230, 230), f(NB, 26), anchor="lm")
    d.text((W / 2, 20), "22:47", (240, 240, 240), f(NB, 26), anchor="mm")
    d.rounded_rectangle((W - 62, 10, W - 16, 30), 4, outline=(230, 230, 230), width=2)
    d.rectangle((W - 58, 14, W - 32, 26), (120, 210, 110))
    for y in range(40, 236):
        k = (y - 40) / 196
        d.line((0, y, W, y), (int(48 - 20 * k), int(60 - 22 * k), int(78 - 24 * k)))
    mid(d, W / 2, 112, "Вадим", f(NB, 84), (255, 255, 255))
    mid(d, W / 2, 188, {"call": "вызов…", "talk": "00:04", "end": "вызов завершён"}[mode], f(NR, 40), (206, 216, 228))
    # Портрет-заглушка контакта: инициал в круге.
    cx, cy = W / 2, 470
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), (58, 104, 122))
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), outline=(190, 214, 220), width=6)
    mid(d, cx, cy + 4, "В", f(OR, 210), (250, 238, 214))
    d.rounded_rectangle((36, 792, W - 36, 908), 20, (176, 32, 30) if mode != "end" else (70, 82, 98), outline=(255, 170, 160), width=2)
    d.rounded_rectangle((40, 796, W - 40, 848), 18, (214, 74, 66) if mode != "end" else (104, 118, 136))
    mid(d, W / 2, 850, "Завершить" if mode != "end" else "Готово", f(NB, 52), (255, 255, 255))
    im.save(P / name)


def plan():
    """План клуба VOODOO на синьке: зал, бар, ложи, взносы."""
    W, H = 2100, 1485
    im = Image.new("RGB", (W, H), (22, 44, 62))
    d = ImageDraw.Draw(im)
    line, gold, cream = (118, 170, 190), (240, 196, 120), (240, 234, 218)
    for i in range(0, W, 35):
        d.line((i, 0, i, H), (30, 56, 76), 1)
    for i in range(0, H, 35):
        d.line((0, i, W, i), (30, 56, 76), 1)
    d.rectangle((36, 36, W - 36, H - 36), outline=gold, width=6)
    d.rectangle((54, 54, W - 54, H - 54), outline=line, width=2)
    cx, cy = 1400, 742
    for r, c, w in ((170, gold, 6), (192, line, 3), (350, line, 3), (368, gold, 5), (430, line, 3), (560, line, 3), (582, gold, 7), (600, line, 3)):
        for q in (0, 90, 180, 270):
            d.arc((cx - r, cy - r, cx + r, cy + r), q + 6, q + 84, c, w)
    for a in range(0, 360, 5):
        if a % 90 < 8 or a % 90 > 82:
            continue
        t = math.radians(a)
        x, y = cx + 398 * math.cos(t), cy + 398 * math.sin(t)
        d.ellipse((x - 13, y - 13, x + 13, y + 13), outline=cream, width=3)
        if a % 15 == 0:
            d.line((cx + 432 * math.cos(t), cy + 432 * math.sin(t), cx + 560 * math.cos(t), cy + 560 * math.sin(t)), gold, 3)
        if a % 10 == 0:
            x, y = cx + 232 * math.cos(t), cy + 232 * math.sin(t)
            d.ellipse((x - 12, y - 12, x + 12, y + 12), outline=gold, width=4)
    for q in (0, 90, 180, 270):
        for k in range(9):
            t = math.radians(q)
            r = 372 + k * 26
            nx, ny = -math.sin(t), math.cos(t)
            x, y = cx + r * math.cos(t), cy + r * math.sin(t)
            d.line((x - nx * 38, y - ny * 38, x + nx * 38, y + ny * 38), line, 3)
    mid(d, cx, cy, "БАР", f(OR, 96), gold, 8)
    mid(d, cx, cy + 296, "ТАНЦПОЛ", f(NB, 34), cream, 12)
    mid(d, 400, 250, "VOODOO", f(OR, 170), gold, 10)
    mid(d, 400, 360, "ПЛАН ГЛАВНОГО ЗАЛА", f(NB, 34), cream, 7)
    d.line((110, 420, 690, 420), gold, 4)
    y = 500
    for a, b in (("Мебель", "Италия"), ("Дизайн", "Япония"), ("Открытие", "через месяц")):
        d.text((110, y), a, line, f(NR, 46))
        d.text((690, y), b, cream, f(NB, 46), anchor="ra")
        d.line((110, y + 66, 690, y + 66), (60, 92, 112), 2)
        y += 92
    d.rectangle((110, 830, 690, 1050), outline=gold, width=7)
    mid(d, 400, 882, "ДОЛЯ ПАРТНЁРА", f(NB, 36), cream, 6)
    mid(d, 400, 978, "600 000 $", f(SB, 108), gold, 2)
    mid(d, 400, 1160, "МОСКВА · 2012", f(NB, 34), line, 8)
    im.save(P / "voodoo_plan.png")


JP = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"


def brush(im, pts, w, seed=1, dry=0.35, ink=(22, 20, 24)):
    """Мазок тушью: пучок волосков вдоль линии, к концу кисть сохнет."""
    r = random.Random(seed)
    d = ImageDraw.Draw(im, "RGBA")
    n = max(24, int(w * 0.9))
    hairs = [(r.uniform(-1, 1), r.uniform(0.35, 1.0), r.uniform(0, 6.28)) for _ in range(n)]
    m = len(pts)
    for o, load, ph in hairs:
        prev = None
        for i, (x, y) in enumerate(pts):
            k = i / (m - 1)
            x1, y1 = pts[min(i + 1, m - 1)]
            x0, y0 = pts[max(i - 1, 0)]
            l = math.hypot(x1 - x0, y1 - y0) or 1
            nx, ny = -(y1 - y0) / l, (x1 - x0) / l
            q = w / 2 * (0.72 + 0.28 * math.sin(math.pi * min(1, k * 1.15 + 0.12)))
            j = o * q + 1.2 * math.sin(k * 21 + ph)
            z = (x + nx * j, y + ny * j)
            gone = k > load + (1 - dry) * 0.62
            if prev and not gone:
                d.line((prev, z), (*ink, int(150 + 95 * load)), max(2, int(w / n * 2.6)))
            prev = z


def japan():
    """Эскиз клуба: круг кистью, столики, вертикальная подпись."""
    W, H = 1600, 2240
    im = Image.new("RGB", (W, H), (255, 255, 255))
    cx, cy, R = 800, 860, 520
    brush(im, [(cx + R * math.cos(a), cy + R * 0.97 * math.sin(a)) for a in [math.radians(118 + 338 * i / 160) for i in range(161)]], 118, 3, 0.55)
    brush(im, [(cx + 235 * math.cos(a), cy + 228 * math.sin(a)) for a in [math.radians(-60 + 325 * i / 90) for i in range(91)]], 44, 5, 0.4)
    for i in range(12):
        a = math.radians(30 * i + 8)
        b = [(cx + q * math.cos(a), cy + q * math.sin(a)) for q in [300 + 105 * k / 12 for k in range(13)]]
        brush(im, b, 16, 20 + i, 0.3)
        d = ImageDraw.Draw(im, "RGBA")
        x, y = cx + 372 * math.cos(a + 0.26), cy + 372 * math.sin(a + 0.26)
        d.ellipse((x - 19, y - 17, x + 19, y + 17), (22, 20, 24, 235))
    d = ImageDraw.Draw(im, "RGBA")
    ft = ImageFont.truetype(JP, 104)
    for k, ch in enumerate("ブードゥー"):
        if ch == "ー":
            brush(im, [(215 + 3 * math.sin(q), 1530 + 128 * k - 44 + 8.8 * q) for q in range(11)], 15, 60 + k, 0.2)
        else:
            d.text((215, 1530 + 128 * k), ch, (22, 20, 24, 240), ft, anchor="mm")
    ft2 = ImageFont.truetype(JP, 46)
    for k, ch in enumerate("光は闇の中で"):
        d.text((365, 1500 + 62 * k), ch, (22, 20, 24, 220), ft2, anchor="mm")
    d.text((980, 1540), "VOODOO", (22, 20, 24, 235), f(OR, 118), anchor="mm")
    d.text((980, 1630), "MOSCOW  2012", (22, 20, 24, 200), f(NR, 40), anchor="mm")
    for q in range(3):
        d.line((720, 1700 + 52 * q, 1240 - 90 * q, 1700 + 52 * q), (22, 20, 24, 90), 3)
    im = im.filter(ImageFilter.GaussianBlur(0.8))
    im.save(P / "japan.png")


def seal():
    """Оттиск печати: белые знаки на киновари. PNG с прозрачностью."""
    n = 520
    a = Image.new("L", (n, n), 0)
    d = ImageDraw.Draw(a)
    d.rounded_rectangle((18, 18, n - 18, n - 18), 34, 255)
    ft = ImageFont.truetype(JP, 236)
    for k, ch in enumerate("黒木"):
        for dx in (-5, 0, 5):
            for dy in (-5, 0, 5):
                d.text((n / 2 + dx, n * (0.27 + 0.46 * k) + dy), ch, 0, ft, anchor="mm")
    d.rounded_rectangle((36, 36, n - 36, n - 36), 24, None, 0, 9)
    r = random.Random(3)
    for _ in range(900):
        x, y, q = r.uniform(0, n), r.uniform(0, n), r.uniform(0.6, 3.2)
        d.ellipse((x - q, y - q, x + q, y + q), r.choice((0, 60, 120)))
    a = a.filter(ImageFilter.GaussianBlur(1.4))
    im = Image.new("RGBA", (n, n), (184, 30, 22, 255))
    im.putalpha(a)
    im.save(P / "seal.png")


def savings():
    """Страница тетради Вадима: сколько отложил, итог внизу."""
    W, H = 1184, 1600
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    for y in range(150, H, 74):
        d.line((0, y, W, y), (178, 200, 226), 3)
    d.line((150, 0, 150, H), (226, 150, 150), 4)
    r = random.Random(4)
    ft = f("MarckScript-Regular.ttf", 74)
    ink = (28, 44, 112)
    d.text((190, 118), "Отложено", ink, f("MarckScript-Regular.ttf", 96), anchor="lm")
    rows = [("2007", "38 000"), ("2008", "41 500"), ("2009", "29 000"), ("2010", "62 000"), ("2011", "78 500"), ("2012", "51 000")]
    for k, (a, b) in enumerate(rows):
        y = 318 + 148 * k
        d.text((230 + r.uniform(-5, 5), y), "+", ink, ft, anchor="lm")
        d.text((980 + r.uniform(-8, 8), y), b + " $", ink, ft, anchor="rm")
    assert sum(int(b.replace(" ", "")) for _, b in rows) == 300000
    y = 318 + 148 * 6 - 30
    d.line((190, y, 1000, y - 6), ink, 7)
    d.text((196, y + 92), "Всего", (150, 26, 34), f("MarckScript-Regular.ttf", 100), anchor="lm")
    d.text((1000, y + 92), "300 000 $", (150, 26, 34), f("MarckScript-Regular.ttf", 112), anchor="rm")
    d.line((560, y + 160, 1010, y + 150), (150, 26, 34), 7)
    im = im.filter(ImageFilter.GaussianBlur(0.7))
    im.save(P / "savings.png")


if __name__ == "__main__":
    todo = sys.argv[1:] or ["contract", "credit", "dismissal", "survey", "plan", "japan", "seal", "savings"]
    for n in todo:
        globals()[n]()
    if not sys.argv[1:]:
        for a, b in (("tel_call.png", "call"), ("tel_talk.png", "talk"), ("tel_end.png", "end")):
            screen(a, b)
