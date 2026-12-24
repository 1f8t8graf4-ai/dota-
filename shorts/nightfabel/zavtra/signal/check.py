"""Decode the deliveries, check media timing, montage boundaries and audio."""

from pathlib import Path
import subprocess as sp
import hashlib, json
from finish import ink, root
import numpy as np


def packets(src):
    return hashlib.sha256(
        sp.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-i",
                str(src),
                "-map",
                "0:a:0",
                "-c",
                "copy",
                "-f",
                "adts",
                "-",
            ]
        )
    ).digest()


def audio(src):
    return np.frombuffer(
        sp.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-i",
                str(src),
                "-vn",
                "-ac",
                "1",
                "-ar",
                "48000",
                "-f",
                "f32le",
                "-",
            ]
        ),
        dtype="<f4",
    )


def verify(src, n, width):
    v, a = json.loads(
        sp.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(src)]
        )
    )["streams"]
    assert v["width"] == width and v["height"] * 9 == width * 16
    assert v["codec_name"] == "h264" and v["pix_fmt"] == "yuv420p"
    assert a["codec_name"] == "aac" and v["avg_frame_rate"] == "30/1"
    assert int(v["nb_frames"]) == n
    for s in [v, a]:
        assert abs(float(s["duration"]) - n / 30) < 0.001
    data = src.read_bytes()
    assert 0 < data.find(b"moov") < data.find(b"mdat")
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "2",
            "-i",
            str(src),
            "-f",
            "null",
            "-",
        ],
        check=True,
    )
    print(src.name, n, round(len(data) / 1000000, 1), "MB", flush=True)


if __name__ == "__main__":
    master = root / "Zavtra-Signal.mp4"
    club = root / "Voodoo-Signal.mp4"
    door = root / "Door-47.mp4"
    verify(master, 1800, 1080)
    verify(club, 144, 720)
    verify(door, 222, 720)
    assert packets(ink) == packets(master)
    end = audio(door)
    assert max(abs(end[175000:230000])) < 1e-4
    assert max(abs(end[233600:235200])) > 0.2
    s = audio(club)[115200:]
    for start in [0.17, 0.789, 1.424]:
        i = round(start * 48000)
        assert np.max(abs(s[i : i + 4800])) > 0.1
    print("Audio OK")
