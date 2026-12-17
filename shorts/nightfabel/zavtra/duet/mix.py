"""One identical soundtrack for the two edits. No API calls."""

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
    [0, 3, 7, 9, 16, 20, 27, 32, 41, 42.33, 43, 51.10, 51.21, 55, 57, 59.5, 60],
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
for at in [0.18, 0.43]:
    hit(at, 0.177, 159, -0.24)
    tone(at, 0.23, 628, 0.042, 0.087, -0.31)
    tone(at, 0.27, 1122, 0.018, 0.052)
for at in [
    2.07,
    5.08,
    8.12,
    10.48,
    12.88,
    14.7,
    16.69,
    20.87,
    23.14,
    26.45,
    28.28,
    31.29,
    36.03,
    37.18,
    41.45,
]:
    wind(at, 0.42, 0.023, 2300, (-0.58 if at % 2 < 1 else 0.58))
wind(2.85, 0.55, 0.013, 7300)
x = np.arange(int(2.9 * r)) / r
phase = 2 * pi * (57 * x + 23 * x * x)
add(
    5.56,
    (np.sin(phase) + 0.49 * np.sin(phase * 2) + noise(2.9, 76, 571) * 0.29)
    * np.sin(pi * x / 2.9) ** 1.3
    * 0.068,
)
for i in range(7):
    hit(5.38 + 0.27 * i, 0.058, 124, -0.36 + i * 0.1)
    wind(5.4 + 0.27 * i, 0.104, 0.019, 5500, -0.4 + i * 0.1)
for at, p in [
    (8.6, 369.99),
    (10.83, 493.88),
    (12.04, 554.36),
    (13.56, 739.98),
    (17.12, 246.94),
    (19.03, 184.997),
    (33.85, 493.88),
    (35.03, 739.98),
]:
    tone(at, 0.82, p, 0.036, 0.225, 0.25)
    tone(at, 0.42, p * 3, 0.015, 0.1, -0.28)
    hit(at, 0.048, 91)
hit(21.69, 0.195, 95)
wind(21.612, 0.16, 0.045, 4600)
wind(23.41, 0.4, 0.027, 8010)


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


pen(24.37, 1.35)
for k in range(9):
    hit(27 + 0.092 * k, 0.052, 150 + 26 * k, (k - 4) * 0.11)
hit(28.55, 0.14, 73)
hit(31.85, 0.089, 115)
wind(32.03, 0.86, 0.021, 4200)
hit(37.49, 0.14, 66)
for k in range(4):
    tone(40.61 + 0.102 * k, 0.23, 335 + 61 * k, 0.04, 0.05, -0.21)
for k in (421, 448):
    tone(42.4, 0.51, k, 0.039, 0.41, 0.26)
hit(43.13, 0.061, 156, 0.21)
wind(43.34, 2.88, 0.0028, 5200)
pen(46.44, 1.23)
wind(47.86, 0.79, 0.026, 3850)
# The club is imagined for precisely five beats, then the room cuts to paper.
beat = 0.5
for i in range(5):
    a = 48.6 + i * beat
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
hit(51.104, 0.198, 63)
wind(51.079, 0.16, 0.036, 2900)
for k in range(6):
    hit(52.73 + k * 0.141, 0.065, 190 - 18 * k)
for a in [53.5, 55.16, 56.32, 58.74, 59.56]:
    hit(a, 0.104, 83)
for a in [56.46, 57.22, 57.87, 58.49, 59.28]:
    wind(a, 0.36, 0.025, 7400)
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
