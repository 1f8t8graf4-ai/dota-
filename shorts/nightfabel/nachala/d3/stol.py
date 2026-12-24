"""Стол в банке ночью: договор с карточками участков, печать, лампа, счётчик, папка, окно на город. 1 = 3 см, столешница — земля."""
from lib import *
import desk
from desk import PW, PH, U3, PZ, Ink, cm

WY = 17.0  # где окно
PAP = mat2("fff8ea", "f1e4d0", "8f82ac", "4d3a5c", "ffffff", "ffc8a0", tex=1, hiw=0.5)
SHEET = mat2("f4ead6", "e2d6c4", "7d739c", "4d3a5c", "ffffff", "ffc8a0")
CARD = lum("ffffff", tex=1)
FRAME = mat2("6f86c8", "435a9c", "18244e", "0a1030", "c4d6ff", "3a55a4", hiw=0.6)
WALLB = mat2("56618f", "3a4474", "181d40", "0a0e28", "a8b4e0", "46528a", hiw=0.3)
CITYN = lum("ffffff", 0.35, tex=1, cut=1)
CITYD = lum("ffffff", 0.0, tex=1, cut=1)
BRASS = mat2("ffdc88", "d8a040", "6e4630", "2c1a20", "fffbe0", "e0a050", hard=0, hiw=0.9)
SHADE = mat2("58d890", "1f9e68", "0c4a44", "062028", "d0ffe0", "2fb080", hard=0, hiw=0.9)
SHADEL = lum("d6ffd0", 0.9)
BULB = lum("fff0c0", 1.0)
BODY = mat2("4a547c", "2c3458", "11162e", "060816", "aab8ea", "46548a", hiw=0.8)
FACE = mat2("141a34", "0c1024", "060812", "04050c", "5a6aa8", "1a2348", hiw=0.4, line=0.4)
SEGON = lum("ff4a34", 0.95)
SEGHOT = lum("ffb090", 1.0)
SEGOFF = mat2("33202c", "26161f", "160c16", "0a060c", "4a3040", "2a1a28", line=0, hiw=0)
FOLD = mat2("f0523f", "c93340", "6a1838", "300a1e", "ffb8a0", "f0604c", tex=1, hiw=0.7)
FOLDB = mat2("d8404a", "a82a3c", "54142f", "28081a", "ffa890", "d04a48")
STICK = mat2("fff08a", "ffdc4a", "a0784c", "4a3420", "ffffd0", "ffd060", tex=1, hiw=0.3)
WOODH = mat2("d08a4c", "a25c30", "4e2430", "26101c", "ffd49a", "c8703c", hard=0, hiw=0.9)
RUB = mat2("a03040", "701a2c", "340c18", "1d060e", "e98a88", "8a2c36")
SUN = lum("fff2b0", 1.0)
SUNR = lum("ff9a50", 1.0)
MOON = lum("eef4ff", 0.7)
INK2 = lum("1f3aa8")
STAMPR = lum("d8242f", tex=1, cut=1)
DROP = lum("d8242f")
GLINT = lum("ffffff", 0.2)

CW, CH = 5.7, 10.13  # карточка участка, см (9:16)
CX = [1.45, 7.65, 13.85]
CY = 6.15


def card_at(i):
    """Середина карточки на столе и её полуширина в единицах сцены."""
    x, y = cm(CX[i] + CW / 2, CY + CH / 2)
    return np.array([x, y, PZ + 0.004]), CW * U3 / 2


def paper(c):
    """Договор: три участка карточками, сумма, строка для подписи."""
    ink, red = "2a2f55", "c62834"
    f, fb, fs = kit.SERIF(), kit.SERIF(True), kit.SANS(True)
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt(sh=lin(0, 0, PW, PH, ["fffaf0", "f4e8d2"])))
    c.drawRect(skia.Rect.MakeXYWH(0.7, 0.7, PW - 1.4, PH - 1.4), pt("b7a98f", 0.55, 0.05))
    c.drawPath(poly([(1.7, 1.95), (2.4, 1.25), (3.1, 1.95), (2.4, 2.65)]), pt("24428c"))
    c.drawPath(poly([(2.10, 1.95), (2.4, 1.65), (2.70, 1.95), (2.4, 2.25)]), pt("fffaf0"))
    lab(c, "БАНК «МЕГАПОЛИС»", 3.5, 1.95, 0.50, fs, pt("24428c"), 0)
    lab(c, "КРЕДИТНЫЙ ДОГОВОР", PW / 2, 3.65, 1.02, fb, pt(ink))
    lab(c, "Земля под посёлок: три участка", PW / 2, 5.05, 0.50, f, pt(ink, 0.9))
    for i, s in enumerate(("ПОЛЕ", "ФЕРМА", "ВОИНСКАЯ ЧАСТЬ")):
        x = CX[i]
        c.drawPath(rr(x - 0.14, CY - 0.14, CW + 0.28, CH + 1.35, 0.16), pt("24428c"))
        c.drawCircle(x + 0.62, CY + CH + 0.60, 0.44, pt("ffffff"))
        lab(c, str(i + 1), x + 0.62, CY + CH + 0.60, 0.46, BLACK(), pt("e2313c"))
        h = min(0.46, 0.46 * 3.95 / lwid(s, 0.46, kit.RUSSO()))
        lab(c, s, x + 3.35, CY + CH + 0.60, h, kit.RUSSO(), pt("ffffff"))
    for i, s in enumerate(("Сумма кредита:", "Участки проверил и за решение отвечает", "начальник кредитного отдела")):
        lab(c, s, 1.6, 19.15 + i * 1.15, 0.56, f, pt(ink), 0)
    lab(c, "24 000 000 €", 7.6, 19.15, 0.78, kit.SANS(True), pt(ink), 0)
    c.drawRect(skia.Rect.MakeXYWH(7.5, 19.78, 6.9, 0.11), pt(red))
    lab(c, "Подпись", 1.6, 25.1, 0.62, fb, pt(ink), 0)
    c.drawLine(5.9, 25.55, 19.4, 25.55, pt(ink, 1, 0.08))
    c.drawPath(poly([(5.0, 24.78), (5.62, 25.10), (5.0, 25.42)]), pt(red))
    lab(c, "М. П.", 2.4, 27.6, 0.5, f, pt(ink, 0.7))


# росчерк: букв не разобрать, имя откроется только в конце ролика
SCRAWL = [(0.02, 0.05), (0.10, 0.75), (0.34, 1.52), (0.60, 1.62), (0.62, 1.02), (0.42, 0.18), (0.20, -0.18), (0.12, 0.12), (0.50, 0.62), (1.02, 1.02), (1.16, 0.80), (0.98, 0.30), (1.10, 0.10), (1.42, 0.52), (1.52, 0.44), (1.50, 0.12), (1.72, 0.24), (1.90, 0.50), (1.98, 0.18), (2.22, 0.20), (2.40, 0.46), (2.50, 0.18), (2.76, 0.24), (2.96, 0.40), (3.10, 0.20), (3.60, 0.30), (4.30, 0.58), (4.72, 0.86), (4.56, 0.96), (4.10, 0.58), (3.00, 0.02), (1.60, -0.40), (0.86, -0.56), (1.30, -0.58), (2.80, -0.30), (4.85, 0.02)]
LX, LY = 1.0, 2.5  # с какого места листа начинается картинка для лупы


def closeup(c, cards):
    """Верх листа вместе с карточками — то, что видно в лупу."""
    c.translate(LX, -LY)
    paper(c)
    putcards(c, cards)


def putcards(c, cards):
    for i, im in enumerate(cards):
        h, w = im.shape[:2]
        a = skia.Image.fromarray(np.dstack([im, np.full((h, w), 255, "u1")]).copy(), colorType=skia.kRGBA_8888_ColorType)
        c.drawImageRect(a, skia.Rect.MakeXYWH(CX[i], CY, CW, CH), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))


def walnut(n=(3000, 4200), k=75.0):
    """Столешница: тёмный орех, лаковая."""
    w, h = n[0] / k, n[1] / k
    a = np.zeros((n[1], n[0], 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, k)
    q = rnd(17)
    m = 9
    for i in range(m):
        x = i * w / m
        b = ("6a3a3c", "5e3238", "734240", "653840")[(i * 3) % 4]
        c.drawRect(skia.Rect.MakeXYWH(x, 0, w / m, h), pt(sh=lin(x, 0, x + w / m, 0, [cmix(b, "8a5648", 0.18), b, cmix(b, "2a1430", 0.22)])))
        for _ in range(46):
            y, L = q.uniform(-4, h), q.uniform(5, 20)
            u = x + q.uniform(0.15, w / m - 0.15)
            c.drawPath(kit.curve([(u, y), (u + q.uniform(-0.22, 0.22), y + L * 0.35), (u + q.uniform(-0.2, 0.2), y + L * 0.7), (u, y + L)]), pt("a86a50" if q.random() < 0.35 else "3a1c2c", q.uniform(0.16, 0.42), q.uniform(0.015, 0.07)))
        c.drawLine(x, 0, x, h, pt("26101f", 0.9, 0.055))
        c.drawLine(x + 0.055, 0, x + 0.055, h, pt("c08a6a", 0.30, 0.025))
    s.flushAndSubmit()
    return a[..., :3].copy(), (-w / 2, 30.0, k)


def skyline(day):
    """Город за окном, 80 на 14, прозрачный верх."""
    def f(c):
        q = rnd(5)
        for layer, (h0, h1, col, dy) in enumerate(((5.5, 11.5, ("2c4488", "9db8dc"), 0), (3.0, 7.8, ("1c2f68", "7e9cc8"), 0), (1.2, 4.6, ("111e4a", "5f7cae"), 0))):
            x = -1.0
            while x < 81:
                w = q.uniform(1.6, 4.4)
                h = q.uniform(h0, h1) * (1.0 if q.random() < 0.8 else 1.18)
                b = col[day]
                c.drawRect(skia.Rect.MakeLTRB(x, 14 - h, x + w, 14), pt(b))
                c.drawRect(skia.Rect.MakeLTRB(x + w * 0.62, 14 - h, x + w, 14), pt(cmix(b, "0a1030" if not day else "3f5a94", 0.28)))
                nx, ny = int(w / 0.42), int(h / 0.55)
                for i in range(nx):
                    for j in range(ny):
                        if day:
                            c.drawRect(skia.Rect.MakeXYWH(x + 0.10 + i * 0.42, 14 - h + 0.22 + j * 0.55, 0.22, 0.30), pt("cfe2f6", 0.55))
                        elif q.random() < 0.42:
                            c.drawRect(skia.Rect.MakeXYWH(x + 0.10 + i * 0.42, 14 - h + 0.22 + j * 0.55, 0.22, 0.30), pt(("ffd98a", "ffbe5c", "fff0c0", "8fd4ff")[q.integers(0, 4)], 0.95))
                x += w + (q.uniform(0.2, 1.6) if layer == 0 else q.uniform(-0.2, 0.9))
        # башня со шпилем — узнаваемая высотка
        b = ("3a54a0", "b0c6e4")[day]
        for w, y0, y1 in ((6.4, 14, 8.2), (4.2, 8.2, 4.6), (2.3, 4.6, 2.2)):
            c.drawRect(skia.Rect.MakeLTRB(43 - w / 2, y1, 43 + w / 2, y0), pt(b))
            c.drawRect(skia.Rect.MakeLTRB(43 + w * 0.15, y1, 43 + w / 2, y0), pt(cmix(b, "0a1030" if not day else "4a669c", 0.25)))
            for i in range(int(w / 0.5)):
                for j in range(int((y0 - y1) / 0.62)):
                    if day or q.random() < 0.7:
                        c.drawRect(skia.Rect.MakeXYWH(43 - w / 2 + 0.14 + i * 0.5, y1 + 0.2 + j * 0.62, 0.22, 0.34), pt("ffc860" if not day else "dcebfa", 0.9))
        c.drawPath(poly([(42.3, 2.3), (43, 0.15), (43.7, 2.3)]), pt("ffc860" if not day else "d8c08a"))

    return f


def folder(c):
    """Папка 24.6 на 31 см."""
    c.drawRect(skia.Rect.MakeWH(24.6, 31), pt(sh=lin(0, 0, 24.6, 31, ["e04650", "b02a40"])))
    c.drawRect(skia.Rect.MakeXYWH(0.6, 0.6, 23.4, 29.8), pt("7a1836", 0.8, 0.10))
    c.drawPath(rr(1.6, 2.4, 19.4, 9.4, 0.4), pt("fff6e4"))
    c.drawPath(rr(2.0, 2.8, 18.6, 8.6, 0.3), pt("24428c", 1, 0.10))
    s = "КРЕДИТНОЕ ДЕЛО"
    lab(c, s, 11.3, 5.7, 1.7 * min(1, 17.0 / lwid(s, 1.7, kit.RUSSO())), kit.RUSSO(), pt("1f2a5c"))
    lab(c, "посёлок, три участка", 11.3, 9.2, 0.95, kit.SERIF(), pt("a8243c"))


def sticker(c):
    """Листок 9 на 9 см."""
    c.drawRect(skia.Rect.MakeWH(9, 9), pt(sh=lin(0, 0, 9, 9, ["ffee7a", "ffd63c"])))
    c.drawRect(skia.Rect.MakeWH(9, 1.3), pt("f2c22c", 0.55))
    f = BLACK()
    for i, s in enumerate(("ПРОВЕРИТЬ", "УЧАСТКИ!")):
        lab(c, s, 4.5, 3.9 + i * 2.2, 1.25 * min(1, 7.9 / lwid(s, 1.25, f)), f, pt("5a2a3c"))


SEG = dict(zip("0123456789", ("abcdef", "bc", "abged", "abgcd", "fgbc", "afgcd", "afgedc", "abc", "abcdefg", "abcdfg")))


def digit(on, off):
    """Цифра на счётчике 1.35 на 2.4 в плоскости xz, середина в нуле."""
    w, h, t = 0.62, 1.12, 0.17
    A = dict(a=(0, h, 0), g=(0, 0, 0), d=(0, -h, 0), f=(-w, h / 2, 1), b=(w, h / 2, 1), e=(-w, -h / 2, 1), c=(w, -h / 2, 1))
    out_ = {}
    for ch, L in SEG.items():
        g = Geo()
        for k, (x, z, v) in A.items():
            m = on if k in L else off
            l = (w if not v else h / 2) - 0.05
            P = [(-l, 0), (-l + t, t), (l - t, t), (l, 0), (l - t, -t), (-l + t, -t)]
            P = [(b, a) for a, b in P] if v else P
            y = -0.05 if k in L else -0.01
            g.face([(x + a, y, z + b) for a, b in (P if not v else P[::-1])], m)
        out_[ch] = g.done()
    return out_


_D = {}


def init(cards=None, extra=None):
    """Собрать вещи; cards — три картинки участков (RGB); extra(tx) дорисовывает своё на тот же лист."""
    if _D:
        return _D
    tx = Tex(4096, 8000 if extra else 6200)
    tx.add("paper", PW, PH, lambda c: (paper(c), putcards(c, cards or [])), 82)
    if cards is not None:
        for i, im in enumerate(cards):
            h, w = im.shape[:2]
            a = skia.Image.fromarray(np.dstack([im, np.full((h, w), 255, "u1")]).copy(), colorType=skia.kRGBA_8888_ColorType)
            tx.add(f"card{i}", w, h, lambda c, a=a: c.drawImage(a, 0, 0), 1.0)
        tx.add("lens", 14.5, 17.0, lambda c: closeup(c, cards), 118)
    tx.add("city0", 80, 14, skyline(0), 25)
    tx.add("city1", 80, 14, skyline(1), 25)
    tx.add("stamp", 9.6, 3.2, desk.stampart, 90)
    tx.add("folder", 24.6, 31, folder, 34)
    tx.add("stick", 9, 9, sticker, 40)
    for n in ("СЕКУНДЫ", "НЕДЕЛИ"):
        tx.add(n, 7.0, 0.9, lambda c, n=n: lab(c, n, 3.5, 0.45, 0.62, BLACK(), pt("ffffff"), gap=0.08), 90)
    if extra:
        extra(tx)
    D = _D
    D["tx"] = tx
    # договор
    g = Geo()
    w, h = PW * U3, PH * U3
    for i, (a, dx, dy) in enumerate(((2.6, 0.10, -0.08), (-1.7, -0.12, 0.05))):
        g.box((dx, dy, 0.03 + i * 0.03), (w, h, 0.03), SHEET, R_("z", a))
    g.box((0, 0, 0.095), (w, h, 0.03), SHEET)
    g.face([(-w / 2, -h / 2, 0.113), (w / 2, -h / 2, 0.113), (w / 2, h / 2, 0.113), (-w / 2, h / 2, 0.113)], PAP, tx.full("paper"))
    if cards is not None:
        for i in range(3):
            (x, y, z), r = card_at(i)
            q = r * 16 / 9
            g.face([(x - r, y - q, z), (x + r, y - q, z), (x + r, y + q, z), (x - r, y + q, z)], CARD, tx.full(f"card{i}"))
    D["paper"] = g.done()
    x, y = cm(6.9, 24.9)
    D["ink"] = Ink([(a * 0.80 + x, b * 0.72 + y) for a, b in SCRAWL], 0.050, INK2, PZ + 0.004)
    g = Geo()
    w, h = 9.6 * U3 * 1.28, 3.2 * U3 * 1.28
    g.face([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], STAMPR, tx.full("stamp"))
    D["print"] = g.done()
    # лупа: стекло в нуле, ручка вправо вниз
    g = Geo()
    g.lathe([(1.30, -0.10), (1.40, -0.13), (1.52, -0.06), (1.54, 0.04), (1.44, 0.13), (1.30, 0.10), (1.27, 0.0), (1.30, -0.10)], BRASS, None, 48)
    H = R_("z", -52) @ T_(1.5, 0, 0) @ R_("y", 90)
    g.lathe([(0, 0), (0.15, 0), (0.15, 0.55), (0.24, 0.62), (0.24, 0.86), (0.17, 0.92)], BRASS, H, 20)
    g.lathe([(0.19, 0.90), (0.27, 1.3), (0.30, 2.4), (0.27, 3.6), (0.18, 4.0), (0, 4.05)], WOODH, H, 20)
    D["ring"] = g.done()
    a = np.arange(56) / 56 * 2 * pi
    V = np.concatenate([[[0, 0, 0]], np.stack([1.31 * np.cos(a), 1.31 * np.sin(a), 0 * a], 1)])
    i = np.arange(56)
    D["glass"] = dict(V=V, N=np.tile([0, 0, 1.0], (57, 1)), U=np.zeros((57, 2)), T=np.stack([0 * i, 1 + i, 1 + (i + 1) % 56], 1).astype("i4"), G=np.full(56, CARD), O=np.ones(56))
    D["uvl"] = tx.r["lens"] if cards is not None else None
    g = Geo()
    for a0, a1, r0, r1 in ((1.9, 2.75, 1.06, 1.17), (2.88, 3.02, 1.06, 1.17), (4.95, 5.5, 1.10, 1.16)):  # блики
        for i in range(10):
            b, d_ = a0 + (a1 - a0) * i / 10, a0 + (a1 - a0) * (i + 1) / 10
            g.face([(r0 * cos(b), r0 * sin(b), 0.03), (r1 * cos(b), r1 * sin(b), 0.03), (r1 * cos(d_), r1 * sin(d_), 0.03), (r0 * cos(d_), r0 * sin(d_), 0.03)], GLINT)
    D["glint"] = g.done()
    # печать: подошва в нуле
    g = Geo()
    g.box((0, 0, 0.09), (w * 1.02, h * 1.04, 0.18), RUB, ch=0.03)
    g.box((0, 0, 0.50), (w * 1.06, h * 1.10, 0.64), WOODH, ch=0.10)
    g.lathe([(0.52, 0.80), (0.56, 0.92), (0.40, 1.02), (0.30, 1.10)], BRASS, None, 28)
    g.lathe([(0.30, 1.08), (0.24, 1.5), (0.34, 2.1), (0.56, 2.7), (0.64, 3.1), (0.52, 3.5), (0.26, 3.72), (0, 3.78)], WOODH, None, 28)
    D["stamp"] = g.done()
    # окно и стена вокруг
    g = Geo()
    W2, TOP = 9.6, 25.0
    for s in (-1, 1):
        g.box((s * (W2 + 15), WY + 0.4, 25), (30, 0.8, 60), WALLB)
    g.box((0, WY + 0.4, TOP + 16), (2 * W2, 0.8, 32), WALLB)
    g.box((0, WY + 0.2, 0.25), (2 * W2 + 0.6, 1.3, 0.5), FRAME)
    for x in (-W2, -W2 / 3, W2 / 3, W2):
        g.box((x, WY, TOP / 2), (0.36 if abs(x) > 5 else 0.26, 0.5, TOP), FRAME)
    for z in (9.4, TOP):
        g.box((0, WY, z), (2 * W2, 0.42, 0.28), FRAME)
    D["window"] = g.done()
    for i in (0, 1):
        g = Geo()
        quad(g, (-40, 27.0, 0.0), (1, 0, 0), (0, 0, 1), 80, 14, CITYD if i else CITYN, tx.full(f"city{i}"))
        D[f"city{i}"] = g.done()
    g = Geo()
    a = np.arange(40) / 40 * 2 * pi
    g.face([(cos(t), 0, sin(t)) for t in a], SUN)
    D["disc"] = g.done()
    # лампа банкира
    g = Geo()
    g.lathe([(0, 0.34), (0.5, 0.34), (1.5, 0.22), (1.72, 0.12), (1.72, 0)], BRASS, None, 36)
    g.lathe([(0.13, 0.3), (0.13, 4.6), (0.24, 4.7), (0.24, 4.95), (0, 5.0)], BRASS, None, 16)
    P, m = [], 28
    a = np.linspace(-0.10, pi * 0.94, 16)  # козырёк: полуцилиндр вдоль x
    U = np.stack([0 * a, -1.18 * np.cos(a), 0.86 * np.sin(a)], 1)
    for x0, x1, mm in ((-2.6, 2.6, SHADE),):
        for p, q in zip(U, U[1:]):
            g.face([(x0, p[1], 4.55 + p[2]), (x1, p[1], 4.55 + p[2]), (x1, q[1], 4.55 + q[2]), (x0, q[1], 4.55 + q[2])], mm)
        for x in (x0, x1):
            g.face([(x, p[1], 4.55 + p[2]) for p in U], SHADE)
    D["lamp"] = g.done()
    g = Geo()
    g.box((0, 0.0, 4.60), (4.6, 0.5, 0.30), BULB)
    D["bulb"] = g.done()
    g = Geo()
    g.box((0, 0.0, 4.50), (5.0, 2.1, 0.03), SHADEL)
    D["glow"] = g.done()
    # счётчик
    g = Geo()
    g.box((0, 0, 0), (7.6, 1.7, 4.7), BODY, ch=0.22)
    g.face([(-3.45, -0.86, -2.0), (3.45, -0.86, -2.0), (3.45, -0.86, 2.0), (-3.45, -0.86, 2.0)], FACE)
    D["clock"] = g.done()
    D["dig"], D["dighot"] = digit(SEGON, SEGOFF), digit(SEGHOT, SEGOFF)
    for n in ("СЕКУНДЫ", "НЕДЕЛИ"):
        g = Geo()
        quad(g, (-2.6, -0.90, -1.78), (1, 0, 0), (0, 0, 1), 5.2, 0.67, CAPT, tx.full(n))
        D[n] = g.done()
    # папка
    g = Geo()
    w, h = 24.6 * U3, 31 * U3
    g.box((0, 0, 0.05), (w, h, 0.10), FOLDB, ch=0.02)
    for i in range(7):
        g.box((0.04 * (i % 3), -0.03 * (i % 2), 0.13 + i * 0.05), (w * 0.93, h * 0.95, 0.042), SHEET)
    g.box((0, 0, 0.53), (w, h, 0.10), FOLDB, ch=0.02)
    g.face([(-w / 2 + 0.02, -h / 2 + 0.02, 0.584), (w / 2 - 0.02, -h / 2 + 0.02, 0.584), (w / 2 - 0.02, h / 2 - 0.02, 0.584), (-w / 2 + 0.02, h / 2 - 0.02, 0.584)], FOLD, tx.full("folder"))
    D["folder"] = g.done()
    g = Geo()
    n = 8
    for i in range(n):  # листок с загнутым низом
        a, b = i / n, (i + 1) / n
        z = lambda u: 0.02 + 0.42 * max(0, u - 0.35) ** 2
        uv = [(0, 9 * b), (9, 9 * b), (9, 9 * a), (0, 9 * a)]
        g.face([(-1.5, 1.5 - 3 * b, z(b)), (1.5, 1.5 - 3 * b, z(b)), (1.5, 1.5 - 3 * a, z(a)), (-1.5, 1.5 - 3 * a, z(a))], STICK, tx.uv("stick", *uv))
    D["stick"] = g.done()
    gt, gp = walnut()
    n = 256
    GW = np.full((n, n), 255, "u1")
    sk = lambda A: (np.repeat(np.array([[int(h[i : i + 2], 16) for i in (0, 2, 4)] for h in A], "f4")[:, None], 8, 1))
    D["sky"] = [cv2.resize(sk(A), (720, 180), interpolation=cv2.INTER_LINEAR) for A in (("050a26", "0c1a4c", "1f3a80", "3c62b0"), ("3f86dc", "74b0ee", "b4d8f6", "e8f4fa"), ("5a4aa8", "c8609a", "ff8a5e", "ffae5a"))]
    pl = Place(tx.done(), gt, gp, D["sky"][0].astype("u1"), (180.0, 90.0, 2.0), L=(-0.5, 0.62, 0.62), fog=(30, 48, 104, 60.0, 200.0, 1, 1), GW=GW, gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.30, hgt=8.0, dark=0.42)
    pl.smear = 0.006
    D["pl"] = pl
    return D


def lens(X, E, C, m, tilt=0.0):
    """Лупа: середина стекла C, увеличивает в m раз; E — где глаз. Лупа ровно над листом."""
    d = _D
    E, C = np.asarray(E, "f8"), np.asarray(C, "f8")
    M = T_(*C) @ R_("z", tilt)
    X.add(d["ring"], M).add(d["glint"], T_(*C))
    if E[2] > C[2] + 0.02:
        P = d["glass"]["V"] + C
        q = (E[2] - PZ) / (E[2] - C[2])
        Q, c0 = E[:2] + (P[:, :2] - E[:2]) * q, E[:2] + (C[:2] - E[:2]) * q
        Q = c0 + (Q - c0) / m
        x, y, k, w, h = d["uvl"]
        u, v = Q[:, 0] / U3 + PW / 2 + LX, PH / 2 - Q[:, 1] / U3 - LY
        g = dict(d["glass"])
        g["U"] = np.stack([x + np.clip(u, 0.02, w - 0.02) * k, y + np.clip(v, 0.02, h - 0.02) * k], 1)
        X.add(g, T_(*C))


CAPT = lum("ff6a50", 0.9, tex=1, cut=1)
KEEP = None


def mood(u=0.0, dark=1.0, dusk=0.0, L=None):
    """Свет в комнате: u — 0 ночь, 1 день; dark — общая яркость. Возвращает место с перекрашенными вещами."""
    d = _D
    p = d["pl"]
    q = Place.__new__(Place)
    q.__dict__.update(p.__dict__)
    n, y, s = d["sky"]
    sky = n * (1 - u) + y * u
    sky = sky * (1 - dusk) + s * dusk
    q.SK = np.clip(sky * (0.35 + 0.65 * dark), 0, 255).astype("u1")
    a = np.array([0.53, 0.53, 0.66]) * (1 - u) + np.array([1.04, 1.0, 0.94]) * u
    a = a * (1 - dusk) + np.array([1.04, 0.74, 0.62]) * dusk
    a = a * dark
    q.tn = a
    if L is not None:
        q.L = np.asarray(L, "f8")
    return q
