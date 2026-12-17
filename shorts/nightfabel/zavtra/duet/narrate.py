"""Generate a replaceable timing read from the public-domain Russian Denis model."""

import numpy as np, os, sys, json, subprocess
from pathlib import Path
from scipy.io import wavfile
from piper_tts import PiperVoice, SynthesisConfig

cache = Path(os.environ["DUET"])
voice = PiperVoice.load(cache / "ru_RU-denis-medium.onnx")
R = 22050
lines = [
    (float(t), text)
    for t, text in (s.split("|") for s in Path("lines.txt").read_text().splitlines())
]
out = np.zeros(60 * R, dtype="f")
timing = []
for i, (t, text) in enumerate(lines):
    spoken = text
    speed = 0.94 if i in (0, 1, 5, 26, 27, 28) else 0.83
    syn = SynthesisConfig(length_scale=speed, noise_scale=0.45, noise_w_scale=0.29)
    waves = [y.audio_float_array for y in voice.synthesize(spoken, syn)]
    a = np.concatenate(waves)
    idx = np.nonzero(np.abs(a) > 0.009)[0]
    a = a[max(idx[0] - 450, 0) : idx[-1] + 920]
    duration = (lines[i + 1][0] if i + 1 < len(lines) else 60) - t
    target = min(
        2.04 if i == 29 else 2.8, duration - (0.16 if duration > 1.3 else 0.07)
    )
    ratio = len(a) / R / target
    print(
        i,
        t,
        round(len(a) / R, 2),
        round(ratio, 2),
        "".join("".join(f) for f in voice.phonemize(spoken)),
        flush=True,
    )
    if ratio > 1.0:
        a = np.frombuffer(
            subprocess.check_output(
                [
                    "ffmpeg",
                    "-loglevel",
                    "error",
                    "-f",
                    "f32le",
                    "-ar",
                    str(R),
                    "-i",
                    "-",
                    "-af",
                    f"atempo={ratio:.5f}",
                    "-f",
                    "f32le",
                    "-",
                ],
                input=a.astype("f").tobytes(),
            ),
            np.float32,
        ).copy()
    a = a[: int(R * duration) - 250]
    a *= 0.123 / (0.0001 + np.std(a))
    a[:120] *= np.linspace(0, 1, 120)
    a[-440:] *= np.linspace(1, 0, 440)
    out[round(R * t) : round(R * t) + len(a)] = a
    timing.append(dict(start=t, end=round(t + len(a) / R, 3), text=text))
wavfile.write(cache / "read.wav", R, (np.tanh(out) * 32500).astype("int16"))
Path("timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2) + "\n")
