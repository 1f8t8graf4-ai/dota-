"""Табло «3 СЕКУНДЫ», потом недели: за окном летят дни, на столе вырастают башни бумаг, а папка «ПРОВЕРИТЬ УЧАСТКИ» зарастает паутиной.
«Но тебе не до участков» — на ту же папку падают вещи хорошей жизни."""
from forma import *
import stol, veschi, n1, gorod7, r03, t02, t03
import bumagi11 as B, stol11 as S11, kino
from t03 import T4, SLAM, TIC, ON, WEEK, T5, FALL, sun

U = 0.22  # единиц на сантиметр бумаги
T6 = t03.OUT  # «Но тебе не до участков»
T7 = at("Тебе двадцать девять") - 0.05
FK = 0.70  # папка чуть меньше прежней
FM = T_(0.0, -3.4, 1.55) @ R_("x", 24) @ R_("z", -3) @ S_(FK)
CM5 = T_(0.15, 6.2, 3.62) @ R_("z", -3) @ S_(1.28)
_D = {}
# стопки: место, сколько вещей, зерно, с какого ряда растёт
PILE = [((-6.3, 0.8), 19, 3), ((6.5, 1.4), 21, 4), ((-6.6, -6.4), 10, 5), ((6.3, -6.9), 9, 6), ((-9.8, 8.6), 20, 7), ((10.2, 9.0), 22, 8), ((-0.4, -1.1), 5, 9)]


def fill(tx):
    veschi.extra(tx)
    B.fill(tx, 36), B.fillc(tx, 26)
    for n, w, h, f, k in ((("вуду", 8.6, 5.4, vip, 110), ("карта", 8.6, 5.4, karta, 110), ("брелок", 4, 7, brelok, 60), ("цифер", 10, 10, hrono, 90), ("паспорт", 10, 14, pasport, 50), ("ремень", 4, 10, remen, 60))):
        tx.add(n, w, h, f, k)


def vip(c):
    """Пропуск в клуб."""
    c.drawPath(rr(0, 0, 8.6, 5.4, 0.35), pt(sh=lin(0, 0, 8.6, 5.4, ["3a0f6e", "7a1f9e", "e0308c"])))
    q = rnd(3)
    for _ in range(60):
        c.drawCircle(q.uniform(0, 8.6), q.uniform(0, 5.4), q.uniform(0.02, 0.10), pt("ffffff", q.uniform(0.1, 0.6)))
    for i in range(7):
        c.drawPath(poly([(i * 1.5 - 1, 5.4), (i * 1.5 - 0.5, 5.4), (i * 0.9 + 2, 0), (i * 0.9 + 1.8, 0)]), pt("ffffff", 0.06))
    lab(c, "ВУДУ", 4.3, 2.1, 1.75, kit.RUSSO(), pt("ffffff")), lab(c, "НОЧНОЙ КЛУБ · МОСКВА", 4.3, 3.55, 0.30, BOLD(), pt("ffd8f0"))
    c.drawPath(rr(2.9, 4.05, 2.8, 0.9, 0.2), pt("ffd040")), lab(c, "VIP", 4.3, 4.5, 0.55, BLACK(), pt("3a0f5e"))


def karta(c):
    """Чёрная банковская карта."""
    c.drawPath(rr(0, 0, 8.6, 5.4, 0.35), pt(sh=lin(0, 0, 8.6, 5.4, ["2a2c3c", "0e0f18", "2c2838"])))
    for i in range(10):
        c.drawCircle(8.0, 5.2, 0.8 + i * 0.55, pt("e8c070", 0.10, 0.03))
    c.drawPath(rr(0.8, 1.7, 1.25, 1.0, 0.15), pt("f0c468"))
    for i in range(3):
        c.drawLine(0.8, 1.95 + i * 0.25, 2.05, 1.95 + i * 0.25, pt("8a5a20", 0.9, 0.04))
    lab(c, "МЕГАПОЛИС", 0.8, 0.85, 0.42, BOLD(), pt("e8c070"), 0), lab(c, "ПРЕМИУМ", 7.9, 0.85, 0.30, BOLD(), pt("e8c070", 0.85), 1)
    lab(c, "5104  7718  2900  0050", 0.8, 3.55, 0.42, BOLD(), pt("f4e4c0"), 0), lab(c, "PLATINUM CLIENT", 0.8, 4.55, 0.32, BOLD(), pt("f4e4c0", 0.9), 0)


def brelok(c):
    c.drawRect(skia.Rect.MakeWH(4, 7), pt("8a4a2c"))
    S11.kozha(c, 4, 7, "8a4a2c", 0.8, 900)
    d = pt("ffe0b0", 0.9, 0.07)
    d.setPathEffect(skia.DashPathEffect.Make([0.28, 0.16], 0))
    c.drawPath(rr(0.35, 0.35, 3.3, 6.3, 0.5), d)
    lab(c, "S", 2, 3.6, 2.0, kit.SERIF(True), pt("ffe0b0"))


def hrono(c):
    """Циферблат дорогих часов."""
    c.drawRect(skia.Rect.MakeWH(10, 10), pt("0e1836"))
    c.drawCircle(5, 5, 5, pt(sh=skia.GradientShader.MakeRadial(skia.Point(4, 3.6), 6.4, [C("2f52a8"), C("0c1838")])))
    for i in range(60):
        a = i * pi / 30
        if i % 5 == 0:
            c.save(), c.translate(5 + 4.0 * sin(a), 5 - 4.0 * cos(a)), c.rotate(i * 6)
            c.drawPath(rr(-0.13, -0.42, 0.26, 0.84, 0.05), pt("f4f8ff")), c.restore()
        else:
            c.drawLine(5 + 4.25 * sin(a), 5 - 4.25 * cos(a), 5 + 4.5 * sin(a), 5 - 4.5 * cos(a), pt("d0dcff", 1, 0.05))
    for x, y in ((3.2, 5), (6.8, 5), (5, 6.9)):
        c.drawCircle(x, y, 0.95, pt("0a1330")), c.drawCircle(x, y, 0.95, pt("d0dcff", 0.9, 0.06))
        for i in range(12):
            a = i * pi / 6
            c.drawLine(x + 0.72 * sin(a), y - 0.72 * cos(a), x + 0.88 * sin(a), y - 0.88 * cos(a), pt("d0dcff", 1, 0.05))
        c.drawLine(x, y, x + 0.5, y - 0.4, pt("ff6a50", 1, 0.08))
    lab(c, "ХРОНОМЕТР", 5, 3.1, 0.34, BOLD(), pt("f4f8ff"))
    c.drawLine(5, 5, 3.2, 3.0, pt("f4f8ff", 1, 0.30)), c.drawLine(5, 5, 7.7, 2.4, pt("f4f8ff", 1, 0.20)), c.drawCircle(5, 5, 0.26, pt("f4f8ff"))
    c.drawLine(4.6, 6.4, 6.0, 1.3, pt("ff5a48", 1, 0.07))


def pasport(c):
    c.drawRect(skia.Rect.MakeWH(10, 14), pt("7a1a2c"))
    S11.kozha(c, 10, 14, "7a1a2c", 0.8, 1500)
    c.drawPath(rr(0.5, 0.5, 9, 13, 0.4), pt("f0c468", 0.9, 0.08))
    lab(c, "ПУТЕШЕСТВИЯ", 5, 3.0, 0.72, BOLD(), pt("f0c468"))
    c.drawCircle(5, 7.4, 2.0, pt("f0c468", 1, 0.10)), c.drawPath(ell(5, 7.4, 0.9, 2.0), pt("f0c468", 1, 0.07)), c.drawLine(3, 7.4, 7, 7.4, pt("f0c468", 1, 0.07))


def klyuchi(tx):
    """Ключи от машины: брелок с кнопками, ключ, кольцо, кожаный язычок."""
    g = Geo()
    rbox(g, (0, 0, 0.17), (1.0, 1.9, 0.34), 0.16, S11.CHER, n=5)
    rbox(g, (0, 0, 0.17), (1.04, 1.94, 0.06), 0.03, S11.STAL, n=2)
    for i in range(3):
        rbox(g, (0, 0.52 - 0.46 * i, 0.345), (0.56, 0.30, 0.05), 0.024, S11.STAL if i == 0 else S11.CHER, n=2)
    g.lathe([(0.10, 0.36), (0.10, 0.39), (0, 0.39)], lum("ff4a3c", 0.4), T_(0, -0.70, 0), 14)
    g.box((0, -1.55, 0.17), (0.34, 1.3, 0.09), S11.STAL, ch=0.02)
    for i in range(5):
        g.box((0.20, -1.35 - 0.20 * i, 0.17), (0.10, 0.10, 0.08), S11.STAL)
    a = np.linspace(0, 2 * pi, 40)
    g.tube([(0.62 * cos(b), 1.45 + 0.62 * sin(b), 0.14 + 0.05 * sin(2 * b)) for b in a], 0.055, S11.STAL, 9)
    M = T_(0.55, 2.55, 0.08) @ R_("z", -24)
    rbox(g, (0, 0, 0), (0.95, 1.66, 0.10), 0.045, S11.KOZHK, M, n=2, uv=rect(tx, "брелок"))
    for u in g.U:
        u[u[:, 0] < 0] = -1
    return g.done()


def chasy_ruka(tx):
    """Наручные часы: корпус с безелем, стальной браслет изгибом."""
    g = Geo()
    g.lathe([(0, 0.05), (0.98, 0.05), (1.06, 0.12), (1.08, 0.36), (1.0, 0.44), (0.90, 0.47), (0.86, 0.42)], S11.STAL, None, 60)
    for i in range(48):  # рифлёный безель
        g.box((1.03, 0, 0.42), (0.10, 0.05, 0.06), S11.STAL, R_("z", i * 7.5))
    a = np.arange(48) / 48 * 2 * pi
    x, y, k, _, _ = tx.r["цифер"]
    g.face([(0.87 * cos(b), 0.87 * sin(b), 0.425) for b in a], mat2("ffffff", "eceaf4", "7a80b0", "10142a", "ffffff", "9098c8", tex=1, hiw=0, hard=0, line=0), [(x + (5 + 4.95 * cos(b)) * k, y + (5 - 4.95 * sin(b)) * k) for b in a])
    for dy in (-0.32, 0, 0.32):
        g.lathe([(0.11, 0), (0.12, 0.10), (0.10, 0.20), (0, 0.21)], S11.STAL if dy else S11.LAT, T_(1.07, dy, 0.24) @ R_("y", 90), 14)
    x0, y0, w0, h0 = rect(tx, "ремень")
    for s in (-1, 1):  # кожаный ремешок: гладкая дуга, строчка рисунком

        def strap(u, v, s=s):
            y = 0.96 + 3.0 * v
            z = 0.30 - 0.23 * np.clip(v * 2.6, 0, 1) ** 1.6 + 0.10 * np.exp(-((2 * u - 1) ** 2) * 1.2) - 0.06
            return s * (2 * u - 1) * (0.62 - 0.16 * v), s * y, z

        grid(g, strap, 8, 22, REMEN, (x0, y0, w0, h0))
        P = [(s * k * (0.62 - 0.16 * v), s * (0.96 + 3.0 * v), 0.27 - 0.23 * min(1, v * 2.6) ** 1.6) for k in (-1, 1) for v in np.linspace(0, 1, 12)]
        g.tube(P[:12], 0.035, S11.KOZHK, 6), g.tube(P[12:], 0.035, S11.KOZHK, 6)
        rbox(g, (0, s * 1.06, 0.26), (1.10, 0.30, 0.20), 0.08, S11.STAL, n=3)
    return g.done()


REMEN = mat2("8a5038", "57281f", "220d12", "100609", "ffd0a8", "7a4038", hard=0, hiw=0.5, line=0.35, tex=1)


def remen(c):
    S11.kozha(c, 4, 10, "6a3a26", 0.7, 1500)
    d = pt("f4d8b0", 0.95, 0.10)
    d.setPathEffect(skia.DashPathEffect.Make([0.34, 0.18], 0))
    for x in (0.42, 3.58):
        c.drawLine(x, 0, x, 10, d)


def plastina(tx, name, w, h, t=0.06, m=None):
    """Пластиковая карточка с рисунком."""
    g = Geo()
    E_ = S11.CHER if name != "вуду" else mat2("c04ad8", "8a24a0", "3a0f5a", "1c062c", "ffffff", "a040c0", hard=0, hiw=0.6, line=0.4)
    rbox(g, (0, 0, t / 2), (w, h, t), t * 0.45, E_, n=2)
    M_ = mat2("ffffff", "ece8f4", "8a84b4", "1a1030", "ffffff", "a8a0d0", tex=1, hiw=0.6, hard=0, line=0) if m is None else m
    g.face([(-w / 2 + 0.03, -h / 2 + 0.03, t + 0.002), (w / 2 - 0.03, -h / 2 + 0.03, t + 0.002), (w / 2 - 0.03, h / 2 - 0.03, t + 0.002), (-w / 2 + 0.03, h / 2 - 0.03, t + 0.002)], M_, tx.full(name))
    return g.done()


def init():
    if _D:
        return _D
    D = _D
    tx = Tex(6144, 6400)
    stol.init(None, veschi.extra)  # цифры табло берут краски отсюда
    fill(tx)
    D["tablo"] = veschi.tablo(tx)
    D["дело"] = veschi.folder5(tx, "дело", 0.62, True, 1)
    for n in B.NAMES:
        for i, t in enumerate((0.05, 0.16, 0.30)):
            D["лист", n, i] = B.listok(tx, n, U, t=t)
    for i in range(5):
        for j, t in enumerate((0.42, 0.66)):
            D["папка", i, j] = B.papka(tx, i, U, t, j)
    D["скрепка"], D["зажим"] = B.skrepka(U), B.zazhim(U * 1.25)
    D["tx"] = tx
    D["ключи"], D["часы"] = klyuchi(tx), chasy_ruka(tx)
    D["вуду"], D["карта"], D["паспорт"] = plastina(tx, "вуду", 8.6 * 0.42, 5.4 * 0.42), plastina(tx, "карта", 8.6 * 0.42, 5.4 * 0.42), plastina(tx, "паспорт", 10 * 0.34, 14 * 0.34, 0.16)
    # что где лежит: каждая стопка заранее, чтобы высота не прыгала
    L = []
    for j, ((x, y), n, seed) in enumerate(PILE):
        q = rnd(seed * 11)
        z = 0.0
        for i in range(n):
            w = q.random()
            if w < 0.30 and j != 6:
                k, t = ("папка", int(q.integers(5)), int(q.integers(2))), 0
                t = (0.42, 0.66)[k[2]]
            else:
                k = ("лист", B.NAMES[int(q.integers(len(B.NAMES)))], int(q.choice(3, p=[0.25, 0.40, 0.35])))
                t = (0.05, 0.16, 0.30)[k[2]]
            r = q.random()
            L.append(dict(k=k, p=(x + q.normal(0, 0.16), y + q.normal(0, 0.16), z), a=q.uniform(-11, 11) + (6 if j % 2 else -5), j=j, i=i, n=n, t=t, s="скрепка" if r < 0.22 else "зажим" if r < 0.34 and t > 0.1 else None, sx=q.uniform(-1.2, 1.2)))
            z += t + 0.012
    D["куча"] = L
    # разбросанные листы на столе
    q = rnd(77)
    M_ = []
    for i in range(26):
        a, r = q.uniform(0, 2 * pi), q.uniform(4.5, 13.5)
        M_.append((("лист", B.NAMES[i % len(B.NAMES)], 0), T_(r * cos(a) * 0.95, r * sin(a) - 1.0, 0.002 + 0.004 * i) @ R_("z", q.uniform(-60, 60))))
    D["россыпь"] = M_
    gt, gp = S11.verh(3)
    sky, skp = gorod7.moskva(4.0, False)
    pl = Place(tx.done(), gt, gp, sky, skp, L=(-0.70, -0.46, 0.55), fog=(20, 30, 78, 60.0, 220.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.16, hgt=10.0, dark=0.36)
    pl.smear = 0.010
    pl.tn = np.array([0.86, 0.84, 1.0, 1.0, 0.5])
    pl.EV = S11.okruzhenie()
    pl.GD, pl.gd = S11.volokno(), np.array([60.0, 0.16, 30.0])
    D["pl"] = pl
    D["рама"] = rama()
    return D


def rama():
    """Окно за столом: подоконник, стойки."""
    g = Geo()
    m = mat2("4a4468", "2c2848", "110f24", "06050f", "ffcf9a", "5a5488", hard=0, hiw=0.7, line=0.4)
    rbox(g, (0, 17.4, 0.45), (60, 2.4, 0.9), 0.2, m, n=3)
    for x in (-15.5, -4.9, 5.7, 16.3):
        rbox(g, (x, 18.4, 15), (0.62, 0.62, 30), 0.12, m, n=2)
        g.box((x - 0.34, 18.2, 15), (0.05, 0.5, 30), lum("ffb070"))
    rbox(g, (0, 18.4, 13.6), (60, 0.5, 0.42), 0.12, m, n=2)
    return g.done()


def nakl(t):
    """Место и свет: ночь или пролетающие дни."""
    D = init()
    u, dusk, a_ = sun(t)
    pl = gorod7.nebo(D["pl"], u, dusk, up=12.0 * (1 - io_(t, ON - 0.25, ON + 0.35)))
    n, d, z = np.array([0.86, 0.84, 1.0]), np.array([1.10, 1.06, 1.0]), np.array([1.10, 0.86, 0.78])
    a = n * (1 - u) + d * u
    pl.tn = np.array([*(a * (1 - dusk) + z * dusk), 1.0, 0.5])
    if u > 0.02:
        pl.L = unit(np.array([-0.8 * cos(a_), -0.30, 0.40 + 0.45 * sin(a_)]))
    return pl


def kuchi(X, t, D):
    """Бумаги падают на стопки; с каждой неделей — волна."""
    a0, a1 = ON + 0.05, T5 - 0.22
    for e in D["куча"]:
        u = (e["i"] + 0.31 * e["j"]) / (e["n"] + 0.31 * e["j"])
        t0 = mix(a0, a1, u ** 0.92)
        k = in_(t, t0 - 0.26, t0, 1.6)
        if k <= 0:
            continue
        x, y, z = e["p"]
        n = max(0.0, t - t0)
        b = 0.22 * abs(sin(n * 13)) * exp(-n * 10)
        s = e["j"] * 2.1 + e["i"]
        M = T_(x * (1 + 0.25 * (1 - k)), y + 2.5 * (1 - k), z + 7.0 * (1 - k) + b) @ R_("z", e["a"] + 40 * (1 - k) * cos(s)) @ R_("x", -22 * (1 - k)) @ R_("y", 16 * (1 - k) * sin(s))
        X.add(D[e["k"]], M)
        if e["s"]:
            X.add(D[e["s"]], M @ T_(e["sx"], B.PH * U / 2 - (0.30 if e["s"] == "скрепка" else 0.0), e["t"] + (0.004 if e["s"] == "скрепка" else -0.06)))


def listopad(X, t, D):
    """Листы кружат в воздухе."""
    for i in range(16):
        q = rnd(200 + i)
        t0 = mix(ON - 0.1, T5 - 0.9, i / 15) + q.uniform(-0.05, 0.05)
        v = (t - t0) / q.uniform(1.0, 1.3)
        if not 0 < v < 1:
            continue
        x0, y0, a0 = q.uniform(-7.5, 7.5), q.uniform(-6, 9), q.uniform(0, 360)
        z = 15 * (1 - v) + 0.4
        g = B.polet(D["tx"], B.NAMES[i % len(B.NAMES)], U, 0.55 * sin(v * 9 + i), 0.5 * cos(v * 7 + i))
        X.add(g, T_(x0 + 1.6 * sin(v * 6 + i), y0 + 1.0 * cos(v * 5 + i), z) @ R_("z", a0 + 160 * v) @ R_("x", 34 * sin(v * 7 + i)) @ R_("y", 30 * cos(v * 6 + i * 2)))


WM = FM @ S_(1 / FK) @ T_(0, 0, 0)


def pautina(X, t, D, u=None, pauk=True):
    """Паутина тянется от папки к стопкам; паук спускается на нити."""
    a0, a1 = at("у тебя было") - 0.05, T5 - 0.05
    for i in range(3):
        g = r03.web(i, (t - a0 - 0.16 * i) / (a1 - a0 - 0.36) if u is None else u)
        if g is not None:
            X.add(g, FM @ T_(0, 0, 0.06) @ S_(0.92, 0.92, 0.55))
    if t > a0 and pauk:
        k = 1 - (1 - cl((t - a0) / (a1 - a0) * 1.15)) ** 2.0
        x, y, z = -1.6 + 0.10 * sin(t * 3.1), -3.6, mix(12.0, 3.9, k) + 0.10 * sin(t * 6)
        g = Geo()
        g.tube([(x, y, z + 0.6), (x * 0.9, y, z + 12)], 0.018, r03.WEBM, 5)
        X.add(g.done()).add(r03.spider(t), T_(x, y, z) @ R_("z", 14 * sin(t * 2.6)))


def s1(t):
    D = init()
    X = Heap()
    X.add(D["рама"])
    u, dusk, a_ = sun(t)
    s = "00"  # отсчёт кончился на танке: время вышло, табло только мигает
    wk = next((v for a, v in reversed(WEEK) if t >= a), "00")
    K_ = TIC[1:] + WEEK
    hot = any(0 <= t - a < 0.10 for a, _ in K_)
    n = t - SLAM
    if n < 0:
        w = in_(t, T4 - 0.06, SLAM, 1.7)
        M = T_(0, 0, 15.0 * (1 - w)) @ CM5 @ R_("y", 13 * (1 - w)) @ R_("x", -10 * (1 - w))
    else:
        M = T_(0, 0, 0.80 * abs(sin(n * 12.0)) * exp(-n * 8.0)) @ CM5 @ R_("y", 3.4 * sin(n * 24) * exp(-n * 7.5))
    veschi.show(X, D["tablo"], M, s if t < ON else wk, "СЕКУНДЫ" if t < ON else "НЕДЕЛИ", hot, any(0 <= t - a < 0.16 for a, _ in K_ + [(SLAM, "")]))
    p = (M @ np.array([0, -1.6, 0.0, 1]))[:3]
    X.light((p[0], p[1] - 1.0, p[2] + 0.3), "ff4a34", 13.0, (1.2 if hot else 0.7) * (1 - 0.7 * u))
    if 0 <= n < 0.9:
        n1.sparks(X, (0.15, 4.6, 0.1), n, 5.4, 110, 3)
    for k, M_ in D["россыпь"]:
        jump = 0.35 * abs(sin(n * 15)) * exp(-n * 9) if n > 0 else 0
        X.add(D[k], T_(0, 0, jump * (1 + 0.4 * sin(M_[0, 3] * 3))) @ M_)
    if t > ON - 0.2:
        for e in range(3):  # подпорка под папкой
            X.add(D["лист", B.NAMES[(e * 2) % 9], 2], T_(0.2 * e, -1.6 + 0.2 * e, 0.12 + 0.31 * e) @ R_("z", 90 + 5 * e))
    if t > FALL - 0.34:
        w = in_(t, FALL - 0.34, FALL, 1.7)
        m = max(0.0, t - FALL)
        X.add(D["дело"], T_(0, 0, 13.0 * (1 - w) + 0.35 * abs(sin(m * 13)) * exp(-m * 9)) @ FM @ R_("x", -20 * (1 - w)) @ R_("z", 12 * (1 - w)))
        pautina(X, t, D)
    if t > ON:
        kuchi(X, t, D), listopad(X, t, D)
    X.light((-7.5, -2.0, 12.0), "ffd49a", 22.0, 0.55 * (1 - 0.6 * u), (0.42, 0.10, -0.90), 0.40)
    k = io_(t, ON - 0.18, ON + 0.45)
    j = io_(t, ON + 0.45, T5)
    push = io_(t, SLAM, ON)
    E = vlerp((4.6 - 0.7 * push, -9.0 + 1.6 * push, 3.0), (-0.6, -23.5, 12.2), k) + np.array([1.2 * j, 2.6 * j, -0.6 * j])
    a = vlerp((0.25, 6.2, 3.75), (0.05, 0.6, 3.9), k) + np.array([0, 0.0, 0.3 * j])
    sh = shake(t, [(SLAM, 0.34, 4.4)] + [(a_1, 0.07, 6.0) for a_1, _ in TIC[1:]]) * (1 - k) + shake(t, [(FALL, 0.20, 5.0)] + [(a_1, 0.10, 4.0) for a_1, _ in WEEK]) * k
    kino.focus(E, vlerp((0.15, 4.8, 3.6), (0, -1.0, 2.5), k), near=mix(3, 9, k), far=mix(3.5, 13, k), rf=11, rn=9, k=0.35)
    kino.look(vin=0.36, con=0.20, sat=1.08)
    return nakl(t), X, (E + sh, a + sh * 0.7, mix(50, 47, k), mix(-3.0, 0.0, k)), ((0, 1.5, 2), 19.0), None


# ------------------------------------------------------------ «Но тебе не до участков»: вещи хорошей жизни падают на папку
W1, W2, W3 = at("Но тебе") + 0.14, at("не до") + 0.02, at("не до") + 0.52
ON_ = FM @ S_(1 / FK) @ T_(0, 0, 0.62 * FK + 0.03)  # верх папки
VESHI = [("часы", W1, (-1.35, 1.75, 0.0), 40, 1.45), ("карта", W2, (-0.75, -1.55, 0.02), 16, 1.42), ("вуду", W2 + 0.05, (0.85, -0.95, 0.10), -9, 1.42), ("ключи", W3, (1.15, 1.30, 0.06), 22, 1.45)]


def s3(t):
    D = init()
    X = Heap()
    X.add(D["рама"])
    veschi.show(X, D["tablo"], CM5, "04", "НЕДЕЛИ", False, False)
    X.light((0.0, 3.0, 4.2), "ff4a34", 12.0, 0.6)
    hits = [w for _, w, *_ in VESHI]
    j = sum(0.10 * abs(sin((t - h) * 16)) * exp(-(t - h) * 12) for h in hits if t > h)  # папка вздрагивает
    for k, M_ in D["россыпь"]:
        X.add(D[k], M_)
    for e in range(3):
        X.add(D["лист", B.NAMES[(e * 2) % 9], 2], T_(0.2 * e, -1.6 + 0.2 * e, 0.12 + 0.31 * e) @ R_("z", 90 + 5 * e))
    X.add(D["дело"], T_(0, 0, j * 0.4) @ FM)
    pautina(X, T5 - 0.1, D, 0.55, False)
    kuchi(X, T5 + 5, D)
    for n, w, p, a, s in VESHI:
        k = in_(t, w - 0.20, w, 1.6)
        if k <= 0:
            continue
        m = max(0.0, t - w)
        z = 6.0 * (1 - k) + 0.16 * abs(sin(m * 13)) * exp(-m * 14)
        X.add(D[n], T_(0, -1.2 * (1 - k), z + j * 0.4) @ ON_ @ T_(*p) @ R_("z", a + 35 * (1 - k)) @ R_("x", 18 * (1 - k)) @ R_("y", 3 * sin(m * 26) * exp(-m * 14)) @ S_(s))
    X.light((-7.5, -4.0, 12.0), "ffd49a", 24.0, 0.85, (0.42, 0.10, -0.90), 0.40)
    X.light((3.0, -9.0, 5.0), "b060ff", 9.0, 0.35)
    v = io_(t, T6, T7)
    E = np.array([mix(1.3, 0.3, v), mix(-10.6, -9.6, v), mix(11.4, 10.6, v)])
    A = np.array([0.05, -4.3, 1.3])
    sh = shake(t, [(h, 0.10, 5.0) for h in hits])
    kino.focus(E, (0, -3.4, 2.2), near=2.4, far=2.6, rf=12, rn=12, k=0.30)
    kino.look(vin=0.40, con=0.22, sat=1.08)
    return nakl(T4 + 99), X, (E + sh, A + sh * 0.7, 46, mix(-2.0, 1.0, v)), ((0, -1.0, 2), 14.0), None


# ------------------------------------------------------------ «и целый кредитный отдел»: зал столов, печати бьют не глядя
_O = {}
GL = 1.9  # стол передней печати крупнее договора на столько
HITF = at("целый") + 0.08
BEAT = 0.40
PLIT = mat2("5c5a80", "34345c", "14152e", "080916", "b0b8e8", "4a4c7c", hard=0, hiw=0.4, line=0.5)
KOLM = mat2("6a6698", "3e3c6c", "191a38", "0a0b1c", "ffcf9a", "585a92", hard=0, hiw=0.5, line=0.5)
STOLM = mat2("8a5236", "5a2e24", "261018", "12080e", "ffcf98", "7a4838", hard=0, hiw=0.7, line=0.5, ref=0.06)
METAL = mat2("5a6288", "363c5c", "151930", "080a18", "c0caf0", "4c5680", hard=0, hiw=0.7, line=0.5)
EKR = lum("ffffff", 0.35, tex=1)
STUL = mat2("3a4468", "222844", "0d1022", "05060f", "9aa8dc", "384470", hard=0, hiw=0.5, line=0.5)
OKART = lum("ffffff", tex=1, cut=1)


def ekran(c):
    """Экран на столе: таблица заявок."""
    c.drawRect(skia.Rect.MakeWH(16, 10), pt(sh=lin(0, 0, 16, 10, ["1c4a9a", "102c68"])))
    c.drawRect(skia.Rect.MakeWH(16, 1.3), pt("3a78d8")), lab(c, "ЗАЯВКИ", 0.6, 0.66, 0.55, BOLD(), pt("ffffff"), 0)
    q = rnd(4)
    for i in range(7):
        y = 2.1 + i * 1.08
        c.drawRect(skia.Rect.MakeXYWH(0.5, y, 15, 0.86), pt("ffffff", 0.10 if i % 2 else 0.18))
        c.drawRect(skia.Rect.MakeXYWH(0.9, y + 0.28, q.uniform(3, 6), 0.30), pt("cfe0ff", 0.9))
        c.drawPath(rr(11.6, y + 0.13, 3.4, 0.60, 0.2), pt("2fd07c")), lab(c, "ОДОБРЕНО", 13.3, y + 0.43, 0.30, BOLD(), pt("06351c"))


def zal():
    """Столы кредитного отдела; одна клетка пола — 2,4 единицы."""
    if _O:
        return _O
    import p01, t03 as T3

    O = _O
    tx = Tex(4096, 6200)
    tx.add("заявка", B.PW, B.PH, B.zayavka, 92)
    tx.add("ок", 15, 5, lambda c: T3.okart(c, col="0fae5c"), 130)
    tx.add("дерево", 16, 8, p01.grain, 90)
    tx.add("экран", 16, 10, ekran, 40)
    B.fill(tx, 22), B.fillc(tx, 12)
    O["печать"] = p01.shtamp(tx)
    u = 0.30
    # передний лист и оттиск
    g = Geo()
    w, h = B.PW * u, B.PH * u
    g.box((0, 0, 0.09), (w, h, 0.18), B.KRAI)
    g.face([(-w / 2, -h / 2, 0.183), (w / 2, -h / 2, 0.183), (w / 2, h / 2, 0.183), (-w / 2, h / 2, 0.183)], B.LIST, tx.full("заявка"))
    O["лист"] = g.done()
    g = Geo()
    a, b = 4.5, 1.5
    g.face([(-a / 2, -b / 2, 0), (a / 2, -b / 2, 0), (a / 2, b / 2, 0), (-a / 2, b / 2, 0)], OKART, tx.full("ок"))
    O["ок"] = g.done()
    # рабочее место: столешница, тумбы, лампа, экран, лотки, кресло
    g = Geo()
    rbox(g, (0, 0, -0.22), (15, 9.4, 0.44), 0.14, STOLM, n=3)
    for sx in (-1, 1):
        rbox(g, (sx * 6.2, 0, -3.6), (2.0, 8.4, 6.4), 0.12, STOLM, n=2)
        for i in range(3):
            g.box((sx * 6.2, -4.24, -1.5 - 1.9 * i), (1.7, 0.06, 1.6), STOLM, ch=0.03), g.box((sx * 6.2, -4.32, -1.2 - 1.9 * i), (0.6, 0.10, 0.12), S11.LAT)
    rbox(g, (4.6, 2.9, 0.10), (2.2, 1.4, 0.2), 0.08, METAL, n=2), g.box((4.6, 3.1, 1.0), (0.35, 0.25, 1.8), METAL)
    M = T_(4.6, 2.9, 2.9) @ R_("z", -14)
    rbox(g, (0, 0, 0), (4.7, 0.30, 3.0), 0.12, METAL, M, n=3)
    quad(g, (M @ np.array([-2.2, -0.17, -1.36, 1]))[:3], (M @ np.array([1, 0, 0, 0]))[:3], (0, 0, 1), 4.4, 2.72, EKR, tx.full("экран"))
    for i, (x, y, a_, n) in enumerate(((-5.0, -1.2, 6, 7), (5.2, -1.4, -9, 5))):  # стопки по краям
        z = 0.0
        for j in range(n):
            T = 0.42 + 0.10 * ((i + j) % 2)
            q = B.papka(tx, (i * 2 + j) % 5, 0.13, T, j) if j < n - 1 else B.listok(tx, B.NAMES[(i + j) % 9], 0.135, t=0.12)
            M = T_(x + 0.12 * sin(j * 2.1), y + 0.1 * cos(j * 3), z) @ R_("z", a_ + 7 * sin(j * 1.7))
            r01.moved(g, M) if False else None
            O.setdefault("стопки", []).append((q, M))
            z += T
    g.lathe([(0, -6.8), (2.2, -6.8), (2.3, -6.6), (0.3, -6.2), (0.28, -3.4)], METAL, T_(0, 6.4, 0), 24)
    rbox(g, (0, 6.4, -3.0), (3.6, 3.4, 0.7), 0.3, STUL, n=3)
    rbox(g, (0, 8.0, -0.2), (3.5, 0.6, 4.6), 0.28, STUL, R_("x", 0), n=3)
    O["место"] = g.done()
    O["лампа"], O["свет"] = S11.lampa()
    # зал: колонны, потолочные балки, рамы окон
    g = Geo()
    for i in range(7):
        for sx in (-1, 1):
            rbox(g, (sx * 41, 6 + i * 30, 12), (2.6, 2.6, 40), 0.3, KOLM, n=2)
        rbox(g, (0, 6 + i * 30, 31), (84, 1.6, 2.2), 0.2, KOLM, n=2)
    for i in range(-5, 6):
        rbox(g, (i * 8.2, 196, 12), (0.7, 0.7, 40), 0.1, KOLM, n=2)
    for z in (-7.2, 6, 19, 31):
        rbox(g, (0, 196, z), (86, 0.8, 0.8), 0.1, KOLM, n=2)
    O["зал"] = g.done()
    g = Geo()
    for i in range(6):
        for x in (-19, 0, 19):
            g.box((x, 21 + i * 30, 29.4), (11, 1.1, 0.25), lum("fff0d0", 0.5))
    O["плафон"] = g.done()
    sky, skp = gorod7.moskva(4.0, False)
    gt, gp = S11.verh(5, 48.0, 4096, 1)
    pl = Place(tx.done(), gt, gp, sky, np.array(skp, "f8") + [0, 7.0, 0], L=(-0.55, -0.35, 0.75), fog=(58, 44, 104, 60.0, 260.0, 0.55, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.34, hgt=10.0, dark=0.30)
    pl.smear = 0.02
    pl.tn = np.array([0.88, 0.82, 0.98, 1.0, 0.5])
    pl.EV = S11.okruzhenie()
    O["pl"] = pl
    q = rnd(12)
    O["ряды"] = [(x * 21.0, y * 16.5, float(q.uniform(0, 1))) for y in range(0, 10) for x in (-1, 0, 1) if (x, y) != (0, 0)]
    return O


FLZ = -7.0  # пол ниже столешницы


def udar(t, h0, T):
    """Печать ходит с шагом T: возвращает высоту над листом, были ли уже удары, время от последнего."""
    if t < h0:
        k = in_(t, h0 - 0.16, h0, 1.8)
        return 3.6 * (1 - k), False, 9.0
    n = (t - h0) % T
    up, dn = out(n, 0.07, 0.07 + T * 0.42, 2.0), in_(n, T - 0.12, T, 1.8)
    return 3.0 * up * (1 - dn), True, n


def s2(t):
    O = zal()
    X = Heap()
    base = T_(0, 0, -FLZ)
    # передний стол
    z, hit, n = udar(t, HITF, 1.2)
    M = base
    X.add(O["место"], M).add(O["лампа"], M @ T_(-3.9, 3.0, 0)).add(O["свет"], M @ T_(-3.9, 3.0, 0))
    for q, m in O["стопки"]:
        X.add(q, M @ m)
    X.add(O["лист"], M @ T_(0, -0.2, 0) @ R_("z", 4))
    SP = M @ T_(1.35, -0.55, 0.19) @ R_("z", -7)
    if hit:
        X.add(O["ок"], SP @ T_(0, 0, 0.012))
    k = 1.0 if t < HITF + 0.12 else 1 - 0.0 * t
    X.add(O["печать"], SP @ T_(0, 0, z + 0.02) @ R_("y", 9 * min(1, z / 3)) @ R_("x", -14 * min(1, z / 3)) @ S_(0.98 * 4.5 / (p01sw() * 1.0)))
    X.light((M @ np.array([-3.9, 2.4, 5.0, 1]))[:3], "ffd08c", 15.0, 1.15, (0.35, -0.35, -0.86), 0.10)
    # остальные столы: волна ударов вглубь зала
    for x, y, r in O["ряды"]:
        M = T_(x, y, -FLZ)
        X.add(O["место"], M).add(O["лампа"], M @ T_(-3.9, 3.0, 0)).add(O["свет"], M @ T_(-3.9, 3.0, 0))
        if y < 70:
            for q, m in O["стопки"]:
                X.add(q, M @ m)
        X.add(O["лист"], M @ T_(0, -0.2, 0) @ R_("z", 14 * r - 7))
        zz, h_, _ = udar(t, HITF + 0.16 + 0.018 * y / 4 + 0.10 * r, BEAT * (0.9 + 0.25 * r))
        S = M @ T_(1.2, -0.6, 0.19) @ R_("z", 10 * r - 5)
        if h_:
            X.add(O["ок"], S @ T_(0, 0, 0.012))
        X.add(O["печать"], S @ T_(0, 0, zz * 1.2 + 0.02) @ R_("x", -10 * min(1, zz / 3)) @ S_(0.98 * 4.5 / p01sw()))
        if y < 85:
            X.light((x - 3.6, y + 2.2, -FLZ + 5.0), "ffc47c", 13.0, 0.95, (0.3, -0.3, -0.9), 0.10)
    X.add(O["зал"], T_(0, 0, -FLZ)).add(O["плафон"], T_(0, 0, -FLZ))
    k = io_(t, HITF + 0.04, T6 - 0.10)
    e = cl((t - T5) / (HITF - T5))
    H = -FLZ
    E = vlerp((0.9, -5.6 - 0.6 * (1 - e), H + 7.4), (-4.6, -21.0, H + 15.5), k)
    A = vlerp((0.5, -0.35, H), (0.6, 21.0, H + 1.2), k)
    sh = shake(t, [(HITF, 0.13, 5.0)])
    kino.focus(E, vlerp((0.5, -0.4, H), (0, 14, H), k), near=mix(3, 14, k), far=mix(3, 60, k), rf=8, rn=8, k=0.30)
    kino.look(vin=0.36, con=0.20, sat=1.10)
    return O["pl"], X, (E + sh, A + sh * 0.7, mix(48, 50, k), mix(4, 0, k)), ((0, mix(0, 26, k), H), mix(16.0, 46.0, k)), None


def p01sw():
    import p01

    return p01.SW * p01.t01.CM if hasattr(p01.t01, "CM") else 13.4 / 3


s1.build = s3.build = init
s2.build = zal
SHOTS = [(s1, 0.0, None), (s2, T5, ("рывок", 26, 12, 0.11)), (s3, T6, ("рывок", -26, 0, 0.11))]
DUR = T7
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T4 - 0.05 < q[0][1] < DUR - 0.1]

top = lambda c, t: None
