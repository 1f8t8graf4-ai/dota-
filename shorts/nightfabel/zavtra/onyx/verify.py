"""Decode both exports to end of stream. Clock and tags are read from the actual MP4."""

from pathlib import Path
import json
import subprocess as sp
import cv2
import numpy as np

cv2.setNumThreads(1)
base = Path(__file__).resolve().parent


def probe(file):
    return json.loads(
        sp.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_streams",
                "-show_format",
                "-of",
                "json",
                str(file),
            ]
        )
    )


def inspect(file, w, h):
    data = probe(file)
    v, a = data["streams"]
    assert (v["width"], v["height"], v["pix_fmt"], v["codec_name"]) == (
        w,
        h,
        "yuv420p",
        "h264",
    )
    assert a["codec_name"] == "aac" and a["channels"] == 2
    assert int(v["nb_frames"]) == 1800 and v["avg_frame_rate"] == "30/1"
    assert (
        abs(float(a["duration"]) - 60) < 0.03
        and abs(float(v["duration"]) - 60) < 0.0001
    )
    with file.open("rb") as f:
        header = f.read(256)
        assert b"moov" in header and b"mdat" not in header
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "2",
            "-i",
            str(file),
            "-map",
            "0:v",
            "-map",
            "0:a",
            "-f",
            "null",
            "-",
        ],
        check=True,
    )
    print(
        file.name,
        file.stat().st_size,
        "bytes • 1800 frames •",
        w,
        h,
        "• AAC",
        a["sample_rate"],
        flush=True,
    )


def main():
    full = base / "Zavtra-Onyx.mp4"
    small = base / "Zavtra-Onyx-phone.mp4"
    for file, w, h in [(full, 1080, 1920), (small, 720, 1280)]:
        inspect(file, w, h)
    result = sp.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(small),
            "-vn",
            "-af",
            "ebur128=peak=true",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        check=True,
    )
    print(result.stderr.decode().split("Summary:")[-1])
    picks = [
        29,
        117,
        185,
        244,
        300,
        378,
        548,
        674,
        737,
        808,
        883,
        993,
        1029,
        1183,
        1302,
        1391,
        1459,
        1554,
        1748,
        1790,
    ]
    g = cv2.VideoCapture(str(small))
    out = []
    prev = None
    frames = 0
    worst = 255.0
    repeat = 0
    for i in range(1800):
        ok, im = g.read()
        assert ok
        if i in picks:
            out.append(cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA))
        y = cv2.cvtColor(
            cv2.resize(im, (90, 160), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY
        )
        worst = min(worst, y.mean())
        if prev is not None and np.array_equal(prev, y):
            repeat += 1
        prev = y
        frames += 1
    g.release()
    print(
        "Decoded frames",
        frames,
        "adjacent identical thumbnails",
        repeat,
        "minimum mean luma",
        round(worst, 2),
    )
    tile = np.vstack([np.hstack(out[n : n + 4]) for n in range(0, 20, 4)])
    assert cv2.imwrite(str(base / "Onyx.jpg"), tile, [1, 93])
    marks = json.loads((base / "timing.json").read_text())
    assert len(marks) == 37 and all(c["start"] < c["end"] <= 60 for c in marks)
    assert all(c["end"] <= d["start"] for c, d in zip(marks, marks[1:]))


if __name__ == "__main__":
    main()
