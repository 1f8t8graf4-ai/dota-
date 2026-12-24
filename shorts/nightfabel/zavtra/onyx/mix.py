"""Rhythmic timing pass, original score by NightFabel. No API calls."""

from pathlib import Path
import numpy as np, os, subprocess, json
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly

cache = Path(os.environ["DUET"])
r = 44100
rng = np.random.default_rng(863)
score = wavfile.read(cache / "score.wav", mmap=True)[1][: 60 * r].astype("f") / 32768
voice = resample_poly(wavfile.read(cache / "read.wav")[1].astype("f") / 32768, 2, 1)
voice = sosfilt(butter(2, 70, "high", fs=r, output="sos"), voice)
t = np.arange(r * 60) / r
pi = np.pi


def env(x, a, b):
    q = np.clip((x - a) / (b - a), 0, 1)
    return q * q * (3 - 2 * q)


score *= np.interp(
    t,
    [0, 3, 7, 9, 16, 20, 27, 32, 39.86, 40.45, 41.49, 49.57, 49.81, 55, 57, 59.5, 60],
    [
        0.19,
        0.16,
        0.28,
        0.215,
        0.21,
        0.23,
        0.17,
        0.22,
        0.21,
        0.12,
        0,
        0,
        0.2,
        0.17,
        0.1,
        0.085,
        0,
    ],
)[:, None]
scores = score


def add(start, source, pan=0):
    i = round(start * r)
    n = min(len(source), len(score) - i)
    scores[i : i + n] += np.float32(source[:n, None]) * np.sqrt(
        np.array([[1 - pan, 1 + pan]])
    )


def noise(sec, low, high):
    v = rng.normal(size=int(r * sec))
    v = sosfilt(butter(2, [low, high], btype="bandpass", fs=r, output="sos"), v)
    return v / (np.std(v) + 0.0001)


def wind(a, b, v=0.042, hz=1400, pan=0):
    x = np.arange(int(b * r)) / r
    add(a, noise(b, 135, hz) * np.sin(x * pi / b) ** 1.85 * v, pan)


def tone(at, d, hz, vol, dt, pan=0):
    x = np.arange(int(r * d)) / r
    add(
        at,
        np.sin(2 * pi * x * hz)
        * np.exp(-x / dt)
        * env(x, 0, 0.003)
        * env(x, d, d - 0.014)
        * vol,
        pan,
    )


def hit(at, v, h=70, pan=0):
    x = np.arange(int(0.53 * r)) / r
    add(
        at,
        v
        * np.exp(-x * 10)
        * np.sin(2 * pi * (h * x + 1.6 * (1 - np.exp(-87 * x))))
        * env(x, 0, 0.0018),
        pan,
    )
    wind(at, 0.045, v * 0.39, 4400, pan)


for pan in [-0.63, 0.69]:
    b = 8.84
    x = np.arange(int(b * r)) / r
    add(
        0,
        noise(b, 450, 8800) * (0.0055 + 0.005 * env(x, 5, 6)) * env(x, 8.67, 8.1),
        pan,
    )

# Interior glass and wet road.
for at in [0.425, 0.736]:
    hit(at, 0.218 if at < 0.5 else 0.098, 143, -0.19)
    tone(at, 0.31, 480, 0.045, 0.086, -0.27)
    tone(at, 0.17, 1031, 0.031, 0.043)
wind(0.33, 0.19, 0.032, 4700)
wind(1.967, 0.52, 0.025, 1920, -0.32)
wind(3.028, 0.45, 0.013, 6210, 0.44)
for pan in [-0.42, 0.45]:
    x = np.arange(int(3.374 * r)) / r
    v = 2 * pi * (45 * x + 14 * x * x + 0.67 * np.sin(x * 5))
    add(
        5.04,
        (np.sin(v) + 0.27 * np.sin(2 * v) + 0.22 * noise(3.374, 110, 562))
        * 0.062
        * np.sin(x * pi / 3.374) ** 1.43,
        pan,
    )
    wind(5.337, 0.67, 0.026, 8700, pan)
    wind(6.10, 0.37, 0.036, 4830, pan)
hit(6.07, 0.145, 88)
for i in range(4):
    hit(6.61 + 0.28 * i, 0.083 - 0.012 * i, 112, -0.41 + 0.11 * i)
    wind(6.60 + 0.28 * i, 0.104, 0.018, 5100, -0.36 + 0.1 * i)
wind(8.06, 0.83, 0.038, 1630, 0.31)
tone(8.59, 1.14, 369.99, 0.048, 0.35, 0.27)
tone(8.59, 0.66, 554.36, 0.031, 0.27, -0.23)
for at in [
    10.43,
    11.86,
    13.50,
    14.95,
    16.67,
    20.23,
    22.86,
    25.8,
    27.28,
    30.0,
    34.51,
    35.86,
    39.86,
]:
    wind(at, 0.42, 0.019, 2400, 0.41 if at % 2 < 1 else -0.41)
for at, h in [
    (10.96, 86),
    (12.16, 112),
    (13.84, 123),
    (17.12, 66),
    (18.93, 94),
    (32.68, 142),
    (33.79, 186),
]:
    hit(at, 0.077, h)
    tone(at, 0.48, h * 3, 0.036, 0.103)
hit(20.944, 0.215, 97)
wind(20.87, 0.14, 0.038, 4900)
wind(22.91, 0.37, 0.026, 6540)


def pen(at, rate):
    for a, b in [
        (0, 0.12),
        (0.115, 0.17),
        (0.257, 0.06),
        (0.325, 0.16),
        (0.51, 0.21),
        (0.73, 0.09),
        (0.81, 0.26),
    ]:
        wind(at + a * rate, b * rate, 0.023, 8100, -0.17 + a * 0.32)
        tone(at + a * rate, 0.066, 1336 + 270 * a, 0.009, 0.018)


pen(23.56, 1.28)
for k in range(7):
    hit(26.25 + 0.094 * k, 0.054, 167 + 13 * k, (k - 4) * 0.109)
hit(27.5, 0.117, 81)
# A little air in the restaurant, paper snapping flat.
for p in [-0.6, 0.6]:
    wind(27.16, 4.87, 0.007, 1400, p)
tone(29.33, 0.75, 1740, 0.014, 0.21, 0.23)
tone(29.33, 0.58, 2110, 0.011, 0.16, 0.28)
hit(30.24, 0.099, 84)
wind(30.08, 0.97, 0.027, 4460)
for i in range(3):
    wind(30.34 + i * 0.19, 0.28, 0.021, 6850)
hit(36.07, 0.142, 66)
wind(35.81, 0.44, 0.024, 7110)
hit(39.1, 0.083, 143)
for k in [421, 448]:
    tone(41.016, 0.53, k, 0.034, 0.45, 0.26)
hit(41.73, 0.062, 147, 0.2)
wind(41.8, 2.81, 0.0016, 2980)
pen(45.046, 0.956)
wind(46.43, 0.68, 0.032, 4660)
# The club is imagined for precisely five beats, then the room cuts to paper.
beat = 0.5
for i in range(5):
    a = 47.07 + i * beat
    hit(a, 0.27, 53)
    x = np.arange(int(r * beat)) / r
    gate = env(x, 0.04, 0.18) * env(x, 0.48, 0.35)
    add(a, gate * (np.sin(2 * pi * 55 * x) + 0.36 * np.sin(2 * pi * 110 * x)) * 0.091)
    for k in range(2):
        wind(a + 0.236 + 0.125 * k, 0.068, 0.018, 12800, 0.46 * (-1) ** k)
        tone(
            a + 0.105 + 0.242 * k,
            0.245,
            [440, 554.37, 659.26, 830.61][(2 * i + k) % 4],
            0.053,
            0.118,
            0.41 * (-1) ** k,
        )
    if i % 2:
        wind(a, 0.121, 0.046, 7400)

hit(49.57, 0.238, 67)
wind(49.53, 0.145, 0.041, 3105)
for k in range(6):
    hit(51.24 + 0.14 * k, 0.074, 158 - 11 * k)
for at in [51.64, 53.35, 54.47, 56.92, 57.69, 59.18]:
    hit(at, 0.101, 80)
for at in [54.59, 55.09, 55.67, 56.21, 58.67]:
    wind(at, 0.47, 0.029, 7120, -0.26)
hit(59.46, 0.087, 236, 0.36)
tone(59.45, 0.31, 1810, 0.031, 0.13, 0.36)
scores[-4900:] *= np.linspace(1.0, 0.0, 4900)[:, None]
mix = np.tanh(voice[:, None] * 1.18 + scores) * 0.96
wavfile.write(cache / "pre.wav", r, (mix * 32767).astype("int16"))
base = ["ffmpeg", "-hide_banner", "-y", "-i", str(cache / "pre.wav"), "-af"]
opt = "loudnorm=I=-14:TP=-1.65:LRA=8"
part = subprocess.check_output(
    base + [opt + ":print_format=json", "-f", "null", "-"], stderr=subprocess.STDOUT
).decode()
measure = json.loads(part[part.rindex("{") : part.rindex("}") + 1])
print(measure)
params = ":".join(
    f"measured_{k}=" + measure["input_" + k.lower()]
    for k in ["I", "LRA", "TP", "thresh"]
)
subprocess.run(
    base
    + [
        opt + ":" + params + ":offset=" + measure["target_offset"] + ":linear=true",
        "-ar",
        "48000",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-t",
        "60",
        str(cache / "mix.m4a"),
    ],
    check=True,
)
