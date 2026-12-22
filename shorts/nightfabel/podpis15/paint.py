"""Рисунки для сцены: договор, печати, листы календаря, цифры, город. Всё рисует код (Pillow, numpy)."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

A = os.environ["POD"] + "/tex"
F = os.environ["FONTS"]
os.makedirs(A, exist_ok=True)
rnd = random.Random(7)


def font(n, s, w=None):
    f = ImageFont.truetype(f"{F}/{n}", s)
    if w:
        f.set_variation_by_axes([w])
    return f


SERIF, SERIFB, SANS, SANSB = "PT_Serif-Web-Regular.ttf", "PT_Serif-Web-Bold.ttf", "PT_Sans-Web-Regular.ttf", "PT_Sans-Web-Bold.ttf"
INK, RED, BLUE = (28, 32, 44), (198, 32, 28), (32, 62, 150)


def ctext(d, x, y, t, f, c=INK, a="mm"):
    d.text((x, y), t, font=f, fill=c, anchor=a)


def para(d, x, y, w, t, f, lh, c=INK):
    """Абзац по ширине."""
    line, out = [], []
    for q in t.split():
        if d.textlength(" ".join(line + [q]), font=f) > w:
            out.append(line)
            line = [q]
        else:
            line.append(q)
    out.append(line)
    for i, l in enumerate(out):
        if i < len(out) - 1 and len(l) > 1:
            g = (w - sum(d.textlength(q, font=f) for q in l)) / (len(l) - 1)
        else:
            g = d.textlength(" ", font=f)
        xx = x
        for q in l:
            d.text((xx, y), q, font=f, fill=c, anchor="ls")
            xx += d.textlength(q, font=f) + g
        y += lh
    return y


def seal(size, t1, t2, col):
    """Круглая печать с текстом по кругу."""
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = size / 2
    for r, w in ((0.485, 0.016), (0.455, 0.006), (0.30, 0.008)):
        d.ellipse([c - r * size, c - r * size, c + r * size, c + r * size], outline=col + (255,), width=max(2, int(w * size)))
    f = font(SANSB, int(size * 0.088))
    s = t1 + "  •  "
    for i, ch in enumerate(s):
        a = 2 * math.pi * i / len(s) - math.pi / 2
        g = Image.new("RGBA", (size // 6, size // 6), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((size // 12, size // 12), ch, font=f, fill=col + (255,), anchor="mm")
        g = g.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC)
        im.alpha_composite(g, (int(c + 0.375 * size * math.cos(a) - size // 12), int(c + 0.375 * size * math.sin(a) - size // 12)))
    f = font(SANSB, int(size * 0.075))
    for i, l in enumerate(t2.split("\n")):
        d.text((c, c + (i - (t2.count("\n")) / 2) * size * 0.095), l, font=f, fill=col + (255,), anchor="mm")
    return im


def worn(im, seed=1, lo=0.55, spots=0.05):
    """Краска печати легла неровно."""
    r = np.random.default_rng(seed)
    a = np.asarray(im).astype("f4")
    h, w = a.shape[:2]

    def noise(n):
        g = Image.fromarray((r.random((max(2, h // n), max(2, w // n))) * 255).astype("u1")).resize((w, h), Image.BICUBIC)
        return np.asarray(g).astype("f4") / 255

    n = 0.45 * noise(90) + 0.35 * noise(22) + 0.2 * noise(6)
    k = np.clip((n - n.min()) / (np.ptp(n) + 1e-6), 0, 1)
    m = lo + (1 - lo) * np.clip(k * 1.7, 0, 1)
    m *= np.where(noise(7) < spots * 3.2, 0.25, 1)
    a[..., 3] *= m
    return Image.fromarray(a.clip(0, 255).astype("u1"))


def contract():
    W, H = 2480, 3508
    im = Image.new("RGB", (W, H), (250, 246, 236))
    d = ImageDraw.Draw(im)
    d.rectangle([150, 150, W - 150, 168], fill=(24, 74, 84))
    ctext(d, 150, 250, "КОММЕРЧЕСКИЙ БАНК", font(SANSB, 54), (24, 74, 84), "ls")
    ctext(d, W - 150, 250, "Москва, 2012", font(SANS, 54), (90, 96, 108), "rs")
    ctext(d, W / 2, 440, "КРЕДИТНЫЙ ДОГОВОР", font(SERIFB, 150))
    ctext(d, W / 2, 570, "посёлок «Рай миллионеров»", font(SERIF, 84), (70, 74, 86))
    f, fb = font(SERIF, 60), font(SERIFB, 66)
    y = 760
    for h, t in (
        ("1. Предмет договора", "Банк выдаёт заёмщику деньги на строительство посёлка «Рай миллионеров», а заёмщик обязуется вернуть их в срок и заплатить проценты."),
        ("2. Сумма", "Двадцать четыре миллиона евро. Деньги перечисляются одним платежом в день подписания."),
        ("3. Залог", "В залог банку передаются три земельных участка. Участки осмотрены, документы проверены, замечаний у кредитного отдела нет."),
        ("4. Ответственность", "За проверку залога отвечает сотрудник банка, который ставит подпись ниже."),
    ):
        ctext(d, 200, y, h, fb, INK, "ls")
        y = para(d, 200, y + 96, W - 400, t, f, 86) + 70
    d.rectangle([200, 2170, W - 200, 2380], fill=(228, 236, 230), outline=(24, 74, 84), width=5)
    ctext(d, 250, 2275, "ИТОГО", font(SANSB, 84), (24, 74, 84), "lm")
    ctext(d, W - 250, 2275, "24 000 000 €", font(SANSB, 118), INK, "rm")
    # подписи
    ctext(d, 200, 2660, "От банка", font(SERIFB, 72), INK, "ls")
    d.line([200, 2990, 1420, 2990], fill=INK, width=6)
    ctext(d, 200, 3050, "подпись", font(SERIF, 50), (110, 114, 124), "ls")
    ctext(d, 1600, 2660, "Заёмщик", font(SERIFB, 72), INK, "ls")
    d.line([1600, 2990, W - 200, 2990], fill=INK, width=6)
    im = im.convert("RGBA")
    s = worn(seal(620, "РАЙ МИЛЛИОНЕРОВ • МОСКВА", "ДЛЯ\nДОГОВОРОВ", (44, 84, 190)), 3, 0.6).rotate(14, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(s, (1660, 2640))
    # волокна бумаги, чуть-чуть
    r = np.random.default_rng(2)
    n = np.asarray(Image.fromarray((r.random((H // 3, W // 3)) * 255).astype("u1")).resize((W, H), Image.BILINEAR)).astype("f4") / 255
    a = np.asarray(im.convert("RGB")).astype("f4") * (0.985 + 0.03 * n[..., None])
    Image.fromarray(a.clip(0, 255).astype("u1")).save(A + "/contract.png")


def rubber(name, t, col, size=(1500, 600), fs=330, seed=5):
    W, H = size
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([18, 18, W - 18, H - 18], 46, outline=col + (255,), width=34)
    d.rounded_rectangle([72, 72, W - 72, H - 72], 24, outline=col + (255,), width=10)
    f = font("RussoOne-Regular.ttf", fs)
    while d.textlength(t, font=f) > W - 210:
        fs -= 6
        f = font("RussoOne-Regular.ttf", fs)
    d.text((W / 2, H / 2 + 4), t, font=f, fill=col + (255,), anchor="mm")
    worn(im, seed, 0.70, 0.035).save(f"{A}/{name}.png")


def folder():
    W, H = 1500, 2100
    im = Image.new("RGB", (W, H), (178, 44, 38))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 60, W - 60, H - 60], 40, outline=(226, 172, 84), width=12)
    d.rounded_rectangle([210, 330, W - 210, 1010], 26, fill=(250, 243, 226))
    d.rounded_rectangle([240, 360, W - 240, 980], 16, outline=(178, 44, 38), width=7)
    ctext(d, W / 2, 500, "РАЙ", font("RussoOne-Regular.ttf", 190), INK)
    ctext(d, W / 2, 680, "МИЛЛИОНЕРОВ", font("RussoOne-Regular.ttf", 118), INK)
    ctext(d, W / 2, 860, "24 000 000 €", font(SANSB, 128), (178, 44, 38))
    im.save(A + "/folder.png")


def digits():
    """Перекидные часы: карточка с цифрой, верх и низ берутся из одного рисунка."""
    for n in "0123":
        W, H = 900, 1200
        im = Image.new("RGB", (W, H), (30, 30, 36))
        d = ImageDraw.Draw(im)
        g = np.linspace(0, 1, H)[:, None, None]
        a = np.asarray(im).astype("f4") + 20 * (1 - g)
        im = Image.fromarray(np.broadcast_to(a, (H, W, 3)).clip(0, 255).astype("u1"))
        d = ImageDraw.Draw(im)
        d.text((W / 2, H / 2 + 10), n, font=font("RussoOne-Regular.ttf", 1080), fill=(255, 238, 208) if n != "0" else (255, 74, 54), anchor="mm")
        im.save(f"{A}/d{n}.png")


def calendar():
    """Отрывной календарь: листы апреля."""
    for n in range(1, 25):
        W, H = 700, 860
        im = Image.new("RGB", (W, H), (252, 248, 238))
        d = ImageDraw.Draw(im)
        hol = n % 7 in (0, 1)
        d.rectangle([0, 0, W, 170], fill=RED if hol else (24, 92, 104))
        ctext(d, W / 2, 88, "АПРЕЛЬ", font("RussoOne-Regular.ttf", 116), (255, 250, 238))
        ctext(d, W / 2, 470, str(n), font("RussoOne-Regular.ttf", 440), RED if hol else INK)
        ctext(d, W / 2, 770, ["воскресенье", "понедельник", "вторник", "среда", "четверг", "пятница", "суббота"][(n - 1) % 7], font(SANSB, 72), (110, 114, 124))
        im.save(f"{A}/c{n:02d}.png")


def number(n):
    W = 512
    im = Image.new("RGB", (W, W), (250, 244, 228))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([22, 22, W - 22, W - 22], 60, outline=(200, 40, 34), width=26)
    ctext(d, W / 2, W / 2 + 4, str(n), font("RussoOne-Regular.ttf", 400), (28, 32, 44))
    im.save(f"{A}/n{n}.png")


def city(name, sky, sun, tower, win, lit=0.55, seed=4):
    """Город за окном: небо, солнце, три ряда домов с окнами. Размыт, чтобы не спорил с предметами на столе."""
    W, H = 1600, 1600
    g = np.linspace(0, 1, H)
    c = np.array([[int(h[i : i + 2], 16) for i in (0, 2, 4)] for h in sky], "f4")
    p = np.linspace(0, 1, len(sky))
    a = np.stack([np.interp(g, p, c[:, i]) for i in range(3)], 1)[:, None].repeat(W, 1)
    if sun:
        x, y, r, col = sun
        Y, X = np.mgrid[0:H, 0:W]
        e = np.hypot(X - x, Y - y)
        col = np.array(col, "f4")
        a += (np.exp(-((e / (r * 3.2)) ** 2)) * 0.55)[..., None] * (col - a)
        a = np.where((e < r)[..., None], col, a)
    im = Image.fromarray(a.clip(0, 255).astype("u1"))
    q = random.Random(seed)
    hx = lambda h: tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))
    for k, (col, y0, hmin, hmax, wmin, wmax) in enumerate(((tower[0], 860, 130, 420, 44, 84), (tower[1], 960, 120, 430, 56, 110), (tower[2], 1110, 100, 360, 70, 140))):
        d = ImageDraw.Draw(im)
        x = -40
        while x < W:
            w = q.randint(wmin, wmax)
            h = q.randint(hmin, hmax)
            b = hx(col)
            top = y0 - h
            d.rectangle([x, top, x + w, H], fill=b)
            sh = tuple(int(v * 0.86) for v in b)
            d.rectangle([x + int(w * 0.66), top, x + w, H], fill=sh)
            st = q.random()
            if st < 0.25:
                d.polygon([(x, top), (x + w, top), (x + w, top - w * 0.7)], fill=b)
            elif st < 0.45:
                d.rectangle([x + w * 0.45, top - 50, x + w * 0.52, top], fill=b)
            s = 8 + 2 * k
            for yy in range(top + 24, H, s * 2):
                for xx in range(x + 7, x + w - 8, int(s * 1.5)):
                    if q.random() < lit * (0.6 + 0.4 * (k > 0)):
                        t = q.random()
                        cc = hx(win)
                        d.rectangle([xx, yy, xx + s * 0.75, yy + s], fill=tuple(int(b[i] + (cc[i] - b[i]) * (0.45 + 0.55 * t)) for i in range(3)))
            x += w + q.randint(2, 26)
        if k < 2:  # дымка между рядами
            hz = Image.new("RGB", (W, H), hx(sky[-1]))
            im = Image.blend(im, hz, 0.16 - 0.05 * k)
    im.filter(ImageFilter.GaussianBlur(6)).save(f"{A}/{name}.png")


def view():
    """Вид с высокого этажа за столом: полоса заката и город внизу, сразу мягко размытый."""
    W, H = 2400, 1200
    hx = lambda h: np.array([int(h[i : i + 2], 16) for i in (0, 2, 4)], "f4")
    g = np.linspace(0, 1, H)
    c = np.stack([hx(h) for h in ("3a5488", "6f6f9c", "c98a86", "f4a870", "ffcf8e", "ffdca0")])
    a = np.stack([np.interp(g, [0, 0.16, 0.30, 0.42, 0.52, 1], c[:, i]) for i in range(3)], 1)[:, None].repeat(W, 1)
    Y, X = np.mgrid[0:H, 0:W]
    e = np.hypot(X - 1560, Y - 500)
    a += (np.exp(-((e / 330) ** 2)) * 0.75)[..., None] * (hx("fff0c8") - a)
    a = np.where((e < 92)[..., None], hx("fff6de"), a)
    im = Image.fromarray(a.clip(0, 255).astype("u1"))
    q = random.Random(9)
    for k, (col, y0, h0, h1, w0, w1, lit) in enumerate((("b88a8c", 760, 120, 330, 40, 90, 0.10), ("7d7796", 900, 150, 400, 56, 120, 0.30), ("3f5a80", 1060, 160, 420, 80, 160, 0.45), ("23466c", 1260, 180, 400, 110, 220, 0.50))):
        d = ImageDraw.Draw(im)
        x = -30
        while x < W:
            w, h = q.randint(w0, w1), q.randint(h0, h1)
            if 1440 < x + w / 2 < 1680 and k < 2:
                h = int(h * 0.55)
            b = hx(col)
            top = y0 - h
            d.rectangle([x, top, x + w, H], fill=tuple(b.astype(int)))
            d.rectangle([x + int(w * 0.62), top, x + w, H], fill=tuple((b * 0.86).astype(int)))
            if q.random() < 0.3:
                d.polygon([(x, top), (x + w, top), (x + w, top - w * 0.6)], fill=tuple(b.astype(int)))
            s = 8 + 3 * k
            for yy in range(top + 14, H, int(s * 1.9)):
                for xx in range(x + 8, x + w - 8, int(s * 1.55)):
                    if q.random() < lit:
                        d.rectangle([xx, yy, xx + s * 0.8, yy + s], fill=tuple((b + (hx("ffd890") - b) * (0.35 + 0.65 * q.random())).astype(int)))
            x += w + q.randint(0, 14)
    im.filter(ImageFilter.GaussianBlur(5)).save(A + "/view.png")


def tileable(n, cells, seed, kind="noise"):
    """Бесшовный шум: гладкий или ячейками, как кожа."""
    r = np.random.default_rng(seed)
    if kind == "noise":
        f = np.fft.fft2(r.standard_normal((n, n)))
        k = np.hypot(np.fft.fftfreq(n)[:, None], np.fft.fftfreq(n)[None]) * n
        g = np.real(np.fft.ifft2(f * np.exp(-((k - cells) ** 2) / (2 * (cells * 0.45) ** 2))))
        return (g - g.min()) / np.ptp(g)
    from scipy.spatial import cKDTree

    P = r.random((cells * cells, 2))
    Q = np.vstack([P + [i, j] for i in (-1, 0, 1) for j in (-1, 0, 1)])
    y, x = np.mgrid[0:n, 0:n] / n
    d, _ = cKDTree(Q).query(np.column_stack([x.ravel(), y.ravel()]), k=2)
    e = (d[:, 1] - d[:, 0]).reshape(n, n) * cells
    return np.clip(e / 0.75, 0, 1) ** 0.6


def surfaces():
    lea = 0.72 * tileable(1024, 46, 1, "cells") + 0.28 * tileable(1024, 60, 2)
    Image.fromarray((lea / lea.max() * 255).astype("u1")).filter(ImageFilter.GaussianBlur(1.2)).save(A + "/leather.png")
    fur = 0.6 * tileable(1024, 90, 3) + 0.4 * tileable(1024, 30, 4)
    Image.fromarray(((fur - fur.min()) / np.ptp(fur) * 255).astype("u1")).save(A + "/fuzz.png")
    big = 0.6 * tileable(512, 5, 5) + 0.4 * tileable(512, 14, 6)
    Image.fromarray(((big - big.min()) / np.ptp(big) * 255).astype("u1")).save(A + "/clouds.png")
    # дерево: длинные волокна вдоль X с плавными изгибами
    n = 1024
    y, x = np.mgrid[0:n, 0:n] / n
    warp = 0.030 * np.sin(2 * np.pi * (x + 0.2)) + 0.014 * np.sin(2 * np.pi * (2 * x + 0.5)) + 0.05 * (tileable(n, 3, 7) - 0.5)
    v = (y + warp) % 1
    r = np.random.default_rng(8)
    line = np.convolve(np.tile(r.standard_normal(256), 3), np.hanning(9), "same")[256:512]
    line = (line - line.min()) / np.ptp(line)
    g = np.interp(v * 256, np.arange(257), np.r_[line, line[0]])
    fine = np.convolve(np.tile(r.standard_normal(1024), 3), np.hanning(5), "same")[1024:2048]
    fine = (fine - fine.min()) / np.ptp(fine)
    g = 0.72 * g + 0.28 * np.interp(((y + 0.6 * warp) % 1) * 1024, np.arange(1025), np.r_[fine, fine[0]])
    Image.fromarray(((g - g.min()) / np.ptp(g) * 255).astype("u1")).filter(ImageFilter.GaussianBlur(0.8)).save(A + "/grain.png")


if __name__ == "__main__":
    surfaces()
    contract()
    rubber("uvolen", "УВОЛЕН", (206, 26, 24))
    rubber("odobreno", "ОДОБРЕНО", (255, 244, 214), (1500, 480), 230, 9)
    folder()
    digits()
    calendar()
    for i in (1, 2, 3):
        number(i)
    city("dusk", ["2e4a7a", "6a6fa0", "e79a78", "ffc98a"], (1130, 600, 90, (255, 236, 190)), ["9a7f98", "4f6a92", "20466a"], "ffd98c")
    city("day", ["4f9ad8", "8cc4ea", "cfe8f2", "f4f2e4"], (360, 300, 90, (255, 252, 236)), ["a9c2d6", "7ba4c2", "4b7c9c"], "d2e8f4", 0.4)
    city("night", ["0a1230", "142050", "27356e", "3a4a86"], (1180, 340, 70, (244, 240, 220)), ["2c3a68", "1d2a52", "121c3c"], "ffd27a", 0.7)
    view()
    print("готово", len(os.listdir(A)))
