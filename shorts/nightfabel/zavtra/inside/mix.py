"""One-minute interlock. Original score from the first edit, new sound cues in frames."""

import os
from pathlib import Path
import numpy as np
from scipy.io.wavfile import read, write
from scipy.signal import butter, sosfilt

root = Path(os.environ.get("REEL", "/tmp/nf_inside"))
sr, a = read(root / "score.wav", mmap=True)
m = a[: sr * 60].astype(float) / 32768
r = np.random.default_rng(216)
f = np.zeros_like(m)


def wave(t):
    return np.arange(int(t * sr)) / sr


def place(frame, x, gain, pan=0):
    i = round(frame / 30 * sr)
    x = x[: len(f) - i]
    f[i : i + len(x)] += x[:, None] * gain * np.sqrt([1 - pan, 1 + pan])


def hiss(t, lo, hi):
    q = sosfilt(
        butter(2, [lo, hi], fs=sr, btype="band", output="sos"), r.normal(size=len(t))
    )
    return q / np.std(q)


def swish(i, d, g=0.05, lo=210, hi=2200, p=0):
    t = wave(d)
    place(i, hiss(t, lo, hi) * np.sin(np.pi * t / d) ** 2, g, p)


def ping(i, d, g, hz, p=0):
    t = wave(d)
    place(
        i,
        np.sin(t * hz * 2 * np.pi) * np.minimum(220 * t, 1) * np.exp(-5 * t / d),
        g,
        p,
    )


def thud(i, hz, g):
    t = wave(0.39)
    place(
        i,
        (
            np.sin(2 * np.pi * (hz * t - 0.43 * np.exp(-41 * t)))
            + 0.35 * hiss(t, 240, 2400)
        )
        * np.minimum(t * 440, 1)
        * np.exp(-19 * t),
        g,
    )


for pan in [-0.84, 0.85]:
    t = wave(8.42)
    place(
        0,
        hiss(t, 550, 4500)
        * np.interp(
            t, [0, 1.8, 2.1, 4.87, 5, 8, 8.42], [0.79, 0.79, 0.23, 0.27, 1, 1, 0]
        ),
        0.038,
        pan,
    )
for i in r.uniform(0, 248, 81):
    swish(i, 0.035, 0.041, 900, 8300, r.uniform(-1, 1))
thud(5, 102, 0.46)
ping(5, 0.232, 0.13, 418)
thud(8, 67, 0.23)
swish(54, 0.37, 0.09)
t = wave(3.21)
x = 2 * np.pi * (51 * t + 16 * t * t - 26 * np.maximum(0, t - 1.42))
place(
    147,
    (np.sin(x) + 0.43 * np.sin(2 * x) + 0.38 * np.sin(4 * x) + 0.35 * hiss(t, 65, 344))
    * np.sin(t * np.pi / 3.21),
    0.154,
)
for i in range(153, 219, 8):
    thud(i, 147, 0.142)
    swish(i, 0.11, 0.058, 870, 4220, -0.55)
for i in [250, 330]:
    for j in [0, 2, 4]:
        swish(i + j, 0.068, 0.126, 510, 6700)
    ping(i, 0.13, 0.083, 940)
for i in [348, 370, 396]:
    for hz in [863, 1996, 3454]:
        ping(i, 0.87, 0.056, hz)
for i in [415, 479, 569, 646, 700, 835, 936, 1107, 1246, 1411, 1519, 1594, 1684]:
    swish(i, 0.44, 0.047)
swish(601, 0.94, 0.06, 110, 1300)
thud(630, 113, 0.14)
for i in [653, 660, 666, 670, 677, 681, 687, 691]:
    swish(i, 0.22, 0.059, 1600, 7900, -0.25)
for i in range(746, 813, 9):
    thud(i, 155, 0.085)
    ping(i, 0.18, 0.029, 260 * 2 ** (((i - 746) // 9) / 12))
for i in [1060, 1124, 1700, 1718, 1736]:
    swish(i, 0.44, 0.066, 480, 5200, 0.28)
    swish(i + 3, 0.22, 0.049, 790, 2400, -0.6)
    thud(i + 12, 91, 0.133)
for i in [1205, 1224]:
    for hz in [421, 453]:
        ping(i, 0.66, 0.074, hz)
for i in [1361, 1375, 1419]:
    thud(i, 59, 0.38)
for i in [1444, 1459, 1474, 1489, 1504, 1519]:
    thud(i, 57, 0.44)
    swish(i + 7, 0.135, 0.086, 7900, 13900, 0.32)
    ping(i, 0.41, 0.105, 110 if i < 1489 else 87)
for j, hz in enumerate([440, 523, 659, 784, 880, 1046]):
    ping(1460 + 6 * j, 0.87, 0.082, hz)
swish(1530, 3.8, 0.047, 63, 630)
swish(1580, 3.95, 0.052, 240, 1770, -0.48)
for j in range(3):
    ping(1601 + 15 * j, 0.64, 0.041, 798 - 17 * j)
thud(1752, 53, 0.355)
ping(1752, 1.6, 0.083, 196)
m *= np.interp(
    np.arange(len(m)) * 30 / sr,
    [0, 580, 640, 700, 810, 1193, 1240, 1360, 1420, 1530, 1560, 1695, 1750, 1799],
    [0.74, 0.81, 0.39, 0.39, 0.76, 0.76, 0.18, 0.18, 0.7, 0.7, 0.38, 0.32, 0.11, 0],
)[:, None]
# Enter the room on beat. Original 120 bpm club cue and a distant reverberant tail.
g = np.arange(len(m)) * 30 / sr
m *= np.interp(
    g,
    [0, 821, 842, 1080, 1130, 1350, 1410, 1530, 1543, 1799],
    [1, 1, 0.05, 0.05, 0.43, 1, 0.19, 0.04, 1, 1],
)[:, None]


def club(at, count):
    for j in range(count):
        frame = at + 15 * j
        gain = 1 if count - j > 1 else 0.68
        t = wave(0.485)
        kick = (
            (
                np.sin(2 * np.pi * (50 * t + 2.22 * (1 - np.exp(-43 * t))))
                + 0.3 * hiss(t, 1700, 5600) * np.exp(-220 * t)
            )
            * np.minimum(400 * t, 1)
            * np.exp(-9 * t)
        )
        if frame < 1350:
            place(frame, kick, 0.41 * gain)
        if j % 2 == 1:
            place(frame, hiss(t, 1240, 6230) * np.exp(-24 * t), 0.073 * gain, -0.24)
        for off in [3.75, 7.5, 11.25]:
            place(
                frame + off,
                hiss(t, 7700, 12900) * np.exp(-t * (23 if off == 7.5 else 62)),
                (0.046 if off == 7.5 else 0.022) * gain,
                0.31 * np.sin(j + off),
            )
        bass = [38, 34, 41, 36][(j // 4) % 4]
        hz = 440 * 2 ** ((bass - 69) / 12)
        osc = 2 * np.pi * hz * t
        sub = np.tanh(np.sin(osc) + 0.4 * np.sin(2 * osc) + 0.32 * np.sin(3 * osc))
        place(
            frame,
            sub * (1 - np.exp(-14 * t)) * np.minimum((0.485 - t) * 12, 1),
            0.177 * gain,
        )
        for k, key in enumerate(
            [[53, 57, 60, 64], [53, 57, 62, 65], [53, 57, 60, 67], [52, 55, 60, 62]][
                (j // 4) % 4
            ]
        ):
            w = 2 * np.pi * 440 * 2 ** ((key - 69) / 12) * t
            tone = (
                (np.sin(w) + 0.37 * np.sin(w * 2.997) + 0.55 * np.sin(w * 1.006))
                * (1 - np.exp(-20 * t))
                * np.exp(-6 * t)
            )
            for lag, weight in [(0, 0.054), (11.25, 0.019), (22.5, 0.008)]:
                place(
                    frame + lag + (7.5 if j % 2 == 0 else 0),
                    tone,
                    weight * gain,
                    0.52 * np.sin(k + lag),
                )


club(840, 15)
club(1414, 8)
for pan in [-0.67, 0.67]:
    swish(818, 8.86, 0.016, 420, 1450, pan)
    swish(1425, 3.8, 0.013, 520, 1630, pan)
    swish(246, 3.24, 0.018, 85, 950, pan)
for i in [372, 378, 380, 386, 388]:
    swish(i, 0.054, 0.034, 520, 5200, -0.4)
    ping(i, 0.03, 0.021, 1676)
swish(472, 0.48, 0.048, 145, 914, 0.29)
swish(965, 0.37, 0.056, 530, 3200)
swish(1159, 0.61, 0.039, 220, 1220)
ping(1200, 0.093, 0.041, 722)
ping(1200, 0.093, 0.041, 1301)
swish(1233, 0.53, 0.027, 220, 1010)
swish(1587, 3.59, 0.05, 89, 548, 0.62)
# Leave headroom for VO and take the edge off the cut.
fade = np.clip((1800 - g) / 6, 0, 1)[:, None]
f *= fade
for name, data in [("bed", m), ("fx", f), ("temp", m + f)]:
    write(
        root / (name + ".wav"),
        sr,
        (32767 * 0.93 * np.tanh(1.38 * data)).astype("int16"),
    )
