"""Люди на анатомической основе: тело, одежда и скелет MakeHuman (CC0). Метры, стоят в (0, 0, 0), смотрят в +y.

body(...) — форма: пол, возраст, полнота, черты. Man(...) — человек с одеждой; man.pose(...) — сетка в позе.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in ("../d5", "../d4", "../d3", ".."):
    sys.path.append(os.path.join(HERE, _p))
import numpy as np

DATA = os.environ.get("CHEL", os.path.join(HERE, "mesh"))
_B = np.load(os.path.join(DATA, "telo.npz"))
V0, FB, GB, GN = _B["V"].astype("f8"), _B["F"], _B["G"], [str(x) for x in _B["groups"]]
UVB, FTB = _B["T"], _B["FT"]
BONES = {str(b): i for i, b in enumerate(_B["bones"])}
PAR, JH, WI, WV = _B["par"], _B["jh"], _B["wi"].astype("i4"), _B["wv"].astype("f8")
_T = np.load(os.path.join(DATA, "targets.npz"))
_TN = {str(n): i for i, n in enumerate(_T["names"])}
_TO, _TI, _TD = _T["off"], _T["idx"], _T["d"]
AX = np.array([[-1.0, 0, 0], [0, 0, 1], [0, 1, 0]]) * 0.1  # из осей сетки (дм, y вверх, лицом в z) в наши (м, z вверх, лицом в +y)


def target(V, name, w):
    if abs(w) < 1e-6:
        return
    i = _TN[name]
    a, b = _TO[i], _TO[i + 1]
    np.add.at(V, _TI[a:b], _TD[a:b] * w)


def body(sex=1.0, age=25, muscle=0.5, weight=0.5, height=0.5, prop=0.5, mods=()):
    """Точки тела. sex 0 — женщина, 1 — мужчина; остальное 0…1, 0.5 — среднее; age — лет. mods — {форма: сила}."""
    V = V0.copy()
    a = np.interp(age, [1, 10, 25, 90], [0, 0.1875, 0.5, 1.0])
    A = dict(young=0.0, child=0.0, old=0.0)
    if a < 0.5:
        A["young"] = max(0.0, (a - 0.1875) * 3.2)
        A["child"] = 1 - A["young"]
    else:
        A["old"] = a * 2 - 1
        A["young"] = 1 - A["old"]
    S = dict(male=sex, female=1 - sex)
    tri = lambda v, n: {"max" + n: max(0.0, v * 2 - 1), "min" + n: max(0.0, 1 - v * 2), "average" + n: 1 - abs(v * 2 - 1)}
    M, Q = tri(muscle, "muscle"), tri(weight, "weight")
    Hh = {"maxheight": max(0.0, height * 2 - 1), "minheight": max(0.0, 1 - height * 2)}
    Pp = {"idealproportions": max(0.0, prop * 2 - 1), "uncommonproportions": max(0.0, 1 - prop * 2)}
    for s, ws in S.items():
        for g, wa in A.items():
            w = ws * wa
            if w <= 0:
                continue
            target(V, f"macrodetails/caucasian-{s}-{g}", w)
            for m, wm in M.items():
                for q, wq in Q.items():
                    k = w * wm * wq
                    if k <= 0:
                        continue
                    target(V, f"macrodetails/universal-{s}-{g}-{m}-{q}", k)
                    for h, wh in Hh.items():
                        target(V, f"macrodetails/height/{s}-{g}-{m}-{q}-{h}", k * wh)
                    for p, wp in Pp.items():
                        target(V, f"macrodetails/proportions/{s}-{g}-{m}-{q}-{p}", k * wp)
                    if s == "female":
                        n = f"breast/female-{g}-{m}-{q}-averagecup-averagefirmness"
                        if n in _TN:
                            target(V, n, k)
    for n, w in dict(mods).items():
        both(V, n, w)
    return V


def both(V, n, w):
    """Форма по имени; «пара:имя» — сразу для левой и правой стороны; отрицательная сила берёт обратную форму."""
    if w < 0:
        for a, b in (("-incr", "-decr"), ("-up", "-down"), ("-out", "-in"), ("-forward", "-backward"), ("-decr", "-incr")):
            if n.endswith(a):
                return both(V, n[: -len(a)] + b, -w)
    if n.startswith("пара:"):
        d, f = n[5:].split("/")
        for s in ("l-", "r-"):
            target(V, f"{d}/{s}{f}", w)
        return
    target(V, n, w)


# ------------------------------------------------------------ сглаживание сетки
def ccmat(F, nv):
    """Один шаг Кэтмулла — Кларка: разреженная матрица и новые четырёхугольники."""
    from scipy.sparse import coo_matrix

    F = np.asarray(F)
    nf = len(F)
    tri = F[:, 2] == F[:, 3]
    E = np.stack([F, np.roll(F, -1, 1)], 2).reshape(-1, 2)
    fi = np.repeat(np.arange(nf), 4)
    good = E[:, 0] != E[:, 1]
    es = np.sort(E, 1)
    key = es[:, 0].astype("i8") * nv + es[:, 1]
    key[~good] = -1
    u, inv = np.unique(key, return_inverse=True)
    if u[0] == -1:
        u, inv = u[1:], inv - 1
    ne = len(u)
    ea, eb = (u // nv).astype("i4"), (u % nv).astype("i4")
    cnt = np.bincount(inv[good], minlength=ne)
    R, C, D = [], [], []

    def put(r, c, d):
        R.append(np.asarray(r).ravel())
        C.append(np.asarray(c).ravel())
        D.append(np.broadcast_to(np.asarray(d, "f8"), np.shape(r)).ravel())

    fw = np.where(tri[:, None], np.array([1 / 3, 1 / 3, 1 / 3, 0]), 0.25)
    put(nv + ne + np.repeat(np.arange(nf), 4), F.ravel(), fw.ravel())
    # точки рёбер
    inn = cnt == 2
    k = np.where(inn, 0.25, 0.5)
    put(nv + np.arange(ne), ea, k)
    put(nv + np.arange(ne), eb, k)
    g = np.nonzero(good)[0]
    g = g[inn[inv[g]]]
    for j in range(4):
        put(nv + inv[g], F[fi[g], j], 0.25 * fw[fi[g], j])
    # старые точки
    bd = np.zeros(nv, bool)
    b_ = np.nonzero(cnt != 2)[0]
    bd[ea[b_]] = bd[eb[b_]] = True
    used = np.zeros(nv, bool)
    used[F.ravel()] = True
    n = np.zeros(nv)
    np.add.at(n, ea, 1)
    np.add.at(n, eb, 1)
    i = np.nonzero(used & ~bd)[0]
    put(i, i, (n[i] - 3) / n[i])
    e = np.nonzero(~bd[ea])[0]
    put(ea[e], ea[e], 1 / n[ea[e]] ** 2)
    put(ea[e], eb[e], 1 / n[ea[e]] ** 2)
    e = np.nonzero(~bd[eb])[0]
    put(eb[e], ea[e], 1 / n[eb[e]] ** 2)
    put(eb[e], eb[e], 1 / n[eb[e]] ** 2)
    cor = F.ravel()
    fq = np.repeat(np.arange(nf), 4)
    ok = ~bd[cor] & ~(np.tile([0, 0, 0, 1], nf).astype(bool) & np.repeat(tri, 4))
    for j in range(4):
        put(cor[ok], F[fq[ok], j], fw[fq[ok], j] / n[cor[ok]] ** 2)
    i = np.nonzero(~used | bd)[0]
    nb = np.zeros(nv)
    np.add.at(nb, ea[b_], 1)
    np.add.at(nb, eb[b_], 1)
    put(i, i, np.where(nb[i] == 2, 0.75, 1.0))
    for a, b in ((ea, eb), (eb, ea)):
        q = b_[nb[a[b_]] == 2]
        put(a[q], b[q], 0.125)
    M = coo_matrix((np.concatenate(D), (np.concatenate(R), np.concatenate(C))), (nv + ne + nf, nv)).tocsr()
    e4 = np.where(good, nv + inv, -1).reshape(nf, 4)
    f = nv + ne + np.arange(nf)
    Q, src = [], []
    for j in range(4):
        b = np.where(tri, e4[:, 3], e4[:, 2]) if j == 2 else e4[:, j]
        m = ~tri if j == 3 else np.ones(nf, bool)
        Q.append(np.stack([F[:, j], b, f, e4[:, (j - 1) % 4]], 1)[m])
        src.append(np.arange(nf)[m])
    return M, np.concatenate(Q), np.concatenate(src)


def quads(Q):
    """Четырёхугольники → треугольники; вырожденные половинки выбрасываются."""
    T = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]])
    ok = (T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])
    return T, ok


def nrm(V, T):
    n = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
    N = np.zeros_like(V)
    for i in range(3):
        for c in range(3):
            N[:, c] += np.bincount(T[:, i], n[:, c], len(V))
    return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)


# ------------------------------------------------------------ одежда
class Cloth:
    def __init__(s, name):
        q = np.load(os.path.join(DATA, f"c_{name}.npz"))
        s.name, s.F, s.T, s.FT, s.sc, s.I, s.B, s.O, s.de = name, q["F"], q["T"], q["FT"], q["sc"], q["I"], q["B"].astype("f8"), q["O"].astype("f8"), q["de"]
        w = np.zeros((len(s.I), len(BONES)))
        for j in range(3):
            for k in range(4):
                np.add.at(w, (np.arange(len(s.I)), WI[s.I[:, j], k]), s.B[:, j] * WV[s.I[:, j], k])
        w = np.maximum(w, 0)
        s.wi = np.argsort(-w, 1)[:, :4]
        s.wv = np.take_along_axis(w, s.wi, 1)
        s.wv /= np.maximum(s.wv.sum(1, keepdims=True), 1e-9)

    def fit(s, V):
        k = np.array([abs(V[int(a), i] - V[int(b), i]) / d if d else 1.0 for i, (a, b, d) in enumerate(s.sc)])
        return np.einsum("ij,ijk->ik", s.B, V[s.I]) + s.O * k


_CL = {}


def cloth(n):
    if n not in _CL:
        _CL[n] = Cloth(n)
    return _CL[n]


# ------------------------------------------------------------ кости
def rot(ax, deg):
    ax = np.asarray(ax, "f8") / np.linalg.norm(ax)
    a = np.radians(deg)
    K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K


def between(a, b):
    """Кратчайший поворот a → b."""
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
    v, c = np.cross(a, b), a @ b
    if c < -0.9999:
        p = np.cross(a, [1, 0, 0] if abs(a[0]) < 0.9 else [0, 1, 0])
        return rot(p, 180)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + K + K @ K / (1 + c)


class Skel:
    """Кости в наших осях. R[b] — поворот кости относительно родителя, в осях человека."""

    def __init__(s, P):
        m = JH >= 0
        q = P[np.maximum(JH, 0)] * m[..., None]
        q = q.sum(2) / np.maximum(m.sum(2), 1)[..., None]
        s.h, s.t = q[:, 0], q[:, 1]

    def fk(s, R, root=None):
        n = len(PAR)
        G, O = np.zeros((n, 3, 3)), np.zeros((n, 3))  # x → G x + O
        for i in range(n):
            r = R.get(i, np.eye(3))
            p = PAR[i]
            if p < 0:
                r0, o0 = (np.eye(3), np.zeros(3)) if root is None else root
            else:
                r0, o0 = G[p], O[p]
            G[i] = r0 @ r
            O[i] = r0 @ (s.h[i] - r @ s.h[i]) + o0
        return G, O


def skin(P, wi, wv, G, O):
    Q = np.zeros_like(P)
    for k in range(wi.shape[1]):
        b = wi[:, k]
        Q += wv[:, k, None] * (np.einsum("ijk,ik->ij", G[b], P) + O[b])
    return Q


# ------------------------------------------------------------ человек
BODY_Q = np.nonzero(GB == GN.index("body"))[0]


def grp(name):
    """Точки служебной группы сетки."""
    return np.unique(FB[GB == GN.index(name)])


class Man:
    """Человек: форма V (дм) и список одежды [(имя, краска или функция(сетка) → краски граней)]."""

    def __init__(s, V, wear=(), skin_=None, sub=1, hide=True):
        s.V, s.sub = V, sub
        s.P = V @ AX.T
        s.sk = Skel(s.P)
        de = np.zeros(len(V), bool)
        s.wear = []
        for n, m in wear:
            c = cloth(n)
            if hide:
                de[c.de] = True
            s.wear.append((c, c.fit(V) @ AX.T, m))
        F = FB[BODY_Q]
        s.F = F[~de[F].any(1)]
        s.low = min([p[:, 2].min() for _, p, _ in s.wear] + [s.P[s.F.ravel(), 2].min()])
        s.parts = []
        M, Q, src = ccmat(s.F, len(V)) if sub else (None, s.F, np.arange(len(s.F)))
        s.parts.append(("кожа", s.P, WI, WV, M, Q, src, s.F, skin_))
        for c, p, m in s.wear:
            M, Q, src = ccmat(c.F, len(p)) if sub else (None, c.F, np.arange(len(c.F)))
            s.parts.append((c.name, p, c.wi, c.wv, M, Q, src, c.F, m))

    def pose(s, R=None, root=None):
        """[(имя, точки, нормали, треугольники, краски граней)]."""
        R = {(BONES[k] if isinstance(k, str) else k): v for k, v in (R or {}).items()}
        G, O = s.sk.fk(R, root)
        O = O + np.array([0, 0, -s.low])
        s.G, s.O = G, O
        out = []
        for n, p, wi, wv, M, Q, src, F, m in s.parts:
            v = skin(p, wi, wv, G, O)
            if M is not None:
                v = M @ v
            T, ok = quads(Q)
            g = np.concatenate([src, src])
            T, g = T[ok], g[ok]
            out.append((n, v, nrm(v, T), T, m if m is None or np.isscalar(m) else np.asarray(m)[g], g))
        return out
