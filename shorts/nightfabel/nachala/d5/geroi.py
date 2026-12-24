"""Новые люди «Подписи»: Миша Вуду, Юля, двое богачей. Голова из lica.py, рисунок лица свой."""
import lica as L
from lica import *
import telo as B
import figura as F
from lyudi import SLV, stoit

# ------------------------------------------------------------ краски
MISHA = dict(L.NIGHT, base=["ffdcae", "f2bb8c", "dc9478", "b46c74"], shade="8a4468", shade2="5c2a58", half="c4746c", rim="ff3fa8", riml="8af0ff", brow="3a2030", browl="6a4450", wet=False, iris=("2a1c20", "5c4034", "a07858"), cheek="d0605c", rimk=(1.06, 1.17))
YULIA = dict(L.NIGHT, base=["ffe6c4", "fbd0a6", "eaab8c", "c4807c"], shade="a05c70", shade2="7c4468", half="d8907c", low="c88088", line="5c2440", rim=None, riml="fff4d8", brow="3a2030", browl="5c3848", lipu="b83c50", lipd="d8606c", lipa=0.85,
             wet=False, bag=0.0, lash=3, browk=0.62, eyek=1.14, nosea=0.45, iris=("1c2c24", "3c7058", "8cc49c"), cheek="ee6a70")
MISTER = dict(L.NIGHT, base=["ffd0a4", "f0ab84", "d88870", "b0646c"], shade="8c4858", shade2="683050", half="c47468", rim=None, brow="b8bcd0", browl="e4e8f4", wet=False, cheek="e04c4c", riml="ffe0b8", rimk=(1.12, 1.34), hair=("eef0f8", "b8bcd6", "6c6e9c", "ffffff"))
LADY = dict(L.NIGHT, base=["ffe2c8", "f6c8ac", "e2a494", "bc7c84"], shade="98586c", shade2="703c60", half="d08c80", rim=None, brow="6a3c38", browl="8c5c50", lipu="c01c3c", lipd="e04058", lipa=0.95, wet=False, bag=0.5, lash=3, browk=0.6, iris=("20304c", "4c78a4", "a0ccec"), cheek="f06070")


def crown(c, p):
    """Лысина: блик, тень справа, пара складок."""
    c.drawPath(kit.curve([(-58, -78), (-52, -100), (-30, -118), (-6, -122), (-22, -108), (-38, -92), (-46, -72)], True), pt("fff6e0", 0.70))
    c.drawPath(ell(-14, -98, 9, 5), pt("ffffff", 0.75))
    c.drawPath(kit.curve([(-72, -40), (-66, -66), (-60, -72), (-62, -52), (-66, -34)], True), pt(p["hi"], 0.45))
    c.drawPath(kit.curve([(30, -140), (40, -112), (52, -84), (58, -54), (70, -30), (110, -30), (110, -140)], True), pt(p["shade2"], 0.35))
    c.drawPath(kit.curve([(-71, -34), (-66, -28), (-64, -14), (-67, 0), (-74, 6), (-90, 0), (-90, -40)], True), pt("6a4450", 0.30))


MISHA["crown"] = crown


def green(p, k):
    """Лицо зеленеет: k — насколько."""
    g = lambda a, b="9ed06a": cmix(a, b, k)
    return dict(p, base=[g(p["base"][0], "d8f0a0"), g(p["base"][1], "b4dc80"), g(p["base"][2], "84b468"), g(p["base"][3], "5c8c6c")], shade=g(p["shade"], "3c6c5c"), shade2=g(p["shade2"], "28505a"), half=g(p["half"], "78a864"), low=g(p["low"], "5c9468"), hi=g(p["hi"], "f0ffc8"),
                lipu=g(p["lipu"], "50784c"), lipd=g(p["lipd"], "7ca460"), cheek=g(p["cheek"], "8ccc50"))



# ------------------------------------------------------------ волосы Юли: прямая чёлка, пряди вдоль щёк
JH = ("7c5674", "4c3050", "26142e", "d8a4cc")
JP = (9.0, -97.0)  # пробор
JL = [(-69.5, 34), (-67, 14), (-63.5, -8), (-58, -30), (-47, -52), (-31, -71), (-12, -86), JP]
JR = [JP, (26, -84), (42, -66), (53, -46), (60, -24), (64, -4), (67.5, 16), (69.5, 34)]


def jthick(x, y, v):
    top = ss(-v, 20, 90)
    return 7.0 + 6.5 * top + 4.0 * ss(v, -60, 10) + 2.5 * ss(y, 0, 60) - 5.0 * np.exp(-(((x - 9) / 5.0) ** 2)) * ss(-v, 60, 90) * ss(-y, -40, 0)


def jhair(p):
    lt, md, dk, ln = JH

    def f(c):
        c.translate(100, 158)
        P = L.edge(JL + JR[1:], {len(JL) - 1})
        for z in ((104, 34), (104, -170), (-104, -170), (-104, 34)):
            P.lineTo(*z)
        P.close()
        c.save()
        c.clipPath(P, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(-104, -170, 104, 40), pt(sh=lin(-84, 0, 84, 0, [lt, md, cmix(md, dk, 0.5), dk], [0, 0.34, 0.66, 1])))
        for S, s in ((JL, -1), (JR[::-1], 1)):  # волосы от пробора в стороны и вниз
            for i in range(15):
                u = i / 14
                b = np.array([np.interp(0.32 + 0.0 * u, np.linspace(0, 1, len(S)), [q[a] for q in S]) for a in (0, 1)])
                e = (s * mix(68, 104, u), 36)
                m = (s * mix(62, 96, u), mix(-22, -52, u))
                n = (s * mix(30, 62, u) + 6 * (1 - u), mix(-78, -122, u))
                a = (JP[0] + s * 1.0, mix(JP[1] - 1, -142, u))
                stroke(c, [a, n, m, e], [0.2, 1.5, 1.7, 0.4], ln if i % 4 == 1 else dk, 0.45 if i % 4 == 1 else 0.55)
        for q, w in (([(-88, -44), (-74, -70), (-52, -92), (-30, -104)], 8.0), ([(-78, -26), (-66, -52), (-48, -74)], 3.4), ([(38, -104), (56, -92), (70, -72)], 5.0)):  # блики волной
            c.drawPath(taper(q, [0.4, w, w, 0.4]), pt(ln, 0.72))
        c.drawPath(L.edge([(a - 0.4, b - 2.0) for a, b in JL]), pt(ln, 0.60, 1.6))
        c.drawLine(JP[0], JP[1], JP[0] - 3, -150, pt("160a1a", 0.85, 1.6))
        c.drawPath(P, pt("1a0c20", 0.85, 1.5))
        c.restore()

    return f


def jcast(c, p):
    """Тень чёлки и прядей на лице."""
    q = L.edge([(-72, 90), (-61, 40), (-59, 8), (-54, -18), (-43, -42), (-27, -61), (-8, -76), (11, -87), (27, -74), (40, -56), (49, -38), (55, -16), (59, 6), (61, 40), (72, 90)], {7})
    for z in ((100, 90), (100, -140), (-100, -140), (-100, 90)):
        q.lineTo(*z)
    q.close()
    c.drawPath(q, pt(p["shade"], 0.50))


HJ = mat2(*JH[:3], "1a0c20", JH[3], "6a4468", hard=0, line=0.6, hiw=0.8)
HM = mat2("eef0f8", "b8bcd6", "6c6e9c", "2a2c4c", "ffffff", "c0c8ec", hard=0, line=0.6, hiw=0.7)


def mthick(x, y, v):
    """Седая гладкая причёска с залысинами."""
    return 3.6 + 4.6 * ss(-v, 40, 100)


MF = [(-72, 6), (-69, -10), (-64, -34), (-52, -50), (-46, -74), (-28, -90), (0, -95), (28, -90), (46, -74), (52, -50), (64, -34), (69, -10), (72, 6)]


def mhair(p):
    lt, md, dk, ln = p["hair"]

    def f(c):
        c.translate(100, 158)
        P = kit.curve(MF)
        for z in ((104, 6), (104, -170), (-104, -170), (-104, 6)):
            P.lineTo(*z)
        P.close()
        c.save()
        c.clipPath(P, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(-104, -170, 104, 40), pt(sh=lin(-84, 0, 84, 0, [lt, md, dk], [0, 0.5, 1])))
        for i in range(18):
            x = mix(-80, 80, i / 17)
            e = float(np.interp(x, [a for a, _ in MF], [b for _, b in MF]))
            stroke(c, [(x * 0.20, -136), (x * 0.7, -112), (x, e + 2)], [0.2, 1.4, 0.3], ln if i % 2 else dk, 0.5)
        c.drawPath(P, pt("2a2c4c", 0.8, 1.4))
        c.restore()

    return f


_u = lambda a, b, c_, l: mat2(a, b, c_, l, "ffffff", b, hard=0, line=0.5, hiw=0)
WHO.update(
    misha=dict(shape=dict(jaw=1.10, wide=1.07, nose=1.15), under=_u("a8586a", "8c4060", "602a50", "43182c")),
    yulia=dict(shape=dict(jaw=0.90, wide=0.965, nose=0.72), under=_u("b86c78", "9c5068", "70385c", "43182c"), hair=dict(thick=jthick, back=HJ)),
    mister=dict(shape=dict(jaw=1.22, wide=1.12, nose=1.25), under=_u("a85c60", "8c4454", "602c48", "43182c"), hair=dict(thick=mthick, back=HM)),
    lady=dict(shape=dict(jaw=0.97, wide=1.0, nose=0.85), under=_u("b06c78", "945068", "6c385c", "43182c")))

E_ = lambda **k: k
FACES = dict(
    misha=(MISHA, None,
           dict(half=E_(open=0.50, look=(0, 0.8), brow=(-17.5, -19.5, -14.0), browR=(-18.5, -23.5, -17.0), fur=0.8), shut=E_(open=0.0, look=(0, 1.0), brow=(-16.0, -17.5, -12.5), browR=(-17.0, -19.0, -14.5), fur=1.0), up=E_(open=0.72, look=(1.0, -1.6), brow=(-20.5, -20.0, -13.0), browR=(-21.5, -22.5, -15.5), fur=1.0)),
           dict(shut=E_(open=0.0, w=20.0, corner=1.6, skew=-1.2, fold=0.7, stub="2a1a3a"), sick=E_(wave=1, open=0), grin=E_(open=5.0, w=23.0, corner=-3.4, skew=-1.6, fold=0.9, teeth=5.0, tongue=False, stub="2a1a3a"))),
    yulia=(YULIA, jcast,
           dict(calm=E_(open=0.86, look=(0, 0.2), brow=(-17.5, -20.5, -14.0), browR=(-17.5, -21.5, -15.0), fur=0.0), sly=E_(open=0.60, look=(-1.0, 0.8), brow=(-15.5, -19.0, -14.0), browR=(-17.0, -23.0, -17.0), fur=0.0), shut=E_(open=0.0, look=(0, 1.0), brow=(-16.0, -19.0, -13.0), fur=0.0)),
           dict(smile=E_(open=0.0, w=16.5, corner=-3.0, skew=-1.0, fold=0.16, up=4.2, dn=5.6), shout=E_(open=11.0, w=16.0, corner=0.0, skew=-0.6, fold=0.2, up=4.0, dn=5.4, teeth=4.6), shut=E_(open=0.0, w=14.5, corner=0.6, skew=-0.4, fold=0.12, up=4.2, dn=5.8))),
    mister=(MISTER, None,
            dict(calm=E_(open=0.62, look=(2.0, 0.4), brow=(-18.0, -20.0, -13.5), browR=(-18.0, -22.0, -15.5), fur=0.9), shut=E_(open=0.0, look=(0, 0), brow=(-13.5, -18.0, -14.0), fur=1.2), wide=E_(open=1.0, look=(0, -1.0), brow=(-23.0, -24.0, -17.0), fur=1.2)),
            dict(shut=E_(open=0.0, w=19.0, corner=2.0, skew=0.6, fold=1.0), yell=E_(open=15.0, w=20.0, corner=2.0, skew=0.6, fold=1.1, teeth=5.4))),
    lady=(LADY, None,
          dict(calm=E_(open=0.60, look=(-2.4, 0.6), brow=(-18.5, -23.5, -16.0), browR=(-18.5, -24.0, -16.0), fur=0.1), shut=E_(open=0.0, look=(0, 0), brow=(-15.0, -20.0, -15.0), fur=0.5), wide=E_(open=1.0, look=(0, -1.0), brow=(-23.0, -26.0, -18.0), fur=0.4)),
          dict(shut=E_(open=0.0, w=15.0, corner=0.4, skew=-0.6, fold=0.4, up=4.8, dn=6.4), yell=E_(open=14.0, w=16.0, corner=1.4, skew=-0.6, fold=0.6, teeth=4.6, up=4.8, dn=6.0))))


# ------------------------------------------------------------ грудь: рубашка Миши и куртка Юли
def outline():
    a = [(-66, 116), (-92, 134), (-138, 154), (-186, 172), (-222, 196), (-243, 236), (-250, 300)]
    b = kit.curve(a)
    for z in ((-250, 600), (250, 600)):
        b.lineTo(*z)
    b.addPath(kit.curve([(-x, y) for x, y in a[::-1]]), 0, 0, skia.Path.AddPathMode.kExtend_AddPathMode)
    b.lineTo(0, 150)
    b.close()
    return b


def bodyart(kind, p):
    """Миша: белая рубашка нараспашку и цепь. Юля: жёлтая куртка, белая футболка."""
    A, M_, D, ln = dict(misha=("fffaf2", "d6d2ee", "7c7cb8", "24244e"), yulia=("ffd45a", "e8a236", "9a5438", "3a1a28"))[kind]
    a, b, d = p["neck"]

    def f(c):
        c.translate(B.SW, -B.ST)
        body = outline()
        c.save()
        c.clipPath(body, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(-B.SW, B.ST, B.SW, B.SB), pt(sh=lin(-230, 0, 220, 0, [A, cmix(A, M_, 0.7), cmix(M_, D, 0.45), D], [0, 0.30, 0.66, 1])))
        for q, w in (([(-214, 214), (-170, 236), (-150, 300), (-158, 380)], 3.0), ([(-120, 180), (-108, 250), (-116, 330)], 2.6), ([(206, 210), (172, 240), (160, 310)], 3.0), ([(118, 176), (126, 250), (112, 340)], 2.6), ([(-60, 420), (-80, 480), (-70, 560)], 2.6), ([(70, 400), (86, 470), (74, 560)], 2.6)):
            stroke(c, q, [0.3, w, 0.3], D, 0.75)
        c.drawPath(kit.curve([(60, 100), (120, 150), (160, 210), (136, 310), (160, 430), (150, 600), (400, 600), (400, 60)], True), pt(D, 0.55))
        w_, y_ = (84, 372) if kind == "misha" else (70, 250)
        V = poly([(-w_, 100), (w_, 100), (w_ * 0.62, 230), (0, y_), (-w_ * 0.62, 230)])
        if kind == "misha":  # грудь
            c.drawPath(V, pt(sh=lin(-70, 0, 70, 0, [a, cmix(a, b, 0.4), b, d], [0, 0.35, 0.7, 1])))
            with Clip(c, V):
                c.drawPath(kit.curve([(-90, 100), (-40, 150), (0, 168), (40, 160), (90, 180), (90, 80), (-90, 80)], True), pt(d, 0.75))
                stroke(c, [(2, 200), (0, 260), (3, 330)], [0.3, 2.4, 0.3], d, 0.7)
                for s in (-1, 1):
                    stroke(c, [(s * 66, 178), (s * 34, 190), (s * 8, 186)], [0.3, 2.6, 0.4], d, 0.75)
            K = kit.curve([(-58, 132), (-46, 196), (-18, 244), (0, 254), (18, 244), (46, 196), (58, 132)])  # цепь
            c.drawPath(K, pt("4a2420", 0.75, 8.5)), c.drawPath(K, pt("ffc93c", 1, 6.0)), c.drawPath(K, pt("fff4b8", 0.95, 2.0))
            c.drawPath(ell(0, 268, 15, 18), pt("4a2420")), c.drawPath(ell(0, 268, 12.5, 15.5), pt(sh=rad(-4, 262, 20, ["fff0a0", "f0a828", "a8602a"])))
        else:  # футболка
            c.drawPath(V, pt(sh=lin(-60, 0, 60, 0, ["ffffff", "e4def4", "a8a0d0"], [0, 0.5, 1])))
            c.drawPath(kit.curve([(-60, 118), (-30, 150), (0, 160), (30, 150), (60, 118), (60, 90), (-60, 90)], True), pt(cmix(a, b, 0.5)))
            c.drawPath(kit.curve([(-60, 118), (-30, 150), (0, 160), (30, 150), (60, 118)]), pt("8a80b8", 1, 3.0))
            c.drawPath(kit.curve([(-70, 96), (-30, 124), (0, 132), (30, 126), (70, 110), (70, 80), (-70, 80)], True), pt(d, 0.6))
            c.drawLine(0, y_, 0, 600, pt(D, 1, 7)), c.drawLine(-1.5, y_, -1.5, 600, pt("fff2c0", 0.9, 2.2))
        for s in (-1, 1):  # воротник
            e = lambda P: [(s * x, y) for x, y in P]
            P = e([(66, 100), (92, 128), (118, 176), (96, 232), (52, 262), (30, 300), (40, 214), (w_ * 0.80, 150)] if kind == "misha" else [(64, 96), (98, 126), (112, 170), (84, 210), (46, 236), (20, 262), (34, 200), (60, 140)])
            c.drawPath(poly([(x + 3, y + 7) for x, y in P]), pt(D, 0.7))
            c.drawPath(poly(P), pt(sh=lin(-110, 0, -20, 0, [A, cmix(A, M_, 0.6)]) if s < 0 else lin(20, 0, 110, 0, [M_, cmix(M_, D, 0.55)])))
            c.drawPath(poly(P), pt(ln, 0.85, 2.0))
        rim = p.get("rim") or "fff2c8"
        c.drawPath(taper([(-240, 246), (-220, 199), (-184, 175), (-136, 157), (-94, 138)], [1, 5, 6, 5, 2]), pt(p.get("riml", "ffffff"), 0.8))
        c.drawPath(taper([(100, 140), (140, 158), (188, 176), (224, 201), (244, 250)], [1, 4, 6, 7, 3]), pt(rim, 0.8))
        c.restore()
        c.drawPath(outline(), pt(ln, 0.9, 2.2))

    return f


BODY = dict(misha=dict(neck=("f2bb8c", "c07c74", "8a4468"), rim="ff3fa8", riml="a0f4ff"), yulia=dict(neck=("fbd0a6", "d8907c", "a05c70")), mister=dict(neck=("f0ab84", "b46c68", "8c4858")), lady=dict(neck=("f6c8ac", "d08c80", "98586c")))


def drawings(tx, who):
    """Рисунки одного человека на общий лист."""
    p, cast, eyes, mouths = FACES[who]
    for g, q in enumerate([p] + ([green(p, 0.5), green(p, 1.0)] if who == "misha" else [])):  # Миша зеленеет в три приёма
        a = str(g) if g else ""
        for k, e in eyes.items():
            if not g or k != "up":
                tx.add(f"{who}:{k}{a}", 2 * FW, FT + SPLIT + 2, eyesart(q, dict(e, cast=cast)), KF)
        for k, m in mouths.items():
            if not g or k != "grin":
                tx.add(f"{who}:{k}{a}M", 2 * FW, FB - SPLIT + 2, moutharts(q, m), KF)
        if g:
            tx.add(f"{who}:earL{a}", 36, 64, earart(q, -1), 4)
            tx.add(f"{who}:earR{a}", 36, 64, earart(q, 1), 4)
    tx.add(f"{who}:earL", 36, 64, earart(p, -1), 4)
    tx.add(f"{who}:earR", 36, 64, earart(p, 1), 4)
    h = dict(yulia=jhair, mister=mhair).get(who)
    if h:
        tx.add(f"{who}:hair", 200, 158 + HB, h(p), 4.0)
    if who in ("misha", "yulia"):
        tx.add(f"{who}:suit", 2 * B.SW, B.SB - B.ST, bodyart(who, BODY[who]), 2.4)
    tx.add(f"{who}:neck", 180, 150, B.neckart(dict(BODY[who], rim=BODY[who].get("rim") or BODY[who]["neck"][2])), 2.6)


_G5 = {}


def locks():
    """Волосы Юли до плеч: в осях головы (ноль между глаз, лицо в −y, метры)."""
    if "locks" not in _G5:
        g = Geo()
        for s in (-1, 1):
            F.limb(g, [(s * 0.066, 0.012, 0.050), (s * 0.077, 0.006, 0.010), (s * 0.083, 0.004, -0.045), (s * 0.084, 0.004, -0.100), (s * 0.074, -0.004, -0.145), (s * 0.058, -0.016, -0.166)], [(0.006, 0.020), (0.013, 0.032), (0.018, 0.040), (0.019, 0.040), (0.014, 0.030), (0.002, 0.005)], HJ, 24, 26)
            F.limb(g, [(s * 0.062, 0.058, 0.050), (s * 0.074, 0.066, -0.040), (s * 0.070, 0.064, -0.130), (s * 0.052, 0.050, -0.172)], [(0.024, 0.036), (0.034, 0.046), (0.030, 0.038), (0.004, 0.008)], HJ, 24, 22)
        F.limb(g, [(0, 0.075, 0.040), (0, 0.088, -0.050), (0, 0.082, -0.140), (0, 0.070, -0.172)], [(0.070, 0.040), (0.074, 0.042), (0.062, 0.032), (0.010, 0.008)], HJ, 26, 20)
        _G5["locks"] = g.done()
    return _G5["locks"]


HKJ = (0.97, 0.98, 0.945)  # лицо Юли короче
