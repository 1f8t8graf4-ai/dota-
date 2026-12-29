"""К1: договор, тонкая подпись, печать «УВОЛЕН»; лист поднимается, под ним три участка."""
from baza import *
import desk, stol, yaz

PW, PH = 21.0, 29.7
Z1 = 0.150  # верх листа
cm = lambda x, y: np.array([(x - PW / 2) * CM, (PH / 2 - y) * CM])
SX, SY = 11.2, 17.6  # где строка подписи, см от верха
HIT = at("уволят") + 0.16
CURL = (at("Смотри") + 0.05, at("под ней") + 0.55)
PAPR = mat2("ffffff", "f3f0ea", "9d98bd", "4a4468", "ffffff", "f6e6d8", tex=1, hiw=0, line=0.5)
PAPB = mat2("fdfaf4", "ebe5da", "9893b8", "4a4468", "ffffff", "f2dcc6", hiw=0, line=0.5)
EDGE = mat2("f4efe4", "d9d2c4", "8c86ac", "4a4468", "ffffff", "e8d0b8", hiw=0)
BALLP = lum("26399c")
CLIPM = mat2("eef2ff", "a8b2d8", "4c5690", "1a2048", "ffffff", "90a0dc", hard=0, hiw=1.0)
PRNT = lum("ffffff", tex=1, cut=1)
NEXT = lum("ffffff", tex=1)
SW, SH = 13.4, 4.5


def words(q, w, h, f, n=1):
    """Строка мелкого печатного текста нужной ширины."""
    return " ".join(q[:n])


TXT = [
    ("1. Предмет договора", 1),
    ("1.1. Банк выдаёт кредит на покупку трёх земельных участков под строительство жилого", 0),
    ("посёлка, а Заёмщик обязуется вернуть его в срок вместе с процентами.", 0),
    ("1.2. Участки: № 1 — поле, № 2 — ферма, № 3 — территория бывшей воинской части.", 0),
    ("2. Ответственность", 1),
    ("2.1. Участки проверил и за решение о выдаче кредита лично отвечает начальник", 0),
    ("кредитного отдела. Его подпись ниже подтверждает, что проверка проведена.", 0),
]


def page(c):
    """Договор как настоящий: шапка банка, номер, пункты, реквизиты, печать, фактура бумаги."""
    ink = "23263f"
    f, fb, fs, fm = kit.SERIF(), kit.SERIF(True), kit.SANS(True), kit.SANS()
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt(sh=lin(0, 0, PW, PH, ["fdfcf8", "f3efe6"])))
    q = rnd(3)
    for _ in range(900):  # волокна
        x, y, a, l = q.uniform(0, PW), q.uniform(0, PH), q.uniform(0, pi), q.uniform(0.08, 0.35)
        c.drawLine(x, y, x + l * cos(a), y + l * sin(a), pt("b9ab98" if q.random() < 0.6 else "ffffff", 0.20, 0.018))
    # шапка
    c.drawPath(poly([(2.0, 2.05), (2.62, 1.43), (3.24, 2.05), (2.62, 2.67)]), pt("24428c"))
    c.drawPath(poly([(2.35, 2.05), (2.62, 1.78), (2.89, 2.05), (2.62, 2.32)]), pt("fdfcf8"))
    lab(c, "БАНК «МЕГАПОЛИС»", 3.6, 1.86, 0.44, fs, pt("24428c"), 0)
    lab(c, "Кредитный отдел", 3.6, 2.46, 0.26, fm, pt("24428c", 0.85), 0)
    lab(c, "Экземпляр банка", PW - 1.9, 1.86, 0.26, fm, pt(ink, 0.7), 1)
    lab(c, "Лист 1 из 2", PW - 1.9, 2.46, 0.26, fm, pt(ink, 0.7), 1)
    c.drawLine(1.9, 3.15, PW - 1.9, 3.15, pt("24428c", 1, 0.045))
    c.drawLine(1.9, 3.24, PW - 1.9, 3.24, pt("24428c", 0.7, 0.02))
    lab(c, "КРЕДИТНЫЙ ДОГОВОР", PW / 2, 4.65, 0.98, fb, pt(ink))
    lab(c, "Сумма кредита", 1.9, 6.25, 0.34, f, pt(ink), 0)
    lab(c, "24 000 000 €", PW - 1.9, 6.22, 0.74, fs, pt(ink), 1)
    c.drawLine(1.9, 6.95, PW - 1.9, 6.95, pt(ink, 0.55, 0.025))
    y = 8.0
    for s, hd in TXT:
        if hd:
            y += 0.12
        g = fb if hd else f
        h = 0.30 if hd else 0.255
        w = lwid(s, h, g)
        if not hd and w > 13:
            h *= min(1.12, (PW - 3.8) / w)
        lab(c, s, 1.9, y, h, g, pt(ink, 1 if hd else 0.92), 0)
        y += 0.80 if hd else 0.72
    # реквизиты и подпись
    lab(c, "Начальник", 1.9, SY - 0.86, 0.30, f, pt(ink), 0)
    lab(c, "кредитного отдела", 1.9, SY - 0.34, 0.30, f, pt(ink), 0)
    c.drawLine(7.4, SY, 15.6, SY, pt(ink, 0.95, 0.035))
    lab(c, "подпись", 11.5, SY + 0.36, 0.20, f, pt(ink, 0.75))
    # синяя печать банка
    c.save()
    c.translate(16.9, SY + 0.55)
    c.rotate(-9)
    b = "3a55b4"
    for r, w in ((1.92, 0.075), (1.76, 0.03), (1.12, 0.035)):
        c.drawCircle(0, 0, r, pt(b, 0.72, w))
    s = yaz.T("БАНК «МЕГАПОЛИС» · КРЕДИТНЫЙ ОТДЕЛ · ")
    fn = kit.font(fs, 100)
    k = 0.30 / abs(fn.getMetrics().fCapHeight)
    tw = fn.measureText(s) * k
    a = -90.0
    for ch in s:
        w = fn.measureText(ch) * k * (2 * pi * 1.44) / tw
        c.save()
        c.rotate(a + math.degrees(w / 2 / 1.44) + 90)
        c.translate(0, -1.44 + 0.15)
        c.scale(k, k)
        c.drawString(ch, -fn.measureText(ch) / 2, 0, fn, pt(b, 0.80))
        c.restore()
        a += math.degrees(w / 1.44)
    c.drawPath(poly([(-0.62, 0), (0, -0.62), (0.62, 0), (0, 0.62)]), pt(b, 0.75))
    c.drawPath(poly([(-0.27, 0), (0, -0.27), (0.27, 0), (0, 0.27)]), pt("faf7f0"))
    c.restore()
    c.save()  # непропечатанные места
    for _ in range(70):
        a, r = q.uniform(0, 2 * pi), q.uniform(0.9, 1.95)
        c.drawCircle(16.9 + r * cos(a), SY + 0.55 + r * sin(a), q.uniform(0.015, 0.05), pt("faf7f0", 0.9))
    c.restore()
    lab(c, "Дата: «___» ____________ г.", 1.9, SY + 3.1, 0.27, f, pt(ink, 0.85), 0)
    for i in range(7):
        s = ("Приложение: план трёх участков, расчёт платежей, заключение кредитного отдела.", "Договор составлен в двух экземплярах, по одному для каждой стороны.", "Заёмщик подтверждает, что с условиями договора ознакомлен и согласен.", "Все изменения действительны, только если подписаны обеими сторонами.", "Споры решаются переговорами, а если договориться не удалось, — в суде.", "Договор вступает в силу со дня подписания.", "Телефон кредитного отдела указан на обороте.")[i]
        lab(c, s, 1.9, SY + 4.5 + i * 0.70, 0.235, f, pt(ink, 0.8), 0)
    # загиб от папки и лёгкая тень по краю
    c.drawRect(skia.Rect.MakeXYWH(0, PH / 2 - 0.02, PW, 0.05), pt("8c84a8", 0.16))
    c.drawRect(skia.Rect.MakeXYWH(0, PH / 2 + 0.03, PW, 0.05), pt("ffffff", 0.7))


def fired(c):
    """Оттиск резиновой печати: рамка, слово, неровная краска."""
    r = "d5202e"
    c.drawPath(rr(0.16, 0.16, SW - 0.32, SH - 0.32, 0.42), pt("fdf3ea"))
    c.drawPath(rr(0.24, 0.24, SW - 0.48, SH - 0.48, 0.38), pt(r, 1, 0.34))
    c.drawPath(rr(0.62, 0.62, SW - 1.24, SH - 1.24, 0.20), pt(r, 1, 0.09))
    s = "УВОЛЕН"
    h = min(2.35, 2.35 * (SW - 2.0) / lwid(s, 2.35, BLACK()))
    lab(c, s, SW / 2, SH / 2, h, BLACK(), pt(r))
    q = rnd(12)
    for _ in range(420):
        x, y, k = q.uniform(0.2, SW - 0.2), q.uniform(0.2, SH - 0.2), q.uniform(0.010, 0.042)
        c.drawPath(ell(x, y, k * q.uniform(1, 2.6), k), pt("fdf3ea", 0.9))


# подпись шариковой ручкой: петля, волна, хвост (см, вверх +)
SIG = [(0.00, 0.10), (0.16, 0.62), (0.44, 1.18), (0.66, 1.34), (0.70, 0.98), (0.50, 0.30), (0.30, -0.16), (0.24, 0.02), (0.52, 0.52), (0.92, 0.86), (1.06, 0.66), (0.92, 0.22), (1.04, 0.10), (1.30, 0.44), (1.44, 0.40), (1.40, 0.10), (1.56, 0.12), (1.76, 0.38), (1.84, 0.14), (2.00, 0.12), (2.18, 0.34), (2.28, 0.12), (2.46, 0.14), (2.66, 0.30), (2.80, 0.14), (3.20, 0.20), (3.80, 0.42), (4.28, 0.72), (4.20, 0.82), (3.70, 0.44), (2.60, -0.08), (1.40, -0.34), (0.94, -0.40), (1.40, -0.38), (2.90, -0.16), (4.70, 0.14)]


def curl(V, N, yc, r):
    """Нижний край листа поднимается и закатывается вверх: yc — где сгиб."""
    y, z = V[:, 1].copy(), V[:, 2].copy()
    a = np.maximum(yc - y, 0) / r
    W_, M = V.copy(), N.copy()
    on = a > 0
    fl = a > pi
    s, c_ = np.sin(np.minimum(a, pi)), np.cos(np.minimum(a, pi))
    # середина листа на окружности радиуса r, толщина dz откладывается внутрь
    dz = z - Z1
    yy = np.where(fl, yc + (a - pi) * r, yc - (r - dz) * s)
    zz = np.where(fl, Z1 + 2 * r - dz, Z1 + r - (r - dz) * c_)
    W_[on, 1], W_[on, 2] = yy[on], zz[on]
    ny, nz = N[:, 1], N[:, 2]
    c1, s1 = np.where(fl, -1.0, c_), np.where(fl, 0.0, s)
    M[on, 1], M[on, 2] = (ny * c1 + nz * s1)[on], (nz * c1 - ny * s1)[on]
    return W_, M


def sheetgrid(m, w, h, z, uv=None, ny=90, nx=1, up=1):
    """Лист мелкими полосками поперёк, чтобы гнулся. uv — (x0, y0, k) рисунка."""
    x, y = np.meshgrid(np.linspace(-w / 2, w / 2, nx + 1), np.linspace(-h / 2, h / 2, ny + 1))
    V = np.stack([x.ravel(), y.ravel(), np.full(x.size, z)], 1)
    a = (np.arange(ny)[:, None] * (nx + 1) + np.arange(nx)).ravel()
    T = np.concatenate([np.stack([a, a + 1, a + nx + 2], 1), np.stack([a, a + nx + 2, a + nx + 1], 1)])
    U = np.full((len(V), 2), -1.0) if uv is None else np.stack([uv[0] + (V[:, 0] / w + 0.5) * uv[1], uv[2] + (0.5 - V[:, 1] / h) * uv[3]], 1)
    return dict(V=V, N=np.tile([0, 0, float(up)], (len(V), 1)), U=U, T=T.astype("i4"), G=np.full(len(T), m), O=np.ones(len(T)))


def moved(g, M):
    A = M[:3, :3]
    N = g["N"] @ np.linalg.inv(A)
    return dict(g, V=g["V"] @ A.T + M[:3, 3], N=N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9))


_D = {}


def init():
    if _D:
        return _D
    D = _D
    tx = Tex(4096, 8192)
    tx.add("page", PW, PH, page, 180)
    tx.add("fired", SW, SH, fired, 130)
    import r02

    im = r02.still()  # первый кадр участков: в него въезжает камера
    h, w = im.shape[:2]
    tx.add("next", w, h, lambda c: c.drawImage(pic(im), 0, 0), 1.0)
    b = kto("shef")  # тот же договор позже: шеф стучит пальцем по подписи
    old, b.look["tk"] = b.look.get("tk"), 1.0
    b.tex(tx)
    b.look.pop("tk") if old is None else b.look.update(tk=old)
    m = kto("max", 0)
    m.look["tk"] = 1.0
    m.tex(tx)
    D["tx"] = tx
    w, h = PW * CM, PH * CM
    x, y, k, _, _ = tx.r["page"]
    D["page"] = sheetgrid(PAPR, w, h, Z1, (x, PW * k, y, PH * k))
    D["back"] = sheetgrid(PAPB, w, h, Z1 - 0.012, None, up=-1)
    x, y = cm(8.6, SY - 0.10)
    D["ink"] = desk.Ink([(a * CM + x, b * CM + y) for a, b in SIG], 0.0135, BALLP, Z1 + 0.003)
    x, y, k, _, _ = tx.r["fired"]
    D["print"] = moved(sheetgrid(PRNT, SW * CM, SH * CM, 0, (x, SW * k, y, SH * k), ny=24), T_(*cm(10.5, 10.9), Z1 + 0.006) @ R_("z", 7))
    g = Geo()  # стопка под листом
    for i, (a, dx, dy) in enumerate(((1.6, 0.05, -0.05), (-0.8, -0.05, 0.03))):
        g.box((dx, dy, 0.03 + i * 0.035), (w, h, 0.03), EDGE, R_("z", a))
    g.box((0, 0, 0.10), (w, h, 0.03), EDGE)
    D["pile"] = g.done()
    g = Geo()  # второй лист: план участков во весь лист
    nh = PH - 0.9
    nw = nh * 9 / 16
    D["nw"], D["nh"] = nw * CM, nh * CM
    q = tx.full("next")
    g.face([(-w / 2, -h / 2, 0.128), (w / 2, -h / 2, 0.128), (w / 2, h / 2, 0.128), (-w / 2, h / 2, 0.128)], PAPB)
    g.face([(-nw * CM / 2, -nh * CM / 2, 0.131), (nw * CM / 2, -nh * CM / 2, 0.131), (nw * CM / 2, nh * CM / 2, 0.131), (-nw * CM / 2, nh * CM / 2, 0.131)], NEXT, q)
    D["next"] = g.done()
    # печать: подошва по размеру оттиска
    g = Geo()
    a, b = SW * CM, SH * CM
    g.box((0, 0, 0.09), (a * 0.99, b * 0.98, 0.18), stol.RUB, ch=0.04)
    g.box((0, 0, 0.27), (a * 1.035, b * 1.07, 0.09), stol.BRASS, ch=0.03)
    g.box((0, 0, 0.56), (a * 1.03, b * 1.06, 0.56), stol.WOODH, ch=0.13)
    g.lathe([(0.62, 0.82), (0.66, 0.94), (0.50, 1.04), (0.36, 1.12)], stol.BRASS, None, 40)
    g.lathe([(0.36, 1.10), (0.29, 1.5), (0.38, 2.1), (0.62, 2.7), (0.72, 3.15), (0.60, 3.6), (0.30, 3.84), (0, 3.90)], stol.WOODH, None, 40)
    D["stamp"] = g.done()
    # скрепка сверху
    g = Geo()
    x, y = cm(3.4, 0.55)
    P = [(0.0, -0.30), (0.0, 0.32), (0.09, 0.44), (0.20, 0.32), (0.20, -0.34), (0.12, -0.46), (0.02, -0.46)]
    g.tube([(x + a, y + b * 1.1, Z1 + 0.022) for a, b in desk.smooth(P, 6)], 0.018, CLIPM, 8)
    D["clip"] = g.done()
    # рука с ручкой
    p = Poza(m)
    p.spine(14, 0, 0)
    p.arm("R", w=(0.16, 0.40, 0.80), el=(0.9, -0.5, -0.4), hand="pen", dir_=(-0.55, 0.72, -0.34), palm=(-0.55, -0.24, -0.78))
    g = m.only(m.mesh(tx, p), ONLY("R"), "R")
    a, b = tip(m, "R", 1), tip(m, "R", 2)
    c = (a + b) / 2
    d = unit(joint(m, "R", 2, 1) + np.array([0, 0, 0.012]) - c)
    o = c - d * 0.034
    D["hand"] = moved(g, S_(MT_) @ T_(*-o))
    D["pen"] = moved(pen(), S_(MT_) @ frameM(d, (0, 0, 1), (0, 0, 0)))
    gt, gp = stol.walnut()
    sky = grad([(0, "0c1a4c"), (0.5, "1f3a80"), (1, "3c62b0")])
    D["pl"] = Place(tx.done(), gt, gp, sky, (180.0, 90.0, 0.02), L=(-0.50, 0.46, 0.74), fog=(30, 48, 104, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.25, hgt=8.0, dark=0.42)
    D["pl"].tn = np.array([0.93, 0.90, 0.95])
    return D


LOOK = cm(10.4, 12.9)
SIGN = cm(10.9, SY - 0.45)


def s1(t):
    D = init()
    X = Heap()
    X.light((-3.6, 4.6, 6.5), "ffdca8", 24.0, 0.30, (0.42, -0.50, -0.76), 0.0)
    X.light((1.0, -1.0, 10.0), "fff0d8", 22.0, 0.10)
    X.add(D["pile"])
    u = io_(t, *CURL)
    h = PH * CM
    r = 0.62 + 0.5 * u
    yc = -h / 2 - 0.02 + (h + 5.5) * u ** 1.35
    if t > CURL[0] - 0.02:
        X.add(D["next"])
    k = cl((t + 0.42) / (HIT - 0.12 + 0.42)) ** 0.9
    ink = D["ink"].geo(1.0 if t > HIT - 0.12 else k)
    L = [D["page"], D["back"], ink] + ([D["print"]] if t >= HIT else [])
    for g in L:
        if u > 0:
            v, n = curl(g["V"], g["N"], yc, r)
            X.add(dict(g, V=v, N=n))
        else:
            X.add(g)
    if u <= 0:
        X.add(D["clip"])
    # рука дописывает и уходит
    if t < HIT + 0.35:
        o = in_(t, HIT - 0.12, HIT + 0.26, 1.6)
        a = D["ink"].at(min(k, 1.0))
        M = T_(a[0] + 7.5 * o, a[1] - 6.5 * o, Z1 + 0.004 + 1.4 * o)
        X.add(D["hand"], M).add(D["pen"], M)
    # печать падает
    n = t - HIT
    x, y = cm(10.5, 10.9)
    z = 11.0 * (1 - in_(t, HIT - 0.26, HIT, 2.2)) if n < 0 else 13.0 * in_(t, HIT + 0.16, HIT + 0.52, 1.8)
    if t > HIT - 0.26 and z < 12.6:
        X.add(D["stamp"], T_(x + 0.10 * z, y + 0.10 * z, Z1 + 0.012 + z) @ R_("z", 7 + 1.4 * z) @ R_("x", 1.6 * z))
    if 0 <= n < 0.5:  # брызги краски
        q = rnd(8)
        for i in range(46):
            a, v, r_ = q.uniform(0, 2 * pi), q.uniform(3, 11), q.uniform(0.012, 0.05)
            p = np.array([x + 2.2 * cos(a) + v * n * cos(a), y + 0.75 * sin(a) + v * n * sin(a), Z1 + 0.05 + q.uniform(3, 8) * n - 22 * n * n])
            if p[2] > Z1:
                X.ball(stol.DROP, p, r_ * (1 - n))
    # камера: лист целиком → к подписи → сквозь поднятый лист в участки
    S1, S2 = at("за эту") - 0.05, to("за эту подпись")
    a1 = np.array([*LOOK, 0.0])
    K = [
        (0.0, a1 + [0.25, -3.6, 7.6], a1 + [0.0, 0.0, 0.0], 44, -2.0),
        (S1, a1 + [0.12, -3.3, 7.1], a1 + [0.0, 0.0, 0.0], 44, -1.4),
        (S2, np.array([SIGN[0] + 0.05, SIGN[1] - 2.0, 4.35]), np.array([SIGN[0], SIGN[1] - 0.02, 0.0]), 44, 0.0),
    ]
    E, a, f, ro = cam(t, K)
    v = io_(t, CURL[0] + 0.02, NX)
    if v > 0:  # второй лист ровно во весь кадр
        d = D["nw"] / 2 / math.tan(rad_(22))
        E2, a2 = np.array([0, -0.001, 0.131 + d]), np.array([0, 0, 0.131])
        E, a = vlerp(E, E2, v), vlerp(a, a2, v)
    sh = shake(t, [(HIT, 0.10, 4.0)])
    pl = D["pl"]
    return pl, X, (np.asarray(E) + sh * 0.5, np.asarray(a) + sh, f, ro * (1 - v)), ((0, 0, 0), 11.0), None


NX = at("под ней") + 0.42  # здесь начинаются живые участки
s1.build = init
SHOTS = [(s1, 0.0, None)]
DUR = NX
