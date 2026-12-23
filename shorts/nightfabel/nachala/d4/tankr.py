"""Танк из ../../podpis3d в новом просчёте: те же вещи, движение, дым и свет. Время танка и время домика можно разделить."""
from lib import *
import base as Bs, tank

R = tank.run()
_T = {}
ARMS = (Bs.ARM, Bs.ARMD, Bs.ARMS)
HOUSE = tuple({Bs.WALLM, Bs.ROOFM, Bs.TRIM, Bs.BRICK, Bs.GRASS, Bs.LEAF, Bs.PINK, Bs.SKINM, Bs.NAILM, Bs.CUFF, Bs.SUIT, Bs.TEALM, Bs.RED})


def init():
    if _T:
        return _T
    S_, P = R.parts()
    pl = Place(S_["TX"], S_["GT"], S_["gt"], S_["SK"], S_["sk"], L=R.L)
    pl.sl = np.zeros(4096, "u1")
    for i, q in enumerate(S_["FL"]):
        pl.sl[i] = 1 if q[5] > 0 else 0
    pl.soot = np.zeros(4)
    _T.update(S=S_, P=P, pl=pl)
    return _T


class Pile:
    """То же, что Heap, но сетка уже сложена."""

    def __init__(s, P, N, S_, B=(), K=(), extra=()):
        T, G, U = S_["T"], S_["G"], S_["U"]
        if len(extra):
            h = Heap()
            for g, M in extra:
                h.add(g, M)
            q = h.done()
            P, N, T, G, U = np.concatenate([P, q[0]]), np.concatenate([N, q[1]]), np.concatenate([T, q[2] + len(P)]).astype("i4"), np.concatenate([G, q[3]]).astype("i4"), np.concatenate([U, q[4]])
        s.X, s.B, s.K, s.LT = (P, N, T, G, U), list(B), list(K), []

    def ball(s, m, p, r, c=None):
        s.B.append((*p, r, *(p if c is None else c)))
        s.K.append(m)

    def done(s):
        return s.X


def cam(f):
    """Прежняя камера в кадре f: глаз, цель, угол, крен."""
    old = R.camera.__globals__["View"]
    R.camera.__globals__["View"] = lambda E, at_, fov, a, b, ro: (E, at_, fov, ro)
    try:
        return R.camera(f, 0, 0)
    finally:
        R.camera.__globals__["View"] = old


def scene(f, house=None, view=None, smoke=True, extra=()):
    """f — прежний кадр. extra — ещё вещи [(сетка, матрица)] общими красками. house = (матрица домика, матрица руки, пальцы 0…1) — если домик ведёт не прежняя сцена."""
    d = init()
    a, b = R.house_m, R.hand_m
    if house is not None:
        M, Mh, k = house
        p = (M @ [0, 0, 0, 1])[:3]
        R.house_m, R.hand_m = (lambda _: (M, p, 0.0)), (lambda _: (Mh, k))
    try:
        V, N, mz, dr, lamp, so = R.pose(f)
    finally:
        R.house_m, R.hand_m = a, b
    B, K = R.smoke(f, mz, dr) if smoke else ([], [])
    pl = Place.__new__(Place)
    pl.__dict__.update(d["pl"].__dict__)
    pl.soot = np.array(so, "f8")
    late = f >= R.CUTF
    v = cam(f) if view is None else view

    def over(c, view_, k_):
        c.save()
        c.scale(1 / k_, 1 / k_)
        R.over(c, f, view_, mz, view_.W)
        c.restore()

    return pl, Pile(V, N, d["S"], B, K, extra), v, ((-6.0, -0.5, 0) if late else (-2.5, -1.5, 0), 14.0), lamp, over
