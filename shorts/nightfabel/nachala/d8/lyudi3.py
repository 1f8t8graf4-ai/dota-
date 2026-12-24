"""Люди v3 (24.12, ночь): переделка по разбору «это не нормальный продукт».

Рисунок тот же, что у Вадима из «Драйва 2» (zavtra/drive2), но:
- Макс моложе и чище: без морщин у глаз, на щеках и подбородке; одна мягкая тень под скулой;
  оранжевые края света мягче — не царапины;
- эмоции крупнее: улыбаются глаза (нижнее веко поднимается), ухмылка поднимает угол рта и щёку,
  злость сжимает губы, у каждой эмоции свой наклон головы;
- шеф — тот же, что Андрей принял в d7/lica.py, с новыми глазами и ртом.

Лист: python lyudi3.py лист out.jpg
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "zavtra", "drive2"))
sys.path.insert(0, os.path.join(HERE, "..", "d7"))
import heads as Hd  # noqa: E402
from heads import SK, TANNED, Build, Turn, nose, shadow_beard  # noqa: E402
from figure import G, L, P, R, X, glow, m, mix, paint, pop, tr  # noqa: E402
import lica  # noqa: E402

E = lambda *a: m.E(*a)


def opath(pts):
    """Открытая линия из точек и кривых (m.path всегда замыкает)."""
    import skia
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        {2: p.lineTo, 4: p.quadTo, 6: p.cubicTo}[len(q)](*q)
    return p


# ——— глаз и рот: копии heads.eye / heads.mouth с эмоциями крупнее ———


def eye3(T, s, st, spec):
    cx, cy = T.one(s * spec["ex"], spec.get("ey", 0))
    near = 1 - 0.32 * max(0, s * T.a / 0.6)
    side_x = s * near * spec.get("ez", 1.0) * 0.9
    tr(cx, cy, side_x, 0, spec.get("ez", 1.0))
    sq = st.get("squint", 0) + (st.get("sq_r", 0) if s > 0 else st.get("sq_l", 0))
    hp = st.get("happy", 0)
    h = 5.9 * (1 + 0.35 * st.get("wide", 0) - 0.40 * sq - 0.08 * hp) * (1 - st.get("blink", 0))
    up = 1.34 - 0.62 * (spec.get("lid", 0) + st.get("lid", 0))
    P(spec["socket"], (-21, -10), (-13, -20, 17, -24, 24, -6), (18, 3), (-17, 4))
    shape = [(-16, 2), (-9, -up * h, 8, -(up + 0.02) * h, 17, 0), (11, 0.88 * h, -6, 0.9 * h, -16, 2)]
    if h > 0.6:
        P(G(-9, 9, "aea1a2", "fff6e9", "ffe4cd"), *shape)
        m.c.save()
        m.c.clipPath(m.path(shape), True)
        tr(st.get("gx", 0) * 6.0 / near * s * s * (1 if side_x > 0 else -1), -0.7 + st.get("gy", 0) * 4)
        ps = 1 - 0.3 * st.get("shock", 0)
        E("162135", 0, 0, 7.2, 7.9)
        E(G(-6, 7, *spec["iris"]), 0, 0, 6.1, 6.9)
        E("101324", 0, 0, 3.9 * ps, 4.8 * ps)
        E("ffffff", -2.6 * (1 if side_x > 0 else -1), -3, 1.35, 1.35)
        pop()
        if hp > 0.05:  # улыбка глазами: нижнее веко поднимается дугой
            k = 5.2 * hp
            P(spec.get("cheek", spec["lidc"]), (-19, 0.9 * h + 2), (-9, 0.9 * h - k, 9, 0.88 * h - k, 19, 1), (19, 14), (-19, 14))
            L("70" + spec["crease"], 1.0, (-14, 0.9 * h + 1), (-6, 0.9 * h - k + 1, 7, 0.88 * h - k + 1, 15, 1))
        m.c.restore()
    P("271e30", (-17, 2), (-8, -(up + 0.32) * h - 2, 10, -(up + 0.12) * h - 2.4, 20, -2), (14, 1), (8, -(up - 0.24) * h, -7, -(up - 0.10) * h, -17, 2))
    if spec.get("lid", 0) + st.get("lid", 0) > 0.3:
        P(spec["lidc"], (-17, 0), (-10, -13, 8, -15, 21, -3), (10, -(up + 0.14) * h - 2.5, -8, -(up + 0.3) * h - 2, -17, 0))
        L("8a" + spec["crease"], 1.2, (-15, -3), (-8, -13, 8, -15, 20, -5))
    if spec.get("young"):
        L("48" + spec["crease"], 0.9, (-7, 9), (2, 12, 11, 8))
    else:
        L(spec["crease"], 1, (-10, 9), (3, 14, 15, 7))
        for j in range(spec.get("bags", 0)):
            L("a0" + spec["crease"], 1.3, (-13, 12 + j * 4), (2, 19 + j * 4, 17, 10 + j * 4))
        L(spec["crease"], 0.9, (17, 4), (22, 6))
    if hp > 0.3:  # щека поднялась: складка под глазом
        L("80" + spec["crease"], 1.2, (-14, 0.9 * h + 7 - 2 * hp), (-2, 0.9 * h + 12, 12, 0.9 * h + 9 - 3 * hp))
    # бровь
    w = spec["browW"]
    cock = st.get("cock", 0) if s > 0 else st.get("cock_l", 0)
    b = -14 - 6.5 * st.get("up", 0) - 6.5 * cock + 2.8 * st.get("angry", 0)
    inn = b - 6 * st.get("sad", 0) + 6.5 * st.get("angry", 0)
    out_ = b + 4 * st.get("sad", 0) - 5 * st.get("angry", 0) - spec.get("browUp", 0)
    ix = -22 - 3 * st.get("angry", 0)
    P(spec["brow"], (ix, inn), (ix + 3, inn - 7 * w), (5, b - 5.5 * w - 4), (15, b - 3 * w - 3), (24, out_ + 5), (9, b - 1.5), (-15, mix(inn, b, 0.4) + 1.5))
    L("90" + spec["browL"], 1.2, (ix + 3, inn - 6 * w), (4, b - 5.4 * w - 4, 14, b - 3 * w - 3))
    pop()


def mouth3(T, y, st, spec):
    o, sm, sk = st.get("open", 0), st.get("smile", 0), st.get("smirk", 0)
    pr = st.get("press", 0)
    x, yy = T.one(0, y)
    w = spec.get("mw", 1.0) * (1 + 0.2 * max(0, sm) + 0.06 * min(0, sm) + 0.1 * st.get("spread", 0) - 0.12 * o - 0.08 * pr)
    tr(x, yy, w * (1 - 0.16 * abs(T.a) / 0.6), st.get("tilt", 0) - 1.2 * sk, 1)
    h = o * 20
    lh = spec.get("lipH", 1) * (1 - 0.55 * pr)
    cl, cr = 4 - 6 * sm, 4 - 6 * sm - 12 * sk
    P(spec["lip"], (-24, cl), (-13, -3 - h * 0.26, -5, -4 - h * 0.26, 0, -3 - h * 0.26), (7, -5 - h * 0.26, 17, -2 - 2 * sk, 23, cr), (12, h * 0.8 + 5.5 * lh, -11, h * 0.9 + 6 * lh, -24, cl))
    if h > 1.2:
        P("401c26", (-22, cl), (-16, -1 - h * 0.28, -6, -2 - h * 0.27, 0, -1 - h * 0.28), (9, -3 - h * 0.24, 20, 1 - 4 * sk, 22, cr), (13, h * 0.74, -9, h * 0.77, -22, cl))
        tt = st.get("teeth", 0)
        P("f1e2cc", (-17, 1 - h * 0.17), (-7, -2 - h * 0.22, 7, -2 - h * 0.22, 17, 1 - h * 0.17), (10, 1 + 3.5 * tt, -11, 1 + 3.5 * tt, -17, 1 - h * 0.17))
    else:
        L("401c26", 2.3, (-23, cl), (-9, 1.5 + 2.6 * sm + 0.6 * sk, 12, 1.2 + 2.6 * sm + 1.8 * sk, 23, cr))
    young = spec.get("young")
    L(spec["lipL"], 1.3, (-9, h * 0.62 + 4 * lh), (-4, h * 0.73 + 5 * lh, 5, h * 0.67 + 4 * lh))
    L(("60" if young else "a0") + spec["crease"], 1.4, (-10, h * 0.72 + 10), (2, h * 0.75 + 13, 9, h * 0.72 + 10))
    for q, cy in ((-1, cl), (1, cr)):
        a = "c0" if (sm > 0.3 or (q > 0 and sk > 0.3)) else ("50" if young else "b0")
        L(a + spec["crease"], 1.5, (q * 24, cy - 2), (q * 28, cy, q * 27, cy + 4))
    pop()


def feat3(B, st, spec, pal, my=53, nw=1.0):
    for s in (-1, 1):
        tr(B.T.a * 9, 0)
        eye3(B.T, s, st, spec)
        pop()
    nose(B, pal, nw)
    tr(B.T.a * 9, 0)
    mouth3(B.T, my + B.j * 0.2, st, spec)
    pop()
    sm, sk = st.get("smile", 0), st.get("smirk", 0)
    for s in (-1, 1):  # щёки поднимаются при улыбке, у ухмылки — одна
        k = max(sm, sk if s > 0 else 0)
        if k > 0.25:
            L(("a0" if not spec.get("young") else "46") + pal["line"], 1.3, *B.f((s * 24, 38 - 4 * k), (s * 32, 44, s * 32, 54 - 2 * k)))


def air3(B, warm="ffbf78", rim="f37259", k=1.0, top=None):
    """Свет сцены как у Вадима, края света мягче: полосой, не царапиной."""
    j = B.j
    m.c.save()
    m.c.clipPath(m.path(top or lica.asym(B)), True)
    R(X(-73, 72, "4fffde83", "00ff9a54", "17215d90", "5a233868", "92352042"), -90, -135, 90, 112)
    R(G(38, 110, "00222255", "59333047"), -90, 38, 90, 120)
    glow(-61, -19, 93, warm, int(60 * k))
    glow(71, 28, 69, rim, int(100 * k))
    m.c.restore()
    m.c.drawPath(opath(B.c((-68, 10), (-59, 58), (-42, 77 + j))), paint("90" + warm, 1.2, 2.2))
    m.c.drawPath(opath(B.c((67, 8), (64, 41, 54, 65 + j))), paint("a0" + rim, 1.4, 2.6))


def skin3(B, pal, ears=1.0, young=False):
    """Кожа как lica.skin2; у молодого — без носогубок и «треугольников» на щеках, одна мягкая тень под скулой."""
    j, a = B.j, B.T.a
    for sd in (-1, 1):
        if sd * a > -0.12 and 1 - max(0, sd * a) * 2.2 > 0.1:
            Hd.one_ear(sd * 70 * B.w(10) + a * 9, 13, sd * (1 - max(0, sd * a) * 1.8), pal, ears)
    P([-61, -25, 64, 28, [pal["hi"], pal["base"], pal["mid"]]], *B.c(*lica.csym(j)))
    o = -a * 34
    m.c.save()
    m.c.clipPath(m.path(B.c(*lica.csym(j))), True)
    P(("ff" if abs(a) < 0.05 else "b8") + pal["shade"], *B.c((43 + o, -66), (90, -70), (90, 15), (90, 56, 84, 90 + j), (40, 134 + j, -40, 134 + j, -84, 90 + j),
                                                            (-66, 66 + j), (-34, 86 + j, 26, 88 + j, 44 + o * 0.6, 64 + j * 0.5), (50 + o * 0.7, 52, 41 + o, 37), (51 + o, 19), (53 + o, -29)))
    P(pal["glow"], *B.c((-67, -38), (-34, -66), (16, -73), (-38, -31, -65, -18)))
    if young:  # одна мягкая тень под скулой на светлой стороне
        m.c.drawPath(m.path(B.f((-60, 18), (-52, 26, -44, 40, -34, 50), (-40, 54), (-52, 46, -60, 34, -62, 22))), paint("40" + pal["shade"], 6))
    m.c.restore()
    for sd in (-1, 1):
        if sd * a <= -0.12:
            x = B.T.one(sd * 68 * B.w(10), 0)[0] + a * 9
            q = dict(pal, ear=pal["mid"])
            m.c.drawPath(m.path([(x - sd * 4, -8), (x + sd * 9, -14, x + sd * 14, 2), (x + sd * 12, 22, x + sd * 2, 32), (x - sd * 8, 20, x - sd * 4, -8)]), paint("50" + pal["shade"], 5))
            Hd.one_ear(x + sd * 1, 13, sd * 0.96, q, ears)
            L("90" + pal["base"], 5, (x - sd * 6, 2), (x - sd * 4, 20))
            break
    if not young:
        for sd in (-1, 1):
            P("33" + pal["line"], *B.f((sd * 63, 11), (sd * 54, 31), (sd * 33, 33), (sd * 51, 25)))
            L("62" + pal["line"], 1.1, *B.f((sd * 15, 31), (sd * 21, 34, sd * 26, 43)))
        L(pal["line"], 1.2, *B.f((-9, 76 + j + B.chin * 0.5), (1, 79 + j + B.chin * 0.5, 10, 75 + j + B.chin * 0.5)))
    else:
        L("70" + pal["line"], 1.1, *B.f((-7, 76 + j + B.chin * 0.5), (1, 78 + j + B.chin * 0.5, 8, 75 + j + B.chin * 0.5)))


# ——— Макс, 29 лет: черты Козловского, без морщин ———

MAXPAL3 = dict(TANNED, hi="ffd6ad", base="efbb96", mid="d69a7c", shade="ab6a58", glow="ffdfb3", line="8c5058", ear="b67262", nose="bd7d66", hi2="ffe0b4")
MAXSPEC = dict(SK, young=True, ex=29, ez=1.04, lid=0.2, iris=("1a2a38", "6d93a8", "c9dfe6"), brow="2a1c1e", browL="6a4a40", browW=1.22, browUp=-1.0,
               lip="a8604f", lipL="e0a07c", lipH=0.78, mw=0.96, lidc="e7b190", crease="a85e54", cheek="efbb96")


def head_max3(st, warm="ffbf78", rim="f37259", rk=1.0):
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=0.96, cheek=0.98, jaw=0.97, chin=6, open_=8 * st.get("open", 0))
    a = B.T.a
    P(G(-105, 25, "33241f", "1a1214"), *B.c((-64 - a * 24, 16), (-84 - a * 20, -30, -78, -88, -32, -100), (8, -112, 58, -106, 72, -60), (84 - a * 20, -20, 66 - a * 22, 16), (40, 0), (-40, 0)))
    skin3(B, MAXPAL3, 1.0, young=True)
    shadow_beard(B, "3a2a2c", "1c", "10")
    feat3(B, st, MAXSPEC, MAXPAL3, my=55, nw=0.96)
    L("50" + MAXPAL3["line"], 1.2, *B.f((-3, 86 + B.j + B.chin * 0.5), (0, 90 + B.j + B.chin * 0.5, 3, 86 + B.j + B.chin * 0.5)))  # ямка
    H = lambda *p: B.f(*p, h=2)
    P(G(-128, -10, "604236", "3c2925", "1e1416"), *H((-68, 0), (-79, -38, -79, -82, -50, -100), (-28, -122, 12, -130, 42, -122), (66, -112, 80, -82, 71, -36), (68, 0), (62, -24), (62, -50, 54, -64), (38, -76, 20, -72, 2, -74), (-22, -76, -42, -66, -55, -52), (-62, -34, -63, -14)))
    P("2a1c1c", *H((-52, -72), (-32, -98, 0, -114, 30, -116), (52, -112, 64, -94, 62, -74), (42, -92, 12, -96, -14, -90), (-34, -86, -52, -72)))
    L("9c7462", 2.4, *H((-60, -70), (-42, -110, 0, -128, 40, -122)))
    for i in range(5):
        L("74594a", 1.3, *H((-46 + i * 12, -78 - i * 2), (-30 + i * 12, -106 - i * 3, 0 + i * 10, -118 - i * 2, 26 + i * 8, -116 + i)))
    air3(B, warm, rim, rk)
    return B


# ——— шеф: голова из lica.py, глаза и рот новые ———

SHEFSPEC = dict(SK, ex=30, ez=0.98, lid=0.45, iris=("1e2a34", "52687a", "a5b6bd"), brow="4a4040", browL="9a8e8c", browW=1.05, browUp=4.5,
                lip="a65c52", lipH=0.8, lidc="d79c80", cheek="eeb592")


def head_shef3(st, warm="ffbf78", rim="f37259", rk=1.0, specs=True):
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=1.06, cheek=1.07, jaw=1.08, chin=5, open_=8 * st.get("open", 0))
    a = B.T.a
    pal = lica.SHEF_PAL
    P(G(-105, 30, "5c5452", "2c2628"), *B.c((-68 - a * 24, 24), (-86 - a * 20, -24, -82, -84, -38, -98), (6, -112, 60, -106, 75, -62), (86 - a * 20, -18, 68 - a * 22, 24), (40, 0), (-40, 0)))
    skin3(B, pal, 1.06)
    ln = pal["line"]
    L("40" + ln, 1.1, *B.f((-26, -44), (-8, -48, 8, -48), (26, -44)))
    for s in (-1, 1):
        L("80" + ln, 1.3, *B.f((s * 17, 31), (s * 30, 42, s * 32, 58)))
        L("50" + ln, 1.0, *B.f((s * 44, 68 + B.j), (s * 44, 79 + B.j, s * 34, 88 + B.j)))
        if st.get("angry", 0) > 0.3:  # складки между бровей
            L("90" + ln, 1.3, *B.f((s * 5, -12), (s * 7, -20, s * 5, -27)))
    feat3(B, st, SHEFSPEC, pal, my=57, nw=1.15)
    H = lambda *p: B.f(*p, h=2)
    P(G(-112, 0, "7a706a", "463c38", "241e20"), *H((-70, 8), (-82, -36, -80, -84, -42, -99), (-8, -116, 40, -112, 58, -92), (78, -78, 79, -40, 69, 8), (62, -16), (63, -48, 56, -66), (48, -84, 36, -84, 24, -80), (8, -76, -10, -76, -26, -80), (-40, -84, -52, -82, -56, -64), (-62, -44, -63, -16)))
    P("3a3234", *H((-62, -16), (-60, -50, -50, -66, -40, -78), (-20, -88, 20, -90, 46, -80), (30, -94, 0, -96, -26, -92), (-54, -86, -66, -56, -62, -16)))
    L("c8c2c0", 2.4, *H((-74, -36), (-72, -94, -26, -108, 14, -104)))
    for i in range(4):
        L("a8a09e", 1.4, *H((-64 + i * 6, -50 - i * 8), (-50 + i * 5, -88 - i * 4, -10 + i * 6, -90 - i * 5, 34 + i * 4, -94 + i * 3)))
    for s in (-1, 1):
        L("d0cac8", 2.2, *H((s * 66, -6), (s * 70, -30, s * 66, -50)))
    air3(B, warm, rim, rk)
    if specs:
        lica.glasses(B)
    return B


# ——— эмоции: у каждой свои рот, веки, брови и наклон головы ———
EMO3 = dict(
    спокоен=dict(),
    ухмылка=dict(smirk=1.0, cock=0.9, sq_r=0.35, gx=0.3, roll=-5),
    злится=dict(angry=1.0, squint=0.5, press=1.0, smile=-0.5, nod=0.07),
    шок=dict(up=1.3, wide=1.0, shock=1.0, open=0.85, nod=-0.06),
    грусть=dict(sad=1.3, lid=0.25, gy=0.8, smile=-0.7, nod=0.12, roll=4),
    смеётся=dict(smile=1.0, open=0.6, teeth=1.0, happy=1.0, up=0.25, nod=-0.05, roll=-4),
)


def head(who, st, warm="ffbf78", rim="f37259"):
    """Голова с наклоном эмоции."""
    tr(0, 0, 1, st.get("roll", 0))
    (head_max3 if who == "max" else head_shef3)(st, warm, rim)
    pop()


# ——— профиль заново: лицо вправо, свет спереди, контровой сзади ———
# Голова в тех же единицах, что анфас: глаз y=0, низ носа ≈ 37, рот ≈ 56, подбородок ≈ 102.

PROF = dict(
    max=dict(pal=MAXPAL3, fat=0, suit=("3a5f9e", "26447a", "142a52", "0c1a36"), tie="2f6690", hair=("6a4a3e", "3f2a26", "1e1416"), hl="a07a62", strand="7a5a4c",
             brow="2a1c1e", iris="5a86a0", lid="e7b190", neckd="8a4c44"),
    shef=dict(pal=lica.SHEF_PAL, fat=1, suit=("4a4258", "2f2a3c", "1d1826", "100c16"), tie="8e2235", hair=("bdb5b1", "7e7674", "403839"), hl="eee9e6", strand="c4bcb8",
              brow="4a4040", iris="52687a", lid="d79c80", neckd="8c4f48"),
)


def _lg(x0, y0, x1, y1, *cols):
    return [x0, y0, x1, y1, list(cols)]


def profile3(who, st, warm="ffbf78", rim="f37259"):
    S = PROF[who]
    pal, fat = S["pal"], S["fat"]
    j = 9 * st.get("open", 0)
    sm, sk = st.get("smile", 0), st.get("smirk", 0)
    c = m.c
    # ——— шея ———
    fw = 8 if fat else 0
    nk = [(-98, 0), (-84, 60, -66 - fw, 110, -68 - fw, 152), (24 + fw, 162), (28 + fw, 140, 32 + fw, 122, 36, 104 + j * 0.6), (30, 40), (-20, 0)]
    P(_lg(36, 60, -80, 60, pal["mid"], pal["shade"], S["neckd"]), *nk)
    c.save()
    c.clipPath(m.path(nk), True)
    c.drawPath(m.path([(-80, 60), (0, 92 + j * 0.6), (50, 108 + j * 0.6), (50, 126 + j * 0.6), (0, 118), (-80, 100)]), paint("90" + pal["shade"], 8))  # тень от челюсти
    if not fat:
        c.drawPath(opath([(33, 118), (36, 124, 35, 130, 31, 136)]), paint("70" + pal["line"], 0.6, 1.4))  # кадык
    c.restore()
    # ——— пиджак, рукав, воротник ———
    s0, s1, s2, s3 = S["suit"]
    jacket = [(-78, 126), (-104, 130, -132, 150, -140, 196), (-146, 250, -144, 310, -142, 372), (96, 372), (96, 310, 92, 246, 76, 204), (62, 172, 46, 158, 30, 150), (8, 146, -40, 140, -78, 126)]
    P(_lg(96, 200, -140, 200, s0, s1, s2, s3), *jacket)
    c.save()
    c.clipPath(m.path(jacket), True)
    c.drawPath(m.path([(-150, 120), (-96, 140, -100, 260, -110, 380), (-160, 380)]), paint("90" + s3, 14))  # спина в тени
    c.drawPath(opath([(30, 150), (52, 190, 64, 240, 70, 372)]), paint("c0" + s3, 0, 3))  # край лацкана
    c.drawPath(opath([(36, 152), (58, 196, 70, 248, 76, 372)]), paint("70ffffff", 0.8, 1.4))
    c.restore()
    # рукав ближней руки: от плеча вниз, чуть вперёд
    sleeve = [(-88, 176), (-74, 152, -26, 148, -2, 174), (10, 214, 14, 300, 16, 372), (-74, 372), (-80, 300, -92, 226, -88, 176)]
    P(_lg(16, 250, -88, 250, s0, s1, s2, s3), *sleeve)
    c.save()
    c.clipPath(m.path(sleeve), True)
    c.drawPath(m.path([(-100, 160), (-56, 180, -60, 300, -66, 380), (-110, 380)]), paint("a0" + s3, 10))
    c.drawPath(opath([(-12, 240), (-30, 262, -40, 290, -44, 330)]), paint("60" + s3, 2, 3))  # складка к локтю
    c.drawPath(opath([(4, 200), (10, 250, 12, 310, 12, 372)]), paint("70ffffff", 1.2, 1.6))  # свет по переду рукава
    c.restore()
    c.save()
    c.clipPath(m.path(jacket), True)
    c.drawPath(opath([(-139, 196), (-145, 250, -143, 310, -141, 372)]), paint("b0" + rim, 3, 7))  # контровой по спине — внутри силуэта
    c.drawPath(opath([(-76, 128), (-104, 132, -130, 150, -138, 192)]), paint("90" + warm, 2, 4))  # свет на плече по верху пиджака
    c.restore()
    # воротник пиджака за шеей и спереди
    P(s2, (-84, 120), (-50, 136, -10, 146, 30, 150), (34, 160), (-10, 156, -56, 148, -92, 134))
    c.drawPath(opath([(-84, 120), (-50, 136, -10, 146, 30, 150)]), paint("80" + s0, 0.6, 1.6))
    # воротник рубашки: сзади выше, спереди ниже, обнимает шею
    P("e8ecef", (-72, 112), (-30, 128, 4, 136, 28, 138), (32, 150), (8, 150, -40, 142, -78, 128))
    P("b9c2cc", (-72, 112), (-40, 124, -14, 130, 6, 134), (4, 142), (-30, 138, -60, 128, -76, 124))
    P(S["tie"], (24, 150), (34, 150), (38, 190), (30, 200))
    # ——— голова ———
    jw = 6 if fat else 0
    skull = [(-10, -122), (28, -122, 48, -108, 55, -86), (61, -64, 64, -40, 68 + fat, -22), (72 + fat, -16, 69, -9, 64, -5),
             (68, 6, 78, 18, 85 + fat * 2, 27), (89 + fat * 2, 32, 86 + fat * 2, 38, 80, 38), (75, 38, 72, 38, 68, 40),
             (69, 44, 71, 47, 72, 51), (71, 54 + 2 * sm, 66, 55, 63 - 2 * sm, 56 - 2 * sm),
             (68, 58 + j, 70, 61 + j, 68, 65 + j), (66, 69 + j, 62, 70 + j, 62, 73 + j), (64, 80 + j, 70 + fat, 86 + j, 69 + fat, 93 + j),
             (68 + fat, 100 + j, 62, 104 + j + jw, 50, 106 + j + jw), (34 + fat * 4, 108 + j + jw * 2, 12, 104 + j + jw, -6, 94 + jw),
             (-16, 86, -22, 72, -24, 56), (-28, 40, -40, 32, -58, 32), (-90, 30, -116, 8, -120, -30), (-122, -80, -80, -122, -10, -122)]
    P(_lg(84, -40, -60, -10, pal["hi"], pal["base"], pal["mid"], pal["shade"]), *skull)
    c.save()
    c.clipPath(m.path(skull), True)
    c.drawPath(m.path([(-10, -10), (14, 10, 24, 40, 20, 80), (0, 100), (-40, 100), (-40, -10)]), paint("50" + pal["shade"], 10))  # щека уходит в тень к уху
    c.drawPath(m.path([(26, 18), (36, 30, 34, 52, 26, 64), (14, 60, 14, 34, 26, 18)]), paint("38" + pal["shade"], 6))  # мягкая тень под скулой
    glow(70, -30, 60, warm, 55)
    if fat:  # тяжёлая шея-подбородок одной мягкой формой, без пузыря
        c.drawPath(m.path([(-4, 92 + j), (20, 104 + j, 44, 106 + j, 56, 102 + j), (50, 116 + j, 20, 118 + j, -4, 104 + j)]), paint("50" + pal["shade"], 5))
    c.restore()
    c.drawPath(opath([(55, -86), (61, -62, 64, -40, 68 + fat, -22)]), paint("c0" + pal["hi2"], 1, 2.4))  # свет на лбу
    c.drawPath(opath([(66, 96 + j), (60, 104 + j, 40, 108 + j, 10, 100 + j)]), paint("60" + pal["hi2"], 1, 1.6))  # край челюсти
    c.drawPath(opath([(68, 6), (76, 16, 82, 22, 85 + fat * 2, 27)]), paint("b0" + pal["hi2"], 0.8, 2.2))  # спинка носа
    L(pal["line"], 1.4, (73, 33), (76, 36, 79, 35))  # ноздря
    c.drawPath(opath([(76, 33), (73, 28, 70, 28, 68, 31)]), paint("70" + pal["line"], 0.6, 1.4))
    # рот
    mc = (63 - 2 * sm - 2 * sk, 56 - 3 * sm - 4 * sk)
    if j > 2:
        P("401c26", (71, 53), (72, 54 + j * 0.5, 70, 58 + j, 67, 60 + j), (65, 58 + j * 0.5, 64, 56, *mc))
        if st.get("teeth", 0):
            P("f1e2cc", (70, 53), (71, 55, 69, 57, 66, 57), (65, 55, 66, 54, 70, 53))
    L("401c26", 2.0, (71, 54), (68, 55, 66, 55.5 - sm, *mc))
    if sm > 0.3 or sk > 0.3:  # щека поднялась
        c.drawPath(opath([(52, 40 - 4 * max(sm, sk)), (58, 46, 58, 54, 56, 60)]), paint("80" + pal["line"], 0.6, 1.3))
    c.drawPath(opath([(66, 72 + j), (63, 74 + j, 62, 76 + j)]), paint("60" + pal["line"], 0.5, 1.2))
    # ухо
    ear = [(-22, -12), (-34, -22, -52, -14, -54, 6), (-56, 26, -46, 42, -34, 43), (-26, 44, -21, 36, -21, 26), (-20, 14, -20, 0, -22, -12)]
    P(pal["ear"], *ear)
    c.drawPath(opath([(-28, -10), (-44, -12, -48, 14, -38, 34)]), paint("a0" + pal["line"], 0.6, 1.8))
    c.drawPath(m.path([(-30, 4), (-38, 6, -38, 22, -30, 26), (-27, 16)]), paint("60" + pal["shade"], 2))
    # глаз
    hp = st.get("happy", 0)
    h = 6.4 * (1 + 0.45 * st.get("wide", 0) - 0.4 * st.get("squint", 0) - 0.1 * hp) * (1 - st.get("blink", 0))
    eye = [(41, -2), (46, -2 - h, 54, -2 - h * 0.9, 59, -1), (56, 2 + h * 0.45, 48, 3 + h * 0.5, 41, -2)]
    if h > 0.8:
        P("f6ead8", *eye)
        c.save()
        c.clipPath(m.path(eye), True)
        gx = st.get("gx", 0)
        m.E("1c2834", 55 + 1.5 * gx, -0.5 + 3 * st.get("gy", 0), 3.8, 5.4)
        m.E(S["iris"], 55.6 + 1.5 * gx, -0.5 + 3 * st.get("gy", 0), 2.6, 4.2)
        m.E("ffffff", 56.5, -3, 1.0, 1.0)
        if hp > 0.05:
            P(pal["base"], (40, 6), (46, 3 - 4 * hp, 54, 2 - 4 * hp, 60, -1), (60, 8), (40, 8))
        c.restore()
    L("271e30", 2.2, (40, -2), (46, -3 - h * 1.08, 54, -3 - h, 60, -1))
    if st.get("lid", 0) > 0.1 or fat:
        P(S["lid"], (40, -2), (46, -4 - h * 1.25, 56, -4 - h * 1.15, 61, -2), (54, -3 - h * 0.95, 46, -3 - h, 40, -2))
    c.drawPath(opath([(44, 6 + h * 0.2), (50, 8 + h * 0.2, 56, 5)]), paint("50" + pal["line"], 0.5, 1.0))
    # бровь
    up, an, sd = st.get("up", 0), st.get("angry", 0), st.get("sad", 0)
    bb = -17 - 6 * up + 3 * an
    fr = bb + 5 * an - 4 * sd  # передний конец
    bk = bb - 2 * an + 3 * sd
    P(S["brow"], (36, bk + 1), (44, bk - 6, 56, fr - 7, 67, fr - 2), (60, fr + 2, 48, bk + 2, 36, bk + 1))
    # ——— волосы ———
    h0, h1, h2 = S["hair"]
    if who == "max":
        hair = [(58, -86), (64, -102, 66, -118, 58, -132), (44, -150, 6, -152, -34, -142), (-80, -130, -116, -98, -126, -54), (-130, -20, -118, 8, -100, 22),
                (-88, 28, -74, 24, -64, 14), (-56, 2, -48, -18, -34, -24), (-24, -26, -16, -18, -14, -4), (-12, 6, -8, 12, -4, 14), (0, 4, 2, -20, 10, -40), (20, -60, 40, -74, 58, -86)]
        strands = [((54, -96), (40, -132, 0, -144, -40, -136)), ((48, -88), (30, -122, -10, -134, -50, -126)), ((40, -80), (20, -110, -24, -122, -66, -110))]
    else:
        hair = [(36, -108), (28, -124, 4, -130, -24, -128), (-70, -124, -108, -96, -122, -50), (-126, -16, -114, 10, -96, 20), (-84, 26, -70, 22, -60, 12),
                (-52, 0, -44, -18, -30, -24), (-22, -26, -16, -18, -14, -8), (-12, -2, -8, 0, -6, 0), (-4, -14, 0, -34, 8, -56), (16, -80, 26, -98, 36, -108)]
        strands = [((36, -104), (14, -128, -30, -132, -70, -120)), ((30, -96), (6, -118, -40, -124, -84, -106)), ((22, -84), (-4, -106, -50, -112, -96, -88))]
    P(_lg(60, -150, -120, 0, h0, h1, h2), *hair)
    c.save()
    c.clipPath(m.path(hair), True)
    c.drawPath(m.path([(-140, -160), (-60, -150, -70, -40, -90, 40), (-140, 40)]), paint("90" + h2, 12))
    for a0, cc in strands:
        c.drawPath(opath([a0, cc]), paint("c0" + S["strand"], 0.4, 1.4))
    c.restore()
    if who == "shef":  # редеющий край: пряди уходят назад, кожа просвечивает
        for i in range(6):
            x0, y0 = 34 - i * 5, -106 + i * 9
            c.drawPath(opath([(x0, y0), (x0 - 24, y0 - 14 + i, x0 - 52, y0 - 10 + i, x0 - 80, y0 + 4)]), paint("b0" + S["hl"], 0.3, 1.2))
        c.drawPath(m.path([(36, -108), (22, -116, 4, -112, -8, -96), (-4, -70, 4, -50, 8, -56), (16, -80, 26, -98, 36, -108)]), paint("60" + pal["base"], 4))
    c.drawPath(opath(hair[:3]), paint("d0" + S["hl"], 1.0, 2.6))  # блик сверху
    c.drawPath(opath([(-126, -54), (-130, -20, -118, 8, -100, 22)]), paint("90" + rim, 1.4, 2.4))
    # очки шефа: стекло сбоку, дужка к уху
    if who == "shef":
        P("2266aacc", (59, -12), (66, -11), (67, 11), (60, 12))
        L("16121a", 3.0, (59, -12), (66, -11), (67, 11), (60, 12), (59, -12))
        L("16121a", 2.6, (58, -8), (30, -10, 0, -12, -24, -12))
        P("e2b25a", (55, -11), (60, -11), (60, -6), (55, -6))
    return skull


# ——— бюсты за столом: тела из zavtra/drive2/body.py, головы v3, видна шея ———
import body  # noqa: E402
from figure import CLOTH, Lens, arm, v  # noqa: E402
from math import sin  # noqa: E402


def neck3(x0, x1, w, pal):
    """Шея вместо прямоугольника «Драйва»: столбик от челюсти в воротник, тень от головы сверху.
    Подставляется в body.torso() на место body.neck — рисуется под воротником и рубашкой."""
    def draw(spec, dx=0):
        col = [(x0 - w, -20), (x0 + w, -20), (x1 + w + 6, 150), (x1 - w - 6, 150)]
        P(G(20, 120, pal["mid"], pal["shade"]), *col)
        m.c.save()
        m.c.clipPath(m.path(col), True)
        m.c.drawPath(m.path([(x0 - w - 10, -30), (x0 + w + 10, -30), (x0 + w + 10, 52), (x0, 66), (x0 - w - 10, 52)]), paint("b0" + pal["shade"], 9))
        m.c.drawPath(m.path([(x1 + w * 0.35, 40), (x1 + w + 8, 40), (x1 + w + 8, 150), (x1 + w * 0.5, 150)]), paint("70" + pal["shade"], 6))
        m.c.restore()
    return draw


class _swap:
    """На время позы: своя шея в body.torso(), а прямоугольники шеи «Драйва» прозрачные."""
    def __init__(self, who, f):
        self.who, self.f = who, f

    def __enter__(self):
        self.n, self.s = body.neck, body.WEAR[self.who]["neck"]
        body.neck = self.f
        body.WEAR[self.who]["neck"] = (self.s[0], "00000000", "00000000")

    def __exit__(self, *a):
        body.neck, body.WEAR[self.who]["neck"] = self.n, self.s


def sit_max3(t, st, warm, rim, only_hands=False):
    """Макс откинулся: локоть на столе, кулак у подбородка. Голова выше — видна шея."""
    cl, sk = CLOTH["blue"], body.TAN
    b = sin(t * 1.7)
    ln, sh = Lens(2100, 250), body.shoulders("max", 0.12, b)
    if not only_hands:
        with _swap("max", neck3(14, 22, 35, MAXPAL3)):
            body.torso("max", 0.12, 560, b, rim=rim, warm=warm, square=False)
    arm(1, sh[1], v(96, 486, 210), ln, cl, "table", (-0.95, 0.10, 0.28), (0, 1, 0.12), v(0.8, 0.7, -0.2), sk, rim="b0" + rim, wide=0.98)
    if only_hands:
        return
    tr(12, -22 - 2 * b, 1.0, st.get("roll", -3))
    head_max3(st, warm, rim)
    pop()
    arm(-1, sh[-1], v(-78, 168 - 2 * b, 170), ln, cl, "loose", (0.25, -0.95, 0.12), (0.95, 0.1, 0.35), v(-0.55, 1, 0.35), sk, rim="60" + rim, wide=0.98)


def sit_boss3(t, st, warm, rim, only_hands=False):
    """Шеф сидит прямо, предплечья на столе, кисти сцеплены. Плечи ниже, руки короче, чем у «Драйва»."""
    cl, sk = CLOTH["coal"], body.RUDDY
    b = sin(t * 1.3)
    ln, sh = Lens(2100, 250), body.shoulders("boss", -0.12, b)
    if not only_hands:
        with _swap("boss", neck3(-6, -18, 46, lica.SHEF_PAL)):
            body.torso("boss", -0.12, 560, b, rim=rim, warm=warm, square=False)
    arm(1, sh[1], v(40, 392, 300), ln, cl, "loose", (-0.86, -0.12, 0.45), (-0.1, 0.55, -0.9), v(1.0, 0.25, 0.4), sk, rim="b0" + rim, wide=1.12, hand_size=1.1)
    arm(-1, sh[-1], v(-48, 384, 312), ln, cl, "table", (0.90, 0.08, 0.36), (0.15, 0.9, -0.42), v(-1.0, 0.25, 0.4), sk, rim="50" + rim, wide=1.12, hand_size=1.1, watch=False)
    if only_hands:
        return
    tr(-4, -6 - 2 * b, 1.04, st.get("roll", 2))
    head_shef3(st, warm, rim)
    pop()


def _sheet(argv):
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    import lyudi2d as L2

    F = ImageFont.truetype(os.path.join(HERE, "fonts", "Manrope-SemiBold.ttf"), 28)
    T = ImageFont.truetype(os.path.join(HERE, "fonts", "Montserrat-ExtraBold.ttf"), 34)
    labels, titles = [], []
    if argv[1] == "лист":
        W, H = 2600, 1900
        m.begin(W, H)
        m.R(m.G(0, H, "3a4c63", "1a2433"), 0, 0, W, H)
        for r, who in enumerate(("max", "shef")):
            y0 = 90 + r * 930
            m.c.save()
            m.c.clipRect(m.skia.Rect.MakeXYWH(20, y0 - 40, 760, 860))
            tr(400, y0 + 190, 0.95)
            (sit_max3 if who == "max" else sit_boss3)(0, dict(EMO3["ухмылка"] if who == "max" else EMO3["злится"], yaw=0.15 if who == "max" else -0.1), "f3c08a", "ff8a4a")
            pop()
            m.c.restore()
            labels.append((400, y0 - 30, ("Макс, 29" if who == "max" else "Шеф") + " · по пояс"))
            for i, (name, e) in enumerate(EMO3.items()):
                x = 930 + (i % 3) * 330
                y = y0 + 170 + (i // 3) * 390
                tr(x, y, 1.05)
                head(who, dict(e, yaw=e.get("yaw", 0.14 if i % 2 else -0.1)))
                pop()
                labels.append((x, y + 165, name))
            tr(2240, y0 + 300, 1.45)
            profile3(who, dict())
            pop()
            labels.append((2240, y0 - 30, "профиль"))
    else:  # было / стало
        W, H = 2900, 1500
        m.begin(W, H)
        m.R(m.G(0, H, "3a4c63", "1a2433"), 0, 0, W, H)
        row = [(Hd.head_vadim, dict(open=0.3)), (L2.head_max2, dict()), (head_max3, dict()), (L2.head_max2, dict(L2.EMO["смеётся"])), (head_max3, dict(EMO3["смеётся"])),
               (lica.head_shef, dict(L2.EMO["ухмылка"])), (head_shef3, dict(EMO3["ухмылка"]))]
        for k, (fn, st) in enumerate(row):
            x = 200 + k * 408
            tr(x, 330, 1.4)
            tr(0, 0, 1, st.get("roll", 0)); fn(st); pop()
            pop()
        titles += [(200, 60, "образец: Вадим"), (812, 60, "Макс: было → стало"), (1628, 60, "смеётся: было → стало"), (2444, 60, "шеф, ухмылка: было → стало")]
        for k, (fn, who, x) in enumerate(((L2.profile, "max", 380), (profile3, "max", 1000), (L2.profile, "shef", 1780), (profile3, "shef", 2420))):
            tr(x, 860, 1.25)
            fn(who, dict())
            pop()
        titles.append((690, 640, "профиль Макса: было → стало"))
        titles.append((2100, 640, "профиль шефа: было → стало"))
    p = Image.fromarray(m.v.C.b[:, :, :3].copy())
    d = ImageDraw.Draw(p)
    for x, y, t in labels:
        d.text((x, y), t, font=F, fill=(235, 235, 235), anchor="mm")
    for x, y, t in titles:
        d.text((x, y), t, font=T, fill=(245, 238, 225), anchor="mm")
    cv2.imwrite(argv[2], np.asarray(p)[:, :, ::-1], [1, 92])


if __name__ == "__main__" and len(sys.argv) > 2:
    _sheet(sys.argv)
