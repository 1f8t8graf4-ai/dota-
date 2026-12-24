"""Decode the exports, check frame cadence and inspect quiet/black ranges."""

import subprocess, json, sys
import cv2, numpy as np
from pathlib import Path

for name in sys.argv[1:]:
    meta = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", name]
        )
    )["streams"]
    video = next(x for x in meta if x["codec_type"] == "video")
    audio = next(x for x in meta if x["codec_type"] == "audio")
    assert (
        abs(float(video["duration"]) - 60) < 0.001
        and abs(float(audio["duration"]) - 60) < 0.03
    )
    assert video["r_frame_rate"] == "30/1" and video["pix_fmt"] == "yuv420p"
    assert video["height"] * 9 == 16 * video["width"]
    cap = cv2.VideoCapture(name)
    i = 0
    last = None
    deltas = []
    lums = []
    while True:
        valid, img = cap.read()
        if not valid:
            break
        sample = cv2.resize(img, (90, 160), interpolation=cv2.INTER_AREA)
        if last is not None:
            deltas.append(cv2.absdiff(last, sample).mean())
        last = sample
        lums.append(sample.mean())
        i += 1
    cap.release()
    track = np.frombuffer(
        subprocess.check_output(
            ["ffmpeg", "-v", "error", "-xerror", "-i", name, "-vn", "-f", "f32le", "-"]
        ),
        dtype="<f4",
    )
    assert (
        i == 1800 and min(lums) > 6 and np.std(track) > 0.01 and max(abs(track)) < 1.005
    )
    print(
        Path(name).name,
        i,
        video["width"],
        video["height"],
        "light",
        np.round([min(lums), max(lums)], 1),
        "peak/rms dB",
        np.round(20 * np.log10([np.max(abs(track)), np.std(track)]), 2),
    )
    print(
        "Cuts by delta",
        np.argsort(deltas)[-18:] + 1,
        "no change",
        np.sum(np.array(deltas) == 0),
    )
