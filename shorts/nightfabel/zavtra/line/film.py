"""One 202-frame shot. Review is made from the decoded output, with native-resolution crops."""

from take import init, render, base
import numpy as np, subprocess, sys, cv2, os
from pathlib import Path

FPS = 30
COUNT = 202
MOVIE = base / "Noir-Vadim.mp4"


def make():
    init()
    audio = base.parent / "ink" / "Zavtra-Ink.mp4"
    cmd = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-s",
        "1080x1920",
        "-r",
        "30",
        "-pix_fmt",
        "bgr24",
        "-i",
        "-",
        "-ss",
        "40.30",
        "-t",
        str(COUNT / FPS),
        "-i",
        str(audio),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-filter_threads",
        "1",
        "-vf",
        "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-colorspace",
        "bt709",
        "-color_trc",
        "bt709",
        "-color_primaries",
        "bt709",
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "17",
        "-maxrate",
        "3850k",
        "-bufsize",
        "3500k",
        "-profile:v",
        "high",
        "-level",
        "4.1",
        "-threads",
        "2",
        "-g",
        "60",
        "-c:a",
        "aac",
        "-b:a",
        "160k",
        "-af",
        "afade=t=in:st=0:d=0.035,afade=t=out:st=6.66:d=0.07",
        "-movflags",
        "+faststart",
        str(MOVIE),
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as enc:
        for i in range(COUNT):
            enc.stdin.write(render(i).tobytes())
            if i % 20 == 0:
                print("render", i, flush=True)
        enc.stdin.close()
        if enc.wait():
            raise ValueError("ffmpeg")


def review():
    video = cv2.VideoCapture(str(MOVIE))
    chosen = {}
    delta = []
    prev = None
    for i in range(COUNT):
        ok, im = video.read()
        assert ok and im.shape == (1920, 1080, 3)
        if i in (0, 37, 48, 80, 95, 127, 148, 201):
            chosen[i] = im
        small = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
        if prev is not None:
            delta.append(cv2.absdiff(prev, small).mean())
        prev = small
    assert not video.read()[0]
    print(
        "Decoded",
        COUNT,
        "mean absolute differences, min/median/max",
        min(delta),
        np.median(delta),
        max(delta),
        "index",
        np.argmax(delta) + 1,
    )
    assert min(delta) > 0

    # Each strip has timestamps in seconds, two portrait details and the resting hand.
    def cell(i, x, y, w, h):
        m = chosen[i][y : y + h, x : x + w].copy()
        cv2.rectangle(m, (0, 0), (110, 36), (38, 22, 17), -1)
        cv2.putText(
            m,
            f"{i/FPS:.2f} s",
            (11, 25),
            cv2.FONT_HERSHEY_DUPLEX,
            0.69,
            (201, 221, 248),
            1,
            cv2.LINE_AA,
        )
        return m

    def pair(a, b):
        t = np.full((a.shape[0], 12, 3), (38, 22, 17), np.uint8)
        return np.hstack((a, t, b))

    a = pair(cell(48, 264, 488, 632, 654), cell(95, 240, 488, 632, 654))
    b = pair(cell(80, 348, 601, 632, 490), cell(148, 362, 560, 632, 490))
    c = pair(cell(37, 130, 1100, 632, 362), cell(80, 136, 1124, 632, 362))
    h = np.full((12, a.shape[1], 3), (38, 22, 17), np.uint8)
    assert cv2.imwrite(
        str(MOVIE.with_suffix(".jpg")), np.vstack((a, h, b, h, c)), [1, 97]
    )


if __name__ == "__main__":
    if "--check" not in sys.argv:
        make()
    review()
