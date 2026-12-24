"""Начальники живыми людьми: шеф в золотых очках и босс из Парижа. Взрослые спокойные лица, тёмные костюмы, свет сбоку."""
import os
from osnova import *
import truppa
from truppa import CAST, F_K, lines, cheeks, lids, stubble, many, SUITC, DARK, WHITE
from listy import *
from tolpa import seated, own, pinch_

CHAR = F_K(("58608a", "343b62", "161a38", "070918", "b4c2f0", "5a68a4"), 0.35)
BORD = F_K(("a83a50", "7c2238", "3a1026", "1a0612", "ffb0b8", "a04058"), 0.4)
WINE7 = F_K(("8a3450", "64213c", "2c0e24", "120510", "f0a0b8", "8c3c58"), 0.35)
SALT = F_K(("aaa4a6", "7e787e", "3c3444", "161222", "e8e4ea", "8c8490"), 0.6)
SILV = F_K(("eef0fa", "bcc4dc", "6a729c", "262a4c", "ffffff", "a8b4dc"), 0.7)
OPR = mat2("ffdf8c", "d29a3c", "6e4028", "2a1418", "fff8d8", "e0a04c", hiw=1.0, line=0.5)
OPB = mat2("4a3436", "281a22", "140c14", "080408", "e8b88c", "5a4048", hard=0, hiw=1.0, line=0.3)
HAIR7 = F_K(("6c625e", "463c40", "241c28", "0e0a14", "c8b8ac", "5c5058"), 0.9)
PLUM = F_K(("8c4a68", "5e2c48", "301430", "140818", "e0a0b8", "8c5070"), 0.4)

CAST["shef"].update(
    form=dict(head=1.12),
    b=dict(sex=1, age=52, muscle=0.55, weight=0.98, height=0.55, mods={"stomach/stomach-pregnant-incr": 0.35, "head/head-square": 0.45, "head/head-fat-incr": 0.40, "neck/neck-double-incr": 0.35, "nose/nose-scale-depth-incr": 0.15, "пара:eyes/eye-scale-decr": 0.15}),
    wear=[(SUITC, [CHAR, WHITE, PLUM, CHAR]), ("shoes03", [DARK, DARK])],
    hair=("short04", HAIR7),
    look=dict(tone=("f6cda8", "dea07e", "92545c"), iris="4a5a6c", brow=("eyebrow012", "3a2c34"), lash=0, calm=10, draw=many(lines("8a4a50", 0.5), stubble("7a6a7a", 0.16), lids("7a4048", 0.7))),
    rest=dict(lid=0.16, browdn=0.24, press=0.3, smile=0.05),
)
CAST["boss"].update(
    form=dict(head=1.10),
    b=dict(sex=1, age=60, muscle=0.42, weight=0.42, height=0.66, prop=0.7, mods={"head/head-oval": 0.4, "пара:cheek/cheek-bones-incr": 0.5, "nose/nose-scale-depth-incr": 0.45, "chin/chin-prominent-incr": 0.2, "пара:eyes/eye-scale-decr": 0.25}),
    wear=[(SUITC, [WINE7, WHITE, DARK, WINE7]), ("shoes03", [DARK, DARK])],
    hair=("short04", SILV),
    look=dict(tone=("f4ccae", "dca488", "8e545e"), iris="4a6a7a", brow=("eyebrow012", "8a8ea8"), lash=0, calm=10, draw=many(lines("8a4a50", 0.5), lids("7a4048", 0.7))),
    rest=dict(lid=0.45, browL=0.3, browdn=0.15),
)
_L = {}
STRP = mat2("5a3a34", "3a2224", "1a0e16", "0a0408", "c89a80", "6a4440", hard=0, hiw=0.6, line=0.5)
DIAL = lum("fff6e0", 0.0)
__all__ = ["put7", "onwrist", "headM", "hinge7", "pre", "grab", "pinch_", "spec7", "seated", "own", "kto", "talk", "Poza", "stand", "tip", "Q_"]


def headM(m):
    """Оси головы человека m в его последней позе."""
    A = np.eye(4)
    i = BONES["head"]
    A[:3, :3], A[:3, 3] = m.G[i], m.G[i] @ m.sk.h[i] + m.O[i]
    return A


def spec7():
    """Очки в тёмной оправе с золотыми петлями: оси головы; hinge7() — где их берут пальцами."""
    if "sp" not in _L:
        m = kto("shef")
        h = m.sk.h[BONES["head"]]
        (c0, _, _), (c1, _, _) = m.eyes
        a_, b_ = (c0 - h, c1 - h) if c0[0] < c1[0] else (c1 - h, c0 - h)
        y = max(a_[1], b_[1]) + 0.027
        g = Geo()
        a = np.linspace(0, 2 * pi, 41)
        w, v = 0.0262, 0.0180
        for s, e in ((-1, a_), (1, b_)):
            x, z = e[0] * 1.10, e[2] - 0.004
            g.tube([(x + w * np.sign(cos(q)) * abs(cos(q)) ** 0.55, y - 0.006 * abs(cos(q)) * (s * cos(q) > 0), z + v * np.sign(sin(q)) * abs(sin(q)) ** 0.55) for q in a], 0.0023, OPB, 10)
            g.tube([(x + s * w, y - 0.005, z + 0.008), (x + s * (w + 0.007), y - 0.014, z + 0.009), (s * 0.080, y - 0.055, z + 0.007), (s * 0.082, y - 0.105, z + 0.000), (s * 0.082, y - 0.125, z - 0.016)], 0.0020, OPB, 8)
            g.ball if False else g.box((x + s * (w + 0.003), y - 0.006, z + 0.008), (0.006, 0.006, 0.005), OPR)
            _L["hinge", "L" if s < 0 else "R"] = np.array([x + s * (w + 0.007), y - 0.016, z + 0.007])
        g.tube([(a_[0] * 1.10 + w, y, a_[2] + 0.003), (0, y + 0.004, a_[2] + 0.008), (b_[0] * 1.10 - w, y, b_[2] + 0.003)], 0.0022, OPB, 8)
        _L["sp"] = g.done()
    return _L["sp"]


def hinge7(q):
    spec7()
    return _L["hinge", q]


def pre(p, b):
    """Матрица кости b в ещё не построенной позе p."""
    p.go()
    i = BONES[b]
    A = np.eye(4)
    A[:3, :3], A[:3, 3] = p.g[i], p.g[i] @ p.sk.h[i] + p.o[i] - p.low
    return A


def grab(p, q, c, **k):
    """Рука q: щепоть большого и указательного — в точке c."""
    c = np.asarray(c, "f8")
    w = c
    for _ in range(3):
        p.arm(q, w, **k)
        w = w + (c - pinch_(p, q))
    return p.arm(q, w, **k)


def watch7():
    """Золотые часы на тёмном ремешке, ось вдоль руки (+z)."""
    if "w" not in _L:
        g = Geo()
        a = np.linspace(0, 2 * pi, 25)
        for z in (-0.007, 0.0, 0.007):
            g.tube([(0.030 * cos(b), 0.024 * sin(b), z) for b in a], 0.0045, STRP, 6)
        D_ = T_(0, 0.0245, 0) @ R_("x", -90)
        g.lathe([(0, 0), (0.019, 0), (0.020, 0.004), (0.017, 0.008)], OPR, D_, 28)
        g.lathe([(0.017, 0.0075), (0, 0.0078)], DIAL, D_, 28)
        g.box((0, 0.034, 0.005), (0.0016, 0.001, 0.011), STRP), g.box((0.004, 0.034, 0), (0.008, 0.001, 0.0016), STRP)
        _L["w"] = g.done()
    return _L["w"]


def onwrist(X, m, q, M, palm):
    """Часы на запястье q: циферблат смотрит от ладони."""
    i = BONES["wrist." + q]
    p = m.G[i] @ m.sk.h[i] + m.O[i]
    j = BONES["lowerarm01." + q]
    e = m.G[j] @ m.sk.h[j] + m.O[j]
    d = unit(p - e)
    up = -np.asarray(palm, "f8")
    y = unit(up - d * (d @ up))
    A = np.eye(4)
    A[:3, 0], A[:3, 1], A[:3, 2], A[:3, 3] = np.cross(y, d), y, d, p - d * 0.012
    X.add(watch7(), M @ A)


def put7(X, tx, name, p, M, e=None, gz=(0, 0), glasses=True):
    """Человека в позе p поставить по матрице M; шефу — очки."""
    m = kto(name)
    X.add(m.mesh(tx, p, e, gz), M)
    if name == "shef" and glasses:
        X.add(spec7(), M @ headM(m))
    return m
