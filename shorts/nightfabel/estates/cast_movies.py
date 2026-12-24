"""Render either an individual full shot or a synchronized eight-way comparison."""

import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

from casting import Canvas, draw, sheet


def movie(dst, number):
    name = f"Boss-{number:02}" if number else "Boss-08-Faces"
    dims = "720x1280" if number else "1600x836"
    command = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        dims,
        "-r",
        "30",
        "-i",
        "-",
        "-an",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-threads",
        "2",
        "-crf",
        "15",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        str(dst / (name + ".mp4")),
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        for i in range(195):
            if number:
                c = Canvas(np.zeros((1920, 1080, 3), np.uint8))
                c.c.scale(1.5, 1.5)
                draw(c, i / 30, number)
                frame = cv2.resize(
                    c.output(), (720, 1280), interpolation=cv2.INTER_AREA
                )
            else:
                frame = sheet(i / 30, range(1, 9), 4)
                if i in (45, 166):
                    suffix = "Talking" if i == 45 else "Rest"
                    assert cv2.imwrite(
                        str(dst / (name + "-" + suffix + ".png")), frame[:, :, ::-1]
                    )
            encoder.stdin.write(frame.tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError(name)
    print(name, flush=True)


if __name__ == "__main__":
    dst = Path(sys.argv[1])
    dst.mkdir(parents=True, exist_ok=True)
    for num in sys.argv[2:]:
        movie(dst, int(num))
