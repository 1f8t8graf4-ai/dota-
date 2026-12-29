"""Сглаживание сетки на numpy: в питоне Blender нет scipy."""
import numpy as np


def razgladit(V, E, w, n):
    a, b = E.T
    c = np.bincount(np.r_[a, b], minlength=len(V))[:, None].clip(1)
    V = V.copy()
    w = w[:, None] * 0.7
    for _ in range(n):
        S = np.zeros_like(V)
        for k in range(3):
            S[:, k] = np.bincount(a, V[b, k], len(V)) + np.bincount(b, V[a, k], len(V))
        V += (S / c - V) * w
    return V
