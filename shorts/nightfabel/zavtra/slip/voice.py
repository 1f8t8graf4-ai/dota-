"""Scratch read. Optional, use supplied Take.flac for the reproducible mix."""

from piper import PiperVoice, SynthesisConfig
import os, subprocess as sp, numpy as np
from pathlib import Path

w = Path(os.environ["DUET"])
voices = {}
r = 48000
voice = np.zeros(10 * r)
for k, (a, b, words) in enumerate(
    [
        (0.02, 0.52, "Макс!"),
        (0.565, 2.4, "За тобой бежит твой лучший друг."),
        (2.54, 5.63, "В сумке — его последние триста тысяч долларов."),
        (5.93, 7.99, "Так почему ты жмёшь на газ?"),
    ]
):
    v = "denis" if k == 0 else "dmitri"
    if v not in voices:
        voices[v] = PiperVoice.load(w / f"ru_RU-{v}-medium.onnx")
    engine = voices[v]
    rate = engine.config.sample_rate
    raw = np.concatenate(
        [
            q.audio_float_array
            for q in engine.synthesize(
                words, SynthesisConfig(length_scale=1.02, noise_scale=0.54, noise_w_scale=0.68)
            )
        ]
    )
    i = np.flatnonzero(abs(raw) > 0.006)
    raw = raw[max(0, i[0] - 400) : i[-1] + 800]
    speed = 1.07 if k == 0 else 0.927
    rate = round(rate * speed)
    tempo = max(0.91, len(raw) / rate / (b - a - 0.02))
    y = np.frombuffer(
        sp.check_output(
            f"ffmpeg -v error -f f32le -ar {rate} -i - -af aresample=48000,atempo={tempo},highpass=f=82,equalizer=f=255:t=q:w=1.5:g=-1.2,equalizer=f=3300:t=q:w=1.4:g=2.3,acompressor=threshold=0.1:ratio=3:attack=7:release=90 -f f32le -".split(),
            input=raw.astype("f").tobytes(),
        ),
        "f",
    ).astype(float)
    print(a, b, len(y) / r)
    y = y[: round((b - a) * r)]
    y[-240:] *= np.linspace(1, 0, 240)
    voice[round(a * r) : round(a * r) + len(y)] = y * 0.129 / np.sqrt(np.mean(y * y))
sp.run(
    "ffmpeg -y -v error -f f32le -ar 48000 -i - -sample_fmt s16".split()
    + [Path(__file__).with_name("Take.flac")],
    input=np.tanh(voice).astype("f").tobytes(),
    check=True,
)
