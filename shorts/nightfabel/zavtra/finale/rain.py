"""Vadim, outside the passenger window. Same illustrated face as the call."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ink"))
from friend import *

cv2.setNumThreads(1)
old_path = v.P


def consistent_tie(color, *pts, **kw):
    if pts and pts[0] == (-31, 163):
        color = "872c39" if color == "1a2336" else "bf5861"
    old_path(color, *pts, **kw)


v.P = consistent_tie


def frame(i):
    reset()
    if i < 2814:
        return knock((i - 2697) * 0.72, True)[:, :, ::-1]
    if i < 2934:
        f = 6 + (i - 2814) * 0.76
    else:
        f = 25 + (i - 2934) * 0.69
    callout[:] = [
        (
            k,
            0.15 + 0.79 * abs(sin(0.27 * k)) * (1 - S(k, 45, 56)),
            0.9 + 0.2 * sin(0.34 * k),
            int(k < 38),
        )
        for k in range(0, 82, 3)
    ]
    im = knock(f, False)
    if i >= 2934:
        im = cv2.warpAffine(
            im,
            cv2.getRotationMatrix2D((586, 605), 0, 1.14 + 0.16 * S(f, 11, 65)),
            (1080, 1920),
        )
    return im[:, :, ::-1]


if __name__ == "__main__":
    args = list(map(int, sys.argv[1:]))
    for i in (range(*args) if len(args) == 2 else args):
        im = frame(i)
        assert cv2.imwrite(str(cache / f"F{i}.jpg"), im, [1, 97]), i
        if not i % 100:
            print(i, flush=True)
