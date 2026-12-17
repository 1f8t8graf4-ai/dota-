"""Frame-aligned timing read. Preserve breaths. Do not synthesize a user's voice."""

import json, os, subprocess as sp
from pathlib import Path
import numpy as np
from scipy.io import wavfile

here = Path(__file__).parent
tmp = Path(os.environ["DUET"])
origin = here.parent / "duet"
rate = 22050
sp.run(
    [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-i",
        str(origin / "Denis.flac"),
        str(tmp / "denis.wav"),
    ],
    check=True,
)
raw = wavfile.read(tmp / "denis.wav")[1]
old = json.loads((origin / "timing.json").read_text())
starts = [
    0.13,
    0.77,
    2.38,
    4.36,
    5.97,
    8.65,
    10.94,
    12.10,
    13.87,
    15.29,
    17.10,
    18.86,
    20.54,
    21.88,
    23.69,
    26.24,
    27.5,
    28.67,
    30.12,
    31.72,
    32.62,
    33.72,
    34.8,
    37.57,
    39.13,
    40.31,
    41.81,
    43.04,
    44.11,
    45.53,
    49.57,
    51.61,
    53.35,
    54.48,
    55.94,
    57.39,
    58.8,
    60.0,
]
special = {
    7: (2, "Ты вице-президент крупного банка."),
    35: (0, "А подпись под кредитом чья?"),
    36: (1, "Заявление об увольнении."),
}
new = []
speech = np.zeros(rate * 60, dtype=np.int16)
for k, (t, end) in enumerate(zip(starts, starts[1:])):
    if k in special:
        i, text = special[k]
        data = wavfile.read(here / f"cue{i}.wav")[1]
    else:
        cue = old[k]
        text = cue["text"]
        data = raw[round(rate * cue["start"]) : round(rate * cue["end"])]
    if k in (0, 26, 27):
        text = "— " + text
    if k == 28:
        text = "Слышишь? «Всего»."
    maxlen = int((end - t - 0.068) * rate)
    if len(data) > maxlen:
        data = np.frombuffer(
            sp.check_output(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-f",
                    "s16le",
                    "-ar",
                    str(rate),
                    "-i",
                    "-",
                    "-af",
                    "atempo=%.6f" % (len(data) / maxlen),
                    "-f",
                    "s16le",
                    "-",
                ],
                input=data.tobytes(),
            ),
            np.int16,
        )
    data = data[: int((end - t - 0.02) * rate)].copy()
    data[-175:] = np.int16(data[-175:] * np.linspace(1.0, 0.0, 175))
    a = round(rate * t)
    speech[a : a + len(data)] = data
    new.append(dict(start=t, end=round(t + len(data) / rate, 3), text=text))
wavfile.write(tmp / "read.wav", rate, speech)
(here / "timing.json").write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n")


def tc(t):
    ms = round(t * 1000)
    return f"00:{ms // 60000:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


srt = []
for i, c in enumerate(new):
    srt.append(
        f"{i + 1}\n{tc(c['start'])} --> {tc(min(starts[i + 1] - 0.01, c['end'] + 0.1))}\n{c['text']}\n"
    )
(here / "Onyx.srt").write_text("\n".join(srt))
