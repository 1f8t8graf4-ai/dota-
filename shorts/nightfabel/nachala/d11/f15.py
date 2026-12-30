"""Финал, кадр 15. «Ты нагнулся за чужой сотней и получил пинка. Дети рыдали от смеха.»
Глазами зала: красный нос отъезжает от объектива → клоун со спины нагнулся, белая перчатка берёт сотню → огромный жёлтый ботинок бьёт, клоун улетает вверх.
С пола: нос катится мимо тапочек, которые дрыгаются от смеха, к приоткрытой двери; одна пара бежит за ним."""
import math
from p08 import *
import copy, kino, go, f01, f05, salon11 as Sa, bolnitsa11 as BO, kit, nogi11 as N11

from obem11 import Obem
import obem11 as Ob, kozha11 as Zh
from osnova import skydome
from salon11 import DG

PINOK, VZLET, TB, ZA, DUR = 2.30, 2.33, 2.74, 3.50, 4.50  # ботинок попал; взлетел; камера на полу; тапочки сорвались
_V = {}
LIN = mat2("ffffff", "e8d8d0", "a48ca0", "5c4c68", "ffffff", "d8c0c0", hard=0, hiw=0.7, line=0.0, tex=1)
STEN15 = mat2("fff0d8", "f0d0b0", "a88088", "5c4458", "ffffff", "d8b0a0", hard=0, hiw=0.1, line=0.0)
NIZ15 = mat2("6cd0c4", "44a8a4", "246468", "103438", "d8fff8", "3c9c98", hard=0, hiw=0.3, line=0.25)
BEL15 = mat2("fffcf4", "ece0dc", "a498ac", "584c64", "ffffff", "d8ccd0", hard=0, hiw=0.4, line=0.35)
KORID = lum("ffe8b8", 1.0)
SHTK, SHTB = mat2("ff6c5c", "e0342c", "841c2c", "3c0c18", "ffd8c8", "c83438", hard=0, hiw=0.15, line=0.30), mat2("fffaf0", "ece0d8", "a094a8", "54485c", "ffffff", "d8ccd0", hard=0, hiw=0.15, line=0.30)
BZH, BZHP = mat2("ffe45c", "fcbc1c", "b0681c", "543010", "fffce0", "e8a020", hard=0, hiw=1.0, line=0.35), mat2("ff7c5c", "d8402c", "781c20", "380c14", "ffd0b8", "b83830", hard=0, hiw=0.5, line=0.35)
BGO, BGOP = mat2("6ca8ff", "3c70e0", "1c3484", "0c1840", "e0f0ff", "3c64c8", hard=0, hiw=1.0, line=0.35), mat2("fff4e0", "dcc8b4", "8c7888", "483c50", "ffffff", "c0ac9c", hard=0, hiw=0.4, line=0.35)
FUTB = [mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.1, line=0.3) for a, b, d, e in (("ffe070", "f4bc40", "a06c30", "4c3014"), ("ff8c78", "e85c50", "8c2c3c", "44141c"), ("8ce0f0", "4cb8d8", "286c90", "103048"), ("c8a0f8", "9470e0", "4c3890", "201844"))]
LADON = mat2("ffdcb8", "f4b88c", "b87060", "5c3038", "fff4e0", "e0a080", hard=0, hiw=0.2, line=0.35)
KURT = mat2("6c8cff", "3c58d8", "1c2878", "0c1438", "dce8ff", "3c50b8", hard=0, hiw=0.15, line=0.30)
PARIK = [mat2(a, b, d, "4c1810", "fff0c0", b, hard=0, hiw=0.3, line=0.3) for a, b, d in (("ffb048", "f47c20", "a83c18"), ("ff9c38", "e86818", "98341c"), ("ffc060", "fc8c28", "b44818"))]
NOSKI = [mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.1, line=0.3) for a, b, d, e in (("8cc8ff", "5c98e0", "30508c", "182848"), ("ffd070", "f0a438", "985c2c", "4c2c18"), ("ff9cc0", "e86c9c", "943c68", "481c34"), ("a8e080", "70bc54", "3c743c", "1c3c20"))]
TAPKI = [mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.3, line=0.4) for a, b, d, e in (("ff8c6c", "e85c44", "8c2c2c", "481418"), ("9c88f0", "6c5cd0", "38307c", "1c183c"), ("ffe070", "f0b838", "986428", "4c3014"), ("6cd8d0", "38acac", "1c5c68", "0c2c34"))]
STUL = [mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.7, line=0.35) for a, b, d, e in (("ffcc50", "f0a028", "985020", "482410"), ("5cbcf0", "3490d0", "1c4c84", "0c2444"), ("ff8478", "e85450", "8c2838", "44101c"), ("8cd870", "58b048", "2c6838", "14341c"))]
PERCH = mat2("ffffff", "f0ecf0", "a8a0b8", "544c68", "ffffff", "d8d0dc", hard=0, hiw=0.2, line=0.35)
ZVEZ = lum("ffe450", 0.6)


def lino15(c):
    """Линолеум игровой 2,4 × 2,4: крупные мягкие клетки."""
    for i in range(4):
        for j in range(4):
            c.drawRect(skia.Rect.MakeXYWH(i * 0.6, j * 0.6, 0.6, 0.6), pt("f8dcb8" if (i + j) % 2 else "f0c89c"))
            c.drawPath(rr(i * 0.6, j * 0.6, 0.6, 0.6, 0.001), pt("d09c74", 0.8, 0.008))
    q = rnd(8)
    for _ in range(300):
        c.drawCircle(q.uniform(0, 2.4), q.uniform(0, 2.4), q.uniform(0.004, 0.010), pt("ffffff" if q.random() < 0.6 else "c89068", 0.35))
    for _ in range(5200):  # крошка линолеума
        x, y, a = q.uniform(0, 2.4), q.uniform(0, 2.4), q.uniform(0, 3.14)
        c.drawLine(x, y, x + 0.006 * math.cos(a), y + 0.006 * math.sin(a), pt(("b87c54", "fff4e4", "8c6450", "e8a878")[int(q.integers(4))], 0.42, 0.0026))
    for i in range(5):  # швы полотна: тёмная щель и светлый кант
        for a, b in (((i * 0.6, 0), (i * 0.6, 2.4)), ((0, i * 0.6), (2.4, i * 0.6))):
            c.drawLine(*a, *b, pt("8c5c40", 0.75, 0.005)), c.drawLine(a[0] + 0.005, a[1] + 0.005, b[0] + 0.005, b[1] + 0.005, pt("fff0dc", 0.55, 0.003))
    for _ in range(34):  # следы подошв и колёсиков
        x, y, a, l_ = q.uniform(0, 2.4), q.uniform(0, 2.4), q.uniform(0, 3.14), q.uniform(0.05, 0.22)
        p_ = skia.Path()
        p_.moveTo(x, y), p_.quadTo(x + l_ * 0.5 * math.cos(a) + 0.02, y + l_ * 0.5 * math.sin(a), x + l_ * math.cos(a), y + l_ * math.sin(a) + 0.02)
        c.drawPath(p_, pt("5c4038", 0.20, 0.005))


def kubik(c, s, k):
    c.drawRect(skia.Rect.MakeWH(1, 1), pt("fff4e0")), c.drawPath(rr(0.08, 0.08, 0.84, 0.84, 0.10), pt(k, 1, 0.07)), lab(c, s, 0.5, 0.52, 0.66, BLACK(), pt(k))


def init():
    if "готово" in _V:
        return
    f01.init(), BO.init(), Sa.init()
    tx = Tex(3072, 3072)
    tx.add("лино", 2.4, 2.4, lino15, 330)
    DG.drawings(tx, 0.72)
    for i, (s, k) in enumerate((("С", "e8443c"), ("М", "3c78e0"), ("Е", "38a858"), ("Х", "f09c28"))):
        tx.add(f"куб{i}", 1, 1, lambda c, s=s, k=k: kubik(c, s, k), 260)
    for i in range(4):
        tx.add(f"рис{i}", 1, 1.3, lambda c, i=i: BO.ris_det(c, 0, 0, (0, 3, 1, 4)[i], 1.0), 300)
    sk, sp = skydome([(0, "e8f4ff"), (1, "fff0dc")], None, None, horizon="fff0dc")
    pl = Place(tx.done(), np.full((8, 8, 3), (240, 210, 180), "u1"), (-5, 5, 1.0), sk, sp, L=(-0.52, -0.42, 0.74), fog=(255, 232, 200, 12.0, 80.0, 1, 1), dark=0.62)
    pl.tn = np.array([1.02, 0.98, 0.94, 1.0, 0.5])
    _V["pl"] = pl
    g = Geo()
    for i in range(-2, 2):
        for j in range(-1, 2):
            g.face([(2.4 * i, 2.4 * j - 0.9, 0.004), (2.4 * i + 2.4, 2.4 * j - 0.9, 0.004), (2.4 * i + 2.4, 2.4 * j + 1.5, 0.004), (2.4 * i, 2.4 * j + 1.5, 0.004)], LIN, tx.full("лино"))
    YW, DX0, DX1 = 2.30, 0.44, 0.96  # стена, проём двери
    for a, b in ((-3.0, DX0), (DX1, 3.0)):
        g.box(((a + b) / 2, YW + 0.06, 0.42), (b - a, 0.12, 0.84), NIZ15), g.box(((a + b) / 2, YW + 0.06, 1.6), (b - a, 0.12, 1.5), STEN15)
        rbox(g, ((a + b) / 2, YW - 0.01, 0.05), (b - a, 0.03, 0.10), 0.008, BEL15, n=2)
        rbox(g, ((a + b) / 2, YW - 0.005, 0.85), (b - a, 0.03, 0.04), 0.008, BEL15, n=1)
    for x in (DX0, DX1):
        rbox(g, (x, YW, 1.0), (0.07, 0.16, 2.0), 0.01, BEL15, n=1)
    g.face([(DX0, YW + 0.9, 0.0), (DX1 + 0.5, YW + 0.9, 0.0), (DX1 + 0.5, YW + 0.9, 2.0), (DX0, YW + 0.9, 2.0)], KORID)
    Md = T_(DX1 - 0.03, YW + 0.02, 0) @ R_("z", -62)  # створка открыта внутрь коридора
    rbox(g, (-0.25, 0.0, 1.0), (0.50, 0.04, 1.98), 0.008, BEL15, Md, n=1)
    # стулья
    for i, x in enumerate(STX):
        for sx in (-1, 1):
            for sy in (-1, 1):
                g.tube([(x + sx * 0.105, STY + sy * 0.11, 0.0), (x + sx * 0.095, STY + sy * 0.10, 0.30)], 0.013, STUL[i], 12)
        rbox(g, (x, STY, 0.310), (0.27, 0.28, 0.026), 0.012, STUL[i], n=3)
        for sx in (-1, 1):
            g.tube([(x + sx * 0.105, STY + 0.12, 0.31), (x + sx * 0.10, STY + 0.16, 0.60)], 0.012, STUL[i], 10)
        rbox(g, (x, STY + 0.155, 0.56), (0.26, 0.025, 0.12), 0.012, STUL[i], n=2)
    # кубики и мяч
    for i, (x, y, z, a) in enumerate(((0.93, 1.06, 0.075, 18), (1.05, 1.24, 0.075, -12), (0.98, 1.14, 0.225, 32), (-1.02, 1.30, 0.075, 40))):
        M = T_(x, y, z + 0.004) @ R_("z", a)
        rbox(g, (0, 0, 0), (0.15, 0.15, 0.15), 0.012, STUL[(i + 1) % 4], M, n=2)
        for q_ in (((-0.075, -0.0765, -0.075), (1, 0, 0), (0, 0, 1)), ((-0.0765, 0.075, -0.075), (0, -1, 0), (0, 0, 1)), ((-0.075, -0.075, 0.0765), (1, 0, 0), (0, 1, 0))):
            o, a_, b_ = [np.array(v, "f8") for v in q_]
            P = [o + 0.018 * a_ + 0.018 * b_, o + 0.132 * a_ + 0.018 * b_, o + 0.132 * a_ + 0.132 * b_, o + 0.018 * a_ + 0.132 * b_]
            g.face([tuple((M @ [*p, 1])[:3]) for p in P], KUB, tx.full(f"куб{i}"))
    _V["комната"] = g.done()
    g = Geo()
    YS = 2.05
    for i in range(-2, 2):
        for j in range(-1, 1):
            g.face([(2.4 * i + 0.3, 2.4 * j - 0.3, 0.004), (2.4 * i + 2.7, 2.4 * j - 0.3, 0.004), (2.4 * i + 2.7, 2.4 * j + 2.1, 0.004), (2.4 * i + 0.3, 2.4 * j + 2.1, 0.004)], LIN, tx.full("лино"))
    g.box((0, YS + 0.06, 0.40), (6, 0.12, 0.80), NIZ15), g.box((0, YS + 0.06, 1.7), (6, 0.12, 1.8), STEN15)
    rbox(g, (0, YS - 0.01, 0.05), (6, 0.03, 0.10), 0.008, BEL15, n=2), rbox(g, (0, YS - 0.005, 0.81), (6, 0.03, 0.04), 0.008, BEL15, n=1)
    for i, (x, zc, w, a) in enumerate(((-0.62, 1.20, 0.30, -4), (-0.21, 1.30, 0.28, 5), (0.22, 1.20, 0.30, -3), (0.64, 1.31, 0.28, 4))):
        M = T_(x, YS - 0.006, zc) @ R_("y", a)
        g.face([tuple((M @ [sx * w / 2, 0, sz_ * w * 0.65, 1])[:3]) for sx, sz_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], KUB, tx.full(f"рис{i}"))
    P = [np.array([x, YS - 0.10, 1.74 - 0.16 * (1 - (2 * abs(((x + 0.9) / 0.9) % 1 - 0.5)) ** 2)]) for x in np.linspace(-1.35, 1.35, 61)]
    g.tube([tuple(p) for p in P], 0.004, BEL15, 8)
    for i in range(1, 60, 3):  # флажки
        a, b = P[i], P[min(i + 2, 60)]
        c_ = 0.5 * (a + b) + [0, -0.004, -0.13]
        for q_ in ([a, c_, b], [b, c_, a]):
            g.face([tuple(p) for p in q_], STUL[i // 3 % 4])
    for i, (x, y, zc, a) in enumerate(((0.62, 1.30, 0.085, 18), (0.80, 1.42, 0.085, -14), (0.70, 1.35, 0.255, 34), (-0.66, 1.46, 0.085, 24))):
        M = T_(x, y, zc + 0.004) @ R_("z", a) @ S_(1.13)
        rbox(g, (0, 0, 0), (0.15, 0.15, 0.15), 0.012, STUL[(i + 1) % 4], M, n=2)
        for o, a_, b_ in (((-0.075, -0.0765, -0.075), (1, 0, 0), (0, 0, 1)), ((-0.0765, 0.075, -0.075), (0, -1, 0), (0, 0, 1)), ((-0.075, -0.075, 0.0765), (1, 0, 0), (0, 1, 0))):
            o, a_, b_ = np.array(o), np.array(a_, "f8"), np.array(b_, "f8")
            g.face([tuple((M @ [*(o + p * a_ + q * b_), 1])[:3]) for p, q in ((0.018, 0.018), (0.132, 0.018), (0.132, 0.132), (0.018, 0.132))], KUB, tx.full(f"куб{i}"))
    _V["манеж"] = g.done()
    old = DG._B.pop(("l", 0), None)
    _V["сотня"] = DG.loose(tx, 0)
    DG._B.pop(("l", 0), None)
    if old is not None:
        DG._B[("l", 0)] = old
    for nm, m, p in (("жёлтый", BZH, BZHP), ("синий", BGO, BGOP)):
        g = Geo()
        N11.tufla(g, np.eye(4), m, p, krug=True)
        _V[nm] = g.done()
    for i in range(4):
        g = Geo()  # тапочек: ноль под щиколоткой, носок в −y
        grid(g, lambda u, v: (0.040 * np.sin(pi * v) ** 0.55 * np.cos(2 * pi * u) * (1 + 0.12 * v), -0.045 + 0.085 * np.cos(pi * v) * -1, 0.026 + 0.026 * np.sin(pi * v) ** 0.55 * np.sin(2 * pi * u) + 0.012 * np.clip(v - 0.45, 0, 1)), 28, 18, TAPKI[i], None, flip=True)
        grid(g, lambda u, v: (0.040 * np.sin(pi * v) ** 0.55 * np.cos(2 * pi * u) * (1 + 0.12 * v), -0.045 + 0.085 * np.cos(pi * v) * -1, 0.026 + 0.026 * np.sin(pi * v) ** 0.55 * np.sin(2 * pi * u) + 0.012 * np.clip(v - 0.45, 0, 1)), 28, 18, TAPKI[i], None, flip=False)
        g.lathe([(0.013 * sin(a), 0.013 - 0.013 * cos(a)) for a in np.linspace(0, pi, 12)], BEL15, T_(0, 0.078 - 0.16, 0.052), 16, 60)
        _V["тапок", i] = g.done()
    _V["готово"] = 1


STX, STY = (-0.84, -0.44, -0.04, 0.33), 1.78
KUB = mat2("ffffff", "e8dcd8", "9c8ca0", "4c4058", "ffffff", "d0c4c8", tex=1, hard=0, hiw=0.3, line=0.0)


def polosat(g, P, r, n0=0, shag=0.052):
    """Полосатая штанина вдоль ломаной P: кольца красное — белое."""
    C_ = N11.put_([tuple(p) for p in P], 16)
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C_, axis=0), axis=1))]
    m = max(2, int(d[-1] / shag))
    e = np.linspace(0, d[-1], m * 4 + 1)
    Q = np.stack([np.interp(e, d, C_[:, k]) for k in range(3)], 1)
    for i in range(m):
        g.tube([tuple(p) for p in Q[4 * i:4 * i + 5]], r(i / max(m - 1, 1)), SHTK if (i + n0) % 2 else SHTB, 28)


# ------------------------------------------------------------ дети: ноги до колен
def detki(X, t):
    """Четверо на стульчиках, видно до плеч: после пинка трясутся от смеха и держатся за животы; крайний срывается за носом."""
    s = io_(t, PINOK + 0.10, PINOK + 0.45)
    for i, x in enumerate(STX):
        g = Geo()
        beg = i == 3 and t > ZA
        f = (6.4, 7.3, 5.8, 6.9)[i]
        dr = 0.010 * s * abs(sin(1.6 * f * t + i))
        u = max(0.0, t - ZA)
        w_ = cl(u / 1.25)
        p = (1 - w_) ** 2 * np.array([x, STY - 0.20, 0]) + 2 * w_ * (1 - w_) * np.array([0.72, STY - 0.16, 0]) + w_ * w_ * np.array([0.63, 2.70, 0])  # в обход стула
        for j, sd in enumerate((-1, 1)):
            a = (5 + 3 * sin(1.7 * t + i)) * (1 - s) + s * (24 * sin(f * t + pi * j + i) + 6)
            Kn = np.array([x + sd * 0.055, STY - 0.15, 0.345 + 0.4 * dr])
            if beg:  # соскочил и побежал к двери
                w = sin(2 * pi * 2.6 * u + pi * j)
                An = p + np.array([sd * 0.045, 0.12 * w, 0.075 + 0.07 * max(0.0, cos(2 * pi * 2.6 * u + pi * j))])
                Kn = p + np.array([sd * 0.05, 0.06 + 0.06 * w, 0.27])
                M = T_(*An) @ R_("z", 160) @ R_("x", -20 * w) @ T_(0, 0, -0.055)
            else:
                An = Kn + 0.235 * np.array([0, -sin(rad_(a)), -cos(rad_(a))])
                M = T_(*An) @ R_("z", sd * 6) @ R_("x", -a) @ T_(0, 0, -0.055)
            X.add(_V["тапок", i], M)
            H_ = Kn + (np.array([0, 0.20, 0.012]) if not beg else np.array([0, -0.02, 0.19]))
            C_ = N11.put_([H_, mix(H_, Kn, 0.6), Kn, mix(Kn, An, 0.35), mix(Kn, An, 0.80)], 8)
            g.tube([tuple(q) for q in C_], 0.036, NOSKI[i], 22)
            g.tube([tuple(mix(Kn, An, 0.76)), tuple(An + [0, 0, -0.006])], 0.028, BEL15, 18)
        # футболка и руки
        B = p + np.array([0, 0.0, 0.40]) if beg else np.array([x, STY + 0.045, 0.325 + dr])
        nk = (0.02 if beg else -0.055 * s * (0.6 + 0.4 * sin(f * t + i)))  # сгибается от смеха
        grid(g, lambda u_, v: (B[0] + (0.094 + 0.016 * np.sin(pi * v)) * (1 - 0.55 * np.clip((v - 0.80) / 0.2, 0, 1) ** 2) * np.cos(2 * pi * u_), B[1] + nk * v + (0.068 + 0.012 * np.sin(pi * v)) * (1 - 0.55 * np.clip((v - 0.80) / 0.2, 0, 1) ** 2) * np.sin(2 * pi * u_), B[2] - 0.01 + 0.36 * v), 36, 22, FUTB[i], None, flip=False)
        for sd in (-1, 1):
            S0 = B + np.array([sd * 0.096, nk * 0.9, 0.285])
            if beg:
                w = sin(2 * pi * 2.6 * u + pi * (sd > 0) + pi)
                E_, K_ = S0 + np.array([sd * 0.035, 0.03 * w, -0.12]), S0 + np.array([sd * 0.02, 0.10 + 0.05 * w, -0.13 + 0.06 * w])
            else:
                kol = np.array([x + sd * 0.060, STY - 0.145, 0.400])
                zhiv = B + np.array([sd * 0.030, -0.105 + nk * 0.4, 0.12])
                K_ = mix(kol, zhiv, s) + np.array([0, 0, 0.006 * s * sin(2 * f * t)])
                E_ = mix(S0, K_, 0.5) + np.array([sd * 0.055, 0.03, -0.03])
            C_ = N11.put_([S0, E_, K_], 10)
            n1 = 9
            g.tube([tuple(q) for q in C_[:n1]], 0.034, FUTB[i], 18), g.tube([tuple(q) for q in C_[n1 - 2:]], 0.021, LADON, 16)
            g.lathe([(0.029 * sin(a), 0.029 - 0.029 * cos(a)) for a in np.linspace(0, pi, 12)], LADON, T_(*(K_ - [0, 0, 0.029])), 18, 60)
            if not beg:  # пальцы: четыре обхватывают живот, большой сверху
                for q_ in range(4):
                    z_ = K_[2] + 0.017 - 0.0125 * q_
                    x_ = K_[0] - sd * 0.012
                    L_ = (0.040, 0.046, 0.043, 0.035)[q_]
                    g.tube([(x_, K_[1] - 0.018, z_), (x_ - sd * L_ * 0.55, K_[1] - 0.030, z_ - 0.002), (x_ - sd * L_, K_[1] - 0.024, z_ - 0.004)], 0.0068, LADON, 12)
                    g.lathe([(0.0068 * sin(a), 0.0068 - 0.0068 * cos(a)) for a in np.linspace(0, pi, 7)], LADON, T_(x_ - sd * L_, K_[1] - 0.024, z_ - 0.0108), 10, 60)
                g.tube([(K_[0], K_[1] - 0.012, K_[2] + 0.020), (K_[0] - sd * 0.014, K_[1] - 0.026, K_[2] + 0.034), (K_[0] - sd * 0.030, K_[1] - 0.030, K_[2] + 0.036)], 0.0075, LADON, 12)
        X.add(g.done())


def kloun15(X, t):
    """«Ты» со спины: нагнулся за сотней, видно полосатые штаны с заплаткой, синие башмаки и рыжий парик между ног; от пинка улетает вверх."""
    n = max(0.0, t - VZLET)
    if n > 0.60:
        return
    fly = np.array([0.25 * n, 1.1 * n, 4.6 * n - 2.2 * n * n])
    kr = 1 - cl(n * 3.2)
    dy = 0.008 * sin(5.5 * t) * (t < PINOK)
    TZ = np.array([0.018 * sin(2.7 * t) * kr, 0.0, 0.80 + dy]) + fly
    g = Geo()
    for j, sd in enumerate((-1, 1)):
        A = np.array([sd * 0.235, 0.04, 0.004]) + fly + np.array([sd * 0.14 * (1 - kr), -0.10 * (1 - kr), 0.16 * (1 - kr)])
        M = T_(*A) @ R_("z", 180 - sd * 24) @ R_("x", 50 * (1 - kr)) @ S_(1.38)
        X.add(_V["синий"], M)
        a = A + (M[:3, :3] @ np.array([0, 0.02, 0.085]))
        K_ = mix(TZ + np.array([sd * 0.33, 0.10, -0.26]), np.array([sd * 0.215, 0.10, 0.44]) + fly, kr)
        polosat(g, [a, K_, TZ + np.array([sd * 0.105, 0.0, -0.05])], lambda q: 0.064 + 0.050 * q ** 1.4, n0=0)
    # таз: такие же полосы кольцами
    zs = np.linspace(-pi / 2, pi / 2, 9)
    for k in range(8):
        grid(g, lambda u, v, k=k: (TZ[0] + (0.222 * np.cos(zs[k] + (zs[k + 1] - zs[k]) * v)) * np.cos(2 * pi * u) * (1 + 0.10 * np.abs(np.cos(2 * pi * u))), TZ[1] + (0.185 * np.cos(zs[k] + (zs[k + 1] - zs[k]) * v)) * np.sin(2 * pi * u), TZ[2] + 0.02 + 0.190 * np.sin(zs[k] + (zs[k + 1] - zs[k]) * v)), 48, 6, SHTK if k % 2 else SHTB, None, flip=False)
    # заплатка
    e = lambda u, v: ((u - 0.5) * 0.115, (v - 0.5) * 0.115)
    zp = lambda u, v: (TZ[0] + 0.075 + e(u, v)[0], TZ[1] - 0.193 * np.sqrt(np.clip(1 - ((0.075 + e(u, v)[0]) / 0.235) ** 2 - ((0.03 + e(u, v)[1]) / 0.190) ** 2, 0, 1)) - 0.003, TZ[2] + 0.05 + e(u, v)[1])
    grid(g, zp, 10, 10, STUL[0], None, flip=False), grid(g, zp, 10, 10, STUL[0], None, flip=True)
    # спина и плечи уходят вперёд и вниз
    C_ = N11.put_([TZ + [0, 0.06, 0.06], TZ + [0, 0.26, 0.05], TZ + [0, 0.46, -0.10], TZ + [0, 0.55, -0.22]], 10)
    m = len(C_)
    from wheels import grid as setka
    d = np.gradient(C_, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    e1 = np.array([1.0, 0, 0])
    e2 = np.cross(d, e1)
    u = np.linspace(0, 2 * pi, 41)
    Rr = np.array([(0.175 + 0.03 * sin(pi * i / (m - 1))) * (1 if i < m - 6 else math.sqrt(max(0.0, 1 - ((i - m + 6) / 5.0) ** 2)) + 0.02) for i in range(m)])
    N_ = np.cos(u)[None, :, None] * e1 + np.sin(u)[None, :, None] * e2[:, None, :]
    P = C_[:, None, :] + Rr[:, None, None] * N_ * [1.08, 0.8, 0.8]
    setka(g, P, N_, KURT), setka(g, P[:, ::-1], N_[:, ::-1], KURT)
    # парик: рыжие кудри между колен
    G0, q = TZ + np.array([0, 0.60, -0.36]), rnd(4)
    g.lathe([(0.105 * sin(a), -0.080 * cos(a)) for a in np.linspace(0, pi, 14)], PARIK[2], T_(*G0), 24, 60)
    for i in range(60):
        d_ = un(np.array([q.uniform(-1, 1), q.uniform(-1, 0.5), q.uniform(-1, 1)]))
        r = q.uniform(0.032, 0.046)
        g.lathe([(r * sin(a), -r * cos(a)) for a in np.linspace(0, pi, 10)], PARIK[i % 3], T_(*(G0 + d_ * [0.125, 0.10, 0.095])), 14, 60)
    X.add(g.done())


def pinok(X, t):
    """Огромный жёлтый ботинок из-под камеры: снизу справа вверх и вперёд, носком в заплатку."""
    if not 1.96 < t < 2.90:
        return
    u = in_(t, 2.02, PINOK, 2.0) - 1.0 * io_(t, PINOK + 0.14, 2.74) + 0.10 * gorb(t, PINOK, PINOK + 0.16)
    B0, B1, B2 = np.array([0.42, -1.10, -0.34]), np.array([0.30, -0.86, 0.10]), np.array([0.13, -0.66, 0.60])  # путь щиколотки
    A = (1 - u) ** 2 * B0 + 2 * u * (1 - u) * B1 + u * u * B2
    M = T_(*A) @ R_("z", 180 + mix(4, 12, u)) @ R_("x", -mix(-10, 24, u)) @ T_(0, 0, -0.10) @ S_(1.75)
    X.add(_V["жёлтый"], M)
    g = Geo()
    B = A + M[:3, :3] @ np.array([0, 0.012, 0.035])
    H_ = np.array([0.62, -1.75, 0.30])
    up = un(H_ - B)
    L_ = np.linalg.norm(H_ - B)
    g.tube([tuple(B + up * k) for k in np.linspace(-0.02, L_, 5)], 0.082, STUL[3], 28)
    for k in (0.10, 0.24, 0.38, 0.52):
        g.tube([tuple(B + up * k), tuple(B + up * (k + 0.06))], 0.086, BEL15, 28)
    X.add(g.done())


def nos15(t):
    """Красный нос на полу: влетает слева, прыгает и катится мимо тапочек за дверь. Место и путь качения."""
    n = t - TB
    r = 0.044
    P0, P1, P2 = np.array([-0.66, 0.92]), np.array([0.64, 0.86]), np.array([0.91, 2.90])
    u = 1 - (1 - cl(n / 1.95)) ** 1.08
    p = (1 - u) ** 2 * P0 + 2 * u * (1 - u) * P1 + u * u * P2
    z, m = r, n + 0.10
    for d, h in ((0.30, 0.20), (0.24, 0.09), (0.16, 0.035)):
        if m < d:
            z += h * 4 * (m / d) * (1 - m / d)
            break
        m -= d
    return np.array([p[0], p[1], z]), u


def s15a(t):
    """Глазами зала: клоун со спины, сотня, пинок."""
    init()
    pl = _V["pl"]
    q = io_(t, 0.3, 2.2)
    n = t - PINOK
    tr = 0.014 * exp(-max(n, 0) * 9) * sin(max(n, 0) * 70) if n > 0 else 0.0
    E = np.array([0.03 - 0.03 * q, -1.62 + 0.14 * q, 0.44 + tr])
    A = np.array([0.0, 0.0, 0.335 + tr])
    v = (E, A, 41.0, 0.0)
    X, Y = Kucha(), Kucha()
    X.add(_V["манеж"])
    k = 0.0 if n < 0 else 0.10 * sin(pi * cl(n / 0.62))
    Y.add(_V["сотня"], T_(0.0, 0.50 - 0.10 * io_(n, 0, 0.6), 0.012 + k) @ R_("z", -9 + 26 * io_(n, 0, 0.6)) @ R_("x", 14 * (n < 0) + 26 * sin(2 * pi * cl(n / 0.62))) @ S_(2.05))
    kloun15(Y, t), pinok(Y, t)
    Y.light((-0.5, -0.9, 1.5), "fff0d8", 2.2, 0.35)
    L = [Far((pl, X, v, ((0, 1.6, 0.8), 1.6)), soft=2.2, dim=1.0), Near((pl, Y, v, ((0, 0.1, 0.45), 1.1)), line=0.005, key=701)]
    if t < VZLET + 0.45:  # белая перчатка тянется за сотней
        L.insert(1, perchatka(t, v))
    if t < 0.62:  # нос у объектива уходит вверх
        u = in_(t, 0.04, 0.60, 1.7)
        d = un(A - E)
        p = E + d * mix(0.050, 0.42, u) + np.array([0.02 * u, 0, 0.42 * u ** 1.4])
        Z = Kucha()
        Z.add(BO._Q["нос"], T_(*p) @ S_(1.6))
        L.append(Near((pl, Z, v, (tuple(p), 0.3)), line=0.003, key=703))
    if 0 <= n < 0.42:
        L.append(lambda c, *_: zvezdy(c, v, n))
    kino.look(vin=0.16, con=0.10, sat=1.08, bloom=0.12)
    return L


def s15b(t):
    """С пола: нос катится мимо тапочек к двери."""
    init()
    pl = _V["pl"]
    (p, u) = nos15(t)
    b = io_(t, 3.30, 4.35)
    x = mix(-0.30 + 0.12 * io_(t, TB, 3.5), 0.40, b)
    E = np.array([x, mix(0.36, 0.66, b), mix(0.150, 0.145, b)])
    A = E + np.array([mix(0.08, 0.13, b), 1.0, -mix(0.275, 0.262, b)])  # верх кадра режет детей по пояс
    v = (E, A, 37.0, 0.0)
    X, Y = Kucha(), Kucha()
    X.add(_V["комната"])
    detki(Y, t)
    Y.add(_V["сотня"], T_(-0.15, 0.80, 0.012) @ R_("z", 14) @ S_(1.15))  # сотня так и лежит
    Y.add(BO._Q["нос"], T_(*p) @ R_("y", 1500 * u) @ S_(1.76))
    kino.look(vin=0.16, con=0.10, sat=1.08, bloom=0.14)
    return [Far((pl, X, v, ((0.1, 1.6, 0.4), 1.6)), soft=1.2, dim=1.0), Near((pl, Y, v, ((0.0, 1.5, 0.25), 1.1)), line=0.004, key=705)]


def zvezdy(c, v, n):
    """Звёзды удара у верхнего края."""
    w = cam(v)
    d = w.R @ (np.array([0.06, -0.20, 0.84]) - w.E)
    x0, y0 = 540 + 1080 * w.F / w.W * d[0] / d[2], max(120, 960 - 1080 * w.F / w.W * d[1] / d[2])
    k = back(n, 0.0, 0.16, 1.6)
    a = 1 - io_(n, 0.24, 0.42)
    for i in range(9):
        an = 2 * pi * i / 9 + 0.3
        r = 330 * k * (1.0 if i % 2 else 0.72)
        x, y, s_ = x0 + r * cos(an), y0 + 0.8 * r * sin(an), (58 if i % 2 else 38) * k
        P = [(x + s_ * (1 if j % 2 == 0 else 0.42) * sin(pi * j / 5 + n * 5), y - s_ * (1 if j % 2 == 0 else 0.42) * cos(pi * j / 5 + n * 5)) for j in range(10)]
        c.drawPath(kit.poly(P), pt("8c3c10", a, 12)), c.drawPath(kit.poly(P), pt("ffe450" if i % 2 else "ffffff", a))


def perchatka(t, v):
    """Белая перчатка сверху слева: тянется, пальцы почти на сотне; от пинка её уносит."""
    pl = _V["pl"]
    n = max(0.0, t - VZLET)
    u = io_(t, 0.70, 1.52)
    W = vlerp((0.13, 0.47, 0.34), (0.105, 0.475, 0.115), u) + np.array([0.004 * sin(9 * t), 0, 0.004 * sin(7 * t)]) + np.array([0.25 * n, 1.1 * n, 4.6 * n])
    m = Obem("vadim", np.array([0.10, 0.62, 0.60]) + 0.6 * (W - [0.105, 0.475, 0.115]), dict(open=0.5), fwd=(0, 1, 0), lean=20)
    m.tolko = True
    m.ruka(-1, W, [("open2", 0.55 * (1 - u) + 0.15), ("relax", 0.45 * (1 - u) + 0.85 * u)], un(np.array([-0.45, -0.10, -0.85])), un(np.array([0.60, -0.60, 0.50])), None, (0.6, 0.3, 0.4))
    Q = Kucha()
    old = Ob.MAT["maks"]
    Ob.MAT["maks"] = {k: (PERCH if k in ("kist", "nogot") else (KURT if k == "tkan" else (SHTB if k == "rub" else x))) for k, x in old.items()}
    m.v_scenu(Q)
    Ob.MAT["maks"] = old
    return Near((pl, Q, v, (tuple(W), 0.5)), line=0.004, key=702)


s15a.build = s15b.build = init
SHOTS = [(s15a, 0.0, None), (s15b, TB, None)]
TITLES = []


def top(c, t):
    k = 1 - io_(t, 0.02, 0.16)
    if k > 0.01:
        c.drawPaint(pt("d8201c", k))
