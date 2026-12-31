from obsch14 import *
import tolpa16 as TT
def init(): TT.mesto18()
def k0(t):
    pl = TT.mesto18()
    X = Kucha()
    i = int(t) 
    for j in range(4):
        X.add(TT.chel((4 * i + j) % 7), T_(-0.9 + 0.6 * j, 0, 0))
    X.add(TT.plakat3(i % 4), T_(-0.3, 0.262, 1.335))
    X.light((-1, -1.5, 2.2), "ffd8b0", 3, 0.6), X.light((1.2, 0.8, 1.9), "ff4c58", 2, 0.8)
    v = (np.array([0, -4.2, 1.45]), np.array([0, 0, 1.15]), 26.0, 0)
    return [lambda c: c.drawPaint(pt("1c2048")), Near((pl, X, v, ((0, 0, 1), 1.2)), line=0.006, key=990)]
k0.build = init
DUR, SHOTS, TITLES = 6.0, [(k0, 0.0, None)], []
top = lambda c, t: None
