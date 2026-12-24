"""Части одежды по граням: пиджак, рубашка, галстук, брюки… Пишет mesh/seg.npz. Нужны цветные рисунки одежды рядом с исходниками."""
import glob, os, sys
import cv2
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

D = os.environ["CHEL"]


def load(n):
    q = np.load(f"{D}/c_{n}.npz")
    F, v = q["F"], q["v"]
    f = [x for x in glob.glob(f"{D}/A/*/{n}/*.png") if "diffuse" in x]
    im = cv2.blur(cv2.imread(f[0]), (9, 9))
    h, w = im.shape[:2]
    t = q["T"][q["FT"]].mean(1)
    c = im[np.clip(((1 - t[:, 1]) * h).astype(int), 0, h - 1), np.clip((t[:, 0] * w).astype(int), 0, w - 1)][:, ::-1].astype(float)
    a, b = np.concatenate([F[:, 0], F[:, 1], F[:, 2]]), np.concatenate([F[:, 1], F[:, 2], F[:, 3]])
    _, l = connected_components(coo_matrix((np.ones(len(a)), (a, b)), (len(v), len(v))), directed=False)
    return F, v[F].mean(1), c, l[F[:, 0]], v


def smooth(F, s, nv, it=2):
    """Голосование соседей: рваные края участков выравниваются."""
    E = {}
    for i, f in enumerate(F):
        for a, b in zip(f, np.roll(f, -1)):
            if a != b:
                E.setdefault((min(a, b), max(a, b)), []).append(i)
    nb = [[] for _ in F]
    for q in E.values():
        if len(q) == 2:
            nb[q[0]].append(q[1])
            nb[q[1]].append(q[0])
    for _ in range(it):
        o = s.copy()
        for i, n in enumerate(nb):
            if len(n) >= 3:
                u, k = np.unique(s[n], return_counts=True)
                if k.max() >= 3:
                    o[i] = u[k.argmax()]
        s = o
    return s


R = {}
F, p, c, l, v = load("male_elegantsuit01")
g = c.mean(1)
s = np.zeros(len(F), int)
s[(g > 98)] = 1
s[(p[:, 2] > 0.3) & (np.abs(p[:, 0]) < 0.62) & (p[:, 1] > 3.4) & (c[:, 2] - c[:, 1] > 9) & (g > 45)] = 2
s[(s == 0) & (p[:, 2] > 0.3) & (np.abs(p[:, 0]) < 1.0) & (p[:, 1] > 3.6) & (g > 60)] = 1
s[l == np.argmin([(p[l == i, 1]).mean() for i in range(l.max() + 1)])] = 3
R["male_elegantsuit01"] = smooth(F, s, len(v), 3)
F, p, c, l, v = load("male_casualsuit01")
s = np.zeros(len(F), int)
yb = 1.55
s[p[:, 1] < yb] = 1
s[(p[:, 1] < yb + 0.42) & (p[:, 1] > yb - 0.25) & (c.mean(1) < 58)] = 2
R["male_casualsuit01"] = smooth(F, s, len(v), 2)
for n in ("male_casualsuit05", "male_casualsuit06", "male_casualsuit04", "male_casualsuit02", "female_elegantsuit01", "female_casualsuit01", "female_casualsuit02", "female_sportsuit01"):
    F, p, c, l, v = load(n)
    o = np.argsort([-p[l == i, 1].mean() for i in range(l.max() + 1)])
    k = np.zeros(l.max() + 1, int)
    if n == "male_casualsuit05":  # 0 пиджак, 1 рубашка, 2 майка, 3 джинсы
        sz = np.bincount(l)
        k[np.argsort(-sz)] = [0, 3, 1, 2]
    else:
        lo = [p[l == i, 1].mean() for i in range(l.max() + 1)]
        k[np.argmin(lo)] = 1
    R[n] = k[l]
F, p, c, l, v = load("male_worksuit01")
s = np.zeros(len(F), int)
s[(c.min(1) > 225)] = 1
s[c.mean(1) < 60] = 2
R["male_worksuit01"] = s
for n in ("shoes01", "shoes03", "shoes05", "shoes04"):
    if not os.path.exists(f"{D}/c_{n}.npz"):
        continue
    F, p, c, l, v = load(n)
    lo = np.array([p[l == i, 1].max() for i in range(l.max() + 1)])
    R[n] = (lo > -6.6)[l].astype(int)
np.savez_compressed(f"{D}/seg.npz", **{k: v.astype("u1") for k, v in R.items()})
for k, v in R.items():
    print(k, np.bincount(v))
