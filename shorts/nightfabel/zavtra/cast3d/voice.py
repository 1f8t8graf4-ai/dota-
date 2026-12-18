"""Generate and fit a separate guide take. Models stay outside the repository."""

import numpy as np, os, re, subprocess as sp
from pathlib import Path
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
from piper import PiperVoice, SynthesisConfig

here = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
voices = {}
r = 48000
mixed = np.zeros(60 * r)


def seconds(t):
    m, s = t.split(":")[-2:]
    return 60 * int(m) + float(s.replace(",", "."))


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
                text, SynthesisConfig(length_scale=0.942, noise_scale=0.49, noise_w_scale=0.56)
            )
        ]
    )
    good = np.flatnonzero(abs(raw) > 0.007)
    raw = raw[max(0, good[0] - 400) : good[-1] + 1000]
    speed = max(0.94, len(raw) / rate / duration)
    print(n, round(speed, 2), text, flush=True)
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


for entry in (
    (here.parent / "tableau/Zavtra-Tableau.srt")
    .read_text(encoding="utf-8-sig")
    .strip()
    .split("\n\n")
):
    n, span, text = entry.splitlines()
    n = int(n)
    a, b = map(seconds, span.split(" --> "))
    text = text.lstrip("— ").replace("«", "").replace("»", "")
    # Fit the pause before the turn and keep the story beats on their original frames.
    take = synth(n, text, b - a)
    k = round(a * r)
    mixed[k : k + len(take)] = take
wavfile.write(cache / "take3d.wav", r, np.int16(np.tanh(mixed) * 32767))
sp.run(
    ["ffmpeg", "-v", "error", "-y", "-i", cache / "take3d.wav", here / "Take.flac"], check=True
)
