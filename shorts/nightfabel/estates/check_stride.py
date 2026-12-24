"""Support, contact, limb lengths, travel at the cut, decoded video and audio."""

from pathlib import Path
from math import dist
import subprocess
import sys
import cv2
import numpy as np
from stride import marks, posture, drive, dolly
from vadim_run import CUT, ORIGIN, rear_pos


def check_motion():
    air = []
    xx = []
    for f in np.arange(76, 194.01, 0.125):
        p = posture(f)
        for s, leg in p.legs.items():
            sole = leg.shoe
            assert abs(dist(leg.hip, leg.knee) - 92) < 1e-5
            assert abs(dist(leg.knee, sole.ankle) - 94) < 1e-5
            a = p.arms[s]
            assert (
                abs(dist(a.shoulder, a.elbow) - 66) < 1e-5
                and abs(dist(a.elbow, a.wrist) - 58) < 1e-5
            )
            assert max(sole.at(x)[1] for x in (-13, 36)) < 0.001, (f, sole)
            if sole.fixed:
                # The toe stays in one place during heel lift. The heel anchors the landing.
                pivot = 36 if sole.angle >= 0 else -13
                anchor = next(
                    item[2]
                    for i, item in reversed(list(enumerate(marks)))
                    if item[0] <= f and (1 if i % 2 == 0 else -1) == s
                )
                assert dist(sole.at(pivot), (anchor + pivot, 0)) < 0.001
        if f == int(f) and f < CUT:
            xx.append(p.hip[0] - dolly(f))
            if all(not leg.shoe.fixed for leg in p.legs.values()):
                air.append(int(f))
    assert len(air) >= 5 and max(xx) - min(xx) > 130
    assert (drive(CUT) - 496 - ORIGIN) / 200 > 3.69
    assert abs(rear_pos((ORIGIN + 570, 0), 0)[1] - (415 + 440 * 1.6 / 2.85)) < 0.01
    print("Flight frames:", air, "screen travel:", round(max(xx) - min(xx)))


def check_file(folder, name, n, sound):
    file = str(folder / (name + ".mp4"))
    cap = cv2.VideoCapture(file)
    assert cap.isOpened() and abs(cap.get(cv2.CAP_PROP_FPS) - 30) < 0.01
    prev = None
    for i in range(n):
        ok, fr = cap.read()
        assert ok and fr.shape == (1280, 720, 3)
        if sound and prev is not None:
            assert not np.array_equal(prev, fr)
        prev = fr
    assert not cap.read()[0]
    cap.release()
    if sound:
        data = subprocess.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-i",
                file,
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
        pcm = np.frombuffer(data, dtype=np.float32)
        assert abs(len(pcm) / 96000 - n / 30) < 0.03
        assert 0.1 < np.max(np.abs(pcm)) < 1
        print(name, n, "audio peak", round(float(np.max(np.abs(pcm))), 3))
    else:
        print(name, n)


if __name__ == "__main__":
    check_motion()
    out = Path(sys.argv[1])
    check_file(out, "Vadim-A2", 195, True)
    check_file(out, "Vadim-A2-Side", 119, True)
    check_file(out, "Vadim-Run-Compare", 241, False)
