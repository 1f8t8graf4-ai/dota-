"""«Завтра»: Вадим за стеклом — сумка — газ — вечерняя Москва — башня — два кабинета."""
from base import *
import car, cast, office
import moscow as M
import tower as T

Q = frames("b")


# ------------------------------------------------------------ окно машины
def street(c):
    """Ночная улица за спиной Вадима: слева тёплая витрина, справа дома и красные фонари машин."""
    c.drawRect(VIEW, pt(sh=lin(0, 0, 0, 1500, ["0a0f36", "141a56", "2c2a78", "4a2f7c"], [0, 0.35, 0.7, 1])))
    q = rnd(12)
    for i in range(6):
        x = 330 + i * 150
        w, h = q.uniform(130, 190), q.uniform(720, 1180)
        c.drawRect(skia.Rect.MakeXYWH(x, 1330 - h, w, h), pt(("12164a", "191c58", "221c56")[i % 3]))
        for yy in range(int(1330 - h) + 40, 1200, 62):
            for xx in range(int(x) + 16, int(x + w) - 26, 40):
                if q.random() < 0.30:
                    c.drawRect(skia.Rect.MakeXYWH(xx, yy, 24, 34), pt("ffbe5c" if q.random() < 0.75 else "7fb4f0", 0.95))
    # витрина
    c.drawRect(skia.Rect.MakeLTRB(-200, 120, 330, 1400), pt("1c1440"))
    for k in range(3):
        y0, y1 = 210 + 380 * k, 550 + 380 * k
        c.drawRect(skia.Rect.MakeLTRB(-200, y0, 292, y1), pt(sh=lin(0, y0, 292, y1, ["fff0b8", "ffc766", "f08a3c"])))
        for xx in (-30, 130):
            c.drawRect(skia.Rect.MakeLTRB(xx, y0, xx + 16, y1), pt("7a3a3c"))
    c.drawRect(skia.Rect.MakeLTRB(-200, 1300, W + 200, 1920), pt(sh=lin(0, 1300, 0, 1700, ["3a2560", "14103a"])))


BOK = [(250, 1010, 56, "ffc25a"), (330, 860, 34, "ffd98a"), (1000, 1000, 62, "ff4a52"), (886, 1060, 44, "ff6a4e"), (1052, 840, 36, "ff8a4a"), (930, 640, 30, "ffcf6a"), (1010, 470, 26, "7fc0ff"), (850, 420, 20, "ffe0a0")]


def rain(c, f, seed, n, col, a, L, y1=1400):
    """Косые штрихи дождя, подсвеченные витриной."""
    q = rnd(seed)
    for _ in range(n):
        x, y, v, s = q.uniform(-60, 1160), q.uniform(0, 1), q.uniform(46, 74), q.uniform(0.6, 1.2)
        yy = -160 + (y * (y1 + 160) + v * f) % (y1 + 160)
        c.drawLine(x - 0.10 * (yy - 700), yy, x - 0.10 * (yy + L * s - 700), yy + L * s, pt(col, a * s, 3.2 * s))


EDGE = [(-60, 1056), (300, 1046), (760, 1032), (1140, 1016)]  # верхний край опущенного стекла


def edge_y(x):
    return float(np.interp(x, [p[0] for p in EDGE], [p[1] for p in EDGE]))


def opening():
    return curve([(-160, 214), (180, 120), (640, 84), (1010, 104), (1150, 190), (1180, 700), (1160, 1322), (560, 1346), (-160, 1360)], True, 0.08)


def drops(c, f, seed=3, n=70, kick=0.0):
    """Капли на опущенном стекле."""
    q = rnd(seed)
    for i in range(n):
        x, u, r = q.uniform(-10, 1090), q.uniform(0, 1), q.uniform(4, 11) * (1.5 if i % 9 == 0 else 1)
        top = edge_y(x) + 24
        y = top + u * 290
        if i % 6 == 0:
            v = q.uniform(1.4, 3.0)
            y = top + (u * 290 + v * f) % 300
            c.drawPath(curve([(x + 2, max(top, y - 90)), (x + 3 * sin(y * 0.05), max(top, y - 40)), (x, y)]), pt("cfe6ff", 0.25, r * 1.1))
        y += kick * 5 * (1 if i % 2 else -1)
        c.drawPath(ell(x + r * 0.15, y + r * 0.3, r, r * 1.18), pt("070a24", 0.45))
        c.drawPath(ell(x, y, r, r * 1.15), pt(sh=lin(x, y - r, x, y + r, [C("4a62b8", 0.45), C("ffe3b0", 0.85)])))
        c.drawPath(ell(x - r * 0.32, y - r * 0.42, r * 0.28), pt("ffffff", 0.95))


def door(c):
    """Рамка окна и дверь изнутри: тёмная кожа, строчка, подлокотник."""
    O = skia.Path()
    O.addRect(skia.Rect.MakeLTRB(-200, -200, W + 200, H + 200))
    P = skia.Op(O, opening(), skia.PathOp.kDifference_PathOp)
    c.drawPath(P, pt(sh=lin(0, 0, 0, H, ["0b0d24", "12143a", "1c1c4c", "0e0f2c"], [0, 0.5, 0.74, 1])))
    c.drawPath(opening(), pt("04051a", 1, 34))
    c.drawPath(cast.lock([(-60, 178), (180, 130), (640, 94), (1010, 114), (1120, 176)], 7, 0.3, 0.3), pt("7f8fd8", 0.8))
    c.drawPath(cast.lock([(-60, 1366), (300, 1364), (760, 1352), (1140, 1334)], 9, 0.05, 0.5), pt("ffce8a", 0.75))
    c.drawPath(poly([(-60, 1400), (1140, 1372), (1140, 1470), (-60, 1510)]), pt("2a2b66", 0.55))
    for i in range(38):
        x = 6 + i * 29
        c.drawLine(x, 1536 - i * 1.1, x + 15, 1535 - i * 1.1, pt("ffb48a", 0.55, 4))
    obj(c, rr(-60, 1626, 900, 130, 56), lin(0, 1626, 0, 1756, ["3c3a78", "1a1a44"]), rim=[[(0, 1638), (780, 1638)]], rc="8f98e0", rw=5, ra=0.7)
    for i in range(3):
        obj(c, rr(180 + i * 160, 1660, 118, 46, 13), lin(0, 1660, 0, 1706, ["565a94", "2c2e66"]), rim=[[(192 + i * 160, 1667), (286 + i * 160, 1667)]], rw=4)


def glass(c, f):
    """Вадим хватается за край опущенного стекла: «Макс!»"""
    h = 4.0  # пальцы легли на стекло
    s = max(0, 1 - (f - h) / 9) if f >= h else 0
    dx, dy = 9 * s * sin(f * 2.6), 7 * s * sin(f * 3.1)
    near = out(f, -3, 8, 2)  # подался к окну
    z = 1.0 + 0.05 * io_(f, 0, Q["его"])
    with at(c, 540 + dx, 860 + dy, z):
        c.translate(-540, -860)
        im = blurred("street2", street, 17)
        with at(c, -40 - 0.10 * f, -20, 1.08):
            cover(c, im)
        for x, y, r, col in BOK:
            c.drawCircle(x - 0.22 * f, y, r, pt(col, 0.55, blur=2.5))
            c.drawCircle(x - 0.22 * f - r * 0.12, y - r * 0.12, r * 0.72, pt("fff0d0", 0.16, blur=3))
        rain(c, f, 5, 46, "ffe2b0", 0.34, 90)
        say = 0.62 * max(0, 1 - abs(f - 7) / 8.5) if f < 17 else 0
        bl = max(0, 1 - abs(f - 44) / 2.6)
        plea = io_(f, Q["твой"] - 2, Q["друг"])
        zz = mix(1.34, 1.50, near)
        x, y = 566, mix(724, 700, near) + 4 * sin(f * 0.10)
        tilt = -4 + 2.5 * plea
        with at(c, x, y, zz, tilt):
            cast.neck(c)
        with at(c, x, y, zz):
            cast.bust(c, 1.5 * sin(f * 0.10))
        with at(c, x, y, zz, tilt):
            cast.head(c, o=say, sad=mix(0.5, 1, plea), bi=mix(-11, -15, plea), bo=mix(-2, 3, plea), lid=mix(1.10, 0.98, plea) * (1 - bl), look=(-2, 1))
        k = back(f, 0.0, h, 1.0)
        # рука за стеклом
        hx, hy = 236, edge_y(236) + 170 * (1 - k)
        with at(c, hx, hy, 1.28, -3):
            cast.arm(c)
        # стекло: лёгкий цвет, отблески, капли, кромка
        G = curve(EDGE + [(1160, 1420), (-80, 1420)], True, 0.0)
        c.save()
        c.clipPath(opening(), skia.ClipOp.kIntersect, True)
        c.save()
        c.clipPath(G, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(-100, 980, 1200, 1440), pt(sh=lin(0, 1020, 0, 1360, [C("6f8fe0", 0.30), C("2a2f7a", 0.42)])))
        for a, w, al in ((470, 150, 0.16), (660, 46, 0.14), (900, 210, 0.10)):
            c.drawPath(poly([(a, 1000), (a + w, 1000), (a + w - 190, 1420), (a - 190, 1420)]), pt("d5e6ff", al))
        drops(c, f, kick=s * sin(f * 2.4))
        c.restore()
        c.drawPath(curve([(x_, y_ + 9) for x_, y_ in EDGE]), pt("0a1030", 0.55, 9))
        c.drawPath(curve(EDGE), pt("8fd0c8", 0.9, 11))
        c.drawPath(curve([(x_, y_ - 3) for x_, y_ in EDGE]), pt("f2fffb", 0.95, 4))
        c.restore()
        with at(c, hx, hy, 1.28 * (1 + 0.04 * s), -3):
            cast.fist(c)
        rain(c, f, 9, 14, "fff0d0", 0.30, 150)
        door(c)


# ------------------------------------------------------------ сумка за спиной
def money(c, f):
    """«Последние» — молния, «триста тысяч» — пачки, «за спиной» — отъезд: ты сидишь спиной к сумке."""
    p, y = Q["последние"], Q["лежат"]
    x_, y_, z = path([(Q["его"] - 6, 552, 1262, 1.62), (p + 8, 552, 1240, 1.56), (y - 2, 552, 1218, 1.50), (Q["спиной"] - 2, 540, 968, 1.03), (Q["спиной"] + 40, 540, 960, 1.0)], f)
    e = io_(f, Q["тебя"], Q["спиной"])
    im = blurred("street2", street, 17)
    with at(c, W / 2, H / 2, z):
        c.translate(-x_, -y_)
        car.cabin(c, f, im, (mix(-0.5, 0.35, e), mix(-0.5, 0.75, e)), e)
        put(c, "bench", 1400, 800, lambda q: (q.translate(160, -1300), car.bench(q)), -160, 1300, 1.0)
        with at(c, 552, 1196, 1.0):
            car.bag(c, f, p - 2, p + 15, p + 9, Q["триста"] + 1)


def pedal(c, f):
    """«Почему ты жмёшь на газ»."""
    z = 1.04 + 0.05 * io_(f, Q["так"], Q["москва"])
    with at(c, W / 2, H / 2, z):
        c.translate(-W / 2, -H / 2)
        car.gas(c, f, Q["почему"], Q["жмёшь"] - 1, Q["газ"] + 1)


# ------------------------------------------------------------ Москва, 2012
def avenue(c, f):
    """Машина уезжает, Вадим остаётся на дороге, камера поднимается над проспектом."""
    a = Q["москва"] - 6
    u = io_(f, a + 14, Q["тебе"] - 2)
    t = max(0, f - a)

    def man(c, e):
        z = 2.4
        if z - e.z < 1.2:
            return
        x, y = e(-1.05, 0, z)
        with at(c, x, y, e.s(z) * 1.80 / 720):
            car.stand(c, "fair", rim="ffb070", rim2="ff6a7a", pose="call", f=f)

    M.avenue(c, f, 0.74 * u, mix(-5.0, 4.4, io_(f, a, Q["тебе"] + 6)), 4.0 + 0.46 * t + 0.011 * t * t, man=man)
    rain(c, f, 5, 40, "cfd8ff", 0.26, 80, 1900)


# ------------------------------------------------------------ банк и кабинеты
TCAM = [
    (Q["тебе"] - 6, T.LVL["n29"] + 60, 1.62), (Q["в"] - 6, T.LVL["n29"] - 10, 1.70), (Q["ты2"] + 1, -1606, 0.97), (Q["полмиллиона"], -1604, 1.0),
    (Q["евро"] + 5, -1606, 1.04), (Q["из"] - 7, -1886, 6.54),
]


def bank(c, f):
    y, z = path(TCAM, f)
    T.bank(
        c, f, (y, z, 0.0), 0.0, 0.0, 0.0, 0.0,
        k01(f, Q["двадцать"] - 3, Q["двадцать"] + 15), k01(f, Q["полмиллиона"] - 1, Q["полмиллиона"] + 18),
        sign=k01(f, Q["банке"] + 3, Q["банке"] + 17),
    )


OCAM = [
    (Q["из"] - 3, 462, 1010, 1.44), (Q["видно"] - 2, 520, 950, 1.24), (Q["из2"] - 5, 572, 900, 1.10), (Q["шефа"] - 6, 1590, 900, 1.08), (Q["половину"] - 5, 1590, 880, 1.02), (Q["половину"] + 17, 1072, 850, 0.70), (Q["конец"], 1070, 850, 0.68),
]


def rooms(c, f):
    office.both(c, f, path(OCAM, f), back(f, Q["видно"] - 3, Q["видно"] + 12, 0.8), io_(f, Q["вторую"] - 5, Q["вторую"] + 12))


CUT = ((Q["его"], glass, money, 1, 0), (Q["так"], money, pedal, 0, 1), (Q["москва"], pedal, avenue, 0, -1), (Q["тебе"], avenue, bank, 0, -1))


def scene(c, f):
    for t, A, B, dx, dy in CUT:
        if f < t - 5:
            return A(c, f)
        if f < t + 4:
            return whip(c, f, t - 5, t + 4, A, B, dx, dy)
    t = Q["из"] - 3
    if f < t - 4:
        bank(c, f)
    else:
        bank(c, f) if f < t else None
        k = k01(f, t - 4, t)
        if k < 1:
            c.saveLayerAlpha(None, int(255 * k))
        rooms(c, f)
        if k < 1:
            c.restore()


BLUR = [(0, 6, 0.4, 8)] + [(t - 5, t + 4, 0.45, 16) for t, *_ in CUT] + [(Q["газ"] - 6, Q["газ"] + 6, 0.45, 8), (Q["евро"] + 5, Q["из"] - 6, 0.42, 14), (Q["из2"] - 5, Q["шефа"] - 5, 0.42, 10), (Q["половину"] - 5, Q["половину"] + 17, 0.42, 8)]
