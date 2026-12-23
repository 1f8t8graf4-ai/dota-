"""Люди в рост: тело из ../d3/figura.py, а лицо, костюм спереди и галстук нарисованы (lica, telo). Стоят в нуле, смотрят в +y."""
import figura as F
import lica as L
import telo as B
from lib import *

SLV = {"navy": mat2("5a76ac", "33497a", "18234a", "080c20", "a8c2f2", "4a68b0", hard=0, hiw=0.5, line=0.7),
       "club": mat2("40568a", "273a66", "141f42", "070a1c", "7c98d4", "33508c", hard=0, hiw=0.35, line=0.7),
       "white": mat2("fff6ee", "c9c6e6", "5e5fa2", "1c1d48", "ffffff", "9aa6ea", hard=0, hiw=0.5, line=0.7),
       "must": mat2("ffcf4e", "e0962a", "7c3f34", "2c1424", "fff2b8", "c8783a", hard=0, hiw=0.5, line=0.7),
       "fur": mat2("d8a878", "94604c", "3e2238", "160a1a", "ffe6c0", "845468", hard=0, hiw=0.4, line=0.7)}
_G = {}
NECKS = mat2("eab488", "b87470", "7c4060", "2a1028", "ffd8b0", "a86470", hard=0, hiw=0.3, line=0.6)


def torso_open(bottom=0.785):
    """Корпус под рубашку нараспашку: без стоячего ворота, иначе он торчит зубцами вокруг шеи."""
    if "open" not in _G:
        g, n = Geo(), 44
        g.o = 1
        F.shell([F.ring(*b, n=n) for b in F.TORSO if b[0] >= bottom - 1e-6], F.SUIT["navy"], g, True, False)
        g.o = 4
        F.shell([F.ring(1.47, 0.056, 0.058, 0.0, 2, n), F.ring(1.56, 0.050, 0.054, 0.004, 2, n), F.ring(1.63, 0.050, 0.056, 0.010, 2, n)], NECKS, g)
        _G["open"] = g.done()
    return _G["open"]


def stoit(X, tx, M, who="vadim", suit="navy", arms=(), tilt=0.0, eyes="plea", mouth="callM", jaw=3.0, nod=0.0, turn=0.0, roll=0.0, leg=True, twist=0.0, shape=None, CH=None, hk=1.0, vorot=True, kist=None):
    """Человек. arms — [(сторона, запястье в осях M, пальцы, тыл кисти, поза, локоть)]. Возвращает корпус и голову.
    vorot=False — крупный план спереди: стоячий ворот общего корпуса не нужен, он торчит из-за нарисованного.
    kist — где обрезать запястье внутри рукава (метры от сгиба): в сильно согнутой руке оно вылезает сквозь ткань."""
    C = {F.SUIT["navy"]: SLV.get(suit, SLV["navy"])}
    if leg:
        X.add(F.legs("navy", 0.0), M, C)
    R_u = T_(0, 0, 0.92) @ R_("z", twist) @ R_("x", -tilt) @ T_(0, 0, -0.92)
    U, i = M @ R_u, np.linalg.inv(R_u)
    if who == "misha" or not vorot:
        X.add(torso_open(), U @ T_(0, 0.004, -0.007), C)
    else:
        X.add(F.torso("navy", False, 0.785), U, C)
    X.add(B.bust(tx, who), U @ T_(0, 0.044, 1.676) @ R_("z", 180))
    H_ = U @ T_(0, 0.016, 1.60) @ R_("z", turn) @ R_("x", -nod) @ R_("y", roll) @ T_(0, 0.074, 0.076) @ R_("z", 180)
    X.add(L.head(tx, who, eyes, mouth, jaw, shape), H_ @ (S_(*hk) if isinstance(hk, tuple) else S_(hk)), CH or {})
    if arms:
        g = Geo()
        for s, W_, f, b, pose, pole in arms:
            w = (i @ np.array([*W_, 1.0]))[:3]
            whole = F.handmesh
            if kist is not None:
                F.handmesh = lambda p: (np.stack([(v := whole(p)[0])[:, 0], np.maximum(v[:, 1], -kist), v[:, 2]], 1), *whole(p)[1:])
            F.arm(g, s, tuple(w), "navy", None if f is None else i[:3, :3] @ un(f), None if b is None else i[:3, :3] @ un(b), pose, pole)
            F.handmesh = whole
        X.add(g.done(), U, C)
    return U, H_


def bezhit(X, tx, M, ph, who="vadim", suit="navy", tilt=13.0, reach=0.0, A=0.40, eyes="plea", mouth="yellM", jaw=5.0, nod=-4.0):
    """Бежит в +y; ph — шаги (1 — полный круг двух ног); reach — правая рука тянется вперёд."""
    C = {F.SUIT["navy"]: SLV.get(suit, SLV["navy"])}
    ft = []
    for s in (-1, 1):
        a = 2 * pi * (ph + (0.5 if s > 0 else 0.0))
        c, q = cos(a), sin(a)
        up = max(0.0, q)
        y, z = -A * c + 0.05, 0.095 + 0.40 * up**1.2 * (1.0 if c > 0 else 0.62)
        ft.append((s, (s * 0.075, y, z), -62 * up * max(0.0, 0.35 + c) + 16 * max(0.0, -c) * up - 24 * max(0.0, c) * (q <= 0)))
    b = 0.035 * abs(sin(2 * pi * ph))
    M_ = M @ T_(0, 0, b)
    X.add(F.bentlegs([(s, (p[0], p[1], p[2] - b), w) for s, p, w in ft], "navy"), M_, C)
    arms = []
    for s in (-1, 1):
        w = s * cos(2 * pi * ph)
        P = np.array([s * 0.24, 0.20 + 0.30 * w, 1.06 + 0.20 * abs(w) * (1 if w > 0 else 0.4)])
        f, k = np.array([0, 0.75, 0.65]), np.array([s, 0, 0.1])
        if s > 0 and reach > 0:
            P = P * (1 - reach) + np.array([0.22, 0.72, 1.46]) * reach
            f, k = f * (1 - reach) + np.array([-0.05, 0.9, 0.35]) * reach, k * (1 - reach) + np.array([0.2, -0.3, 1.0]) * reach
        arms.append((s, tuple(P), f, k, "open2" if s > 0 and reach > 0.4 else "relax", (0.55, -1.0, -0.4)))
    return stoit(X, tx, M_, who, suit, arms, tilt, eyes, mouth, jaw, nod=nod, leg=False, twist=7 * cos(2 * pi * ph))
