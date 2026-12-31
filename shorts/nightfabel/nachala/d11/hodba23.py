"""Обычная походка со спины (30.12). Прежняя фигура шла бегом, замедленным до шага: руки врозь, ноги циркулем — выходил пингвин.
Здесь шаг человека по углам: пятка, вся стопа, носок; колено гнётся в переносе; руки висят у тела и качаются навстречу ногам."""
from begun11 import *
from begun11 import _S as _s0
from scipy.interpolate import CubicSpline

F_ = [0, 0.08, 0.20, 0.40, 0.50, 0.60, 0.72, 0.85, 0.95, 1.0]
BD_ = CubicSpline(F_, [23, 20, 11, -7, -12, -9, 8, 24, 26, 23], bc_type="periodic")
KL_ = CubicSpline(F_, [4, 13, 12, 4, 9, 34, 60, 38, 7, 4], bc_type="periodic")
NS_ = CubicSpline(F_, [-18, -3, 0, 3, 17, 44, 46, 6, -17, -18], bc_type="periodic")
SHAG = 1.36  # метров за цикл из двух шагов


TEMN = Ob.mat2("4a3230", "33211f", "1c1216", "0e090c", "8c6654", "2c1c1a", hard=0, hiw=0.18, line=0.3, tex=1)


class Hodba(Begun3):
    def __init__(s, p, ph, szadi=True, P=None, plechi=0.0):
        s.szadi = szadi
        J = []
        for i, sd in enumerate((-1, 1)):
            u = (ph + 0.5 * i) % 1.0
            h = np.array([sd * 0.088, 0, 0])
            kn = h + napr(sd, float(BD_(u)), 1.0) * VPER * BED
            g_ = napr(sd, float(BD_(u)) - float(KL_(u)), -1.0) * VPER
            a = kn + g_ * GOL
            e = rad_(float(NS_(u)))
            f = un(np.array([sd * 0.13, cos(e), -sin(e)]))
            niz = min((a + g_ * 0.03 + f * t)[2] - q for t, q in ((-0.05, 0.030), (0.13, 0.042), (0.19, 0.020)))
            J.append([sd, h, kn, a, f, g_, niz])
        k = math.cos(2 * pi * (ph + 0.20))  # таз над опорной ногой
        T = np.array([p[0] - 0.016 * k, p[1], -min(j[6] for j in J)])
        s.nogi = [(sd, h + T, kn + T, a + T, f, g_) for sd, h, kn, a, f, g_, _ in J]
        s.T = T
        lean, roll = 3.0 + plechi, 1.3 * k
        nk = T + np.array([0, 0, 1]) * 0
        m = Obem("vadim", (0, 0, 0), {**dict(ty=68.5), **(P or {})}, fwd=(0, 1, 0), lean=lean, roll=roll, yaw=0, nod=-0.5 * lean + 3, tilt=-0.7 * roll)
        nk = T + m.up * (TAZ * U * 0.978) + np.array([0, 0.015, 0])
        s.m = m = Obem("vadim", nk, m.P, fwd=(0, 1, 0), lean=lean, roll=roll, yaw=0, nod=-0.5 * lean + 3, tilt=-0.7 * roll)
        for i, sd in enumerate((-1, 1)):
            sO = -sd
            S = m.at(sO * (20.3 * Ob.K10.MK["vadim"]["w"] + 0.9 - 0.0595 / U), 6.7 + 0.0595 / U, 0.6)
            mah = -20.0 * math.cos(2 * pi * (ph + 0.5 * i) - 0.25)  # навстречу своей ноге
            th = 3 + mah
            u_, f_ = un(napr(sd, th, 8) * VPER), un(napr(sd, th + 13 + 0.45 * max(0.0, mah), 3) * VPER)
            E = S + u_ * LU * U
            W3 = E + f_ * LF * U
            m.ruka(sO, W3, [("relax", 1.0)], un(f_ + np.array([-0.04 * sd, 0.05, 0])), un(np.array([0.95 * sd, 0.25, 0.0])), None, E - (S + W3) / 2, h=0.93)
        s._heap()
        for i, G_ in enumerate(s.X.G):  # это Макс: волосы его, тёмные, а не русые Вадима
            G_ = np.asarray(G_)
            v_ = G_ == Ob.MAT["vadim"]["volos"]
            if v_.any() and len(v_) == len(s.X.T[i]):  # и без нарисованного русого листа
                T_h = np.asarray(s.X.T[i]) - 0
                U_ = np.array(s.X.U[i], copy=True)
                b = T_h.min() if len(T_h) and T_h.max() >= len(U_) else 0
                q = np.zeros(len(U_), bool)
                q[np.unique(T_h[v_] - b)] = True
                q[np.unique(T_h[~v_] - b)] = False
                U_[q] = -1.0
                s.X.U[i] = U_
                s.X.G[i] = np.where(v_, TEMN, G_)
