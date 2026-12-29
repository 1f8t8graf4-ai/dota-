"""Босс из Парижа целиком из форм: прижал заявку, прочёл сумму и сам перевернул табличку на «OUI». Место, хранилище и камера — из p07."""
from p07 import *
import p07, go, kist10, obem11 as Ob, kozha11 as Zh
from obem11 import Obem

kist10.POZY.setdefault("lezh", dict(index=(-1, 7, 9, 5), middle=(0, 2, 11, 6), ring=(1, -2, 13, 7), little=(3, -5, 14, 8), thumb=(-24, 8, 2, 8, 8)))
VZ = LIST[1] + 0.02  # опустил глаза на сумму
SCH = at("босса из") - 0.30  # толкнул табличку
OUI = at("Парижа, и") - 0.16  # встала
p07.VZ, p07.SCH, p07.OUI = VZ, SCH, OUI
SDV = np.array([0.0, 0.045, 0.0])  # грудь впереди оси


def opora(P):
    return np.where((np.abs(P[:, 0]) < Z.DW / 2) & (P[:, 1] < Z.DY0) & (P[:, 1] > Z.DY1), DZ + 0.0012, -9.0)


def boss3(t):
    f = io_(t, SCH - 0.30, SCH - 0.02) * (1 - io_(t, SCH + 0.14, SCH + 0.56))
    ok = io_(t, OUI - 0.05, OUI + 0.14)
    no = (1 - io_(t, LIST[1] - 0.10, LIST[1] + 0.10)) * sin((t - T0) * 2 * pi * 1.7)
    low = io_(t, LIST[1] - 0.10, LIST[1] + 0.14) * (1 - io_(t, SCH - 0.22, SCH - 0.02))
    prz = io_(t, LIST[1] - 0.16, LIST[1] + 0.02)
    otk = io_(t, OUI + 0.10, OUI + 0.62)
    vz = io_(t, OUI - 0.02, OUI + 0.16)  # поднял взгляд на тебя
    nk = np.array([0.004 + 0.008 * no + 0.024 * f - 0.022 * low, -0.215 - 0.060 * low - 0.055 * f + 0.060 * otk, 1.128 - 0.040 * low - 0.022 * f + 0.020 * otk + 0.004 * sin(t * 1.9)]) + SDV
    P = dict(look=0.20 * no + 0.40 * f * (1 - vz), lookY=0.46 * low + 0.32 * f * (1 - vz), open=0.42 * morg(t, LIST[1] - 0.12, OUI + 0.01) + 0.06 * ok, furrow=0.8 * (1 - ok), mouth="smile" if t > OUI + 0.02 else "line", by=-0.60 * ok + 0.3 * low, bi=0.25 * ok, bo=0.45 * ok)
    m = Obem("parizh", nk, P, lean=5 + 5 * low + 5 * f - 3 * otk, roll=-1.4 * low + 2.4 * f, yaw=13 * no + 9 * f * (1 - vz) - 3 * ok, nod=2 + 15 * low + 5 * f * (1 - vz) + 6 * gorb(t, OUI + 0.04, OUI + 0.40), tilt=1.2 - 2.5 * ok + 2 * low)
    A = np.asarray(vlerp((-0.175, -0.555, DZ + 0.045), (-0.235, -0.590, DZ + 0.045), prz)) + np.array([0, 0, 0.030]) * sin(pi * prz)
    m.ruka(-1, A, [("lezh", 1.0)], un(np.asarray(vlerp((0.52, -0.84, -0.11), (0.06, -1.0, -0.11), prz))), (0.03, -0.02, 1.0), DZ, (-1.0, 0.25, -0.40), opora=opora, lech=1.0 if prz in (0, 1) else 0.0)
    # левая: подцепила табличку за верх и толкнула её на себя
    t_ = gorb(t, SCH - 0.06, SCH + 0.16)
    W = np.asarray(vlerp((0.190, -0.560, DZ + 0.045), (0.170, -0.715, DZ + 0.262), f)) + np.array([0, 0.02, 0.05]) * sin(pi * f) + np.array([0, 0.055, -0.030]) * t_
    ps = [("lezh", 1 - f), ("open2", f)] if 0 < f < 1 else [("open2", 1.0)] if f else [("lezh", 1.0)]
    m.ruka(1, W, ps, un(np.asarray(vlerp((-0.55, -0.82, -0.11), (-0.16, -0.93, -0.32 - 0.45 * t_), f))), un(np.asarray(vlerp((0.0, -0.02, 1.0), (0.10, -0.20, 1.0), f))), DZ, vlerp((1.0, 0.25, -0.40), (1.0, 0.10, -0.75), f), opora=opora, lech=1.0 if f == 0 else 0.0)
    return m


def s1(t):
    """Табличка «NON». Заявка подъезжает, босс смотрит на сумму, сам переворачивает — «OUI»."""
    X = Kucha()
    g = 1 - (1 - cl((t - T0 + 0.12) / (LIST[1] - T0 + 0.12))) ** 2.3
    M = T_(*vlerp((-0.56, -2.35, DZ + 0.34), (-0.245, -0.800, DZ), g)) @ R_("z", mix(38, 7, g)) @ R_("x", 22 * (1 - g))
    D = Z.set_(X, ugol(t), 13 * abs(sin(t * 7.5)) * (t < OUI), M)
    v = kam(t)
    tq = kadr(t)
    m = odin(("бо", tq), lambda: boss3(tq))
    pl = Ob.holst(D["pl"])
    pl.L = np.array([-0.54, -0.55, 0.64])
    Ob.holst_kadr(("бо", tq), m)
    m.v_scenu(X)
    Zh.vkl((Ob.MAT["parizh"]["kozha"],), Zh.pyatna(m), (Ob.MAT["parizh"]["kist"],))
    X.light((-0.42, -1.02, 1.62), "ffe2bc", 1.25, 0.95), X.light((0.55, -0.75, 1.45), "ffcf9c", 0.9, 0.30)
    kino.look(vin=0.34, con=0.20, sat=1.08)
    return [gorod7.okno(v, gorod7.parizh(5.0), 7.0, turn=2, zoom=1.0, soft=2.0), Near((pl, X, v, ((0, -0.6, 0.9), 1.7)), line=0.006, key=113)]


Zh.install(go.r5)
s1.build = Z.init
SHOTS = [(s1, *p07.SHOTS[0][1:]), p07.SHOTS[1]]
