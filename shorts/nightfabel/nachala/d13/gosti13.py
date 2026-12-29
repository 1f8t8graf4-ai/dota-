"""Гости зала для заднего плана: свои люди на открытой основе MakeHuman (CC0), сидят и стоят. python gosti13.py выход.npz"""
import sys, os
from pathlib import Path

H_ = Path(__file__).resolve().parent
sys.path[:0] = [str(H_.parent / d) for d in ("d7", "d6", "d6/podpis", "d5", "d4", "d3")] + [str(H_.parent)]
from tolpa import *  # noqa
import tolpa, kraski, chel
import numpy as np


class TX:  # лица в глубине зала размыты: рисунок не нужен
    r = {}


def main(out):
    D, k = {}, 0
    M = [n for n in dir(chel) if n.isupper()]
    who = ["n1", "n2", "n4", "n6", "n7", "n8", "n9", "n3"]
    tx = TX()
    for i, w in enumerate(who):
        m = kto(w)
        tx.r["лицо-" + m.name] = (0, 0, 170, 235, 1)
        m.fr = (0, 0)
        r = np.random.default_rng(i)
        stul = i % 4 != 3
        if stul:
            A = dict(w=(0.16, 0.40, 0.80), el=(0.8, -0.8, -0.2), hand="relax", dir_=(-0.3, 1, -0.1), palm=(0, -0.05, -1))
            p = seated(m, z=0.47, foot=0.38, lean=float(r.uniform(2, 12)), head=(float(r.uniform(-35, 35)), 4, float(r.uniform(-6, 6))), R=A if i % 2 else None)
        else:
            p = stand(m, head=(float(r.uniform(-40, 40)), 0, 4), spine=(3, 2, 6))
        g = m.mesh(tx, p)
        D[f"v{k}"], D[f"t{k}"], D[f"g{k}"] = g["V"].astype("f4"), g["T"], np.asarray(g["G"]).astype("i4")
        D[f"sit{k}"] = stul
        k += 1
    D["n"] = k
    import inspect
    D["mats"] = np.array([q[1] for q in sys.modules[tolpa.mat2.__globals__["mat"].__module__].MATS], "u1")
    np.savez_compressed(out, **D)
    print(k, D["v0"].shape, D["v0"].min(0), D["v0"].max(0), np.unique(D["g0"]))


main(sys.argv[1])
