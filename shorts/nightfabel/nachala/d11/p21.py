"""«Тебя зовут Макс Андреев. Это «Духless».»
Та же ночь, та же машина: на зеркале качается пропуск с наклейкой «ТЫ», наклейка слетает; дворник проходит по мокрому стеклу и открывает название."""
from forma import *
import kino, gorod7, ulitsa11 as Ul, salon11 as Sa, p17
import mixkit as MX, night, go
from go import Far, Near
from p17 import CX, ulica, pered_, mashina

T0 = at("Тебя зовут") - 0.10
SRYV = at("Макс Андреев") - 0.16  # наклейка отцепилась
T1 = at("Это «Духless»") - 0.05
DV = (T1 + 0.20, T1 + 0.50)  # дворник идёт по стеклу
NAZV = DV[0] + 0.15
DUR = to("«Духless».") + 1.20
_K = {}

KART = mat2("ffffff", "d4d4e8", "686c9c", "1c2040", "ffffff", "a0a8d0", hard=0, tex=1, hiw=0.35, line=0.35)
KRAI = mat2("f4f6ff", "b8c0e0", "4c5484", "141834", "ffffff", "9098c8", hard=0, hiw=0.8, line=0.4)
STIK = mat2("ffffff", "f0e4d0", "a08c80", "3c2c30", "ffffff", "d0b8a0", hard=0, tex=1, hiw=0.10, line=0.30)
LENT = mat2("ffffff", "b8bce0", "484c80", "10142c", "ffffff", "7c88c0", hard=0, tex=1, hiw=0.20, line=0.40)
W_, H_ = 0.116, 0.160
ZP = 1.222 - 0.037 - 0.030  # где висит карабин
YP = 0.300


def karta_(c):
    """Пропуск 13 × 18: банк, имя, отдел, красный оттиск."""
    w, h = 13, 18
    c.drawPath(rr(0, 0, w, h, 0.9), pt(sh=lin(0, 0, 3, h, ["ffffff", "eef0fb", "d8def4"], [0, 0.5, 1])))
    q = rnd(4)
    for i in range(11):  # тонкие защитные волны
        y0 = 3.6 + 1.15 * i
        c.drawPath(kit.curve([(x, y0 + 0.34 * sin(x * 0.9 + i * 0.8)) for x in np.linspace(-0.2, w + 0.2, 14)]), pt("8ca4e4", 0.22, 0.05))
    c.save(), c.clipPath(rr(0, 0, w, h, 0.9), doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, 3.4), pt(sh=lin(0, 0, w, 3.4, ["2c58d0", "1c3a9c"])))
    c.drawRect(skia.Rect.MakeXYWH(0, 3.4, w, 0.16), pt("ffc83c"))
    c.restore()
    c.drawPath(rr(w / 2 - 1.3, 0.42, 2.6, 0.52, 0.26), pt("0c1230"))
    s = "БАНК «МЕГАПОЛИС»"
    lab(c, s, w / 2, 2.12, 1.35 * min(1, 11.2 / lwid(s, 1.35, BLACK())), BLACK(), pt("ffffff"))
    for s, y, q_, col in (("МАКС", 6.35, 4.2, "18204c"), ("АНДРЕЕВ", 9.75, 3.1, "18204c")):
        lab(c, s, w / 2, y, q_ * min(1, 11.4 / lwid(s, q_, BLACK())), BLACK(), pt(col))
    s = "НАЧАЛЬНИК КРЕДИТНОГО ОТДЕЛА"
    lab(c, s, w / 2, 12.15, 0.86 * min(1, 11.2 / lwid(s, 0.86, BOLD())), BOLD(), pt("4c5a90"))
    x = 1.2  # штрихкод
    for i in range(46):
        d = (0.07, 0.12, 0.19)[int(q.integers(3))]
        c.drawRect(skia.Rect.MakeXYWH(x, 16.2, d, 1.05), pt("28305c", 0.9))
        x += d + (0.07, 0.11)[int(q.integers(2))]
        if x > 11.7:
            break
    c.save(), c.translate(6.5, 14.35), c.rotate(-5)
    c.drawPath(rr(-5.0, -1.32, 10.0, 2.64, 0.36), pt("d81c30", 0.92, 0.30))
    lab(c, "УВОЛЕН", 0, 0.03, 2.0 * min(1, 9.0 / lwid("УВОЛЕН", 2.0, BLACK())), BLACK(), pt("d81c30", 0.95))
    c.restore()


def tesma(c):
    """Синяя тесьма с названием банка."""
    c.drawRect(skia.Rect.MakeWH(40, 2), pt(sh=lin(0, 0, 0, 2, ["1c3c9c", "3464e0", "2c58d0", "1a3890"], [0, 0.2, 0.7, 1])))
    for y in (0.17, 1.83):
        c.drawLine(0, y, 40, y, pt("8cb0ff", 0.65, 0.07))
    for i in range(60):
        c.drawPath(poly([(0.7 * i, 0.55), (0.7 * i + 0.30, 0.55), (0.7 * i + 0.55, 1.45), (0.7 * i + 0.25, 1.45)]), pt("7ca4ff", 0.35))


def stiker(c):
    """Жёлтая наклейка 11,6 × 7,6 «ТЫ»."""
    w, h = 11.6, 7.6
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["f4c42c", "ffe05a", "ffd23a"], [0, 0.16, 1])))
    lab(c, "ТЫ", w / 2, h / 2 + 0.30, 4.9 * min(1, 9.4 / lwid("ТЫ", 4.9, BLACK())), BLACK(), pt("1c2040"))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, 0.9), pt("c8941c", 0.30))


def init():
    Ul.init(), Sa.init()
    if "pl" in _K:
        return _K
    tx = Tex(2048, 2048)
    tx.add("карта", 13, 18, karta_, 88), tx.add("ты", 11.6, 7.6, stiker, 74), tx.add("лента", 40, 2, tesma, 40)
    g = Geo()
    rbox(g, (0, 0.0014, 0), (W_ + 0.006, 0.0040, H_ + 0.006), 0.0018, KRAI, n=8)
    quad(g, (-W_ / 2, -0.0010, -H_ / 2), (1, 0, 0), (0, 0, 1), W_, H_, KART, tx.full("карта"))
    g.box((0, 0, H_ / 2 + 0.010), (0.020, 0.0055, 0.018), Sa.HROM, ch=0.0015)
    g.tube([(0.0085 * cos(a), 0, H_ / 2 + 0.026 + 0.0085 * sin(a)) for a in np.linspace(0, 2 * pi, 25)], 0.0021, Sa.HROM, 10)
    _K["карта"] = g.done()
    _K["uv"], _K["тл"] = rect(tx, "ты"), tx
    im, skp = gorod7.moskva(2.0, False)
    pl = Place(tx.done(), np.full((64, 64, 3), 46, "u1"), (-16.0, 16.0, 2.0), im, np.array(skp, "f8"), L=(-0.40, -0.72, 0.56), fog=(46, 40, 60, 30.0, 90.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-10.0, 10.0, 256 / 20.0, 1.0), wet=0.0, hgt=3.0, dark=0.4)
    pl.tn = np.array([0.66, 0.60, 0.58, 1.0, 0.5])
    _K["pl"] = pl
    return _K


def naklejka(cu, vz):
    """Наклейка держится верхним краем; cu — на сколько радиан отогнут низ, vz — волна."""
    g = Geo()
    w, h = 0.1035, 0.0678

    def f(u, v):
        a = cu * v**1.5 + vz * np.sin(v * 5.0 + u * 1.5) * v
        n = 24
        s = np.linspace(0, 1, n + 1)
        A = cu * s**1.5
        y = np.concatenate([[0], np.cumsum((np.sin(A[1:]) + np.sin(A[:-1])) / 2)]) / n
        z = np.concatenate([[0], np.cumsum((np.cos(A[1:]) + np.cos(A[:-1])) / 2)]) / n
        return (u - 0.5) * w, -np.interp(v, s, y) * h - 0.0004 - 0.004 * vz * np.sin(v * 6.0 + u * 2.0) * v, h / 2 - np.interp(v, s, z) * h

    x0, y0, w_, h_ = _K["uv"]
    grid(g, f, 10, 24, STIK, (x0, y0, w_, h_), flip=False)
    return g.done()


def kapli(c, t, n=300, seed=31, a=1.0, bez=None, y1=1920, r0=2.2, r1=17.0, blik=("eaf2ff",)):
    """Капли на стекле перед глазами; bez(x, y) → где уже вытерто."""
    q_ = rnd(seed).random((n, 6))
    for i, (u, v, r, e, w_, o) in enumerate(q_):
        beg = o < 0.05 + 0.10 * r  # ползут немногие, и все разного размера
        x, y = 1080 * u, (y1 * v + ((60 + 260 * e) * t if beg else 0)) % y1
        if bez is not None and bez(x, y):
            continue
        R = r0 * (0.6 + 0.8 * w_) + r1 * (0.55 + 0.9 * e) * r**4.2 + (3.0 + 5.0 * w_ if beg else 0)
        f1, f2, f3 = 6.3 * e, 6.3 * w_, 6.3 * o * 7
        if beg:  # за ней тонкий извилистый след, местами рвётся на бусины
            L_ = 60 + 330 * w_ * e + 40 * r
            hod = lambda z: x + (7 * sin(z * 0.021 + f1) + 4 * sin(z * 0.047 + f2)) * cl((y - z) / 90)
            Z = np.linspace(y - L_, y, 14)
            s_ = R * (0.10 + 0.32 * np.linspace(0, 1, 14) ** 1.5)
            c.drawPath(kit.curve([(hod(z) - q, z) for z, q in zip(Z, s_)] + [(hod(z) + q, z) for z, q in zip(Z[::-1], s_[::-1])]), pt(sh=lin(0, y - L_, 0, y, [C("c8dcff", 0.0), C("c8dcff", 0.16 * a)])))
            for j in range(int(2 + 4 * w_)):
                z = y - L_ * (0.30 + 0.75 * ((j * 0.37 + e) % 1.0))
                b_ = R * (0.12 + 0.20 * ((j * 0.61 + o * 9) % 1.0))
                c.drawPath(ell(hod(z), z, b_, b_ * 1.25), pt("dce8ff", 0.42 * a))
        m = 9 if R > 7 else 0
        if m:  # крупная капля неровная, снизу тяжелее
            Q = []
            for j in range(m):
                g = 2 * pi * j / m
                q = R * (1 + 0.13 * sin(2 * g + f1) + 0.08 * sin(3 * g + f2)) * (1 + 0.10 * sin(g))
                Q.append((x + q * (0.80 + 0.22 * w_) * cos(g), y + q * (1.0 + 0.25 * beg * (sin(g) < 0)) * sin(g)))
            f = kit.curve(Q + Q[:1])
        else:
            f = ell(x, y, R * (0.80 + 0.25 * e), R)
        c.drawPath(f, pt(sh=lin(x, y - R, x, y + R, [C("0a1230", 0.58 * a), C("4464a8", 0.24 * a), C(blik[i % len(blik)], (0.45 + 0.35 * e) * a)], [0, 0.55, 1])))
        c.drawPath(ell(x - R * (0.20 + 0.16 * w_), y - R * (0.26 + 0.16 * e), R * 0.17, R * 0.20), pt("ffffff", (0.55 + 0.4 * w_) * a))


# ------------------------------------------------------------ пропуск
def doroga(t):
    return -46.0 + 11.0 * (t - T0)


def s1(t):
    """Пропуск поворачивается к тебе, наклейка «ТЫ» дрожит и слетает: под ней имя."""
    D = init()
    k = cl((t - T0) / (T1 - T0))
    y = doroga(t)
    dr = np.array([0.0010 * sin(t * 23), 0, 0.0014 * sin(t * 31)])
    E = np.array([CX + 0.018 - 0.012 * k, y - 0.045 + 0.055 * io_(k, 0, 1), 1.062]) + dr
    A = np.array([CX + 0.002, y + YP, 1.037 + 0.002 * k]) + 0.5 * dr
    v = (E, A, 44, 1.2 * sin(t * 2.2))
    X, ov = ulica(t, y, v, dozhd=1.0, seed=12, n=22, v0=9.0, skor=11.0)
    n = t - T0
    ps = -118 * exp(-n * 5.2) * cos(n * 5.0) + 9 * sin(n * 3.4 + 0.6)  # разворот вокруг ленты
    fi = 3.4 * sin(n * 4.6 + 0.4)  # качание
    P0 = np.array([CX, y + YP + 0.012, 1.258])
    L_ = P0[2] - (ZP - 0.036 - H_ / 2)
    B = T_(*P0) @ R_("y", fi) @ R_("x", 1.6 * sin(n * 3.9)) @ T_(0, -0.012, -L_)
    M = B @ R_("z", ps)
    Y_ = Heap()
    Y_.add(D["карта"], M)
    # лента: две пряди через верх зеркала
    g = Geo()
    kar = (B @ np.array([0, 0, H_ / 2 + 0.034, 1.0]))[:3]

    tx_ = D["тл"]
    for s in (-1, 1):
        a_ = P0 + np.array([s * 0.026, -0.018, -0.014 - 0.005 * s])
        b_ = P0 + np.array([s * 0.024, -0.027, -0.066])
        Q = [a_, mix(a_, b_, 0.5), b_, mix(b_, kar, 0.5) + [s * 0.0012, -0.001, 0], kar + [s * 0.0022, 0, 0]]
        u = np.linspace(0, 4, 29)
        L__ = np.stack([np.interp(u, range(5), [q[j] for q in Q]) for j in range(3)], 1)
        for _ in range(3):
            L__[1:-1] = 0.5 * L__[1:-1] + 0.25 * (L__[:-2] + L__[2:])
        w2 = 0.0050
        for i in range(28):
            p0, p1 = L__[i], L__[i + 1]
            ry = lambda j: rad_(ps * 0.35 * (j / 28) ** 2 + s * 24 * (j / 28))
            d0, d1 = (np.array([cos(ry(j)), sin(ry(j)), 0]) * w2 for j in (i, i + 1))
            u0, u1 = (0.02 + 0.45 * j / 28 + (0.5 if s > 0 else 0) for j in (i, i + 1))
            U = tx_.uv("лента", (u0, 0), (u0, 1), (u1, 1), (u1, 0))
            F4 = [tuple(p0 - d0), tuple(p0 + d0), tuple(p1 + d1), tuple(p1 - d1)]
            g.face(F4, LENT, U), g.face(F4[::-1], LENT, U[::-1])
    Y_.add(g.done())
    # наклейка
    m = t - SRYV
    if m < 0:
        cu = 0.22 + 0.10 * sin(t * 17) + 0.75 * io_(t, SRYV - 0.22, SRYV)
        Y_.add(naklejka(cu, 0.10 * sin(t * 26)), M @ T_(0, -0.0016, H_ * 0.0555))
    elif m < 0.62:
        S = M @ T_(0, -0.0016, H_ * 0.0555)
        U = S @ T_(-0.30 * m, -0.34 * m, 0.10 * m - 1.05 * m * m) @ R_("y", -150 * m) @ R_("x", -190 * m)
        Y_.add(naklejka(0.95 + 0.4 * sin(m * 20), 0.12 * sin(t * 30)), U)
    # фонари проходят по пропуску
    f = 0.5 + 0.5 * sin(y / night.LY * 2 * pi)
    c0 = np.array([CX, y + YP, 1.05])
    Y_.light(c0 + [0.24, -0.34, 0.20], "ffdcb0", 1.15, 0.78 + 0.45 * f), Y_.light(c0 + [-0.30, -0.22, 0.06], "7ca4ff", 0.95, 0.42), Y_.light(c0 + [0.0, 0.30, 0.10], "ff7c68", 0.7, 0.25)
    kino.look(vin=0.36, con=0.15, sat=1.08, bloom=0.20)

    def telefon(c):
        c.drawRect(skia.Rect.MakeWH(390, 830), pt(sh=lin(0, 0, 0, 830, ["10183c", "070a1c"])))
        lab(c, "05:09", 195, 250, 118, BLACK(), pt("dcebff"))

    return [
        Far((Ul.init()["pl"], X, v, ((CX, y + 14, 2), 26.0)), soft=4.0, over=ov),
        lambda c: kapli(c, t, 260, 31, a=0.9),
        pered_(t, y, v, rul=3 * sin(t * 4), dv=p17_dv(t), ekran=telefon),
        Near((D["pl"], Y_, v, (tuple(c0), 0.26)), S=1536, line=0.0014, key=211),
    ]


def p17_dv(t):
    """Щётки ходят: туда-обратно за 1,15 с."""
    u = (t - T0 + 0.55) % 1.15
    return 4 + 88 * (io_(u, 0.0, 0.40) - io_(u, 0.44, 0.86))


# ------------------------------------------------------------ название на стекле
OS = (430.0, 2520.0)  # вокруг чего ходит щётка


def ugol(t):
    """Щётка слева направо, потом обратно вниз за край."""
    return mix(-40.0, 47.0, io_(t, *DV))


def nazvanie(c, z=1.0, sv=1.0):
    """Неон «ДУХLESS»: белое и красное."""
    s = 205 * 910 / lwid("ДУХLESS", 205, BLACK())
    wd = lwid("ДУХ", s, BLACK()) - 34
    x0 = -(wd + lwid("LESS", s, BLACK())) / 2
    for bl, th_, a in ((64, 70, 0.62), (24, 26, 0.62), (8, 8, 0.70)):  # сияние
        c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(bl, bl), Color4f=skia.Color4f(1, 1, 1, a * sv), BlendMode=skia.BlendMode.kScreen))
        for w_, o, col in (("ДУХ", x0, "5c90ff"), ("LESS", x0 + wd, "ff1830")):
            p = pt(col)
            p.setStyle(skia.Paint.kStrokeAndFill_Style), p.setStrokeWidth(th_), p.setStrokeJoin(skia.Paint.kRound_Join)
            lab(c, w_, o, 0, s, BLACK(), p, 0)
        c.restore()
    for w_, o, col in (("ДУХ", x0, "0a1238"), ("LESS", x0 + wd, "2c0414")):
        lab(c, w_, o, 8, s, BLACK(), pt(col, 0.55 * sv, blur=5), 0)
    for w_, o, G_ in (("ДУХ", x0, ("ffffff", "dce8ff")), ("LESS", x0 + wd, ("ff4450", "e8142c"))):
        lab(c, w_, o, 0, s, BLACK(), pt(sh=lin(0, -90, 0, 90, [C(q, sv) for q in G_])), 0)


def s2(t):
    """Мокрое лобовое стекло; щётка проходит и открывает «ДУХLESS»."""
    init()
    k = cl((t - T1) / (DUR - T1))
    y = doroga(t)
    E = np.array([-7.2, y + 0.4, 1.35])
    v = (E, E + np.array([0.06, 1.0, 0.075]), 52, 0.8)
    X, ov = ulica(t, y, v, dozhd=1.0, seed=12, n=22, v0=9.0, skor=11.0)
    th = ugol(t)

    def steklo(c):
        a = lambda x, yy: math.degrees(math.atan2(x - OS[0], OS[1] - yy))
        vyt = lambda x, yy: a(x, yy) < th - 0.4 and math.hypot(x - OS[0], yy - OS[1]) > 640
        c.drawRect(skia.Rect.MakeWH(W, H), pt("0c1440", 0.16))
        kapli(c, t, 520, 37, bez=vyt, blik=("eaf2ff", "ffd8a8", "c8d8ff"))
        n = t - DV[1]
        # вытертое: название
        R = 3200
        P = [OS] + [(OS[0] + R * sin(rad_(q)), OS[1] - R * cos(rad_(q))) for q in np.linspace(-62, th, 40)]
        svet = 1.0
        for a_, b_, g_ in ((0.02, 0.05, 0.45), (0.10, 0.13, 0.62)):  # неон схватывается
            if a_ < t - DV[1] < b_:
                svet = g_
        c.save(), c.clipPath(poly(P), doAntiAlias=True)
        z = 1.0 + 0.030 * io_(k, 0.15, 1.0)
        c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(16, 44), Color4f=skia.Color4f(1, 1, 1, 0.42 * svet)))  # отсвет на мокрой дороге
        c.translate(540, 1390), c.scale(z * 0.96, -2.1)
        nazvanie(c, sv=svet)
        c.restore()
        c.save(), c.translate(540, 700), c.scale(z, z)
        nazvanie(c, sv=svet)
        c.restore()
        j = io_(t, DV[1] - 0.02, DV[1] + 0.12)
        if j > 0.01:
            lab(c, "фильм 2012 года", 540, 872 + 14 * (1 - j), 50, BOLD(), pt("0a1030", 0.7 * j, blur=7)), lab(c, "фильм 2012 года", 540, 870 + 14 * (1 - j), 50, BOLD(), pt("e8f0ff", j))
        j = back(t, DV[1] + 0.03, DV[1] + 0.21, 1.4)  # плашка держится до конца почти секунду
        if j > 0.02 and os.environ.get("PLASHKA", "1") != "0":  # PLASHKA=0 — концовка без обещания второй части
            c.save(), c.translate(540, 990), c.scale(j, j)
            s_ = "ПРОДОЛЖЕНИЕ В ЧАСТИ 2"
            w_ = lwid(s_, 37, BLACK()) + 60
            c.drawPath(rr(-w_ / 2, -34, w_, 72, 18), pt("0a0c20", 0.55, blur=12)), c.drawPath(rr(-w_ / 2, -36, w_, 72, 18), pt(sh=lin(0, -44, 0, 40, ["ffe05c", "ffc02c"])))
            lab(c, s_, 0, 0, 37, BLACK(), pt("1a1a3c"))
            c.restore()
        c.restore()
        # редкие новые капли поверх
        if n > 0:
            q_ = rnd(77).random((120, 5))
            for u, w, r, o, e in q_:
                if n < 1.5 * o:
                    continue
                x, yy, R = 1080 * u, 1920 * w, 2 + 7 * r**3
                R *= min(1, (n - 1.5 * o) / 0.05)
                c.drawPath(ell(x, yy, R * 0.9, R), pt(sh=lin(x, yy - R, x, yy + R, [C("0a1230", 0.5), C("ffffff", 0.75)])))
        # щётка и вал воды перед ней
        if th < 46.5:
            c.save(), c.translate(*OS), c.rotate(th)
            c.drawRect(skia.Rect.MakeXYWH(10, -2700, 26, 2060), pt("dcecff", 0.50, blur=9)), c.drawRect(skia.Rect.MakeXYWH(9, -2700, 7, 2060), pt("ffffff", 0.75, blur=2))
            c.drawRect(skia.Rect.MakeXYWH(-7, -2700, 14, 2060), pt("05060e"))
            c.drawPath(poly([(-34, -2560), (-16, -2560), (-10, -640), (-46, -640)]), pt(sh=lin(-46, 0, -10, 0, ["2c3454", "0c0f20", "1c2240"], [0, 0.6, 1])))
            for q in (-2380, -1900, -1420, -940):
                c.drawPath(rr(-30, q, 30, 60, 8), pt("10142a"))
            c.restore()

    kino.look(vin=0.42, con=0.15, sat=1.08, bloom=0.22)
    return [Far((Ul.init()["pl"], X, v, ((CX, y + 14, 2), 26.0)), soft=9.0, dim=0.92, over=ov), steklo]


for f_ in (s1, s2):
    f_.build = init
SHOTS = [(s1, T0, None), (s2, T1, ("рывок", 0.0, 1.0, 0.14))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None
