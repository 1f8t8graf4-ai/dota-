"""Decode the masters and check the support-foot constraints against the timeline."""

from pathlib import Path
import cv2
import numpy as np
import sys
import subprocess
from vadim import N, plants, walk

for j, (time, pos) in enumerate(plants):
    landing = walk(time)[0][j % 2]
    assert np.allclose(landing, (pos, -14, 0)), landing
    if j + 1 < len(plants):
        until = plants[j + 1][0] - 0.05
        for t in np.linspace(time, until, 22):
            assert np.allclose(landing, walk(t)[0][j % 2]), (j, t)

for v in ("A", "B", "C", "ABC"):
    path = str(Path(sys.argv[1]) / f"Vadim-{v}.mp4")
    cap = cv2.VideoCapture(path)
    assert cap.isOpened(), path
    assert abs(cap.get(cv2.CAP_PROP_FPS) - 30) < 0.01
    w = 540 if v == "ABC" else 720
    prev = None
    n = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        assert frame.shape == (w * 16 // 9, w, 3)
        if prev is not None:
            assert not np.array_equal(frame, prev), (v, n)
        prev = frame
        n += 1
    cap.release()
    assert n == N * len(v), n
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            path,
            "-vn",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-f",
            "f32le",
            "-",
        ]
    )
    pcm = np.frombuffer(raw, np.float32)
    assert abs(len(pcm) / 96000 - n / 30) < 0.032
    assert 0.1 < np.max(np.abs(pcm)) < 1
    print(v, n, round(len(pcm) / 96000, 3), round(float(np.max(np.abs(pcm))), 3))
