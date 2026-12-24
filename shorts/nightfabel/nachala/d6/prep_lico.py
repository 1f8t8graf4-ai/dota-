"""Разметка лица на сетке: где губы, край века, глазница, рот внутри. Пишет mesh/lico.npz. Запуск один раз."""
import os, sys
import numpy as np
from chel import *

F = FB[BODY_Q]
V = V0
P = V[F].mean(1)
adj = {}
for i, f in enumerate(F):
    for a, b in zip(f, np.roll(f, -1)):
        adj.setdefault((min(a, b), max(a, b)), []).append(i)
mir = {}
from scipy.spatial import cKDTree

d, k = cKDTree(V[:13380]).query(V[:13380] * [-1, 1, 1])
MIR = k
print("зеркало сошлось:", (d < 1e-3).mean())


def path(L):
    """Рёбра по списку точек; пропуски достраиваются кратчайшим ходом."""
    import heapq

    nb = {}
    for a, b in adj:
        nb.setdefault(a, set()).add(b)
        nb.setdefault(b, set()).add(a)
    out = []
    for a, b in zip(L, L[1:]):
        if (min(a, b), max(a, b)) in adj:
            out.append((a, b))
            continue
        D, q, pr = {a: 0}, [(0, a)], {}
        while q:
            c, v = heapq.heappop(q)
            if v == b:
                break
            for w in nb[v]:
                e = c + np.linalg.norm(V[v] - V[w])
                if e < D.get(w, 1e9):
                    D[w], pr[w] = e, v
                    heapq.heappush(q, (e, w))
        v, r = b, []
        while v != a:
            r.append((pr[v], v))
            v = pr[v]
        out += r[::-1]
    return out


def flood(seed, wall):
    w = {(min(a, b), max(a, b)) for a, b in wall}
    seen, st = {seed}, [seed]
    while st:
        i = st.pop()
        f = F[i]
        for a, b in zip(f, np.roll(f, -1)):
            e = (min(a, b), max(a, b))
            if a == b or e in w:
                continue
            for j in adj[e]:
                if j not in seen:
                    seen.add(j)
                    st.append(j)
    return np.array(sorted(seen))


m = lambda L: [int(MIR[v]) for v in L]
up = [466, 7222, 7219, 7216, 7211, 11956, 7170, 7171, 7168, 7167]
lo = [492, 7241, 7235, 7166, 7165, 7164]
cor = [7167, 10405, 7182, 7183, 10370, 7164]
wall = path(up) + path(cor) + path(lo)
wall = wall + path(m(up)) + path(m(cor)) + path(m(lo))
seed = [i for i in range(len(F)) if {494, 493} <= set(F[i])][0]
lips = flood(seed, wall)
print("губы и рот внутри", len(lips), P[lips].min(0), P[lips].max(0))
np.savez_compressed(os.path.join(DATA, "lico0.npz"), lips=lips, mir=MIR)
