"""Музыка клуба для сцен 1–8, вся из своих звуков: бочка, хлопок, тарелочка, бас между ударами. Удары стоят там же, где вспыхивает свет в vid14."""
import numpy as np
from zvuk11 import niz, fil, krai, db, R

BT = 0.46


def takt(dl, faza, nomer=0, shir=1.0):
    """dl секунд, первый удар бочки в faza, nomer — какой это удар по счёту от начала сцены 4. shir — ширина тарелочек."""
    n = int(dl * R)
    x = np.zeros((n + R, 2))
    r = np.random.default_rng(14)

    def put(t, y, g, pan=0.0):
        i = int(t * R)
        if i < 0 or i >= n:
            return
        a, m = (pan + 1) * np.pi / 4, min(len(y), len(x) - i)
        x[i : i + m, 0] += y[:m] * db(g) * np.cos(a) * 1.41
        x[i : i + m, 1] += y[:m] * db(g) * np.sin(a) * 1.41

    t = np.arange(int(0.21 * R)) / R
    hat = krai(fil(r.normal(size=int(0.07 * R)) * np.exp(-np.arange(int(0.07 * R)) / R / 0.018), 6500, 14000), 0.0005, 0.02)
    klap = krai(fil(r.normal(size=int(0.16 * R)) * np.exp(-np.arange(int(0.16 * R)) / R / 0.040), 900, 5200), 0.001, 0.04)
    for i in range(-1, int((dl - faza) / BT) + 2):
        q, k = faza + i * BT, nomer + i
        put(q, niz(96, 44, 0.30, 0.085), -10.5)
        f = (55.0, 55.0, 65.4, 49.0)[(k // 4) % 4]  # ля, ля, до, соль
        for j, h in ((0.5, 1), (0.75, 2 if k % 4 == 3 else 1)):
            s = sum(np.sin(2 * np.pi * f * h * m * t) / m for m in range(1, 7)) * np.exp(-t / 0.10)
            put(q + j * BT, krai(fil(s, 45, 520), 0.004, 0.03), -19)
        put(q + 0.5 * BT, hat, -23, 0.35 * shir)
        put(q + 0.25 * BT, hat, -31, -0.35 * shir), put(q + 0.75 * BT, hat, -30, -0.2 * shir)
        if k % 2:
            put(q, klap, -21, -0.05)
    return x


def gluho(x, k):
    """k=0 — музыка целиком, 1 — как из-за стены: остаются бочка и бас."""
    k = np.asarray(k, float)[:, None]
    y = np.stack([fil(x[:, c], 30, 260) for c in (0, 1)], 1)
    return x * (1 - k) + y * 1.15 * k
