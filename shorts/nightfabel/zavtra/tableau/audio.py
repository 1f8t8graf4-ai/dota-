"""60 s / 30 fps. Keep the existing Denis read, insert one fresh line and re-score the cut."""

from pathlib import Path
import os, shutil, subprocess as sp, sys, json
from scipy.io import wavfile
from scipy.signal import resample_poly, butter, sosfilt
import numpy as np
from math import pi

here = Path(__file__).resolve().parent
z = here.parent
w = Path(os.environ["DUET"]).resolve()
os.environ["CACHE"] = str(w)
for sub, names in [
    ("duet", ["Denis.flac", "timing.json"]),
    ("onyx", ["speech.py", "cue0.wav", "cue1.wav", "cue2.wav"]),
]:
    (w / sub).mkdir(exist_ok=True)
    for name in names:
        shutil.copyfile(z / sub / name, w / sub / name)
sp.run([sys.executable, w / "onyx/speech.py"], check=True)
if not (w / "score.wav").exists():
    sp.run([sys.executable, z / "sound.py"], check=True)
r = 44100
rng = np.random.default_rng(907)


def env(t, a, b):
    u = np.clip((t - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


orig = resample_poly(wavfile.read(w / "read.wav")[1].astype(float) / 32768, 2, 1)[: 60 * r]
v = orig.copy()
v[round(34.8 * r) : round(49.57 * r)] = 0
v[round(36.8 * r) : round(49.57 * r)] = orig[round(34.8 * r) : round(47.57 * r)]
cue = here / "investment.wav"
if not cue.exists():
    from piper import PiperVoice, SynthesisConfig

    voice = PiperVoice.load(w / "ru_RU-denis-medium.onnx")
    cfg = SynthesisConfig(length_scale=0.88, noise_scale=0.32, noise_w_scale=0.20)
    a = np.concatenate(
        [
            q.audio_float_array
            for q in voice.synthesize("В клуб вложили больше двух миллионов.", cfg)
        ]
    )
    ix = np.nonzero(np.abs(a) > 0.008)[0]
    a = a[max(0, ix[0] - 400) : ix[-1] + 820]
    wavfile.write(cue, 22050, np.int16(a * 30000))
a = resample_poly(wavfile.read(cue)[1].astype(float) / 32768, 2, 1)
print("Investment duration", len(a) / r)
investment_duration = len(a) / r
assert investment_duration < 1.94
v[int(34.85 * r) : int(34.85 * r) + len(a)] = a * 0.96
v = sosfilt(butter(2, 70, "high", fs=r, output="sos"), v)
t = np.arange(r * 60) / r
m = wavfile.read(w / "score.wav", mmap=True)[1][: len(t)].astype(float) / 32768
m *= np.interp(
    t,
    [0, 3, 7, 9, 16, 20, 28, 32, 34.8, 36.64, 37.3, 40, 43.35, 43.8, 47, 49.57, 54, 57, 59.7, 60],
    [
        0.15,
        0.14,
        0.24,
        0.21,
        0.21,
        0.24,
        0.14,
        0.18,
        0.22,
        0.29,
        0.12,
        0.17,
        0.055,
        0.018,
        0.02,
        0.15,
        0.13,
        0.11,
        0.08,
        0,
    ],
)[:, None]


def add(at, y, pan=0):
    i = round(r * at)
    n = min(len(y), len(m) - i)
    m[i : i + n] += y[:n, None] * np.sqrt([1 - pan, 1 + pan])


def tone(at, d, h, vol, pan=0):
    x = np.arange(int(r * d)) / r
    add(at, np.sin(2 * pi * h * x) * env(x, 0, 0.005) * np.exp(-5 * x / d) * vol, pan)


def noise(at, d, l, h, g, p=0):
    a = sosfilt(
        butter(2, [l, h], fs=r, btype="bandpass", output="sos"), rng.normal(size=int(r * d))
    )
    add(at, a / np.std(a) * g * np.sin(np.linspace(0, pi, len(a))) ** 1.5, p)


def knock(at, h, g):
    tone(at, 0.29, h, g)
    tone(at, 0.16, h * 3.1, g * 0.25)
    noise(at, 0.039, 300, 4600, g * 0.36)


for p in [-0.55, 0.55]:
    noise(0, 8.5, 340, 8900, 0.007, p)
    noise(27.14, 5, 220, 1360, 0.006, p)
    noise(42.9, 6.1, 130, 1650, 0.002, p)
for a in [0.426, 0.732]:
    knock(a, 148, 0.17)
noise(2.07, 0.52, 70, 570, 0.018)
noise(4.41, 0.4, 950, 5500, 0.009)
x = np.arange(int(3.28 * r)) / r
add(5.43, 0.059 * np.sin(2 * pi * (45 * x + 18 * x * x)) * np.sin(pi * x / 3.28) ** 1.5)
for at in [5.82, 6.11, 6.41, 6.69, 6.99, 7.27]:
    noise(at, 0.14, 410, 4600, 0.016)
    knock(at, 103, 0.053)
for at in [
    8.6,
    12.12,
    15.3,
    17.1,
    19.05,
    21.88,
    27.53,
    31.72,
    32.67,
    33.76,
    38.09,
    41.08,
    49.56,
    51.57,
    54.49,
    57.4,
]:
    knock(at, 72, 0.084)
for at in [21.37, 26.24, 30.36, 38.2, 54.57, 54.96, 55.41, 56.98, 58.74]:
    noise(at, 0.24, 670, 4800, 0.012)
for at in [25.01, 41.17, 47.51, 57.92]:
    for j in range(6):
        noise(at + 0.13 * j, 0.11, 1340, 6500, 0.013, j * 0.07)
for k in [1420, 2080]:
    tone(29.24, 0.46, k, 0.018)
for k in range(5):
    at = 34.78 + 0.48 * k
    knock(at, 54, 0.172)
    tone(at + 0.16, 0.32, [440, 554, 660, 830, 660][k], 0.028, 0.45 * (-1) ** k)
    noise(at + 0.24, 0.08, 5100, 11700, 0.016)
for k in [425, 453]:
    tone(42.94, 0.49, k, 0.022)
knock(59.18, 98, 0.11)
m = np.tanh(m + v[:, None] * 1.18) * 0.96
m[-3000:] *= np.linspace(1, 0, 3000)[:, None]
wavfile.write(w / "film.wav", r, np.int16(m * 32767))
cues = json.loads((z / "onyx/timing.json").read_text(encoding="utf-8"))
for e in cues[22:30]:
    for k in ["start", "end"]:
        e[k] += 2
cues.insert(
    22,
    dict(
        start=34.85, end=34.85 + investment_duration, text="В клуб вложили больше двух миллионов."
    ),
)


def tc(t):
    m = round(t * 1000)
    return f"00:00:{m//1000:02d},{m%1000:03d}"


(here / "Zavtra-Tableau.srt").write_text(
    "".join(
        f"{i+1}\n{tc(q['start'])} --> {tc(q['end'])}\n{q['text']}\n\n" for i, q in enumerate(cues)
    ).rstrip() + "\n",
    encoding="utf-8",
)
