"""Бегущий Вадим (d11/begun11) → сетки для Blender, один шаг за KAD кадров.
python beg13.py папка [сколько кадров] — folder/beg00.npz…"""
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path[:0] = [str(H), str(H.parent / "d11")]
from vygr import *  # noqa
import begun11 as BG
from begun11 import Begun3

KAD = 21


class Slovar:
    """Подмена кучи: запоминает части с матрицами."""


def dopolnitelno(f):
    """Части сверх верхней половины: брюки, туфли, подкладка."""
    im = {}
    for nm, d in (("bryuki", BG.BRU), ("vnut", BG.VNUT), ("nosok", BG.NG.NOSOK), ("tufli", BG.NG.TUFM), ("podoshva", BG.NG.PODM)):
        im[int(d)] = nm
    return im


def faza(ph, out, **k):
    f01.init()
    zap = []
    from forma import Heap
    st = Heap.add

    def add(s, g, M=None, *a, **q):
        zap.append((g, None if M is None else np.array(M, "f8")))
        return st(s, g, M, *a, **q) if M is not None else st(s, g, *a, **q)

    Heap.add = add
    try:
        f = Begun3((0, 0), ph, P=dict(mouth="rovno", open=0.5, bi=-0.4, bo=0.2), **k)
    finally:
        Heap.add = st
    im = dopolnitelno(f)
    dop = []
    for g, M in zap:
        G = np.atleast_1d(g["G"])
        T = np.asarray(g["T"])
        if len(G) != len(T):
            G = np.full(len(T), G[0])
        V, Nn = np.asarray(g["V"], "f8"), np.asarray(g["N"], "f8")
        if M is not None:
            V, Nn = V @ M[:3, :3].T + M[:3, 3], Nn @ M[:3, :3].T
        for q in np.unique(G):
            nm = im.get(int(q))
            if nm is None:
                continue
            t = T[G == q]
            i, j = np.unique(t, return_inverse=True)
            dop.append((nm, V[i], Nn[i], j.reshape(-1, 3)))
    vykl(f.m, out, lico=False, FL=0.0, dop=dop)
    return f


if __name__ == "__main__":
    p = Path(sys.argv[1])
    p.mkdir(parents=True, exist_ok=True)
    n = int(sys.argv[2]) if len(sys.argv) > 2 else KAD
    for i in range(0, KAD, max(1, KAD // n)):
        faza(i / KAD, p / f"beg{i:02d}.npz")
