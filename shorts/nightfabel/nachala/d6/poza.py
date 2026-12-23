"""Позы: руки и ноги ставятся по точкам (кисть, локоть, стопа), спина и голова — углами, пальцы — готовыми формами.

Всё в осях человека: стоит в нуле, пол z = 0, лицом в +y, его правая рука — со стороны +x… см. SIDE.
"""
import numpy as np
from chel import BONES, PAR, between, rot

SIDE = {"L": -1.0, "R": 1.0}  # левая рука человека — со стороны −x
FING = {  # сгиб суставов, градусы: большой (в ладонь, сгиб, сгиб), указательный, средний, безымянный, мизинец; последнее — развод пальцев
    "flat": [(0, 0, 0), (2, 2, 2), (2, 2, 2), (3, 2, 2), (4, 3, 3), 0],
    "relax": [(8, 10, 8), (16, 18, 10), (22, 24, 12), (27, 28, 14), (32, 30, 16), 0],
    "hold": [(26, 22, 18), (48, 52, 28), (52, 54, 30), (54, 56, 30), (56, 56, 30), 0],
    "fist": [(34, 38, 34), (76, 88, 52), (80, 90, 54), (82, 90, 54), (82, 88, 52), 0],
    "point": [(32, 36, 30), (2, 4, 2), (76, 88, 52), (80, 90, 54), (82, 88, 52), 0],
    "pen": [(26, 22, 26), (46, 44, 18), (56, 54, 26), (64, 62, 30), (68, 64, 32), 0],
    "pinch": [(28, 20, 16), (50, 42, 20), (40, 34, 18), (32, 28, 14), (26, 24, 12), 0],
    "wide": [(-14, 0, 0), (0, 3, 2), (0, 2, 2), (2, 3, 2), (2, 4, 3), 9],
    "claw": [(6, 18, 22), (12, 34, 28), (14, 36, 28), (16, 36, 28), (16, 36, 28), 7],
    "hook": [(4, 10, 6), (30, 74, 44), (32, 76, 44), (34, 76, 44), (36, 74, 42), 0],
}


def unit(v):
    v = np.asarray(v, "f8")
    return v / (np.linalg.norm(v) + 1e-12)


def frame(d, b):
    """Правый базис: вдоль d, вбок к b."""
    d = unit(d)
    b = np.asarray(b, "f8") - d * (np.asarray(b, "f8") @ d)
    b = unit(b)
    return np.stack([d, b, np.cross(d, b)], 1)


def euler(yaw=0, pitch=0, roll=0):
    """yaw — влево от себя (+), pitch — кивок вниз (+), roll — наклон к своему правому плечу (+)."""
    return rot([0, 0, 1], yaw) @ rot([1, 0, 0], -pitch) @ rot([0, 1, 0], roll)


def two(S, T, l1, l2, pole):
    """Локоть двухзвенной конечности. Возвращает локоть и достижимую цель."""
    v = T - S
    d = np.linalg.norm(v)
    e = unit(v)
    d1 = np.clip(d, abs(l1 - l2) + 1e-3, (l1 + l2) * 0.9985)
    T = S + e * d1
    a = (l1 * l1 - l2 * l2 + d1 * d1) / (2 * d1)
    h = np.sqrt(max(l1 * l1 - a * a, 0.0))
    p = np.asarray(pole, "f8") - e * (np.asarray(pole, "f8") @ e)
    return S + e * a + unit(p) * h, T


class Poza:
    """Копит повороты костей. sk — Skel, low — низ подошв."""

    def __init__(s, man, root=(0, 0, 0), turn=0.0, lean=0.0, side=0.0):
        s.m, s.sk, s.low = man, man.sk, np.array([0, 0, man.low])
        s.R = {}
        s.G = {}
        s.O = {}
        h = s.sk.h[BONES["root"]] if "root" in BONES else s.sk.h[0]
        A = euler(turn, lean, side)
        s.root = (A, h - A @ h + np.asarray(root, "f8"))
        s.dirty = True

    def go(s):
        s.g, s.o = s.sk.fk(s.R, s.root)
        return s

    def at(s, b):
        """Где сейчас сустав b (пол z = 0)."""
        s.go()
        i = BONES[b]
        return s.g[i] @ s.sk.h[i] + s.o[i] - s.low

    def put(s, b, G):
        """Кость b глобально повёрнута как G."""
        i = BONES[b]
        s.go()
        p = PAR[i]
        s.R[i] = (s.g[p] if p >= 0 else s.root[0]).T @ G

    def add(s, b, r):
        i = BONES[b]
        s.R[i] = s.R.get(i, np.eye(3)) @ r

    def spine(s, lean=0, side=0, turn=0):
        """Спина: наклон вперёд, вбок, поворот — разложены по позвонкам."""
        for b, k in (("spine05", 0.12), ("spine04", 0.22), ("spine03", 0.26), ("spine02", 0.22), ("spine01", 0.18)):
            s.add(b, euler(turn * k, lean * k, side * k))
        return s

    def head(s, yaw=0, pitch=0, roll=0):
        for b, k in (("neck01", 0.2), ("neck02", 0.2), ("neck03", 0.15), ("head", 0.45)):
            s.add(b, euler(yaw * k, pitch * k, roll * k))
        return s

    def look(s, p, k=1.0, roll=0):
        """Повернуть голову к точке p."""
        e = s.at("head") + s.g[BONES["head"]] @ np.array([0, 0.09, 0.075])
        d = s.g[BONES["spine01"]].T @ (np.asarray(p, "f8") - e)
        yaw = np.degrees(np.arctan2(-d[0], d[1]))
        pit = -np.degrees(np.arctan2(d[2], np.hypot(d[0], d[1])))
        return s.head(np.clip(yaw, -75, 75) * k, np.clip(pit, -40, 45) * k, roll)

    def arm(s, q, w, el=(0, -1, -0.6), hand="relax", dir_=None, palm=None, cl=None, tw=0.5):
        """Рука q ('L'/'R'): кисть в точку w, локоть тянется к el; dir_ — куда смотрят пальцы, palm — куда смотрит ладонь."""
        sg = SIDE[q]
        n = lambda b: b + "." + q
        sk = s.sk
        T = np.asarray(w, "f8") + s.low
        S0, E0, W0 = (sk.h[BONES[n(b)]] for b in ("upperarm01", "lowerarm01", "wrist"))
        # ключица помогает поднятой руке
        s.go()
        i = BONES[n("clavicle")]
        S = s.g[BONES[n("upperarm01")]] @ S0 + s.o[BONES[n("upperarm01")]]
        up = unit(s.g[BONES["spine01"]].T @ (T - S))
        a = np.clip((up[2] + 0.35) * 24, 0, 26) if cl is None else cl
        f = np.clip(up[1] * 9, -4, 9)
        s.R[i] = rot([0, 1, 0], -a * sg) @ rot([0, 0, 1], f * sg)
        s.go()
        j = BONES[n("upperarm01")]
        S = s.g[PAR[j]] @ S0 + s.o[PAR[j]]
        l1, l2 = np.linalg.norm(E0 - S0), np.linalg.norm(W0 - E0)
        pole = np.asarray(el, "f8") * [sg if False else 1, 1, 1]
        E, T = two(S, T, l1, l2, pole)
        bend0 = np.array([0, 1.0, 0.12])  # куда идёт предплечье при сгибе в исходной позе
        b1 = (T - E) - unit(E - S) * ((T - E) @ unit(E - S))
        if np.linalg.norm(b1) < 1e-4:
            b1 = -(pole - unit(E - S) * (pole @ unit(E - S)))
        Gu = frame(E - S, b1) @ frame(E0 - S0, bend0).T
        # скручивание плеча делим между двумя костями
        Gs = between(s.g[PAR[j]] @ (E0 - S0), E - S) @ s.g[PAR[j]]
        d = unit(E - S)
        Q = Gu @ Gs.T
        an = np.arctan2(np.dot(d, [Q[2, 1] - Q[1, 2], Q[0, 2] - Q[2, 0], Q[1, 0] - Q[0, 1]]) / 2, (np.trace(Q) - 1) / 2)
        s.put(n("upperarm01"), rot(d, np.degrees(an) * tw) @ Gs)
        s.put(n("upperarm02"), Gu)
        Gf = frame(T - E, -(S - E)) @ frame(W0 - E0, bend0).T if False else None
        hinge = np.cross(unit(E - S), unit(b1))
        fd = unit(T - E)
        Gf = np.stack([fd, np.cross(hinge, fd), hinge], 1) @ np.stack([unit(W0 - E0), unit(np.cross(s._h0(q), unit(W0 - E0))), s._h0(q)], 1).T
        u, _, vt = np.linalg.svd(Gf)
        Gf = u @ vt
        s.put(n("lowerarm01"), Gf)
        # кисть
        d0, p0 = s.hand0(q)
        if dir_ is None and palm is None:
            H = Gf
        else:
            D = unit(dir_) if dir_ is not None else fd
            P_ = np.asarray(palm if palm is not None else Gf @ p0, "f8")
            H = frame(D, P_) @ frame(d0, p0).T
        Q = H @ Gf.T
        an = np.degrees(np.arctan2(np.dot(fd, [Q[2, 1] - Q[1, 2], Q[0, 2] - Q[2, 0], Q[1, 0] - Q[0, 1]]) / 2, (np.trace(Q) - 1) / 2))
        s.put(n("lowerarm02"), rot(fd, an * 0.55) @ Gf)
        s.put(n("wrist"), H)
        s.fingers(q, hand)
        return s

    def _h0(s, q):
        S0, E0 = (s.sk.h[BONES[b + "." + q]] for b in ("upperarm01", "lowerarm01"))
        return unit(np.cross(unit(E0 - S0), [0, 1.0, 0.12]))

    def hand0(s, q):
        """Направление пальцев и ладони в исходной позе."""
        h = s.sk.h
        w, i, k = h[BONES["wrist." + q]], h[BONES["finger2-1." + q]], h[BONES["finger5-1." + q]]
        m = h[BONES["finger3-1." + q]]
        d = unit(m - w)
        n = np.cross(i - w, k - w) * SIDE[q]
        return d, unit(n)

    def fingers(s, q, shape):
        F = FING[shape] if isinstance(shape, str) else shape
        d, p = s.hand0(q)
        ax = np.cross(d, p)  # сгиб к ладони
        h, t = s.sk.h, s.sk.t
        for f in range(1, 6):
            for j in range(1, 4):
                b = f"finger{f}-{j}.{q}"
                a = F[f - 1][j - 1]
                if f == 1:
                    dd = unit(t[BONES[b]] - h[BONES[b]])
                    if j == 1:
                        r = rot(d, -a * SIDE[q] * 0.0) @ rot(unit(np.cross(dd, p)), a)
                    else:
                        c = unit(np.cross(dd, unit(h[BONES["finger4-1." + q]] - h[BONES["finger1-1." + q]])))
                        r = rot(c, a)
                else:
                    dd = unit(t[BONES[b]] - h[BONES[b]])
                    r = rot(unit(np.cross(dd, p)), a)
                    if j == 1 and F[5]:
                        r = rot(p, (3.5 - f) * F[5] * SIDE[q]) @ r
                s.R[BONES[b]] = r
        return s

    def leg(s, q, foot=None, knee=(0, 1, 0), turn=0.0, pitch=0.0):
        """Нога: щиколотка в точку foot (по умолчанию — где стояла), колено тянется к knee; turn — носок наружу, pitch — носок вниз."""
        sg = SIDE[q]
        n = lambda b: b + "." + q
        sk = s.sk
        S0, E0, W0 = (sk.h[BONES[n(b)]] for b in ("upperleg01", "lowerleg01", "foot"))
        T = W0 if foot is None else np.asarray(foot, "f8") + s.low
        s.go()
        j = BONES[n("upperleg01")]
        S = s.g[PAR[j]] @ S0 + s.o[PAR[j]]
        l1, l2 = np.linalg.norm(E0 - S0), np.linalg.norm(W0 - E0)
        E, T = two(S, T, l1, l2, knee)
        f0 = np.array([0, 1.0, 0])
        kd = np.asarray(knee, "f8")
        Gu = frame(E - S, kd) @ frame(E0 - S0, f0).T
        Gl = frame(T - E, kd - 0.0) @ frame(W0 - E0, f0).T
        s.put(n("upperleg01"), Gu)
        s.put(n("lowerleg01"), Gl)
        k = kd * [1, 1, 0]
        yaw = np.degrees(np.arctan2(-k[0], k[1])) if np.linalg.norm(k) > 1e-3 else 0.0
        s.put(n("foot"), rot([0, 0, 1], yaw - turn * sg) @ rot([1, 0, 0], -pitch))
        return s

    def toes(s, q, a):
        for f in range(1, 6):
            b = f"toe{f}-1.{q}"
            if b in BONES:
                s.R[BONES[b]] = rot([1, 0, 0], a)
        return s

    def out(s):
        return dict(R=s.R, root=s.root)


def stand(man, L=None, R=None, head=(0, 0, 0), spine=(0, 0, 0), root=(0, 0, 0), turn=0, lean=0, feet=True, gap=0.0):
    """Стоит. L, R — словари для arm() или None (рука вдоль тела)."""
    p = Poza(man, root, turn, lean)
    p.spine(*spine)
    p.head(*head)
    k = man.sk
    H = k.h[BONES["upperarm01.L"]][2] - man.low
    ln = np.linalg.norm(k.h[BONES["lowerarm01.L"]] - k.h[BONES["upperarm01.L"]]) + np.linalg.norm(k.h[BONES["wrist.L"]] - k.h[BONES["lowerarm01.L"]])
    for q, a in (("L", L), ("R", R)):
        sg = SIDE[q]
        if a is None:
            S = p.at("upperarm01." + q)
            G = p.g[BONES["spine01"]]
            a = dict(w=S + G @ np.array([sg * (0.075 + 0.06 * getattr(man, "wide", 0)), 0.055, -ln * 0.975]), el=G @ np.array([sg * 0.5, -1, 0]), hand="relax", dir_=G @ np.array([-sg * 0.02, 0.10, -1]), palm=G @ np.array([-sg, 0.18, 0]))
        p.arm(q, **a)
    if feet:
        for q in "LR":
            f = k.h[BONES["foot." + q]] - [0, 0, man.low]
            f = np.array([f[0] * 0.66 + SIDE[q] * gap, f[1], f[2]])
            p.leg(q, f, knee=(SIDE[q] * 0.14, 1, 0))
    return p
