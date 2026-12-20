"""Assemble the four time-ordered video segments without re-encoding."""

import os, subprocess
from pathlib import Path

cache = Path(os.environ["DUET"])
dest = Path(__file__).resolve().parent / "Zavtra-Full.mp4"
seq = cache / "zavtra-full.txt"
seq.write_text("".join(f"file 'seg{j}.mp4'\n" for j in range(4)), encoding="utf8")
subprocess.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        seq,
        "-c:v",
        "copy",
        "-an",
        "-movflags",
        "+faststart",
        dest,
    ],
    check=True,
)
