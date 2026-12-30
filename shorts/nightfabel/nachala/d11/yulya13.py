"""Юля вблизи: ворот свитшота настоящим валиком вокруг шеи, шея одного тона с лицом, волосы отдельной формой. Подключать после yulya11.
Раньше в вырезе была нарисована кожа (оранжевая рядом с бледной шеей), шея обрывалась ровной чертой, а на макушке кожа лица вылезала ступенькой."""
from math import pi
import numpy as np
from scipy.spatial import cKDTree
import golovy10 as G10, kostyum10 as K10, obem11 as Ob
import yulya11 as YU
from risunok import *

W = YU.W
# obem11 подменяет soyuz и glaz в golovy10, чтобы узнать, где волосы, и чуть развести глаза. Имена, взятые напрямую, он не видит
YU.soyuz = lambda *a: G10.soyuz(*a)
YU.glaz = lambda *a: G10.glaz(*a)

_od, _vor, _rel, _det = K10.odezhda, Ob._vorotnichok, Ob._relef, Ob.Obem.detali
_K = {}


def _odezhda(p, who, P, sv):
    B = _od(p, who, P, sv)
    if who == W:  # нарисованного выреза больше нет: там ткань, ворот — вещь
        n, q = K10.MK[W]["n"], YU.TK
        p.clip(B)
        p.P(X(-17, 17, q["hi"], q["base"], q["mid"], q["shade"]), (-n - 2.6, -2), (n + 2.6, -2), (n + 2.6, 5), (n * 0.9, 11.2, 0, 11.4), (-n * 0.9, 11.2, -n - 2.6, 5))
        p.c.restore()
    return B


def _vorot(who):
    """Резинка ворота: валик лежит на плечах вокруг шеи и закрывает место, где шея уходит в свитшот."""
    if who != W:
        return _vor(who)
    if "в" not in _K:
        n = K10.MK[W]["n"]
        Pf, Pb = Ob._forma_kostyuma(W, {})[:2]
        t = np.linspace(0, 2 * pi, 96, endpoint=False)
        S, C = np.sin(t), np.cos(t)
        x, y = (n + 1.55) * S, 2.9 + 1.7 * np.clip(C, 0, 1) ** 1.5 - 0.6 * np.clip(-C, 0, 1) - K10.PLE
        Q = np.concatenate([Pf.reshape(-1, 3), Pb.reshape(-1, 3)])
        z = 7.6 * C - 0.4
        per = Q[Q[:, 2] > 0]
        d, i = cKDTree(per[:, :2]).query(np.stack([x, y + 0.8], 1))
        z = np.where(C > 0.05, np.maximum(z, (per[i, 2] + 0.15) * np.clip(C * 3, 0, 1) + z * (1 - np.clip(C * 3, 0, 1))), z)
        for _ in range(10):
            z = (np.roll(z, 1) + 2 * z + np.roll(z, -1)) / 4
        e = np.linspace(0, 2 * pi, 19)
        r = np.stack([S, np.zeros(96), C], 1)
        c = np.stack([x, y, z], 1)
        _K["в"] = np.array([c + r * (0.85 * np.cos(a)) + np.array([0, 1.0, 0]) * (1.15 * np.sin(a)) + r * 0.35 * np.sin(a) for a in e])
    return _K["в"]


def _relef(x, y, J=0.0, who="shef"):
    z = _rel(x, y, J, who)
    if who != W:
        return z
    a, b, g, S_ = np.abs(x * 1.08), np.where(y > 0, y * 1.10, y), Ob._g, Ob._s
    z = z + 0.42 * 2.4 * np.exp(-(((a - (19 + 15 * S_(30, 66, b))) / 4.0) ** 2)) * S_(28, 38, b) * (1 - S_(62, 76, b))  # складок от носа в двадцать лет нет
    return z - 0.42 * 4.0 * g(a, b, 0, 58 + J * 0.3, 27, 15)  # и бугра вокруг рта тоже


SHEYA_M = Ob.mat2("ffe2cc", "fcccb4", "f0b49e", "c88c7c", "ffeedc", "f6bca6", hard=0, hiw=0.08, line=0.08, tex=0)


def _detali(s):
    D = _det(s)
    if s.who == W and not s.tolko and not hasattr(s, "_yu13"):
        V, N, u, T, G = D[4]  # шея
        D[4] = (V, N, u, T, np.full_like(G, SHEYA_M))
        D[5] = (*D[5][:2], np.full_like(D[5][2], -1.0), *D[5][3:])  # ворот одним цветом: рисунок груди на него не ложится
        s._yu13 = 1
    return D


K10.odezhda, Ob._vorotnichok, Ob._relef, Ob.Obem.detali = _odezhda, _vorot, _relef, _detali
