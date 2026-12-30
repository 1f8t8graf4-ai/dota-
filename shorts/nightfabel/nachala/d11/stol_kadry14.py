"""Кадры-перебивки за столом (30.12): герои не стоят в кадре подряд. Твоя рука сжала стакан и дрожит → его рука спокойно крутит стакан, за ней бутылка →
этикетка «Старый друг» вплотную. Плюс растяжка старых кадров под новую речь: po(кадр, карта)."""
from vid14 import *
import vid14, u04, u05
from u05 import *
from u01 import _U, _D
from vid14 import _S

POD = vid14.POD
BUTYL = np.array([-0.205, 0.120])


def karta(P):
    """Ломаная: P — [(новое время, время в старой сцене), …]."""
    a, b = np.array(P, "f8").T
    return lambda t: float(np.interp(t, a, b)) if t <= a[-1] else float(b[-1] + (t - a[-1]))


def po(f, K):
    g = lambda t: f(K(t))
    g.build, g.__name__ = f.build, getattr(f, "__name__", "k")
    return g


def _ruka(kto, Mg, t):
    """Рука на стакане, стоящем в Mg: у «ты» та же хватка, повёрнутая к тебе."""
    m = Obem(kto, np.array([0.080, 0.400, 5.330]), dict(open=0.4), lean=24, L=(-0.45, -0.62, 0.64)) if kto == "vadim" else Obem("ty", np.array([0.02, -0.95, 5.33]), dict(open=0.4), fwd=(0, 1, 0), lean=16)
    m.tolko = kto != "vadim"
    fk, b, W = hvat()
    D_ = Mg @ (np.eye(4) if kto == "vadim" else R_("z", 180)) @ T_(-SG[0], -SG[1], -ZT)
    m.ruka(-1, (D_ @ np.r_[W, 1])[:3], [("стакан2", 1.0)], D_[:3, :3] @ fk, D_[:3, :3] @ b, None, (-0.42, 0.60, -0.55) if kto == "vadim" else (0.70, -0.30, -0.55))
    return m


def kadr(t, v, kto, stakany, sv=(-0.215, -0.100), but=None, kad=None, teplo=0.65, mut=7.0, nm="пер"):
    """stakany — [(матрица, колебание (2,), лёд, под)], первый в руке kto (None — рук нет)."""
    init14()
    tq = tq_(t)
    m = odin((nm, tq), lambda: _ruka(kto, stakany[0][0], tq)) if kto else None
    pl = Ob.holst(_D["пл"])
    pl.L, pl.tn = np.array((-0.45, -0.62, 0.64)), np.array([0.94, 0.86, 0.90, 1.0, 0.5])
    if m is not None:
        if kto == "vadim":
            Ob.holst_kadr((nm, math.floor(t * 30 + 1e-6)), m)
        Zh.vkl((), (), (Ob.MAT[kto]["kist"],))
    c_ = ((0.0, 0.0, 5.0), 0.90)
    X = Kucha()
    X.add(_S["стол14"]).add(_S["зал14"])
    if m is not None:
        m.v_scenu(X)
    lampy14(X, t)
    for M, *_ in stakany:
        X.add(_S["подставка14"], T_(M[0, 3], M[1, 3], ZT))
    J = ZH.init()
    W_ = svecha(Kucha(), t, *sv)
    if but is not None:
        W_.add(J["бутылка"], T_(*but[:2], ZT) @ R_("z", but[2]))
    lampy14(W_, t)
    X.light((sv[0], sv[1] - 0.01, ZT + 0.085), "ff9a4c", 0.46, teplo), W_.light((-0.45, -0.55, ZT + 0.42), "ffe0b4", 0.9, 0.55)
    kino.look(vin=0.36, con=0.18, sat=1.06, bloom=0.12)
    H_ = Heap()
    K13.zal(H_, t, v[0])
    L = [vid13._Far((K13._R["pl"], H_, v, ((0, 14, 2), 16.0)), soft=mut, dim=0.62, over=luchi14(v, t)), Near((pl, X, v, c_), line=0.006, key=431), Near((J["пл"], W_, v, c_), line=0.004, key=432)]
    for i, (M, kol, led, pod) in enumerate(stakany):
        q = (pl, pered(m, M[:3, 3], cam(v).E), v, c_) if m is not None and i == 0 else pusto(pl, v, c_)
        s = Stakan14(v, M, tq, q, np.asarray(kol, "f8"), line=0, key=433 + i)
        s.led, s.pod = led, pod
        L.append(s)
    return L


def ispug(t, a, b):
    """«Ты пугаешься»: твоя рука стиснула стакан, виски дрожит кругами, пламя свечи дёрнулось."""
    n, k = t - a, cl((t - a) / (b - a))
    d = 0.0011 * io_(n, 0.05, 0.2) * np.array([sin(61 * t), sin(53 * t + 1)])
    M = T_(S2[0] + d[0], S2[1] + d[1], ZT + POD + 0.0004)
    kol = (0.10 * exp(-1.2 * n) + 0.03) * np.array([sin(31 * n), sin(27 * n + 0.8)])
    v = (np.array([-0.215 + 0.030 * k, -0.690 + 0.030 * k, ZT + 0.300 - 0.035 * k]) + 0.0012 * np.array([sin(44 * t), 0, sin(51 * t)]), np.array([S2[0] - 0.012, S2[1] + 0.030, ZT + 0.040]), 23.5 - 3.0 * k, -3.0 + 2.0 * k)
    return kadr(t, v, "ty", [(M, kol, 1, POD)], sv=(-0.115 , -0.075), but=(-0.13, 0.16, 8), nm="исп")


def spokoen(t, a, b):
    """«А он спокойно отвечает»: его рука лениво крутит стакан, лёд идёт по кругу; за рукой бутылка."""
    n, k = t - a, cl((t - a) / (b - a))
    u = 2 * pi * 0.85 * n
    M = T_(SG[0] + 0.004 * cos(u), SG[1] + 0.004 * sin(u), ZT + 0.0006)
    v = (np.array([-0.330 + 0.030 * k, -0.560 + 0.020 * k, ZT + 0.185 - 0.010 * k]), np.array([SG[0] - 0.012, SG[1] + 0.020, ZT + 0.062]), 25.5 - 1.6 * k, 1.5 - 1.5 * k)
    return kadr(t, v, "vadim", [(M, 0.13 * np.array([cos(u), sin(u)]), 0, 0.0)], sv=(-0.285, 0.020), but=(0.155, 0.175, 30), nm="спк")


def drug(t, a, b):
    """«И предлагает»: этикетка «Старый друг» вплотную, по стеклу ползёт блик."""
    k = cl((t - a) / (b - a))
    P = np.array([0.02, -0.06, ZT])
    v = (P + np.array([0.085 - 0.060 * k, -0.330 + 0.035 * k, 0.150 - 0.012 * k]), P + np.array([0.0, 0.0, 0.112]), 27.0 - 2.0 * k, 3.0 - 3.0 * k)
    return kadr(t, v, None, [(T_(P[0] + 0.105, P[1] + 0.050, ZT + 0.0006), 0.05 * np.array([cos(5 * t), sin(5 * t)]), 0, 0.0)], sv=(P[0] - 0.110, P[1] + 0.030), but=(P[0], P[1], -4), nm="друг")
