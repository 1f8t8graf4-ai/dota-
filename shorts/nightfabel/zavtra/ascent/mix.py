"""Sound design for the tower study. First downbeat of the project's own instrumental."""

from pathlib import Path
import sys
import numpy as np
from scipy.io.wavfile import read, write
from scipy.signal import butter, sosfilt

sr, score = read(Path(sys.argv[1]), mmap=True)
assert sr == 44100 and score.shape[1] == 2
n = round(sr * 220 / 30)
t = np.arange(n) / sr
bed = score[8 * sr : 8 * sr + n].astype(float) / 32768
rng = np.random.default_rng(34971)
fx = np.zeros_like(bed)
pi = np.pi


def noise(u, lo, hi):
    a = sosfilt(
        butter(2, [lo, hi], btype="bandpass", fs=sr, output="sos"),
        rng.normal(size=len(u)),
    )
    return a / (np.std(a) + 1.0e-7)


def add(at, y, gain, pan=0):
    i = round(at * sr)
    y = y[: min(n - i, len(y))]
    pan = np.asarray(pan)
    if pan.ndim:
        pan = pan[: len(y)]
    if not len(y):
        return
    env = np.minimum(1, np.arange(len(y)) / 52) * np.minimum(
        1, np.arange(len(y))[::-1] / 125
    )
    y = gain * env * y
    fx[i : i + len(y), 0] += y * np.sqrt(1 - pan)
    fx[i : i + len(y), 1] += y * np.sqrt(1 + pan)


def pulse(at, hz, vol, d=0.14, pan=0):
    u = np.arange(round(sr * d * 4)) / sr
    x = np.sin(2 * pi * (hz * u + 1.86 * (1 - np.exp(-53 * u)))) + 0.31 * np.sin(
        4 * pi * hz * u
    )
    add(at, x * np.exp(-u / d), vol, pan)


def slide(at, d, amp, sign):
    u = np.arange(round(sr * d)) / sr
    a = np.sin(pi * u / d) ** 3
    x = (
        0.63 * noise(u, 77, 283)
        + 0.22 * noise(u, 460, 1500)
        + 0.10 * noise(u, 1300, 3700)
    )
    add(at, x * a, amp, sign * 0.77 * np.cos(pi * u / d))


for pan in [-0.76, 0.76]:
    add(
        0,
        noise(t, 140, 1300)
        * np.interp(
            t,
            [0, 1.3, 1.9, 3.55, 3.84, 5.6, 7.32],
            [0.41, 0.7, 0.34, 1, 0.08, 0.08, 0.03],
        ),
        0.016,
        pan,
    )
slide(0, 0.64, 0.041, 1)
slide(0.93, 0.68, 0.069, -1)
slide(2.42, 1.30, 0.084, 1)
slide(3.35, 0.61, 0.038, -1)
slide(4.745, 0.886, 0.072, -1)
for at in [0.19, 1.46, 3.80, 5.43, 6.53]:
    pulse(at, 62, 0.119)
for k, (at, freq) in enumerate([(0.18, 440), (1.469, 659.26), (3.821, 587.33)]):
    u = np.arange(round(sr * 0.91)) / sr
    # a short glassy partial, like the chime of the lift
    g = sum(
        0.53**j * np.sin(2 * pi * freq * h * u) * np.exp(-u * (5 + 4 * j))
        for j, h in enumerate([1.0, 2.0, 3.022, 5.113])
    )
    add(at, g, 0.037, (-1) ** k * 0.2)
    add(at + 0.137, g, 0.009, -((-1) ** k) * 0.54)
for i in [1.209, 1.251, 1.292, 1.337, 2.919, 2.983, 3.064, 3.162]:
    u = np.arange(3700) / sr
    add(i, noise(u, 310, 1340) * np.exp(-u * 51), 0.031)
# Glazing gives way to the damped office on the next beat.
u = np.arange(sr) / sr
add(3.645, noise(u, 117, 470) * np.exp(-u * 9), 0.046)
pulse(3.71, 95, 0.062, 0.075)
# Fine leather over paper. Closely spaced high and low scratches, then the weight of the board.
for at, d, hz, k in [
    (5.976, 0.219, 710, 0.022),
    (6.084, 0.32, 590, 0.047),
    (6.187, 0.416, 1160, 0.046),
    (6.383, 0.293, 670, 0.035),
]:
    u = np.arange(round(d * sr)) / sr
    a = np.sin(pi * u / d) ** 1.43
    add(at, noise(u, hz, 6600) * a * (0.79 + 0.18 * noise(u, 40, 120)), k, 0.43 - u / d)
pulse(6.626, 143, 0.109, 0.066, -0.45)
add(6.611, noise(u, 180, 1670) * np.exp(-u * 43), 0.068, -0.46)
add(6.656, noise(u, 1900, 7240) * np.exp(-u * 27), 0.022, -0.52)
for delay, k in [(0.041, 0.13), (0.082, 0.055), (0.16, 0.038)]:
    off = round(delay * sr)
    fx[off:] += k * fx[:-off, ::-1]
duck = np.interp(
    t,
    [0, 2.84, 3.5, 3.83, 4.30, 5.56, 6.0, 6.6, 7.12],
    [0.7, 0.70, 0.41, 0.58, 0.64, 0.72, 0.44, 0.47, 0.23],
)
mix = bed * duck[:, None] + fx
mix *= np.interp(t, [0, 0.008, 7.11, 7.33], [0, 1, 1, 0])[:, None]
sig = np.tanh(mix * 1.41) * 0.945
write(Path(sys.argv[2]), sr, np.int16(sig * 32767))
