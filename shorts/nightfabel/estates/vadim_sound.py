"""Air inside the car, tyres on wet paving and footfalls. No sampled speech."""

import sys
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io.wavfile import write
from vadim import N, plants

sr = 48000
t = np.arange(N * sr // 30) / sr
rng = np.random.default_rng(42)


def band(low, high):
    n = sosfilt(
        butter(3, [low, high], fs=sr, btype="band", output="sos"),
        rng.normal(size=t.shape),
    )
    return n / n.std()


def env(a, b):
    v = np.clip((t - a) / (b - a), 0, 1)
    return v * v * (3 - 2 * v)


def burst(x, d):
    y = np.maximum(0, t - x)
    return np.minimum(y * 1000, 1) * np.exp(-y / d)


def wave(f):
    return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape)) / sr)


outside = env(2.48, 2.565)
rev = env(2.07, 3.83)
far = env(3.76, 5.92)
rpm = (32 + 42 * rev - 26 * env(3.92, 4.23) + 12 * far) * (1 - 0.18 * far)
engine = (
    (0.04 + 0.067 * rev)
    * (1 - 0.98 * far)
    * (
        wave(rpm * 2)
        + 0.55 * wave(rpm * 4)
        + 0.32 * wave(rpm * 6)
        + 0.33 * band(87, 190)
    )
)
tyres = env(2.3, 3.8) * (1 - far) * (0.052 * band(240, 2600) + 0.025 * band(2700, 6300))
steps = np.zeros_like(t)
if "--run" in sys.argv:
    from stride import marks

    plants = [(f / 30, heel) for f, _, heel, _, _ in marks[1:]]
for i, (x, _) in enumerate(plants[1:]):
    power = [0.75, 1, 1.1, 1.2, 1.2, 1.1, 1, 0.83, 0.57][i]
    steps += power * (
        burst(x, 0.042)
        * (0.18 * wave(106 + 64 * burst(x, 0.029)) + 0.08 * band(180, 617))
        + burst(x + 0.012, 0.052) * 0.063 * band(1300, 5780)
    )
steps += burst(0.59, 0.051) * (0.14 * wave(142) + 0.059 * band(300, 934))
steps += burst(2.392, 0.083) * 0.055 * band(425, 1750)
stereo = []
for s in (-1, 1):
    rain = (0.016 * band(300, 2000) + 0.017 * band(2000, 8750)) * (
        0.51 + outside * 0.51
    )
    for _ in range(128):
        p = rng.integers(0, len(t) - 2400)
        q = t[:2400]
        rain[p : p + 2400] += (
            rng.uniform(0.009, 0.058)
            * np.sin(q * 2 * np.pi * rng.uniform(870, 3600))
            * np.exp(-q * 132)
        )
    stereo.append(
        rain + steps * (1 - 0.18 * s) + (0.32 * s * rev + 1) * (engine + tyres)
    )
mix = (
    np.tanh(np.stack(stereo, axis=1) * 1.5)
    * (env(0, 0.045) * (1 - env(6.13, 6.50)))[:, None]
)
write(sys.argv[1], sr, (mix * 28700).astype("int16"))
