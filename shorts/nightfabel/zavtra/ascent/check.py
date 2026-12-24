"""Decode the delivery, compare equal story beats, verify timing and both audio streams."""

import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from art import type_at


def verify(movie, width):
    streams = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", movie]
        )
    )["streams"]
    video, audio = [
        next(x for x in streams if x["codec_type"] == k) for k in ("video", "audio")
    ]
    assert (video["width"], video["height"]) == (width, width * 16 // 9)
    assert video["codec_name"] == "h264" and video["pix_fmt"] == "yuv420p"
    assert video["avg_frame_rate"] == "30/1" and audio["codec_name"] == "aac"
    assert abs(float(video["duration"]) - 220 / 30) < 0.001
    assert abs(float(audio["duration"]) - 220 / 30) < 0.032
    a = np.frombuffer(
        subprocess.check_output(
            ["ffmpeg", "-v", "error", "-xerror", "-i", movie, "-vn", "-f", "f32le", "-"]
        ),
        dtype="<f4",
    )
    assert abs(a).max() < 1 and a.std() > 0.025
    cap = cv2.VideoCapture(str(movie))
    last = None
    changes = []
    stills = {}
    i = 0
    while True:
        ok, im = cap.read()
        if not ok:
            break
        if i in (
            0,
            12,
            22,
            32,
            41,
            53,
            64,
            78,
            88,
            96,
            103,
            109,
            113,
            117,
            127,
            131,
            143,
            153,
            155,
            160,
            169,
            177,
            183,
            184,
            190,
            192,
            194,
            196,
            202,
            207,
            211,
            219,
        ):
            stills[i] = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
        small = cv2.resize(im, (144, 256), interpolation=cv2.INTER_AREA)
        assert np.mean(small) > 10 and np.std(small) > 12, i
        if last is not None:
            changes.append(cv2.absdiff(last, small).mean())
        last = small
        i += 1
    cap.release()
    assert i == 220 and min(changes) > 0.03
    print(
        movie,
        i,
        "frames, largest delta at",
        np.argmax(changes) + 1,
        round(max(changes), 1),
    )
    return stills


def save_frames(new, folder):
    def row(frames):
        return np.hstack(
            [np.array(im.resize((243, 432), Image.Resampling.LANCZOS)) for im in frames]
        )

    frames = list(new.values())
    Image.fromarray(
        np.vstack([row(frames[k : k + 8]) for k in range(0, len(frames), 8)])
    ).save(folder / "motion.jpg", quality=94)
    # Pair by action, since the bank study has no narration and is shorter than River.
    marks = [
        (399, 64, "ДОХОД"),
        (543, 131, "КРЕСЛО"),
        (642, 177, "ДЕЛО"),
        (650, 211, "КРЕДИТ"),
    ]
    v = cv2.VideoCapture(
        str(Path(__file__).parent.parent / "river" / "Zavtra-River.mp4")
    )
    sheet = Image.new("RGB", (1260, 1240), "#0a1422")
    d = ImageDraw.Draw(sheet)
    type_at(
        d,
        (36, 46),
        "НАБЕРЕЖНАЯ    /    ПРЕДЫДУЩИЙ МОНТАЖ",
        30,
        "#a8bcd1",
        650,
        anchor="l",
    )
    type_at(d, (36, 648), "БАШНЯ    /    ПРОБА КАМЕРЫ", 30, "#ffd392", 650, anchor="l")
    for j, (f, t, word) in enumerate(marks):
        v.set(cv2.CAP_PROP_POS_FRAMES, f)
        ok, bgr = v.read()
        assert ok
        im = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
        for y, frame in [(86, im), (688, new[t])]:
            sheet.paste(
                frame.resize((288, 512), Image.Resampling.LANCZOS), (30 + 304 * j, y)
            )
        type_at(d, (174 + j * 304, 46 + 602 + 577), word, 17, "#cee1f7", 650, track=3)
    v.release()
    sheet.save(folder / "Comparison.jpg", quality=95, subsampling=0)


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    save_frames(verify(folder / "Ascent.mp4", 1080), folder)
    verify(folder / "Ascent-phone.mp4", 720)
