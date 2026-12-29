"""«Тебе двадцать девять, ты зарабатываешь полмиллиона евро в год»: башня «Мегаполис», окна загораются этаж за этажом, сумма растёт.
За окнами не комнаты с человечками, а свет: шторы, жалюзи, лампы, закат в стекле."""
from forma import *
import t04, r03, towers as TW, mixkit as K_, night, kino, gorod7
from r03 import Calm

T2 = at("Тебе двадцать") - 0.06
T3 = at("а шеф") - 0.05
P29 = at("двадцать девять") - 0.10
P500, PGOD = at("полмиллиона") + 0.05, at("в год")
BX, BY, BW, BD, BH, FL_ = TW.BX, TW.BY, TW.BW, TW.BD, TW.BH, TW.FL_
OKN = lum("ffffff", 0.10, tex=1)
ZNAK = lum("ffc85a", 0.42, tex=1)
_D = {}
NR = 14  # разных этажей каждого вида


def etazh(seed, lit):
    """Один этаж фасада, 40 на 3,6 м: шестнадцать окон."""

    def f(c):
        q = rnd(seed + 900 * lit)
        c.drawRect(skia.Rect.MakeWH(40, 3.6), pt("0c1230"))
        for i in range(16):
            x, w = i * 2.5 + 0.05, 2.4
            on = q.random() < (0.90 if lit else 0.10)
            warm = q.random() < 0.74
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(x, 0.30, w, 3.0))
            if on:
                a = (("fff0c4", "ffc974", "c8703c") if warm else ("eef8ff", "a8d0ff", "5a7cc8"))
                e = q.uniform(0.62, 1.0)
                c.drawRect(skia.Rect.MakeXYWH(x, 0.3, w, 3.0), pt(sh=lin(0, 0.3, 0, 3.3, [cmix(v, "141a44", 1 - e) for v in a], [0, 0.45, 1])))
                c.drawPath(ell(x + w * q.uniform(0.3, 0.7), 0.35, 1.3, 0.55), pt("fffbe8" if warm else "ffffff", 0.75 * e, blur=0.22))  # лампа под потолком
                k = q.random()
                if k < 0.42:  # шторы по краям
                    for s in (0, 1):
                        L = q.uniform(0.35, 0.95)
                        for j in range(6):
                            xx = x + (j * L / 6 if s == 0 else w - (j + 1) * L / 6)
                            c.drawRect(skia.Rect.MakeXYWH(xx, 0.3, L / 6 + 0.01, 3.0), pt(sh=lin(xx, 0, xx + L / 6, 0, ["b05a34", "6a2c28"] if warm else ["4a68b4", "26386c"]), a=0.85))
                elif k < 0.70:  # жалюзи до середины
                    H = q.uniform(0.6, 2.8)
                    for j in range(int(H / 0.17)):
                        c.drawRect(skia.Rect.MakeXYWH(x, 0.32 + j * 0.17, w, 0.10), pt("a86a3c" if warm else "4c70b8", 0.62))
                elif k < 0.86:  # настольная лампа внизу
                    xx = x + w * q.uniform(0.25, 0.75)
                    c.drawPath(ell(xx, 2.7, 0.75, 0.5), pt("fff4cc", 0.9, blur=0.2)), c.drawPath(poly([(xx - 0.30, 2.62), (xx + 0.30, 2.62), (xx + 0.18, 2.28), (xx - 0.18, 2.28)]), pt("ff9a4a"))
                c.drawRect(skia.Rect.MakeXYWH(x, 2.4, w, 0.9), pt(sh=lin(0, 2.4, 0, 3.3, ["140c2800", "140c28"]), a=0.55) if False else pt("140c28", 0.16))
            else:
                c.drawRect(skia.Rect.MakeXYWH(x, 0.3, w, 3.0), pt(sh=lin(0, 0.3, 0, 3.3, ["33407e", "4a3f80", "2a2c62"])))
                c.drawPath(poly([(x + 0.3, 3.3), (x + 1.0, 3.3), (x + 2.1, 0.3), (x + 1.4, 0.3)]), pt("ff9a8a", 0.13)), c.drawPath(poly([(x + 1.25, 3.3), (x + 1.45, 3.3), (x + 2.5, 0.3), (x + 2.3, 0.3)]), pt("b8c8ff", 0.14))
                if q.random() < 0.30:
                    c.drawPath(ell(x + w / 2, 1.2, 0.9, 0.5), pt("ffb870", 0.30, blur=0.3))
            c.restore()
            c.drawRect(skia.Rect.MakeXYWH(x + 1.16, 0.3, 0.08, 3.0), pt("0c1230", 0.9))
            c.drawRect(skia.Rect.MakeXYWH(x, 0.3, w, 0.05), pt("ffffff", 0.35))

    return f


def bez(d, m):
    """Убрать из вещи грани краски m."""
    k = np.asarray(d["G"]) != m
    e = dict(d)
    e["T"], e["G"] = d["T"][k], np.asarray(d["G"])[k]
    if len(np.atleast_1d(d.get("O", []))) == len(k):
        e["O"] = np.asarray(d["O"])[k]
    return e


def init():
    if _D:
        return _D
    D = _D
    tx = Tex(4096, 4096)
    for i in range(NR):
        tx.add(f"da{i}", 40, 3.6, etazh(i, 1), 50), tx.add(f"net{i}", 40, 3.6, etazh(i, 0), 50)
    tx.add("goldg", 4, 40, lambda c: c.drawRect(skia.Rect.MakeLTRB(-1, -1, 5, 41), pt(sh=lin(0, 0, 0, 40, ["fff4c0", "ffd66a", "ffae38", "f07c28"], [0, 0.35, 0.7, 1]))), 12)
    D["tx"] = tx
    TW._T.clear()
    G0, TW.Geo = TW.Geo, Calm
    try:
        T = TW.init(tx)
    finally:
        TW.Geo = G0
    for k in ("tower", "near"):
        D[k] = bez(T[k], TW.ROOMG)
    D["name"] = T["name"]
    for s, h, dep in (("29", 17.5, 2.4), ("100 000 €", 5.1, 1.5), ("300 000 €", 5.1, 1.5), ("500 000 €", 5.1, 1.5), ("В ГОД", 3.4, 1.0), ("МАЛО", 9.6, 2.0)):
        D["з", s] = TW.sign3(tx, s, h, dep, None, 0.05 if s == "В ГОД" else -0.01)
        D["з", s]["G"] = np.where(np.asarray(D["з", s]["G"]) == TW.NUMF, ZNAK, D["з", s]["G"])
    # соседние башни и бока: этажи без перемен
    g = Geo()
    q = rnd(4)

    def fasad(x0, y0, w, d, h, z0=7.2):
        for (ox, oy), (ax, ay), L in (((x0, y0), (1, 0), w), ((x0 + w, y0), (0, 1), d), ((x0, y0 + d), (0, -1), d)):
            for j in range(int(z0 / FL_), int(h / FL_)):
                n = f"{'da' if q.random() < 0.42 else 'net'}{int(q.integers(NR))}"
                u0 = 2.5 * int(q.integers(0, max(1, int((40 - L) / 2.5) + 1)))
                quad(g, (ox, oy, j * FL_), (ax, ay, 0), (0, 0, 1), L, FL_, OKN, tx.uv(n, (u0, 3.6), (u0 + L, 3.6), (u0 + L, 0), (u0, 0)))

    fasad(BX - 66, BY + 8, 30, 30, 219.6), fasad(BX + 46, BY - 22, 30, 30, 198.0), fasad(BX + 10, BY + 78, 30, 30, 244.8)
    x0, y0 = BX - BW / 2, BY
    for (ox, oy), (ax, ay), L in (((x0 + BW, y0), (0, 1), BD), ((x0, y0 + BD), (0, -1), BD)):
        for j in range(2, 46):
            quad(g, (ox, oy, j * FL_), (ax, ay, 0), (0, 0, 1), L, FL_, OKN, tx.uv(f"{'da' if q.random() < 0.5 else 'net'}{int(q.integers(NR))}", (0, 3.6), (L, 3.6), (L, 0), (0, 0)))
    D["окна"] = g.done()
    d = night.street()
    p = Place.__new__(Place)
    p.__dict__.update(d["pl"].__dict__)
    D["pl"], D["вид"] = p, int(q.integers(9))
    # рисунки улицы и башни — на одном листе: башня берёт свой, улица свой
    a, b = d["pl"].TX, tx.done()
    W_ = max(a.shape[1], b.shape[1])
    ha = a.shape[0]
    TX = np.zeros((ha + b.shape[0], W_, a.shape[2]), "u1")
    TX[:ha, : a.shape[1]], TX[ha:, : b.shape[1]] = a, b
    p.TX = TX
    for e in [D["tower"], D["near"], D["name"][0], D["окна"], *[v for k, v in D.items() if isinstance(k, tuple)]]:
        U = np.array(e["U"], "f8")
        U[U[:, 0] >= 0, 1] += ha
        e["U"] = U
    D["ha"] = ha
    im, skp = gorod7.moskva(6.0, False)
    p.SK, p.sk = im, np.array(skp, "f8") + [0, 9.0, 0]
    p.tn = np.array([0.94, 0.90, 1.06, 1.0, 0.6])
    return D


def front(X, t):
    """Главный фасад: свет поднимается этаж за этажом."""
    D = _D
    g = Geo()
    x0 = BX - BW / 2
    top = mix(9.0, 47.0, io_(t, P500 - 1.0, P500 + 0.30))
    q = rnd(21)
    for j in range(2, 46):
        r = q.random()
        n = int(q.integers(NR))
        on = j < top + 3 * (r - 0.5) or r < 0.16
        quad(g, (x0, BY - 0.0, j * FL_), (1, 0, 0), (0, 0, 1), BW, FL_, OKN, D["tx"].uv(f"{'da' if on else 'net'}{n}", (0, 3.6), (40, 3.6), (40, 0), (0, 0)))
    d = g.done()
    U = np.array(d["U"], "f8")
    U[:, 1] += D["ha"]
    d["U"] = U
    X.add(d)


VST, DLV = 300.0, 1.20  # «и тебе мало»: вставка на шкале сцен
MAL = 0.26  # «МАЛО» ударило


def s1(t):
    m = -1.0  # секунда вставки
    if t >= VST:
        m, t = t - VST, T3 + 0.6 * (t - VST)
    D = init()
    X = Heap()
    K_.town(X)
    X.add(D["tower"]).add(D["near"]).add(D["окна"]).add(*D["name"])
    front(X, t)
    k = K_.pop(t, P29, 0.32)
    ux = in_(t, P500 - 0.46, P500 - 0.10, 1.8)  # число уезжает вбок, под титр не падает
    if k > 0 and ux < 1:
        X.add(D["з", "29"], T_(BX - 44 * ux, BY - 3.4 - 6 * (1 - k), TW.Z29 - 8.75) @ R_("y", -24 * ux))
    for s, a, b in (("100 000 €", P500 - 0.44, P500 - 0.28), ("300 000 €", P500 - 0.28, P500 - 0.10), ("500 000 €", P500 - 0.10, 1e9)):
        if a <= t < b:
            e = K_.pop(t, a, 0.30) if s[0] == "5" else 1.0
            X.add(D["з", s], sbit(m, 1) @ T_(BX, BY - 2.8 - 3 * (1 - e), TW.Z500) @ T_(0, 0, 2.5) @ S_(1.16 + 0.20 * (1 - e)) @ T_(0, 0, -2.5))
    k = K_.pop(t, PGOD, 0.3)
    if k > 0:
        X.add(D["з", "В ГОД"], sbit(m, -1) @ T_(BX, BY - 2.4 - 4 * (1 - k), TW.Z500 - 8.0) @ S_(1.35))
    if m > 0:  # слово прилетело из-под камеры и встало на место суммы
        f = in_(m, 0.02, MAL, 1.8)
        n = m - MAL
        z = 1 + 1.5 * (1 - f) + (0.07 * sin(n * 24) * exp(-n * 9) if n > 0 else 0)
        X.add(D["з", "МАЛО"], T_(BX, BY - 3.6 - 24 * (1 - f), TW.Z500 - 4.2 - 7 * (1 - f)) @ T_(0, 0, 4.8) @ R_("x", 16 * (1 - f)) @ S_(z) @ T_(0, 0, -4.8))
        X.light((BX, BY - 14, TW.Z500 - 2), "ffc060", 30.0, 0.6 * f)
    X.light((BX, BY - 16, TW.Z29), "ffc060", 34.0, 0.55), X.light((BX, BY - 14, TW.Z500 + 2), "ffc060", 28.0, 0.5 * io_(t, P500 - 0.1, P500 + 0.1))
    u = cl((t - T2) / (T3 - T2))
    KE = [(T2 - 0.1, (BX + 9.0, BY - 26, 66.0)), (P29 + 0.25, (BX + 5.0, BY - 36, 64.0)), (P500 - 0.60, (BX - 1.0, BY - 42, 66.0)), (P500 + 0.22, (BX - 4, BY - 47, TW.Z500 - 9)), (T3 + 0.05, (BX - 6.0, BY - 52, TW.Z500 - 13))]
    KA = [(T2 - 0.1, (BX + 1.0, BY, 76.0)), (P29 + 0.25, (BX, BY, 73.0)), (P500 - 0.60, (BX, BY, 78.0)), (P500 + 0.22, (BX, BY, TW.Z500 - 1.5)), (T3 + 0.05, (BX, BY, TW.Z500 - 0.5))]
    E, a = key(t, KE), key(t, KA)
    sh = shake(t, [(P29, 0.35, 5.0), (P500, 0.5, 5.0)])
    if m >= 0:
        sh = sh + shake(m, [(MAL, 0.55, 5.0)])
    kino.focus(E, (BX, BY - 2, E[2] + 8), near=60, far=60, rf=4, rn=4, k=0.4)
    kino.look(vin=0.34, con=0.20, sat=1.10)
    return D["pl"], X, (E + sh, a + sh, 60, key1(t, [(T2, 4), (P500, 2), (T3, 0)])), ((BX, BY, 84), 120.0), None


def sbit(m, s):
    """Сумму и «в год» сбило: отлетели вниз, кувыркаясь."""
    n = m - MAL + 0.03
    if n <= 0:
        return np.eye(4)
    c = T_(BX, BY, TW.Z500)
    return T_(s * 15 * n, -13 * n, -16 * n - 90 * n * n) @ c @ R_("y", s * 150 * n) @ R_("x", 210 * n) @ np.linalg.inv(c)


s1.build = init
SHOTS = [(s1, T2, None), (s1, VST, None)]
DUR = T3
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T2 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None
