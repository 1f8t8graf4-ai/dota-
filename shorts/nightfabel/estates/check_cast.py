"""Decode the exports, check every frame and guard against swapped tiles."""

import sys
from pathlib import Path

import cv2
import numpy as np

from casting import sheet


def scan(path, shape, n):
    cap = cv2.VideoCapture(str(path))
    assert cap.isOpened() and abs(cap.get(cv2.CAP_PROP_FPS) - 30) < 0.001
    previous = None
    for i in range(n):
        ok, frame = cap.read()
        assert ok and frame.shape[:2] == shape, (path, i)
        small = cv2.resize(frame, (160, 180), interpolation=cv2.INTER_AREA)
        assert not np.array_equal(previous, small), (path, i)
        previous = small
        if path.name == "Boss-Phone.mp4" and i in (38, 233):
            off = 1 if i == 38 else 5
            ref = sheet(38 / 30, range(off, off + 4), 2)
            assert np.abs(frame[:, :, ::-1].astype(float) - ref).mean() < 6
    assert not cap.read()[0]
    cap.release()
    print(path.name, n)


if __name__ == "__main__":
    dst = Path(sys.argv[1])
    for i in range(1, 9):
        scan(dst / f"Boss-{i:02}.mp4", (1280, 720), 195)
    scan(dst / "Boss-08-Faces.mp4", (836, 1600), 195)
    scan(dst / "Boss-Phone.mp4", (836, 800), 390)
    scan(dst / "Boss-01-03.mp4", (1360, 1440), 195)
