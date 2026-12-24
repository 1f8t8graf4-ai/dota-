"""Render both drawings at native size, then pair them using the same decoded frame numbers."""

import sys, subprocess, os
from pathlib import Path
import cv2, numpy as np
from office import render, init, base
COUNT, FPS = 202, 30

folder = base
names = ["Vadim-Front", "Vadim-Turn", "Vadim-Pair"]


def target(k):
    return folder / (names[k] + ".mp4")


def encode(b):
    init()
    cmd = [
        "ffmpeg",
        "-hide_banner",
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
        str(base.parent / "ink" / "Zavtra-Ink.mp4"),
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
        "15",
        "-maxrate",
        "6200k",
        "-bufsize",
        "6300k",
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
        str(target(b)),
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as w:
        for n in range(COUNT):
            w.stdin.write(render(n, b).tobytes())
            if n % 25 == 0:
                print(names[b], n, flush=True)
        w.stdin.close()
        assert not w.wait()


def pair():
    font = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    parts = []
    for i, title in enumerate(("А   /   ПРЯМО", "Б   /   ВПОЛОБОРОТА")):
        parts.append(
            f"[{i}:v]scale=720:1280:flags=lanczos,pad=720:1350:0:70:color=0x101829,drawtext=fontfile={font}:text='{title}':fontsize=27:fontcolor=0xffdea6:x=(w-text_w)/2:y=22[t{i}]"
        )
    parts.append("[t0][t1]hstack=inputs=2[v]")
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            str(target(0)),
            "-i",
            str(target(1)),
            "-filter_complex_threads",
            "1",
            "-filter_complex",
            ";".join(parts),
            "-map",
            "[v]",
            "-map",
            "0:a:0",
            "-c:v",
            "libx264",
            "-threads",
            "2",
            "-preset",
            "fast",
            "-crf",
            "15",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            str(target(2)),
        ],
        check=True,
    )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        encode(int(sys.argv[1]))
    else:
        pair()
