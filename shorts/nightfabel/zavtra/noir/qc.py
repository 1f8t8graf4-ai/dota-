"""Decode the two delivery files and check every frame including the edit."""

from pathlib import Path
import cv2, numpy as np
import subprocess as sp
import json

cv2.setNumThreads(1)


def check(path, n, w, h):
    info = json.loads(
        sp.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", path]
        )
    )
    v, a = info["streams"]
    assert v["width"] == w and v["height"] == h and v["codec_name"] == "h264"
    assert (
        v["pix_fmt"] == "yuv420p"
        and v["avg_frame_rate"] == "30/1"
        and a["codec_name"] == "aac"
    )
    assert int(v["nb_frames"]) == n
    assert (
        abs(float(v["duration"]) - n / 30) < 0.001
        and abs(float(a["duration"]) - n / 30) < 0.002
    )
    data = Path(path).read_bytes()
    assert 0 < data.find(b"moov") < data.find(b"mdat")
    s = np.frombuffer(
        sp.check_output(
            ["ffmpeg", "-v", "error", "-i", path, "-vn", "-f", "f32le", "-"]
        ),
        "<f4",
    )
    assert 0.08 < np.max(abs(s)) < 1
    cap = cv2.VideoCapture(path)
    frames = []
    for i in range(n):
        ok, img = cap.read()
        if not ok:
            raise RuntimeError(i)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        frames.append(cv2.resize(gray, (w // 4, h // 4), interpolation=cv2.INTER_AREA))
    cap.release()
    f = np.array(frames, "float32")
    dif = np.mean(np.abs(np.diff(f, axis=0)), axis=(1, 2))
    luma = f.mean(axis=(1, 2))
    print(
        path,
        "frames",
        n,
        "audio peak %.3f" % np.max(abs(s)),
        "luma range",
        luma.min(),
        luma.max(),
    )
    print(
        "Largest mean differences before frames",
        [(int(i + 1), round(float(dif[i]), 2)) for i in np.argsort(-dif)[:6]],
    )
    print(
        "Adjacent mean brightness change %.3f max %.3f"
        % (abs(np.diff(luma)).mean(), abs(np.diff(luma)).max())
    )
    assert dif.min() > 0.025
    assert luma.min() > 18


if __name__ == "__main__":
    import sys

    for p, n, w, h in [
        ("Noir-360.mp4", 270, 1280, 720),
        ("Noir-Moscow.mp4", 240, 1080, 1920),
    ]:
        if len(sys.argv) == 1 or p in sys.argv:
            check(p, n, w, h)
