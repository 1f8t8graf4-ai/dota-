"""Проверка «вещь зашла в вещь» по кадрам ролика: руки, очки и корпус против стола, папки, очков, корпуса и кресла.

    KARTA=… GOLOS=… python proverka11.py p05v 599 688 [шаг]     → по кадрам, где глубже допуска (мм), и худшее по каждой паре
"""
import importlib, json, os, sys
import numpy as np

mod, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
sh = int(sys.argv[4]) if len(sys.argv) > 4 else 1
sys.argv = ["x"]
from osnova import *
from scipy.spatial import cKDTree

V = importlib.import_module(mod)
import kab11 as K, obem11 as Ob
from p05 import OCH, U, papka_m
LEZHIT = 641  # очки уже на столе

T = json.load(open(os.environ["KARTA"]))["t"]
D = K.init()
DOP = dict(ruka_stol=1.5, ruka_papka=2.0, ruka_ochki=3.5, ruka_korpus=4.0, ochki_stol=1.5, ochki_lico=3.0, korpus_stol=0.5, korpus_kreslo=12.0)
g = D["папка"]["V"]
pk = np.unique(np.round(g[g[:, 2] > g[:, 2].max() - 0.0006], 4), axis=0)
px0, px1, py0, py1, pz = pk[:, 0].min(), pk[:, 0].max(), pk[:, 1].min(), pk[:, 1].max(), g[:, 2].max()
kr = K.kreslo()["V"] + [0, V.YK + V.KR, 0]
kr = kr[(np.abs(kr[:, 0]) < 0.17) & (kr[:, 2] > 0.80)]
hud = {}


def vnutri(P, tr, Q, N):
    """Насколько точки P глубже поверхности Q с нормалями наружу N, мм."""
    d, i = tr.query(P, k=1)
    s = np.einsum("ij,ij->i", P - Q[i], N[i])
    return float(max(0.0, (-s[(s < 0) & (d < 0.03)]).max(initial=0.0)) * 1000)


for n in range(a, b + 1, sh):
    t = V.kadr(T[n] + 1e-6)
    m, A = V.shef(t)
    M = np.linalg.inv(papka_m(t)[0])
    R = {}
    zb = [q for q in m.detali()]
    kos = np.concatenate([V_ for V_, N, u, T_, G in zb[7:9]])  # перед и спина костюма
    kon = np.concatenate([N for V_, N, u, T_, G in zb[7:9]])
    tk = cKDTree(kos)
    och = (Ob.ochki(OCH)["V"] * U) @ A[:3, :3].T + A[:3, 3]
    for r in m.arms:
        P = np.concatenate([r["V"][np.unique(r["T"])], r["man"].reshape(-1, 3), r["ruk"].reshape(-1, 3)])
        c = (np.abs(P[:, 0]) < K.DW / 2) & (P[:, 1] < K.DY0) & (P[:, 1] > K.DY1)
        R["ruka_stol"] = max(R.get("ruka_stol", 0), 1000 * max(0.0, float((K.DZ - P[c, 2]).max(initial=0.0))))
        L = P @ M[:3, :3].T + M[:3, 3]
        c = (L[:, 0] > px0) & (L[:, 0] < px1) & (L[:, 1] > py0) & (L[:, 1] < py1)
        R["ruka_papka"] = max(R.get("ruka_papka", 0), 1000 * max(0.0, float((pz - L[c, 2]).max(initial=0.0))))
        i = np.unique(r["T"])
        nr = r["N"][i]
        if np.mean(np.einsum("ij,ij->i", nr, r["V"][i] - r["V"][i].mean(0))) < 0:
            nr = -nr
        R["ruka_ochki"] = max(R.get("ruka_ochki", 0), vnutri(och, cKDTree(r["V"][i]), r["V"][i], nr))
        k = r["ruk"][12:-4]
        k = k[int(len(k) * 0.42) :].reshape(-1, 3)  # от середины плеча: у проймы рукав и должен входить в пиджак
        R["ruka_korpus"] = max(R.get("ruka_korpus", 0), vnutri(k, tk, kos, kon))
    c = och[:, 1] < K.DY0
    R["ochki_stol"] = 1000 * max(0.0, float((K.DZ - och[c, 2]).max(initial=0.0)))
    li, ln = zb[0][0], zb[0][1]
    f = och[np.linalg.norm(och - m.lic(0, 0, 60), axis=1) < 0.2]
    R["ochki_lico"] = vnutri(f, cKDTree(li), li, ln) if len(f) else 0.0
    c = (kos[:, 1] < K.DY0) & (kos[:, 2] < K.DZ)
    R["korpus_stol"] = 1000 * float((K.DY0 - kos[c, 1]).max(initial=0.0))
    q = kos[(np.abs(kos[:, 0]) < 0.16) & (kos[:, 2] > 0.82)]
    d, i = cKDTree(kr[:, [0, 2]]).query(q[:, [0, 2]])
    R["korpus_kreslo"] = 1000 * max(0.0, float((q[:, 1] - np.array([kr[np.hypot(kr[:, 0] - kr[j, 0], kr[:, 2] - kr[j, 2]) < 0.012, 1].min() for j in i[::40]]).repeat(40)[: len(q)]).max(initial=0.0)))
    pl = {k: round(x, 1) for k, x in R.items() if x > DOP[k]}
    if pl:
        print(n, pl, flush=True)
    for k, x in R.items():
        if x >= hud.get(k, (-1, 0))[0]:
            hud[k] = (round(x, 2), n)
print("худшее, мм (кадр):", hud)
