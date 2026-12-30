"""Сцена 9 в новом виде: открыл дверь машины, в салоне зажёгся свет; сумка на том же месте → руки берутся за ручки →
замерли: на бирке «ВАДИМУ» → красный стоп-сигнал заливает кадр (дальше на его месте красный нос)."""
from obsch14 import *
import p17, p19, ulitsa11 as Ul, nebo11, u00
from p17 import CX, mashina
from forma import Heap

DUR = VR.DUR["s09"]
Y0 = 40.0
VZ, POD9, STOP9 = 2.72, 3.18, 4.02  # взялся; приподнял; замер
KR9 = 4.66  # загорелся стоп-сигнал
kist10.POZY.setdefault("ruchka14", dict(index=(2, 62, 84, 46), middle=(0, 66, 86, 48), ring=(-2, 68, 86, 48), little=(-4, 70, 84, 46), thumb=(4, 36, 8, 30, 28)))
kist10.POZY.setdefault("shchepot14", dict(index=(-2, 44, 40, 14), middle=(0, 48, 44, 18), ring=(-1, 56, 50, 22), little=(-3, 62, 52, 24), thumb=(-2, 40, 4, 12, 10)))


def init():
    p17.init() if hasattr(p17, "init") else None
    Sa.init(), Ul.init()
    u00.rezhim(0)


def noch(X, t, y, v, sil=1.0):
    """Улица у клуба за задним стеклом: стоим."""
    Ul.town(X), Ul.svet(X, y - 14, 1), Ul.potok(X, t, seed=4, n=14, hole=(CX, y - 14, 26), eye=(CX, y), v0=5.0)


def h1(t):
    init()
    y = Y0
    O = lambda x, dy, z: np.array([CX + x, y + dy, z])
    s, k = 1 - (1 - cl(t / 0.75)) ** 3, io_(t, 0.6, 3.9)
    f = io_(t, STOP9 - 0.12, STOP9 + 0.55)
    sv = 0.10 + 0.90 * io_(t, 0.05, 0.16)  # лампа в потолке от двери
    dz = 0.022 * io_(t, POD9, POD9 + 0.36)
    M0 = T_(0, 0, dz) @ Sa.mesto(-0.034 * 1.08 + 0.006)
    MB = mashina(y) @ M0
    tg = (MB @ Sa.init()["бирка_м"])[:3, 3]
    E = vlerp(vlerp(O(-0.34, -0.16, 1.22), O(0.045, -0.430, 1.130), s), O(0.030, -0.500, 1.085), k)
    A = vlerp(vlerp(O(-0.10, -1.10, 0.90), O(Sa.SX + 0.020, -1.25, 0.640), s), O(Sa.SX + 0.010, -1.25, 0.660), k)
    E, A = vlerp(E, tg + np.array([0.02, 0.46, 0.21]), f), vlerp(A, tg + np.array([0.0, 0, -0.035]), f)
    v = (E, A, mix(mix(50.0, 45.0, k), 37.0, f), mix(-7.0, 0.0, s) + 0.5 * sin(0.9 * t))
    kr = io_(t, KR9, KR9 + 0.16)
    # руки
    tr = 0.0011 * np.array([sin(27 * t), sin(23 * t), sin(31 * t)])
    m = pov(vlerp(E, O(0.030, -0.500, 1.085), f), fwd=(0, -1, 0), dz=-0.17, dy=-0.12)
    h = io_(t, VZ - 0.62, VZ)
    R1 = Kucha()
    if h > 0:
        for sd, x in ((1, 0.120), (-1, -0.120)):  # левая и правая
            P = (MB @ np.array([-x, -0.147, 0.262, 1.0]))[:3]  # ручка: у сумки ось x развёрнута
            P = (MB @ np.array([x * (1 if (MB[:3, 0] @ [1, 0, 0]) * sd * x > 0 else -1), -0.147, 0.262, 1.0]))[:3]
            sx = 1.0 if P[0] > tg[0] else -1.0
            f_ = un(np.array([-0.42 * sx, -0.62, -0.66]))
            b_ = un(np.array([0.45 * sx, -0.62, 0.55]))
            W1 = P - f_ * 0.088 + b_ * 0.030
            W = vlerp(W1 + np.array([0.10 * sx, 0.30, -0.10]), W1, h) + tr
            ps = [("relax", 1 - h), ("ruchka14", h)] if h < 1 else [("ruchka14", 1.0)]
            m.ruka(sd, W, ps, f_, b_, None, (0.75 * sx, 0.35, -0.55))
        m.v_scenu(R1)

    def vesh(X, M):
        kc = 5 * exp(-max(t - POD9, 0) * 2.2) * sin(max(t - POD9, 0) * 9) if t > POD9 else 0.0
        Sa.sumka(X, M @ M0, birka=T_(0, 0.060, 0) @ R_("z", kc) @ T_(0, -0.060, 0))
        X.light(tuple(O(0.10, -0.62, 1.30)), "ffdca8", 1.25, 0.72 * sv), X.light(tuple(O(-0.55, -0.9, 1.0)), "7ca4ff", 0.9, 0.55), X.light(tuple(O(0.45, -1.0, 1.05)), "ff3a6c", 0.9, 0.35 * (1 - kr))
        if kr > 0:
            X.light(tuple(O(0.0, -0.75, 1.00)), "ff2018", 1.6, 1.7 * kr)

    kino.look(vin=0.38, con=0.16, sat=1.06, bloom=0.14)
    X = Heap()
    noch(X, t, y, v)
    L = [go.Far((Ul.init()["pl"], X, v, ((CX, y - 10, 2), 22.0)), soft=5.0), lambda c: p17.steklo_szadi(c, v, y, t, 0.4), p17.zad_(t, v, vesh, 1.08, 191, y=y)]
    if h > 0:
        R1.light(tuple(O(0.10, -0.55, 1.35)), "ffdca8", 1.1, 0.9 * sv), R1.light(tuple(O(-0.5, -0.7, 1.05)), "7ca4ff", 0.9, 0.5)
        if kr > 0:
            R1.light(tuple(O(0.0, -0.75, 1.00)), "ff2018", 1.6, 2.0 * kr)
        L.append(v_sloy(Sa.init()["pl"], R1, v, (tuple(tg), 0.8), 192))
    return L


h1.build = init
SHOTS = [(h1, 0.0, None)]
TITLES = []
KX, KY = 540, 800  # здесь же в сцене 10 появится нос


def top(c, t):
    if t < 0.10:
        c.drawPaint(pt("04040c", 1 - t / 0.10))
    k = in_(t, KR9 + 0.10, DUR, 1.7)
    if t > KR9:
        a = io_(t, KR9, KR9 + 0.12)
        c.drawPaint(pt("ff1c14", 0.10 * a + 0.30 * k))
        r = 60 + 1500 * k ** 1.6
        c.drawCircle(KX, KY, r, pt(sh=skia.GradientShader.MakeRadial(skia.Point(KX, KY), r, [C("ff5040", 0.95 * k), C("d8201c", 0.95 * k), C("b01010", 0.0)], [0, 0.55, 1])))
