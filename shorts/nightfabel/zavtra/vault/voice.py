"""Generate and fit a separate guide take. Models stay outside the repository."""

import numpy as np, os, subprocess as sp
from pathlib import Path
from scipy.io import wavfile
from piper import PiperVoice, SynthesisConfig

here = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
voices = {}
r = 48000


def synth(n, text, duration):
    key = "denis" if n in [1, 28, 29] else "dmitri"
    if key not in voices:
        voices[key] = PiperVoice.load(cache / f"ru_RU-{key}-medium.onnx")
    engine = voices[key]
    rate = engine.config.sample_rate
    raw = np.concatenate(
        [
            q.audio_float_array
            for q in engine.synthesize(
                text, SynthesisConfig(length_scale=1.05, noise_scale=0.49, noise_w_scale=0.56)
            )
        ]
    )
    good = np.flatnonzero(abs(raw) > 0.007)
    raw = raw[max(0, good[0] - 400) : good[-1] + 1000]
    speed = max(0.94, len(raw) / rate / duration)
    print(n, round(speed, 2), text, flush=True)
    if n == 29:
        speed = max(len(raw) / rate / duration, speed * 0.91)
    fx = f"atempo={speed},aresample=48000,highpass=f=78,equalizer=f=255:t=q:w=1.5:g=-1.8,equalizer=f=3300:t=q:w=1.5:g=1.6,acompressor=threshold=0.11:ratio=3:attack=7:release=90"
    y = np.frombuffer(
        sp.check_output(
            f"ffmpeg -v error -f f32le -ar {rate} -i - -af {fx} -f f32le -".split(),
            input=raw.astype("f").tobytes(),
        ),
        "f",
    ).astype(float)
    y = y[: round(duration * r)]
    y[:145] *= np.linspace(0, 1, 145)
    y[-480:] *= np.linspace(1, 0, 480)
    y *= 0.14 / (np.mean(y * y) ** 0.5)
    return y


original = np.frombuffer(
    sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            here.parent / "cast3d/Take.flac",
            "-ar",
            str(r),
            "-f",
            "f32le",
            "-",
        ]
    ),
    "f",
).copy()
for a, b in [(13.82, 15.23), (23.65, 26.21), (43.74, 46.06)]:
    original[round(a * r) : round(b * r)] = 0
for a, d, n, s in [
    (13.855, 1.365, 9, "Пятьсот тысяч евро в год."),
    (23.68, 2.51, 15, "Твоя подпись. Кредит на двадцать четыре миллиона евро."),
    (43.79, 0.344, 28, "Макс..."),
    (44.28, 0.47, 28, "У меня..."),
    (45.06, 0.97, 29, "Всего триста!"),
]:
    y = synth(n, s, d)
    if n in [28, 29]:
        y = y * np.linspace(1.05, 0.82, len(y))
    original[round(a * r) : round(a * r) + len(y)] = np.tanh(y)
wavfile.write(cache / "vault.wav", r, np.int16(original * 32767))
sp.run(["ffmpeg", "-v", "error", "-y", "-i", cache / "vault.wav", here / "Read.flac"], check=True)
