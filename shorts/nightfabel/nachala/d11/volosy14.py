"""Волосы «ты» прядями: каштановые, зачёсаны назад, короткие виски (раньше была ровная шапка, «как роблокс»).
Пряди лежат по настоящей форме головы: радиус берётся из её сетки. dobav(m) → куски (V, N, U, T, G)."""
import math
import numpy as np
import obem11 as Ob
from obem11 import mat2 as m2

VOL = m2("865c3e", "5c3c28", "2c1a14", "160d0b", "e0a878", "68442e", hard=0, hiw=0.30, line=0.35)
VOL2 = m2("70492f", "4a2f20", "24150f", "120a09", "c89068", "553725", hard=0, hiw=0.25, line=0.35)
C0 = np.array([0.0, -40.0, -12.0])
_K = {}


def _radius(m):
    """Карта радиуса головы из C0 по направлению (a вокруг оси ушей, b к уху)."""
    Hi = np.linalg.inv(m.H)
    P = np.concatenate([q[0] for q in m.detali()[:2]]) @ Hi[:3, :3].T + Hi[:3, 3] - C0
    r = np.linalg.norm(P, axis=1)
    d = P / r[:, None]
    A, B = np.degrees(np.arctan2(-d[:, 1], d[:, 2])), np.degrees(np.arcsin(np.clip(d[:, 0], -1, 1)))
    ga, gb = np.arange(-60, 241, 6), np.arange(-90, 91, 6)
    A = np.where(A < -60, A + 360, A)
    R = np.zeros((len(ga), len(gb)))
    for i, a in enumerate(ga):
        for j, b in enumerate(gb):
            w = np.exp(-(((A - a) * np.cos(np.radians(b))) ** 2 + (B - b) ** 2) / (2 * 4.0**2))
            R[i, j] = np.percentile(r[w > 0.35], 85) if (w > 0.35).sum() > 3 else (w @ r) / max(w.sum(), 1e-9)
    import cv2
    R = cv2.GaussianBlur(R.astype("f4"), (0, 0), 0.9).astype("f8")

    def f(a, b):
        x, y = np.clip((np.asarray(a) + 60) / 6, 0, len(ga) - 1.001), np.clip((np.asarray(b) + 90) / 6, 0, len(gb) - 1.001)
        i, j = x.astype(int), y.astype(int)
        u, v = x - i, y - j
        return R[i, j] * (1 - u) * (1 - v) + R[i + 1, j] * u * (1 - v) + R[i, j + 1] * (1 - u) * v + R[i + 1, j + 1] * u * v

    return f


def _pryadi(m):
    """Одна сплошная укладка с желобками: пряди идут ото лба назад, у лба приподняты, у краёв сходят на нет."""
    R = _radius(m)
    na, nb = 150, 331
    s, u = np.linspace(0, 1, na)[:, None], np.linspace(-1, 1, nb)[None, :]
    au = np.abs(u)
    f = 11.5 * u + 0.55 * np.sin(2.7 * u + 1.0) + (0.38 * np.sin(3.1 * s + 4.0 * u) + 0.25 * np.sin(7.0 * s + 9.0 * u + 1)) * np.clip(s * 3, 0, 1)
    j, fr = np.floor(f), f - np.floor(f)
    q = np.random.default_rng(3).uniform(-1, 1, 64)
    h = q[(j.astype(int)) % 64]  # у каждой пряди своя высота и длина
    gr = (4 * fr * (1 - fr)) ** 0.55  # выпуклая прядь, между прядями острая ложбинка
    tn = 0.5 + 0.5 * np.cos(2 * np.pi * (3 * fr + 0.6 * np.sin(5 * s + j)))  # тонкие волоски внутри пряди
    a0 = 17 + 21 * au**2.4 + 2.2 * (1 - gr) + 1.6 * h
    a1 = 206 - 34 * au**2 + 6 * h
    a, b = a0 + (a1 - a0) * s, np.broadcast_to(69 * u, (na, nb)) + 2.2 * np.sin(np.pi * s) * np.sin(4 * u)
    kr = np.clip(np.minimum(np.minimum(s / 0.045, (1 - s) / 0.16), (1 - au) / 0.10), 0, 1)
    kr = kr * kr * (3 - 2 * kr)
    lob = np.exp(-(((a - 46) / 27) ** 2)) * (1 - 0.65 * au**1.5)
    r = R(a, b) - 1.6 + kr * (3.4 + 8.0 * lob + (3.4 + 1.4 * lob) * gr + 1.5 * h + 0.55 * tn)
    A, B = np.radians(a), np.radians(b)
    P = C0 + np.stack([np.sin(B), -np.cos(B) * np.sin(A), np.cos(B) * np.cos(A)], -1) * r[..., None]
    N = Ob._norm(P, False)
    if (N * (P - C0)).sum() < 0:
        N = -N
    t = Ob._setka(na, nb)
    c = np.broadcast_to(j, (na, nb)).reshape(-1)[t[:, 0]].astype(int)
    G = np.where(c % 3 == 0, VOL2, VOL)
    return [(P, N, G)]


def dobav(m):
    if m.who not in _K:
        _K[m.who] = _pryadi(m)
    A = m.H[:3, :3]
    Ai, D = np.linalg.inv(A), []
    for V, N, G in _K[m.who]:
        t = Ob._setka(V.shape[0], V.shape[1])
        Q, n = V.reshape(-1, 3) @ A.T + m.H[:3, 3], N.reshape(-1, 3) @ Ai
        D.append((Q, n / np.linalg.norm(n, axis=1, keepdims=True), np.full((len(Q), 2), -1.0), t, np.asarray(G, 'i4')))
    return D


_v = Ob.Obem.v_scenu


def _v_scenu(m, X, *a, **k):
    r = _v(m, X, *a, **k)
    if m.who == "ty" and not m.tolko:
        for V, N, u, T, G in dobav(m):
            X.add(dict(V=V, N=N, U=u, T=T, G=G))
    return r


Ob.Obem.v_scenu = _v_scenu
Ob.MAT["ty"]["volos"] = VOL2
