"""Replace only the closed GOPs of Vadim's call, preserving the master soundtrack."""

import subprocess
from tempfile import TemporaryDirectory
import cv2
from review_cut import base, cache, frames, validate

master = base / "Zavtra-Quiet.mp4"
short = base / "Vadim-Receiver.mp4"
out = base / "Zavtra-Receiver.mp4"


def mux(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-y", *args], check=True)


def hashes(path):
    data = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-xerror", "-i", path, "-an", "-f", "framemd5", "-"]
    )
    result = []
    for row in data.splitlines():
        if row.startswith(b"#"):
            continue
        _, _, pts, dur, _, digest = row.split(b",")
        assert int(pts) == len(result) and int(dur) == 1
        result.append(digest)
    return result


def conform():
    with TemporaryDirectory(dir=cache) as tmp:
        head, mid, tail = [f"{tmp}/{n}.mp4" for n in range(3)]
        video = ["-map", "0:v:0", "-c", "copy"]
        mux("-i", master, *video, "-frames:v", "1251", head)
        mux("-i", short, *video, mid)
        mux("-ss", "44.1", "-i", master, *video, tail)
        playlist = f"{tmp}/edit.ffconcat"
        with open(playlist, "w") as f:
            f.write(
                "ffconcat version 1.0\nfile 0.mp4\nduration 41.700\n"
                "file 1.mp4\nduration 2.400\nfile 2.mp4\n"
            )
        mux(
            "-f",
            "concat",
            "-i",
            playlist,
            "-i",
            master,
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-c",
            "copy",
            "-movflags",
            "+faststart",
            out,
        )
    original, insert = hashes(master), hashes(short)
    assert len(insert) == 72
    assert hashes(out) == original[:1251] + insert + original[1323:]
    print("All 1800 frame hashes match the edit list.", flush=True)
    validate(out)
    still = frames(out, [1274])[0][472:1048, 278:854]
    cv2.imwrite(str(base / "Vadim-Receiver.jpg"), still, [1, 99])


if __name__ == "__main__":
    conform()
