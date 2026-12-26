"""Доска Вадима: пробка в раме, снимки, карта, договор, записки и красная нить между булавками.
Единица — метр, доска стоит в плоскости x–z лицом к нам (−y), середина (0, 0, 1.5)."""
from forma import *
import ploskiy  # noqa: папка с рисунком людей
import os, gorod7, pero, stol11 as S11, ofis11 as O, bumagi11 as BM
from wheels import grid as setka

BW, BH, Z0 = 1.36, 1.96, 1.52
PROB = mat2("ffffff", "c8a498", "5c4058", "201424", "ffe8c8", "8c6c68", hard=0, tex=1, hiw=0.0, line=0.10)
BUM = mat2("ffffff", "e0d8dc", "7c74a0", "2c2444", "ffffff", "b0a4c0", hard=0, tex=1, hiw=0.12, line=0.30)
FOTO = mat2("ffffff", "dcd8e4", "7470a0", "241c3c", "ffffff", "a49cc0", hard=0, tex=1, hiw=0.55, line=0.30)
RAMA = mat2("9c6444", "643c30", "28161f", "10080e", "ffd0a4", "744838", hard=0, hiw=0.7, line=0.4)
NITK = mat2("f04050", "b01c34", "4c0c20", "24060f", "ffb0a8", "a02838", hard=0, hiw=0.5, line=0.35)
GOLOV = {k: mat2(a, b, c, "10060c", "ffffff", b, hard=0, hiw=1.0, line=0.4) for k, a, b, c in (("к", "f0384c", "a81830", "44081c"), ("ж", "ffcc3c", "c88420", "5c3414"), ("с", "4c9cf0", "2458b4", "101c50"), ("б", "f4f4fc", "b0b4d0", "4c5078"))}
IGLA = mat2("e8ecff", "9ca4c8", "3c4468", "10142c", "ffffff", "8c94bc", hard=0, hiw=1.0, line=0.3)
OBO = mat2("ffffff", "9cb4b4", "38465c", "141c34", "ffffff", "7c90a0", hard=0, tex=1, hiw=0.1, line=0)
_K = {}


def HAND():
    if "h" not in _K:
        _K["h"] = skia.Typeface.MakeFromFile(os.path.join(os.environ["FONTS"], "MarckScript-Regular.ttf"))
    return _K["h"]



# ------------------------------------------------------------ рисунки (сантиметры)
def probka(c):
    """Пробка 136 × 196: крошка трёх цветов, дырочки от старых булавок."""
    import cv2

    k = 11
    w, h = int(BW * 100 * k), int(BH * 100 * k)
    a = np.zeros((h, w, 3), "f4")
    a[:] = (0.66, 0.46, 0.31)
    q = rnd(6)
    for s, m, col, sil in ((4.2, 0.34, (0.55, 0.36, 0.23), 0.55), (2.6, 0.44, (0.76, 0.56, 0.39), 0.55), (1.9, 0.62, (0.36, 0.22, 0.15), 0.60), (1.4, 0.62, (0.84, 0.65, 0.46), 0.55)):
        z = cv2.GaussianBlur(q.random((h, w)).astype("f4"), (0, 0), s)
        z = (z - z.min()) / (z.max() - z.min())
        v = np.clip((z - np.quantile(z, 1 - (1 - m) * 0.40)) * 22, 0, 1)[..., None]
        a = a * (1 - sil * v) + np.array(col, "f4") * sil * v
    a *= 0.95 + 0.10 * cv2.GaussianBlur(q.random((h, w)).astype("f4"), (0, 0), 1.0)[..., None]
    a *= (0.90 + 0.20 * cv2.resize(q.random((7, 5)).astype("f4"), (w, h), interpolation=cv2.INTER_CUBIC))[..., None]
    pic(np.clip(a * 255, 0, 255).astype("u1"))(c) if False else c.drawImageRect(skia.Image.fromarray(np.dstack([np.clip(a * 255, 0, 255).astype("u1"), np.full((h, w), 255, "u1")]), colorType=skia.kRGBA_8888_ColorType), skia.Rect.MakeWH(BW * 100, BH * 100), skia.SamplingOptions(skia.FilterMode.kLinear), None)
    for _ in range(90):
        x, y = q.uniform(4, 132), q.uniform(4, 192)
        c.drawCircle(x, y, 0.16, pt("2c1810", 0.8)), c.drawCircle(x - 0.05, y - 0.06, 0.24, pt("f8d8a8", 0.35, 0.06))


def polya(c, w, h, n=1.0, niz=4.2):
    """Белые поля снимка."""
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["fbf8f2", "ece6e0"])))
    return skia.Rect.MakeLTRB(n, n, w - n, h - niz)


def foto_misha(c):
    """Снимок 20 × 24: Миша в клубе."""
    r = polya(c, 20, 24)
    c.save(), c.clipRect(r)
    c.drawRect(r, pt(sh=lin(0, 0, 14, 20, ["54208c", "a82c8c", "341468"], [0, 0.55, 1])))
    q = rnd(4)
    for _ in range(26):
        c.drawCircle(q.uniform(1, 19), q.uniform(1, 13), q.uniform(0.3, 1.2), pt(("ff7cd0", "7cd8ff", "ffd47c", "c89cff")[int(q.integers(0, 4))], q.uniform(0.18, 0.5), blur=0.12))
    c.drawPath(poly([(-2, 0), (6, 0), (13, 20), (4, 20)]), pt("ff9ce0", 0.16, blur=0.5)), c.drawPath(poly([(20, 0), (16, 0), (9, 20), (15, 20)]), pt("8ce0ff", 0.14, blur=0.5))
    c.save(), c.translate(10.0, 13.2), c.scale(0.268, 0.268)
    pero.play(c, pero.ask("misha", 16, dict(tag=0, ty=62, mouth="smile", teeth=1, shades=0, _sv=dict(warm="ffc0e4", rim="8fe4ff", k=0.8))))
    c.restore()
    c.drawRect(r, pt(sh=lin(0, 0, 20, 20, [C("ffffff", 0.20), C("ffffff", 0.0), C("ffffff", 0.0)], [0, 0.34, 1])))
    c.restore()
    lab(c, "Миша Вуду", 10, 21.75, 2.0, HAND(), pt("c02038"))


def foto_ty(c):
    """Снимок 20 × 24: ты в костюме, вместо лица — жёлтая наклейка «ТЫ»."""
    r = polya(c, 20, 24)
    c.save(), c.clipRect(r)
    c.drawRect(r, pt(sh=lin(0, 0, 0, 20, ["b4d4f0", "6c94cc", "3c5c9c"], [0, 0.6, 1])))
    q = rnd(9)
    for i, (x, w, h) in enumerate(((0.5, 3.4, 11), (4.4, 2.6, 14), (7.6, 3.2, 9), (12.0, 3.0, 13), (15.6, 4.4, 10))):
        c.drawRect(skia.Rect.MakeXYWH(x, 19 - h, w, h), pt(("5478b4", "44649c", "6488c0")[i % 3]))
        for a in range(int(w / 0.8)):
            for b in range(int(h / 1.0)):
                c.drawRect(skia.Rect.MakeXYWH(x + 0.25 + 0.8 * a, 19.4 - h + 1.0 * b, 0.42, 0.56), pt("ffe8b0" if q.random() < 0.5 else "2c4478", 0.75))
    sh = kit.curve
    # плечи, рубашка, галстук
    p = skia.Path()
    p.moveTo(-0.5, 21), p.cubicTo(0.2, 15.6, 3.2, 14.6, 7.4, 13.4), p.lineTo(12.6, 13.4), p.cubicTo(16.8, 14.6, 19.8, 15.6, 20.5, 21), p.close()
    c.drawPath(p, pt(sh=lin(0, 13, 20, 20, ["3c4468", "262c4c", "151830"], [0, 0.45, 1])))
    c.drawPath(poly([(7.6, 13.2), (12.4, 13.2), (10.6, 20.0), (9.4, 20.0)]), pt(sh=lin(7, 13, 13, 18, ["ffffff", "c8d0ec"])))
    c.drawPath(poly([(7.3, 11.0), (12.7, 11.0), (12.4, 13.8), (10, 15.4), (7.6, 13.8)]), pt(sh=lin(7, 11, 13, 15, ["d89c78", "a86c58"])))  # шея
    for s in (-1, 1):
        c.drawPath(poly([(10 + s * 2.8, 12.6), (10 + s * 0.2, 15.2), (10 + s * 1.5, 16.6), (10 + s * 3.5, 14.0)]), pt("f8faff"))  # воротник
        c.drawPath(poly([(10 + s * 3.4, 13.4), (10 + s * 0.5, 20.4), (10 + s * 2.6, 20.4), (10 + s * 4.6, 16.4), (10 + s * 3.4, 16.0), (10 + s * 4.7, 14.6)]), pt("30385c" if s < 0 else "1c2240"))  # лацканы
    c.drawPath(poly([(9.3, 15.0), (10.7, 15.0), (10.4, 16.2), (11.1, 20.2), (8.9, 20.2), (9.6, 16.2)]), pt(sh=lin(9, 15, 11, 20, ["9c2444", "5c1430"])))
    # голова: волосы, уши, подбородок — лицо закроет наклейка
    for s in (-1, 1):
        c.drawPath(ell(10 + s * 4.0, 7.7, 0.62, 1.15), pt("c88c6c"))
    p = skia.Path()
    p.moveTo(6.1, 6.0), p.cubicTo(6.0, 9.4, 6.6, 11.4, 8.4, 12.7), p.cubicTo(9.4, 13.3, 10.6, 13.3, 11.6, 12.7), p.cubicTo(13.4, 11.4, 14.0, 9.4, 13.9, 6.0), p.close()
    c.drawPath(p, pt(sh=lin(6, 6, 14, 12, ["ecb48c", "d09470", "a86c58"], [0, 0.5, 1])))
    p = skia.Path()
    p.moveTo(5.8, 7.6), p.cubicTo(5.0, 3.4, 7.2, 1.5, 10.2, 1.5), p.cubicTo(13.4, 1.5, 15.0, 3.6, 14.2, 7.6), p.cubicTo(13.8, 5.6, 12.8, 4.9, 10.6, 5.0), p.cubicTo(8.4, 5.1, 6.6, 5.4, 5.8, 7.6), p.close()
    c.drawPath(p, pt(sh=lin(6, 2, 14, 7, ["5c4038", "34221f"])))
    for i in range(5):
        c.drawPath(kit.curve([(6.6 + 0.5 * i, 4.9 - 0.1 * i), (8.2 + 0.6 * i, 2.5), (11.5 + 0.5 * i, 2.5 + 0.2 * i)]), pt("8c6450", 0.45, 0.10))
    c.restore()
    c.save(), c.translate(10.0, 8.15), c.rotate(-5)  # наклейка
    c.drawRect(skia.Rect.MakeXYWH(-4.1, -3.0, 8.4, 6.6), pt("000820", 0.32, blur=0.35))
    c.drawRect(skia.Rect.MakeXYWH(-4.2, -3.2, 8.4, 6.6), pt(sh=lin(0, -3.2, 0, 3.4, ["ffe45c", "ffd02c"])))
    c.drawRect(skia.Rect.MakeXYWH(-4.2, -3.2, 8.4, 1.0), pt("e8b824", 0.55))
    lab(c, "ТЫ", 0, 0.45, 3.5, BLACK(), pt("1c2040"))
    c.restore()
    c.save(), c.clipRect(r), c.drawRect(r, pt(sh=lin(0, 0, 20, 20, [C("ffffff", 0.18), C("ffffff", 0.0), C("ffffff", 0.0)], [0, 0.30, 1]))), c.restore()
    lab(c, "кредитный отдел", 10, 21.75, 1.5, HAND(), pt("2c3c78"))


def karta(c):
    """Карта Москвы 52 × 40: кольца, река, лучи; обведён клуб."""
    c.drawRect(skia.Rect.MakeWH(52, 40), pt("f2ecdc"))
    c.save(), c.clipRect(skia.Rect.MakeXYWH(1, 1, 50, 38))
    c.drawRect(skia.Rect.MakeWH(52, 40), pt("e6e0d0"))
    q = rnd(5)
    for _ in range(520):
        a, r = q.uniform(0, 2 * pi), 1.5 + 25 * q.random() ** 0.7
        x, y = 26 + r * cos(a) * 1.15, 20 + r * sin(a)
        c.save(), c.translate(x, y), c.rotate(math.degrees(a) + q.uniform(-6, 6))
        c.drawRect(skia.Rect.MakeXYWH(-0.6, -0.4, q.uniform(0.5, 1.5), q.uniform(0.4, 1.0)), pt(("d4c8b8", "dcd0c4", "ccc0b8")[int(q.integers(0, 3))]))
        c.restore()
    for x, y, a, b in ((12, 9, 4.6, 3.0), (40, 8, 3.6, 3.4), (43, 30, 4.4, 2.8), (9, 31, 3.4, 4.0), (31, 33, 2.6, 1.8)):
        c.drawPath(ell(x, y, a, b), pt("b4d49c"))
    for i in range(12):
        a = 2 * pi * i / 12 + 0.12
        c.drawLine(26 + 2 * cos(a), 20 + 2 * sin(a), 26 + 34 * cos(a), 20 + 34 * sin(a), pt("ffffff", 1, 0.55)), c.drawLine(26 + 2 * cos(a), 20 + 2 * sin(a), 26 + 34 * cos(a), 20 + 34 * sin(a), pt("e8a85c", 1, 0.22))
    for r, w in ((3.4, 0.4), (7.0, 0.7), (12.5, 0.6), (19.5, 0.9)):
        c.drawPath(ell(26, 20, r * 1.12, r), pt("ffffff", 1, w + 0.35)), c.drawPath(ell(26, 20, r * 1.12, r), pt("f0b04c", 1, w))
    P = [(-2, 12), (6, 15), (11, 12), (15, 17), (14, 22), (19, 25), (22, 21), (26, 22.6), (30, 20.4), (32, 25), (30, 30), (36, 33), (42, 36), (54, 35)]
    c.drawPath(kit.curve(P), pt("ffffff", 1, 1.7)), c.drawPath(kit.curve(P), pt("7cb8e4", 1, 1.25))
    c.restore()
    lab(c, "МОСКВА", 26, 3.4, 1.9, BLACK(), pt("44508c"), gap=0.3)
    for a in (0, 0.10):
        c.drawPath(ell(35.4 + a, 15.2 - a, 3.4 + a, 2.5 - a), pt("d4203c", 0.9, 0.32))
    lab(c, "клуб?", 41.6, 12.2, 2.5, HAND(), pt("d4203c"))
    for x in (17.3, 34.6):
        c.drawRect(skia.Rect.MakeXYWH(x - 0.12, 0, 0.24, 40), pt("a89c8c", 0.35))
    c.drawRect(skia.Rect.MakeXYWH(0, 19.9, 52, 0.24), pt("a89c8c", 0.35))


def zvonki(c):
    """Листок в клетку 17 × 23: кому звонил."""
    c.drawRect(skia.Rect.MakeWH(17, 23), pt("fbfaf4"))
    for i in range(1, 34):
        c.drawLine(0.5 * i, 0, 0.5 * i, 23, pt("9cb8e0", 0.45, 0.035))
    for i in range(1, 46):
        c.drawLine(0, 0.5 * i, 17, 0.5 * i, pt("9cb8e0", 0.45, 0.035))
    c.drawLine(2.4, 0, 2.4, 23, pt("f08c9c", 0.8, 0.06))
    lab(c, "Звонки Мише", 9.4, 2.2, 1.6, HAND(), pt("2c3c9c"))
    for i, s in enumerate(("22:14", "22:31", "22:58", "23:40", "00:15", "01:07", "02:22")):
        y = 5.0 + 2.05 * i
        lab(c, s, 3.0, y, 1.15, HAND(), pt("2c3c9c"), 0), lab(c, "не берёт", 8.6, y, 1.15, HAND(), pt("2c3c9c" if i < 5 else "d4203c"), 0)
    c.drawPath(kit.curve([(2.8, 19.6), (9, 19.2), (15.8, 19.7)]), pt("d4203c", 0.9, 0.22))
    lab(c, "7 раз!", 11.6, 21.2, 1.8, HAND(), pt("d4203c"))


def zapiska(s, s2=None, col=("ffe45c", "ffd02c"), sz=2.2):
    """Квадратик 9 × 9."""

    def f(c):
        c.drawRect(skia.Rect.MakeWH(9, 9), pt(sh=lin(0, 0, 0, 9, list(col))))
        c.drawRect(skia.Rect.MakeWH(9, 1.5), pt("000000", 0.06))
        lab(c, s, 4.5, 3.7 if s2 else 4.9, sz, HAND(), pt("20284c"))
        if s2:
            lab(c, s2, 4.5, 6.6, sz, HAND(), pt("20284c"))

    return f


def zaodno(c):
    """Бумажка 22 × 9 с одним словом."""
    c.drawRect(skia.Rect.MakeWH(22, 9), pt(sh=lin(0, 0, 0, 9, ["fffdf6", "f0eae2"])))
    p = skia.Path()
    q = rnd(3)
    p.moveTo(0, 9), [p.lineTo(22 * i / 30, 8.7 - 0.45 * q.random()) for i in range(31)], p.lineTo(22, 9.2), p.lineTo(0, 9.2)
    c.drawPath(p, pt("c8bcc0"))
    lab(c, "ЗАОДНО", 11, 3.9, 3.15, BLACK(), pt("d4203c"))
    c.drawPath(kit.curve([(1.8, 7.4), (8, 7.0), (15, 7.5), (20.4, 6.9)]), pt("d4203c", 0.95, 0.42))


def vizitka(c):
    """Карточка 9 × 5,4."""
    c.drawRect(skia.Rect.MakeWH(9, 5.4), pt(sh=lin(0, 0, 9, 5, ["2c1448", "140a28"])))
    lab(c, "МИША ВУДУ", 4.5, 2.1, 0.80, BLACK(), pt("ffd06c")), lab(c, "ночные клубы", 4.5, 3.7, 0.60, BOLD(), pt("ff8cd0"))


def foto_klub(c):
    """Снимок 15 × 12: дверь клуба ночью."""
    r = polya(c, 15, 12, 0.7, 0.7)
    c.save(), c.clipRect(r)
    c.drawRect(r, pt(sh=lin(0, 0, 0, 12, ["241844", "3c2458", "1c1430"], [0, 0.6, 1])))
    for j in range(8):
        for i in range(-1, 9):
            c.drawRect(skia.Rect.MakeXYWH(1.9 * i + 0.95 * (j % 2), 1.4 * j, 1.8, 1.28), pt("4c3468", 0.55))
    c.drawRect(skia.Rect.MakeXYWH(5.2, 4.8, 4.6, 7), pt("0c0818")), c.drawRect(skia.Rect.MakeXYWH(5.6, 5.2, 3.8, 7), pt("5c2434"))
    for bl in (0.5, 0.15, 0):
        lab(c, "КЛУБ", 7.5, 3.0, 1.9, BLACK(), pt("ff5cb4" if bl else "ffe4f4", 0.8, blur=bl) if bl else pt("ffe4f4"))
    c.drawPath(ell(7.5, 11.6, 5, 0.9), pt("ff5cb4", 0.30, blur=0.4))
    c.restore()


# ------------------------------------------------------------ вещи
def list_(g, tx, nm, w, h, m, x, z, rot, y=0.004, zag=0.010, seed=1, vis=None):
    """Лист на доске: середина (x, z), поворот в градусах, край отходит от пробки. vis — приколот за верх."""
    q = rnd(seed)
    n, k = 13, 15
    u, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, k))
    a, b, c_, d = q.uniform(0.3, 1.0, 4)
    otg = zag * (a * np.clip(u, 0, 1) ** 2 * np.clip(-v, 0, 1) ** 1.5 + b * np.clip(-u, 0, 1) ** 2 * np.clip(-v, 0, 1) ** 1.5 + 0.55 * c_ * np.clip(u, 0, 1) ** 3 * np.clip(v, 0, 1) ** 2 + 0.55 * d * np.clip(-u, 0, 1) ** 3 * np.clip(v, 0, 1) ** 2 + 0.25 * np.clip(-v, 0, 1))
    P = np.stack([u * w / 2, -(y + otg), v * h / 2], -1)
    dy = np.gradient(P[..., 1])
    N = np.stack([dy[1] / (w / (n - 1)), -np.ones_like(u), dy[0] / (h / (k - 1))], -1)
    N[..., 0] *= 1.0
    N /= np.linalg.norm(N, axis=-1, keepdims=True)
    r = R_("y", -rot)[:3, :3]
    P, N = P @ r.T + np.array([x, 0, z]), N @ r.T
    X_, Y_, W_, H_ = rect(tx, nm)
    uv = np.stack([X_ + (u + 1) / 2 * (W_ - 1) + 0.5, Y_ + (1 - v) / 2 * (H_ - 1) + 0.5], -1)
    setka(g, P, N, m, uv)


def bulavka(g, x, z, col="к", y=0.004, nakl=(8, -12), vyl=0.0):
    """Канцелярская кнопка-гвоздик. vyl — на сколько торчит дальше обычного."""
    M = T_(x, -y - vyl, z) @ R_("z", nakl[0]) @ R_("x", 90 + nakl[1])
    g.lathe([(0, -0.012), (0.0007, -0.010), (0.0007, 0.010)], IGLA, M, 8)
    g.lathe([(0, 0.007), (0.0062, 0.007), (0.0068, 0.0085), (0.0058, 0.0105), (0.0036, 0.013), (0.0032, 0.019), (0.0050, 0.0225), (0.0060, 0.0245), (0.0052, 0.0268), (0, 0.0276)], GOLOV[col], M, 26)
    return M


def nit(g, P, r=0.0016):
    """Красная нить: две свитые пряди."""
    P = np.asarray(P, "f8")
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    if d[-1] < 1e-3:
        return
    n = max(6, int(d[-1] / 0.0035))
    s = np.linspace(0, d[-1], n)
    Q = np.stack([np.interp(s, d, P[:, i]) for i in range(3)], 1)
    T = np.gradient(Q, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
    A = np.cross(T, [0, 1.0, 0])
    A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-9
    B = np.cross(T, A)
    for f in (0, pi):
        a = s / 0.0075 * 2 * pi * 0.5 + f
        g.tube(Q + (A * np.cos(a)[:, None] + B * np.sin(a)[:, None]) * r * 0.62, r * 0.86, NITK, 7)


def petlya(g, x, z, y=0.021, vit=2):
    """Несколько витков вокруг булавки и хвостик."""
    a = np.linspace(0, 2 * pi * vit, max(8, int(26 * vit)))
    nit(g, np.stack([x + 0.0052 * np.cos(a), -y - 0.0016 * a / (2 * pi) + 0.001, z + 0.0052 * np.sin(a)], 1), 0.0015)


# места: (что, краска, x, z, поворот, отступ, ширина, высота)
MISHA, TY = (-0.185, 1.640), (0.190, 1.605)
PM, PT = (-0.187, 1.742), (0.186, 1.708)  # булавки на снимках


def init():
    if "pl" in _K:
        return _K
    D = _K
    tx = Tex(4096, 5120)
    tx.add("пробка", BW * 100, BH * 100, probka, 11)
    tx.add("миша", 20, 24, foto_misha, 44), tx.add("ты", 20, 24, foto_ty, 44)
    tx.add("карта", 52, 40, karta, 20), tx.add("звонки", 17, 23, zvonki, 34), tx.add("заём", 21, 29.7, O.zayom, 32)
    tx.add("з1", 9, 9, zapiska("где", "деньги?", sz=1.85), 44), tx.add("з2", 9, 9, zapiska("кто ещё", "в доле?", ("9ce4a8", "74cc88"), 2.0), 44), tx.add("з3", 9, 9, zapiska("300 000 $", None, ("ffb0c4", "ff8cac"), 1.9), 44)
    tx.add("заодно", 22, 9.4, zaodno, 40), tx.add("визитка", 9, 5.4, vizitka, 50), tx.add("клуб", 15, 12, foto_klub, 40)
    tx.add("обои", 10, 10, O.oboi, 40)
    g = Geo()
    X_, Y_, W_, H_ = rect(tx, "пробка")
    f = lambda a, b: (X_ + a * W_, Y_ + (1 - b) * H_)
    n = 8
    for i in range(n):
        for j in range(n):
            a, b, c_, d = i / n, (i + 1) / n, j / n, (j + 1) / n
            q = lambda u, v: ((u - 0.5) * BW, 0.0, Z0 + (v - 0.5) * BH)
            g.face([q(a, c_), q(b, c_), q(b, d), q(a, d)], PROB, [f(a, c_), f(b, c_), f(b, d), f(a, d)])
    for s in (-1, 1):
        rbox(g, (s * (BW / 2 + 0.024), -0.010, Z0), (0.060, 0.050, BH + 0.11), 0.010, RAMA, n=4)
        rbox(g, (0, -0.010, Z0 + s * (BH / 2 + 0.024)), (BW + 0.02, 0.050, 0.060), 0.010, RAMA, n=4)
    a, b, w_, h_ = rect(tx, "обои")
    for i in range(-3, 3):
        for j in range(0, 4):
            g.face([(i, 0.03, j), (i + 1, 0.03, j), (i + 1, 0.03, j + 1), (i, 0.03, j + 1)], OBO, [(a, b + h_), (a + w_, b + h_), (a + w_, b), (a, b)])
    D["доска"] = g.done()
    g = Geo()
    L = [("карта", BUM, 0.52, 0.40, 0.06, 2.030, 2.0, 0.003, 0.018), ("заём", BUM, 0.21, 0.297, -0.265, 1.285, -4.0, 0.003, 0.014), ("звонки", BUM, 0.17, 0.23, 0.215, 1.270, 5.0, 0.003, 0.016),
         ("клуб", FOTO, 0.15, 0.12, -0.330, 1.945, -7.0, 0.006, 0.010), ("визитка", FOTO, 0.09, 0.054, -0.035, 1.395, 8.0, 0.004, 0.003), ("з1", BUM, 0.09, 0.09, 0.020, 1.255, -6.0, 0.005, 0.014),
         ("з2", BUM, 0.09, 0.09, 0.375, 1.455, 7.0, 0.005, 0.014), ("з3", BUM, 0.09, 0.09, -0.405, 1.500, -9.0, 0.005, 0.014), ("", 0, 0, 0, 0, 0, 0, 0, 0)][:-1]
    for i, (nm, m, w, h, x, z, r, y, zg) in enumerate(L):
        list_(g, tx, nm, w, h, m, x, z, r, y, zg, seed=i + 3)
    for x, z, k in ((-0.16, 2.205, "с"), (0.29, 2.215, "с"), (-0.27, 1.418, "ж"), (0.213, 1.372, "б"), (-0.336, 1.995, "б"), (-0.036, 1.414, "ж"), (-0.405, 1.532, "к"), (0.377, 1.488, "к"), (0.020, 1.288, "б"), (0.146, 2.082, "к"), PT + ("к",), PM + ("к",)):
        bulavka(g, x, z, k, y=0.008)
    D["листы"] = g.done()
    for nm in ("миша", "ты"):  # снимки качаются на своих кнопках
        g = Geo()
        list_(g, tx, nm, 0.20, 0.24, FOTO, 0, -0.102, 0, 0.007, 0.012, seed=14 if nm == "ты" else 15)
        D[nm] = g.done()
    g = Geo()  # нити, которые он уже натянул
    y = 0.022
    for (a, b, s) in (((-0.187, 1.742), (0.146, 2.082), 0.010), ((-0.187, 1.742), (-0.336, 1.995), 0.006), ((-0.187, 1.742), (-0.405, 1.532), 0.006), ((-0.405, 1.532), (-0.27, 1.418), 0.004), ((0.146, 2.082), (0.377, 1.488), 0.006)):
        k = np.linspace(0, 1, 30)
        nit(g, np.stack([mix(a[0], b[0], k), -y - 0.002 * np.sin(k * pi), mix(a[1], b[1], k) - s * 4 * k * (1 - k)], 1))
    for p in ((0.146, 2.082), (-0.336, 1.995), (-0.27, 1.418), (-0.405, 1.532), (0.377, 1.488)):
        petlya(g, *p)
    D["нити"] = g.done()
    g = Geo()
    list_(g, tx, "заодно", 0.22, 0.094, BUM, 0, 0, 0, 0.0, 0.008, seed=21)
    D["заодно"] = g.done()
    im, skp = gorod7.moskva(2.0, False)
    p = Place(tx.done(), np.full((64, 64, 3), 46, "u1"), (-16.0, 16.0, 2.0), im, np.array(skp, "f8"), L=(-0.52, -0.62, 0.59), fog=(46, 40, 60, 30.0, 90.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-10.0, 10.0, 256 / 20.0, 1.0), wet=0.0, hgt=3.0, dark=0.4)
    p.tn = np.array([0.72, 0.62, 0.63, 1.0, 0.5])
    p.EV = S11.okruzhenie()
    D["pl"] = p
    return D
