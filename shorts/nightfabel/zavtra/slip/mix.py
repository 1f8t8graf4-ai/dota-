"""Original short cue, wet tyres, close cloth and receding shout."""

from pathlib import Path
import numpy as np, subprocess as sp, os
from scipy.signal import butter, sosfilt
from scipy.io.wavfile import write

r = 48000
w = Path(os.environ["DUET"])
gen = np.random.default_rng(42)
v = np.frombuffer(
    sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            Path(__file__).with_name("Take.flac"),
            "-ar",
            "48000",
            "-f",
            "f32le",
            "-",
        ]
    ),
    "f",
).astype(float)
t = np.arange(10 * r) / r
pi = np.pi


def ease(t, a, b):
    x = np.clip((t - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def band(x, lo, hi):
    return sosfilt(butter(3, [lo, hi], "bandpass", fs=r, output="sos"), x)


def noise(a, b):
    x = band(gen.normal(size=len(t)), a, b)
    return x / x.std()


def lag(a, d):
    k = int(d * r)
    return np.pad(a[:-k], (k, 0))


def cyc(f):
    return np.sin(np.cumsum(f * 2 * pi / r))


def boom(a, lo):
    x = np.maximum(t - a, 0)
    return (t > a) * np.sin(2 * pi * (lo * x + 1.53 * (1 - np.exp(-58 * x)))) * np.exp(-8 * x)


def pulse(a, d):
    return np.exp(-abs(t - a) / d)


# The rear-view echo dies behind glass.
shout = band(v * (t < 0.53), 220, 4900)
speaker = v * (t >= 0.53)
beds = np.zeros_like(t)
for i, f in enumerate([73.42, 110.0, 146.83, 155.56, 220.0, 277.18]):
    beds += (
        0.009
        * np.sin(2 * pi * (f * t + 0.05 * np.sin(t * (3 + i))) + i)
        * (0.61 + 0.39 * np.sin(t * 0.51 + i))
    )
for a in [0.05, 1.15, 2.1, 2.34, 3.47, 3.96, 4.92, 5.63, 6.73, 7.53, 7.78, 8.05, 9.0, 9.48]:
    beds += 0.112 * boom(a, 49 if a < 5 else 43)
    beds += noise(130, 660) * pulse(a, 0.034) * 0.023
for a in [2.068, 2.27, 2.51, 3.455, 5.58]:
    beds += noise(3100, 10900) * pulse(a, 0.022) * 0.029
    beds += noise(700, 1900) * pulse(a, 0.042) * 0.026
for a in [3.516, 5.62, 8.01]:
    x = t - a
    beds += (x > 0) * 0.023 * np.cos(2 * pi * 293.66 * x) * np.exp(-2.2 * abs(x))
    beds += (x > 0) * 0.009 * np.cos(2 * pi * 441 * x) * np.exp(-2.7 * abs(x))
phase = (
    2
    * pi
    * np.cumsum(
        (
            860
            + 660 * ease(t, 0.29, 1.99)
            + 2430 * ease(t, 5.27, 7.58)
            - 1330 * ease(t, 7.58, 7.8)
            + 1000 * ease(t, 7.8, 9.98)
        )
        / (60 * r)
    )
)
rev = sum(
    a * np.sin(phase * k + 0.09 * np.sin(2 * phase))
    for a, k in [(0.5, 2), (0.8, 4), (0.45, 6), (0.21, 8), (0.11, 12), (0.055, 18)]
)
rev = (
    (rev + 0.39 * noise(78, 267))
    * (0.012 + 0.033 * ease(t, 5.14, 5.86) + 0.022 * pulse(7.5, 0.48))
    * (1 - 0.82 * ease(t, 7.66, 9.89))
)
beds *= 1 - 0.69 * pulse(5.89, 0.25)
channels = []
for s in [-1, 1]:
    choir = 0.95 * speaker + shout * (0.93 + s * 0.08)
    for d, g in [(0.053, 0.21), (0.13, 0.135), (0.182, 0.086), (0.25, 0.055), (0.32, 0.041)]:
        choir += g * lag(shout, d + s * 0.011) + 0.16 * g * lag(speaker, d + s * 0.014)
    wet = (noise(690, 3500) * 0.007 + noise(2800, 10600) * 0.004) * (
        0.83 - 0.62 * ease(t, 1.73, 2.18) + 1.43 * ease(t, 5.44, 5.8)
    )
    for a, d in [
        (2.07, 0.09),
        (3.46, 0.11),
        (5.62, 0.11),
        (6.73, 0.19),
        (8.44, 0.32),
        (9.28, 0.18),
    ]:
        wet += noise(180, 1200) * pulse(a + s * 0.048, d) * (0.055 if a > 6 else 0.023)
    duck = 1 - 0.72 * (ease(t, 1.94, 2.07) - ease(t, 2.36, 2.50))
    dry = choir + (beds + wet + rev) * duck
    channels.append(dry * (1 - ease(t, 9.68, 10)))
write(w / "slip.wav", r, np.tanh(np.stack(channels, axis=1) * 1.44).astype("f"))
