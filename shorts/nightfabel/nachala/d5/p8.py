"""«Подпись», пункт 8: твоя половина падает в левый контур, Вадим кладёт свою, взятую в кредит, и над ним зависает печать «УВОЛЕН»."""
import p7
from p7 import *
from kab import _K
import lica as L, telo as B
import dengi as D

TV8 = s_(24) - 0.12
PUSH = (s_(24, 1) - 0.06, s_(24, 3) + 0.10)  # «берёт в кредит»: двигает пачки в контур
CARD = s_(24, 5) - 0.04  # «на работе»: листок с кредитом
FACEZ = s_(24, 6) - 0.05  # «твой лучший друг»
TF = s_(25) - 0.12
HANG_ = s_(25, 2) + 0.02  # «уволят»: печать зависла
TR = s_(26) - 0.12

RUBS = mat2("ffffff", "f0d8d8", "9c6c84", "3a0c20", "ffffff", "c890a8", hard=0, line=0.6, hiw=0.2, tex=1)
RUBK = mat2("c84050", "8c2440", "3c1030", "180414", "ffb0b0", "7c3058", hard=0, line=0.6, hiw=0.6)
WOODS = mat2("b0683c", "7c4430", "34182a", "140812", "ffd0a0", "6c4450", hard=0, line=0.6, hiw=0.9)
SHEETM = mat2("ffffff", "f0ecf8", "a8a4d8", "2c2a58", "ffffff", "c0c0f0", hard=0, tex=1, line=0.6, hiw=0.1)

CLUBP = dict(L.NIGHT, wet=False, rim="ff4a9c")
L.EYES.update(calm=dict(open=0.80, look=(0, 0.3), brow=(-18.5, -20.5, -14.0), browR=(-19.0, -22.0, -15.5), fur=0.3),
              up=dict(open=1.0, look=(0.4, -2.4), brow=(-24.0, -21.5, -13.5), browR=(-25.0, -23.5, -15.5), fur=1.0))
L.MOUTHS.update(smile=dict(open=0.0, w=20.0, corner=-2.8, skew=-0.8, fold=0.7), grin=dict(open=4.6, w=21.0, corner=-3.2, skew=-0.8, fold=0.85, teeth=4.6, tongue=False))


def loan(c):
    w, h = 32, 22
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fffdf6"))
    c.drawRect(skia.Rect.MakeWH(w, 4.4), pt("2438a4"))
    lab(c, "БАНК «МЕГАПОЛИС»", w / 2, 2.3, 2.0 * min(1, 27 / lwid("БАНК «МЕГАПОЛИС»", 2.0, BLACK())), BLACK(), pt("ffffff"))
    lab(c, "КРЕДИТ СОТРУДНИКУ", w / 2, 7.0, 2.35 * min(1, 28 / lwid("КРЕДИТ СОТРУДНИКУ", 2.35, BLACK())), BLACK(), pt("1b2350"))
    lab(c, "300 000 $", w / 2, 11.6, 5.2 * min(1, 27.5 / lwid("300 000 $", 5.2, BLACK())), BLACK(), pt("c8203a"))
    c.drawLine(3, 18.6, 17, 18.6, pt("5a6298", 1, 0.16))
    lab(c, "Вадим", 5.0, 20.2, 1.35, BLACK(), pt("5a6298"), 0)
    S = kit.curve([(4.4, 18.2), (5.6, 15.2), (6.4, 18.0), (7.6, 15.4), (8.0, 17.8), (9.4, 16.4), (10.2, 17.9), (11.4, 16.2), (12.2, 17.8), (15.6, 16.2)])
    c.drawPath(S, pt("2438b4", 1, 0.42, cap=1))
    c.save()
    c.translate(24.0, 17.6), c.rotate(-8)
    z = min(2.5, 2.5 * 9.0 / lwid("ВЫДАН", 2.5, BLACK()))
    c.drawPath(rr(-5.4, -2.2, 10.8, 4.4, 0.8), pt("16955a", 0.9, 0.42))
    lab(c, "ВЫДАН", 0, 0, z, BLACK(), pt("16955a", 0.95))
    c.restore()


def fired8(c):
    w, h = 56, 25
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fff2ea"))
    c.drawPath(rr(1.4, 1.4, w - 2.8, h - 2.8, 3.0), pt("dc1f2e", 1, 1.7))
    c.drawPath(rr(3.5, 3.5, w - 7, h - 7, 1.6), pt("dc1f2e", 1, 0.5))
    lab(c, "УВОЛЕН", w / 2, h / 2, 13.4 * min(1, 45 / lwid("УВОЛЕН", 13.4, BLACK())), BLACK(), pt("dc1f2e"))
    q = rnd(12)
    for _ in range(200):
        x, y, k = q.uniform(1, w - 1), q.uniform(1, h - 1), q.uniform(0.08, 0.26)
        c.drawPath(ell(x, y, k * q.uniform(1, 2.6), k), pt("fff2ea"))


def draw8(tx):
    L.drawings(tx, "vadim", CLUBP, ("calm", "half", "shut", "up"), ("smile", "grin", "talk", "shut"))
    B.drawings(tx, "vadim", dict(B.NAVY, rim="ff4a9c"), poses=())
    tx.add("loan", 32, 22, loan, 30), tx.add("fired8", 56, 25, fired8, 18)


V5.EXTRA5.append(draw8)

_q = rnd(5)
SPOT = [((cx - 0.5) * 0.161, (ry - 2) * 0.0705, 0.006 + l * 0.0268, _q.uniform(-2.2, 2.2), i) for i, (l, ry, cx) in enumerate((l, ry, cx) for l in range(3) for ry in range(5) for cx in range(2))]


def stackof(X, x, y, z=BAR, up=None):
    """Тридцать пачек, 300 000 $. up(i) → (высота, наклон) падающей пачки или None — ещё не видно."""
    tx = V5.atlas()
    for a, b, c, r, i in SPOT:
        h, q = (0.0, 0.0) if up is None else up(i) or (None, 0)
        if h is None:
            continue
        X.add(D.bundle(tx, i % 3), T_(x + a, y + b, z + c + h) @ R_("z", r + 40 * h * (1 if i % 2 else -1)) @ R_("x", q) @ R_("y", q * 0.7))


def clublight(X, red=0.0):
    X.light((-0.8, -0.6, 1.9), cmix("ff70c0", "ff2838", red), 1.6, 0.45), X.light((0.9, -0.5, 1.8), cmix("60d0ff", "ff2838", red), 1.6, 0.45)


FALL0 = s_(23) - 0.05


def s8a(t):
    """Твои пачки сыплются в левый контур, полоса на табло доходит до половины."""
    X = Heap()
    a = lambda i: FALL0 + 0.034 * i + 0.20
    n = sum(t >= a(i) for i in range(30))
    X.add(sign7(t, 0.5 * n / 30))
    done = t > s_(23, 3) - 0.04
    X.add(frame7(-1, 1, TUBE[3] if done else TUBE[1])), X.add(frame7(1, 1 if (t % 0.44) < 0.28 else 0, TUBE[1]))

    def up(i):
        u = t - a(i)
        if u < -0.20:
            return None
        if u < 0:
            return 0.95 * (1 - ((u + 0.20) / 0.20) ** 1.8), 50 * (-u / 0.20) * (1 if i % 2 else -1)
        return 0.014 * abs(sin(u * 26)) * exp(-u * 16), 0.0

    stackof(X, -HX, 0, up=up)
    X.light((-HX, 0, BAR + 0.10), "8cff7a" if done else "3fe0ff", 0.46, 0.85), X.light((HX, 0, BAR + 0.05), "3fe0ff", 0.42, 0.45 * ((t % 0.44) < 0.28))
    X.light((0, 0.22, BAR + 0.45), "ffd060", 1.0, 0.8)
    clublight(X)
    w = io_(t, TP8, TV8)
    s = shake(t, [(FALL0 + 0.30 + 0.17 * j, 0.004, 3.0) for j in range(6)])
    E = np.array([mix(0.02, -0.20, w), mix(-0.92, -0.78, w), mix(1.86, 1.72, w)])
    v = (E + s, np.array([mix(0.0, -0.09, w), 0.14, mix(1.150, 1.150, w)]) + s * 0.6, mix(50, 47, w), 0.0)
    return barscene(t, v, X)


VX, VY = 0.235, 0.745


def vadim8(X, t, tilt, eyes, mouth, W_, jaw=0.0, nod=0.0, turn=0.0, roll=0.0):
    M = T_(VX, VY, -0.085) @ R_("z", 180)
    i = np.linalg.inv(M)
    A_ = []
    for s, p in zip((1, -1), W_):  # правая рука слева на картинке
        A_.append((s, tuple((i @ np.array([*p, 1.0]))[:3]), (s * -0.10, 1, -0.16), (0, 0.16, 1.0), "relax", (0.42, -0.75, -0.6)))
    return stoit(X, V5.atlas(), M, "vadim", "club", A_, tilt=tilt, eyes=eyes, mouth=mouth, jaw=jaw, nod=nod, turn=turn, roll=roll, vorot=False, kist=0.014)


def s8b(t):
    """Вадим двигает свои пачки в правый контур, поверх ложится листок: кредит сотруднику. Потом — он сам, крупно."""
    tx = V5.atlas()
    X = Heap()
    k = io_(t, *PUSH)
    py = 0.30 * (1 - k)
    f = t - CARD
    X.add(sign7(t, 0.5 + 0.5 * io_(t, PUSH[1] - 0.10, PUSH[1] + 0.22)), T_(-0.70, 0.20, 0) @ R_("z", 24))
    full = t > PUSH[1]
    X.add(frame7(-1, 1, TUBE[3])), X.add(frame7(1, 1, TUBE[3] if full else TUBE[1]))
    stackof(X, -HX, 0), stackof(X, HX, py)
    if f > -0.16:
        q = cl((f + 0.16) / 0.16)
        z = 0.42 * (1 - q**1.8) + (0.006 * abs(sin(f * 24)) * exp(-f * 10) if f > 0 else 0)
        if "loan" not in _K:
            g = Geo()
            g.box((0, 0.002, 0.11), (0.320, 0.003, 0.220), FOLDK[2])
            quad(g, (-0.16, -0.0002, 0), (1, 0, 0), (0, 0, 1), 0.32, 0.22, SHEETM, tx.full("loan"))
            _K["loan"] = g.done()
        X.add(_K["loan"], T_(HX, -FD_ / 2 - 0.052 - 0.10 * (1 - q), BAR + 0.004 + z) @ R_("z", 3) @ R_("x", -13 + 30 * (1 - q)))
    o = io_(t, CARD - 0.10, CARD + 0.30)
    H1 = [(HX - 0.095, py + 0.175, BAR + 0.125), (HX + 0.115, py + 0.175, BAR + 0.125)]
    H2 = [(VX - 0.20, 0.37, BAR + 0.045), (VX + 0.20, 0.37, BAR + 0.045)]
    W_ = [vlerp(a, b, o) for a, b in zip(H1, H2)]
    z = io_(t, FACEZ, FACEZ + 0.62)
    blink = 51.10 < t < 51.18
    vadim8(X, t, mix(mix(6, 17, sin(k * pi) ** 0.8), 4.0, o), "shut" if blink else "half" if t < FACEZ - 0.2 else "calm", "shutM" if t < FACEZ - 0.05 else "smileM" if t < s_(24, 9) + 0.02 else "grinM", W_, nod=mix(12, 2, io_(t, CARD, FACEZ + 0.2)), turn=mix(4, 0, z) + 1.5 * sin(t * 2), roll=2.5 * sin(t * 1.7))
    X.light((HX, 0, BAR + 0.10), "8cff7a" if full else "3fe0ff", 0.46, 0.8), X.light((-HX, 0, BAR + 0.10), "8cff7a", 0.44, 0.6)
    X.light((0.0, -0.4, 1.95), "ffd8a0", 1.5, 0.55)
    clublight(X)
    u = cl((t - TV8) / (FACEZ - TV8))
    E = np.array([mix(-0.10, 0.02, u), mix(-1.02, -0.93, u), mix(1.66, 1.62, u)]) * (1 - z) + np.array([0.10, -0.16, 1.590]) * z
    a = np.array([0.10, 0.25, mix(1.205, 1.215, u)]) * (1 - z) + np.array([0.226, 0.70, 1.500]) * z
    s = shake(t, [(PUSH[1], 0.004, 4.0), (CARD, 0.007, 5.0)])
    return barscene(t, (E + s, a + s * 0.6, mix(52, 35.5, z), 0.0), X)


def stamp8():
    if "st8" not in _K:
        g = Geo()
        w, h = 0.58, 0.262
        g.box((0, 0, 0.022), (w, h, 0.044), RUBK, ch=0.008)
        g.box((0, 0, 0.115), (w * 1.05, h * 1.10, 0.15), WOODS, ch=0.03)
        g.box((0, 0, 0.055), (w * 1.055, h * 1.11, 0.022), GOLDSD, ch=0.005)
        g.lathe([(0.10, 0.185), (0.11, 0.21), (0.08, 0.235), (0.055, 0.25), (0.046, 0.32), (0.060, 0.42), (0.098, 0.52), (0.108, 0.58), (0.085, 0.66), (0.04, 0.70), (0, 0.71)], WOODS, None, 40)
        quad(g, (-w / 2, h / 2, -0.0012), (1, 0, 0), (0, -1, 0), w, h, RUBS, V5.atlas().full("fired8"))
        _K["st8"] = g.done()
    return _K["st8"]


def s8c(t):
    """«Не вернёт — уволят и его»: огромная печать падает и замирает над головой Вадима."""
    X = Heap()
    n = t - HANG_
    X.add(frame7(-1, 1, TUBE[3])), X.add(frame7(1, 1, TUBE[5]))
    stackof(X, -HX, 0), stackof(X, HX, 0)
    k = cl((t - (HANG_ - 0.62)) / 0.62)
    zs = mix(2.75, 1.875, k**2.6) + (0.020 * sin(n * 21) * exp(-n * 5) + 0.004 * sin(t * 40) if n > 0 else 0)
    red = io_(t, HANG_ - 0.10, HANG_ + 0.06)
    X.add(stamp8(), T_(VX - 0.01, VY - 0.22, zs) @ R_("z", 1.5 * sin(t * 9) * red) @ R_("x", -56))
    d = io_(t, HANG_ - 0.12, HANG_ + 0.05)
    W_ = [(VX - 0.20, 0.37, BAR + 0.045), (VX + 0.20, 0.37, BAR + 0.045)]
    ey = "half" if t < TF + 0.10 else "calm" if n < -0.10 else "up" if not 0.52 < n < 0.60 else "shut"
    vadim8(X, t, mix(4, -3, d), ey, "smileM" if n < -0.08 else "shutM" if n < 0.42 else "talkM", W_, nod=mix(2, -4, d), roll=1.5 * sin(t * 2.0), turn=1.5 * sin(t * 2.6))
    X.light((VX, 0.2, 2.10), cmix("ffd8a0", "ff3040", red), 1.3, 0.55 + 0.35 * red)
    X.light((HX, 0, BAR + 0.10), "ff7a4a", 0.46, 0.5), X.light((-HX, 0, BAR + 0.10), "8cff7a", 0.44, 0.5)
    clublight(X, red)
    w = cl((t - TF) / (TR - TF))
    s = shake(t, [(HANG_, 0.014, 5.0)])
    E = np.array([mix(0.06, 0.10, w), mix(-0.52, -0.42, w), mix(1.45, 1.40, w)])
    v = (E + s, np.array([0.21, 0.62, mix(1.56, 1.63, io_(t, HANG_ - 0.30, HANG_ + 0.1))]) + s * 0.6, 50, 0.0)
    L_ = barscene(t, v, X)
    if red > 0.01:
        L_.append(lambda c: c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 760, 1250, [C("ff2030", 0.0), C("ff2030", 0.0), C("c00020", 0.42 * red)], [0, 0.45, 1]))))
    return L_


SHOTS8 = [(s8a, TP8, None), (s8b, TV8, ("рывок", 26, 0, 0.12)), (s8c, TF, None)]
