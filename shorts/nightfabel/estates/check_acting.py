"""Check the seated arm rig and decode both vertical cuts and their comparison."""

import sys
from pathlib import Path

import cv2
import numpy as np

from acting import Boss, Build


def verify():
    model = Build()
    for i in range(195):
        b = Boss(i / 30, model)
        for arm in b.arms:
            for a, z, d in [
                (arm.shoulder, arm.elbow, model.upper_arm),
                (arm.elbow, arm.wrist, model.forearm),
            ]:
                assert abs(np.linalg.norm(z - a) - d) < 1e-6
        if 93 <= i <= 117:
            np.testing.assert_allclose(b.arms[0].wrist[:2], b.paper)
    print("Both chains stable, file contact verified.")
    for key in ("A", "B", "AB"):
        path = Path(sys.argv[1]) / f"Boss-Scene-{key}.mp4"
        cap = cv2.VideoCapture(str(path))
        assert cap.isOpened() and abs(cap.get(cv2.CAP_PROP_FPS) - 30) < 0.001
        n = 0
        prev = None
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            assert frame.shape[:2] == ((1360, 1440) if key == "AB" else (1280, 720))
            thumb = cv2.resize(frame, (240, 240), interpolation=cv2.INTER_AREA)
            assert prev is None or not np.array_equal(prev, thumb), (path, n)
            prev = thumb
            n += 1
        cap.release()
        assert n == 195, (key, n)
        print(path, n)


if __name__ == "__main__":
    verify()
