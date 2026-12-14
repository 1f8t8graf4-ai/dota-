"""Decode the review films and check for freezes, sync errors and missing captions."""

import sys, subprocess, cv2
import numpy as np
from pathlib import Path

cv2.setNumThreads(1)
for name, n in [("Podpis-Choice", 330), ("Sumka-Crossroads", 240)]:
    variants = []
    for mode in ("phone", "clean"):
        path = Path(sys.argv[1]) / (name + "-" + mode + ".mp4")
        video = cv2.VideoCapture(str(path))
        assert video.isOpened() and abs(video.get(cv2.CAP_PROP_FPS) - 30) < 0.001
        seq = []
        while True:
            ok, frame = video.read()
            if not ok:
                break
            assert frame.shape == (1280, 720, 3)
            seq.append(cv2.resize(frame, (144, 256), interpolation=cv2.INTER_AREA))
        video.release()
        assert len(seq) == n
        changes = np.array([cv2.absdiff(a, b).mean() for a, b in zip(seq, seq[1:])])
        assert changes.min() > 0
        data = subprocess.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-xerror",
                "-i",
                str(path),
                "-vn",
                "-ac",
                "1",
                "-ar",
                "24000",
                "-f",
                "f32le",
                "-",
            ]
        )
        wav = np.frombuffer(data, dtype="f")
        print(
            path.name,
            n,
            round(len(wav) / 24000, 3),
            round(float(np.max(abs(wav))), 3),
            "mean change",
            round(changes.mean(), 3),
            "min",
            round(changes.min(), 4),
            flush=True,
        )
        assert abs(len(wav) / 24000 - n / 30) < 0.055 and 0.2 < np.max(abs(wav)) <= 1.05
        if n == 330:
            timer_changes = [
                cv2.absdiff(a[35:59, 54:84], b[35:59, 54:84]).mean()
                for a, b in zip(seq[153:242], seq[154:243])
            ]
            assert min(timer_changes) > 0
        variants.append(seq)
    assert cv2.absdiff(variants[0][15][169:195], variants[1][15][169:195]).mean() > 3
