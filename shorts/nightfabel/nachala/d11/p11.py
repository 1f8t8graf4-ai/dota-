"""«Но уволит он тебя за ту самую подпись. Помнишь, какой участок ты вычеркнул? Вычёркивай все три…» и «Что ж ты подмахнул не глядя?».

Тот же стол и тот же договор, что в первом кадре. По листу сама скользит настольная лупа — стеклянный купол в латунном кольце."""
from forma import *
import yaz
import desk, p01, kino, r01, t01
from p01 import PW, PH, SW, SH, SY, Z1, CW, CX, CY, PC, SIG, cm
from stol11 import LAT, CHER, STAL
from t01 import stand, badge

T0 = at("Но уволит") - 0.05
FIND = at("подпись. Помнишь,") + 0.02  # лупа встала над подписью
T2 = at("Помнишь") - 0.05
HOP = [at("какой участок"), at("участок ты"), at("ты вычеркнул")]
QUE = at("вычеркнул?")
T3 = at("Вычёркивай") - 0.05
CUT3 = [at("Вычёркивай") + 0.10, at("все три") - 0.10, at("три: под ними") - 0.04]
T4 = at("под ними") - 0.05
TZ = at("«Что") - 0.05
DUR = T4
DS = 0.13  # один штрих

RL = 3.4 * CM  # радиус купола
LX0, LY0, LW_, LH_ = 3.0, 13.0, 18.0, 16.7  # кусок листа для лупы, см
SGN = (10.55, 18.85)  # середина подписи, см
MEL = ["* Банк уведомлён:", "под участками 1–3", "полигон химического", "оружия. Строить", "дома запрещено."]
MELK = (0, 0, 1, 1, 0)  # что напечатано красным
MP = (17.75, 26.15)
GLS = mat2("fff2de", "eadac4", "8c84a4", "30305c", "ffffff", "b0a0ac", tex=1, hard=0, hiw=0.28, line=0, ref=0.05)
KRAI = mat2("c8c4d8", "7c7c9c", "34345c", "14142c", "ffffff", "8c8cb4", hard=0, hiw=1.0, line=0, ref=0.30)
BLIK = lum("fffdf4", 0.55, line=0)
MRK = mat2("ff5a50", "cc2434", "5c1024", "24040e", "ffe4dc", "e84c50", hard=0, hiw=1.0, line=0.5)
MRKW = mat2("ffffff", "d4d0e4", "68649c", "18183c", "ffffff", "a8a4d0", hard=0, hiw=0.9, line=0.5, tex=1)
MRKB = mat2("44465e", "242640", "0c0c1e", "04040c", "b0b0e0", "4c4c7c", hard=0, hiw=0.8, line=0.5)
TUSH = mat2("e42838", "c41c30", "841428", "4c0c1c", "ff8078", "d02c3c", hard=0, hiw=0.25, line=0)
_K = {}


def melko(c):
    """Мелкий шрифт внизу договора: столбик в углу, глазом почти не прочесть."""
    for i, s in enumerate(MEL):
        y, F_ = MP[1] + (i - 2) * 0.375, kit.SERIF(True)
        if i == 3 and not yaz.YAZ:  # «оружия.» красным, дальше обычным
            a, b = "оружия.", " Строить"
            la, lb = lwid(a, 0.150, F_), lwid(b + "ь", 0.150, F_) - lwid("ь", 0.150, F_)
            x = MP[0] - (la + lb) / 2
            lab(c, a, x + la / 2, y, 0.150, F_, pt("c01c30")), lab(c, b.strip(), x + la + lb - lwid(b.strip(), 0.150, F_) / 2, y, 0.150, F_, pt("2a2848", 0.95))
        else:
            lab(c, s, MP[0], y, 0.150, F_, pt("c01c30" if MELK[i] else "2a2848", 0.98))
    c.drawLine(MP[0] - 1.35, MP[1] - 1.06, MP[0] + 1.35, MP[1] - 1.06, pt("2a2848", 0.7, 0.02))


def list_(c, _p=p01.page):
    _p(c)
    melko(c)


def rospis(c):
    """Та же подпись, рисунком."""
    x, y = cm(8.0, SY - 0.10)
    P = desk.smooth([(a * 1.12 * CM + x + 0.16 * b * CM, b * 1.12 * CM + y) for a, b in SIG], 16)
    d = np.gradient(P, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    w = 0.0046 + 0.0088 * np.clip(-d[:, 1] * 1.1 + 0.05, 0, 1) ** 0.8
    w = np.convolve(np.pad(w, 7, "edge"), np.ones(15) / 15, "valid")
    u, v = P[:, 0] / CM + PW / 2, PH / 2 - P[:, 1] / CM
    for col, k, al in (("17246c", 1.16, 1), ("24368c", 0.72, 1)):
        for i in range(0, len(P) - 3, 2):
            c.drawLine(u[i], v[i], u[i + 3], v[i + 3], pt(col, al, 2 * k * w[i] / CM, cap=skia.Paint.kRound_Cap))


def linza(c):
    """То, что видно в лупе: лист с подписью и оттиском."""
    c.translate(-LX0, -LY0)
    list_(c)
    rospis(c)
    c.save()
    c.translate(PC[0] / CM + PW / 2, PH / 2 - PC[1] / CM)
    c.rotate(-6)
    c.translate(-SW / 2, -SH / 2)
    p01.fired11(c)
    c.restore()


def bumazhka(c):
    """Этикетка маркера, 12 × 5."""
    c.drawRect(skia.Rect.MakeWH(12, 5), pt("f4f0fa"))
    c.drawRect(skia.Rect.MakeWH(12, 1.0), pt("d8283c")), c.drawRect(skia.Rect.MakeXYWH(0, 4.3, 12, 0.7), pt("d8283c"))
    lab(c, "МАРКЕР", 6, 2.35, 1.05, BLACK(), pt("28283c")), lab(c, "красный · 1 мм", 6, 3.6, 0.42, BOLD(), pt("28283c"))


class List(Tex):
    """Лист рисунков первого кадра и ещё три своих."""

    def __init__(s, w, h):
        super().__init__(w, h + 4400)

    def done(s):
        s.add("лупа", LW_, LH_, linza, 220)
        s.add("знак", 3, 3, badge("?"), 70)
        s.add("этикетка", 12, 5, bumazhka, 60)
        _K["tx"] = s
        return super().done()


RUCH = -52  # куда смотрит ручка лупы, градусов: вниз и вправо, к твоей руке
DEREV = mat2("8c4a34", "5c2a26", "281018", "12080c", "ffc49c", "7c4030", hard=0, hiw=0.9, line=0.3)


def init():
    if "D" in _K:
        return _K["D"]
    p01.Tex, p01.page, p01._D = List, list_, {}
    D = _K["D"] = p01.init()
    tx = _K["tx"]
    g = Geo()  # латунное кольцо лупы: шлифованный борт с насечкой
    R = RL
    g.lathe([(R - 0.035, 0.0), (R + 0.055, 0.0), (R + 0.075, 0.012), (R + 0.080, 0.05), (R + 0.070, 0.062), (R + 0.070, 0.120), (R + 0.080, 0.132), (R + 0.075, 0.170), (R + 0.045, 0.190), (R - 0.005, 0.184), (R - 0.030, 0.160)], LAT, None, 96)
    for i in range(90):
        a = 2 * pi * i / 90
        g.box((R + 0.072, 0, 0.091), (0.010, 0.016, 0.050), LAT, R_("z", 360 * i / 90))
    # ручка: латунная шейка, тёмное дерево, латунный наконечник; лежит на листе
    M_ = T_(R + 0.03, 0, 0.115) @ R_("y", 90)
    g.lathe([(0.0, -0.02), (0.060, -0.02), (0.060, 0.10), (0.090, 0.12), (0.090, 0.17), (0.060, 0.19), (0.060, 0.26), (0.105, 0.29), (0.115, 0.33), (0.115, 0.44), (0.100, 0.46)], LAT, M_, 40)
    M_ = T_(R + 0.03, 0, 0.115) @ R_("y", 88.6)
    g.lathe([(0.100, 0.45), (0.118, 0.50), (0.128, 0.80), (0.150, 1.30), (0.166, 1.75), (0.160, 2.10), (0.140, 2.26)], DEREV, M_, 48)
    g.lathe([(0.140, 2.25), (0.150, 2.27), (0.150, 2.36), (0.120, 2.44), (0.05, 2.48), (0, 2.485)], LAT, M_, 40)
    D["кольцо"] = g.done()
    g = Geo()  # маркер: грифель в нуле, корпус вдоль +z
    g.lathe([(0.0, 0.0), (0.030, 0.006), (0.055, 0.05), (0.075, 0.18), (0.078, 0.30)], TUSH, None, 24)
    g.lathe([(0.115, 0.29), (0.15, 0.36), (0.165, 0.42), (0.20, 0.72), (0.27, 0.92)], MRKB, None, 40)
    g.lathe([(0.29, 0.92), (0.33, 0.96), (0.335, 1.05), (0.335, 1.46), (0.32, 1.50)], MRK, None, 44)
    for i in range(14):
        g.box((0.336, 0, 1.25), (0.016, 0.055, 0.34), MRK, R_("z", 360 * i / 14), ch=0.004)
    for a0 in (0.0, pi):  # этикетка вокруг корпуса, слово вдоль
        grid(g, lambda u, v: (0.325 * np.cos(a0 + pi * v), 0.325 * np.sin(a0 + pi * v), 1.50 + 2.5 * u), 4, 16, MRKW, rect(tx, "этикетка"), None, True)
    g.lathe([(0.325, 4.0), (0.340, 4.02), (0.340, 4.14), (0.30, 4.20), (0.28, 4.62), (0.24, 4.72), (0, 4.74)], MRK, None, 40)
    D["маркер"] = g.done()
    # монеты с номером: на обороте знак вопроса
    for i in range(3):
        g = Geo()
        g.lathe([(0.36, -0.03), (0.40, 0), (0.40, 0.09), (0.36, 0.12)], t01.YELB, None, 44)
        a = np.arange(44) / 44 * 2 * pi
        x, y, k, _, _ = tx.r[f"num{i}"]
        g.face([(0.36 * cos(b), 0.36 * sin(b), 0.12) for b in a], t01.YELB, [(x + (1.5 + 1.3 * cos(b)) * k, y + (1.5 - 1.3 * sin(b)) * k) for b in a])
        x, y, k, _, _ = tx.r["знак"]
        g.face([(0.36 * cos(b), 0.36 * sin(b), -0.03) for b in a[::-1]], t01.YELB, [(x + (1.5 + 1.3 * cos(b)) * k, y + (1.5 + 1.3 * sin(b)) * k) for b in a[::-1]])
        D["монета", i] = g.done()
    return D


def kupol(X, D, c, m0, pod=0.0):
    """Лупа стоит на листе в точке c (мир, x и y): стекло увеличивает в m0 раз, у края рисунок сжимается."""
    x, y, k, w, h = _K["tx"].r["лупа"]
    z0 = Z1 + 0.010 + pod
    X.add(D["кольцо"], T_(c[0], c[1], z0) @ R_("z", RUCH))
    R, H, zk = RL * 0.985, RL * 0.20, 0.120
    n, q = 72, 18
    a, r = np.meshgrid(np.linspace(0, 2 * pi, n + 1), np.linspace(0, 1, q + 1), indexing="ij")
    f = r * 0.485 * pi
    s, z = np.sin(f) / math.sin(0.485 * pi), np.cos(f)
    P = np.stack([c[0] + R * s * np.cos(a), c[1] + R * s * np.sin(a), z0 + zk + H * (z - math.cos(0.485 * pi))], -1)
    N = np.stack([np.sin(f) * np.cos(a) / R, np.sin(f) * np.sin(a) / R, np.cos(f) / H], -1)
    N /= np.linalg.norm(N, axis=-1, keepdims=True)
    N2 = N * 0.42 + np.array([0, 0, 0.58])
    N2 /= np.linalg.norm(N2, axis=-1, keepdims=True)
    g_ = RL / m0 * s * (1 + 0.22 * s ** 3)  # какой круг листа виден
    u, v = (c[0] + g_ * np.cos(a)) / CM + PW / 2 - LX0, PH / 2 - (c[1] + 0.10 * RL / m0 + g_ * np.sin(a)) / CM - LY0  # к зрителю стекло повёрнуто боком: середина рисунка смещена
    uv = np.stack([x + np.clip(u, 0.03, w - 0.03) * k, y + np.clip(v, 0.03, h - 0.03) * k], -1)
    from wheels import grid as setka

    g = Geo()
    setka(g, P[:, : q - 1], N2[:, : q - 1], GLS, uv[:, : q - 1])
    setka(g, P[:, q - 2 :], N[:, q - 2 :], KRAI, np.full(P[:, q - 2 :].shape[:2] + (2,), -1.0))
    X.add(g.done())

    def pyat(a0, a1, f0, f1, m=BLIK, e=0.008):  # блик: клочок купола между углами
        g = Geo()
        A, B = np.meshgrid(np.linspace(a0, a1, 13), np.linspace(f0, f1, 5), indexing="ij")
        S = np.sin(B * 0.485 * pi) / math.sin(0.485 * pi)
        Q = np.stack([c[0] + (R + e) * S * np.cos(A), c[1] + (R + e) * S * np.sin(A), z0 + zk + (H + e) * (np.cos(B * 0.485 * pi) - math.cos(0.485 * pi))], -1)
        setka(g, Q, np.stack([np.sin(B) * np.cos(A), np.sin(B) * np.sin(A), np.cos(B)], -1), m, np.full(Q.shape[:2] + (2,), -1.0))
        X.add(g.done())

    for a0, a1 in ((2.78, 2.98), (3.02, 3.22)):  # окно в стекле: четыре клетки
        for f0, f1 in ((0.50, 0.57), (0.585, 0.65)):
            pyat(a0, a1, f0, f1)
    pyat(-1.25, -0.35, 0.885, 0.915)


def svet(X):
    X.light((-3.6, 3.0, 5.6), "ffcf90", 19.0, 0.66, (0.46, -0.44, -0.72), 0.45)


def dogovor(X, D, ottisk=True):
    X.add(D["pile"]).add(D["page"]).add(D["back"]).add(D["near"])
    P_, W_ = D["ink"]
    X.add(ribbon(P_, W_ * 1.16, 1.0, p01.INKE, Z1 + 0.0022)).add(ribbon(P_, W_ * 0.80, 1.0, p01.INK, Z1 + 0.0032))
    if ottisk:
        X.add(D["print"])


def put_lupy(t):
    """Лупа едет по слову «УВОЛЕН» и встаёт над подписью."""
    K = [(T0 - 0.35, (15.6, 14.7)), (at("тебя за") + 0.10, (7.4, 15.8)), (FIND, SGN)]
    p = np.array(K[0][1], "f8")
    for (a, q), (b, r) in zip(K, K[1:]):
        if t >= a:
            p = np.array(vlerp(q, r, io_(t, a, b)))
    if t > FIND:  # чуть проехала и вернулась
        p = p + np.array([0.10, -0.16]) * spring(t, FIND, 17, 7)
    return np.array(cm(*p))


def s1(t):
    """Лупа проезжает по «УВОЛЕН» и останавливается на подписи."""
    D = init()
    X = Heap()
    svet(X)
    dogovor(X, D)
    c = put_lupy(t)
    kupol(X, D, c, 1.22)
    X.light((c[0] + 0.75, c[1] - 0.95, Z1 + 0.30), "ffe2ac", 0.85, 0.9)  # солнечный зайчик за стеклом
    k = io_(t, at("за ту") - 0.1, FIND + 0.15)
    u = cl((t - T0) / (T2 - T0))
    m = np.array([c[0], c[1]])
    E = vlerp((0.55 * m[0] + 0.55, m[1] - 3.70, 3.55), (m[0] + 0.20 - 0.10 * u, m[1] - 2.95, 2.95), k)
    A = vlerp((0.75 * m[0], m[1] - 0.28, 0.20), (m[0] + 0.02, m[1] - 0.30, 0.22), k)
    sh = shake(t, [(FIND, 0.012, 5.0)])
    kino.focus(np.asarray(E), (c[0], c[1], Z1 + 0.35), near=1.0, far=1.6, rf=11, rn=8, k=0.5)
    kino.look(vin=0.34, con=0.20, sat=1.06, warm=0.02)
    return D["pl"], X, (np.asarray(E) + sh, np.asarray(A) + sh, 43, mix(-5.0, 1.0, k)), ((c[0], c[1], 0), 5.2), None


# ------------------------------------------------------------ «Помнишь, какой участок ты вычеркнул? Вычёркивай все три»
NP = [np.array([CX[i] - CW / 2 + 0.36, CY + CW * 8 / 9 - 0.36, 0.185]) for i in range(3)]


def shtrih(i, j):
    """Штрих j креста на карточке i: почти прямой, от руки."""
    q = rnd(40 + 3 * i + j)
    a, b = CW * 0.36, CW * 16 / 9 * 0.30
    s = 1 if j else -1
    u = np.linspace(0, 1, 40)
    P = np.stack([CX[i] + s * a * (1 - 2 * u) + 0.03 * np.sin(u * 5 + q.uniform(0, 6)), CY - 0.10 + b * (1 - 2 * u) + 0.03 * np.sin(u * 4 + q.uniform(0, 6))], 1)
    return P, 0.030 * (1 + 0.12 * np.sin(u * 9 + q.uniform(0, 6))) * (0.75 + 0.25 * np.sin(pi * u) ** 0.4)


def marker(t):
    """Где кончик маркера и какие штрихи уже видны."""
    top_ = 0.155
    zav = lambda t: np.array([CX[1] + 0.35 * sin(t * 2.6), CY - 0.75 + 0.10 * sin(t * 5.1), 0.62])
    if t < T3 - 0.02:
        tip = np.array([CX[0] - 1.4, CY - 2.2, 2.2])
        for i, h in enumerate(HOP):  # прыжки над участками
            f = io_(t, h - 0.12, h + 0.18)
            if f > 0:
                b = np.array([CX[i], CY - 0.35, 0.42])
                a = tip if i == 0 else np.array([CX[i - 1], CY - 0.35, 0.42])
                tip = a * (1 - f) + b * f + np.array([0, 0, 0.55 * sin(pi * f)])
        k = io_(t, QUE - 0.10, QUE + 0.22)
        return tip * (1 - k) + zav(t) * k, []
    L = []
    tip = last = zav(T3 - 0.02)
    for i, h in enumerate(CUT3):
        for j in range(2):
            a = h + j * (DS + 0.035)
            P, W_ = shtrih(i, j)
            u = cl((t - a) / DS)
            if u > 0:
                L.append((P, W_, u))
            s = np.array([*P[0], top_])
            if a - 0.09 < t <= a:
                f = (t - a + 0.09) / 0.09
                tip = last * (1 - f) + s * f + np.array([0, 0, 0.22 * sin(pi * f)])
            elif t > a:
                tip = np.array([*P[min(39, int(u * 39))], top_])
                if t > a + DS:
                    tip = tip + np.array([0, 0, 0.5 * cl((t - a - DS) / 0.12)])
            last = np.array([*P[-1], top_ + 0.1])
    return tip, L


def s2(t):
    """Маркер прыгает по участкам, номера переворачиваются знаком вопроса, потом три быстрых креста."""
    D = init()
    X = Heap()
    svet(X)
    X.add(D["pile"])
    ev = []
    for i in range(3):
        X.add(D["card", i], T_(CX[i], CY, 0.12)).add(D["ring", i], T_(CX[i], CY, 0.12))
        a = QUE + 0.02 + 0.075 * i  # монета подпрыгнула и перевернулась
        f = io_(t, a, a + 0.34)
        z = 0.62 * sin(pi * f) + 0.05 * abs(sin(max(0, t - a - 0.34) * 24)) * exp(-max(0, t - a - 0.34) * 12)
        X.add(D["монета", i], T_(*(NP[i] + [0, 0, z])) @ S_(1.12) @ T_(0, 0, 0.045) @ R_("x", -180 * f) @ T_(0, 0, -0.045))
    tip, L = marker(t)
    for j, (P, W_, u) in enumerate(L):
        X.add(ribbon(P, W_, max(0.08, u), TUSH, 0.156 + 0.002 * j))
        if u >= 1:
            ev.append((CUT3[j // 2] + (j % 2) * (DS + 0.035) + DS, 0.010, 7.0))
    lean = unit(np.array([0.50, -0.16 + 0.05 * sin(t * 6), 0.80]))
    X.add(D["маркер"], T_(*tip) @ stand(lean, 200) @ S_(0.86))
    b = io_(t, T3 - 0.10, T3 + 0.25)
    n = in_(t, T4 - 0.22, T4 + 0.02, 1.8)
    u = cl((t - T2) / (T3 - T2))
    E = vlerp((0.30 - 0.25 * u, CY - 4.0, 7.35 - 0.25 * u), (0.02, CY - 2.9, 7.75), b)
    A = vlerp((0.02, CY - 0.42, 0.1), (0.0, CY - 0.36, 0.1), b)
    E, A = vlerp(E, (0.0, CY - 1.6, 4.4), n), vlerp(A, (0.0, CY - 0.5, 0.1), n)
    sh = shake(t, ev)
    kino.look(vin=0.32, con=0.18, sat=1.08, warm=0.02)
    return D["pl"], X, (np.asarray(E) + sh, np.asarray(A) + sh, 50, mix(-3.0, 0.0, b)), ((0, CY, 0), 6.5), None


# ------------------------------------------------------------ «Что ж ты подмахнул не глядя?»: та же лупа находит мелкий шрифт
def sz(t):
    """Лупа стоит на подписи, на «подмахнул» съезжает к мелкому шрифту и ведёт по строчкам."""
    D = init()
    X = Heap()
    svet(X)
    dogovor(X, D)
    P0, P1 = at("подмахнул") - 0.16, at("подмахнул") + 0.34
    KON = at("Неправда") - 0.05
    g = io_(t, P0, P1)
    chit = cl((t - P1) / (KON - P1))
    p = np.array(vlerp(SGN, (MP[0] - 0.10, MP[1] - 0.22), g)) + np.array([0.12, -0.10]) * spring(t, P1, 17, 7)
    p = p + np.array([0.16 * sin(chit * 5.5) * cl(chit * 6), 0.40 * chit])  # читает: строка за строкой вниз
    c = np.array(cm(*p))
    kupol(X, D, c, mix(1.22, 2.05, io_(t, P0 + 0.10, P1 + 0.05)) + 0.22 * chit)
    X.light((c[0] + 0.75, c[1] - 0.95, Z1 + 0.30), "ffe2ac", 0.85, 0.9)
    X.light((c[0] - 0.4, c[1] + 0.8, Z1 + 2.2), "ffe0b0", 3.2, 0.9)
    u = cl((t - TZ) / (KON - TZ))
    m = np.array([c[0], c[1]])
    z = 1.0 - 0.13 * u - 0.05 * g  # тихий наезд
    E = np.array([m[0] + 0.26 - 0.56 * g + 0.10 * u, m[1] - 2.70 * z, 0.22 + 2.72 * z])
    A = np.array([m[0], m[1] - 0.27, 0.22])
    kino.focus(E, (c[0], c[1], Z1 + 0.35), near=1.0, far=1.6, rf=11, rn=8, k=0.5)
    kino.look(vin=0.36, con=0.20, sat=1.08, warm=0.02)
    return D["pl"], X, (E, A, 43, mix(-2.0, 2.5, g) - 1.5 * u), ((c[0], c[1], 0), 5.2), None


s1.build = s2.build = sz.build = init
SHOTS = [(s1, T0, ("рывок", 0, 30, 0.11)), (s2, T2, ("рывок", -30, 0, 0.11))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None
