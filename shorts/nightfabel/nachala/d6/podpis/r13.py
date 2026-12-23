"""К44–К46: звонит Юля → она за решёткой → снова три секунды, плита уходит вверх, ты бежишь на свет → лицо Макса и «ДУХLESS»."""
from listy import *
from listy import _K
import copy
import mixkit as MX
import night, rooms
import palata as PA
import musor as Mu
import n1, n2
import r02, r07, r08, r10, r12
from musor import F0, HW, ZC
from r08 import STEEL
from r10 import vin

T44 = r12.T44
PICK = at("Теперь ты ей") + 0.55  # ответил
T44b = at("Я в полиции") - 0.06
ASK = at("Заберёшь меня") - 0.10
T45 = at("У тебя снова") - 0.06
THREE = at("три секунды. Хватает") - 0.04
LIFT = at("секунды. Хватает") + 0.10  # плита пошла вверх
GO45 = at("Хватает одной") + 0.04  # рывок
T46 = at("Тебя зовут") - 0.06
NAME46 = at("Макс Андреев")
FILM = at("Это «Духless»") + 0.30
DUR = END + 0.90


# ------------------------------------------------------------ рисунки
def polart(c):
    w, h = 90, 20
    c.drawPath(rr(0, 0, w, h, 2.5), pt("2450b8"))
    c.drawPath(rr(1.2, 1.2, w - 2.4, h - 2.4, 1.8), pt("ffffff", 1, 0.7))
    lab(c, "ПОЛИЦИЯ", w / 2, h / 2, 12.4 * min(1, 78 / lwid("ПОЛИЦИЯ", 12.4, BLACK())), BLACK(), pt("ffffff"))


def draw13(tx):
    tx.add("polart", 90, 20, polart, 12)


V5.EXTRA5.append(draw13)


# ------------------------------------------------------------ звонок
def scr44(c, t):
    """Тот же телефон, теперь входящий от Юли; кнопка ответа дышит, потом разговор."""
    on = io_(t, 0, 1)
    c.save()
    c.scale(10, 10)
    r08.scr8("ЮЛЯ", "входящий вызов", "ffb52e", "Ю", True)(c)
    c.restore()


def s44a(t):
    """Телефон жужжит в разбитом стекле: «ЮЛЯ». Кнопка ответа нажимается сама — ты отвечаешь."""
    n = t - T44
    q = 7.80 + 0.03 * n
    b = (n % 0.95) < 0.62 and t < PICK
    j = (5.5 * sin(t * 170), 2.5 * sin(t * 131 + 1)) if b else (0.0, 0.0)
    k = io_(t, PICK - 0.12, PICK) * (1 - io_(t, PICK + 0.05, PICK + 0.2))

    def scr(c, _):
        w = 1 + 0.10 * abs(sin(n * 5.2)) * (t < PICK)
        c.save()
        c.scale(10, 10)
        r08.scr8("ЮЛЯ", "входящий вызов" if t < PICK else "00:0" + str(1 + int(max(0, t - PICK))), "ffb52e", "Ю", t < PICK)(c)
        if t < PICK:
            c.drawCircle(37.5 * 0.27, 54.6, 5.4 * w + 0.6, pt("34d058", 0.35, 0.8))
        c.restore()
        if k > 0:
            c.drawPaint(pt("34d058", 0.35 * k))

    return r12.old(n2.s2(q), 141, lambda c: r12.cave(c, 545, 900, 520, 840), scr=scr, jit=j)


# ------------------------------------------------------------ полиция
WG1 = mat2("b8c8a8", "8ca488", "3e5a60", "141e34", "ffffff", "a0b8a8", line=0, hiw=0)
WG2 = mat2("5a8478", "3c6460", "1c3648", "0a1428", "c0e0d0", "4a7c78", line=0, hiw=0)
BARM = mat2("8c98c0", "5c6694", "242c54", "0a0e24", "e0e8ff", "6c7cb4", hard=0, hiw=0.9, line=0.8)
WOODB = mat2("d8a06c", "a87040", "54303a", "24121c", "ffe0b0", "c88a54", hard=0, hiw=0.3, line=0.7)
FLG = mat2("8a94a8", "667088", "2e3858", "101630", "e0e8ff", "7a86a8", line=0.3, hiw=0.1)


def cell():
    """Обезьянник: стены в две краски, лавка, окно с решёткой; перед ним — прутья во всю высоту."""
    if "cell" in _K:
        return _K["cell"]
    tx = atlas()
    g = Geo()
    y1, x1 = 1.75, 1.75
    g.box((0, y1 + 0.05, 2.3), (2 * x1 + 0.2, 0.1, 2.0), WG1), g.box((0, y1 + 0.05, 0.65), (2 * x1 + 0.2, 0.1, 1.3), WG2)
    for s in (-1, 1):
        g.box((s * (x1 + 0.05), 0.0, 2.3), (0.1, 3.6, 2.0), WG1), g.box((s * (x1 + 0.05), 0.0, 0.65), (0.1, 3.6, 1.3), WG2)
    for i in range(9):
        for j in range(12):
            g.box((-2.0 + 0.5 * i, -4.0 + 0.5 * j, -0.008), (0.494, 0.494, 0.04), FLG)
    g.box((0, -1.0, 3.32), (3.8, 6.0, 0.08), WG1)
    g.box((0, y1 - 0.24, 0.46), (3.0, 0.42, 0.05), WOODB, ch=0.012)  # лавка
    for x in (-1.2, 0, 1.2):
        g.box((x, y1 - 0.24, 0.22), (0.06, 0.36, 0.44), BARM)
    M = T_(0.95, y1 - 0.01, 2.25)  # окно
    quad(g, (-0.36, 0, -0.26), (1, 0, 0), (0, 0, 1), 0.72, 0.52, r08.NIGHT8, tx.full("win8"), M)
    for a in (-0.40, 0.40):
        g.box((a, -0.03, 0), (0.08, 0.10, 0.68), BARM, M, ch=0.01), g.box((0, -0.03, a * 0.75), (0.88, 0.10, 0.08), BARM, M, ch=0.01)
    for a in (-0.2, 0, 0.2):
        g.tube([(0.95 + a, y1 - 0.06, 1.98), (0.95 + a, y1 - 0.06, 2.52)], 0.012, BARM, 8)
    _K["cell"] = g.done()
    g = Geo()  # решётка спереди
    for i in range(22):
        x = -1.68 + 0.16 * i
        g.tube([(x, 0, 0.0), (x, 0, 3.3)], 0.0135, BARM, 12)
    for z in (0.12, 1.02, 2.30):
        g.box((0, 0, z), (3.5, 0.035, 0.055), BARM, ch=0.006)
    _K["bars"] = g.done()
    g = Geo()
    quad(g, (-0.675, -0.012, -0.15), (1, 0, 0), (0, 0, 1), 1.35, 0.30, r08.LIT8, tx.full("polart"))
    g.box((0, 0.012, 0), (1.39, 0.03, 0.34), BARM, ch=0.008)
    _K["polsg"] = g.done()
    return _K["cell"]


def pl44():
    if "p44" not in _K:
        atlas()
        _K["p44"] = kab.place((-0.56, -0.52, 0.64), fog=(58, 88, 168, 60.0, 300.0, 0.15, 40.0))
    return _K["p44"]


def s44b(t):
    """Юля за решёткой: одной рукой держит трубку, другой прут; На «заберёшь» прижимается к прутьям."""
    tx = atlas()
    X = Heap()
    m = kto("yulia")
    fz = float(lico(m)[2])
    X.add(cell()).add(_K["bars"])
    X.add(_K["polsg"], T_(0.0, -0.05, fz + 0.45) @ S_(0.50))
    k = io_(t, ASK, ASK + 0.35)
    u = cl((t - T44b) / (T45 - T44b))
    M = T_(-0.02, 0.44 - 0.13 * k, 0) @ R_("z", 180)
    fy = float(lico(m)[1])
    E = np.array([0.08 - 0.08 * u, -1.52 + 0.20 * io_(u, 0, 1), fz - 0.02])
    p = stand(m, spine=(3 + 4 * k, 0, 2 * sin(t * 1.6)), head=(0, 2, 6 + 6 * k), gap=0.04)
    p.look(own(M, E), 0.85, roll=6 + 6 * k)
    ear = np.array([0.088, fy - 0.085, fz - 0.030 - 0.02 * k])
    grab(p, "R", ear + np.array([0.022, 0.0, -0.030]), pt=hub_, el=(0.50, 0.05, -1), hand="hold", dir_=(-0.10, -0.10, 1), palm=(-1, 0.15, 0.05), reach=0.10)
    grab(p, "L", own(M, (0.24, -0.004, fz - 0.30)), pt=hub_, el=(-0.55, -0.2, -1), hand="fist", dir_=(0.45, 0.85, 0.10), palm=(0.85, -0.45, 0), reach=0.10)
    e = dict(browup=0.35 + 0.35 * k, browin=0.55, sad=0.15 * k, smile=0.25 + 0.25 * k)
    if T44b + 0.02 < t < to("Заберёшь меня") - 0.05:
        e.update(open=Q_(0.34 * abs(sin(t * 11.0)), 8))
    X.add(m.mesh(tx, p, {a: Q_(b, 10) for a, b in e.items()}), M)
    c = hub_(p, "R")
    X.add(r08.phone8("yucall"), M @ T_(*(c + np.array([0.004, 0.012, 0.012]))) @ R_("z", 82) @ R_("x", 8) @ R_("y", 6))
    X.light((0.3, -0.9, 2.5), "fff0d0", 2.6, 0.80), X.light((-1.2, 0.8, 2.6), "bfe0ff", 2.4, 0.55), X.light((0.95, 1.2, 2.2), "7fb0ff", 1.8, 0.45)
    v = (E, np.array([0.0, 0.4, fz - 0.10]), 35 - 4 * k, 0.0)
    return [Layer((pl44(), X, v, ((0, 0.2, 1.2), 2.6)), S=3072, line=0.008, key=142), lambda c_: vin(c_, 0.40, 540, 860, 0.42, 1280, "0a1030")]


# ------------------------------------------------------------ снова три секунды
def lifted(X, t, Q, y, z):
    """Тот же кузов, но плита поднята на z."""
    keep = Mu.plate
    if "none13" not in _K:
        g = Geo()
        g.face([(0, 0, -50), (0.001, 0, -50), (0, 0, -50.001)], Mu.PLATEE)
        _K["none13"] = g.done()
    Mu.plate = lambda: _K["none13"]
    try:
        n2.inside(X, 7.95, y, Q)
    finally:
        Mu.plate = keep
    X.add(Mu.plate(), Q @ T_(0, y, F0 + z + 0.02))


def s45(t):
    """Плита замерла у самых ног, на ней тройка; пресс идёт вверх — за ним рассвет, и ты вылетаешь наружу."""
    pl = n2.dawn()
    n = t - T45
    Q = T_(n2.XL, n2.Y0 + 60 + 2.0 * n, 0.006 * sin(t * 17))
    X = Heap()
    zp = 2.25 * back(t, LIFT, LIFT + 0.62, 0.6)
    lifted(X, t, Q, 2.38, zp)
    d = night.street()
    if t > LIFT:
        X.add(d["low"]).add(d["front"]).add(d["street"])
        night.flow(X, t, y0=-60, seed=7, n=26, ahead=170, hole=(n2.XL, n2.Y0 + 60, 13.0), eye=(n2.XL, n2.Y0 + 60), lod=30.0)
    r = in_(t, GO45, T46, 1.7)
    E = vlerp((0.0, 3.50, F0 + 1.22), (0.0, -3.6, F0 + 1.02), r) + np.array([0.05 * sin((t - GO45) * 17) * (t > GO45) * (1 - r), 0, 0.06 * abs(sin((t - GO45) * 17)) * (t > GO45) * (1 - r)])
    a = vlerp((0.0, 0.8, F0 + 1.02), (0.0, -16.0, F0 + 1.35), io_(t, GO45 - 0.1, T46))
    g = io_(t, LIFT, LIFT + 0.5)
    X.light((Q @ np.array([0, 0.6, F0 + 1.3, 1.0]))[:3], "ffb878", 5.0, 0.55 * g), X.light((Q @ np.array([0, 3.2, F0 + 1.6, 1.0]))[:3], "ff6a4a", 2.2, 0.45 * (1 - g))
    P3 = lambda q: (Q @ np.array([*q, 1.0]))[:3]
    v = (P3(E), P3(a), 54 + 16 * r, 2.5 * sin(n * 3.0) * (1 - r))

    def light(c):
        r12.cave(c, 545, 760, mix(520, 640, g) + 1500 * r, mix(640, 760, g) + 1900 * r)
        if r < 0.5:
            r12.lampoff(c, a=0.72 * (1 - 2 * r))
        c.drawPaint(pt("fff3d8", 0.98 * in_(t, T46 - 0.26, T46 - 0.01, 1.6)))

    return [Layer((pl, X, v, (P3((0, 1.0, 1.6)), 5.5)), S=2048, line=0.012, key=143), light]


def ring(c, t):
    """Тот же счётчик, что в начале: тройка, потом хватило одной."""
    if not THREE <= t < T46 - 0.10:
        return
    two = t >= THREE + 1.0
    a = THREE + 1.0 if two else THREE
    ok = t >= GO45  # одной хватило: счёт остановился
    tt_ = min(t, GO45)
    k = 1.0 + 0.55 * (1 - cl((t - a + 0.03) / 0.14)) ** 2 + (0.22 * (1 - cl((t - GO45) / 0.16)) ** 2 if ok else 0)
    c.save()
    c.translate(540, 332)
    c.scale(k, k)
    c.drawPath(ell(0, 0, 168, 168), pt("0d1220", 0.60))
    c.drawPath(ell(0, 0, 150, 150), pt("ffffff", 0.28, 20))
    c.drawPath(n1.arc(0, 0, 150, -90, 359.9 * (1 - cl((tt_ - a) / 1.0)) + 0.1), pt("34d058" if ok else "ff3b45", 1, 20, cap=1))
    n1.num(c, "2" if two else "3", 176)
    c.restore()


# ------------------------------------------------------------ лицо
def pl46():
    if "p46" not in _K:
        atlas()
        p = _K["p46"] = kab.place((-0.60, -0.42, 0.68), fog=(255, 190, 150, 60.0, 300.0, 0.10, 46.0))
        p.tn = np.array([1.08, 0.97, 0.90])
    return _K["p46"]


XM46 = np.array([n2.XL + 1.6, 40.0])


def s46(t):
    """Рассвет, пустой проспект: Макс поднимает голову; фамилия, потом название фильма."""
    pl = n2.dawn()
    d = night.street()
    n = t - T46
    x, y = XM46
    X = Heap()
    X.add(d["low"]).add(d["front"]).add(d["high"]).add(d["street"])
    night.flow(X, t, seed=11, n=16, hole=(x, y, 12.0), eye=(x, y))
    m = kto("max")
    M = T_(x, y, 0) @ R_("z", 180)
    f = lico(m)
    u = cl(n / (DUR - T46))
    z_ = io_(u, 0, 1)
    E = np.array([x + 0.14 * (1 - z_), y - mix(1.42, 0.92, z_), f[2] + mix(-0.08, -0.01, z_)])
    v = (E, np.array([x, y, f[2] - mix(0.06, 0.010, z_)]), 38, 1.5 * (1 - z_))
    up = io_(t, T46 + 0.10, NAME46 + 0.10)
    br = sin(t * 5.0) * exp(-n * 0.5)
    p = stand(m, spine=(4 - 3 * up + 1.2 * br, 0, 0), head=(0, 24 * (1 - up), 3 * (1 - up)), gap=0.04)
    if up > 0.4:
        p.look(own(M, E), 0.9 * up, roll=2)
    sm = io_(t, FILM - 0.1, FILM + 0.4)
    e = dict(open=Q_(0.16 * (1 - up) + 0.05 * abs(br), 10), browin=0.35 * (1 - sm), browdn=0.25, smile=0.35 * sm, lid=0.06)
    N_ = Heap()
    N_.add(m.mesh(atlas(), p, {a: Q_(b, 12) for a, b in e.items()}), M)
    i = BONES["shoulder01.L"]
    N_.light((x + 0.7, y + 0.35, f[2] + 0.25), "ffb060", 1.3, 0.85), N_.light((x - 0.8, y + 0.2, f[2] + 0.1), "ff8a5a", 1.2, 0.55), N_.light((x - 0.3, y - 1.0, f[2] + 0.4), "a8c4ff", 1.4, 0.28)
    w = 1 - io_(t, T46, T46 + 0.30)

    def title(c):
        if w > 0.01:
            c.drawPaint(pt("fff3d8", w))
        k = back(t, FILM - 0.06, FILM + 0.16, 1.7)
        if k > 0.02:
            c.drawRect(skia.Rect.MakeWH(W, 700), pt(sh=lin(0, 0, 0, 700, [p6.C_("1a0e28", 0.72 * min(1, k)), p6.C_("1a0e28", 0.0)])))
            c.save()
            c.translate(540, 300)
            c.scale(k, k)
            z = 205 * 900 / lwid("ДУХLESS", 205, BLACK())
            wd = lwid("ДУХ", z, BLACK())
            wd -= 38  # ДУХ и LESS вплотную, как одно слово
            x0 = -(wd + lwid("LESS", z, BLACK())) / 2
            for q, o in (("ДУХ", x0), ("LESS", x0 + wd)):
                lab(c, q, o, 9, z, BLACK(), pt("0d0a18", 0.50, blur=10), 0)
            lab(c, "ДУХ", x0, 0, z, BLACK(), pt("ffffff"), 0)
            lab(c, "LESS", x0 + wd, 0, z, BLACK(), pt("ff3b45"), 0)
            c.restore()
            a = io_(t, FILM + 0.14, FILM + 0.34)
            if a > 0.01:
                lab(c, "фильм 2012 года", 540, 452, 46, BLACK(), pt("ffffff", a))

    return [Far((pl, X, v, ((x, y + 10, 2), 26.0)), soft=7.0, dim=1.0), Near((pl46(), N_, v, ((x, y, f[2] - 0.2), 0.7)), S=2048, line=0.005, key=144), title]


SHOTS = [(s44a, T44, None), (s44b, T44b, ("рывок", 30, 0, 0.12)), (s45, T45, ("рывок", 0, 30, 0.12)), (s46, T46, None)]
top = ring


def build():
    atlas(), cell(), kto("yulia"), kto("max"), Mu.init(), n2.dawn(), n2.build()


for f_ in (s44a, s44b, s45, s46):
    f_.build = build
