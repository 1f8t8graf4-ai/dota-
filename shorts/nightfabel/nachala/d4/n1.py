"""Ролик 1, обычное начало: три участка рядом, танк, счёт, отдел, подпись. Голос — куски живой записи, порядок изменён (см. VO)."""
from lib import *
import zem, tankr, stol, dog, ma, veschi
from stol import PZ
from okno import Layer
from base import SMOKE, DUST
import towers


def _gold(tx, old=towers.drawings):  # золото светлее, без желтизны
    old(tx)
    tx.add("goldg", 4, 40, lambda c: c.drawRect(skia.Rect.MakeLTRB(-1, -1, 5, 41), pt(sh=lin(0, 0, 0, 40, ["ffffff", "fff8e2", "ffe7ac", "ffd07a"], [0, 0.35, 0.72, 1]))), 12)


towers.drawings, towers.NUMF = _gold, lum("ffe9b8", 0.42, tex=1)

# ------------------------------------------------------------ голос: (начало в записи, конец, сдвиг)
VO = [(4.70, 8.35, -4.70), (1.95, 3.35, 1.62), (11.22, 13.35, -3.4), (13.52, 16.3, -3.6), (16.42, 18.35, -3.8), (0.0, 1.95, 15.15), (18.38, 20.4, -1.15)]
TITLES = [
    ([("На", 0.0), ("каком", 0.17), ("из", 0.65), ("этих", 0.81), ("участков", 1.05), ("|ты", 1.67), ("бы", 1.91), ("не", 2.05), ("стал", 2.21), ("строить", 2.47), ("дом?", 3.01)], 3.56),
    ([("Смотри", 3.62), ("внимательно", 3.86)], 5.62),
    ([("Я", 7.9), ("дал", 8.4), ("тебе", 8.66), ("три", 8.92), ("секунды.", 9.26)], 9.94),
    ([("А", 10.0), ("в", 10.3), ("банке", 10.4), ("у", 10.74), ("тебя", 10.88), ("|было", 11.1), ("несколько", 11.46), ("недель.", 11.94)], 12.64),
    ([("И", 12.7), ("целый", 12.86), ("|кредитный", 13.2), ("отдел.", 13.86)], 14.42),
    ([("Тебя", 15.15), ("уволят", 15.47), ("|за", 15.89), ("эту", 16.07), ("подпись.", 16.31)], 17.18),
    ([("Тебе", 17.3), ("двадцать", 17.78), ("девять.", 18.1)], 19.0),
]
DUR = 19.7

# ------------------------------------------------------------ 1. три участка
TK = (3.55, 4.30, 5.05)  # отсчёт
BANG = 5.75
FR = [(0, 100), (3.0, 104), (3.5, 106), (4.35, 119), (5.05, 131), (BANG, 142), (5.92, 147), (6.55, 160), (6.75, 165), (7.15, 176), (7.55, 186), (8.15, 206)]
B1, B2 = (560, 520), (1056, 1096)  # границы полос слева и справа
BX1, BX2 = (0, -0.05, 1, 0.33), (0, 0.15, 1, 0.72)
C1 = ((1.35, -3.1, 1.34), (0.55, 8, 1.02), 50)
C2 = ((0.0, -4.6, 1.06), (0.25, 8, 1.70), 50)
C3 = ((-2.75, -15.2, 2.55), (-2.05, 0, 4.72), 52.3)
G1, G2, G3 = (1.62, 2.7, 0.0), (1.72, 3.0, 0.0), (-5.75, -3.4, 0.0)  # куда домик ставят
Y1, Y2, Y3 = 10.0, 6.0, 4.0
POP1 = tankr.HOUSE
POP2 = tankr.HOUSE + (zem.CB, zem.CW, zem.CP, zem.HORN, zem.EYE, zem.GLNT)
POP3 = tankr.HOUSE + tankr.ARMS


def scr(c, box, p):
    """Куда на кадре 1080×1920 попадает точка мира и на какой она глубине."""
    v = View(c[0], c[1], c[2], (box[2] - box[0]) * W, (box[3] - box[1]) * H, 0.0)
    x, y, z = v.to2d(p)
    return np.array([x + box[0] * W, y + box[1] * H]), float(z), v.F


FULL = (0, 0, 1, 1)
S1P, S1D, S1F = scr(C1, BX1, G1)
S2P, S2D, S2F = scr(C2, BX2, G2)
S3P, S3D, S3F = scr(C3, FULL, G3)
HWD = 4.24 * tankr.R.HS
WPX = (330.0, 400.0, HWD * S3F / S3D)
LAND = (0.52, 1.62, 2.66)  # коснулся земли
LIFT = (1.16, 2.20)


def house(t):
    """Где домик на экране: номер мира, x, y низа, ширина, качание, сжатие."""
    P = (S1P, S2P, S3P)
    if t < LAND[0]:
        k = in_(t, -0.25, LAND[0], 1.7)
        return 0, *(P[0] + np.array([0, -250.0]) * (1 - k)), WPX[0], 5 * (1 - k), 0.0
    for i in (0, 1):
        if t < LIFT[i]:
            sq = max(0.0, spring(t, LAND[i], 34, 9)) if t > LAND[i] else 0
            return i, *P[i], WPX[i], 0.0, sq
        if t < LAND[i + 1]:
            u = (t - LIFT[i]) / (LAND[i + 1] - LIFT[i])
            a = io_(u, 0.02, 0.88)
            p = P[i] * (1 - a) + P[i + 1] * a
            up = 110 * io_(u, 0, 0.28) * (1 - in_(u, 0.72, 1.0, 2.0))
            y = p[1] - up
            w = i if y < ((B1[0] + B1[1]) / 2 + 70 if i == 0 else (B2[0] + B2[1]) / 2 + 60) else i + 1
            return w, p[0], y, mix(WPX[i], WPX[i + 1], a), -13 * sin(pi * io_(u, 0, 0.9)) * (1 if i == 0 else 1), 0.0
    sq = max(0.0, spring(t, LAND[2], 34, 9))
    return 2, *P[2], WPX[2], 0.0, sq


def vlerp(a, b, k):
    return np.asarray(a, "f8") * (1 - k) + np.asarray(b, "f8") * k


def spring(t, t0, w, d):
    return exp(-(t - t0) * d) * cos((t - t0) * w * 0.55) if t >= t0 else 0.0


def poof(X, p, t, t0, m, s=1.0, n=12, seed=1):
    """Пыль кольцом из-под домика."""
    u = (t - t0) / 0.75
    if not 0 < u < 1:
        return
    q = rnd(seed)
    for i in range(n):
        a = 2 * pi * i / n + q.uniform(-0.2, 0.2)
        r = s * (0.75 + 0.95 * (1 - (1 - u) ** 2.5) * q.uniform(0.75, 1.2))
        z = s * (0.10 + 0.32 * u * q.uniform(0.6, 1.2))
        X.ball(m, (p[0] + r * cos(a), p[1] + r * 0.8 * sin(a), p[2] + z), s * 0.23 * q.uniform(0.7, 1.15) * (1 - u) ** 0.8, (p[0], p[1], p[2]))


def rise(t):
    """Насколько третья полоса вытеснила остальные."""
    return sum(374 * (1 - (1 - cl((t - a) / 0.34)) ** 3) for a in TK)


def in_world(X, t, i, C_, box, D_, F_):
    w, x, y, wp, sw, sq = house(t)
    if w != i or t > 3.6:
        return
    p = zem.pix(*C_, box, x, y, D_)
    zem.puthouse(X, p, 6.0, sw, wp * D_ / F_ / HWD, sq)


def w1(t):
    X = Heap()
    near = [(0.18 + 0.075 * i + 0.03 * sin(i * 5.1), -1.10 + 0.05 * sin(i * 3.3), 0.20, 0.80 + 0.12 * sin(i * 2.7), -10 + 7 * sin(i * 1.7), 50 * i) for i in range(8)] + [(2.02 + 0.08 * i, -1.05 + 0.05 * sin(i * 4.3), 0.20, 0.80 + 0.10 * sin(i * 3.1), 6 + 7 * sin(i * 2.3), 70 * i) for i in range(5)]
    pl, M = zem.fieldin(X, t, 9.4 - 1.05 * t, near)
    in_world(X, t, 0, C1, BX1, S1D, S1F)
    poof(X, G1, t, LAND[0], zem.STRAW, 0.72, 14, 3)
    q = 0.10 * t
    return pl, X, ((C1[0][0], C1[0][1], C1[0][2]), C1[1], C1[2]), ((1.2, 5, 0), 11.0), None, None


def w2(t):
    X = Heap()
    a = io_(t, LAND[1] - 0.12, LAND[1] + 0.16)
    b = io_(t, 2.6, 3.0)
    pl = zem.farmin(X, t, [(-1.62, 1.45, 118 + 8 * a, 1.0, 10 + 30 * a - 26 * b, 14 - 22 * a + 10 * b + 2 * sin(t * 7)), (3.0, 6.0, 190, 1.0, 8 * sin(t), 34)])
    in_world(X, t, 1, C2, BX2, S2D, S2F)
    poof(X, G2, t, LAND[1], DUST, 0.8, 14, 5)
    return pl, X, (C2[0], C2[1], C2[2]), ((0.3, 4, 0), 10.0), None, None


DRUMS = [T_(-1.05, -9.7, 0.10) @ R_("z", 14) @ R_("y", 19) @ R_("x", 13) @ S_(1.10), T_(-4.25, -10.6, 0.02) @ R_("z", -22) @ R_("y", -34) @ R_("x", 10) @ S_(1.05), T_(-0.15, -9.0, 0.0) @ R_("y", 88) @ R_("z", 40) @ S_(1.05)]


_U = {}


def belly():
    """Дно танка вблизи: поперечные рёбра с заклёпками, люки, сливные пробки — камера едет под ними."""
    if "g" not in _U:
        B, g = tankr.Bs, Geo()
        for i in range(12):
            x = -2.40 + i * 0.44
            g.box((x, 0, 0.395), (0.09, 2.00, 0.06), B.ARMD, ch=0.012)
            for j in range(9):
                g.lathe([(0.026, 0), (0.022, 0.014), (0, 0.020)], B.STEEL, T_(x, -0.88 + 0.22 * j, 0.366) @ R_("x", 180), 8)
        for y in (-0.62, 0.62):
            g.box((0.03, y, 0.385), (5.0, 0.10, 0.05), B.ARMD, ch=0.012)
        for x, y, r in ((-1.96, -0.30, 0.17), (-1.08, 0.30, 0.17), (-0.20, -0.26, 0.24), (0.68, 0.32, 0.17), (1.56, -0.28, 0.24), (2.2, 0.28, 0.17)):
            M = T_(x, y, 0.42) @ R_("x", 180)
            g.lathe([(r, 0), (r, 0.045), (r * 0.86, 0.060), (0, 0.060)], B.ARM, M, 28)
            for a in range(6):
                g.lathe([(0.018, 0.06), (0.018, 0.075), (0, 0.078)], B.STEEL, M @ T_(r * 0.68 * cos(a * pi / 3), r * 0.68 * sin(a * pi / 3), 0), 8)
            g.box((0, 0, 0.075), (r * 0.9, 0.035, 0.03), B.STEEL, M)
        _U["g"] = g.done()
    return _U["g"]


def w3(t):
    f = key1(t, FR)
    hs = None
    if t < LIFT[1]:  # руки здесь ещё нет
        hs = (T_(0, 0, -90), T_(0, 0, -90), 0.0)
    elif t < 4.05:
        w, x, y, wp, sw, sq = house(t)
        if w == 2:
            p = zem.pix(*C3, FULL, x, y, S3D)
            p0, yaw, sw0, _, _ = tankr.R.house_at(f)
            u = io_(t, 3.36, 4.05)
            hs = (*zem.grip(p * (1 - u) + np.array(p0) * u, 6 * (1 - u) + yaw * u, sw * (1 - u) + sw0 * u, 1.0, sq), 0.0)
        else:
            hs = (T_(0, 0, -90), T_(0, 0, -90), 0.0)
    v = tankr.cam(f)
    u = 1 - io_(t, 3.45, 4.45)
    if u > 0:
        v = tuple(np.asarray(c) * u + np.asarray(o) * (1 - u) if not np.isscalar(o) else c * u + o * (1 - u) for c, o in zip((*C3, 0.0), v))
    r = tankr.scene(f, hs, v, extra=[(zem.farm()["barrel"], M) for M in DRUMS] if t < BANG else [(belly(), tankr.R.tank_m(f)[0])] if f > 184 else ())
    poof(r[1], G3, t, LAND[2], DUST, 1.25, 16, 7) if t < 4 else None
    return r


def strips(t):
    dy = rise(t)
    s = dy / H
    L = []
    if dy < 575:
        L.append(Layer(w1(t), (0, BX1[1] - s, 1, BX1[3] - s), [(-20, -400), (1100, -400), (1100, B1[1] - dy), (-20, B1[0] - dy)], POP1, key=1))
    if dy < 1110:
        L.append(Layer(w2(t), (0, BX2[1] - s, 1, BX2[3] - s), [(-20, B1[0] - dy), (1100, B1[1] - dy), (1100, B2[1] - dy), (-20, B2[0] - dy)], POP2, key=2))
    L.append(Layer(w3(t), FULL, [(-20, B2[0] - dy), (1100, B2[1] - dy), (1100, 1950), (-20, 1950)] if dy < 1110 else None, POP3, S=2048, key=3))

    def line(c):
        for b in (B1, B2):
            y0, y1 = b[0] - dy, b[1] - dy
            c.drawPath(poly([(-20, y0 - 9), (1100, y1 - 9), (1100, y1 + 9), (-20, y0 + 9)]), pt("ffffff"))

    if dy < 1110:
        L += [line, "вылет"]
    return L


def num(c, s, h, col="ffffff"):
    """Цифра точно по середине круга: по краям самой фигуры, а не строки."""
    f = kit.font(BLACK(), 400)
    b = f.getPath(f.textToGlyphs(s)[0]).computeTightBounds()
    k = h / b.height()
    c.save()
    c.scale(k, k)
    c.translate(-b.centerX(), -b.centerY())
    c.drawPath(f.getPath(f.textToGlyphs(s)[0]), pt(col))
    c.restore()


def badge(c, n, x, y, k):
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.drawPath(ell(0, 5, 62, 62), pt("0d1220", 0.45, blur=6))
    c.drawPath(ell(0, 0, 60, 60), pt("ffffff"))
    c.drawPath(ell(0, 0, 51, 51), pt("e2303f"))
    num(c, str(n), 58)
    c.restore()


def top1(c, t):
    dy = rise(t)
    for i, (y, a) in enumerate(((150, 0.65), (648, 0.86), (1186, 1.08))):
        k = 1 + 0.26 * max(0.0, 1 - abs(t - a - 0.10) / 0.16)
        if y - dy > -80 and t < 5.3:
            c.save()
            badge(c, i + 1, 94, y - dy, k * (1 - io_(t, 5.05, 5.25)))
            c.restore()
    if LAND[1] + 0.02 < t < 2.75:  # корова
        k = back(t, LAND[1] + 0.02, LAND[1] + 0.2, 2.0) * (1 - io_(t, 2.5, 2.7))
        if k > 0.02:
            c.save()
            c.translate(372, 640)
            c.rotate(-9 + 2 * sin(t * 26))
            c.scale(k, k)
            for st, p in ((1, pt("2a1c30", 1, 20)), (0, pt("ffffff"))):
                if st:
                    p.setStyle(skia.Paint.kStrokeAndFill_Style)
                    p.setStrokeJoin(skia.Paint.kRound_Join)
                lab(c, "МУУ!", 0, 0, 62, BLACK(), p)
            c.restore()
    for i, a in enumerate(TK):  # 3 · 2 · 1
        e = TK[i + 1] if i < 2 else BANG
        if a <= t < e:
            u = (t - a) / (e - a)
            k = 1.0 + 0.55 * (1 - cl((t - a) / 0.16)) ** 2
            c.save()
            c.translate(540, 332)
            c.scale(k, k)
            c.drawPath(ell(0, 0, 168, 168), pt("0d1220", 0.55))
            c.drawPath(ell(0, 0, 150, 150), pt("ffffff", 0.28, 20))
            c.drawPath(arc(0, 0, 150, -90, 360 * (1 - u)), pt("ff3b45", 1, 20, cap=1))
            num(c, str(3 - i), 176)
            c.restore()


def arc(x, y, r, a, s):
    p = skia.Path()
    p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), a, s)
    return p


# ------------------------------------------------------------ 3-4. три секунды и несколько недель
T3 = 8.15
SLAM = 8.56  # табло упало на стол
TIC = [(T3, "03"), (9.20, "02"), (9.47, "01"), (9.74, "00")]
ON = 10.0  # зажёгся свет
WEEK = [(11.02, "01"), (11.44, "02"), (11.86, "03"), (12.26, "04")]
T5 = 12.62
CM5 = T_(0.15, 6.2, 3.62) @ R_("z", -3) @ S_(1.28)
FM5 = T_(0.10, -3.3, 0) @ R_("z", -4)
PILE = [("корп", 0.35, 0.25, 9), ("отп", -0.30, -0.25, -7), ("прем", 0.45, 0.10, 5), ("срочно", -0.10, 0.05, -6)]
LMP = T_(-6.7, 10.2, 0) @ R_("z", -24)


def sun5(t):
    """Дни за окном: сколько света, сколько заката, угол солнца."""
    a0, a1 = WEEK[0][0] - 0.30, WEEK[-1][0] + 0.12
    if not a0 < t < a1:
        return 0.0, 0.0, 0.0
    f = (t - a0) / (a1 - a0) * 4 % 1.0
    a = f * pi
    return 0.72 * sin(a) ** 0.6, 0.7 * max(0.0, 1 - min(f, 1 - f) / 0.22), a


def s4(t):
    d, q = stol.init(None, dog.extra), dog.init()
    X = Heap()
    lit = t >= ON and not ON + 0.07 < t < ON + 0.12
    u, dusk, a_ = sun5(t)
    X.add(d["window"]).add(d["city1" if u > 0.42 else "city0"])
    if u > 0.05:
        X.add(d["disc"], T_(-15 * cos(a_), 28.5, 3.0 + 15 * sin(a_)) @ S_(2.1), None if dusk < 0.3 else {stol.SUN: stol.SUNR})
    X.add(d["lamp"], LMP)
    if lit:
        X.add(d["bulb"], LMP).add(d["glow"], LMP)
        k = 1 - 0.7 * u
        X.light((-6.2, 8.8, 4.6), "ffd68c", 46.0, 1.25 * k, (0.40, -0.74, -0.56), 0.0)
        X.light((-6.2, 9.0, 4.6), "ffdca8", 9.0, 0.6 * k)
        X.light((0.5, -5.0, 11.0), "ffe6bc", 21.0, 0.62 * k)
    # табло
    s = next((v for a, v in reversed(TIC) if t >= a), "03")
    wk = next((v for a, v in reversed(WEEK) if t >= a), None)
    hot = any(0 <= t - a < 0.10 for a, _ in TIC[1:] + WEEK) or 9.74 <= t < 9.9
    M = CM5
    if t < SLAM:  # летит из темноты прямо на зрителя, переворачивается и бьёт об стол
        w = cl((t - T3 - 0.06) / (SLAM - T3 - 0.06))
        M = T_(0.15 - 1.4 * (1 - w), 6.2 + 4.0 * (1 - w), 3.62 + 11.5 * (1 - w ** 2.0)) @ R_("z", -3 + 20 * (1 - w)) @ R_("x", -34 * (1 - w)) @ R_("y", 22 * (1 - w)) @ S_(1.28)
    else:
        v = t - SLAM
        b = 0.75 * abs(sin(v * 13.0)) * exp(-v * 8.5)
        M = T_(0, 0, b) @ CM5 @ R_("y", 3.2 * sin(v * 26) * exp(-v * 8))
    veschi.show(X, q["tablo"], M, wk or s, "СЕКУНДЫ" if t < ON else "НЕДЕЛИ", hot, any(0 <= t - a < 0.16 for a, _ in TIC + [(SLAM, "")] + WEEK) or 9.74 <= t < 9.92)
    p = (M @ np.array([0, -1.6, 0.0, 1]))[:3]
    X.light((p[0], p[1] - 1.0, p[2] + 0.3), "ff4a34", 13.0, (2.1 if hot else 1.35) if not lit else 0.22 * (1 - 0.7 * u))
    if SLAM <= t < SLAM + 0.75:
        sparks(X, (0.15, 4.6, 0.1), t - SLAM, 5.4, 170, 3)
    # папка и всё, что на неё навалили
    if t > 9.6:
        X.add(q["п_дело"], FM5)
        z = 0.62
        for (a, _), (k, dx, dy, r) in zip(WEEK, PILE):
            w = (t - (a - 0.36)) / 0.36
            if w > 0:
                w1_ = min(w, 1.0)
                f = 1 - w1_ ** 1.9
                b = 0.22 * abs(sin((t - a) * 17)) * exp(-(t - a) * 11) if w > 1 else 0.0
                X.add(q["п_" + k], T_(0.10 + dx + 1.2 * f * (1 if r > 0 else -1), -3.3 + dy - 7.5 * f, z + 12.5 * f + b) @ R_("z", -4 + r + 34 * f * (1 if r > 0 else -1)) @ R_("x", 26 * f) @ R_("y", 14 * f * (1 if r < 0 else -1)))
                if 0 <= t - a < 0.62:
                    sheets(X, q["лист"], (0.1, -3.3, z + 0.35), t - a, 11 + int(z * 7))
            z += 0.62
    # камера
    k = snap(t, 9.80, 10.30)
    j = io_(t, WEEK[0][0] - 0.3, WEEK[-1][0] + 0.2)
    e0 = np.array([0.25, -5.9, 2.5]) + np.array([0.0, 1.35, 0.30]) * io_(t, SLAM, 9.85)
    E = vlerp(tuple(e0), (0.05, -12.9, 9.4), k) + np.array([0.3 * j, -0.9 * j, 2.0 * j]) + np.array([0, 0.5, -0.25]) * cl((t - 10.3) / 0.8) * (1 - j)
    a = vlerp((0.15, 6.2, 2.95), (0.05, -1.25, 1.15), k) + np.array([0, 0.35 * j, 0.35 * j])
    sh = shake(t, [(SLAM, 0.30, 4.6)] + [(a_1, 0.05, 6.0) for a_1, _ in TIC[1:]]) * (1 - k) + shake(t, [(a_1, 0.22, 5.0) for a_1, _ in WEEK]) * k
    dark = 0.16 if t < ON else (0.35 if not lit else 1.20 - 0.10 * u)
    L = (-0.5, 0.62, 0.62) if u <= 0.02 else (-0.75 * cos(a_), 0.62, 0.34 + 0.40 * sin(a_))
    return stol.mood(u, dark, dusk, L), X, (E + sh, a + sh * 0.7, mix(48, 50, k), 0.0), ((0, 1.5, 0), 17.0), None


SPARK = lum("ff8a4a", 1.0)
SPARKY = lum("ffd890", 1.0)


def sparks(X, p, u, r, n, seed):
    """Искры из-под табло."""
    q = rnd(seed)
    for i in range(n):
        a = q.uniform(0, 2 * pi)
        v, w, k = q.uniform(5, 24), q.uniform(3, 17), q.uniform(0.35, 1.0)
        d = 1 - exp(-3.2 * u)
        z = p[2] + w * u - 26 * u * u
        x, y = p[0] + (r * 0.95 + v * d / 3.2) * cos(a), p[1] + (1.2 + 0.7 * v * d / 3.2) * sin(a)
        f = 1 - u / (0.72 * k)
        if f > 0 and z > 0.02:
            X.ball(SPARKY if i % 3 == 0 else SPARK, (x, y, z), q.uniform(0.035, 0.10) * f ** 0.5, (x, y, z))


def sheets(X, g, p, u, seed):
    """Листы вылетают из-под упавшей папки."""
    q = rnd(seed)
    f = u / 0.62
    for i in range(5):
        s = 1 if i % 2 else -1
        d = 1 - exp(-4.0 * u)
        x, y = p[0] + s * (3.4 + q.uniform(3.5, 6.5) * d), p[1] + q.uniform(-4.2, 4.2) + q.uniform(-3, 2) * d
        z = p[2] + q.uniform(3.0, 6.5) * u - 7.5 * u * u
        k = 1 - cl((f - 0.70) / 0.30) ** 2
        X.add(g[i % len(g)], T_(x, y, max(0.05, z)) @ R_("z", q.uniform(-50, 50) + s * 160 * u) @ R_("y", s * (20 + 140 * u * q.uniform(0.4, 1))) @ R_("x", 60 * u * q.uniform(-1, 1)) @ S_(max(k, 0.02)))


# ------------------------------------------------------------ 5. целый кредитный отдел
T6 = 14.40
FLY = [(T5 - 0.1, 31.0), (12.95, 27.0), (13.25, 20.5), (13.55, 13.0), (13.80, 7.6), (14.02, 4.3), (14.22, 2.45), (14.33, 1.45), (T6 + 0.01, 0.42)]  # сколько метров от камеры до папки
APP = [(2, -0.75, 3.05, 7), (1, 0.45, -0.1, -8), (0, -0.55, -3.3, 6)]  # ряд, который ставит «ОДОБРЕНО», и место на папке


def s5(t):
    """Папка летит по проходу, ряд за рядом бьют печатями, экраны зеленеют; в конце она закрывает кадр."""
    import otdel, figura as F
    q = veschi.hallset()
    X = Heap()
    u = cl((t - T5) / (T6 - T5))
    E = np.array([0.0, -2.2 - 1.9 * u, 3.62 - 0.30 * u])
    p = -23.5 + 5.0 * u
    f = np.array([0.0, cos(rad_(p)), sin(rad_(p))])
    up = np.array([0.0, -f[2], f[1]])
    dist = key1(t, FLY)
    ty = lambda r: next((a for a in np.arange(T5, T6 + 0.05, 0.01) if E[1] + key1(a, FLY) < 0.6 + r * otdel.DY + 0.5), 99.0)
    if s5.ty is None:
        s5.ty = [ty(r) for r in range(otdel.ROWS)]
    H_ = s5.ty

    def folk(X, M, v, w, r):
        su, ha = veschi.LOOK5[v]
        a = H_[r] + 0.02 * sin(w * 5)
        k = io_(t, a - 0.52, a - 0.20) * (1 - in_(t, a - 0.07, a, 1.6)) if t < a else 0.0
        for m in (1, 2, 3, 4, 5):  # и дальше стучат, не глядя
            b = a + 0.40 * m
            if b - 0.40 < t <= b:
                k = 0.8 * io_(t, b - 0.33, b - 0.12) * (1 - in_(t, b - 0.07, b, 1.6))
        hit = max(0.0, 1 - abs(t - a) / 0.08)
        U = M @ T_(0, -0.70, -0.46) @ R_("x", -6 - 6 * hit + 4 * k) @ R_("z", 2.5 * sin(w) - 4 * k)
        X.add(F.torso(su, True, 0.90), U).add(q["arm", v, int(round(k * 8))], U)
        X.add(F.bhead(ha, True), U @ T_(*F.HC) @ R_("z", 7 * sin(w * 2)) @ R_("x", -12 * hit - 2))

    d = otdel.hall(X, t, lambda r: t > H_[r] + 0.01, E[1] + 0.9, folk)
    a, b = q["sign"]
    k = 0.80
    W_ = (a["w"] + b["w"] + 0.5) * k
    for g, x in ((a, -W_ / 2 + a["w"] * k / 2), (b, W_ / 2 - b["w"] * k / 2)):
        X.add(g, T_(x, 13.0, 3.36) @ S_(k))
    c_ = 1 - in_(t, 14.05, T6, 1.6)
    P = E + f * dist * (0.0 if False else 1.0)
    P = np.array([0.10 * sin(t * 6) * c_, P[1], mix(P[2] + 0.02, 1.62 + 0.06 * sin(t * 7), c_)])
    n = [H_[r] for r, *_ in APP]
    j = sum(exp(-(t - a_) * 13) * cos((t - a_) * 38) for a_ in n if t >= a_)
    M = T_(*P) @ R_("z", 9 * sin(t * 5.2) * c_) @ R_("x", 90 + p * (1 - c_) - 10 * c_ - 8 * j) @ R_("z", 5 * sin(t * 4.1) * c_) @ S_(0.115)
    X.add(q["folder"], M)
    for (r, x, y, z), a_ in zip(APP, n):
        if t >= a_:
            k = 1 + 0.5 * (1 - cl((t - a_) / 0.09)) ** 2
            X.add(q["appr"], M @ T_(x, y, 0.92) @ R_("z", z) @ S_(1.18 * k))
    X.light((P[0], P[1] - 1.5, P[2] + 1.3), "fff0d8", 5.0, 0.8)
    s = shake(t, [(a_, 0.035, 8.0) for a_ in H_[:5]])
    return d["pl"], X, (E + s * 0.4, E + f * 10 + s * 6, 50, 0.0), ((0, E[1] + 9.5, 0), 15.0), None


s5.ty = None


# ------------------------------------------------------------ 6. договор
HIT = 15.55
INK6 = [(T6, 0.16), (14.72, 0.60), (15.22, 1.0)]


def s6(t):
    import va
    d, q = stol.init(None, dog.extra), dog.init()
    X = Heap()
    X.light((-4.5, 5.5, 5.5), "ffd9a0", 26.0, 0.62, (0.45, -0.62, -0.64), 0.0)
    X.light((0.5, 1.0, 11.0), "fff2d8", 22.0, 0.34)
    X.add(q["paper"])
    k = key1(t, INK6)
    g = q["ink"].geo(k)
    if g:
        X.add(g)
    n = t - HIT
    x, y = dog.STP
    if n >= 0:
        X.add(q["print"], T_(x, y, PZ + 0.008) @ R_("z", 5))
    z = 13.0 * (1 - in_(t, HIT - 0.24, HIT, 2.2)) if n < 0 else 14.0 * in_(t, HIT + 0.17, HIT + 0.52, 1.8)
    if t > HIT - 0.24 and z < 13.0:
        X.add(q["stamp"], T_(x + 0.05 * z, y - 0.06 * z, PZ + 0.01 + z) @ R_("z", 5) @ R_("x", 1.2 * z))
    if 0 <= n < 0.55:
        r_ = rnd(8)
        for i in range(60):
            a, v, r = r_.uniform(0, 2 * pi), r_.uniform(3, 14), r_.uniform(0.025, 0.09)
            p = np.array([x + 3.0 * cos(a) + v * n * cos(a), y + 1.1 * sin(a) + v * n * sin(a), PZ + 0.1 + r_.uniform(3, 10) * n - 22 * n * n])
            if p[2] > PZ:
                X.ball(stol.DROP, p, r * (1 - n))
    if t < 15.62:  # рука с пером, сама уходит до печати
        o = in_(t, 15.24, 15.50, 1.7)
        a = q["ink"].at(k)
        X.add(va.penhand(), T_(a[0] + 9.0 * o, a[1] - 5.5 * o, PZ + 0.02 + 2.0 * o + 0.02 * abs(sin(t * 30)) * (k < 1)) @ R_("z", -5 + 2.5 * sin(t * 33) * (t < 15.2) - 12 * o))
    g = q["ring"].geo(io_(t, 16.22, 16.62))
    if g:
        X.add(g)
    (E, a, f) = dog.CAM
    u = io_(t, 15.86, 16.75)
    E = np.array(E) + np.array([0.0, 0.05, -0.25]) * cl((t - T6) / 1.2) + np.array([0.0, -0.35, -1.25]) * u
    a = np.array(a) + np.array([0.0, -0.45, 0.0]) * u
    s = shake(t, [(HIT, 0.16, 4.2)])
    return stol.mood(0.0, 1.12), X, (E + s * 0.5, a + s, f, 0.0), ((0, 0, 0), 14.0), None


# ------------------------------------------------------------ 7. твоя башня
T7 = 17.18


THIN = mat2("4c64ac", "324788", "141f4c", "0a1030", "8098d8", "3c55a0", hiw=0.0, line=0)


class Calm(Geo):
    """Тонкие стойки стекла без обводки и темнее: вдали они тоньше точки и рябили."""

    def box(s, c, d, m, *a, **k):
        if d[2] > 60 and min(d[0], d[1]) == 0.13:
            m = THIN
        return super().box(c, d, m, *a, **k)


def s7(t):
    import mixkit as K, towers as B, night
    B.Geo = Calm
    X = Heap()
    d = K.town(X)
    B.tower(X, d["tx"], K.pop(t, 17.72, 0.32), K.pop(t, 18.04, 0.32), K.pop(t, 18.42, 0.36), K.pop(t, 18.66, 0.3))
    night.flow(X, t, seed=9, n=24, eye=(0, -400))
    E = key(t, [(T7 - 0.05, (B.BX + 1.2, B.BY - 3.2, 92.0)), (T7 + 0.22, (B.BX + 0.4, B.BY - 13, 88.0)), (17.78, (B.BX - 3, B.BY - 34, 78.0)), (18.40, (B.BX - 8, B.BY - 54, 66.0)), (19.7, (B.BX - 13, B.BY - 68, 57.0))])
    a = key(t, [(T7 - 0.05, (B.BX + 1.2, B.BY, 91.6)), (T7 + 0.22, (B.BX + 0.4, B.BY, 87.0)), (17.78, (B.BX, B.BY, 72.0)), (18.40, (B.BX, B.BY, 80.0)), (19.7, (B.BX, B.BY, 86.0))])
    v = (E - key(t - 0.04, [(T7 - 0.05, (B.BX + 1.2, B.BY - 3.2, 92.0)), (T7 + 0.22, (B.BX + 0.4, B.BY - 13, 88.0)), (17.78, (B.BX - 3, B.BY - 34, 78.0)), (18.40, (B.BX - 8, B.BY - 54, 66.0)), (19.7, (B.BX - 13, B.BY - 68, 57.0))])) / 0.04

    def over(c, view, z):
        K.rain(c, view, z, t, v=tuple(v), n=420, seed=1, near=1.2)

    return d["pl"], X, (E, a, 60, key1(t, [(T7, 0), (18.04, 3), (19.7, 2)])), ((B.BX, B.BY, 80), 120.0), None, over


def top(c, t):
    if t < 8.3:
        top1(c, t)


def build():
    zem.field(), zem.farm(), tankr.init()


strips.build = build
SHOTS = [(strips, 0.0, None), (s4, T3, None), (s5, T5, ("рывок", 0, -40, 0.12)), (s6, T6, None), (s7, T7, ("нырок", 0.14))]
