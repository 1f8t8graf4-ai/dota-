"""Кисть спокойных пропорций: та же рука CC0 (../nabor/pod/mesh/open1.npz), но пальцы короче и толще, а позы — по скелету, а не готовыми сетками.

pose(имя | [(имя, доля), …]) → точки, кости, тыльные нормали — как ../d9/pero/kist.py, номера граней те же, поэтому подходит всему движку.
Углы в градусах: у пальца (в сторону, пясть, середина, кончик), у большого (к пальцам, под ладонь, сгиб пясти, середина, кончик).
"""
import os
import numpy as np
from scipy import sparse
import kist

# короче — во сколько раз длина фаланг, толще — поперёк
KOR, TOL, TOLB = 0.86, 1.16, 1.10
FING = ("index", "middle", "ring", "little")
POZY = {
    # ладонь лежит: пальцы вместе, чуть согнуты, большой рядом
    "press": dict(index=(3, 7, 17, 9), middle=(0, 5, 19, 10), ring=(-2, 7, 21, 11), little=(-6, 10, 23, 12), thumb=(-16, 10, 4, 10, 12)),
    # рука отдыхает: пальцы мягко подобраны
    "relax": dict(index=(2, 20, 32, 16), middle=(0, 23, 36, 18), ring=(-1, 26, 38, 19), little=(-4, 28, 40, 20), thumb=(-20, 18, 6, 16, 18)),
    # раскрытая ладонь: предлагает, машет
    "open2": dict(index=(4, 4, 12, 7), middle=(0, 5, 14, 8), ring=(-3, 8, 17, 9), little=(-9, 11, 20, 10), thumb=(-4, 6, 0, 8, 10)),
    # ладонь упёрта в стекло
    "open1": dict(index=(7, 0, 5, 3), middle=(1, 0, 5, 3), ring=(-5, 0, 6, 4), little=(-13, 2, 8, 5), thumb=(0, 0, 0, 4, 6)),
    # щепоть
    "pen": dict(index=(-4, 25, 48, 16), middle=(-1, 33, 50, 20), ring=(-1, 41, 54, 22), little=(-3, 47, 54, 22), thumb=(-3, 58, 4, 2, 3)),
    # держится за край: пальцы вместе, согнуты в пясти
    "house": dict(index=(2, 38, 38, 14), middle=(0, 40, 40, 16), ring=(-1, 42, 42, 17), little=(-3, 44, 42, 18), thumb=(-22, 24, 8, 14, 14)),
}
_D = {}


def _un(a):
    return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)


def _rot(ax, deg):
    ax, t = _un(np.asarray(ax, "f8")), np.radians(deg)
    K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K


def _baza():
    """Сетка open1, веса точек по 16 частям (0 — ладонь, 1…15 — фаланги), сглаженные вдоль кожи."""
    if "b" not in _D:
        z = np.load(f"{kist.POD}/mesh/open1.npz")
        v, t, g, j, n = z["v"].astype("f8"), z["t"].astype("i4"), z["g"], z["j"].astype("f8"), z["n"].astype("f8")
        N = len(v)
        D, S = np.full(N, 1e9), np.zeros(N, "i4")
        for k in range(15):
            a, b = j[k, :3], j[k, 3:]
            u = b - a
            s = (v - a) @ u / (u @ u)
            d = np.linalg.norm(v - a - np.clip(s, 0, 1)[:, None] * u, axis=1)
            d = np.where(s < (0.22 if k == 0 else 0.02 if k % 3 == 0 else -9), 1e9, d)
            m = (d < D) & (d < 0.024)
            D[m], S[m] = d[m], k + 1
        for i, k in enumerate((3, 6, 9, 12, 15)):
            S[np.unique(t[g == i + 1])] = k
        e = np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]])
        A = sparse.csr_matrix((np.ones(len(e) * 2, "f4"), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(N, N))
        A.data[:] = 1
        A = sparse.diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)).astype("f4") @ A
        W = np.zeros((N, 16), "f4")
        W[np.arange(N), S] = 1
        for _ in range(46):
            W = 0.35 * W + 0.65 * (A @ W)
        for i, k in enumerate((3, 6, 9, 12, 15)):  # ноготь не гнётся
            q = np.unique(t[g == i + 1])
            W[q] = 0
            W[q, k] = 1
        _D["b"] = v, j, n, W / W.sum(1, keepdims=True)
    return _D["b"]


def sobrat(a, kor=KOR, tol=TOL):
    """Поза по углам → (V, J, N)."""
    v, j, n, W = _baza()
    V = W[:, :1] * v
    J, N_ = np.zeros((15, 6)), np.zeros((15, 3))
    for f, nm in enumerate(("thumb",) + FING):
        P = np.concatenate([j[f * 3 : f * 3 + 3, :3], j[f * 3 + 2 : f * 3 + 3, 3:]])
        q, R, pos = a[nm], np.eye(3), P[0].copy()
        for b in range(3):
            i = f * 3 + b
            L = P[b + 1] - P[b]
            u, no = _un(L), _un(n[i])
            if f == 0:
                if b == 0:  # пясть большого: к пальцам и под ладонь
                    R = _rot((0, 1, 0), -q[1]) @ _rot((0, 0, 1), q[0]) @ _rot(np.cross(no, u), q[2])
                else:
                    R = R @ _rot(np.cross(no, u), q[2 + b])
            else:
                no = _un(no * [0.25, 1, 1])
                if b == 0:
                    R = _rot((0, 0, 1), q[0]) @ _rot(np.cross(no, u), q[1])
                else:
                    R = R @ _rot(np.cross(no, u), q[1 + b])
            kl = (1.0 if i == 0 else 0.92 if f == 0 else kor)
            to = (1.03 if i == 0 else TOLB if f == 0 else tol * (1.0 if b else 0.98))
            M = R @ (to * np.eye(3) + (kl - to) * np.outer(u, u))
            V = V + W[:, i + 1 : i + 2] * ((v - P[b]) @ M.T + pos)
            J[i, :3] = pos
            pos = pos + R @ L * kl
            J[i, 3:], N_[i] = pos, R @ n[i]
    return V, J, N_


def pose(p):
    k = p if isinstance(p, str) else tuple((a, round(float(b), 2)) for a, b in p if b > 1e-2)
    if not isinstance(k, str) and dict(k).get("pen", 0) > 0.4 * sum(b for _, b in k):  # щепоть держит вещь: пальцы сходятся всегда
        k = "pen"
    if k not in _D:
        if len(_D) > 90:
            for q in [q for q in _D if q != "b"]:
                _D.pop(q)
        if isinstance(k, str):
            _D[k] = sobrat(POZY[k]) if k in POZY else kist.mesh(k)
        elif all(a in POZY for a, _ in k):  # смесь по углам: пальцы не сплющиваются
            w = sum(b for _, b in k)
            _D[k] = sobrat({nm: sum(np.array(POZY[a][nm], "f8") * (b / w) for a, b in k) for nm in ("thumb",) + FING})
        else:
            w = sum(b for _, b in k)
            _D[k] = tuple(sum(pose(a)[i] * (b / w) for a, b in k) for i in range(3))
    return _D[k]
