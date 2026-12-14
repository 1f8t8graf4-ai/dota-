"""One palette on both edits. The long version keeps the three-second choice."""

from choice import marker, pace, words
from shot import (
    camera,
    smooth,
    ground,
    shade,
    backdrop,
    art,
    clip,
    signing,
    final,
    labels,
    fps,
    root,
    bgr,
)
from subtitles import save
import numpy as np
import cv2
import sys


def render(i, short):
    now = i / fps
    t = now if short else pace(now)
    eye, R, l = camera(t)
    if not short:
        l *= 1 - 0.067 * smooth(t, 2.1, 3.8) * (1 - smooth(t, 4.4, 5.48))
    cam = eye, R, l
    sh = shade(cam, t, True) if t >= 2.19 else None
    im = backdrop(ground(cam, t), cam, t, "day", sh, now)
    layer = None
    if sh is not None:
        layer = art(cam, t, "day")
        a = layer[:, :, 3:] / np.float32(255)
        im = clip(im * (1 - a) + layer[:, :, :3])
    im = signing(im, cam, t, "day")
    im = final(im, cam, t, "day", layer)
    if short:
        im = labels(im, cam, t, "day")
        cv2.imwrite(f"{root}/day/{i:03d}.jpg", bgr(im), [1, 98])
    else:
        save(root + "/choice", i, marker(im, cam, t, now), words(now), 0.718, 46)


if __name__ == "__main__":
    for frame in map(int, sys.argv[2:]):
        render(frame, sys.argv[1] == "short")
        print(frame, flush=True)
