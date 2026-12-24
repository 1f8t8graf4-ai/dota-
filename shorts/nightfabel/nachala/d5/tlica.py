"""Проба лиц: четыре новых человека в ряд."""
import veshi5 as V5
from veshi5 import *
from kab import _K
import geroi as G
from lyudi import stoit
from go import Far, Near

V5.EXTRA5.append(lambda tx: [G.drawings(tx, w) for w in ("misha", "yulia", "mister", "lady")])
Q = [("misha", "white", "half", "shutM"), ("misha", "white", "half2", "sick2M"), ("yulia", "must", "calm", "smileM"), ("yulia", "must", "sly", "shoutM"), ("mister", "navy", "calm", "shutM"), ("mister", "navy", "shut", "yellM"), ("lady", "navy", "calm", "shutM"), ("lady", "navy", "wide", "yellM")]


def s(t):
    i = int(t + 1e-6)
    w, su, e, m = Q[i]
    tx = V5.atlas()
    pl = kab.place((-0.55, -0.60, 0.58))
    X = Heap()
    M = T_(0, 0, 0) @ R_("z", 180)
    if w in ("mister", "lady"):
        H_ = M @ T_(0, 0.09, 1.676) @ R_("z", 180)
        X.add(G.L.head(tx, w, e, m, 6.0 if m == "yellM" else 0.0), H_)
    else:
        U, H_ = stoit(X, tx, M, w, su, (), eyes=e, mouth=m, jaw=6.0 if m == "shoutM" else 0.0, leg=False, shape=dict(puff=1.0) if m == "sick2M" else None, hk=G.HKJ if w == "yulia" else 1.0)
        if w == "yulia":
            X.add(G.locks(), H_ @ S_(*G.HKJ))
    v = ((0.05, -0.95, 1.66), (0, 0, 1.62), 30, 0.0)
    return pl, X, v, ((0, 0, 1.6), 0.8), None


SHOTS, TITLES, DUR = [(s, 0.0, None)], [], 9.0
