"""Чистое 3D «Подпись»: те же места, что в миксе ma.py, но рука с пером и люди в отделе объёмные."""
import ma
from ma import *
import figura as F

_V = {}


def penhand():
    """Рука с пером: сетка CC0, рукав и перо; остриё в нуле. 1 = 3 см."""
    if "pen" in _V:
        return _V["pen"]
    import base as Bs, hands as Hn

    q = Hn.D["poses"]["pen"]["pen"]
    p, d = np.array(q["p"]), un(np.array(q["d"]))
    m, _, _ = Hn.base("pen")

    class Near:  # манжета ближе к кисти, иначе рукав остаётся за краем кадра
        def add(_, v, t, k_):
            v = np.array(v, "f8") * [1.06, 1, 1.06]
            v[:, 1] += 0.026
            m.add(v, t, k_)

    Hn.sleeve(Near(), 10, Hn.NAVY, Hn.WHITE, L=0.50, wide=0.030)
    Hn.pen_mesh(m, {})
    v, n, t, g = m.done()
    G = np.select([g == 0, g < 6, g == 10, g == 11, g == 20, g >= 21], [Bs.SKINM, Bs.NAILM, Bs.CUFF, Bs.SUIT, PGOLD, PINK], PGOLD)
    O = np.select([g == 0, g < 6, g == 10, g == 11, g == 20, g == 21], [50, 51, 52, 53, 54, 55], 56)
    # как у рисованной кисти: пальцы влево от нас и вниз, рукав к нам справа
    y, z = un(np.array([-0.60, 0.72, -0.34])), np.array([0.42, 0.02, 0.90])
    z = un(z - y * (z @ y))
    R = R_("z", 22)[:3, :3] @ np.stack([np.cross(y, z), y, z], 1)
    k = 33.3 * 0.86
    _V["pen"] = dict(V=((v - p) * k) @ R.T, N=n @ R.T, U=np.full((len(v), 2), -1.0), T=t, G=G, O=O)
    return _V["pen"]


PGOLD = mat2("ffe08c", "e0a63c", "8f5a26", "35200f", "fffbe0", "ffbf5a", hard=0, hiw=1.0)
PINK = mat2("4b526b", "262a3d", "12131f", "080910", "cdd8f5", "5e6d9c", hard=0, hiw=1.0)


ma.INK = [(0.0, 0.10), (0.33, 0.66), (0.84, 0.66), (Q["подпись"] + 0.36, 1.0)]  # расписалась — удар печати — росчерк
ma.STX = -0.42


def s1(t):
    pl, X, cam, sd, lamp, _ = ma.s1(t)
    if t < 1.98:
        q = stol._D["ink"].at(key1(t, ma.INK))
        o = in_(t, 1.54, 1.96, 1.8)
        j = io_(t, 0.32, 0.43) * (1 - io_(t, 0.62, 0.86))  # отдёрнулась от печати
        l = 0.35 * io_(t, 1.50, 1.60)
        M = T_(q[0] + 11.0 * o + 3.4 * j, q[1] - 5.0 * o - 0.6 * j, PZ + 0.02 + l + 3.5 * o + 1.5 * j) @ R_("z", -5 + 3 * sin(t * 33) * (t < 1.5) * (1 - j) - 14 * o - 8 * j)
        X.add(penhand(), M)
        sh = np.array([1.5, 0, 0]) * io_(t, 0.03, 0.34) * (1 - io_(t, 1.44, 1.97))  # чуть правее, чтобы был виден рукав
        cam = (np.asarray(cam[0]) + sh, np.asarray(cam[1]) + sh, *cam[2:])
    return pl, X, cam, sd, lamp, None


LOOK = [("navy", "dark"), ("wine", "fair"), ("teal", "black"), ("grey", "red"), ("navy", None), ("white", "dark")]


def clerk(X, M, v, u, r):
    """Сидит за столом спиной к проходу камеры, печатает."""
    su, ha = LOOK[v]
    k = ("clerk", v)
    if k not in _V:
        g = Geo()
        for s in (-1, 1):
            F.arm(g, s, (s * 0.17, 0.44, 1.285), su, (0, 1, -0.05), (0, 0, 1), None, (0.7, -0.3, -0.8), 10)
        _V[k] = g.done()
    t = _V["t"]
    U = M @ T_(0, -0.70, -0.46) @ R_("x", -6 - 1.5 * sin(t * 2.4 + u)) @ R_("z", 5 * sin(t * 1.3 + u))
    X.add(F.torso(su, True, 0.90), U).add(_V[k], U)
    X.add(F.bhead(ha, True), U @ T_(*F.HC) @ R_("z", 9 * sin(t * 1.7 + u * 2)) @ R_("x", -6))


def s5(t):
    _V["t"] = t
    old = otdel.hall
    otdel.hall = lambda *a: old(*a, folk=clerk)
    try:
        return ma.s5(t)
    finally:
        otdel.hall = old


SHOTS = [(s1, *ma.SHOTS[0][1:]), *ma.SHOTS[1:4], (s5, *ma.SHOTS[4][1:]), ma.SHOTS[5]]
