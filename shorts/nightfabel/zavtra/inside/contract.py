"""Reproject variant D, keeping the signing stroke attached until the last sample."""

import os

os.environ["CACHE"] = os.environ.get("REEL", "/tmp/nf_inside")
from stage import *

os.environ["DAYLIGHT"] = "1"
os.environ["CACHE"] = str(tmp)
import sun, canvas


def contract(f):
    t = float(
        np.interp(
            f, [650, 697, 724, 839, 1530, 1599], [0, 1.04, 1.96, 4.19, 4.20, 5.48]
        )
    )
    cam = sun.camera(t)
    sh = sun.shade(cam, t, True) if t >= 2.19 else None
    im = sun.backdrop(sun.ground(cam, t), cam, t, "day", sh, t)
    layer = None
    if sh is not None:
        layer = sun.art(cam, t, "day")
        a = layer[:, :, 3:] / np.float32(255)
        im = sun.clip(im * (1 - a) + layer[:, :, :3])
    im = canvas.signing(im, cam, t if t < 1.01 else max(1.035, t), "day")
    return sun.final(im, cam, t, "day", layer)


if __name__ == "__main__":
    render(650, 840, contract)
    render(1530, 1600, contract)
