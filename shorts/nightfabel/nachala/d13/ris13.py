"""Вадим первой части для Blender: рисованное лицо на объёмной голове, рисунок крупный и с нарисованным светом.
    bash py.sh ris13.py выход.npz [грусть 0…1] [рот 0…1] [открыт]"""
from vygr import *

Ob.HT, Ob.TT = 12.0, 40.0
Ob.HW, Ob.HH = int((Ob.HB[2] - Ob.HB[0]) * Ob.HT), int((Ob.HB[3] - Ob.HB[1]) * Ob.HT)
Ob.TW, Ob.TH = int((Ob.TB[2] - Ob.TB[0]) * Ob.TT), int((Ob.TB[3] - Ob.TB[1]) * Ob.TT)
Ob.TOX = -(-Ob.HW // 64) * 64
_r = Ob._Rovno.__init__


def _svet(s, who, kk=0.92, kt=0.75):  # нарисованный свет оставить почти весь: так лицо выглядело в первой части
    _r(s, who, kk, kt)


Ob._Rovno.__init__ = _svet
_u = Ob._uho


def _uho(sd):  # ухо прижато к голове и попадает ровно под нарисованное
    V = _u(sd).copy()
    V[..., 0] = sd * (np.abs(V[..., 0]) - 80) * 0.90 + sd * 70.5
    V[..., 1] = 11 + (V[..., 1] - 14) * 0.90
    V[..., 2] *= 0.7
    return V


Ob._uho = _uho


# хват найден в hvat13.py: фаланги лежат на стекле (заход не больше 0,5 мм), большой палец прижимает с другой стороны
import kist10

kist10.POZY["стакан2"] = dict(index=(1.7, 25.4, 7.0, 14.2), middle=(3.1, 29.7, 9.4, 13.4), ring=(-0.7, 25.3, 5.6, 12.9), little=(-1.0, 14.3, 4.0, 2.0), thumb=(27.4, 86.9, -6.0, -5.0, 8.9))
UG, LOK = float(os.environ.get("UG", -12)), (-0.80, 0.85, -0.45)


def hvat_mir(ug, df=0.088, db=0.064, hw=0.050):
    """Ладонь лежит на стекле; ug — насколько она повёрнута вокруг стакана к зрителю, градусы."""
    a = math.radians(ug)
    f = un(np.array([-math.sin(a), -math.cos(a), -0.04]))
    b = un(np.array([f[1], -f[0], 0.06]))
    b = un(b - f * (b @ f))
    return f, b, np.array([f01.SG[0], f01.SG[1], f01.ZT + hw]) - f * df + b * db


def vadim_r(grust=1.0, rot=0.0, o=0.44, yaw=0, nod=-1, tilt=0.0, lean=9, look=0.02, lookY=0.05):
    f01.init()
    nk = np.array([0.035, 0.520, 5.360])
    P = dict(look=look, lookY=lookY, open=o, mouth="flat" if grust else "line", tag=0, talk=rot, bi=-0.62 * grust, bo=0.38 * grust, by=-0.06)
    m = Obem("vadim", nk, P, lean=lean, roll=0.0, yaw=yaw, nod=nod, tilt=tilt, L=(-0.55, -0.40, 0.73))
    f, b, W = hvat_mir(UG)
    m.ruka(-1, W, [("стакан2", 1.0)], f, b, None, LOK)
    m.ruka(1, (0.330, 0.330, f01.FL + 0.60), [("relax", 1.0)], un(np.array([-0.45, -0.80, -0.40])), un(np.array([0.30, -0.30, 0.90])), None, (0.85, 0.50, -0.40))
    q = m.arms[0]
    print("запястье согнуто на", round(math.degrees(math.acos(np.clip(un(q["W"] - q["E"]) @ f, -1, 1)))), "локоть", (q["E"] - [0, 0, f01.FL]).round(2))
    return m


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[2:]]
    vykl(vadim_r(*a), sys.argv[1])
