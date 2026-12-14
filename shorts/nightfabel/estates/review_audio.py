"""Instrumental cues and weather only. No dialogue recordings."""

import foley as old
from foley import sr, np, air, sine, swell, strike, write, root


def output(name, data):
    if data.ndim == 1:
        data = data[:, None]
    edge = np.clip(
        np.minimum(np.arange(len(data)), np.arange(len(data))[::-1]) / (0.09 * sr), 0, 1
    )
    data = np.tanh(data * 1.6) * edge[:, None]
    write(
        root + "/" + name + ".wav",
        sr,
        (data * (19680 / np.max(np.abs(data)))).astype("int16"),
    )


def selection():
    t = np.arange(sr * 11) / sr
    x = np.zeros((len(t), 2))
    n = int(sr * 4.33)
    x[:n] = old.mix[:n] * np.clip((4.33 - t[:n]) / 0.39, 0, 1)[:, None]
    n = int(sr * 3.94)
    x[4 * sr + n :] = (
        old.mix[n:] * np.clip((t[4 * sr + n :] - 7.94) / 0.32, 0, 1)[:, None]
    )
    silence = swell(t, 6.03, 1.56)
    pad = (
        (sine(73.41 * t) + 0.47 * sine(t * 110) + 0.6 * sine(t * 146.82))
        * 0.035
        * silence
    )
    x += (pad + 0.027 * air(t, 132, 718) * silence)[:, None]
    for i in range(4):
        q = np.maximum(t - 5.1 - i, 0)
        tap = 0.11 * strike(q, [880, 698.46, 587.33, 440][i]) + 0.126 * strike(q, 82.4)
        tap += (q > 0) * air(t, 550, 3570) * np.exp(-65 * q) * 0.153
        x += tap[:, None]
    output("choice", x)


def departure():
    t = np.arange(sr * 8) / sr
    rng = np.random.default_rng(42)
    outside = np.clip((t - 2.85) / 0.128, 0, 1)
    closed = np.clip((t - 1.65) / 0.14, 0, 1) * (1 - outside)
    noise = air(t, 155, 935) * 0.015 + air(t, 1420, 7400) * 0.021
    noise *= 1 - 0.7 * closed + 0.18 * outside
    for j in range(235):
        pos = rng.uniform(0, 7.99)
        a = int(sr * pos)
        length = min(int(0.061 * sr), len(t) - a)
        tt = t[:length]
        noise[a : a + length] += (
            rng.uniform(0.007, 0.048)
            * np.exp(-tt * 94)
            * sine(tt * rng.uniform(890, 2880))
        )
    u = np.maximum(0, t - 3.04)
    rev = (
        45
        + np.clip(u, 0, 1.6) * 34
        - 21 * np.clip((u - 1.6) / 0.28, 0, 1)
        + 10 * np.clip(u - 1.91, 0, 0.8)
    )
    phi = np.cumsum(rev / sr)
    motor = (
        (sine(phi) + 0.36 * sine(phi * 2.013) + 0.27 * sine(phi * 3.012))
        * (0.04 + np.clip(u * 3, 0, 1) * 0.12)
        * np.exp(-u * 0.66)
    )
    wheels = swell(t, 4.32, 0.98) * (
        0.054 * air(t, 330, 1320) + 0.017 * air(t, 2300, 6800)
    )
    pad = (
        0.048
        * (sine(61.74 * t) + 0.45 * sine(92.50 * t) + 0.42 * sine(130.81 * t))
        * swell(t, 1.9, 1.92)
    )
    pad += 0.074 * strike(np.maximum(t - 1.7, 0), 185) + 0.067 * strike(
        np.maximum(t - 6.44, 0), 246.94
    )
    pad += 0.063 * strike(np.maximum(t - 6.44, 0), 164.81)
    for pos in [2.28, 2.44, 3.8, 4.26]:
        v = t - pos
        noise += 0.118 * (v >= 0) * np.exp(-np.maximum(v, 0) * 45) * air(t, 162, 1650)
    x = pad + motor + noise
    output(
        "exit",
        np.column_stack([x + wheels, x + 0.72 * wheels + air(t, 560, 5500) * 0.008]),
    )


selection()
departure()
