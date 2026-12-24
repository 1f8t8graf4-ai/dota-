"""Туловище, костюм и готовые позы героев."""

from math import asin, cos, pi, sin

import hand
from figure import CLOTH, G, L, Lens, P, R, S, X, arm, glow, leg, m, mix, paint, pop, spath, tr, v
from heads import HEADS

TAN = dict(hand.SKIN, hi="ffd0a0", base="e8b288", mid="cf8f70", shade="a5614f", deep="6f3236")
RUDDY = dict(hand.SKIN, hi="f6c49c", base="dfa585", mid="c17e6b", shade="97554d", deep="63303a")
OLIVE = dict(hand.SKIN, hi="ffcf9b", base="e2a779", mid="c5805f", shade="985444", deep="642e33")

WEAR = dict(
    vadim=dict(cl="navy", tie=("ca4743", "8e2235", "310c24"), skin=hand.SKIN, wide=1.0, neck=(47, "a35d4c", "753743")),
    max=dict(cl="blue", tie=("5b9cc4", "2f6690", "14304c"), skin=TAN, wide=0.98, neck=(44, "b8735c", "80443f")),
    boss=dict(cl="coal", tie=("a8323c", "701a2a", "2c0a18"), stripe="d8a860", skin=RUDDY, wide=1.13, neck=(54, "a8685c", "743f42"), vest=True),
    misha=dict(cl="linen", skin=OLIVE, wide=1.10, neck=(54, "a8664c", "6e3a35"), open=True),
)


class Roll:
    """Разворот корпуса: детали груди едут по дуге."""

    def __init__(self, a, w=1.0):
        self.a, self.r = a, 212 * w

    def __call__(self, *pts):
        o = []
        for q in pts:
            z = []
            for i in range(0, len(q), 2):
                a = asin(max(-0.995, min(0.995, q[i] / self.r)))
                z += [self.r * sin(a + self.a), q[i + 1]]
            o.append(tuple(z))
        return o


def neck(spec, dx=0):
    n, c1, c2 = spec["neck"]
    P(c1, (-n, 30), (n, 30), (n + 8, 100), (0, 152), (-n - 8, 100))
    P(c2, (-n, 62), (-10, 100, n * 0.6 + dx, 88, n, 52), (n + 8, 100), (0, 150), (-n - 6, 104))


def torso(who, turn=0.0, hem=524, breath=0.0, tie_k=0.0, rim="74cadd", warm="edac71", flap=None, square=True):
    spec = WEAR[who]
    cl, w = CLOTH[spec["cl"]], spec["wide"]
    T = Roll(turn, w)
    W = lambda x: x * w
    y = -3 * breath
    body = [(-57, 65), (W(-109), 91 + y, W(-178), 88 + y, W(-198), 126 + y), (W(-172), 300), (W(-160), 420, W(-158), hem), (W(158), hem), (W(160), 420, W(172), 300), (W(198), 126 + y), (W(176), 90 + y, W(115), 93 + y, 56, 66)]
    if flap is not None:  # полы расходятся ниже пуговицы
        a, b = flap
        body[2:6] = [(W(-172), 300), (W(-158), 420, W(-166), 500), (W(-176) - a, 560, W(-170) - a, 606), (W(-110), 628, W(-58) - a * 0.6, 604), (W(-14), 520, 8, 404), (W(24), 520, W(64) + b * 0.6, 602), (W(116), 628, W(170) + b, 604), (W(176) + b, 560, W(166), 500), (W(158), 420, W(172), 300)]
    c = m.c
    if spec.get("open"):
        P(X(-200, 200, "a9a8c6", "f3efec", "f9f4ee", "dedce8", "a09fc0", "7d7ba6"), *body)
        c.save()
        c.clipPath(m.path(body), True)
        for q in ([(-150, 170), (-110, 210, -120, 330, -150, 420), (-96, 330, -92, 220, -150, 170)], [(40, 300), (90, 330, 100, 420, 60, 500), (150, 400, 120, 310, 40, 300)], [(-30, 360), (-60, 420, -40, 480, -70, 520), (-10, 470, -10, 400, -30, 360)], [(120, 160), (90, 210, 110, 270, 90, 300), (150, 250, 150, 190, 120, 160)]):
            c.drawPath(m.path(q), paint("7a8482b0", 6))
        c.restore()
        neck(spec, turn * 40)
        P(spec["neck"][1], *T((-40, 84), (0, 246), (40, 84)))
        P(spec["skin"]["base"], *T((-34, 100), (-18, 120, 6, 128, 10, 150), (2, 226), (-30, 130)))
        L("80" + spec["skin"]["deep"], 1.8, *T((-30, 118), (-10, 130, 6, 124)), )
        for s in (-1, 1):
            P("ffffff" if s < 0 else "e2e0ec", *T((s * 40, 60), (s * 74, 78, s * 84, 100), (s * 62, 172), (s * 4, 250), (s * 22, 160)))
            P("608e8cb8", *T((s * 40, 74), (s * 60, 100), (s * 50, 160), (s * 8, 238), (s * 24, 160)))
            L("906f6c98", 2, *T((s * 40, 62), (s * 74, 78, s * 84, 100), (s * 62, 172), (s * 4, 250)))
        for x in (-9, 13):
            L("706f6c98", 2, *T((x, 262), (x + 1, hem)))
        for yy in (290, 360, 430, 500):
            q = T((2, yy))[0]
            m.E("8c89ae", q[0], q[1], 4.6, 4.6)
            m.E("f7f3f2", q[0] - 0.8, q[1] - 0.8, 3.6, 3.6)
    else:
        P(X(W(-204), W(204), cl["lit"], cl["base"], cl["dark"], cl["base"], cl["dark"], cl["deep"]), *body)
        c.save()
        c.clipPath(m.path(body), True)
        P("90" + cl["deep"], *T((60, 190), (120, 210), (150, 400), (150, hem + 20), (70, hem + 20), (30, 372)))
        for q in ([(-150, 190), (-118, 250, -122, 330, -146, 380), (-96, 320, -98, 240, -150, 190)], [(24, 366), (70, 384, 110, 420, 130, 470), (90, 440, 50, 400, 24, 366)], [(-24, 366), (-70, 380, -110, 410, -134, 450), (-92, 432, -50, 396, -24, 366)]):
            c.drawPath(m.path(T(*q)), paint("a0" + cl["deep"], 4))
        c.restore()
        neck(spec, turn * 40)
        P(cl["deep"], *T((-92, 85), (0, 372), (96, 87)))
        P(G(87, 262, "9fb2c2", "e6eae8", "8fa3b8"), *T((-63, 84), (66, 84), (5, 330)))
        P(spec["neck"][1], (-50, 34), (46, 40), (51, 101), (1, 147), (-52, 99))
        P(spec["neck"][2], (-49, 58), (43, 57), (44, 98), (4, 127), (-47, 97))
        if spec.get("vest"):
            for s in (-1, 1):
                P(cl["base"] if s < 0 else cl["dark"], *T((s * 74, 120), (0, 262), (0, 390), (s * 100, 330)))
                L(cl["hi"], 1.6, *T((s * 70, 124), (0, 262)))
        k = tie_k
        a, b, d = spec["tie"]
        P(X(-44, 40, d, b, d), *T((-11, 155), (12, 156), (k + 29, 227, k * 0.5 + 20, 300), (1 + k * 0.3, 342), (k - 22, 235, -11, 155)))
        if spec.get("stripe"):
            c.save()
            c.clipPath(m.path(T((-11, 155), (12, 156), (29, 227, 20, 300), (1, 342), (-22, 235, -11, 155))), True)
            for j in range(8):
                L("a0" + spec["stripe"], 3, *T((-34, 190 + j * 20), (34, 172 + j * 20)))
            c.restore()
        P(G(130, 166, a, b, d), *T((-23, 139), (1, 130), (22, 140), (10, 167), (-10, 166)))
        L(a, 1.5, *T((-19, 139), (2, 133), (13, 136)))
        for s in (-1, 1):
            lit = s < 0
            P(G(65, 330, cl["hi"] if lit else cl["lit"], cl["lit"] if lit else cl["base"], cl["dark"], cl["base"]), *T((s * 52, 61), (s * 110, 96), (s * 89, 121), (s * 127, 130), (s * 4, 366), (s * 60, 118)))
            L(cl["line"], 1.8, *T((s * 52, 65), (s * 109, 96), (s * 89, 121), (s * 127, 130), (s * 14, 348)))
            P(G(84, 166, "98a9b8" if not lit else "c2ccd2", "f0ece4" if lit else "c8d0d8", "93a5b8"), *T((s * 48, 68), (s * 70, 95), (s * 43, 170), (s * 7, 142), (s * 44, 108)))
            L("90ffffff", 1.4, *T((s * 68, 96), (s * 42, 168)))
        if flap is None:
            L("d0" + cl["deep"], 2.4, *T((3, 366), (12, 440, 18, hem)))
            L("80" + cl["line"], 1.2, *T((6, 366), (15, 440, 21, hem)))
        q = T((9, 392))[0]
        m.E(cl["deep"], q[0], q[1], 7, 7)
        L("c0" + cl["hi"], 1.4, (q[0] - 4, q[1] - 3), (q[0], q[1] - 6, q[0] + 4, q[1] - 3))
        if square:
            P("dfe6ea", *T((92, 246), (98, 226), (110, 240), (122, 222), (138, 244)))
        L(cl["deep"], 4, *T((88, 250), (142, 246)))
        L("a0" + cl["hi"], 1.4, *T((88, 247), (142, 243)))
        for s in (-1, 1):
            L("b0" + cl["deep"], 3.2, *T((s * 66, 452), (s * 148, 440)))
            L("70" + cl["line"], 1.2, *T((s * 66, 449), (s * 148, 437)))
    for s in (-1, 1):
        L("55" + cl["deep"], 2.0, (s * W(136), 96 + y), (s * W(112), 140, s * W(126), 196))
    L("c0" + warm, 2.4, (W(-190), 118 + y), (W(-168), 92 + y, W(-118), 90 + y))
    L("90" + rim, 2.4, (W(111), 92 + y), (W(160), 90 + y, W(188), 112 + y))


def shoulders(who, turn=0.0, breath=0.0):
    w = WEAR[who]["wide"]
    return {s: v(s * 160 * w * cos(turn), 146 - 3 * breath, -s * 160 * w * sin(turn)) for s in (-1, 1)}


# ——— позы по пояс ———


def sit_max(t, st, warm, rim, only_hands=False):
    """Откинулся, локоть на столе, кулак у подбородка."""
    cl, sk = CLOTH["blue"], TAN
    b = sin(t * 1.7)
    ln, sh = Lens(2100, 250), shoulders("max", 0.22, b)
    if not only_hands:
        torso("max", 0.22, 560, b, rim=rim, warm=warm, square=False)
    arm(1, sh[1], v(96, 486, 210), ln, cl, "table", (-0.95, 0.10, 0.28), (0, 1, 0.12), v(0.8, 0.7, -0.2), sk, rim="b0" + rim, wide=0.98)
    if only_hands:
        return
    tr(6, -2 * b, 1.0, st.get("roll", -4))
    HEADS["max"](st, warm, rim)
    pop()
    arm(-1, sh[-1], v(-78, 178 - 2 * b, 170), ln, cl, "loose", (0.25, -0.95, 0.12), (0.95, 0.1, 0.35), v(-0.55, 1, 0.35), sk, rim="60" + rim, wide=0.98)


def sit_boss(t, st, warm, rim, only_hands=False):
    """Тяжело навис над столом, руки сцеплены."""
    cl, sk = CLOTH["coal"], RUDDY
    b = sin(t * 1.3)
    ln, sh = Lens(2100, 250), shoulders("boss", -0.12, b)
    if not only_hands:
        torso("boss", -0.12, 560, b, rim=rim, warm=warm, square=False)
    arm(1, sh[1], v(34, 470, 250), ln, cl, "loose", (-0.86, -0.12, 0.45), (-0.1, 0.55, -0.9), v(1.0, 0.45, -0.1), sk, rim="b0" + rim, wide=1.12, hand_size=1.1)
    arm(-1, sh[-1], v(-44, 462, 262), ln, cl, "table", (0.90, 0.08, 0.36), (0.15, 0.9, -0.42), v(-1.0, 0.45, -0.1), sk, rim="50" + rim, wide=1.12, hand_size=1.1, watch=False)
    if only_hands:
        return
    tr(-4, 8 - 2 * b, 1.04, st.get("roll", 2))
    HEADS["boss"](st, warm, rim)
    pop()


def stand_misha(t, st, warm, rim, wave=0.0):
    """Рукава закатаны, одна рука зазывает, во второй стакан."""
    cl, sk = CLOTH["linen"], OLIVE
    b = sin(t * 1.9)
    ln, sh = Lens(2100, 250), shoulders("misha", 0.10, b)
    torso("misha", 0.10, 700, b, rim=rim, warm=warm)
    k = wave
    arm(-1, sh[-1], v(-282 + 30 * k, 190 - 22 * k, 150), ln, cl, "reach", (-0.52 + 0.7 * k, -0.80, 0.25), (0.42, -0.18, 0.88), v(-0.25, 1, -0.05), sk, rim="50" + rim, rolled=True, hand_size=1.08)
    x, y, z = 128, 342 - 3 * b, 250
    glass((x + 8, y + 24), 1.12)
    arm(1, sh[1], v(x + 66, y + 40, z), ln, cl, "glass", (-0.86, -0.42, 0.18), (-0.38, 0.2, -0.9), v(1, 0.9, -0.2), sk, rim="b0" + rim, rolled=True, watch=True, hand_size=1.08)
    tr(2, -2 * b, 1.02, st.get("roll", 5))
    HEADS["misha"](st, warm, rim)
    pop()


def glass(at, k):
    tr(at[0], at[1], k)
    P("70dfe9f4", (-38, -50), (38, -50), (33, 46), (28, 52, -28, 52, -33, 46))
    P(G(-8, 46, "ffcf73", "d9822b", "8a3f16"), (-35, -8), (35, -8), (31, 42), (0, 48, -31, 42))
    m.E("ffe3a0", 0, -8, 35, 6)
    P("b0ffffff", (-20, -22), (2, -28), (8, -6), (-14, 0))
    P("70ffffff", (4, -18), (24, -14), (20, 6), (2, 4))
    L("e0ffffff", 2.2, (-32, -44), (-28, 40))
    L("c0ffffff", 1.6, (-38, -50), (0, -56, 38, -50), (0, -44, -38, -50))
    pop()


# ——— бег на зрителя ———


def contact(ph):
    """Где подошва касается дороги: x, y, масштаб."""
    o = []
    for s, p in ((-1, ph), (1, ph + 0.5)):
        u = p % 1.0
        z = mix(200, -270, u / 0.36) if u < 0.36 else 0
        k = 1750 / (1750 - z)
        w = 1.0 if u < 0.36 else 0.0
        o.append((s * 40 * k, 250 + 925 * k, k, w))
    return o


def run_front(ph, st, *, reach=0.0, k=1.0, legs=True, warm="edac71", rim="74cadd", lift=0.0):
    """Вадим бежит за машиной. ph — фаза в оборотах, reach — рука тянется к зрителю открытой ладонью."""
    cl, tc, sk = CLOTH["navy"], CLOTH["trouser"], hand.SKIN
    a = ph * 2 * pi
    sw = sin(a)
    bob = -26 * abs(cos(a)) * k
    ln = Lens(1750, 250)
    tr(0, bob + 12)
    tr(0, 560, 1, 2.6 * sin(a - 0.3) * k)
    tr(0, -560)
    turn = 0.16 * sw * k
    sh = shoulders("vadim", turn)

    def foot(p):
        u = p % 1.0
        if u < 0.36:
            q = u / 0.36
            return v(0, 1118 - 30 * S(q, 0.65, 1), mix(200, -270, q)), v(0, 8 + 60 * S(q, 0.6, 1), 88 - 50 * S(q, 0.6, 1)), q < 0.8
        q = (u - 0.36) / 0.64
        z = mix(-270, 235, S(q, 0.05, 0.80)) - 35 * S(q, 0.82, 1)
        up = 30 + 395 * sin(pi * min(1, q**0.78)) ** 0.9
        fr = S(q, 0.50, 0.85)
        return v(0, 1118 - up * (1 - 0.18 * fr), z), v(0, mix(98, -14, fr), mix(20, 90, fr)), fr > 0.6

    if legs:
        hips = {s: v(s * 52 + 8 * sw, 520, -s * 20 * sw) for s in (-1, 1)}
        d = []
        for s in (-1, 1):
            A, toe, fr = foot(ph + (0.0 if s < 0 else 0.5))
            A = A + v(s * 40, -bob, 0)
            d.append((A[2], s, A, toe + v(s * 10, 0, 0), fr))
        for z, s, A, toe, fr in sorted(d):
            leg(s, hips[s], A, toe, ln, tc, fr, rim="70" + rim)
    # какая рука впереди, та рисуется поверх корпуса
    order = sorted((-1, 1), key=lambda s: s * sw)

    def one(s):
        f = 0.5 + 0.5 * s * sw
        Wf, Wb = v(s * 76, 196, 238), v(s * 262, 404, -90)
        W = Wb + (Wf - Wb) * f + v(s * 34 * sin(pi * f), 46 * sin(pi * f), 40 * sin(pi * f))
        fin = v(-s * 0.46 * f + s * 0.05, mix(0.55, -0.80, S(f, 0.1, 0.8)), mix(0.62, 0.42, f))
        pal = v(-s * 1.0, 0.0, 0.10)
        pose, pole = "fist", v(s * 0.75, 0.9, -0.75)
        if reach > 0 and s > 0:
            r = S(reach)
            W = W + (v(222, 74, 330) - W) * r + v(0, 9 * sin(a * 2) * r, 0)
            fin = fin + (v(0.16, -0.96, 0.22) - fin) * r
            pal = pal + (v(-0.12, 0.12, 1.0) - pal) * r
            pole = pole + (v(0.7, 1.0, -0.1) - pole) * r
            pose = "fist" if r < 0.25 else "loose" if r < 0.45 else "reach" if r < 0.7 else "open"
        arm(s, sh[s], W, ln, cl, pose, fin, pal, pole, sk, rim=("90" if s > 0 else "40") + rim, hand_size=1.10)

    back, front = order
    fb = 0.5 + 0.5 * back * sw
    if fb < 0.42 and not (reach > 0.1 and back > 0):
        one(back)
        rest = [front]
    else:
        rest = [back, front]
    fl = 14 * sin(a * 2 - 0.8) * k
    if legs:
        P(tc["dark"], (-112, 430), (112, 470), (104, 590), (0, 640, -104, 590))
        torso("vadim", turn, 520, 0, -30 * sin(a - 0.94), rim, warm, flap=(8 + fl, 8 - fl))
    else:
        torso("vadim", turn, 575, 0, -30 * sin(a - 0.94), rim, warm)
    if rest[0] == -1 or reach <= 0.1:
        one(rest[0])
        tail = rest[1:]
    else:
        tail = rest
    tr(9 * sw + 2, (14 if legs else 2) + lift - 5 * cos(2 * a - 0.8), 1.06 if legs else 1.0, 3.4 * sin(a - 0.65) + st.get("roll", 0))
    HEADS["vadim"](st)
    pop()
    for s in tail:
        one(s)
    pop()
    pop()
    pop()
