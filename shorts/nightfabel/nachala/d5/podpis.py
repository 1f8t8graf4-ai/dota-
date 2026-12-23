"""«Подпись», целая минута, пункты 1–9 текста по порядку. Время сцен берётся из слов голоса (p.json), поэтому с новой записью картинка подстроится сама."""
import json
import n1
from lib import *
from okno import Layer

HERE_ = os.path.dirname(os.path.abspath(__file__))
_p = os.path.join(os.environ.get("VOICEP", HERE_), "p.json")
J = json.load(open(_p if os.path.exists(_p) else os.path.join(HERE_, "p.json")))
P_ = J["P"]
s_ = lambda i, k=0: P_[i]["w"][k][1] if k else P_[i]["a"]  # начало слова k во фразе i
e_ = lambda i: P_[i]["b"]


class Map:
    """Перевод времени: новое → прежнее, по опорным точкам."""

    def __init__(s, *K):
        s.a, s.b = [k[0] for k in K], [k[1] for k in K]

    def __call__(s, t):
        if t >= s.a[-1]:
            return s.b[-1] + t - s.a[-1]
        return float(np.interp(t, s.a, s.b))


# ------------------------------------------------------------ 1. договор: роспись, печать на «уволят», круг на «подпись»
HIT = s_(0, 1) + 0.30
C1 = Map((0.0, 14.66), (HIT - 0.32, 15.24), (HIT, 15.55), (HIT + 0.30, 16.18), (HIT + 0.80, 16.62), (s_(1), 16.80), (s_(2), 17.10))
DIVE = (s_(1) + 0.10, s_(2) + 0.02)


def s1(t):
    r = n1.s6(C1(t))
    k = io_(t, *DIVE) ** 1.25
    if k <= 0:
        return r
    pl, X, (E, a, f, ro), sd, *q = r
    x, y = n1.stol.cm(10.5, 11.0)
    E2, a2 = np.array([x, y - 0.55, 3.15]), np.array([x, y - 0.02, 0.0])
    return (pl, X, (np.asarray(E) * (1 - k) + E2 * k, np.asarray(a) * (1 - k) + a2 * k, f, ro), sd, *q)


# ------------------------------------------------------------ 2. три участка: полосы приходят на свои слова
A2 = s_(2) + 0.02
IN = (s_(3) - 0.16, s_(4) - 0.16, s_(5, 1) - 0.18)
QU = s_(6)
A3 = s_(7) + 0.06
B0 = A3 - (n1.T3 - n1.BANG)
TK_ = [B0 - 0.48 * i for i in (3, 2, 1)]
C2 = Map((QU - 0.45, -0.55), (QU + 0.10, 0.10), (min(e_(6), TK_[0]) - 0.04, 2.95), (TK_[0], 3.55), (TK_[1], 4.30), (TK_[2], 5.05), (B0, 5.75))
B1, B2 = n1.B1, n1.B2


def _house(t, old=n1.house):
    """Домик появляется только на вопросе, раньше его в кадре нет."""
    w, x, y, *q = old(t)
    return (w, x, y - 720 * (1 - io_(t, -0.5, 0.0)), *q)


n1.house = _house


def s2(t):
    u = C2(t) if t > QU - 0.45 else -0.55
    L = n1.strips(u)
    if t >= IN[2] + 0.5:
        return L
    out_ = [backdrop(t)]
    n = 0
    for l in L:
        if isinstance(l, Layer):
            k = 1 - cl((t - IN[n]) / 0.34)
            n += 1
            if k >= 1:
                continue
            dx = (1 if n % 2 else -1) * 1.02 * k**2.6 * W
            x0, y0, x1, y1 = l.box
            l.box = (x0 + dx / W, y0, x1 + dx / W, y1)
            l.clip = [(p[0] + dx, p[1]) for p in l.clip]
            out_.append(l)
        else:
            out_.append(l)
    return out_


def backdrop(t):
    """Чертёж посёлка под полосами: синяя бумага, три пустых места."""

    def f(c):
        c.drawRect(skia.Rect.MakeWH(W, H), pt("1c3f96"))
        for i in range(28):
            c.drawLine(i * 40, 0, i * 40, H, pt("6f9cf0", 0.22, 1.5))
        for i in range(49):
            c.drawLine(0, i * 40, W, i * 40, pt("6f9cf0", 0.22, 1.5))
        for y0, y1, n in ((60, B1[0] - 26, 1), (B1[0] + 44, B2[0] - 14, 2), (B2[0] + 60, H - 50, 3)):
            c.drawPath(rr(44, y0, W - 88, y1 - y0, 20), pt("dbe8ff", 0.9, 5))
            c.save()
            c.translate(W / 2, (y0 + y1) / 2 if n < 3 else y0 + 128)  # тройка выше титров
            k = 1 + 0.12 * max(0.0, 1 - abs(t - A2 - 0.10 - 0.12 * n) / 0.14)
            c.scale(k, k)
            if t > A2 + 0.04 + 0.12 * (n - 1) - 0.1:
                n1.num(c, str(n), 210 if n < 3 else 172, "ffffff")
            c.restore()

    return f


def top2(c, t):
    u = C2(t) if t > QU - 0.45 else -0.55
    for i, (y, a) in enumerate(((150, IN[0]), (648, IN[1]), (1186, IN[2]))):  # номера и названия участков
        if t < a + 0.12:
            continue
        dy = n1.rise(u)
        k = back(t, a + 0.12, a + 0.36, 1.9) * (1 - io_(u, 5.05, 5.25))
        if k > 0.02 and y - dy > -90:
            n1.badge(c, i + 1, 94, y - dy, k)
            z = 1 - io_(u, -0.3, 0.1)  # подпись уходит, когда приходит домик
            if z > 0.02:
                s = ("ПОЛЕ", "ФЕРМА", "ВОИНСКАЯ ЧАСТЬ")[i]
                c.save()
                c.translate(176 - 30 * (1 - k), y - dy)
                c.scale(k * z, k * z)
                w = lwid(s, 40, BLACK()) + 56
                c.drawPath(rr(0, -39, w, 78, 20), pt("0d1220", 0.45, blur=7))
                c.drawPath(rr(0, -42, w, 78, 20), pt("ffffff"))
                lab(c, s, 28, -3, 40, BLACK(), pt("1b2350"), 0)
                c.restore()
    if u > -0.2:
        q = n1.badge
        n1.badge = lambda *a: None  # номера уже стоят
        n1.top1(c, u)
        n1.badge = q


# ------------------------------------------------------------ 3–5. счёт, недели, отдел, башня: сцены ролика 1
A4 = s_(9) + 0.02
A5 = s_(10) - 0.12
C3 = Map((A3, 8.15), (s_(7, 3), 8.95), (e_(7), 9.80), (s_(8) + 0.02, 10.0), (s_(8, 5), 11.02), (e_(8), 12.0), (A4, 12.62))
C4 = Map((A4, 12.62), (A5, 14.40))
C5 = Map((A5 - 0.1, 17.10), (A5, 17.18), (s_(10, 1), 17.74), (s_(10, 2), 18.06), (s_(11, 3), 18.42), (s_(11, 5), 18.68), (e_(11) + 0.4, 19.7))
A6 = s_(12) - 0.10


def was(f, m, build=None):
    g = lambda t: f(m(t))
    if build:
        g.build = build
    return g


s1.build = lambda: n1.s6(15.0)
s2.build = n1.build
SHOTS = [
    (s1, 0.0, None),
    (s2, A2, None),
    (was(n1.s4, C3), A3, None),
    (was(n1.s5, C4), A4, ("рывок", 0, -40, 0.12)),
    (was(n1.s7, C5), A5, None),
]


def ph(i, a, b, br=(), end=None, sub=None):
    """Титр из слов a..b фразы i; br — слова, с которых новая строка."""
    w = P_[i]["w"][a:b]
    L = [((sub or {}).get(a + j, x), t) for j, (x, t) in enumerate(w)]
    L = [("|" + x if a + j in br else x, t) for j, (x, t) in enumerate(L)]
    if a == 0:
        L[0] = (L[0][0], P_[i]["a"])
    return (L, end if end is not None else (P_[i]["w"][b][1] - 0.02 if b < len(P_[i]["w"]) else e_(i) + 0.10))


TITLES = [
    ph(0, 0, 2), ph(0, 2, 5, (4,)), ph(1, 0, 2),
    ph(2, 0, 3), ph(3, 0, 1), ph(4, 0, 1), ph(5, 0, 4, (2,)),
    ph(6, 0, 6, (3,)), ph(6, 6, 8),
    ph(7, 0, 3), ph(7, 3, 5), ph(8, 0, 5, (3,)), ph(8, 5, 8, (7,)), ph(9, 0, 2), ph(9, 2, 4) if len(P_[9]["w"]) > 3 else ph(9, 2, len(P_[9]["w"])),
    ph(10, 0, 3, (2,)), ph(11, 0, 3, (2,)), ph(11, 3, 7, (5,)),
]
DUR = A6


def top(c, t):
    if A2 <= t < A3:
        top2(c, t)
