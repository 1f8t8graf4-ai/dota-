"""Лепка (31.12): живые формы одной кожей. Форма собирается из эллипсоидов и капсул с мягкими стыками (поле расстояний), потом
превращается в сетку с гладкими нормалями. Шерсть — рябь нормалей по направлению роста и отдельные пряди по краю.
  F = Forma([...]);  setka(F, (угол, угол), шаг, краска) → готовая сетка для Kucha.add"""
import os, hashlib, inspect
from math import sin, cos, pi
import numpy as np
from skimage.measure import marching_cubes
from obsch14 import Geo, un, rad_, R_, T_, S_

KESH = os.path.join(os.environ.get("S", "/tmp"), "kesh16")


def ell_(p, c, r, M=None):
    d = p - np.asarray(c, "f4")
    if M is not None:
        d = d @ np.asarray(M[:3, :3], "f4")
    r = np.asarray(r, "f4")
    k = np.sqrt((d / r ** 1).astype("f4").__pow__(2).sum(-1))
    k2 = np.sqrt(((d / (r * r)) ** 2).sum(-1))
    return k * (k - 1) / np.maximum(k2, 1e-6)


def kap_(p, a, b, r0, r1=None):
    a, b = np.asarray(a, "f4"), np.asarray(b, "f4")
    r1 = r0 if r1 is None else r1
    ab = b - a
    t = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1)
    return np.linalg.norm(p - a - t[..., None] * ab, axis=-1) - (r0 + (r1 - r0) * t)


def smin(a, b, k):
    if k <= 0:
        return np.minimum(a, b)
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


def smax(a, b, k):
    return -smin(-a, -b, k)


def lomanaya(p, P, R, k=0.01):
    d = None
    for i in range(len(P) - 1):
        q = kap_(p, P[i], P[i + 1], R[i], R[i + 1])
        d = q if d is None else smin(d, q, k)
    return d


def shum(p, f, seed=0):
    """Плавный шум: сумма наклонных волн."""
    q = np.random.default_rng(seed)
    z = 0
    for i in range(7):
        n = q.normal(size=3)
        n /= np.linalg.norm(n)
        z = z + np.sin((p @ n) * f * q.uniform(0.6, 1.7) + q.uniform(0, 6.3))
    return z / 7


def setka(fn, box, h, kraska, imya, sher=None, seed=0, pryadi=0, dl=0.018, gde=None):
    """fn(p) → расстояние; kraska(P, N) → номера красок по вершинам; sher(P, N) → направление роста шерсти."""
    os.makedirs(KESH, exist_ok=True)
    kl = hashlib.md5((imya + repr(box) + repr(h) + inspect.getsource(fn) + (inspect.getsource(sher) if sher else "")).encode()).hexdigest()[:12]
    pth = f"{KESH}/{imya}-{kl}.npz"
    if os.path.exists(pth):
        Z = np.load(pth)
        V, T, N = Z["V"], Z["T"], Z["N"]
    else:
        A, B = np.asarray(box[0], "f4"), np.asarray(box[1], "f4")
        n = np.ceil((B - A) / h).astype(int) + 1
        ax = [A[i] + h * np.arange(n[i], dtype="f4") for i in range(3)]
        D = np.empty(tuple(n), "f4")
        for i in range(0, n[0], 24):  # полосами: память не раздувается
            P = np.stack(np.meshgrid(ax[0][i : i + 24], ax[1], ax[2], indexing="ij"), -1)
            D[i : i + 24] = fn(P)
        V, T, _, _ = marching_cubes(D, 0.0, spacing=(h, h, h))
        V = V + A
        e = 0.6 * h
        N = np.stack([fn((V + np.eye(3)[i] * e).astype("f4")) - fn((V - np.eye(3)[i] * e).astype("f4")) for i in range(3)], -1)
        N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
        a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]
        if (np.cross(b - a, c - a) * N[T[:, 0]]).sum(-1).mean() < 0:
            T = T[:, ::-1]
        np.savez(pth, V=V, T=T, N=N)
    G = Geo()
    K = np.asarray(kraska(V, N))
    KT = K[T]  # у треугольника краска большинства вершин
    kt = np.where(KT[:, 1] == KT[:, 2], KT[:, 1], KT[:, 0])
    Ns = N
    if sher is not None:
        r = sher(V, N)
        r = r - N * (r * N).sum(-1, keepdims=True)
        r /= np.maximum(np.linalg.norm(r, axis=1, keepdims=True), 1e-9)
        w = np.cross(N, r)
        s1 = shum(V - r * (V * r).sum(-1, keepdims=True) * 0.86, 520, seed)
        s2 = shum(V - r * (V * r).sum(-1, keepdims=True) * 0.80, 210, seed + 1)
        Ns = N + w * (0.42 * s1 + 0.62 * s2)[:, None]
        Ns /= np.linalg.norm(Ns, axis=1, keepdims=True)
    G.add(V, T, kt, Ns)
    if pryadi and sher is not None:
        q = np.random.default_rng(seed + 5)
        J = np.arange(len(V)) if gde is None else np.nonzero(gde(V, N))[0]
        J = q.choice(J, min(pryadi, len(J)), replace=False)
        for j in J:
            p, n_, r_, w_ = V[j], N[j], r[j], w[j]
            l, sh = dl * q.uniform(0.6, 1.25), dl * 0.17 * q.uniform(0.7, 1.3)
            d1 = un(r_ + n_ * q.uniform(0.18, 0.45) + w_ * q.uniform(-0.28, 0.28))
            d2 = un(d1 + r_ * 0.5 - n_ * 0.15)
            Q = np.array([p - w_ * sh - n_ * 0.001, p + w_ * sh - n_ * 0.001, p + d1 * l * 0.55 + w_ * sh * 0.8, p + d1 * l * 0.55 - w_ * sh * 0.8, p + d1 * l * 0.55 + d2 * l * 0.45])
            nn = un(n_ + 0.25 * w_ * q.uniform(-1, 1))
            t_ = np.array([(0, 1, 2), (0, 2, 3), (3, 2, 4)])
            G.add(Q, np.concatenate([t_, t_[:, ::-1]]), int(K[j]), nn)
    return G.done()
