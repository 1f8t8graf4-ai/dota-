"""Договор ровно лицом к зрителю: три участка, сумма, роспись и огромная печать «УВОЛЕН». 1 = 3 см, стол из stol.py."""
import subprocess
from lib import *
import stol
from stol import PW, PH, U3, PZ, Ink, cm, SCRAWL
import desk

HERE_ = os.path.dirname(os.path.abspath(__file__))
_G = {}
stol.Tex = lambda w, h, T=stol.Tex: T(w, 12800)  # на листе теперь больше рисунков
PAP5 = mat2("fffaf0", "f6ebd8", "a596b8", "4d3a5c", "ffffff", "ffd8b0", tex=1, hiw=0.25)
PRINT = lum("ffffff", tex=1, cut=1)
INKB = lum("2438b4")
MARK = lum("e8242f")
INKL = mat2("6a74a8", "505a90", "2c3466", "141a3c", "a0a8d0", "5a64a0", line=0, hiw=0)
CX5, CY5, CW5, CH5 = (0.85, 7.55, 14.25), 6.35, 5.9, 7.4
SW, SH = 18.6, 6.1  # оттиск, см


def cards():
    p = os.path.join(os.environ.get("CARDS", os.path.join(HERE_, "__pycache__")), "cards5.npz")
    if not os.path.exists(p):
        subprocess.run([sys.executable, os.path.join(HERE_, "karty.py"), p], check=True)
    z = np.load(p)
    return [z[f"c{i}"] for i in range(3)]


def paper5(c):
    ink = "262b52"
    f, fb, fs = kit.SERIF(), kit.SERIF(True), kit.SANS(True)
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt(sh=lin(0, 0, PW, PH, ["fffcf4", "f7ecd8"])))
    c.drawRect(skia.Rect.MakeXYWH(0.42, 0.42, PW - 0.84, PH - 0.84), pt("24428c", 0.9, 0.07))
    c.drawPath(poly([(1.35, 1.75), (2.05, 1.05), (2.75, 1.75), (2.05, 2.45)]), pt("24428c"))
    c.drawPath(poly([(1.75, 1.75), (2.05, 1.45), (2.35, 1.75), (2.05, 2.05)]), pt("fffaf0"))
    lab(c, "БАНК «МЕГАПОЛИС»", 3.15, 1.75, 0.50, fs, pt("24428c"), 0)
    s = "КРЕДИТНЫЙ ДОГОВОР"
    lab(c, s, PW / 2, 3.55, 1.22 * min(1, (PW - 2.6) / lwid(s, 1.22, fs)), fs, pt(ink))
    lab(c, "24 000 000 €", PW / 2, 5.12, 0.92, BLACK(), pt("d8242f"))
    for i, (im, n) in enumerate(zip(cards(), ("ПОЛЕ", "ФЕРМА", "ЧАСТЬ"))):
        x = CX5[i]
        c.drawPath(rr(x - 0.10, CY5 - 0.10, CW5 + 0.20, CH5 + 1.30, 0.22), pt("24428c"))
        h, w = im.shape[:2]
        a = skia.Image.fromarray(np.dstack([im, np.full((h, w), 255, "u1")]).copy(), colorType=skia.kRGBA_8888_ColorType)
        c.save()
        c.clipPath(rr(x, CY5, CW5, CH5, 0.14), skia.ClipOp.kIntersect, True)
        c.drawImageRect(a, skia.Rect.MakeXYWH(x, CY5, CW5, CH5), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        c.restore()
        c.drawCircle(x + 0.72, CY5 + CH5 + 0.60, 0.44, pt("ffffff"))
        lab(c, str(i + 1), x + 0.72, CY5 + CH5 + 0.60, 0.46, BLACK(), pt("d8242f"))
        lab(c, n, x + 3.35, CY5 + CH5 + 0.60, 0.52, fs, pt("ffffff"))
    for i, s in enumerate(("Заёмщик берёт кредит на покупку трёх участков", "под жилой посёлок и обязуется вернуть его в срок.", "За проверку участков отвечает начальник", "кредитного отдела.")):
        lab(c, s, 1.0, 16.4 + i * 1.02, 0.50, f, pt(ink), 0)
    lab(c, "Подпись:", 1.0, 24.0, 0.80, fb, pt(ink), 0)
    c.drawLine(5.7, 24.55, 20.0, 24.55, pt(ink, 1, 0.09))
    lab(c, "Срок: 10 лет", 1.0, 26.6, 0.46, f, pt(ink, 0.75), 0)
    lab(c, "Экземпляр банка", PW - 1.0, 26.6, 0.46, f, pt(ink, 0.75), 1)


def fired(c):
    """Оттиск с подложкой: текст под ним не мешает прочитать слово."""
    r = "dc1f2e"
    c.drawPath(rr(0.10, 0.10, SW - 0.2, SH - 0.2, 0.75), pt("fff4ea"))
    c.drawPath(rr(0.36, 0.36, SW - 0.72, SH - 0.72, 0.55), pt(r, 1, 0.46))
    c.drawPath(rr(0.86, 0.86, SW - 1.72, SH - 1.72, 0.30), pt(r, 1, 0.13))
    s = "УВОЛЕН"
    h = min(3.05, 3.05 * (SW - 3.0) / lwid(s, 3.05, BLACK()))
    lab(c, s, SW / 2, SH / 2, h, BLACK(), pt(r))
    q = rnd(12)
    for _ in range(150):
        x, y, k = q.uniform(0.3, SW - 0.3), q.uniform(0.3, SH - 0.3), q.uniform(0.02, 0.07)
        c.drawPath(ell(x, y, k * q.uniform(1, 2.6), k), pt("fff4ea"))


def extra(tx):
    import veschi
    veschi.extra(tx)
    tx.add("paper5", PW, PH, paper5, 100)
    tx.add("fired", SW, SH, fired, 110)


def init():
    if _G:
        return _G
    import veschi
    d = stol.init(None, extra)
    tx = d["tx"]
    _G["tablo"] = veschi.tablo(tx)
    for i, k in enumerate(veschi.FOLDS):
        _G["п_" + k] = veschi.folder5(tx, k, 0.62, k == "дело", i + 1)
    g = Geo()
    w, h = PW * U3, PH * U3
    for i, (a, dx, dy) in enumerate(((1.4, 0.07, -0.07), (-0.9, -0.08, 0.04))):
        g.box((dx, dy, 0.03 + i * 0.03), (w, h, 0.03), stol.SHEET, R_("z", a))
    g.box((0, 0, 0.095), (w, h, 0.03), stol.SHEET)
    g.face([(-w / 2, -h / 2, 0.113), (w / 2, -h / 2, 0.113), (w / 2, h / 2, 0.113), (-w / 2, h / 2, 0.113)], PAP5, tx.full("paper5"))
    _G["paper"] = g.done()
    x, y = cm(7.3, 23.9)
    _G["ink"] = Ink([(a * 0.80 + x, b * 1.02 + y) for a, b in SCRAWL], 0.075, INKB, PZ + 0.004)
    g = Geo()
    w, h = SW * U3, SH * U3
    n = 1
    g.face([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], PRINT, tx.full("fired"))
    _G["print"] = g.done()
    q = rnd(4)
    _G["лист"] = []
    for i in range(3):  # листки, что вылетают из-под папок
        g = Geo()
        g.face([(-1.4, -1.9, 0), (1.4, -1.9, 0), (1.4, 1.9, 0.25), (-1.4, 1.9, 0.25)], stol.SHEET)
        for j in range(7):
            y = 1.45 - j * 0.42
            z = 0.012 + 0.25 * (y + 1.9) / 3.8
            for k in (1, -1):
                g.face([(-1.05, y - 0.05, z * 1.0 + (0 if k > 0 else -0.024)), (q.uniform(0.2, 1.05), y - 0.05, z + (0 if k > 0 else -0.024)), (q.uniform(0.2, 1.05), y + 0.05, z + (0 if k > 0 else -0.024)), (-1.05, y + 0.05, z + (0 if k > 0 else -0.024))][::k], INKL)
        _G["лист"].append(g.done())
    # большая печать: подошва по размеру оттиска
    g = Geo()
    g.box((0, 0, 0.10), (w * 0.99, h * 0.98, 0.20), stol.RUB, ch=0.05)
    g.box((0, 0, 0.66), (w * 1.03, h * 1.06, 0.92), stol.WOODH, ch=0.16)
    g.box((0, 0, 0.30), (w * 1.035, h * 1.07, 0.10), stol.BRASS, ch=0.03)
    g.lathe([(0.86, 1.10), (0.92, 1.26), (0.70, 1.40), (0.50, 1.52)], stol.BRASS, None, 48)
    g.lathe([(0.50, 1.50), (0.40, 2.0), (0.52, 2.8), (0.84, 3.5), (0.98, 4.1), (0.82, 4.7), (0.42, 5.02), (0, 5.10)], stol.WOODH, None, 48)
    _G["stamp"] = g.done()
    # красный карандаш обводит подпись
    x, y = cm(12.0, 23.7)
    a = np.linspace(-2.3, -2.3 - 2 * pi * 1.08, 46)
    r = 1 + 0.045 * np.linspace(0, 1, 46)
    _G["ring"] = Ink(np.stack([x + 2.45 * r * np.cos(a), y + 0.86 * r * np.sin(a)], 1), 0.060, MARK, PZ + 0.006)
    return _G


STP = cm(10.5, 13.4)
CAM = ((0.0, -2.05, 11.2), (0.0, -0.62, 0.0), 40)
