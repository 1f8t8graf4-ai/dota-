from obsch14 import *
import bolnitsa14, bolnitsa11 as BO, s10n as N, yulya11 as YU, yulya14 as YU14, s10_kadry as KD, lico16
V = [dict(by=-0.18, bi=-0.18, bo=0.06, wi=0.35, open=0.47), dict(by=-0.05, bi=-0.45, bo=0.0, wi=0.35, open=0.50), dict(by=0.10, bi=-0.30, bo=0.10, wi=0.6, open=0.52), dict(by=0.0, bi=-0.60, bo=0.20, wi=0.9, open=0.50)]


def init():
    bolnitsa14.init()


def k0(t):
    init()
    m = Obem("yulya", np.array([0.02, 0.60, 1.40]), dict(look=0.0, lookY=0.02, mouth="ulyb", browUp=0.0, **V[int(t)]), lean=3, roll=-1.5, yaw=7, nod=-1, tilt=-6, k=0.94, L=(-0.70, -0.55, 0.46))
    X = Kucha()
    m.v_scenu(X), YU.pryadi(X, m, t), YU14.nadet(m, BO._Q["tx"], X)
    KD.svet_u(X)
    v = (np.array([0.05, -0.62, 1.45]), np.array([0.030, 0.60, 1.45]), 15.5, 0)
    return [KD.fon_u(v, 2.6), BO.sl(BO._Q["лицо день"], X, v, m, ("юля10а", t), ((0, 0.6, 1.3), 0.6), key=861)]


k0.build = init
DUR, SHOTS, TITLES = 6.0, [(k0, 0.0, None)], []
top = lambda c, t: None
