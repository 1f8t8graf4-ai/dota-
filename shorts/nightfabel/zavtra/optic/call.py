"""Preserve Ink's take A, including its original phone grip. Test one new set."""

import os
import sys
from pathlib import Path
import cv2 as cv
import numpy as np

root = Path(os.environ["TEMP"]) / "nfStudy"
os.environ["DUET"] = str(root)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ink"))
import friend


def run():
    bg = cv.imread(str(root / "portrait.png"))
    assert bg.shape == (1920, 1080, 3)
    bg = cv.cvtColor(bg, cv.COLOR_BGR2RGB)
    small = []
    samples = (1254, 1268, 1285, 1295, 1308, 1329, 1349, 1365)
    movie = bool(os.getenv("MOTION"))
    frames = root / "ink"
    frames.mkdir(exist_ok=True)
    for f in (range(1254, 1366) if movie else samples):
        im = cv.cvtColor(friend.answer(f, office=bg), cv.COLOR_RGB2BGR)
        if movie:
            cv.imwrite(
                str(frames / f"{f-1253:04d}.png"),
                cv.resize(im, (720, 1280), interpolation=cv.INTER_AREA),
                [cv.IMWRITE_PNG_COMPRESSION, 1],
            )
        if f not in samples:
            continue
        if f == 1295:
            cv.imwrite(str(root / "call.png"), im)
        small.append(cv.resize(im, (234, 416), interpolation=cv.INTER_AREA))
    cv.imwrite(
        str(root / "grip.jpg"),
        np.vstack((np.hstack(small[:4]), np.hstack(small[4:]))),
        [1, 96],
    )


if __name__ == "__main__":
    run()
