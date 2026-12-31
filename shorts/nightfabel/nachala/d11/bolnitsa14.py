"""Больница в тонах «Драйва»: вечер, тёмный холодный фон, тёплый свет слева. Прежняя (bolnitsa11) была выбелена: пятая часть кадра светлее 200.
Подменяются только краски и свет, сцена и позы те же."""
import os

os.environ["G14"] = "1"

from bolnitsa11 import *
import bolnitsa11 as BO
import figury15

BO.OST = mat2("56688a", "3c4c6c", "222c48", "10162a", "b0c4e0", "33425e", hard=0, hiw=0.10, line=0.30)
BO.RAMA = mat2("8494ac", "586882", "2c3850", "141c30", "d8e4f4", "4c5c78", hard=0, hiw=0.5, line=0.35)
BO.PLITA = mat2("58607a", "434a62", "262c42", "121626", "a8b4d0", "3a4058", hard=0, hiw=0.12, line=0.35)
BO.KOZYR = mat2("2a7c80", "1a5a62", "0c2c38", "06161e", "80d0d0", "1c5c64", hard=0, hiw=0.3, line=0.35)
BO.KAF = mat2("8ea2ac", "6c808e", "3a4a5c", "1c2838", "dce8f0", "5c7080", hard=0, hiw=0.35, line=0.0, tex=1)
BO.DVER = mat2("4c8c88", "346c6c", "163a42", "081c24", "a8dcd4", "2c6066", hard=0, hiw=0.3, line=0.35)


def fasad(c):
    """Вечер: за стеклом тёплый холл, лампы горят, рисунки на стекле приглушены."""
    c.drawRect(skia.Rect.MakeWH(6, 2.5), pt(sh=lin(0, 0, 0, 2.5, ["6c5a5c", "a47852", "b88050", "5c4440"], [0, 0.35, 0.7, 1])))
    for x, y, w in ((0.7, 0.35, 0.8), (1.72, 0.24, 0.7), (4.5, 0.26, 0.7)):
        c.drawPath(ell(x, y, w * 0.5, 0.07), pt("ffd894", 0.95))
    c.drawRect(skia.Rect.MakeLTRB(4.2, 1.5, 5.8, 2.1), pt("2c686c")), c.drawRect(skia.Rect.MakeLTRB(4.15, 1.44, 5.85, 1.52), pt("c8a878"))
    for i, (x, y) in enumerate(((0.18, 0.62), (0.95, 0.78), (0.35, 1.50), (1.12, 1.66), (4.25, 0.55), (5.00, 0.70), (5.45, 0.46), (2.05, 0.60), (3.42, 0.62))):
        ris_det(c, x, y, i, 0.50, "d8bc94")
    for x, w, a in ((0.4, 0.5, 0.14), (1.1, 0.16, 0.12), (3.2, 0.7, 0.12), (4.9, 0.3, 0.12)):
        c.drawPath(kit.poly([(x + 0.8, 0), (x + 0.8 + w, 0), (x + w, 2.5), (x, 2.5)]), pt("8cb0d8", a))


def vyveska(c):
    c.drawRect(skia.Rect.MakeWH(24, 7), pt(sh=lin(0, 0, 0, 7, ["1c6c70", "124c54"])))
    for w, y in (("ДЕТСКАЯ", 2.15), ("БОЛЬНИЦА", 4.95)):
        lab(c, w, 12, y, 2.15 * min(1, 20 / lwid(w, 2.15, BLACK())), BLACK(), pt("ffe0a4"))


def koridor(c):
    c.drawRect(skia.Rect.MakeWH(3, 3), pt(sh=lin(0, 0, 0, 3, ["8c6450", "74503f", "4c3434"])))
    c.drawRect(skia.Rect.MakeXYWH(0, 1.9, 3, 1.1), pt("5c3430")), c.drawRect(skia.Rect.MakeXYWH(0, 1.86, 3, 0.05), pt("a87c58"))
    for i, (x, y, w) in enumerate(((0.3, 0.55, 0.46), (1.094, 0.965, 0.30), (1.75, 0.40, 0.46), (2.4, 0.72, 0.46))):
        ris_det(c, x, y, i + 1, w, "c4a482")


def plitka(c):
    c.drawRect(skia.Rect.MakeWH(3, 3), pt("2c3c4c"))
    for i in range(20):
        for j in range(20):
            col = "2c7478" if j == 10 else ("6c8494", "647c8c", "5c7484")[(i * 7 + j * 13 + i * j) % 3]
            c.drawPath(rr(i * 0.15 + 0.004, j * 0.15 + 0.004, 0.142, 0.142, 0.008), pt(col))
            c.drawLine(i * 0.15 + 0.016, j * 0.15 + 0.014, i * 0.15 + 0.10, j * 0.15 + 0.014, pt("b4ccd8", 0.6, 0.006))


BO.plitka = plitka
_lum = BO.lum
BO.lum = lambda c, *a, **k: _lum("6c4834" if c == "c89868" else c, *a, **k)
BO.fasad, BO.vyveska, BO.koridor = fasad, vyveska, koridor
_i0 = BO.init


def init():
    if "готово" in BO._Q:
        return
    _i0()
    BO._Q["день"].tn = np.array([0.80, 0.84, 0.98, 1.0, 0.5])


BO.init = init
yulya, lesha = BO.yulya, BO.lesha
yulya.build = lesha.build = init
SHOTS, DUR, TITLES = [(yulya, 0.0, None), (lesha, 1.0, None)], 2.0, []
