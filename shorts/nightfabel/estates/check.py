"""Decode video and audio. Count frames and exact repeated frames, measure largest change."""

from pathlib import Path
import cv2, numpy as np, subprocess, sys

for p in sorted(Path(sys.argv[1]).glob("*.mp4")):
    if p.name.startswith("Podpis-Choice-"):
        continue
    if not p.name.startswith(("Podpis-", "Sumka-Departure")):
        continue
    video = cv2.VideoCapture(str(p))
    frames = 0
    prev = None
    delta = []
    dups = 0
    assert abs(video.get(cv2.CAP_PROP_FPS) - 30) < 0.001
    while True:
        valid, im = video.read()
        if not valid:
            break
        d = cv2.resize(im, (144, 256), interpolation=cv2.INTER_AREA)
        if prev is not None:
            dif = cv2.absdiff(d, prev)
            delta.append(dif.mean())
            if not dif.max():
                dups += 1
        prev = d
        frames += 1
    assert frames == (120 if p.stem == "Sumka-Departure" else 210)
    wave = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-i",
            str(p),
            "-vn",
            "-f",
            "f32le",
            "-ac",
            "1",
            "-ar",
            "24000",
            "-",
        ]
    )
    audio = np.frombuffer(wave, dtype="f")
    print(
        p.name,
        frames,
        dups,
        "max difference at",
        np.argmax(delta) + 1,
        "audio peak",
        round(float(np.max(abs(audio))), 3),
        flush=True,
    )
    assert dups == 0 and abs(len(audio) / 24000 - frames / 30) < 0.06
