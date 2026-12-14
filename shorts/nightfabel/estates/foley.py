"""Small score and Foley for a seven-second cut. All sounds synthesized here."""

from world import *
from scipy.signal import butter, sosfilt
from scipy.io.wavfile import write

rng = np.random.default_rng(907)
sr = 48000
T = np.arange(7 * sr) / sr
mix = np.zeros((len(T), 2))


def sound(start, length, signal, pan=0):
    i = round(start * sr)
    t = T[: min(len(T) - i, round(length * sr))]
    mix[i : i + len(t)] += signal(t)[:, None] * np.sqrt(V([1 - pan, 1 + pan]))


def sine(x):
    return np.sin(2 * pi * x)


def air(t, l, r):
    a = sosfilt(
        butter(3, [l, r], fs=sr, btype="bandpass", output="sos"),
        rng.normal(size=len(t)),
    )
    return a / (a.std() + 1.0e-7)


def swell(t, pos, half):
    return np.exp(-(((t - pos) / half) ** 2))


def strike(t, f):
    return (
        sine(t * f) * np.exp(-3.3 * t)
        + 0.47 * sine(t * f * 2.009) * np.exp(-5 * t)
        + 0.22 * sine(t * f * 3.93) * np.exp(-8 * t)
    ) * (1 - np.exp(-300 * t))


for j in range(2):
    sound(
        0,
        7,
        lambda t: (
            0.009 * air(t, 110, 610) + 0.012 * air(t, 1200, 3900) * swell(t, 6.32, 0.68)
        ),
        j * 1.6 - 0.8,
    )
sound(0, 0.14, lambda t: 0.24 * (air(t, 350, 2400) + sine(648 * t)) * np.exp(-76 * t))
sound(
    0.025,
    1,
    lambda t: (
        0.109
        * air(t, 1600, 6600)
        * (np.abs(sine(5 * t + t**1.5 * 2)) ** 1.43 + 0.23)
        * swell(t, 0.52, 0.396)
    ),
    -0.1,
)
sound(
    0.92,
    1.31,
    lambda t: (
        0.079 * air(t, 129, 1822) * swell(t, 0.57, 0.194)
        + 0.046 * air(t, 1394, 4800) * swell(t, 0.33, 0.06)
    ),
    0.2,
)
for start, pitch in [
    (0.01, 73.41),
    (1.54, 98),
    (2.17, 73.41),
    (3.247, 87.31),
    (4.795, 65.41),
    (5.69, 73.41),
]:
    sound(start, 2.4, lambda t: 0.17 * strike(t, pitch) + 0.075 * strike(t, pitch * 2))
for j, (start, note) in enumerate(
    zip(times, [293.66, 349.23, 440, 523.25, 587.33, 698.46, 880])
):
    p = (-1) ** (j + 1) * 0.52
    sound(start, 0.66, lambda t: 0.074 * air(t, 120, 680) * swell(t, 0.168, 0.104), p)
    sound(
        start + 0.29,
        0.38,
        lambda t: (
            (0.147 * air(t, 250, 1840) + 0.17 * sine(t * (251 - 211 * t)))
            * np.exp(-36 * t)
        ),
        p,
    )
    sound(start + 0.46, 2.1, lambda t: 0.14 * strike(t, note), p * 0.68)
for j, f in enumerate([146.83, 220, 293.66, 349.23, 523.25, 659.26]):
    sound(
        3.21 + j * 0.04,
        3.8,
        lambda t: (
            0.043 * (sine(t * f) + 0.46 * sine(t * f * 1.004)) * swell(t, 2.72, 1.18)
        ),
        (-1) ** j * 0.39,
    )
sound(
    4.01,
    2.62,
    lambda t: (
        (0.112 * air(t, 48, 386) + 0.03 * air(t, 400, 2700)) * swell(t, 1.29, 0.49)
    ),
)
for start in [5.78, 6.14, 6.29]:
    sound(
        start,
        0.44,
        lambda t: (
            0.016
            * sine(t * 1740 + 390 * t * t + 30 * sine(0.7 * t))
            * swell(t, 0.109, 0.063)
        ),
        0.51,
    )
for j in range(1, 9):
    d = int(sr * (0.109 * j + 0.012 * j**0.5))
    mix[d:] += mix[:-d, ::-1] * (0.114 * 0.8**j)
mix *= np.clip((7 - T) / 0.29, 0, 1)[:, None]
write(root + "/score.wav", sr, (np.tanh(mix * 1.37) * 30000).astype("int16"))
