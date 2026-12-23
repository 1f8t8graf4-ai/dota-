"""Люди без имён: сотрудники, зал, гости клуба, врач, полиция, босс из Парижа. Те же формы и краски, что у героев."""
from truppa import *

TEAL = F_K(("4fa8a4", "2f7c80", "174450", "08202c", "b8f0e8", "3c8c98"))
OLIV = F_K(("8c9462", "646c44", "343c30", "161c18", "e0e8b0", "7c8c60"))
SKYB = F_K(("bcd8fa", "8fb4e6", "4c6aa8", "1a2a5c", "ffffff", "9ccaf4"))
BRIK = F_K(("d8865c", "b05e40", "5e2c34", "2a1018", "ffd0a8", "c8745c"))
PINK = F_K(("ffb0cc", "e87ca4", "8c3c6c", "38142c", "ffe0ec", "e88ab4"))
MINT = F_K(("b6f0d8", "7ed0b4", "3e7c80", "143840", "f0fff8", "88dcc8"))
POLI = F_K(("4a5a8c", "2c3a68", "141c40", "080c20", "a8bcf0", "4a62a0"))
SKIN2 = dict(tone=("c08a64", "9a6648", "5c3638"), iris="3a2418", brow=("eyebrow009", "1a1014"), lash=1, calm=7)
SKIN1 = dict(tone=("ffe2c8", "f3c4a2", "b87a74"), iris="4a6a8c", brow=("eyebrow001", "4a3230"), lash=1, calm=7)
SKINW = dict(tone=("ffeedd", "fbd4bc", "d0908a"), lips="d8646c", iris="4a7a5a", brow=("eyebrow010", "4a3230"), lash=2, calm=7)


def L_(b, **k):
    return dict(b, **k)


M_ = lambda age, w, h=0.5, mus=0.5, **m: dict(sex=1, age=age, muscle=mus, weight=w, height=h, mods=m)
W__ = lambda age, w, h=0.5, mus=0.42, **m: dict(sex=0, age=age, muscle=mus, weight=w, height=h, prop=0.7, mods=dict({"head/head-oval": 0.4, "nose/nose-scale-horiz-decr": 0.3}, **m))
CAST.update(
    n1=dict(b=M_(38, 0.6), wear=[(SUITC, [NAVY, WHITE, REDT, NAVY]), ("shoes03", [DARK, DARK])], hair=("short04", HBLK), look=L_(SKIN1, draw=many(stubble("a86c64", 0.3), lids("9a5a56", 0.5))), rest=dict(lid=0.15)),
    n2=dict(b=W__(31, 0.5), wear=[("female_casualsuit01", [WHITE, PLUM]), ("shoes03", [DARK, DARK])], hair=("ponytail01", HBRN), look=L_(SKINW, draw=many(cheeks("f08a84", 0.35), lids("b87070", 0.5))), rest=dict(lid=0.08)),
    n3=dict(b=M_(52, 0.85, 0.5), wear=[(SUITC, [GREYS, WHITE, BLUT, GREYS]), ("shoes03", [DARK, DARK])], hair=None, look=L_(SKIN1, brow=("eyebrow012", "7a5a50"), draw=many(lines("8a4a50", 0.35), cheeks("e07a68", 0.3))), rest=dict(lid=0.2)),
    n4=dict(b=W__(44, 0.62), wear=[("male_casualsuit05", [WINE, CREAM, WINE, DARK]), ("shoes03", [DARK, DARK])], hair=("long01", HFAIR), look=L_(SKINW, lips="c84454", draw=many(cheeks("f08a84", 0.3), lids("9a6070", 0.7))), rest=dict(lid=0.15)),
    n5=dict(b=M_(25, 0.42, 0.62), wear=[("male_casualsuit01", [TEAL, JEAND, DARK]), ("shoes05", [WHITE, WHITE])], hair=("afro01", HBLK), look=L_(SKIN2), rest=dict(smile=0.2)),
    n6=dict(b=M_(61, 0.7, 0.45), wear=[(SUITC, [BLCK, WHITE, WINE, BLCK]), ("shoes03", [DARK, DARK])], hair=("short04", HGREY), look=L_(SKIN1, brow=("eyebrow012", "a8a8b8"), draw=many(lines("8a4a50", 0.45), cheeks("e07a68", 0.25))), rest=dict(lid=0.2, browdn=0.2)),
    n7=dict(b=W__(23, 0.45, 0.6), wear=[("female_casualsuit02", [PINK, JEANS]), ("shoes05", [WHITE, WHITE])], hair=("long01", HGOLD), look=L_(SKINW, iris="4a7aa8", draw=many(cheeks("f58a86", 0.4), lids("c07a72", 0.5))), rest=dict(smile=0.35)),
    n8=dict(b=M_(30, 0.5, 0.55, 0.65), wear=[("male_casualsuit01", [SKYB, JEAND, DARK]), ("shoes03", [DARK, DARK])], hair=("short01", HBRN), look=L_(SKIN1, draw=many(stubble("a86c64", 0.35), cheeks("e88070", 0.2))), rest=dict(lid=0.05)),
    n9=dict(b=W__(35, 0.55), wear=[("male_casualsuit05", [NAVY, WHITE, NAVY, DARK]), ("shoes03", [DARK, DARK])], hair=("ponytail01", HBLK), look=L_(SKIN2, lips="a84a50", lash=2), rest=dict(lid=0.1)),
    boss=dict(  # босс из Парижа: худой, седые виски, очки не нужны — шарф и тёмный костюм
        b=dict(sex=1, age=57, muscle=0.42, weight=0.36, height=0.66, prop=0.7, mods={"head/head-oval": 0.4, "пара:cheek/cheek-bones-incr": 0.6, "nose/nose-scale-depth-incr": 0.3, "chin/chin-prominent-incr": 0.2}),
        wear=[(SUITC, [PLUM, WHITE, GOLDT := F_K(("f0c878", "c8924a", "6c4030", "2c1820", "fff0c0", "d8a060")), PLUM]), ("shoes03", [DARK, DARK])],
        hair=("short04", HGREY),
        look=dict(tone=("ffe4cc", "f0c0a0", "b4766c"), iris="4a6a7a", brow=("eyebrow012", "6a6a7c"), lash=1, calm=9, draw=many(lines("8a4a50", 0.45), lids("8a4a50", 0.6), cheeks("e07a68", 0.15))),
        rest=dict(lid=0.22, browL=0.2),
    ),
    doc=dict(b=W__(40, 0.55), wear=[("male_casualsuit05", [WHITE, MINT, WHITE, MINT]), ("shoes05", [WHITE, WHITE])], hair=("ponytail01", HBRN), look=L_(SKINW, draw=many(cheeks("f08a84", 0.25), lids("a86a68", 0.5))), rest=dict(lid=0.1, sad=0.1)),
    cop=dict(b=M_(39, 0.7, 0.62, 0.6), wear=[("male_casualsuit01", [POLI, POLI, DARK]), ("shoes03", [DARK, DARK])], hair=("short01", HBRN), look=L_(SKIN1, draw=many(stubble("a86c64", 0.3), lids("9a5a56", 0.5))), rest=dict(browdn=0.3, lid=0.15)),
)
KIDM = CAST["lesha"]["b"]["mods"]
CAST.update(  # дети в больнице
    kid2=dict(form=dict(head=1.32, slim=0.92, scale=0.84), b=dict(sex=0, age=7, muscle=0.4, weight=0.45, height=0.5, mods=KIDM), wear=[("male_casualsuit04", [PINK, PINK])], hair=("bob01", HBRN), look=dict(tone=("ffeedd", "fbd4bc", "d0908a"), iris="4a7a5a", brow=("eyebrow006", "6a4a3a"), lash=2, ir=29, calm=9, draw=many(cheeks("f5908a", 0.42, 15), lids("c07a72", 0.5))), rest=dict(smile=0.55, browin=0.2)),
    kid3=dict(form=dict(head=1.30, slim=0.92, scale=0.89), b=dict(sex=1, age=9, muscle=0.4, weight=0.5, height=0.5, mods=KIDM), wear=[("male_casualsuit04", [MINT, MINT])], hair=("short02", HFAIR), look=dict(tone=("ffe6d0", "f6c8a8", "c08a80"), iris="5a86b4", brow=("eyebrow006", "a87c54"), lash=1, ir=29, calm=9, draw=many(cheeks("f09080", 0.36, 15), lids("b87068", 0.5))), rest=dict(smile=0.55, browin=0.2)),
)
CROWD = ["n1", "n2", "n3", "n4", "n5", "n6", "n7", "n8", "n9"]


def seated(m, z=0.50, foot=0.40, lean=6, head=(0, 0, 0), spread=0.10, y=0.0, L=None, R=None, turn=0.0, side=0, tw=0):
    """Сидит: таз на высоте z, ступни на полу. L, R — словари для arm(); None — ладонь на бедре."""
    hip = m.sk.h[BONES["upperleg01.L"]][2] - m.low
    p = Poza(m, (0, y, z + 0.06 - hip), turn)
    p.spine(lean, side, tw)
    p.head(*head)
    for q in "LR":
        sg = SIDE[q]
        p.leg(q, (sg * (0.09 + spread), y + foot, 0.085), knee=(sg * spread * 1.2, 1.0, 0.55))
    k = p.at("lowerleg01.L")
    for q, a in (("L", L), ("R", R)):
        sg = SIDE[q]
        if a is None:
            h = p.at("lowerleg01." + q)
            a = dict(w=(h[0] - sg * 0.01, h[1] - 0.12, h[2] + 0.140), el=(sg * 0.8, -0.8, -0.2), hand="relax", dir_=(-sg * 0.15, 1, -0.10), palm=(0, -0.05, -1))
        p.arm(q, **a)
    return p


def shag(m, ph, run=False, k=1.0, root=(0, 0, 0), turn=0.0, lean=None, head=(0, 0, 0), L=None, R=None, side=0.0):
    """Шаг: ph — обороты, целый оборот = левая и правая. Ноги ходят под телом; самого человека двигает сцена: за оборот проходит 1.4 м шагом, 2.5 м бегом (при k = 1)."""
    c = 2 * pi * ph
    az = m.sk.h[BONES["foot.L"]][2] - m.low
    ax = abs(m.sk.h[BONES["foot.L"]][0])
    st, A, B = (0.36, 0.40 * k, 0.50 * k) if run else (0.60, 0.38 * k, 0.46 * k)
    z = (-0.060 + 0.040 * cos(2 * c + 1.2)) if run else (-0.045 * k + 0.020 * k * cos(2 * c + 0.6))
    p = Poza(m, (root[0], root[1], root[2] + z), turn, 0, 0)
    ln = (13 if run else 4) if lean is None else lean
    p.spine(ln, side, (9 if run else 5) * k * cos(c))
    p.head(head[0] - 6 * k * cos(c) * run, head[1] - 0.6 * ln * run, head[2])
    f = np.array(root, "f8")
    rt = rot([0, 0, 1], turn)
    for q, o in (("L", 0.0), ("R", 0.5)):
        sg = SIDE[q]
        u = (ph + o) % 1.0
        if u < st:  # опора
            s = u / st
            y = A - (A + B) * s
            h = az + 0.095 * k * cl((s - 0.62) / 0.38) ** 1.5
            pit = -16 * k * (1 - cl(s / 0.18)) + 44 * k * cl((s - 0.62) / 0.38) ** 1.2
        else:  # перенос
            s = (u - st) / (1 - st)
            e = s * s * (3 - 2 * s)
            y = -B + (A + B) * e
            if run:
                h = az + 0.095 * k * (1 - s) ** 2 + 0.40 * k * sin(pi * s**0.85) * (1 - 0.40 * s)
                pit = 44 * k * (1 - s) ** 0.6 + 26 * sin(pi * s) - 12 * s**3
            else:
                h = az + 0.095 * k * (1 - s) ** 2 + 0.065 * k * sin(pi * s)
                pit = 44 * k * (1 - s) ** 1.6 - 16 * k * s**3
        T = f + rt @ np.array([sg * ax * (0.45 if run else 0.62), y, 0]) + [0, 0, h]
        p.leg(q, T, knee=rt @ np.array([sg * 0.10, 1, 0.1]), turn=0 if run else 4, pitch=pit)
    for q, o, a in (("L", 0.0, L), ("R", 0.5, R)):
        sg = SIDE[q]
        s = -cos(c + 2 * pi * o)
        if a is None:
            if run:
                a = dict(w=(sg * (0.215 - 0.06 * max(s, 0)), 0.12 + 0.27 * k * s, 1.05 + 0.17 * k * s), el=(sg * 0.55, -1, -0.35), hand="fist", dir_=(-sg * 0.30, 0.8, 0.25 + 0.5 * s), palm=(-sg, -0.1, 0.1))
            else:
                a = dict(w=(sg * (0.235 + 0.04 * getattr(m, "wide", 0)), 0.03 + 0.21 * k * s, 0.85 + 0.03 * abs(s)), el=(sg * 0.35, -1, 0), hand="relax", dir_=(0, 0.30 * s + 0.12, -1), palm=(-sg, 0.1, 0))
            a["w"] = f + rt @ np.array(a["w"]) + [0, 0, z]
            for i in ("el", "dir_", "palm"):
                a[i] = rt @ np.array(a[i], "f8")
        p.arm(q, **a)
    return p


def own(M, p):
    """Точка мира в осях человека, который стоит по матрице M."""
    return (np.linalg.inv(M) @ np.array([*p, 1.0]))[:3]


def tipP(p, q, f):
    """Кончик пальца f в ещё не построенной позе p."""
    p.go()
    i = BONES[f"finger{f}-3.{q}"]
    return p.g[i] @ p.sk.t[i] + p.o[i] - p.low


def pinch_(p, q):
    """Между большим и указательным."""
    return (tipP(p, q, 1) + tipP(p, q, 2)) / 2


def hub_(p, q):
    """Середина полусогнутой ладони: ножка бокала, ручка, трубка."""
    i = BONES[f"finger2-1.{q}"]
    a, b = tipP(p, q, 1), tipP(p, q, 3)
    return (a + b + p.g[i] @ p.sk.h[i] + p.o[i] - p.low) / 3


def grab(p, q, to, pt=pinch_, n=3, reach=0.13, **a):
    """Рука берёт точку to: кисть сдвигается, пока пальцы не окажутся ровно на ней."""
    to = np.asarray(to, "f8")
    w = to - unit(a["dir_"]) * reach
    for _ in range(n):
        p.arm(q, w, **a)
        w = w + (to - pt(p, q))
    return p.arm(q, w, **a)


def lico(m):
    """Середина лица (между глаз) в покое: точка в осях человека."""
    from geroi6 import MIRC

    p = m.P[MIRC]
    return np.array([0.0, p[1], p[2] - m.low])


def nosep(m):
    """Кончик носа в осях головы (для headM): сюда надевается красный нос."""
    if not hasattr(m, "nosep"):
        P, e = m.P, m.P[5063]
        q = np.where((np.abs(P[:, 0]) < 0.007) & (P[:, 2] < e[2] - 0.012) & (P[:, 2] > e[2] - 0.062))[0]
        m.nosep = P[q[np.argmax(P[q, 1])]] - m.sk.h[BONES["head"]]
    return m.nosep


def headM(m):
    """Оси головы последней построенной сетки человека: ноль — основание черепа, как в onhead."""
    i = BONES["head"]
    A = np.eye(4)
    A[:3, :3], A[:3, 3] = m.G[i], m.G[i] @ m.sk.h[i] + m.O[i]
    return A


# ------------------------------------------------------------ танец
ND = 14


def dance(m, ty, j):
    """Поза танца: ty 0…4, j из ND — доля такта."""
    a = 2 * pi * j / ND
    s, c, b = sin(a), cos(a), abs(cos(a))
    rt = (0.045 * s, 0, -0.055 * b)
    if ty == 0:  # обе руки вверх, качается
        A = lambda sg: dict(w=(sg * 0.24 + 0.13 * s, 0.10, 1.70 + 0.05 * c), el=(sg, -0.2, 0.1), hand="wide", dir_=(0.25 * s, 0.05, 1), palm=(0, 1, 0))
        return stand(m, L=A(-1), R=A(1), root=rt, spine=(-2, 5 * s, 6 * s), head=(6 * s, -8 + 6 * b, 5 * s), gap=0.05)
    if ty == 1:  # кулак в потолок
        return stand(m, L=dict(w=(-0.26, 0.24, 1.10 + 0.05 * s), el=(-1, -0.6, -0.3), hand="fist", dir_=(0.4, 0.7, 0.4), palm=(0.6, -0.4, 0.2)), R=dict(w=(0.22, 0.14, 1.62 + 0.17 * b), el=(1, -0.3, 0), hand="fist", dir_=(0, 0.1, 1), palm=(-1, 0.2, 0)), root=rt, spine=(3 * b, -4 * s, -8 * s), head=(-6 * s, 4 - 14 * b, -4 * s), gap=0.05)
    if ty == 2:  # твист: локти согнуты
        A = lambda sg: dict(w=(sg * 0.20 + 0.05 * s, 0.30 + 0.07 * sg * s, 1.16 + 0.05 * sg * c), el=(sg, -0.7, -0.4), hand="fist", dir_=(-sg * 0.45, 0.8, 0.35), palm=(-sg * 0.4, 0, -1))
        return stand(m, L=A(-1), R=A(1), root=(0.055 * s, 0, -0.07 * b), spine=(4, 6 * s, 18 * s), head=(-10 * s, -2, -7 * s), gap=0.06)
    if ty == 3:  # одна рука рисует круг, другая на поясе
        return stand(m, L=dict(w=(-0.20, 0.06, 1.02), el=(-1, -0.5, 0.2), hand="relax", dir_=(0.7, 0.5, -0.4), palm=(0.6, -0.4, -0.3)), R=dict(w=(0.30 + 0.16 * c, 0.20, 1.52 + 0.16 * s), el=(1, -0.4, -0.2), hand="flat", dir_=(0.3 * c, 0.3, 1), palm=(-0.2, 1, 0)), root=rt, spine=(0, 8 * s, 5 * c), head=(8, -4, 8 * s), gap=0.04)
    A = lambda sg: dict(w=(sg * (0.10 + 0.13 * b), 0.26, 1.50 + 0.12 * b), el=(sg, -0.2, -0.3), hand="flat", dir_=(-sg * 0.2, 0.2, 1), palm=(-sg, 0, 0))  # хлопает над головой
    return stand(m, L=A(-1), R=A(1), root=rt, spine=(-3, 3 * s, 4 * s), head=(0, -10, 4 * s), gap=0.05)
