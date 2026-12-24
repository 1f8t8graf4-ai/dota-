"""Dry A2 reference from the actual actor used in the mirror shot."""

import os
import sys
from pathlib import Path
from math import sin, cos
import cv2 as cv
import numpy as np
from functools import lru_cache

here = Path(__file__).resolve().parent
os.environ.setdefault("DUET", str(here))
sys.path.insert(0, str(here.parent / "rush"))
import drive
import mirror as m


@lru_cache(None)
def street():
    # Reverse view from the car as in Drive. No props composited over the actor.
    scene = drive.street.Scene(960, district=drive, height=690)
    x = 53.0
    eye = np.array([x, -4.41, 1.42])
    frame, _, _ = scene.sample(0, (eye, eye + [-1.0, 0.0, 0.0], 64, 0.0, 0.0, x))
    rgba = cv.cvtColor(frame, cv.COLOR_BGR2RGBA)
    rgba = cv.convertScaleAbs(rgba, alpha=0.93, beta=2.5)
    bloom = m.blur(cv.subtract(rgba, (123, 116, 112, 255)), 12)
    rgba = cv.addWeighted(rgba, 1, bloom, 0.24, 0)
    rgba[:, :, 3] = 255
    return m.blur(rgba, 5.25)


def paint(i=0, tilt=-3, scale=4.84):
    backdrop = street()
    width, height = 1440, 1800
    m.begin(width, height)
    m.image(backdrop, -655, -30, 2770, 1990)
    m.R(m.G(0, 1800, "4d051a30", "12152031", "bb051023"), 0, 0, width, height)
    phase = 0.36 * i + 0.36
    z = 2.84 / (1 + 0.007 * i + 0.00018 * i * i)
    x = -63 - 26 * m.S(i, 12, 58) + z * 15 * cos(phase - 0.4)
    y = -47 + z * (-10 * cos(2 * phase - 0.6) - 9 * m.beat(i, 6, 6))
    m.tr(720, 704, scale / z, tilt)
    m.tr(-x - z * (11 * sin(phase) + 4), -y)
    m.actor(i, wet=False)
    m.pop()
    m.pop()
    m.R(
        m.G(0, 1800, "6a223953", "08183653", "0e234574", "80112639"),
        0,
        0,
        width,
        height,
    )
    m.glow(150, 470, 670, "ff962a", 73)
    m.glow(1355, 993, 575, "ff1f28", 54)
    a = m.v.C.b[:, :, :3].copy()
    bloom = m.blur(cv.subtract(cv.resize(a, (360, 450)), (164, 156, 145)), 5.4)
    a = cv.addWeighted(a, 1, cv.resize(bloom, (width, height)), 0.38, 0)
    grain = np.random.default_rng(42).normal(0, 1.35, (height, width)).astype(np.int16)
    return cv.cvtColor(
        cv.add(a, cv.merge([grain] * 3), dtype=cv.CV_8U), cv.COLOR_RGB2BGR
    )


if __name__ == "__main__":
    if "--poses" in sys.argv:
        rows = [
            np.hstack(
                [
                    cv.resize(
                        paint(i, -3, 4.84), (312, 390), interpolation=cv.INTER_AREA
                    )
                    for i in ids
                ]
            )
            for ids in ((0, 3, 5, 8), (10, 13, 15, 20))
        ]
        cv.imwrite(
            str(Path(os.environ["DUET"]) / "vadim-test.jpg"), np.vstack(rows), [1, 96]
        )
    else:
        cv.imwrite(str(here / "Zavtra-Vadim.jpg"), paint(), [1, 98])
