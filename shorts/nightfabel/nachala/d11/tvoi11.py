"""Твоё место в банке, 36-й этаж: графитовый стол у окна, экран с заявками, клавиатура, наушники, телефон, папка, под ней пакетик.
Единица — метр. Пол этажа z = ZF, крышка стола z = ZF + DT, сидящий смотрит в +y, стекло башни y = YG. Снаружи — фасад в шестнадцать окон."""
from forma import *
import yaz
import stol11 as S11, bumagi11 as BM, gorod7

ZF, DT, YG = 60.0, 0.74, 0.86
Z0 = ZF + DT
GRAF = mat2("ffffff", "8c94b4", "2c3458", "0a0e22", "d8e4ff", "5c6ca8", hard=0, tex=1, hiw=0.6, line=0.35, ref=0.10)
GRG = mat2("4c5474", "2c3352", "12172e", "070a18", "c0ccf8", "44508c", hard=0, hiw=0.6, line=0.4, ref=0.06)
DUB = mat2("e0b080", "a87850", "4c3434", "22161c", "fff0d0", "a07860", hard=0, hiw=0.5, line=0.4)
ALU = mat2("dce4f8", "9ca8cc", "444e80", "161c3c", "ffffff", "8c9cd0", hard=0, hiw=1.0, line=0.35, ref=0.2)
CHR = mat2("34384c", "1a1d2c", "080a14", "030408", "b0bce8", "343c60", hard=0, hiw=0.7, line=0.35, ref=0.06)
CHR2 = mat2("4c5268", "282c40", "10121e", "05060c", "c8d4ff", "444c74", hard=0, hiw=0.6, line=0.35)
BELP = mat2("ffffff", "dfe3f0", "7c86b0", "2c3560", "ffffff", "a8b4dc", hard=0, hiw=0.7, line=0.35)
BUMT = mat2("fdf8f0", "e0dce4", "787a9c", "363454", "ffffff", "aca8c4", hard=0, tex=1, hiw=0.1, line=0.35)
KNOP = mat2("ffffff", "c0c6dc", "5c6490", "1c2244", "ffffff", "8c98c8", hard=0, tex=1, hiw=0.5, line=0.35)
ORANJ = mat2("ff9a4c", "dc6428", "6c2820", "2c1014", "ffe0b8", "c05c38", hard=0, hiw=0.7, line=0.35)
KRASP = mat2("ffffff", "c49494", "54303c", "200e18", "ffd0c0", "9c6470", hard=0, tex=1, hiw=0.45, line=0.4)
KRASG = mat2("c43c44", "8c2434", "3c101e", "18060e", "ffb8ac", "943444", hard=0, hiw=0.45, line=0.4)
ZEL = mat2("7cc070", "468c54", "1c4840", "0a1c20", "e0ffc0", "58a070", hard=0, hiw=0.4, line=0.4)
STEN = mat2("f2ead8", "cfc4b0", "7c7890", "383454", "ffffff", "b4aca8", hard=0, hiw=0.05, line=0)
STENT = mat2("ffffff", "d8d0d0", "6c6488", "1c2244", "ffffff", "8490bc", hard=0, tex=1, hiw=0.05, line=0.3)
POLT = mat2("a08c94", "705c74", "302848", "0c1028", "ffffff", "545e90", hard=0, hiw=0.05, line=0)
RAMA = mat2("7c86ac", "4c5684", "1c2348", "0a0e24", "e0e8ff", "5c6aa8", hard=0, hiw=0.8, line=0.4, ref=0.10)
REZ = mat2("2c3048", "181b2c", "08090f", "030408", "8c98c8", "2c3454", hard=0, hiw=0.3, line=0.3)
FASM = mat2("4c5684", "2c3562", "10163a", "060a1c", "b0c0f8", "3c4a88", hard=0, hiw=0.4, line=0.4)
EKR = lum("ffffff", 0.52, tex=1)
OKN = lum("ffffff", 0.16, tex=1)
LAMPL, POTS = lum("fff2d0", 1.0), lum("e8f0ff", 0.85)
TABP = lum("ffffff", 0.22, tex=1)
# пакетик
PORO = mat2("ffffff", "ccd2e6", "7c86b0", "343e6c", "ffffff", "b4bee0", hard=0, tex=1, hiw=0.15, line=0)
PLEN = mat2("b4c0e4", "8490c0", "3c4884", "161e48", "ffffff", "7c8ccc", hard=0, hiw=1.0, line=0.45)
BLIK, BLIK2 = lum("ffffff", 0.50), lum("cfdcff", 0.22)
ZIPK = mat2("f04c50", "b82c3c", "4c1020", "1c060e", "ffd0c8", "b83c4c", hard=0, hiw=0.9, line=0.4)
SKL = mat2("8c9cd0", "6474b0", "2c3870", "101838", "ffffff", "6c7cc0", hard=0, hiw=1.0, line=0.4)
_K = {}


# ------------------------------------------------------------ рисунки
def krysh(c):
    """Графитовый пластик 80 × 40 с мелкой крошкой."""
    c.drawRect(skia.Rect.MakeWH(80, 40), pt(sh=lin(0, 0, 80, 40, ["4e5676", "3a4162"])))
    q = rnd(4)
    for _ in range(5200):
        x, y = q.uniform(0, 80), q.uniform(0, 40)
        c.drawCircle(x, y, q.uniform(0.03, 0.09), pt("aab6e0" if q.random() < 0.5 else "10142c", q.uniform(0.12, 0.38)))


def ekran(c):
    """Экран 62 × 35: таблица кредитов, посёлок одобрен."""
    c.drawRect(skia.Rect.MakeWH(62, 35), pt(sh=lin(0, 0, 62, 35, ["16245c", "0f1a44"])))
    c.drawRect(skia.Rect.MakeWH(62, 3.2), pt("22357c")), lab(c, "БАНК «МЕГАПОЛИС» · КРЕДИТЫ", 1.2, 1.65, 1.30, BOLD(), pt("dfe8ff"), 0)
    for i, col in enumerate(("ff6b5e", "ffc94a", "58d68a")):
        c.drawCircle(61 - 1.6 * (i + 0.6), 1.6, 0.48, pt(col))
    c.drawRect(skia.Rect.MakeXYWH(0, 3.2, 4.2, 31.8), pt("1a2a68"))
    for i in range(6):
        c.drawPath(rr(1.1, 5.0 + 4.0 * i, 2.0, 2.0, 0.4), pt("6c8cf0" if i == 1 else "3c54a4"))
    c.drawPath(rr(5.6, 4.6, 33.5, 13.6, 0.7), pt("f4f7ff"))
    z = "ПОСЁЛОК ДЛЯ МИЛЛИОНЕРОВ"
    lab(c, z, 6.9, 6.8, 1.55 * min(1, 30.8 / lwid(z, 1.55, BLACK())), BLACK(), pt("1c2a5c"), 0)
    z = "24 000 000 €"
    lab(c, z, 6.9, 11.0, 2.9 * min(1, 21.0 / lwid(z, 2.9, BLACK())), BLACK(), pt("20346c"), 0)
    c.drawPath(rr(29.0, 9.2, 9.2, 3.7, 0.6), pt("23a566")), lab(c, "ОДОБРЕНО", 33.6, 11.1, 1.25 * min(1, 7.9 / lwid("ОДОБРЕНО", 1.25, BLACK())), BLACK(), pt("ffffff"))
    lab(c, "подпись: есть", 6.9, 15.6, 1.35, BOLD(), pt("5c6ca4"), 0)
    c.drawPath(rr(5.6, 19.4, 33.5, 14.4, 0.7), pt("f4f7ff"))
    q = rnd(3)
    for j in range(7):
        y = 20.9 + 1.82 * j
        if j % 2:
            c.drawRect(skia.Rect.MakeXYWH(5.9, y - 0.85, 32.9, 1.75), pt("e2e9fb"))
        lab(c, f"№ {214 + 31 * j}", 8.6, y, 1.0, BOLD(), pt("44548c"))
        c.drawPath(rr(12.0, y - 0.32, q.uniform(8, 13), 0.64, 0.3), pt("a8b6dc"))
        n = int(q.integers(12, 98)) * 100
        lab(c, f"{n // 1000} {n % 1000:03d} 000 €", 35.6, y, 1.0, BOLD(), pt("2c3c74"), 1)
        c.drawCircle(37.0, y, 0.5, pt("2cb070" if j % 3 else "f0a030"))
    c.drawPath(rr(40.4, 4.6, 20.4, 13.6, 0.7), pt("1e2f78"))
    lab(c, "ПРИБЫЛЬ", 45.2, 6.5, 1.2, BOLD(), pt("b8ccff"))
    P = [(41.6 + 2.0 * i, 16.4 - 0.9 * i + q.uniform(-1.1, 0.8)) for i in range(10)]
    z = poly([(41.6, 17.2), *P, (59.6, 17.2)])
    c.drawPath(z, pt("4c7cff", 0.35))
    for a, b in zip(P, P[1:]):
        c.drawLine(*a, *b, pt("7ce0ff", 1, 0.32))
    c.drawPath(rr(40.4, 19.4, 20.4, 14.4, 0.7), pt("1e2f78"))
    for i in range(8):
        h = 2.4 + 1.1 * i + q.uniform(-0.8, 0.8)
        c.drawPath(rr(42.0 + 2.3 * i, 32.6 - h, 1.5, h, 0.3), pt("ffb84c" if i == 7 else "5c84f4"))


def telefon(c):
    """Экран телефона 7 × 14,6: сообщение от Миши."""
    c.drawRect(skia.Rect.MakeWH(7, 14.6), pt(sh=lin(0, 0, 7, 14.6, ["5c2c9c", "c83c8c", "ff8c5c"])))
    lab(c, "02:14", 3.5, 2.9, 2.0, MANR(600), pt("ffffff"))
    c.drawPath(rr(0.35, 5.4, 6.3, 3.0, 0.6), pt("ffffff", 0.93))
    c.drawCircle(1.25, 6.35, 0.52, pt("8c3cd0")), lab(c, "МИША", 3.1, 6.2, 0.78, BLACK(), pt("2a1c44")), lab(c, "Ты где? Жду.", 3.4, 7.55, 0.74, BOLD(), pt("4c4068"))
    c.drawPath(rr(2.4, 13.9, 2.2, 0.18, 0.09), pt("ffffff"))


def nakl(s, a, b):
    def f(c):
        c.drawRect(skia.Rect.MakeWH(7.6, 7.6), pt(sh=lin(0, 0, 0, 7.6, [a, b])))
        for i, z in enumerate(s):
            lab(c, z, 3.8, (3.9 if len(s) == 1 else 2.7) + 2.3 * i, 1.7 * min(1, 6.6 / lwid(z, 1.7, BLACK())), BLACK(), pt("2c2440"))

    return f


def krug_(c):
    """Надпись на кружке 12 × 6."""
    c.drawRect(skia.Rect.MakeWH(12, 6), pt("ff9a4c")), lab(c, "ПОЧТИ ШЕФ", 6, 3, 1.75, BLACK(), pt("ffffff"))


KEYS_ = ["ESC", *"1234567890", "-", "=", "⌫"], ["TAB", *yaz.T("ЙЦУКЕНГШЩЗХЪ"), "\\"], ["CAPS", *yaz.T("ФЫВАПРОЛДЖЭ"), "ENTER"], ["SHIFT", *yaz.T("ЯЧСМИТЬБЮ"), ".", "SHIFT"]


def klavish(s, w):
    def f(c):
        c.drawRect(skia.Rect.MakeWH(w, 1.6), pt("ff9a4c" if s in ("ENTER", "ESC") else "363c54"))
        if s != "⌫":
            lab(c, s, w / 2, 0.80, 0.72 if len(s) == 1 else 0.42, BOLD(), pt("ffffff" if s in ("ENTER", "ESC") else "cfe0ff"))

    return f


def delo(c):
    """Красная папка 23 × 31."""
    c.drawRect(skia.Rect.MakeWH(23, 31), pt(sh=lin(0, 0, 23, 31, ["d04448", "9c2838"])))
    q = rnd(2)
    for _ in range(620):
        x, y = q.uniform(0, 23), q.uniform(0, 31)
        c.drawLine(x, y, x + q.uniform(0.1, 0.8), y + q.uniform(-0.12, 0.12), pt("000000" if q.random() < 0.6 else "ffffff", q.uniform(0.05, 0.14), 0.04))
    c.drawPath(rr(0.55, 0.55, 21.9, 29.9, 0.4), pt("ffd08c", 0.9, 0.12))
    c.drawPath(rr(3.0, 4.6, 17, 9.0, 0.3), pt("000000", 0.28, blur=0.22)), c.drawPath(rr(3.0, 4.4, 17, 9.0, 0.3), pt("f6eedc")), c.drawPath(rr(3.35, 4.75, 16.3, 8.3, 0.2), pt("9c2838", 0.9, 0.10))
    lab(c, "ПОСЁЛОК", 11.5, 7.2, 2.3 * min(1, 14.6 / lwid("ПОСЁЛОК", 2.3, BLACK())), BLACK(), pt("2a2440")), lab(c, "24 000 000 €", 11.5, 10.8, 1.75, BLACK(), pt("9c2838"))
    c.save(), c.translate(11.6, 21.0), c.rotate(-9)
    c.drawPath(rr(-7.8, -2.1, 15.6, 4.2, 0.5), pt("ffe6c8", 1, 0.36)), lab(c, "ОДОБРЕНО", 0, 0, 2.3, BLACK(), pt("ffe6c8"))
    c.restore()


def poroshok(c):
    """Порошок 8 × 7: мелкая крупа, комки, тени."""
    c.drawRect(skia.Rect.MakeWH(8, 7), pt("e4e8f2"))
    q = rnd(8)
    for _ in range(240):
        c.drawPath(ell(q.uniform(0, 8), q.uniform(0, 7), q.uniform(0.12, 0.5), q.uniform(0.08, 0.32)), pt("aab4d2" if q.random() < 0.55 else "ffffff", q.uniform(0.14, 0.34), blur=0.09))
    for _ in range(5200):
        x, y, r = q.uniform(0, 8), q.uniform(0, 7), q.uniform(0.010, 0.034)
        c.drawCircle(x, y, r, pt("8c98c4" if q.random() < 0.5 else "ffffff", q.uniform(0.35, 0.9)))
    for _ in range(70):
        x, y, r = q.uniform(0, 8), q.uniform(0, 7), q.uniform(0.05, 0.13)
        c.drawCircle(x + r * 0.5, y + r * 0.6, r, pt("7c88b8", 0.55)), c.drawCircle(x, y, r, pt("f6f8ff"))


def plakat(c):
    """Табличка на стекле 40 × 9."""
    c.drawPath(rr(0, 0, 40, 9, 1.0), pt("e8364a")), c.drawPath(rr(0.5, 0.5, 39, 8, 0.7), pt("ffffff", 1, 0.35))
    lab(c, "ОКНО НЕ ОТКРЫВАЕТСЯ", 20, 4.6, 2.75 * min(1, 36.0 / lwid("ОКНО НЕ ОТКРЫВАЕТСЯ", 2.75, BLACK())), BLACK(), pt("ffffff"))


def doska(c):
    """Белая доска 160 × 90."""
    c.drawRect(skia.Rect.MakeWH(160, 90), pt("eef2fa"))
    lab(c, "ПЛАН НА КВАРТАЛ", 80, 12, 8.5, BLACK(), pt("2c3c74"))
    P = [(14, 74), (38, 62), (62, 66), (88, 46), (116, 38), (146, 24)]
    for a, b in zip(P, P[1:]):
        c.drawLine(*a, *b, pt("e0404c", 1, 2.0))
    for i in range(6):
        c.drawRect(skia.Rect.MakeXYWH(16 + 24 * i, 82 - 8 - 5 * i, 11, 8 + 5 * i), pt("4c7ce8", 0.7))
    c.drawLine(10, 82, 150, 82, pt("2c3c74", 1, 1.2)), c.drawLine(10, 82, 10, 22, pt("2c3c74", 1, 1.2))


def okno_(seed, lit):
    """Одно окно фасада 2,5 × 3,6 м: комната за стеклом, без людей."""
    def f(c):
        q = rnd(seed * 7 + lit)
        c.drawRect(skia.Rect.MakeWH(2.5, 3.6), pt("0c1230"))
        c.save(), c.clipRect(skia.Rect.MakeXYWH(0.06, 0.32, 2.38, 2.98))
        W = seed % 4 != 3
        if lit:
            a, b, d, e = ("ffe9b4", "e8a45c", "8c4c38", "5c2c34") if W else ("e4f0ff", "8cb0ec", "48689c" if False else "4c6cb8", "26386c")
        else:
            a, b, d, e = "2c3a78", "26316a", "1c2654", "141b40"
        c.drawRect(skia.Rect.MakeWH(2.5, 3.6), pt(sh=lin(0, 0.3, 0, 3.3, [b, d])))
        x0, x1, y0, y1 = 0.45, 2.05, 0.85, 2.75  # дальняя стена
        c.drawPath(poly([(0, 0.2), (2.5, 0.2), (x1, y0), (x0, y0)]), pt(a, 0.9)), c.drawPath(poly([(0, 3.4), (2.5, 3.4), (x1, y1), (x0, y1)]), pt(e))
        c.drawPath(poly([(0, 0.2), (x0, y0), (x0, y1), (0, 3.4)]), pt(d)), c.drawPath(poly([(2.5, 0.2), (x1, y0), (x1, y1), (2.5, 3.4)]), pt(cmix(d, e, 0.4)))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), pt(sh=lin(0, y0, 0, y1, [a if lit else b, b if lit else d])))
        k = (seed * 5) % 6
        dk = cmix(e, "0a0c20", 0.45)
        if lit:
            for i in range(2):  # светильники
                y = 0.42 + 0.22 * i
                c.drawPath(poly([(0.75 + 0.1 * i, y), (1.75 - 0.1 * i, y), (1.70 - 0.1 * i, y + 0.08), (0.80 + 0.1 * i, y + 0.08)]), pt("fffdf0"))
            c.drawPath(ell(1.25, 0.6, 1.0, 0.45), pt("fffbe0", 0.55, blur=0.18))
        if k in (0, 3):  # шкаф с папками
            c.drawRect(skia.Rect.MakeXYWH(0.62, 1.05, 0.62, 1.7), pt(dk))
            for j in range(4):
                for i in range(7):
                    c.drawRect(skia.Rect.MakeXYWH(0.66 + 0.078 * i, 1.12 + 0.42 * j, 0.062, 0.30), pt(("c84c4c", "4c7cc8", "e0b050", "5ca080")[int(q.integers(4))] if lit else "2c3870", 0.9))
        if k in (1, 4):  # картина и растение
            c.drawRect(skia.Rect.MakeXYWH(0.8, 1.15, 0.9, 0.6), pt(dk)), c.drawRect(skia.Rect.MakeXYWH(0.85, 1.20, 0.8, 0.5), pt("7cb0d8" if lit else "2c3c78"))
            for i in range(9):
                an = rad_(-160 + 18 * i)
                c.drawPath(ell(0.42 + 0.20 * cos(an), 2.30 + 0.30 * sin(an), 0.09, 0.20), pt("3c7c50" if lit else "1c3044"))
            c.drawRect(skia.Rect.MakeXYWH(0.30, 2.5, 0.26, 0.35), pt(dk))
        # стол, экран, кресло
        X_ = 1.05 + 0.5 * ((seed * 3) % 3) / 2
        c.drawRect(skia.Rect.MakeXYWH(X_ - 0.55, 2.42, 1.35, 0.07), pt(dk)), c.drawRect(skia.Rect.MakeXYWH(X_ - 0.48, 2.45, 0.06, 0.75), pt(dk)), c.drawRect(skia.Rect.MakeXYWH(X_ + 0.68, 2.45, 0.06, 0.75), pt(dk))
        c.drawPath(rr(X_ - 0.25, 1.93, 0.72, 0.42, 0.03), pt(dk)), c.drawRect(skia.Rect.MakeXYWH(X_ + 0.08, 2.33, 0.06, 0.10), pt(dk))
        if lit and k in (2, 5):
            c.drawPath(rr(X_ - 0.22, 1.96, 0.66, 0.36, 0.02), pt("8cc0ff", 0.9))
        c.drawPath(rr(X_ - 0.02, 2.35, 0.42, 0.62, 0.10), pt(cmix(dk, "000000", 0.2)))
        if k == 3:  # жалюзи
            for j in range(int(q.integers(5, 14))):
                c.drawRect(skia.Rect.MakeXYWH(0, 0.32 + 0.16 * j, 2.5, 0.10), pt(cmix(a, d, 0.35) if lit else "2a3568"))
        if k == 4 and lit:  # шторы
            for s in (0, 1):
                for i in range(4):
                    xx = 0.06 + 0.13 * i if s == 0 else 2.44 - 0.13 * (i + 1)
                    c.drawRect(skia.Rect.MakeXYWH(xx, 0.32, 0.13, 3.0), pt(sh=lin(xx, 0, xx + 0.13, 0, ["b8603c", "70302c"])))
        # отражение города и неба в стекле
        c.drawRect(skia.Rect.MakeWH(2.5, 3.6), pt(sh=lin(0, 0.3, 0, 3.3, ["6c7ce0", "e07ca8"]), a=0.10 if lit else 0.24))
        c.drawPath(poly([(0.2, 3.3), (0.8, 3.3), (2.0, 0.3), (1.4, 0.3)]), pt("ffffff", 0.08)), c.drawPath(poly([(1.05, 3.3), (1.2, 3.3), (2.4, 0.3), (2.25, 0.3)]), pt("ffffff", 0.10))
        c.restore()

    return f


# ------------------------------------------------------------ вещи
def stol_(tx):
    """Стол, экран, клавиатура, мелочи. Ноль — середина крышки."""
    g = Geo()
    a = rect(tx, "крышка")
    rbox(g, (0, 0, -0.014), (1.70, 0.78, 0.028), 0.008, GRAF, n=3, uv=a)
    for V in range(len(g.V)):
        if g.U[V][0, 0] < 0:
            g.U[V][:] = (a[0] + a[2] * 0.5, a[1] + a[3] * 0.5)
    rbox(g, (0, 0, -0.034), (1.69, 0.77, 0.012), 0.004, DUB, n=2)
    for sx in (-1, 1):
        rbox(g, (sx * 0.74, 0, -0.38), (0.06, 0.62, 0.68), 0.010, GRG, n=2)
    # экран
    M = T_(0.02, 0.215, 0) @ R_("x", -4)
    rbox(g, (0, 0.040, 0.006), (0.26, 0.20, 0.012), 0.005, ALU, T_(0.02, 0.215, 0), n=2), rbox(g, (0, 0.075, 0.17), (0.055, 0.022, 0.33), 0.008, ALU, T_(0.02, 0.215, 0), n=2)
    rbox(g, (0, 0.018, 0.335), (0.690, 0.030, 0.400), 0.010, CHR, M, n=3)
    quad(g, (-0.330, 0.0022, 0.156), (1, 0, 0), (0, 0, 1), 0.660, 0.365, EKR, tx.full("экран"), M)
    for i, (x, z, r) in enumerate(((-0.292, 0.150, -4), (0.222, 0.150, 5), (0.306, 0.153, -3))):  # записки на рамке
        quad(g, (-0.038, 0, -0.066), (1, 0, 0), (0, 0.0, 1), 0.076, 0.076, BUMT, tx.full(f"зап{i}"), M @ T_(x, 0.0015, z + 0.030) @ R_("y", r)), quad(g, (0.038, 0.0004, -0.066), (-1, 0, 0), (0, 0.0, 1), 0.076, 0.076, BUMT, tx.full(f"зап{i}"), M @ T_(x, 0.0015, z + 0.030) @ R_("y", r))
    # клавиатура
    K_ = T_(0.075, -0.115, 0.0) @ R_("x", 3.5)
    rbox(g, (0, 0, 0.008), (0.330, 0.142, 0.016), 0.006, ALU, K_, n=3)
    for j, row in enumerate(KEYS_):
        W = [0.0205 * (1.55 if len(s) > 1 else 1.0) for s in row]
        k = 0.306 / sum(W)
        x = -0.153
        for i, (s, w) in enumerate(zip(row, W)):
            w *= k
            rbox(g, (x + w / 2, 0.050 - 0.0225 * j, 0.0195), (w - 0.0022, 0.0200, 0.0075), 0.0022, KNOP, K_, n=2, uv=rect(tx, f"кл{j}_{i}"))
            x += w
    for x, w in ((-0.128, 0.045), (-0.078, 0.045), (0.016, 0.132), (0.108, 0.040), (0.142, 0.022)):
        rbox(g, (x, 0.050 - 0.0225 * 4, 0.0195), (w, 0.0200, 0.0075), 0.0022, CHR2, K_, n=2)
    # коврик и мышь
    rbox(g, (0.40, -0.12, 0.0015), (0.22, 0.20, 0.003), 0.001, REZ, n=1)
    Mm = T_(0.395, -0.115, 0.003) @ R_("z", 8)
    grid(g, lambda u, v: (0.031 * np.sin(pi * u) * np.cos(2 * pi * v) * (1 + 0.10 * np.sin(2 * pi * v)), 0.054 * np.sin(pi * u) * np.sin(2 * pi * v), 0.036 * np.maximum(np.cos(pi * u), 0.0) ** 0.75), 18, 30, CHR2, None, Mm, cv=True)
    rbox(g, (0, 0.028, 0.034), (0.006, 0.016, 0.008), 0.003, ORANJ, Mm, n=2)
    # кружка «почти шеф»
    Mk = T_(0.555, 0.090, 0)
    g.lathe([(0, 0), (0.037, 0), (0.040, 0.004), (0.041, 0.092), (0.039, 0.095), (0.037, 0.092), (0.036, 0.074)], ORANJ, Mk, 44)
    g.lathe([(0.0362, 0.076), (0, 0.076)], S11.KOFE, Mk, 30), g.tube([(0.041 + 0.026 * sin(b), 0, 0.048 + 0.026 * cos(b)) for b in np.linspace(0.12, pi - 0.12, 12)], 0.0055, ORANJ, 12, Mk @ R_("z", -28))
    U, m2 = rect(tx, "кружка"), 14
    for i in range(m2):
        f = lambda e, z: tuple((Mk @ np.array([0.0414 * sin(e), -0.0414 * cos(e), z, 1]))[:3])
        e0, e1 = -1.15 + 2.3 * i / m2, -1.15 + 2.3 * (i + 1) / m2
        g.face([f(e0, 0.026), f(e1, 0.026), f(e1, 0.072), f(e0, 0.072)], mat2("ffffff", "d8b0a0", "5c3438", "24121a", "ffffff", "b08070", hard=0, tex=1, hiw=0.4, line=0), [(U[0] + U[2] * i / m2, U[1] + U[3]), (U[0] + U[2] * (i + 1) / m2, U[1] + U[3]), (U[0] + U[2] * (i + 1) / m2, U[1]), (U[0] + U[2] * i / m2, U[1])])
    # телефон экраном вверх
    Mt = T_(0.335, 0.055, 0) @ R_("z", -13)
    rbox(g, (0, 0, 0.0042), (0.074, 0.152, 0.0084), 0.004, CHR, Mt, n=3), quad(g, (-0.0345, -0.0725, 0.0087), (1, 0, 0), (0, 1, 0), 0.069, 0.145, EKR, tx.full("телефон"), Mt)
    # наушники лежат у стопки
    Mh = T_(-0.62, -0.17, 0) @ R_("z", 24)
    g.tube([(0.084 * cos(a), 0.095 * sin(a) + 0.02, 0.016 + 0.004 * sin(a)) for a in np.linspace(-0.15, pi + 0.15, 25)], 0.0075, CHR2, 14, Mh)
    for s in (-1, 1):
        C_ = Mh @ T_(s * 0.084, 0.0, 0.034) @ R_("y", s * 78)
        g.lathe([(0, -0.016), (0.030, -0.016), (0.037, -0.008), (0.037, 0.002), (0.034, 0.010), (0.022, 0.013), (0.020, 0.006), (0, 0.006)], CHR, C_, 34), g.lathe([(0.0375, -0.003), (0.0375, 0.0)], ORANJ, C_, 34)
    # стакан с ручками
    Ms = T_(0.70, 0.235, 0)
    g.lathe([(0, 0), (0.036, 0), (0.038, 0.004), (0.038, 0.105), (0.035, 0.105), (0.035, 0.012)], ALU, Ms, 36)
    q = rnd(9)
    for i, m in enumerate((KRASG, CHR2, ORANJ, BELP, ZEL, CHR)):
        a = 2 * pi * i / 6 + 0.3
        p, d = (0.018 * cos(a), 0.018 * sin(a), 0.012), un(np.array([0.13 * cos(a), 0.13 * sin(a), 1.0]))
        L = q.uniform(0.145, 0.175)
        e = np.array(p) + d * L
        g.tube([p, tuple(e)], 0.0042, m, 10, Ms), g.tube([tuple(e), tuple(e + d * 0.007)], 0.0022, CHR, 8, Ms)
    # кактус
    Mc = T_(-0.52, 0.245, 0)
    g.lathe([(0, 0), (0.036, 0), (0.046, 0.062), (0.050, 0.064), (0.050, 0.078), (0.044, 0.078), (0.043, 0.070), (0, 0.070)], BELP, Mc, 36)
    grid(g, lambda u, v: ((0.036 + 0.0045 * np.cos(11 * 2 * pi * v)) * np.sin(pi * (0.10 + 0.90 * u)) * np.cos(2 * pi * v), (0.036 + 0.0045 * np.cos(11 * 2 * pi * v)) * np.sin(pi * (0.10 + 0.90 * u)) * np.sin(2 * pi * v), 0.118 + 0.054 * np.cos(pi * (0.10 + 0.90 * u))), 20, 88, ZEL, None, Mc, cv=True)
    for i in range(11):
        for j in range(5):
            a, b = 2 * pi * i / 11, pi * (0.22 + 0.13 * j)
            p = np.array([0.041 * sin(b) * cos(a), 0.041 * sin(b) * sin(a), 0.118 + 0.056 * cos(b)])
            d = un(np.array([sin(b) * cos(a), sin(b) * sin(a), cos(b)]))
            for e in (-0.5, 0.0, 0.5):
                g.tube([tuple(p), tuple(p + 0.009 * un(d + e * np.array([-sin(a), cos(a), 0.4])))], 0.00045, BELP, 4, Mc)
    g.lathe([(0, 0.168), (0.009, 0.170), (0.012, 0.176), (0.007, 0.182), (0, 0.183)], ORANJ, Mc, 14)
    return g.done()


def lampa_():
    """Светодиодная лампа: тяжёлый круг, стойка; голова отдельно — ноль в шарнире, светит вниз."""
    g = Geo()
    g.lathe([(0, 0), (0.078, 0), (0.080, 0.004), (0.080, 0.014), (0.076, 0.018), (0, 0.018)], ALU, None, 48)
    g.tube([(0, 0, 0.018), (0, 0, 0.40)], 0.0075, ALU, 16), g.lathe([(0, 0.388), (0.015, 0.390), (0.015, 0.412), (0, 0.414)], CHR, None, 24)
    h = Geo()
    rbox(h, (0.17, 0, 0.0), (0.36, 0.036, 0.013), 0.005, ALU, n=3), rbox(h, (0.185, 0, -0.0075), (0.30, 0.026, 0.004), 0.0015, LAMPL, n=1)
    return g.done(), h.done()


def paket(tx):
    """Пакетик с красной застёжкой 7,4 × 11: внизу сероватый порошок, сверху пустая плёнка. Ноль — середина, лежит на столе."""
    g = Geo()
    a, b = 0.0370, 0.0550
    q = rnd(3)
    F = [(q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(0.10, 0.24), q.uniform(-0.5, 1.0)) for _ in range(26)]

    def verh_(u):
        return -0.002 + 0.0055 * np.sin(5.1 * u + 0.6) + 0.0030 * np.sin(11 * u + 2.0) - 0.007 * (2 * u - 1) ** 2

    def vys(x, y, yt):
        s, r = np.clip(1 - (np.abs(x) / 0.0335) ** 3.2, 0, 1), np.clip((yt - y) / 0.016, 0, 1) * np.clip((y + 0.0515) / 0.011, 0, 1)
        z = 0.0125 * s ** 0.55 * r ** 0.55
        k = sum(h * np.exp(-(((x / a - fx) ** 2 + ((y + 0.024) / 0.030 - fy) ** 2) / fr ** 2)) for fx, fy, fr, h in F)
        return z * (1 + 0.20 * np.clip(k, -1, 1.5))

    def por(u, v):
        yt = verh_(u)
        x, y = 0.0335 * (2 * u - 1), -0.0515 + (yt + 0.0515) * v
        return x, y, 0.0012 + vys(x, y, yt)

    grid(g, por, 60, 60, PORO, rect(tx, "порошок"))
    # швы по краям и дно
    for s in (-1, 1):
        rbox(g, (s * (a - 0.0011), -0.002, 0.0013), (0.0026, 2 * b - 0.004, 0.0016), 0.0006, PLEN, n=1)
    rbox(g, (0, -b + 0.0012, 0.0013), (2 * a, 0.0030, 0.0016), 0.0006, PLEN, n=1), rbox(g, (0, b - 0.0010, 0.0013), (2 * a, 0.0016, 0.0014), 0.0006, PLEN, n=1)
    # застёжка: красная жила и две светлые
    for y, w, m in ((0.0375, 0.0026, ZIPK), (0.0342, 0.0014, PLEN), (0.0408, 0.0014, PLEN)):
        g.tube([(-a + 0.001, y, 0.0024), (-0.012, y, 0.0034), (0.012, y, 0.0034), (a - 0.001, y, 0.0024)], w / 2, m, 10)

    def poloska(P, w, m, up=0.0011):
        """Блик на плёнке: узкая полоска с острыми концами по поверхности."""
        C = S11.desk_smooth([(x, y, 0) for x, y in P], 10)
        n = len(C)
        T = np.gradient(C, axis=0)
        T /= np.maximum(np.linalg.norm(T, axis=1)[:, None], 1e-9)
        R = np.stack([-T[:, 1], T[:, 0]], 1)
        L_ = []
        for i in range(n):
            k = w / 2 * sin(pi * min(1, max(0, i / (n - 1)))) ** 0.6
            r = []
            for s in (-1, 1):
                x, y = C[i, 0] + s * R[i, 0] * k, C[i, 1] + s * R[i, 1] * k
                h = float(vys(np.array(x), np.array(y), np.array(verh_((x / 0.0335 + 1) / 2)))) if y < verh_((x / 0.0335 + 1) / 2) else 0.0
                r.append((x, y, 0.0012 + h + up))
            L_.append(r)
        for i in range(n - 1):
            g.face([L_[i][0], L_[i + 1][0], L_[i + 1][1], L_[i][1]], m), g.face([L_[i][1], L_[i + 1][1], L_[i + 1][0], L_[i][0]], m)

    for P, w, m in (
        ([(-0.0285, -0.044), (-0.0300, -0.020), (-0.0275, 0.004), (-0.0290, 0.029)], 0.0030, BLIK),
        ([(-0.0225, -0.030), (-0.0232, -0.012), (-0.0215, 0.002)], 0.0013, BLIK),
        ([(0.0290, -0.036), (0.0265, -0.018), (0.0285, 0.0), (0.0255, 0.026)], 0.0018, BLIK2),
        ([(-0.010, 0.006), (0.004, 0.013), (0.018, 0.010), (0.027, 0.018)], 0.0014, BLIK2),
        ([(-0.024, 0.012), (-0.008, 0.020), (0.010, 0.017)], 0.0010, BLIK2),
        ([(0.006, -0.047), (0.016, -0.041), (0.026, -0.045)], 0.0012, BLIK),
        ([(-0.016, 0.030), (0.0, 0.0265), (0.020, 0.0305)], 0.0012, BLIK2),
        ([(-0.030, 0.048), (-0.010, 0.0465), (0.008, 0.049)], 0.0012, BLIK),
        ([(0.012, -0.022), (0.019, -0.012), (0.021, 0.001)], 0.0011, BLIK),
    ):
        poloska(P, w, m)
    return g.done()


def papka_(tx):
    """Красная папка: петля по дальнему краю, ноль — середина низа."""
    g = Geo()
    w, h, t = 0.230, 0.310, 0.016
    U = rect(tx, "дело")
    rbox(g, (0, 0, 0.0014), (w, h, 0.0028), 0.0010, KRASG, n=2), rbox(g, (0, h / 2 - 0.0015, t / 2), (w, 0.005, t), 0.002, KRASG, n=2)
    q = rnd(5)
    for i in range(7):
        g.box((q.uniform(-0.002, 0.003), -0.001 + q.uniform(-0.003, 0.002), 0.0037 + 0.0015 * i), (0.212, 0.297, 0.0013), BM.KRAI, R_("z", q.uniform(-0.8, 0.8)))
    g.done
    i0 = len(g.V)
    rbox(g, (0, 0, t - 0.0014), (w, h, 0.0028), 0.0010, KRASP, n=2, uv=U)
    for V in range(i0, len(g.V)):
        if g.U[V][0, 0] < 0:
            g.U[V][:] = (U[0] + 8, U[1] + 8)
    for i in range(3):
        g.box((w / 2 + 0.003, 0.09 - 0.055 * i, 0.006 + 0.002 * i), (0.016, 0.030, 0.0008), (ORANJ, ZEL, SKL)[i])
    return g.done()


def bumaga_(tx, listy=1):
    """Стопка дел слева и пара листов (listy = 0 — только стопка)."""
    g = Geo()
    q = rnd(12)
    z = 0.0
    for i, m in enumerate((SKL, KRASG, SKL, ORANJ)):
        h = 0.020 + 0.006 * (i % 2)
        M = T_(-0.60 + q.uniform(-0.01, 0.01), 0.085 + q.uniform(-0.01, 0.01), z) @ R_("z", q.uniform(-7, 7))
        rbox(g, (0, 0, 0.0014), (0.225, 0.300, 0.0028), 0.001, m, M, n=1), rbox(g, (0, 0, h - 0.0014), (0.225, 0.300, 0.0028), 0.001, m, M, n=1)
        for k in range(5):
            g.box((q.uniform(-0.003, 0.004), q.uniform(-0.004, 0.003), 0.0045 + (h - 0.009) * k / 4), (0.212, 0.294, (h - 0.008) / 5.4), BM.KRAI, M @ R_("z", q.uniform(-1, 1)))
        z += h
    if listy == 0:
        return g.done()
    for i, (n, x, y, r) in enumerate((("tablica", 0.30, -0.27, 9), ("smeta", -0.28, 0.13, -11))):
        n = "д_" + BM.NAMES[(i * 3 + 1) % len(BM.NAMES)]
        U = rect(tx, n)
        M = T_(x, y, 0.0006 + 0.0004 * i) @ R_("z", r)
        a, b = 0.105, 0.1485
        g.face([(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0)], BUMT, [(U[0], U[1] + U[3]), (U[0] + U[2], U[1] + U[3]), (U[0] + U[2], U[1]), (U[0], U[1])], M)
    return g.done()


def komnata(tx):
    """Кабинет: пол, потолок со светильниками, стены, доска, дверь, рама окна. Ноль — пол под серединой стола."""
    g = Geo()
    B = lambda c, d, m, M=None, ch=0.006: g.box(c, d, m, M, ch=ch)
    B((0, -1.36, -0.05), (5.0, 4.34, 0.10), POLT), B((0, -1.36, 3.16), (5.0, 4.34, 0.12), STEN)
    for x in (-2.45, 2.45):
        B((x, -1.36, 1.55), (0.10, 4.34, 3.2), STEN)
    B((0, -3.45, 1.55), (5.2, 0.10, 3.2), STEN)
    for x in (-1.2, 1.2):
        for y in (-0.5, -2.2):
            g.box((x, y, 3.095), (1.0, 0.26, 0.012), POTS)
    quad(g, (-1.5, -3.39, 1.05), (1, 0, 0), (0, 0, 1), 1.6, 0.9, STENT, tx.full("доска")), B((-0.7, -3.395, 1.5), (1.68, 0.02, 0.98), ALU)
    B((1.25, -3.39, 1.05), (0.95, 0.04, 2.1), DUB), B((1.25, -3.38, 1.05), (0.85, 0.05, 2.0), GRG), g.lathe([(0.02, 0), (0.02, 0.03), (0, 0.032)], ALU, T_(0.92, -3.355, 1.02) @ R_("x", -90), 14)
    # окно: алюминиевая рама, резинка, без ручки
    for x in (-1.25, 1.25):
        B((x, YG, 1.55), (0.10, 0.16, 3.2), RAMA), B((x - 0.055 * (1 if x > 0 else -1), YG, 1.55), (0.012, 0.05, 3.1), REZ)
    for z, h in ((0.06, 0.12), (3.13, 0.12)):
        B((0, YG, z), (2.6, 0.16, h), RAMA)
    B((0, YG - 0.10, 0.42), (2.44, 0.05, 0.04), ALU)
    for x in (-1.0, -0.5, 0, 0.5, 1.0):
        for z in (0.10, 3.09):
            g.lathe([(0.011, 0), (0.011, 0.004), (0, 0.006)], CHR, T_(x, YG + 0.08, z) @ R_("x", -90), 10)
    return g.done()


def kresl():
    """Рабочее кресло: сетчатая спинка по росту, пятилучевая база."""
    g = Geo()
    rbox(g, (0, 0, 0.47), (0.48, 0.46, 0.075), 0.034, CHR2, n=4)
    grid(g, lambda u, v: (0.215 * (2 * u - 1) * (1 - 0.16 * v ** 3), -0.235 - 0.05 * v + 0.05 * (2 * u - 1) ** 2, 0.56 + 0.50 * v), 14, 14, GRG, None)
    grid(g, lambda u, v: (0.215 * (2 * u - 1) * (1 - 0.16 * v ** 3), -0.238 - 0.05 * v + 0.05 * (2 * u - 1) ** 2, 0.56 + 0.50 * v), 14, 14, GRG, None, flip=True)
    g.tube([(-0.215, -0.185, 0.56), (-0.200, -0.215, 0.85), (-0.182, -0.235, 1.06), (0, -0.290, 1.075), (0.182, -0.235, 1.06), (0.200, -0.215, 0.85), (0.215, -0.185, 0.56), (0, -0.235, 0.545), (-0.215, -0.185, 0.56)], 0.013, CHR, 12)
    g.tube([(0, -0.24, 0.72), (0, -0.27, 0.55), (0, -0.10, 0.43)], 0.020, CHR, 12), g.tube([(0, 0, 0.44), (0, 0, 0.12)], 0.026, ALU, 16)
    for s in (-1, 1):
        g.tube([(s * 0.23, -0.05, 0.46), (s * 0.275, -0.05, 0.50), (s * 0.275, -0.05, 0.66)], 0.013, CHR, 12), rbox(g, (s * 0.275, 0.0, 0.675), (0.070, 0.26, 0.026), 0.012, CHR2, n=3)
    for i in range(5):
        a = 2 * pi * i / 5 + 0.3
        g.tube([(0.02 * cos(a), 0.02 * sin(a), 0.115), (0.29 * cos(a), 0.29 * sin(a), 0.075)], 0.016, ALU, 10), g.lathe([(0, -0.012), (0.028, -0.012), (0.030, 0), (0.028, 0.012), (0, 0.012)], CHR, T_(0.29 * cos(a), 0.29 * sin(a), 0.030) @ R_("x", 90), 16)
    return g.done()


NW, FH = 16, 3.6  # окон на этаже, высота этажа
I0 = 12  # твоё окно
NE = (-9, 15)  # этажи относительно твоего


def bay(i, j):
    """Левый нижний угол окна: x, z."""
    return -1.25 + 2.5 * (i - I0), FH * j - 0.22


def fasad(tx, gorit):
    """Фасад башни: gorit(i, j) — светится ли окно. Своё окно пропущено."""
    g = Geo()
    q = rnd(33)
    for j in range(*NE):
        for i in range(NW):
            x, z = bay(i, j)
            n = int(q.integers(NOKN))
            if (i, j) == (I0, 0):
                continue
            quad(g, (x + 2.5, YG + 0.04, z), (-1, 0, 0), (0, 0, 1), 2.5, FH, OKN, tx.full(f"о{n}_{int(gorit(i, j))}"))
    return g.done()


NOKN = 14


def karkas():
    """Стойки и пояса фасада."""
    g = Geo()
    z0, z1 = FH * NE[0] - 0.3, FH * NE[1]
    for i in range(NW + 1):
        x = -1.25 + 2.5 * (i - I0)
        g.box((x, YG + 0.12, (z0 + z1) / 2), (0.085, 0.16, z1 - z0), RAMA, ch=0.010)
    for j in range(NE[0], NE[1] + 1):
        z = FH * j - 0.22
        g.box((-1.25 + 2.5 * (NW / 2 - I0), YG + 0.08, z + 0.04), (2.5 * NW, 0.14, 0.34), FASM, ch=0.012), g.box((-1.25 + 2.5 * (NW / 2 - I0), YG + 0.17, z + 0.19), (2.5 * NW, 0.05, 0.030), ALU)
    # угол башни
    for i, s in ((0, -1), (NW, 1)):
        x = -1.25 + 2.5 * (i - I0)
        g.box((x + s * 0.30, YG - 12.0, (z0 + z1) / 2), (0.60, 24.4, z1 - z0), FASM, ch=0.05)
    return g.done()


def init():
    if "pl" in _K:
        return _K
    D = _K
    tx = Tex(4096, 6144)
    tx.add("экран", 62, 35, ekran, 30), tx.add("крышка", 80, 40, krysh, 24), tx.add("телефон", 7, 14.6, telefon, 60), tx.add("кружка", 12, 6, krug_, 40)
    for i, (s, a, b) in enumerate(((("ШЕФ", "ЖДЁТ"), "ffe45c", "f0c838"), (("МИША", "23:00"), "ff9cc4", "f074a4"), (("СПАТЬ!",), "8ce0b0", "5cc890"))):
        tx.add(f"зап{i}", 7.6, 7.6, nakl(s, a, b), 40)
    for j, row in enumerate(KEYS_):
        for i, s in enumerate(row):
            w = 1.6 * (1.55 if len(s) > 1 else 1.0)
            tx.add(f"кл{j}_{i}", w, 1.6, klavish(s, w), 42)
    tx.add("дело", 23, 31, delo, 40), tx.add("порошок", 8, 7, poroshok, 130), tx.add("табл", 40, 9, plakat, 26), tx.add("доска", 160, 90, doska, 4)
    for n in {BM.NAMES[1 % len(BM.NAMES)], BM.NAMES[4 % len(BM.NAMES)]}:
        tx.add("д_" + n, BM.PW, BM.PH, BM.DOCS[n], 30)
    for i in range(NOKN):
        for s in (0, 1):
            tx.add(f"о{i}_{s}", 2.5, 3.6, okno_(i, s), 150)
    D["tx"] = tx
    D["стол"], D["лампа"], D["пакет"], D["папка"], D["бумаги"], D["комната"], D["кресло"] = stol_(tx), lampa_(), paket(tx), papka_(tx), bumaga_(tx), komnata(tx), kresl()
    g = Geo()
    rbox(g, (0, 0.006, 0.045), (0.40, 0.006, 0.09), 0.002, ALU, n=1), quad(g, (0.20, 0.0100, 0.0), (-1, 0, 0), (0, 0, 1), 0.40, 0.09, TABP, tx.full("табл"))
    quad(g, (-0.20, 0.0025, 0.0), (1, 0, 0), (0, 0, 1), 0.40, 0.09, TABP, tx.full("табл"))
    D["табл"] = g.done()
    D["каркас"], D["стопка"] = karkas(), bumaga_(tx, 0)
    im, skp = gorod7.moskva(2.0, False)
    p = Place(tx.done(), np.full((64, 64, 3), 30, "u1"), (-16.0, 16.0, 2.0), im, np.array(skp, "f8"), L=(-0.50, -0.42, 0.75), fog=(28, 34, 84, 90.0, 400.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-10.0, 10.0, 256 / 20.0, 1.0), wet=0.0, hgt=3.0, dark=0.4)
    p.tn = np.array([0.80, 0.86, 1.10, 1.0, 0.5])
    p.EV = S11.okruzhenie()
    D["pl"] = p
    q_ = Place.__new__(Place)  # тот же кабинет, когда горит потолок: вид снаружи
    q_.__dict__.update(p.__dict__)
    q_.tn = np.array([1.00, 1.02, 0.98, 1.0, 0.5])
    D["pl_"] = q_
    return D


def nav(P, C):
    """Матрица: ось −z смотрит из P в C."""
    z = -unit(np.asarray(C, "f8") - np.asarray(P, "f8"))
    y = unit(np.cross(z, [1.0, 0, 0]))
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = np.cross(y, z), y, z, P
    return M


PAK = T_(-0.250, -0.120, 0.0004) @ R_("z", -9)  # где лежит пакетик
PAP = T_(-0.255, -0.105, 0.0172)  # папка над ним


def set_(X, pap=None, sv=1.0):
    """Кабинет на своём этаже. pap — место папки; sv — сила лампы."""
    D = init()
    S, F = T_(0, 0, Z0), T_(0, 0, ZF)
    X.add(D["комната"], F).add(D["стол"], S).add(D["бумаги"], S)
    a, h = D["лампа"]
    L0 = S @ T_(-0.44, 0.285, 0)
    X.add(a, L0), X.add(h, L0 @ T_(0, 0, 0.400) @ R_("z", -52) @ R_("y", 7))
    X.add(D["пакет"], S @ PAK)
    X.add(D["папка"], S @ (PAP if pap is None else pap))
    c = (S @ np.array([-0.31, 0.10, 0.385, 1]))[:3]
    X.light(tuple(c), "ffd89c", 0.95, 1.45 * sv, (0.10, -0.42, -0.90), 0.30)
    X.light(tuple(c), "ffd8a0", 1.0, 0.45), X.light((0.02, 0.02, Z0 + 0.32), "8cb8ff", 0.80, 0.75), X.light((0.9, -0.5, Z0 + 0.9), "a0acff", 1.8, 0.60), X.light((-0.2, -0.9, Z0 + 0.8), "ffc8a0", 1.7, 0.45)
    return D
