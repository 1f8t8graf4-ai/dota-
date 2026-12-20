"""Measure screen motion, including actor and background. Never infer focal length from these values."""

import numpy as np, cv2 as cv
from inspect_clip import file, root, Path
import json

cv.setNumThreads(1)


def read(path):
    cap = cv.VideoCapture(str(path))
    series = []
    old = None
    i = -1
    while cap.grab():
        i += 1
        if i % 3:
            continue
        ok, fr = cap.retrieve()
        y = cv.cvtColor(
            cv.resize(fr, (288, 512), interpolation=cv.INTER_AREA), cv.COLOR_BGR2GRAY
        )[:328].copy()
        if old is not None:
            pts = cv.goodFeaturesToTrack(old, 240, 0.006, 6)
            q, st, err = cv.calcOpticalFlowPyrLK(
                old, y, pts, None, winSize=(17, 17), maxLevel=3
            )
            back, s2, e = cv.calcOpticalFlowPyrLK(
                y, old, q, None, winSize=(17, 17), maxLevel=3
            )
            good = (
                (np.linalg.norm(back - pts, axis=2) < 1.2)
                & (st == 1)
                & (s2 == 1)
                & (err < 24)
            )
            dist = np.linalg.norm(q[good] - pts[good], axis=1)
            series.append(
                [
                    i / 30,
                    float(np.median(dist)) * 100 / 288 if len(dist) > 16 else None,
                    int(len(dist)),
                    float(np.mean(cv.absdiff(y, old) > 18) * 100),
                    float(y.mean()),
                ]
            )
        old = y
        # Same crop for both clips, leave all of the lower third out of motion estimates.
        old = old[:328]
    return series


def metrics(a):
    for l, h in [(0, 60), (0, 9), (9, 26), (26, 40), (40, 49), (49, 60), (60, 134)]:
        rows = [r for r in a if l <= r[0] < h]
        if not rows:
            continue
        usable = [x[1] for x in rows if x[1] is not None]
        print(
            l,
            h,
            len(rows),
            len(usable),
            np.round(np.percentile(usable, [25, 50, 75]), 2),
            round(np.median([r[3] for r in rows]), 1),
        )


if __name__ == "__main__":
    data = []
    for p in (
        file,
        Path.home() / "Downloads/Zavtra-3D.mp4",
        Path.home() / "Downloads/Zavtra-Ink.mp4",
    ):
        a = read(p)
        metrics(a)
        data.append(a)
    (root / "motion.json").write_text(json.dumps(data))
