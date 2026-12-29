"""Кабинет Вадима в табачной компании «Три листа» (придумана): зелёные стены, эмблема, банки с листом, открытый стол, под ним видны ноги.
Единица — метр. Пол z = 0, верх стола z = DT, Вадим за столом лицом к нам (−y)."""
from forma import *
import stol11 as S11, gorod7, keys11 as KS, nogi11 as NG, bumagi11 as BM, t01
import pero
from kostyum10 import TKAN

DT, YS = 0.76, 2.10
OBOI = mat2("ffffff", "9cb4b4", "38465c", "141c34", "ffffff", "7c90a0", hard=0, tex=1, hiw=0.15, line=0)
OREH = mat2("ffffff", "b89c94", "4c3444", "1c1020", "ffd8b8", "8c6860", hard=0, tex=1, hiw=0.7, line=0.4, ref=0.08)
OREG = mat2("a86c4c", "6c3c30", "2a141c", "12080e", "ffd0a8", "7c483c", hard=0, hiw=0.8, line=0.4, ref=0.10)
LATUN = mat2("ffdf98", "cf9640", "643a20", "28140e", "fff8dc", "c08a4c", hard=0, hiw=1.0, line=0.35, ref=0.26)
LISTZ = mat2("ffd884", "cc8c34", "6c3c20", "2c160e", "fff6d0", "c0843c", hard=0, hiw=0.9, line=0.35, ref=0.16)
LISTS = [mat2(a, b, c, "24140f", "ffe0a8", b, hard=0, hiw=0.3, line=0.35) for a, b, c in (("d89c54", "9c6430", "4c2c24"), ("c07c44", "84502c", "3e2422"), ("a8a050", "6c7034", "303a28"))]
BANKA = [mat2(a, b, c, "1c0e10", "fff4dc", b, hard=0, hiw=1.0, line=0.35, ref=0.24) for a, b, c in (("d8924c", "8c4c28", "3c1c1c"), ("c87c40", "7c4024", "341818"), ("c0a050", "786028", "322a1c"))]
KARTON = mat2("e8c898", "b08c60", "503c44", "20161e", "fff0d0", "8c7060", hard=0, hiw=0.2, line=0.4)
BUMT = mat2("fffaf0", "e4dcdc", "7c749c", "383054", "ffffff", "b0a8c4", hard=0, tex=1, hiw=0.1, line=0.35)
PLAST = mat2("ffffff", "d8dcec", "6c74a0", "20244c", "ffffff", "98a0cc", hard=0, tex=1, hiw=0.7, line=0.4, ref=0.05)
POL_ = mat2("ffffff", "a89490", "40304a", "161024", "ffd8b8", "7c6468", hard=0, tex=1, hiw=0.5, line=0.25, ref=0.10)
KOVR = mat2("ffffff", "b4a8b0", "4c4460", "1a1630", "ffffff", "8c809c", hard=0, tex=1, hiw=0, line=0)
RAMAT = mat2("7c5040", "4c2c2c", "1e1018", "0c060a", "ffc8a0", "5c3834", hard=0, hiw=0.7, line=0.4)
CHERN = mat2("3c3c50", "20202e", "0a0a12", "040408", "c0c8e8", "3c4060", hard=0, hiw=0.8, line=0.35, ref=0.08)
KOJA = mat2("2c6c58", "1c4840", "0c2024", "040c10", "9cd8c0", "24584c", hard=0, hiw=0.45, line=0.35)
SVETL, LAMPS = lum("ffe0a0", 1.0), lum("fff0c8", 1.0)
q_ = TKAN["vadim"]
BRUK = mat2(q_["mid"], q_["shade"], q_["deep"], "04060e", q_["edge"], q_["mid"], hard=0, hiw=0.12, line=0.30)
LENT = mat2("3c8c6c", "205c48", "0c2824", "04120f", "b0f0d0", "2c7058", hard=0, hiw=0.3, line=0.4)
_K = {}


# ------------------------------------------------------------ рисунки
def listok(c, x, y, l, a, col, al=1.0, w=None):
    """Табачный лист плашмя: контур, жилка, прожилки."""
    w = w or l * 0.40
    c.save()
    c.translate(x, y), c.rotate(a)
    p = skia.Path()
    p.moveTo(0, 0), p.cubicTo(w * 0.62, -l * 0.18, w * 0.62, -l * 0.60, 0, -l), p.cubicTo(-w * 0.62, -l * 0.60, -w * 0.62, -l * 0.18, 0, 0)
    c.drawPath(p, pt(col, al))
    c.drawLine(0, l * 0.12, 0, -l * 0.94, pt("0c2420", al * 0.6, l * 0.018))
    for i in range(5):
        u = 0.16 + 0.15 * i
        for s in (-1, 1):
            c.drawLine(0, -l * u, s * w * 0.36 * sin(pi * min(1, u + 0.16)), -l * (u + 0.13), pt("0c2420", al * 0.45, l * 0.010))
    c.restore()


def oboi(c):
    """Обои 10 × 10: полоса тон в тон, по светлой — мелкий золотой лист."""
    c.drawRect(skia.Rect.MakeWH(10, 10), pt("28604f"))
    for i in range(5):
        c.drawRect(skia.Rect.MakeXYWH(2 * i, 0, 1, 10), pt("31705f"))
        for x in (2 * i, 2 * i + 1):
            c.drawLine(x, 0, x, 10, pt("c89a4c", 0.42, 0.035))
        for j in range(4):
            listok(c, 2 * i + 0.5, 1.55 + 2.5 * j + (1.25 if i % 2 else 0) - (10 if 1.55 + 2.5 * j + (1.25 if i % 2 else 0) > 10.4 else 0), 0.72, 0, "c8a050", 0.55)


def emblema(c):
    """Круглая эмблема 20 × 20 — подложка под рельеф."""
    c.drawPath(ell(10, 10, 10, 10), pt("123c34"))
    c.drawPath(ell(10, 10, 9.3, 9.3), pt("e8b85c", 1, 0.28))


def banki(j):
    def f(c):
        c.drawRect(skia.Rect.MakeWH(10, 7), pt("fff2dc")), c.drawRect(skia.Rect.MakeXYWH(0.35, 0.35, 9.3, 6.3), pt("8c5a2c", 1, 0.25))
        for a in (-32, 0, 32):
            listok(c, 5, 3.6, 2.5, a, ("9c6430", "6c7034", "b87838")[j])
        lab(c, f"СОРТ № {j + 1}", 5, 5.3, 1.25, BLACK(), pt("5c3420"))

    return f


def shapka(c, w, y=1.2):
    for a in (-34, 0, 34):
        listok(c, 2.1, y + 0.9, 1.7, a, "2c7c60")
    lab(c, "ТАБАЧНАЯ КОМПАНИЯ", w / 2 + 0.8, y - 0.12, 0.42, BOLD(), pt("4c5a5c"), gap=0.06)
    lab(c, "«ТРИ ЛИСТА»", w / 2 + 0.8, y + 0.62, 0.78, BLACK(), pt("1f5c48"))


def zayom(c, vyd=True):
    """Договор займа, 21 × 29,7."""
    BM.blank(c)
    shapka(c, 21, 2.0)
    c.drawLine(1.8, 3.6, 19.2, 3.6, pt("2c7c60", 1, 0.08))
    lab(c, "ДОГОВОР ЗАЙМА", 10.5, 5.2, 1.25, BLACK(), pt("232038"))
    lab(c, "Заёмщик: Вадим, отдел продаж", 10.5, 6.9, 0.62, BOLD(), pt("4c4868"))
    c.drawPath(rr(1.8, 8.0, 17.4, 4.6, 0.3), pt("fff0c0")), c.drawPath(rr(1.8, 8.0, 17.4, 4.6, 0.3), pt("d09a30", 1, 0.12))
    lab(c, "СУММА", 10.5, 9.0, 0.66, BOLD(), pt("7c5c20")), lab(c, "300 000 $", 10.5, 11.0, 2.0, BLACK(), pt("b8282c"))
    BM.lines(c, 1.9, 14.0, 17.2, 4, seed=3)
    c.drawRect(skia.Rect.MakeXYWH(1.7, 17.1, 17.6, 1.7), pt("ffe45c", 0.85))
    z = "Не вернёт в срок — увольнение"
    lab(c, z, 10.5, 17.95, 0.92 * min(1, 16.6 / lwid(z, 0.92, BLACK())), BLACK(), pt("8c1c24"))
    BM.lines(c, 1.9, 20.2, 17.2, 5, seed=5)
    BM.sign(c, 3.0, 26.2, 1.0, seed=2)
    c.drawLine(2.4, 26.8, 8.6, 26.8, pt("4c4868", 1, 0.05)), lab(c, "Вадим", 5.4, 27.5, 0.5, BOLD(), pt("6c6888"))
    BM.seal(c, 15.6, 25.4, 2.0, "2c7c60", "ТАБАЧНАЯ КОМПАНИЯ «ТРИ ЛИСТА» · КАССА · ")
    if not vyd:  # печати ещё нет
        return
    c.save()
    c.translate(5.6, 22.6), c.rotate(-8)
    c.drawPath(rr(-3.4, -0.95, 6.8, 1.9, 0.25), pt("1c8c5c", 1, 0.16)), lab(c, "ВЫДАНО", 0, 0, 1.15, BLACK(), pt("1c8c5c"))
    c.restore()


PX_, PY_, PW_ = 10.05, 7.36, 8.7  # оттиск на пропуске: середина и ширина, см


def propusk(on):
    """Пропуск сотрудника 15 × 10,5."""
    def f(c):
        c.drawPath(rr(0, 0, 15, 10.5, 0.8), pt(sh=lin(0, 0, 0, 10.5, ["ffffff", "e6ecea"])))
        c.save(), c.clipPath(rr(0, 0, 15, 10.5, 0.8), skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeWH(15, 2.5), pt("1f6450"))
        for a in (-34, 0, 34):
            listok(c, 1.7, 1.85, 1.4, a, "ffd878")
        lab(c, "«ТРИ ЛИСТА»", 8.6, 0.92, 0.95, BLACK(), pt("ffffff")), lab(c, "ТАБАЧНАЯ КОМПАНИЯ", 8.6, 1.92, 0.48, BOLD(), pt("bfe8d4"), gap=0.08)
        c.restore()
        c.save()
        c.clipPath(rr(0.7, 3.1, 4.6, 5.6, 0.3), skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeXYWH(0.7, 3.1, 4.6, 5.6), pt(sh=lin(0, 3, 0, 9, ["c4dcd8", "8cb4b0"])))
        c.translate(3.0, 7.15), c.scale(0.132, 0.132)
        pero.play(c, pero.ask("vadim", 12, dict(tag=0, ty=62, mouth="line")))
        c.restore()
        c.drawPath(rr(0.7, 3.1, 4.6, 5.6, 0.3), pt("1f6450", 1, 0.10))
        lab(c, "ВАДИМ", 10.0, 3.95, 1.42, BLACK(), pt("18302c")), lab(c, "отдел продаж", 10.0, 5.28, 0.66, BOLD(), pt("4c6c64"))
        q = rnd(3)
        x = 6.4
        while x < 13.8:  # штрихкод
            w = q.choice([0.06, 0.10, 0.16])
            c.drawRect(skia.Rect.MakeXYWH(x, 9.20, w, 0.80), pt("18302c"))
            x += w + q.uniform(0.06, 0.14)
        lab(c, "№ 0417", 3.0, 9.55, 0.70, BOLD(), pt("4c6c64"))
        if on:
            k = PW_ / t01.SW
            c.save()
            c.translate(PX_, PY_), c.rotate(-5), c.scale(k, k), c.translate(-t01.SW / 2, -t01.SH / 2)
            t01.fired(c)
            c.restore()

    return f


def kovyor(c):
    """Ковёр 26 × 18: тёмно-красное поле, золотая кайма из листьев."""
    c.drawRect(skia.Rect.MakeWH(26, 18), pt("6c2434"))
    for e, w, col in ((0.5, 0.5, "d8a050"), (1.3, 0.12, "f0d090"), (3.3, 0.12, "f0d090"), (3.7, 0.3, "2c6454")):
        c.drawRect(skia.Rect.MakeXYWH(e, e, 26 - 2 * e, 18 - 2 * e), pt(col, 1, w))
    for i in range(15):
        for y, a in ((2.95, 0), (15.05, 180)):
            listok(c, 2.3 + 1.53 * i, y, 1.4, a, "e0a850")
    for j in range(8):
        for x, a in ((2.95, -90), (23.05, 90)):
            listok(c, x, 3.7 + 1.5 * j, 1.4, a, "e0a850")
    for r, n, col in ((3.6, 16, "c87c40"), (2.2, 10, "e8bc70")):
        for i in range(n):
            a = 360 * i / n
            listok(c, 13 + r * 0.45 * sin(rad_(a)), 9 - r * 0.45 * cos(rad_(a)), r * 0.55, a, col)
    q = rnd(4)
    for _ in range(5000):
        x, y = q.uniform(0, 26), q.uniform(0, 18)
        c.drawLine(x, y, x + 0.10, y + 0.02, pt("000000" if q.random() < 0.6 else "ffffff", 0.10, 0.05))


def parket(c):
    """Паркет ёлочкой 12 × 12."""
    q = rnd(9)
    c.drawRect(skia.Rect.MakeWH(12, 12), pt("8c5c48"))
    for i in range(-14, 26):
        for j in range(-2, 26):
            for s in (0, 1):
                c.save()
                c.translate(i * 1.0 + j * 1.0 - 6 + 0, j * 1.0 - i * 1.0 + 4)
                c.rotate(45 if s else -45)
                r = skia.Rect.MakeXYWH(0, 0, 2.828 if s else 0.707, 0.707 if s else 2.828)
                c.drawRect(r, pt(("9c6850", "8c5c48", "a87258", "7c5040")[int(q.integers(0, 4))])), c.drawRect(r, pt("3c2028", 0.8, 0.05))
                c.restore()


# ------------------------------------------------------------ вещи
def list3(g, M, l, m, w=None, izgib=0.10, volna=0.02, jil=None):
    """Лист в объёме: черешок в нуле, растёт вверх (z), лицом в −y; жилки трубочками."""
    w = (w or l * 0.42) / 2
    sh = lambda u: np.sin(pi * np.clip(u, 0, 1) ** 0.82) ** 0.80 * (1 - 0.15 * u)

    def f(u, v):
        s = 2 * v - 1
        x = w * sh(u) * s
        y = -izgib * l * np.sin(pi * u * 0.9) * 0.5 + 0.06 * l * np.abs(s) ** 1.6 * sh(u) + volna * l * np.sin(9 * u + 4 * s) * np.abs(s)
        return x, y, l * u

    grid(g, f, 22, 10, m, None, M)
    grid(g, lambda u, v: (f(u, v)[0], f(u, v)[1] + 0.0012, f(u, v)[2]), 22, 10, m, None, M, flip=True)
    j = jil or m
    P = [tuple(float(a) for a in f(np.array(u), np.array(0.5))) for u in np.linspace(0, 0.97, 9)]
    g.tube([(0, 0, -0.10 * l)] + [(x, y - 0.002, z) for x, y, z in P], 0.012 * l, j, 8, M)
    for i in range(5):
        for s in (-1, 1):
            Q = [tuple(float(a) for a in f(np.array(0.14 + 0.15 * i + 0.13 * k), np.array(0.5 + s * 0.40 * k))) for k in (0, 0.5, 1)]
            g.tube([(x, y - 0.0015, z) for x, y, z in Q], 0.005 * l, j, 6, M)


def komnata(tx):
    g = Geo()
    xo, yo, wo, ho = rect(tx, "обои")

    def stena(x0, x1, z0, z1):
        """Кусок стены с обоями: рисунок 1 × 1 м повторяется."""
        for i in range(int(math.floor(x0)), int(math.ceil(x1))):
            for j in range(int(math.floor(z0)), int(math.ceil(z1))):
                a, b, c_, d = max(x0, i), min(x1, i + 1), max(z0, j), min(z1, j + 1)
                if b - a < 1e-4 or d - c_ < 1e-4:
                    continue
                U = lambda x, z: (xo + 0.5 + (x - i) * (wo - 1), yo + 0.5 + (j + 1 - z) * (ho - 1))
                g.face([(a, YS, c_), (b, YS, c_), (b, YS, d), (a, YS, d)], OBOI, [U(a, c_), U(b, c_), U(b, d), U(a, d)])

    wx0, wx1, wz0, wz1 = OKNO
    stena(-2.6, wx0, 1.0, 3.6), stena(wx1, 2.6, 1.0, 3.6), stena(wx0, wx1, wz1, 3.6)
    i0 = len(g.V)
    P = lambda c, d, M=None, r=0.008: rbox(g, c, d, r, OREH, M, n=2)
    P((0, YS - 0.015, 0.50), (5.2, 0.05, 1.0))  # деревянный низ
    for i in range(-5, 6):
        P((i * 0.47, YS - 0.045, 0.52), (0.38, 0.02, 0.70), None, 0.006)
    P((0, YS - 0.05, 1.005), (5.2, 0.09, 0.045)), P((0, YS - 0.045, 0.06), (5.2, 0.05, 0.12)), P((0, YS - 0.05, 3.40), (5.2, 0.12, 0.10))
    for x in (0.76, 1.72):  # полки справа
        P((x, YS - 0.19, 1.45), (0.05, 0.36, 2.9))
    for j in range(6):
        P((1.24, YS - 0.19, 0.30 + 0.47 * j), (0.96, 0.34, 0.035))
        g.box((1.24, YS - 0.345, 0.275 + 0.47 * j), (0.88, 0.012, 0.010), SVETL)
    a, b, w_, h_ = rect(tx, "дерево")
    for i in range(i0, len(g.V)):
        if g.U[i][0, 0] < 0:
            V = g.V[i]
            g.U[i] = np.stack([a + np.clip((V[:, 0] * 0.19 + 0.5) % 1.0, 0.02, 0.98) * w_, b + np.clip(((V[:, 2] + V[:, 1] * 0.5) * 0.24) % 1.0, 0.02, 0.98) * h_], 1)
    xm, zf = (wx0 + wx1) / 2, 2.12
    B_ = lambda c, d, r=0.007: rbox(g, c, d, r, RAMB, None, n=2)
    for x, u in ((wx0, 1), (wx1, -1)):  # откосы: видно толщину стены
        F = [(x, YS, wz0), (x, YS + 0.20, wz0), (x, YS + 0.20, wz1), (x, YS, wz1)]
        g.face(F if u < 0 else F[::-1], RAMB)
    g.face([(wx0, YS + 0.20, wz1), (wx1, YS + 0.20, wz1), (wx1, YS, wz1), (wx0, YS, wz1)], RAMB)
    for x in (wx0 - 0.045, wx1 + 0.045):  # наличники
        B_((x, YS - 0.018, (wz0 + wz1) / 2 + 0.03), (0.092, 0.044, wz1 - wz0 + 0.12))
    B_((xm, YS - 0.024, wz1 + 0.060), (wx1 - wx0 + 0.24, 0.060, 0.110)), B_((xm, YS - 0.034, wz1 + 0.122), (wx1 - wx0 + 0.30, 0.090, 0.028))
    for x in (wx0 + 0.026, xm - 0.024, xm + 0.024, wx1 - 0.026):  # створки
        B_((x, YS + 0.10, (wz0 + wz1) / 2), (0.050, 0.050, wz1 - wz0))
    for z in (wz0 + 0.034, zf, wz1 - 0.026):
        B_((xm, YS + 0.10, z), (wx1 - wx0, 0.050, 0.062))
    g.tube([(xm + 0.024, YS + 0.070, 1.54), (xm + 0.024, YS + 0.040, 1.54), (xm + 0.024, YS + 0.038, 1.43)], 0.0085, LATUN, 12)  # ручка
    B_((xm, YS - 0.035, wz0 - 0.004), (wx1 - wx0 + 0.32, 0.40, 0.046), 0.014)  # подоконник
    B_((xm, YS - 0.046, wz0 - 0.062), (wx1 - wx0 + 0.20, 0.030, 0.075))
    M = T_(wx1 - 0.14, YS - 0.095, wz0 + 0.019)  # цветок в горшке
    g.lathe([(0, 0), (0.046, 0), (0.060, 0.085), (0.066, 0.088), (0.066, 0.106), (0.058, 0.106), (0.054, 0.094), (0, 0.094)], GORSH, M, 30)
    qf = rnd(31)
    for i in range(17):
        list3(g, M @ T_(0, 0, 0.092) @ R_("z", 360 * i / 17 + qf.uniform(-9, 9)) @ R_("x", -qf.uniform(14, 62)), qf.uniform(0.15, 0.25), LENT, None, 0.10, 0.02)
    q = rnd(12)
    for j in range(5):  # банки, коробки, папки
        z = 0.318 + 0.47 * j
        x = 0.86
        while x < 1.60:
            k = int(q.integers(0, 3))
            if q.random() < 0.62:
                r, h = q.uniform(0.060, 0.074), q.uniform(0.20, 0.27)
                M = T_(x + r, YS - 0.22, z)
                g.lathe([(0, 0), (r * 0.92, 0), (r, 0.012), (r, h * 0.80), (r * 0.80, h * 0.90), (r * 0.80, h * 0.94)], BANKA[k], M, 32)
                g.lathe([(r * 0.86, h * 0.93), (r * 0.88, h * 1.0), (r * 0.3, h * 1.04), (r * 0.16, h * 1.08), (r * 0.22, h * 1.13), (0, h * 1.17)], LATUN, M, 32)
                U, w2, m2 = rect(tx, f"банка{k}"), 0.80, 12
                for i in range(m2):
                    f = lambda e, zz: tuple((M @ np.array([(r + 0.0010) * sin(e), -(r + 0.0010) * cos(e), zz, 1]))[:3])
                    e0, e1 = -w2 + 2 * w2 * i / m2, -w2 + 2 * w2 * (i + 1) / m2
                    g.face([f(e0, h * 0.24), f(e1, h * 0.24), f(e1, h * 0.66), f(e0, h * 0.66)], BUMT, [(U[0] + U[2] * i / m2, U[1] + U[3]), (U[0] + U[2] * (i + 1) / m2, U[1] + U[3]), (U[0] + U[2] * (i + 1) / m2, U[1]), (U[0] + U[2] * i / m2, U[1])])
                x += 2 * r + q.uniform(0.015, 0.04)
            else:
                w1, h = q.uniform(0.13, 0.19), q.uniform(0.12, 0.20)
                rbox(g, (x + w1 / 2, YS - 0.20, z + h / 2), (w1, 0.22, h), 0.005, KARTON, n=2)
                g.box((x + w1 / 2, YS - 0.311, z + h / 2), (w1 * 0.24, 0.002, h), LATUN)
                x += w1 + q.uniform(0.02, 0.04)
    # эмблема над головой и буквы
    C_ = T_(XV, YS - 0.03, 2.86)
    g.lathe([(0.265, -0.02), (0.265, 0.025), (0.245, 0.040), (0.225, 0.028), (0, 0.028)], OREG, C_ @ R_("x", 90), 72, 50)
    g.lathe([(0.262, 0.024), (0.250, 0.046), (0.236, 0.030)], LATUN, C_ @ R_("x", 90), 72)
    for a in (-42, 42, 0):
        list3(g, C_ @ T_(0, -0.045 - (0.012 if a == 0 else 0), -0.135) @ R_("y", a), 0.31, LISTZ, 0.135, 0.06, 0.01, LATUN)
    # сушатся листья под потолком
    g.tube([(-2.4, 1.55, 3.30), (0, 1.55, 3.24), (2.4, 1.55, 3.30)], 0.006, RAMAT, 8)
    for i in range(30):
        x = -2.25 + 0.155 * i
        if abs(x - XV) < 0.42:
            continue
        for k in range(2):
            list3(g, T_(x + q.uniform(-0.03, 0.03), 1.55 + 0.02 * k, 3.27) @ R_("y", 180 + q.uniform(-9, 9)) @ R_("z", q.uniform(-50, 50)), q.uniform(0.26, 0.40), LISTS[int(q.integers(0, 3))], None, 0.12, 0.03)
    # пол и ковёр
    a, b, w_, h_ = rect(tx, "паркет")
    for i in range(-2, 2):
        for j in range(-3, 2):
            g.face([(1.4 * i, 1.4 * j, 0.004), (1.4 * i + 1.4, 1.4 * j, 0.004), (1.4 * i + 1.4, 1.4 * j + 1.4, 0.004), (1.4 * i, 1.4 * j + 1.4, 0.004)], POL_, [(a, b + h_), (a + w_, b + h_), (a + w_, b), (a, b)])
    a, b, w_, h_ = rect(tx, "ковёр")
    g.face([(-1.30, -0.85, 0.012), (1.30, -0.85, 0.012), (1.30, 0.95, 0.012), (-1.30, 0.95, 0.012)], KOVR, [(a, b + h_), (a + w_, b + h_), (a + w_, b), (a, b)])
    g.box((0, 0.05, 0.006), (2.60, 1.80, 0.010), RAMAT)
    return g.done()


def bukvy():
    """Название на стене: погашенное и с подсветкой."""
    L = []
    for m, s in ((LATUN, LATUN), (lum("fff0c0", 1.0), LATUN)):
        g = Geo()
        text3("ТРИ ЛИСТА", BLACK(), 0.108, 0.026, m, s, 0.03, T_(XV, YS - 0.075, 2.16), g)
        text3("ТАБАЧНАЯ КОМПАНИЯ", BLACK(), 0.046, 0.014, m, s, 0.05, T_(XV, YS - 0.060, 2.335), g)
        L.append(g.done())
    return L


def stol(tx):
    """Открытый стол на тонких ножках: столешница, царга, латунные башмаки."""
    g = Geo()
    a, b, w_, h_ = rect(tx, "дерево")
    rbox(g, (0, 0, DT - 0.019), (1.62, 0.78, 0.038), 0.009, OREH, n=3, uv=(a, b, w_, h_ * 0.5))
    for V in range(len(g.V)):
        if g.U[V][0, 0] < 0:
            g.U[V][:] = (a + w_ * 0.3, b + h_ * 0.2)
    g.box((0, 0, DT - 0.0395), (1.60, 0.76, 0.004), LATUN)
    for sy in (-1, 1):
        g.box((0, sy * 0.335, DT - 0.064), (1.46, 0.022, 0.044), OREG)
    for sx in (-1, 1):
        g.box((sx * 0.73, 0, DT - 0.064), (0.022, 0.66, 0.044), OREG)
        for sy in (-1, 1):
            g.tube([(sx * 0.730, sy * 0.335, DT - 0.05), (sx * 0.742, sy * 0.342, 0.40), (sx * 0.755, sy * 0.350, 0.05)], 0.018, OREG, 14)
            g.tube([(sx * 0.7535, sy * 0.349, 0.09), (sx * 0.756, sy * 0.3505, 0.016)], 0.021, LATUN, 14)
    return g.done()


def melochi(tx):
    """На столе: лампа, телефон, чашка, папки, перо."""
    g = Geo()
    M = T_(-0.68, 0.20, DT)  # лампа-шар
    g.lathe([(0, 0), (0.070, 0), (0.072, 0.012), (0.020, 0.026), (0.011, 0.05), (0.011, 0.22), (0.030, 0.235), (0.030, 0.25)], LATUN, M, 40)
    a = np.linspace(-pi / 2, pi / 2, 17)
    g.lathe([(max(0.0, 0.074 * cos(u)), 0.315 + 0.074 * sin(u)) for u in a], LAMPS, M, 40, 60)
    M = T_(0.62, 0.16, DT) @ R_("z", 14)  # телефон
    rbox(g, (0, 0, 0.026), (0.20, 0.17, 0.048), 0.014, CHERN, M @ R_("x", 7), n=3)
    for i in range(12):
        rbox(g, (0.034 + 0.022 * (i % 3), 0.036 - 0.024 * (i // 3), 0.052), (0.016, 0.017, 0.007), 0.002, KARTON, M @ R_("x", 7), n=1)
    g.box((0.055, 0.066, 0.052), (0.066, 0.020, 0.004), lum("8cf0c0", 0.7), M @ R_("x", 7))
    rbox(g, (-0.058, 0, 0.070), (0.044, 0.19, 0.022), 0.010, CHERN, M @ R_("x", 7), n=3)
    for s in (-1, 1):
        rbox(g, (-0.058, s * 0.072, 0.056), (0.050, 0.050, 0.026), 0.011, CHERN, M @ R_("x", 7), n=3)
    q = rnd(3)
    for i, m in enumerate((LENT, KARTON, LENT)):  # папки
        rbox(g, (0, 0, 0.011 + 0.022 * i), (0.23, 0.31, 0.020), 0.004, m, T_(0.62, -0.17, DT) @ R_("z", q.uniform(-7, 7)), n=2)
        g.box((0, 0, 0.011 + 0.022 * i), (0.224, 0.316, 0.013), BUMAG, T_(0.62, -0.17, DT) @ R_("z", q.uniform(-1, 1)))
    M = T_(-0.55, -0.235, DT)  # чашка
    g.lathe([(0, 0.004), (0.050, 0.005), (0.066, 0.013), (0.067, 0.016), (0.046, 0.009), (0, 0.008)], BELF, M, 44)
    g.lathe([(0.020, 0.010), (0.028, 0.014), (0.038, 0.050), (0.040, 0.066), (0.0375, 0.066), (0.035, 0.052)], BELF, M, 44)
    g.lathe([(0.0358, 0.058), (0, 0.058)], S11.KOFE, M, 30)
    g.tube([(0.038 + 0.018 * sin(b), 0, 0.040 + 0.018 * cos(b)) for b in np.linspace(0.1, pi - 0.1, 9)], 0.0036, BELF, 10, M)
    return g.done()


OKNO = (-1.36, -0.56, 0.98, 2.66)  # края окна: слева, справа, низ, верх
XV = 0.13  # середина эмблемы и названия
RAMB = mat2("fbf0dc", "dccbb4", "8c7880", "4a3a56", "ffffff", "b8a4a4", hard=0, hiw=0.5, line=0.35)
GORSH = mat2("d8805c", "a4543c", "50282c", "24121a", "ffd0b0", "80483c", hard=0, hiw=0.3, line=0.4)
BUMAG = mat2("fffaf0", "e4dcdc", "7c749c", "383054", "ffffff", "b0a8c4", hard=0, hiw=0.1, line=0.3)
BELF = mat2("ffffff", "e4e2ea", "8a88b0", "3a3858", "ffffff", "b8b4d8", hard=0, hiw=0.9, line=0.35)


def list_(tx, nm, w, h, m, t=0.0012, r=0):
    """Лист или карточка на столе: ноль — середина низа."""
    g = Geo()
    if r:
        rbox(g, (0, 0, t / 2), (w, h, t), t * 0.4, BELF, n=1)
    else:
        g.box((0, 0, t / 2), (w, h, t), BUMAG)
    x, y, w_, h_ = rect(tx, nm)
    g.face([(-w / 2, -h / 2, t + 0.0003), (w / 2, -h / 2, t + 0.0003), (w / 2, h / 2, t + 0.0003), (-w / 2, h / 2, t + 0.0003)], m, [(x, y + h_), (x + w_, y + h_), (x + w_, y), (x, y)])
    return g.done()


def lenta(P, w, m, h=0.0012):
    """Плоская лента по столу: точки (x, y, z), ширина w, без перекрутов."""
    g = Geo()
    Q = np.array(P, "f8")
    u = np.linspace(0, len(Q) - 1, 90)
    C_ = np.stack([np.interp(u, np.arange(len(Q)), Q[:, k]) for k in range(3)], 1)
    for _ in range(26):
        C_[1:-1] = 0.5 * C_[1:-1] + 0.25 * (C_[:-2] + C_[2:])
    T = np.gradient(C_[:, :2], axis=0)
    T /= np.linalg.norm(T, axis=1)[:, None]
    R_n = np.stack([-T[:, 1], T[:, 0], np.zeros(len(T))], 1) * w / 2
    z = np.array([0, 0, h])
    for i in range(len(C_) - 1):
        a, b, c_, d = C_[i] - R_n[i], C_[i] + R_n[i], C_[i + 1] + R_n[i + 1], C_[i + 1] - R_n[i + 1]
        g.face([tuple(d + z), tuple(c_ + z), tuple(b + z), tuple(a + z)], m)
        g.face([tuple(a), tuple(a + z), tuple(d + z), tuple(d)], m), g.face([tuple(b), tuple(c_), tuple(c_ + z), tuple(b + z)], m)
    return g


def init():
    if "pl" in _K:
        return _K
    D = _K
    tx = Tex(4096, 8192)
    D["кейс"] = KS.risunki(tx)
    tx.add("обои", 10, 10, oboi, 60), tx.add("паркет", 12, 12, parket, 60), tx.add("ковёр", 26, 18, kovyor, 40)
    from kab11 import panel_

    tx.add("дерево", 40, 24, lambda c: panel_(c, 40, 24, 0), 30)
    for j in range(3):
        tx.add(f"банка{j}", 10, 7, banki(j), 24)
    tx.add("заём", 21, 29.7, zayom, 52), tx.add("заём0", 21, 29.7, lambda c: zayom(c, False), 52)
    tx.add("пропуск0", 15, 10.5, propusk(False), 84), tx.add("пропуск1", 15, 10.5, propusk(True), 84)
    # деревянная ручка печати
    import p01, stol as S0

    tx.add("дерево_", 40, 24, lambda c: panel_(c, 40, 24, 0), 8) if False else None
    D["печать"] = p01.shtamp(tx)
    D["комната"], D["буквы"], D["стол"], D["мелочи"] = komnata(tx), bukvy(), stol(tx), melochi(tx)
    D["заём"], D["заём0"] = list_(tx, "заём", 0.21, 0.297, BUMT), list_(tx, "заём0", 0.21, 0.297, BUMT)
    D["пропуск"] = [list_(tx, f"пропуск{i}", 0.150, 0.105, PLAST, 0.0028, 1) for i in (0, 1)]
    g = Geo()  # бювар: зелёная кожа с золотой строчкой
    rbox(g, (0, 0, 0.0025), (0.62, 0.42, 0.005), 0.002, KOJA, n=2)
    for e, w_ in ((0.012, 0.0016), (0.017, 0.0007)):
        for s in (-1, 1):
            g.box((0, s * (0.21 - e), 0.0051), (0.62 - 2 * e, w_, 0.0006), LATUN), g.box((s * (0.31 - e), 0, 0.0051), (w_, 0.42 - 2 * e, 0.0006), LATUN)
    D["бювар"] = g.done()
    g = Geo()
    list3(g, np.eye(4), 0.150, LISTS[0], 0.060, 0.10, 0.03)
    D["листок"] = g.done()
    g = Geo()  # ноги: стоит за столом
    for s in (-1, 1):
        NG.shtanina(g, [(s * 0.088, 0.60, 1.00), (s * 0.098, 0.585, 0.75), (s * 0.106, 0.560, 0.50), (s * 0.114, 0.585, 0.28), (s * 0.120, 0.600, 0.095)], BRUK, r=(0.104, 0.074, 0.064, 0.068), seed=s + 2)
        NG.tufla(g, T_(s * 0.126, 0.60, 0.014) @ R_("z", s * 11))
    g.lathe([(0.150, 0.92), (0.160, 0.98), (0.150, 1.04)], BRUK, T_(0, 0.60, 0) @ S_(1, 0.7, 1), 30)
    D["ноги"] = g.done()
    im, skp = gorod7.moskva(2.0, False)
    p = Place(tx.done(), np.full((64, 64, 3), 46, "u1"), (-16.0, 16.0, 2.0), im, np.array(skp, "f8"), L=(-0.58, -0.54, 0.61), fog=(46, 40, 60, 30.0, 90.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-10.0, 10.0, 256 / 20.0, 1.0), wet=0.0, hgt=3.0, dark=0.4)
    p.tn = np.array([1.0, 0.90, 0.84, 1.0, 0.5])
    p.EV = S11.okruzhenie()
    D["pl"] = p
    return D


KEYS = T_(0.17, -0.10, DT) @ R_("z", 90)  # петля слева, дальняя половина — у Вадима


def doma(v):
    """Дома напротив: верхние этажи с горящими окнами и крыши, чтобы внизу окна город не обрывался."""
    import go, mixkit as MX
    from lib import W, H

    yk = YS + 15.0
    x0, x1, z0, z1 = -17.0, 7.0, -7.0, 3.4
    P = [(x0, yk, z0), (x1, yk, z0), (x1, yk, z1), (x0, yk, z1)]

    def ris(c):
        q = rnd(77)
        z = lambda a: z1 - a  # высота в мире → строка рисунка
        x = 0.0
        i = 0
        while x < x1 - x0:
            w = q.uniform(4.0, 6.4)
            top = q.uniform(-0.1, 1.5)
            a, b = (("2a2656", "14122e"), ("33284f", "191428"), ("23305c", "101730"))[i % 3]
            y = z(top)
            c.drawRect(skia.Rect.MakeXYWH(x, y, w, 12), pt(sh=lin(0, y, 0, y + 7, [a, b])))
            c.drawRect(skia.Rect.MakeXYWH(x - 0.12, y - 0.10, w + 0.24, 0.26), pt("4a4076"))  # карниз
            c.drawRect(skia.Rect.MakeXYWH(x + w * 0.62, y - 1.0, 0.9, 1.0), pt("221d44"))  # надстройка
            c.drawLine(x + w * 0.25, y, x + w * 0.25, y - 1.3, pt("3c3462", 1, 0.07)), c.drawLine(x + w * 0.25 - 0.35, y - 1.0, x + w * 0.25 + 0.35, y - 1.0, pt("3c3462", 1, 0.06))
            n = int((w - 0.5) / 0.95)
            for r in range(6):
                for k in range(n):
                    xx, yy = x + 0.35 + k * (w - 0.5) / n, y + 0.62 + r * 1.35
                    g_ = q.random()
                    col = ("ffcf7c", "ffb45c", "ffe2a8")[int(g_ * 97) % 3] if g_ < 0.46 else "3a3c74"
                    c.drawRect(skia.Rect.MakeXYWH(xx, yy, 0.56, 0.80), pt(col, 1 if g_ < 0.46 else 0.8))
                    c.drawLine(xx + 0.28, yy, xx + 0.28, yy + 0.80, pt(b, 0.9, 0.05))
            x += w + q.uniform(-0.1, 0.5)
            i += 1

    def f(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(1.6, 1.6)))
        MX.pic(c, view, kk, P, x1 - x0, z1 - z0, ris)
        c.restore()

    return f


def set_(X, sv=False):
    """Комната, стол, вещи и свет. sv — горит ли название."""
    D = init()
    X.add(D["комната"]).add(D["буквы"][int(sv)]).add(D["стол"]).add(D["мелочи"])
    X.light((-0.68, 0.16, DT + 0.34), "ffdc9c", 1.7, 1.0), X.light((0.1, -1.3, 2.7), "ffe2b8", 3.2, 0.85, (0, 0.62, -0.78), 0.30)
    X.light((-1.2, 1.5, 1.9), "7c8cff", 1.8, 0.7), X.light((1.24, 1.55, 1.7), "ffc070", 1.5, 0.75), X.light((0, -0.9, 0.25), "ffb890", 1.5, 0.5)
    X.light((0, 1.65, 2.55), "ffd890" if sv else "ffc890", 1.6, 1.15 if sv else 0.45)
    return D
