"""Render three poses in wide view and mark the actual projected bone endpoints."""

import sys
from pathlib import Path

import cv2
import numpy as np

from acting import Boss, ease
from casting import Canvas, box, draw, skia, start


def sheet():
    c = Canvas(np.zeros((890, 2160, 3), np.uint8))
    font = skia.Font(
        skia.Typeface.MakeFromFile("../../../tools/tt_demo_fonts/Montserrat-700.ttf"),
        25,
    )
    for i, (time, words) in enumerate(
        [(0, "Взгляд на договор"), (3.9, "Передача папки"), (5.5, "В ожидании ответа")]
    ):
        start(c, i * 720, -240)
        c.c.clipRect(skia.Rect.MakeXYWH(0, 240, 718, 890))
        draw(c, time, 1)
        box(c, "5a0e1930", 0, 240, 720, 890)
        b = Boss(time)
        start(c, 360, 640, 0, 0.91 + 0.04 * ease(time, 0.1, 6))
        c.c.translate(-380, -622)

        def chain(points, color):
            coords = [tuple(x[:2]) for x in points]
            c.path("281d33", coords, 9)
            c.path(color, coords, 5)
            for x, y in coords:
                c.oval("111c2c", x, y, 11, 11)
                c.oval(color, x, y, 8, 8, 3)

        chain([b.chest, b.neck, b.head + [0, 24, 0]], "fff7ec")
        for arm, col in zip(b.arms, ("ffbc6b", "68e2e8")):
            chain([b.chest, arm.shoulder, arm.elbow, arm.wrist], col)
        c.c.restore()
        box(c, "122234", 0, 1062, 718, 68)
        c.c.drawString(words, 28, 1105, font, c.paint("ffe2b6"))
        c.c.drawString(
            f"{time:.1f} с".replace(".", ","), 605, 1105, font, c.paint("dce8f4")
        )
        c.c.restore()
    return cv2.resize(c.output(), (1620, 668), interpolation=cv2.INTER_AREA)


if __name__ == "__main__":
    assert cv2.imwrite(
        str(Path(sys.argv[1]) / "Boss-Skeleton.png"), sheet()[:, :, ::-1]
    )
