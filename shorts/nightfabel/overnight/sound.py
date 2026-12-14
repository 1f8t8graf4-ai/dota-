"""Original 48 kHz score and foley. No speech or samples."""

import numpy as np
from scipy import signal as sig
from scipy.io.wavfile import write
import sys

fs = 48000
rng = np.random.default_rng(42)
st = np.zeros((fs * 30, 2))
pi = np.pi


def T(d):
    return np.arange(int(d * fs)) / fs


def noise(t, f=700, h=5100):
    y = sig.sosfilt(
        sig.butter(2, [f, h], fs=fs, btype="bandpass", output="sos"),
        rng.normal(size=len(t)),
    )
    return y / (y.std() + 1e-8)


def osc(t, f, phase=0):
    return np.sin(2 * pi * f * t + phase)


def put(at, x, p=0, space=0):
    i = round(at * fs)
    n = min(len(x), len(st) - i)
    if n < 1:
        return
    x = x[:n].copy()
    k = min(n // 2, 110)
    x[-k:] *= np.linspace(1, 0, k)
    x[:k] *= np.linspace(0, 1, k)
    st[i : i + n] += x[:, None] * np.sqrt([1 - p, 1 + p])
    if space:
        for j in range(1, 6):
            put(
                at + 0.0887 * j + 0.012 * j % 0.017,
                x * space * 0.68**j,
                0.52 * (-1) ** j,
            )


def note(m):
    return 440 * 2 ** ((m - 69) / 12)


def bump(at, amount=1):
    t = T(0.74)
    x = osc(t, 46, -7.7 * np.exp(-56 * t) - 0.46 * np.exp(-810 * t))
    put(
        at,
        amount
        * (x * np.exp(-9 * t) * 0.46 + noise(t, 100, 3000) * 0.058 * np.exp(-102 * t)),
    )


def hit(at, f=162, amp=0.4):
    t = T(0.51)
    put(
        at,
        amp
        * (
            0.58 * noise(t, 88, f * 2) * np.exp(-22 * t)
            + 0.21 * noise(t, 300, 6800) * np.exp(-97 * t)
            + 0.52 * osc(t, f) * np.exp(-29 * t)
        ),
        space=0.25,
    )


def rise(at, d=0.34, g=0.091):
    t = T(d)
    put(
        at - d,
        (noise(t, 61, 710) * 0.93 + noise(t, 1200, 4400) * 0.28)
        * np.sin(pi * (t / d) ** 3)
        * g,
        space=0.17,
    )


def bell(at, m, amp, pan=0):
    t = T(2.1)
    f = note(m)
    y = sum(
        osc(t, f * q) * r * np.exp(-t * (2.5 + q * 0.5))
        for q, r in [(1, 0.81), (2.005, 0.37), (3.018, 0.123), (5.07, 0.079)]
    )
    put(at, amp * y * (1 - np.exp(-150 * t)), pan, 0.37)


# Street ambience, distant engine, raindrops
t = T(30)
rain = np.interp(
    t,
    [
        0,
        1.52,
        1.75,
        4.2,
        4.7,
        13,
        15.95,
        16,
        18.55,
        18.79,
        20,
        20.23,
        23.14,
        23.54,
        25.74,
        25.95,
        30,
    ],
    [
        1,
        1,
        0.29,
        0.26,
        0.02,
        0.02,
        0,
        1,
        0.88,
        0.18,
        0.23,
        0.96,
        0.96,
        0.39,
        0.39,
        0,
        0,
    ],
)
for j in [-1, 1]:
    put(0, (noise(t, 121, 940) * 0.028 + noise(t, 980, 10300) * 0.021) * rain, j * 0.86)
    for a in rng.uniform(0, 26, 265):
        u = T(0.055)
        v = rng.uniform(880, 2980)
        put(
            a,
            (noise(u, 400, 6700) * 0.033 + 0.047 * osc(u, v, -4 * np.exp(-105 * u)))
            * np.exp(-124 * u)
            * rain[int(fs * a)],
            j * 0.75,
        )
# Notes and chords in D minor
b = 0.52174
for j, chord in enumerate(
    [
        [50, 57, 65, 76],
        [46, 53, 60, 65],
        [43, 55, 62, 69],
        [45, 52, 60, 67],
        [46, 53, 57, 64],
        [43, 50, 62, 69],
        [45, 52, 60, 64],
        [42, 54, 61, 68],
        [46, 53, 65, 69],
        [45, 52, 60, 64],
        [38, 50, 57, 65],
        [41, 48, 55, 64],
    ]
):
    at = j * 4 * b
    t = T(2.64)
    v = 0.031 if j not in [4, 5, 8, 9, 11] else 0.017
    if j == 7:
        v = 0.026
    for ind, m in enumerate(chord):
        f = note(m)
        y = (
            (osc(t, f) + 0.48 * osc(t, f * 1.003) + 0.31 * osc(t, 2 * f + 0.24))
            * (1 - np.exp(-7 * t))
            * np.clip((2.64 - t) * 2, 0, 1)
        )
        put(at, y * v, [-0.3, 0.57, -0.72, 0.44][ind])
    for k in [0, 1, 2.5, 3.5]:
        if j in [4, 8, 9, 11] and k > 0:
            continue
        t = T(0.5)
        f = note(chord[0] - 12 + (12 if k == 3.5 else 0))
        v = 0.158 if j in [2, 3, 6, 7, 10] else 0.084
        put(
            at + k * b,
            v
            * (osc(t, f) + 0.38 * osc(t, 2 * f) + 0.18 * osc(t, 3 * f))
            * np.exp(-t * 5.7)
            * np.minimum(1, t * 56),
        )
for j in range(45):
    at = j * b
    club = 8 <= j < 16
    if j in [1, 2, 4, 6, 7, 17, 18, 19, 21, 23, 26, 29, 33, 34, 36, 37, 42]:
        continue
    bump(at, 0.89 if club else 0.53)
    if club or 20 <= j < 32:
        for k in range(4):
            u = T(0.12)
            put(
                at + b * k / 4,
                noise(u, 7100, 14200)
                * np.exp(-(52 if k == 2 else 123) * u)
                * [0.017, 0.021, 0.054, 0.013][k],
                0.38 * (-1) ** k,
            )
        if j % 2 == 1:
            u = T(0.32)
            put(
                at,
                0.109 * noise(u, 960, 6400) * np.exp(-34 * u)
                + 0.088 * osc(u, 184) * np.exp(-18 * u),
                space=0.33,
            )
for j, m in enumerate([77, 76, 69, 65, 69, 76, 74, 69, 77, 76, 69, 65, 72, 69, 64, 62]):
    bell(4 * b + j * b * 0.75, m, 0.081, -0.41 if j % 2 else 0.46)
for at, m in [
    (0, 50),
    (1.6, 81),
    (8.36, 74),
    (10.1, 69),
    (11.49, 65),
    (13.07, 70),
    (16, 69),
    (18.69, 64),
    (20.12, 57),
    (22.02, 65),
    (23.26, 76),
    (24.4, 74),
    (28.45, 50),
]:
    bell(at, m, 0.093)
# window impact, fabric deceleration and the two bundles
for a, d in [
    (1.6, 0.24),
    (4.2, 0.61),
    (6.45, 0.19),
    (8.35, 0.49),
    (11.55, 0.22),
    (13.07, 0.2),
    (16, 0.4),
    (18.66, 0.25),
    (20.1, 0.28),
    (23.26, 0.4),
    (25.8, 0.4),
]:
    rise(a, d)
for a, f, g in [
    (0.012, 114, 0.62),
    (0.23, 190, 0.34),
    (1.92, 96, 0.44),
    (2.15, 380, 0.16),
    (2.35, 632, 0.11),
    (6.94, 125, 0.52),
    (7.53, 144, 0.54),
    (8.35, 63, 0.68),
    (12.81, 337, 0.3),
    (12.91, 111, 0.35),
    (16.11, 131, 0.41),
    (20.01, 126, 0.38),
    (28.5, 53, 0.37),
]:
    hit(a, f, g)
for a in [1.84, 6.6, 7.19, 15.23, 15.5]:
    t = T(0.43)
    put(a, noise(t, 190, 3960) * np.sin(t * pi / 0.43) * 0.048, 0.23)
for a in [9.07, 9.78, 10.48, 11.02, 11.65, 11.99, 12.27, 12.63]:
    t = T(0.23)
    put(a, noise(t, 97, 621) * np.exp(-23 * t) * 0.14, space=0.64)
for a in [18.89, 19.65]:
    bump(a, 0.51)
    bump(a + 0.136, 0.24)
# motor rising through gears and tires moving through water
t = T(5.65)
hz = np.interp(
    t, [0, 0.36, 1.56, 1.81, 3.59, 3.78, 5.6], [38, 85, 157, 98, 165, 119, 145]
)
ph = 2 * pi * np.cumsum(hz) / fs
y = sum(
    np.sin(ph * k + 0.12 * k) * v
    for k, v in [(0.5, 0.46), (1, 0.83), (2, 0.56), (3, 0.19), (4, 0.13), (5, 0.12)]
)
amp = np.interp(
    t, [0, 0.23, 1.08, 2.3, 3.26, 4.23, 5.55], [0, 0.13, 0.115, 0.084, 0.047, 0.034, 0]
)
put(20.09, (y + noise(t, 180, 510) * 0.48 + noise(t, 770, 6700) * 0.43) * amp, -0.13)
# Two ringback pulses and a cut to silence
for a in [25.96, 27.56]:
    t = T(0.701)
    y = osc(t, 425) + 0.145 * osc(t, 850)
    put(
        a,
        y * 0.114 * np.minimum(1, t * 56) * np.minimum(1, (0.701 - t) * 50),
        space=0.11,
    )
st = np.tanh(st * 1.33)
st /= max(abs(st).max(), 0.36)
write(sys.argv[1], fs, (st * 30300).astype("<i2"))
