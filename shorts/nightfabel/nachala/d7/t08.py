"""Рисунок на стене палаты оживает: лысый Лёша говорит с клоуном → капельница отмеряет срок → театр теней → под папкой пакет «снега» → ручка окна отваливается."""
from osnova import *
import figura as F
from korova import ell3, smin, mesh
import t01, t04, t07
from t05 import pillow, BOXB, FW
from t06 import GOL, STL, lit_
from t07 import lab_, CHRM, BLKG, RBR, CASE, NOSER, PAPM, DFR, FOAM7, SHLL
from wheels import grid

T0 = at("Там лысый") - 0.05
BALD = at("лысый") + 0.12  # волосы посыпались
NAME = (at("мальчик") - 0.02, at("говорит") + 0.10)  # подпись «ЛЁША»
T2 = at("А ты смешной") - 0.06
LOL = at("смешной") - 0.02
GOOD = (at("Хороший клоун") - 0.05, at("должен"))
EURO = (at("прилично") - 0.05, to("зарабатывать") - 0.05)
T3 = at("А ему") - 0.05
FELL = (at("ему осталось") + 0.02, at("может, месяц") + 0.34)
MON = at("месяц") + 0.02
T4 = at("И пока") - 0.05
T5 = at("шеф находит") - 0.05
LIFT = (at("находит") - 0.08, at("на твоём столе") + 0.10)
SNOW = at("снег. Хотя") + 0.0
T6 = at("Хотя") - 0.05
RAT = (at("окна в") - 0.02, at("не открываются") - 0.02)
SNAP = at("открываются") + 0.10
DUR = at("Но уволит") - 0.05
_D = {}

WAL8 = mat2("6c98cc", "4068a4", "182c60", "0a1230", "d0e8ff", "5480bc", line=0.4, hiw=0.1)
WAL8B = mat2("48b0b0", "287c88", "123850", "08162c", "c8fff4", "3c94a0", line=0.4, hiw=0.1)
STRP = mat2("fff4d8", "d8c4b8", "605c98", "1c1c48", "ffffff", "a8a0c8", line=0.6, hiw=0.2)
FLR8 = mat2("7c94c4", "4c6098", "182450", "0a1030", "d8e8ff", "5c78b0", hard=0, line=0.4, hiw=0.2, ref=0.2)
SHT = mat2("f0e6d2", "ccc0d0", "706c9c", "2c2c60", "ffffff", "c0b8dc", hiw=0, line=0.8)
TAPE = mat2("ffe9a0", "e4c070", "7c6470", "2c2440", "ffffff", "c8a880", hiw=0.3, line=0.4)
CR = {k: lum(c, 0.0, line=0.0) for k, c in dict(br="6c4028", bk="2c2850", sk="ffd0a0", sk2="f0a878", bl="4a90e8", rd="e8303c", yl="ffb81c", gr="3cb060", or_="ff8a2c", vi="9058d0", gy="8890b8").items()}
WAX = {k: mat2(a, b, c, "14102c", "ffffff", b, hard=0, hiw=0.7, line=0.8) for k, (a, b, c) in dict(br=("8c5838", "643820", "2c1820"), bk=("4c4878", "302c58", "14122c"), sk=("ffd8b0", "f0ac78", "8c5450"), sk2=("ffc89c", "e89c70", "804c4c"), bl=("60a8ff", "3070d0", "143470"), rd=("ff5c58", "d8283c", "640f2c"), yl=("ffd24c", "f0a018", "7c4824"), gr=("5cd088", "289858", "104838"), or_=("ffa04c", "e8701c", "743018"), vi=("a878f0", "7044c0", "2c1c68"), gy=("a8b0d8", "7880b0", "343c68")).items()}
BAGP = mat2("f0f6ff", "b8ccf4", "5870b8", "1c2858", "ffffff", "a0b8f0", hard=0, hiw=1.0, line=0.8)
LIQ = mat2("a8f0ff", "50b8e8", "1c5088", "0c2048", "ffffff", "70d0ff", hard=0, hiw=1.0, line=0.4)
SCL = lum("ffffff", 0.0, tex=1, cut=1)
CURT = lum("ffd898", 0.10)
CURT2 = lum("f0b870", 0.0)
SHD = lum("3c1c3c", 0.0, line=0.3)
PLA = mat2("d8e6ff", "98b0e4", "3c5098", "101c48", "ffffff", "8ca4e0", hard=0, hiw=1.0, line=0.8)
ZIPB = mat2("4c8cf8", "2458c0", "0c1f60", "050c28", "d0e4ff", "3c6cd8", hard=0, hiw=0.8, line=0.6)
PWD = mat2("ffffff", "eef0fc", "98a4dc", "2c3870", "ffffff", "ccd4f8", hard=0, hiw=0.2, line=0.5)
LMPG = mat2("2c8c60", "145c44", "082824", "030f10", "c0ffdc", "2c7454", hard=0, hiw=1.0, line=0.8)
WINT = lum("ffffff", 0.0, tex=1)


# ------------------------------------------------------------ палата: стена, лист, мелки
def wallb(X):
    if "wall" not in _D:
        g = Geo()
        g.box((0, 1.0, 14), (60, 1.0, 20), WAL8)
        g.box((0, 0.9, 2.0), (60, 1.0, 4.4), WAL8B)
        g.box((0, 0.35, 4.3), (60, 0.3, 0.45), STRP, ch=0.05)
        g.box((0, -14, -0.05), (60, 30, 0.12), FLR8)
        for i in range(-6, 7):
            g.box((4.4 * i, -14, 0.015), (0.05, 30, 0.02), WAL8)
        _D["wall"] = g.done()
    X.add(_D["wall"])


PC = np.array([0.0, 0.30, 12.4])  # середина листа на стене
circ = lambda x, y, r, n=22, a0=0.0, sq=1.0: [(x + r * cos(a0 + 2 * pi * i / n), y + r * sq * sin(a0 + 2 * pi * i / n)) for i in range(n + 1)]
arc = lambda x, y, r, a, b, n=12, sq=1.0: [(x + r * cos(rad_(mix(a, b, i / n))), y + r * sq * sin(rad_(mix(a, b, i / n)))) for i in range(n + 1)]


def scrib(P, w=0.30, a=35, seed=0):
    """Штриховка мелком внутри многоугольника: туда-сюда."""
    P = np.array(P)
    c, s = cos(rad_(a)), sin(rad_(a))
    Q = P @ np.array([[c, -s], [s, c]])
    q, out_ = rnd(seed), []
    y, k = Q[:, 1].min() + w * 0.6, 0
    n = len(Q)
    while y < Q[:, 1].max() - w * 0.3:
        xs = []
        for i in range(n):
            (x0, y0), (x1, y1) = Q[i], Q[(i + 1) % n]
            if (y0 - y) * (y1 - y) < 0:
                xs.append(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
        if len(xs) >= 2:
            a_, b_ = min(xs) + 0.12 + q.uniform(-0.1, 0.1), max(xs) - 0.12 + q.uniform(-0.1, 0.1)
            out_ += [(a_, y), (b_, y + w * 0.4)] if k % 2 == 0 else [(b_, y), (a_, y + w * 0.4)]
            k += 1
        y += w
    return [tuple(p) for p in np.array(out_) @ np.array([[c, s], [-s, c]])] if out_ else []


BX, BY = -3.05, 0.9  # голова Лёши на листе
CX, CY = 3.10, 0.7  # голова клоуна
BODY = [(BX - 0.75, BY - 1.75), (BX + 0.75, BY - 1.75), (BX + 1.75, BY - 5.4), (BX - 1.75, BY - 5.4)]
CBOD = [(CX - 1.0, CY - 1.9), (CX + 1.0, CY - 1.9), (CX + 1.9, CY - 5.0), (CX - 1.9, CY - 5.0)]
HAIR = [[(BX + 1.62 * cos(rad_(a)), BY + 1.62 * sin(rad_(a))), (BX + 2.1 * cos(rad_(a + 5)), BY + 2.1 * sin(rad_(a + 5)) + 0.1), (BX + 2.55 * cos(rad_(a - 4)), BY + 2.55 * sin(rad_(a - 4)))] for a in np.linspace(8, 172, 21)]


def seg(cx, cy, S_L, k=1.0):
    return [[(cx + x * k, cy + y * k) for x, y in s] for s in S_L]


LETT = {"Л": [[(0, 0), (0.45, 1.6), (0.9, 0)]], "Ё": [[(0.85, 1.6), (0, 1.6), (0, 0), (0.85, 0)], [(0, 0.8), (0.7, 0.8)], [(0.2, 2.0), (0.25, 2.1)], [(0.6, 2.0), (0.65, 2.1)]],
        "Ш": [[(0, 1.6), (0, 0), (1.2, 0), (1.2, 1.6)], [(0.6, 0), (0.6, 1.6)]], "А": [[(0, 0), (0.5, 1.6), (1.0, 0)], [(0.2, 0.6), (0.8, 0.6)]]}


def strokes():
    """(цвет, толщина, точки, начало, конец) — всё, что нарисовано на листе."""
    if "str" in _D:
        return _D["str"]
    L = []
    old = T0 - 9
    add = lambda c, w, P, a=old, b=old + 0.1: L.append((c, w, P, a, b))
    # Лёша: был раньше, стоит со своей капельницей
    add("gr", 0.17, [(-6.2, -7.5), (-4, -7.1), (-1, -7.4), (2, -7.0), (6.2, -7.4)])
    add("gr", 0.15, scrib([(-6.2, -8.6), (6.2, -8.6), (6.2, -7.6), (-6.2, -7.7)], 0.34, 60, 1))
    add("sk", 0.26, scrib(circ(BX, BY, 1.62)[:-1], 0.36, 20, 2))
    add("bk", 0.10, circ(BX, BY, 1.72, 26, 0.4))
    for s in (-1, 1):
        add("bk", 0.09, arc(BX + s * 1.78, BY - 0.05, 0.36, 90 - s * 100, 90 - s * 280 if s > 0 else 90 + 280, 8))
    add("bl", 0.24, scrib(BODY, 0.40, 75, 3))
    add("bk", 0.10, BODY + BODY[:1])
    for s in (-1, 1):
        add("bk", 0.12, [(BX + s * 0.62, BY - 5.4), (BX + s * 0.70, BY - 8.0), (BX + s * 1.35, BY - 8.1)])
    add("bk", 0.12, [(BX - 1.0, BY - 2.6), (BX - 2.2, BY - 3.7), (BX - 2.75, BY - 3.2)])
    add("gy", 0.12, [(BX - 2.85, BY - 8.2), (BX - 2.85, BY + 1.6), (BX - 2.2, BY + 1.6)])  # стойка
    add("bl", 0.20, scrib([(BX - 2.7, BY + 1.3), (BX - 1.75, BY + 1.3), (BX - 1.75, BY + 0.1), (BX - 2.7, BY + 0.1)], 0.3, 10, 4)) if False else None
    # имя
    x, a, d = -5.7, NAME[0], (NAME[1] - NAME[0]) / 9
    for ch in "ЛЁША":
        w = {"Л": 0.9, "Ё": 0.85, "Ш": 1.2, "А": 1.0}[ch]
        for s in LETT[ch]:
            add("rd", 0.16, [(x + p[0] * 1.35, 5.2 + p[1] * 1.35) for p in s], a, a + d)
            a += d
        x += (w + 0.45) * 1.35
    # солнце
    add("yl", 0.22, scrib(circ(4.4, 6.6, 1.25)[:-1], 0.34, 30, 6))
    for i in range(9):
        b = 2 * pi * i / 9 + 0.2
        add("yl", 0.15, [(4.4 + 1.6 * cos(b), 6.6 + 1.6 * sin(b)), (4.4 + 2.3 * cos(b), 6.6 + 2.3 * sin(b))])
    # клоун рисуется, пока Лёша говорит
    a = T2 - 0.05
    C_ = [("sk2", 0.26, scrib(circ(CX, CY, 1.62)[:-1], 0.36, 20, 7), 0.22), ("bk", 0.10, circ(CX, CY, 1.72, 26, 1.0), 0.14)]
    for s in (-1, 1):
        C_.append(("or_", 0.20, [(CX + s * (1.7 + 0.55 * k_ * cos(j * 0.9)), CY + 0.5 + 0.6 * k_ * sin(j * 0.9)) for j, k_ in enumerate(np.linspace(1.5, 0.3, 18))], 0.13))
    for c_, w, P, d in C_:
        add(c_, w, P, a, a + d)
        a += d
    # хороший клоун: колпак, костюм, галстук
    a, dd = GOOD[0], (GOOD[1] - GOOD[0]) / 5
    hat = [(CX - 1.15, CY + 1.45), (CX + 1.15, CY + 1.45), (CX + 0.35, CY + 4.1)]
    for c_, w, P, k_ in (("bl", 0.22, scrib(hat, 0.36, 10, 8), 0.8), ("bk", 0.10, hat + hat[:1], 0.5), ("vi", 0.24, scrib(CBOD, 0.40, 105, 9), 1.4), ("bk", 0.10, CBOD + CBOD[:1], 0.6), ("bk", 0.12, [(CX - 1.2, CY - 2.7), (CX - 2.6, CY - 2.0), (CX - 2.9, CY - 1.0)], 0.35), ("bk", 0.12, [(CX + 1.2, CY - 2.7), (CX + 2.6, CY - 2.0), (CX + 2.9, CY - 1.0)], 0.35), ("bk", 0.13, [(CX - 0.7, CY - 5.0), (CX - 0.8, CY - 7.6), (CX - 1.7, CY - 7.7)], 0.3), ("bk", 0.13, [(CX + 0.7, CY - 5.0), (CX + 0.8, CY - 7.6), (CX + 1.7, CY - 7.7)], 0.3)):
        add(c_, w, P, a, a + dd * k_)
        a += dd * k_
    _D["str"] = [s for s in L if s and len(s[2]) > 1]
    # монеты: появляются по одной и сыплются в руки
    q = rnd(5)
    _D["coin"] = [(q.uniform(CX - 3.3, CX + 2.6), EURO[0] + (EURO[1] - EURO[0]) * i / 13, q.uniform(0.46, 0.62)) for i in range(13)]
    return _D["str"]


def polar(P, u, n=None):
    """Точки ломаной до доли u, сглажено шагом."""
    P = np.array(P, "f8")
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    m = max(3, int(L[-1] * u / 0.30) + 2) if n is None else n
    s = np.linspace(0, L[-1] * u, m)
    return np.stack([np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1])], 1)


def draw(g, c, w, P, u, t, sd, z=0.0, k=0.035):
    """Штрих мелка на стене: дрожит, как в мультике из листов."""
    Q = polar(P, u)
    q = rnd(sd * 7 + int(t * 7) % 3)
    Q = Q + q.uniform(-k, k, Q.shape)
    g.tube([(PC[0] + x, PC[1] - 0.03 - z, PC[2] + y) for x, y in Q], w * 0.5, CR[c], 5)
    return Q[-1]


def crayon(X, c, p, a=30):
    if "cry" not in _D:
        _D["cry"] = {}
    if c not in _D["cry"]:
        g = Geo()
        g.lathe([(0, 0), (0.10, 0.02), (0.40, 1.0), (0.40, 1.05)], WAX[c], None, 24)
        g.lathe([(0.44, 1.05), (0.44, 5.2)], WAX[c], None, 24)
        for z in (1.5, 4.7):
            g.lathe([(0.45, z), (0.46, z + 0.05), (0.46, z + 0.25), (0.45, z + 0.3)], WAX["bk"], None, 24)
        g.lathe([(0.40, 5.2), (0.40, 5.4), (0.32, 5.5), (0, 5.5)], WAX[c], None, 24)
        _D["cry"][c] = g.done()
    d = unit(np.array([0.55, -0.62, 0.62]))
    X.add(_D["cry"][c], T_(PC[0] + p[0], PC[1] - 0.06, PC[2] + p[1]) @ t01.stand(d, a))


def face(g, t, x, y, op, sm=1.0, eye="bk", happy=0.0, seed=50):
    """Глаза и рот: op — насколько открыт рот."""
    bl = 0.12 if (t * 0.62) % 1 < 0.05 else 1.0
    for s in (-1, 1):
        if happy > 0.5:
            draw(g, eye, 0.12, arc(x + s * 0.62, y + 0.22, 0.30, 20, 160, 6), 1, t, seed + s, 0.22)
        else:
            draw(g, eye, 0.30, circ(x + s * 0.62, y + 0.32, 0.15, 8, 0, bl), 1, t, seed + s, 0.24, 0.015)
        draw(g, eye, 0.08, arc(x + s * 0.62, y + 0.62, 0.36, 40, 140, 5), 1, t, seed + 3 + s, 0.22)
    if op < 0.12:
        draw(g, "rd", 0.18, arc(x, y - 0.35, 0.78 * sm, 205, 335, 9), 1, t, seed + 8, 0.22)
    else:
        P = arc(x, y - 0.55, 0.62 * sm, 180, 360, 9, op * 1.4) + arc(x, y - 0.55, 0.62 * sm, 0, 180, 6, 0.12)
        draw(g, "bk", 0.22, scrib(P, 0.17, 0, 3), 1, t, seed + 9, 0.20, 0.01) if len(scrib(P, 0.17, 0, 3)) > 1 else None
        draw(g, "rd", 0.12, P + P[:1], 1, t, seed + 8, 0.26, 0.02)


def euro(g, t, x, y, r, sd):
    draw(g, "yl", 0.26, scrib(circ(x, y, r)[:-1], 0.24, 25, 3), 1, t, sd, 0.27, 0.01)
    draw(g, "or_", 0.09, circ(x, y, r, 14), 1, t, sd + 1, 0.29, 0.02)
    draw(g, "bk", 0.09, arc(x + 0.05, y, r * 0.52, 50, 310, 8), 1, t, sd + 2, 0.31, 0.01)
    for d in (-0.07, 0.07):
        draw(g, "bk", 0.07, [(x - r * 0.72, y + d * 2), (x + r * 0.15, y + d * 2)], 1, t, sd + 3, 0.31, 0.005)


def init1():
    if "pl1" in _D:
        return
    t07.init5()
    tx = Tex(256, 256)
    tx.add("no", 4, 4, lambda c: None, 8)
    g = Geo()
    n, m = 14, 18  # лист, углы чуть отстают от стены
    x, y = np.meshgrid(np.linspace(-6.9, 6.9, n + 1), np.linspace(-9.1, 9.1, m + 1), indexing="ij")
    cr_ = 0.16 * (np.abs(x) / 6.9) ** 6 * (np.abs(y) / 9.1) ** 6
    P = np.stack([PC[0] + x, PC[1] - cr_, PC[2] + y], -1)
    N = np.zeros_like(P)
    N[..., 1] = -1
    grid(g, P, N, SHT, np.full(P.shape[:2] + (2,), -1.0))
    for sx, sy, a in ((-1, 1, 40), (1, 1, -42), (-1, -1, -38), (1, -1, 44)):
        g.box((0, 0, 0), (2.4, 0.03, 0.8), TAPE, T_(PC[0] + sx * 6.7, PC[1] - 0.14, PC[2] + sy * 8.9) @ R_("y", a))
    _D["sheet"] = g.done()
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.52, -0.66, 0.54), fog=(20, 34, 84, 80.0, 300.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.1, hgt=20.0, dark=0.5)
    pl.tn = np.array([0.72, 0.78, 0.94])
    _D["pl1"] = pl


def page(X, t, speak=0.0):
    """Всё, что на листе в миг t."""
    g = Geo()
    tip = None
    for i, (c, w, P, a, b) in enumerate(strokes()):
        u = cl((t - a) / (b - a))
        if u > 0:
            e = draw(g, c, w, P, u, t, i, 0.012 * (i % 3) + (0.13 if c in ("bk", "gy") else 0))
            if u < 1:
                tip = (c, e)
    # Лёша
    hop = 0.0
    face(g, t, BX, BY, speak, 1.0, happy=0.0)
    wave = 24 * sin(t * 9) * (t > NAME[1] - 0.6)
    e = np.array([BX + 2.2, BY - 2.6])
    h = e + np.array([cos(rad_(62 + wave)), sin(rad_(62 + wave))]) * 1.35
    draw(g, "bk", 0.12, [(BX + 1.0, BY - 2.6), tuple(e), tuple(h)], 1, t, 90)
    draw(g, "sk", 0.34, circ(*h, 0.16, 7), 1, t, 91, 0.10, 0.02)
    # волосы: на месте, потом осыпаются
    q = rnd(11)
    for i, H in enumerate(HAIR):
        t0 = BALD + 0.022 * ((i * 8) % 21)
        s = t - t0
        if s < 0:
            draw(g, "br", 0.20, H, 1, t, 120 + i, 0.05)
        elif s < 1.2:
            P = np.array(H)
            c_ = P.mean(0)
            a = rad_(q.uniform(-260, 260) * s)
            R2 = np.array([[cos(a), -sin(a)], [sin(a), cos(a)]])
            P = (P - c_) @ R2.T + c_ + [q.uniform(-1.6, 1.6) * s, 0.8 * s - 9.5 * s * s]
            y = 0.06 + 2.6 * s * q.uniform(0.4, 1.2)
            if PC[2] + P[:, 1].min() > 0.3:
                g.tube([(PC[0] + x, PC[1] - y, PC[2] + z) for x, z in P], 0.10, WAX["br"], 6)
        else:
            q.uniform(0, 1, 3) if False else None
    # клоун
    if t > T2 + 0.40:
        good = t > GOOD[0]
        face(g, t, CX, CY, 0.55 * (0.5 + 0.5 * sin(t * 13)) if EURO[0] < t else 0.0, 1.15, happy=1.0 if good else 0.0, seed=70)
    for i, (x, a, r) in enumerate(_D["coin"]):
        s = t - a
        if s > 0:
            y = max(CY - 6.6 + 0.62 * (i % 4), 8.0 - 3 * s - 9 * s * s)
            x_ = mix(x, CX + (-2.7 + 1.75 * (i % 4)) * 1.0, cl(s / 0.9))
            euro(g, t, x_, y, r, 200 + 5 * i)
    if g.V:
        X.add(g.done())
    return tip


def ward(X, t):
    wallb(X)
    X.add(_D["sheet"])


def nose8(X, t):
    """Тот самый красный нос прилетает и садится на рисунок."""
    f = in_(t, LOL - 0.24, LOL, 1.7)
    if f <= 0:
        return
    n = t - LOL
    p = np.array([PC[0] + CX, PC[1] - 0.35, PC[2] + CY - 0.12])
    p = vlerp(p + np.array([1.5, -13.0, -6.0]), p, f)
    s = 0.62 * (1 + (0.35 * exp(-n * 9) * cos(n * 38) if n > 0 else 0))
    X.add(t07._D["nose"], T_(*p) @ R_("x", 90) @ S_(s, s, s * 0.85))


def talk(t, W):
    """Рот по словам: открыт на каждом."""
    import json as js

    for a, b in W:
        if a <= t < b:
            u = (t - a) / (b - a)
            return 0.25 + 0.75 * abs(sin(pi * u * max(1, round((b - a) / 0.17))))
    return 0.0


def words(a, b):
    from vremya import SL

    return [(x, y) for _, x, y in SL if a - 0.01 <= x < b]


def s1(t):
    """Лист на стене; у нарисованного мальчика осыпаются волосы, мелок подписывает: «ЛЁША»."""
    init1()
    X = Heap()
    ward(X, t)
    tip = page(X, t)
    if tip:
        crayon(X, tip[0], tip[1], 30 + 20 * sin(t * 30))
    X.light((-7.0, -13.0, 19.0), "ffe8c0", 34.0, 0.55, (0.40, 0.70, -0.38), 0.50)
    u = io_(t, T0, BALD + 0.35)
    v = io_(t, NAME[0] - 0.25, NAME[0] + 0.40)
    E = vlerp(vlerp((-6.6, -15.0, 11.6), (-3.6, -10.4, 13.2), u), (-2.6, -14.6, 13.8), v)
    A = vlerp(vlerp((-1.8, 0, 11.6), (-3.0, 0, 12.6), u), (-1.9, 0, 12.7), v)
    return _D["pl1"], X, (E, A, 45, mix(-4.0, 2.0, u) * (1 - v)), ((-1.0, -2, 11.0), 13.0), None


def s2(t):
    """Лёша говорит, рядом рисуется клоун, нос садится на место, сыплются нарисованные монеты."""
    init1()
    X = Heap()
    ward(X, t)
    tip = page(X, t, talk(t, words(T2, T3)))
    if tip:
        crayon(X, tip[0], tip[1], 30 + 20 * sin(t * 30))
    nose8(X, t)
    X.light((-7.0, -13.0, 19.0), "ffe8c0", 34.0, 0.55, (0.40, 0.70, -0.38), 0.50)
    u = io_(t, T2 + 0.1, LOL + 0.1)
    v = io_(t, EURO[0] - 0.3, EURO[0] + 0.5)
    E = vlerp(vlerp((-4.6, -10.6, 11.6), (0.6, -15.4, 13.2), u), (1.0, -17.0, 12.8), v)
    A = vlerp(vlerp((-2.6, 0, 11.8), (0.3, 0, 12.1), u), (0.2, 0, 11.3), v)
    sh = shake(t, [(LOL, 0.05, 6.0)])
    return _D["pl1"], X, (E + sh, A + sh * 0.6, 45, mix(3.0, -1.0, u)), ((0, -2, 11.0), 13.0), None


# ------------------------------------------------------------ капельница
def scaleart(c):
    """Шкала на пакете, 12 на 17."""
    c.drawRect(skia.Rect.MakeWH(12, 17), pt("ffffff", 0.0))
    for i, s in enumerate(("1 ГОД", "6 МЕС", "3 МЕС", "1 МЕС")):
        y = 1.4 + 4.4 * i
        red = i == 3
        c.drawRect(skia.Rect.MakeXYWH(0.3, y - 0.14, 3.2 if not red else 4.0, 0.28), pt("e02434" if red else "1c2c68"))
        lab(c, s, 8.0, y, 2.0 if not red else 2.3, BLACK(), pt("e02434" if red else "1c2c68"))
        if i < 3:
            for j in range(1, 4):
                c.drawRect(skia.Rect.MakeXYWH(0.3, y + 1.1 * j - 0.08, 1.6, 0.16), pt("1c2c68"))


LEV = lambda i: 19.3 - 1.95 * i


def init3():
    if "pl3" in _D:
        return
    init1()
    tx = Tex(1024, 1200)
    tx.add("scl", 12, 17, scaleart, 62)
    g = Geo()
    g.tube([(-3.9, 0.6, 0), (-3.9, 0.6, 24)], 0.22, CHRM, 16)  # стойка
    g.tube([(-3.9, 0.6, 21.5), (-2.6, 0.2, 22.3), (0, 0.1, 22.4), (0.0, 0.1, 21.6)], 0.16, CHRM, 12)
    pillow(g, (0, 0, 16.2), (3.05, 0.72, 4.9), BAGP, 3.6, None, 50, 26)
    g.box((0, 0, 20.9), (3.4, 0.30, 1.3), BAGP, ch=0.10)
    g.tube([(0.45 * cos(a), 0.1, 21.2 + 0.35 * sin(a)) for a in np.linspace(0, 2 * pi, 17)], 0.09, BAGP, 8)
    g.lathe([(0.42, 10.4), (0.42, 11.6), (0.30, 11.7), (0, 11.7)], CASE, None, 24)
    for z in (6.6, 10.3):  # капельная камера
        g.lathe([(0.85, z), (0.95, z + 0.08), (0.95, z + 0.3), (0.85, z + 0.38), (0, z + 0.38)], CASE, None, 30)
    for i in range(8):
        a = 2 * pi * i / 8
        g.tube([(0.85 * cos(a), 0.85 * sin(a), 6.8), (0.85 * cos(a), 0.85 * sin(a), 10.4)], 0.03, PLA, 6)
    g.lathe([(0.78, 6.9), (0.78, 7.9), (0, 7.9)], LIQ, None, 30)
    g.tube([(0, 0, 6.6), (0.05, 0, 5.2), (0.6, -0.2, 3.0), (1.8, -0.5, 0.8), (3.5, -0.8, -0.5)], 0.17, PLA, 10)
    _D["drip"] = g.done()
    g = Geo()
    INK, REDI = lum("1c2c68", 0.0), lum("e02434", 0.15)
    for i, w in enumerate(("1 ГОД", "6 МЕС", "3 МЕС", "1 МЕС")):
        z = LEV(i)
        g.box((-1.85, -0.80, z), (1.1 if i < 3 else 1.4, 0.05, 0.13), REDI if i == 3 else INK)
        h = 0.80 if i < 3 else 0.95
        text3(w, BLACK(), h * min(1, 3.0 / lwid(w, h, BLACK())), 0.05, REDI if i == 3 else INK, REDI if i == 3 else INK, 0.0, T_(0.70, -0.80, z - 0.30), g)
        if i < 3:
            for j in range(1, 4):
                g.box((-2.1, -0.80, z - (LEV(0) - LEV(1)) * j / 4), (0.6, 0.05, 0.07), INK)
    _D["scl"] = g.done()
    pl = Place.__new__(Place)
    pl.__dict__.update(_D["pl1"].__dict__)
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.52, -0.66, 0.54), fog=(20, 34, 84, 80.0, 300.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.1, hgt=24.0, dark=0.5)
    pl.tn = np.array([0.66, 0.74, 0.96])
    _D["pl3"] = pl


def s3(t):
    """Пакет капельницы пустеет: год, полгода, три месяца — и замирает у красной черты «1 МЕС»."""
    init3()
    X = Heap()
    wallb(X)
    X.add(_D["sheet"], T_(6.4, 0, 1.0))
    keep = PC.copy()
    PC[:] = keep + [6.4, 0, 1.0]
    page(X, t)
    X.add(t07._D["nose"], T_(PC[0] + CX, PC[1] - 0.35, PC[2] + CY - 0.12) @ R_("x", 90) @ S_(0.62, 0.62, 0.53))
    PC[:] = keep
    D_ = T_(-1.2, -7.6, 0)
    X.add(_D["drip"], D_).add(_D["scl"], D_)
    f = io_(t, *FELL)
    z = mix(LEV(-0.1), LEV(3), f)
    _liq(X, D_, z)
    # капли
    per = mix(0.16, 0.62, f)
    ph = ((t - T3) / per) % 1.0
    zc = 10.3 - 2.3 * ph * ph
    X.ball(LIQ, tuple((D_ @ np.array([0, -0.4, zc, 1]))[:3]), 0.24 if ph > 0.15 else 0.24 * ph / 0.15)
    red = t > MON
    if red:
        X.light((-2.6, -10.6, 14.6), "ff5c5c", 6.0, 0.9 * (0.6 + 0.4 * cos((t - MON) * 12)))
    X.light((-9.0, -18.0, 23.0), "fff0d0", 34.0, 0.80, (0.40, 0.62, -0.50), 0.50)
    u = io_(t, T3, MON + 0.1)
    E = vlerp((-4.4, -20.8, 14.0), (0.0, -18.4, 13.4), u)
    A = vlerp((-0.9, -7, 14.8), (-0.9, -7, 13.7), u)
    return _D["pl3"], X, (E, A, 45, mix(-4.0, 1.0, u)), ((0, -6, 12.0), 14.0), None


def _liq(X, D_, z):
    g = Geo()
    n, m = 24, 16
    x, v = np.meshgrid(np.linspace(-2.72, 2.72, n + 1), np.linspace(0, 1, m + 1), indexing="ij")
    zz = 11.75 + (z - 11.75) * v
    e = np.clip(1 - np.abs(x / 3.05) ** 3.6 - np.abs((zz - 16.2) / 4.9) ** 3.6, 0, 1) ** (1 / 3.6)
    P = np.stack([x * (0.55 + 0.45 * np.clip(e * 1.6, 0, 1)), -0.72 * e - 0.035, zz], -1)
    N = np.stack([x / 6, np.full(x.shape, -1.0), np.zeros(x.shape)], -1)
    N /= np.linalg.norm(N, axis=-1, keepdims=True)
    grid(g, P, N, LIQ, np.full(P.shape[:2] + (2,), -1.0))
    X.add(g.done(), D_)


# ------------------------------------------------------------ театр теней
def shade(g, P, z=0.0, m=None):
    g.face([(x, -z, y) for x, y in P], m or SHD)


def fig(g, x, y, k, a, m=None):
    """Силуэт ребёнка: голова, уши-хвостики, плечи, руки вверх. a — подскок рук."""
    e = lambda cx, cy, rx, ry, n=22: [(x + k * (cx + rx * cos(b)), y + k * (cy + ry * sin(b))) for b in np.linspace(0, 2 * pi, n + 1)[:-1]]
    shade(g, e(0, 2.6, 0.92, 1.02), 0.02, m)
    shade(g, [(x + k * u, y + k * v) for u, v in ((-1.25, -2.2), (1.25, -2.2), (1.05, 1.0), (0.4, 1.7), (-0.4, 1.7), (-1.05, 1.0))], 0.02, m)
    return e


def s4(t):
    """Ширма светится изнутри: тень клоуна жонглирует, тени детей подпрыгивают; красный только нос."""
    init1()
    X = Heap()
    g = Geo()
    g.box((0, -14, -0.05), (60, 40, 0.12), FLR8)
    g.box((0, 5, 14), (60, 1.0, 30), WAL8)
    n = 40
    for i in range(n):  # складки ткани
        x0, x1 = -9 + 18 * i / n, -9 + 18 * (i + 1) / n
        f = lambda x: 0.22 * sin(x * 2.3 + 0.3 * sin(t * 2))
        g.face([(x0, f(x0), 2.2), (x1, f(x1), 2.2), (x1, f(x1), 21.0), (x0, f(x0), 21.0)], CURT if sin(x0 * 2.3 + 0.9) > -0.35 else CURT2)
    for z in (2.0, 21.2):
        g.tube([(-9.4, 0, z), (9.4, 0, z)], 0.22, CHRM, 12)
    for s in (-1, 1):
        g.tube([(s * 9.4, 0, 0.4), (s * 9.4, 0, 21.4)], 0.26, CHRM, 12)
        g.tube([(s * 9.4, -2.0, 0.4), (s * 9.4, 2.0, 0.4)], 0.22, CHRM, 12)
        for y in (-2.0, 2.0):
            g.lathe([(0, -0.2), (0.4, -0.2), (0.4, 0.2), (0, 0.2)], BLKG, T_(s * 9.4, y, 0.4) @ R_("y", 90), 20)
    # клоун
    y0 = -0.45
    S = Geo()
    k, b = 2.05, t - T4
    hop = 0.35 * abs(sin(b * 9))
    cx, cz = -0.2, 9.6 + hop
    E = fig(S, cx, cz, k, 0)
    for s in (-1, 1):  # лохмы и воротник
        for hx, hz, hr in ((1.02, 3.10, 0.36), (1.30, 2.72, 0.42), (1.36, 2.22, 0.40), (1.08, 1.82, 0.36)):
            shade(S, E(s * hx, hz, hr, hr), 0.03)
        ang = 38 * sin(b * 9 + s * 1.5)
        a0 = np.array([cx + s * k * 0.95, cz + k * 0.8])
        el = a0 + k * np.array([s * 1.05, -0.55])
        ha = el + k * np.array([s * cos(rad_(55 + ang)), sin(rad_(55 + ang))]) * 1.15
        for p, q_, w in ((a0, el, 0.30), (el, ha, 0.24)):
            d = unit(q_ - p)
            m = np.array([-d[1], d[0]]) * w * k
            shade(S, [tuple(p - m), tuple(q_ - m * 0.8), tuple(q_ + m * 0.8), tuple(p + m)], 0.02)
        shade(S, [(ha[0] + 0.52 * cos(a), ha[1] + 0.52 * sin(a)) for a in np.linspace(0, 2 * pi, 15)[:-1]], 0.02)
    shade(S, [(cx + k * u, cz + k * v) for u, v in ((-0.78, 3.35), (0.78, 3.35), (0.32, 5.1))], 0.03)
    shade(S, [(cx + k * (0.32 + 0.26 * cos(a)), cz + k * (5.15 + 0.26 * sin(a))) for a in np.linspace(0, 2 * pi, 15)[:-1]], 0.03)
    for i in range(3):  # мячи
        a = 2 * pi * (b * 0.95 + i / 3)
        S.lathe([(0.72 * cos(c_), 0.72 * sin(c_)) for c_ in np.linspace(-pi / 2, pi / 2, 9)], SHD, T_(cx + 4.4 * cos(a), -0.1, cz + 9.0 + 2.6 * sin(a) - 0.6) @ S_(1, 0.1, 1), 18)
    # дети
    q = rnd(3)
    for i, (x, kk) in enumerate(((-7.2, 1.35), (-4.4, 1.1), (4.0, 1.2), (6.8, 1.45))):
        h = 0.9 * abs(sin(b * (7.5 + i) + i * 1.3))
        z = 4.6 + h
        E = fig(S, x, z, kk, 0)
        if i % 2:
            for s in (-1, 1):
                shade(S, E(s * 1.2, 2.9, 0.34, 0.62), 0.03)
        for s in (-1, 1):
            a = rad_(62 + 22 * sin(b * 14 + i + s))
            p = np.array([x + s * kk * 0.9, z + kk * 0.9])
            r = p + kk * 1.9 * np.array([s * cos(a), sin(a)])
            m = np.array([-(r - p)[1], (r - p)[0]])
            m = m / np.linalg.norm(m) * 0.24 * kk
            shade(S, [tuple(p - m), tuple(r - m), tuple(r + m), tuple(p + m)], 0.02)
    X.add(g.done()).add(S.done(), T_(0, y0, 0))
    ns = 0.80 + 0.14 * sin(b * 18)
    X.add(t07._D["nose"], T_(cx, y0 - 0.45, cz + k * 2.5) @ R_("x", 90) @ S_(ns))
    X.light((0, -4.5, 9.0), "ffd890", 22.0, 0.75)
    X.light((-8.0, -14.0, 20.0), "b8d0ff", 34.0, 0.35, (0.40, 0.70, -0.38), 0.50)
    u = io_(t, T4, T5)
    E = np.array([2.6 - 2.4 * u, -20.5 + 1.8 * u, 10.8])
    A = np.array([0.0, 0, 9.6])
    return _D["pl1"], X, (E, A, 45, 3.0 * sin(b * 4.5)), ((0, -2, 10.0), 15.0), None


# ------------------------------------------------------------ стол: пакет под папкой
def foldart(c):
    c.drawRect(skia.Rect.MakeWH(22, 29), pt("d8283c"))
    c.drawPath(rr(0.8, 0.8, 20.4, 27.4, 0.6), pt("ff7a78", 1, 0.18))
    c.drawRect(skia.Rect.MakeXYWH(2.4, 4.2, 17.2, 9.6), pt("fff8ee"))
    lab_(c, "ПОСЁЛОК", 11, 7.0, 3.0, 15.4, "20264c")
    lab_(c, "24 000 000 €", 11, 11.0, 2.4, 15.0, "d8283c")
    c.save(), c.translate(11, 20.6), c.rotate(-10)
    c.drawPath(rr(-8.6, -2.5, 17.2, 5.0, 0.6), pt("fff0e0", 1, 0.5))
    lab_(c, "ОДОБРЕНО", 0, 0.1, 3.0, 14.8, "fff0e0")
    c.restore()


def cityart(c):
    """Ночная Москва с высоты, 60 на 80."""
    w, h = 60, 80
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["060a26", "14225c", "2c4c9c", "4c78c8"], [0, 0.35, 0.62, 0.8])))
    q = rnd(21)
    for i in range(80):
        c.drawCircle(q.uniform(0, w), q.uniform(0, 38), q.uniform(0.06, 0.2), pt("ffffff", q.uniform(0.4, 1)))
    c.drawCircle(43, 14, 7.0, pt("fff4d0", 0.12)), c.drawCircle(43, 14, 4.2, pt("fff4d0")), c.drawCircle(41.6, 13, 0.9, pt("e8dcb0")), c.drawCircle(44.4, 15.8, 0.6, pt("e8dcb0"))
    for col, y0, lo, hi, wn, a_ in (("2a4690", 62, 8, 26, "ffe0a0", 0.5), ("182c68", 70, 6, 24, "ffc860", 0.8), ("0c1840", 80, 8, 22, "ffb03c", 1)):
        x = -3.0
        while x < w:
            a, b = q.uniform(4, 9), q.uniform(lo, hi)
            c.drawRect(skia.Rect.MakeXYWH(x, y0 - b, a, h), pt(col))
            for i in range(int(a / 1.5)):
                for j in range(int((h - y0 + b) / 2.0)):
                    if q.random() < 0.36:
                        c.drawRect(skia.Rect.MakeXYWH(x + 0.5 + i * 1.45, y0 - b + 1.0 + j * 2.0, 0.75, 1.05), pt(wn, a_))
            x += a + q.uniform(0, 1.6)
    # высотка со шпилем
    for x, y, a in ((10, 44, 9), (12, 34, 5), (13.3, 27, 2.4)):
        c.drawRect(skia.Rect.MakeXYWH(x, y, a, h), pt("20357c"))
        for i in range(int(a / 1.3)):
            for j in range(12):
                if q.random() < 0.5 and y + 1.2 + j * 2 < 62:
                    c.drawRect(skia.Rect.MakeXYWH(x + 0.4 + i * 1.3, y + 1.2 + j * 2, 0.6, 1.0), pt("ffd880"))
    c.drawPath(poly([(13.6, 27), (15.4, 27), (14.5, 17)]), pt("20357c")), c.drawCircle(14.5, 16.8, 0.42, pt("ff4a4a"))


def plq8(c):
    c.drawPath(rr(0, 0, 20, 5, 0.5), pt("e8c068"))
    c.drawPath(rr(0.3, 0.3, 19.4, 4.4, 0.4), pt("6c4020", 1, 0.16))
    lab_(c, "БАШНЯ · 36 ЭТАЖ", 10, 2.6, 2.1, 17, "4c2c18")


def packet(k=1.0):
    """Пакетик с застёжкой: сверху плёнка, снизу порошок."""
    g = Geo()
    pillow(g, (0, 0, 0.16), (1.75 * k, 2.30 * k, 0.17), PLA, 6.0, None, 44, 12)
    def f(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]
        top_ = 0.55 + 0.16 * np.sin(x * 2.1 + 0.6) + 0.10 * np.sin(x * 4.7)
        q = np.stack([np.abs(x) - 1.18, np.maximum(y - top_ + 0.4, -y - 1.72), np.abs(z - 0.16) - 0.06], -1)
        d = np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - 0.34
        return d + 0.05 * np.sin(x * 3.4 + 1) * np.sin(y * 3.1) + 0.02 * np.sin(x * 9) * np.sin(y * 8)

    a = g.done()
    b = mesh(f, (-1.9, -2.4, -0.1), (1.9, 1.2, 0.95), 0.07, PWD, lambda v: np.full((len(v), 2), -1.0))
    g = Geo()
    g.box((0, 1.78, 0.36), (3.36, 0.34, 0.12), ZIPB, ch=0.03), g.box((0, 2.06, 0.34), (3.36, 0.07, 0.10), ZIPB)
    for s, x in ((-1, -1.2), (1, 0.95)):
        F.limb(g, [(x, 1.4, 0.36), (x + 0.12, 0.7, 0.52), (x + 0.05 * s, 0.2, 0.60)], [(0.05, 0.02)] * 3, CASE, 6, 60, (1, 0, 0))
    return [a, b, g.done()]


def lamp():
    """Настольная лампа: голова отдельно, ноль — в шарнире, светит вдоль −z."""
    g = Geo()
    g.lathe([(0, 0), (2.0, 0), (2.0, 0.35), (1.8, 0.5), (0.4, 0.6), (0.3, 0.9)], GOL, None, 48)
    g.tube([(0, 0, 0.6), (0.4, 0.2, 4.0), (0.2, 0.0, 7.6)], 0.17, GOL, 12)
    g.lathe([(0, -0.42), (0.42, 0), (0, 0.42)], GOL, T_(0.2, 0, 7.6), 20)
    h = Geo()
    h.lathe([(0.35, 0.9), (0.55, 0.6), (1.0, 0.2), (2.05, -1.9), (2.15, -2.0), (2.0, -2.0), (0.9, 0.05), (0, 0.4)], LMPG, None, 48)
    h.lathe([(0.35, 0.9), (0.30, 1.3), (0, 1.35)], GOL, None, 24)
    h.lathe([(0.75 * cos(a), -0.75 + 0.75 * sin(a)) for a in np.linspace(-pi / 2, pi / 2, 11)], lum("fff4cc", 0.95), None, 24)
    return g.done(), h.done()


def specs():
    """Очки шефа в золотой оправе, лежат стёклами вперёд."""
    g = Geo()
    for s in (-1, 1):
        a = np.linspace(0, 2 * pi, 37)
        P = [(s * 1.15 + 0.92 * cos(b), 0.0, 0.80 + 0.74 * sin(b)) for b in a]
        g.tube(P, 0.085, GOL, 8)
        g.face([(p[0], 0.02, p[2]) for p in P[:-1]], SHLL), g.face([(p[0], 0.02, p[2]) for p in P[:-1]][::-1], SHLL)
        g.tube([(s * 2.07, 0, 1.1), (s * 2.25, 0.5, 1.15), (s * 2.2, 3.2, 1.0), (s * 2.15, 4.0, 0.2)], 0.075, GOL, 8)
    g.tube([(-0.26, 0, 1.0), (0, -0.05, 1.18), (0.26, 0, 1.0)], 0.08, GOL, 8)
    return g.done()


def init5():
    if "pl5" in _D:
        return
    tx = Tex(4096, 5200)
    tx.add("fld", 22, 29, foldart, 60), tx.add("city", 60, 80, cityart, 38), tx.add("plq", 20, 5, plq8, 40)
    g = Geo()
    g.box((0, 0, 0.30), (7.6, 10.0, 0.60), t07.SPRR, ch=0.08)
    g.box((0.12, -0.12, 0.30), (7.5, 9.9, 0.36), SHT)
    quad(g, (-3.75, -4.95, 0.612), (1, 0, 0), (0, 1, 0), 7.5, 9.9, mat2("ffffff", "d8c8d8", "6c4c80", "1c1238", "ffffff", "a884b0", tex=1, hiw=0.1, line=0.6), tx.full("fld"))
    _D["fld"] = g.done()
    _D["pack"], _D["lamp"], _D["spec"] = packet(), lamp(), specs()
    g = Geo()  # окно башни: рама, стекло-город, подоконник
    W, H, z0 = 15.0, 20.0, 5.0
    quad(g, (-22, 9.0, -8), (1, 0, 0), (0, 0, 1), 44, 58.6, WINT, tx.full("city"))
    for s in (-1, 1):
        g.box((s * (W / 2 + 0.4), 0, z0 + H / 2), (0.9, 1.0, H + 1.6), DFR, ch=0.08)
        g.box((s * (W / 2 + 10.8), 0.3, 14), (20, 1.0, 40), t04.WAL7)
    g.box((0, 0, z0 + H + 0.4), (W + 1.7, 1.0, 0.9), DFR, ch=0.08)
    g.box((0, 0, z0 - 0.1), (W + 1.7, 1.0, 0.9), DFR, ch=0.08)
    g.box((0, 0.3, z0 + H + 10), (60, 1.0, 18.4), t04.WAL7)
    g.box((0, 0, z0 + H / 2), (0.7, 0.8, H), DFR, ch=0.06)
    g.box((0, -2.2, z0 - 0.75), (W + 5, 5.0, 0.7), DFR, ch=0.12)
    g.box((0, -0.2, z0 - 6.0), (60, 1.0, 9.8), t04.WAL7)
    for x0, w in ((-6.6, 0.9), (-5.2, 0.35), (2.6, 1.1), (4.4, 0.3)):  # блики на стекле
        g.face([(x0, 0.12, z0 + 0.6), (x0 + w, 0.12, z0 + 0.6), (x0 + w + 4.0, 0.12, z0 + H), (x0 + 4.0, 0.12, z0 + H)], lum("c8dcff", 0.0, line=0)) if False else None
    quad(g, (-2.4, -0.53, z0 + H + 0.12) if False else (3.2, -0.53, z0 - 0.42), (1, 0, 0), (0, 0, 1), 3.6, 0.9, PAPM, tx.full("plq"))
    _D["win"] = g.done()
    g = Geo()  # накладка ручки остаётся, рычаг отваливается
    g.box((0, 0, 0), (0.62, 0.24, 2.6), CASE, ch=0.06)
    g.lathe([(0.34, 0), (0.34, 0.3), (0, 0.3)], CHRM, T_(0, -0.12, 0) @ FW, 20)
    for z in (-0.9, 0.9):
        g.lathe([(0.13, 0), (0.13, 0.06), (0, 0.08)], CHRM, T_(0, -0.12, z) @ FW, 12)
    _D["hb"] = g.done()
    g = Geo()
    g.lathe([(0.27, 0), (0.27, 0.62), (0, 0.66)], CASE, FW, 20)
    F.limb(g, [(0, -0.50, 0.1), (0, -0.62, -1.0), (0, -0.60, -2.5), (0, -0.50, -3.3)], [(0.30, 0.20), (0.32, 0.18), (0.32, 0.17), (0.24, 0.15)], CASE, 14, 40, (1, 0, 0))
    _D["hl"] = g.done()
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.56, -0.52, 0.64), fog=(20, 34, 84, 80.0, 300.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.25, hgt=26.0, dark=0.5)
    pl.tn = np.array([0.62, 0.66, 0.88])
    _D["pl5"] = pl


def s5(t):
    """Папка на твоём столе приподнимается, под ней пакетик; лампа поворачивается и щёлкает светом на него."""
    init5()
    X = Heap()
    u = back(t, *LIFT, 0.7)
    slide = io_(t, LIFT[0] + 0.08, LIFT[1] + 0.12)
    X.add(_D["fld"], T_(-3.9 - 1.6 * slide, 0.8, 0.02) @ R_("y", -78 * u) @ T_(3.9, 0, 0) @ R_("z", 3))
    on = t > SNOW
    n = t - SNOW
    j = 0.12 * exp(-n * 8) * abs(sin(n * 26)) if on else 0
    for g in _D["pack"]:
        X.add(g, T_(0.5, 0.1, 0.02 + j) @ R_("z", -14) @ S_(1.25))
    q = rnd(3)  # просыпалось
    for i in range(110):
        a, r = q.uniform(0, 2 * pi), 3.3 + 1.6 * q.random() ** 2
        if u > 0.2:
            X.ball(PWD, (0.6 + r * cos(a) * 0.85, 0.0 + r * sin(a) * 0.95, 0.05), 0.02 + 0.055 * q.random())
    b, h = _D["lamp"]
    P = T_(5.4, 5.2, 0.0)
    X.add(b, P)
    tr = back(t, SNOW - 0.34, SNOW - 0.04, 1.2)
    tgt = np.array([0.5, 0.0, 0.4])
    c_ = (P @ np.array([0.2, 0, 7.6, 1]))[:3]
    d1, d0 = unit(tgt - c_), unit(np.array([0.9, 0.5, -0.35]))
    d = unit(d0 * (1 - tr) + d1 * tr)
    z = -d
    x = unit(np.cross([0, 1, 0.2], z))
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, np.cross(z, x), z, c_
    X.add(h, M)
    if n > 0:
        X.light(tuple(c_ + d * 1.2), "fff0c0", 22.0, 1.6 if n > 0.10 or n < 0.05 else 0.4, tuple(d), 0.80)
    # очки шефа: подъезжают и смотрят на пакет
    f = out(t, LIFT[1] - 0.05, LIFT[1] + 0.35, 2.0)
    if f > 0:
        k = 0.35 * abs(sin(n * 16)) * exp(-n * 8) if on else 0.0
        X.add(_D["spec"], T_(-2.3 - 6.5 * (1 - f), -3.3 - 1.0 * (1 - f), 0.05 + k) @ R_("z", 180 - 38) @ R_("x", 20) @ S_(0.80))
    X.light((-7.0, -9.0, 13.0), "bcd0ff", 28.0, 0.60, (0.45, 0.58, -0.68), 0.44)
    v = io_(t, LIFT[0], SNOW)
    E = vlerp((-3.0, -11.0, 11.4), (0.9, -7.4, 12.6), v)
    A = vlerp((-0.8, 0.0, 1.0), (0.4, -0.6, 0.4), v)
    sh = shake(t, [(SNOW, 0.10, 4.0)])
    return _D["pl5"], X, (E + sh, A + sh * 0.6, 45, mix(-5.0, 2.0, v)), ((0, 0, 2.0), 11.0), None


def s6(t):
    """Окно башни: ручку дёргает, она отваливается и падает на подоконник к пакету. Снаружи ни снежинки."""
    init5()
    X = Heap()
    X.add(_D["win"])
    HP = np.array([1.15, -0.45, 13.2])
    X.add(_D["hb"], T_(*HP))
    r = 0.0
    for t0, d in ((RAT[0], 1), (RAT[0] + 0.34, -1), (RAT[1] - 0.10, 1)):
        m = t - t0
        if 0 < m < 0.34:
            r = 26 * d * sin(pi * min(1, m / 0.17)) * (1 if m < 0.17 else -0.3)
    n = t - SNAP
    zs = 5.0 - 0.40
    if n < 0:
        M = T_(*HP) @ R_("y", r)
    else:  # летит, стучит, ложится
        tf = math.sqrt((HP[2] - zs - 0.4) / 15.0)
        if n < tf:
            z, a = HP[2] - 15 * n * n, 150 * n
        else:
            m = n - tf
            z, a = zs + 0.35 + 1.1 * abs(sin(m * 9)) * exp(-m * 5.5), 0
        w = cl(n / tf)
        M = T_(HP[0] - 0.4 * w, HP[1] - 1.3 * w, z) @ R_("y", 96 * w + (6 * sin((n - tf) * 20) * exp(-(n - tf) * 6) if n > tf else 0)) @ R_("x", 34 * w) @ T_(0, 0, 1.4 * w)
    X.add(_D["hl"], M)
    for g in _D["pack"]:
        X.add(g, T_(-3.4, -2.6, zs + 0.12) @ R_("z", 16) @ R_("x", 14) @ S_(1.0))
    X.light((0, -3.0, 21.0), "a8c4ff", 26.0, 0.5)
    X.light((-8.0, -14.0, 18.0), "ffe6c0", 32.0, 0.75, (0.42, 0.72, -0.40), 0.48)
    X.light((-3.4, -5.0, 8.5), "ffffff", 6.0, 0.6)
    u = io_(t, T6, RAT[0] + 0.3)
    v = io_(t, SNAP + 0.02, SNAP + 0.62)
    E = vlerp(vlerp((-4.4, -12.0, 9.4), (1.8, -15.2, 12.6), u), (-0.4, -13.6, 10.2), v)
    A = vlerp(vlerp((-2.6, 0, 4.9), (0.4, 0, 8.8), u), (-1.0, 0, 5.6), v)
    tf = math.sqrt((HP[2] - zs - 0.4) / 15.0)
    sh = shake(t, [(RAT[0], 0.05, 6.0), (RAT[0] + 0.34, 0.05, 6.0), (SNAP + tf, 0.10, 4.0)])
    return _D["pl5"], X, (E + sh, A + sh * 0.6, 45, mix(-3.0, 1.0, u)), ((0, -2, 10.0), 14.0), None


SHOTS = [(s1, T0, None), (s2, T2, None), (s3, T3, ("рывок", -30, 0, 0.11)), (s4, T4, None), (s5, T5, ("рывок", 0, -30, 0.11)), (s6, T6, None)]
TITLES = []


def top(c, t):
    pass
