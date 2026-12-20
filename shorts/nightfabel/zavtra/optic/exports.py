"""Only our own renders go into the MP4 previews. The opening comparison stays local."""

import subprocess as sp
from pathlib import Path
import os

here = Path(__file__).resolve().parent
cache = Path(os.environ["TEMP"]) / "nfStudy"
out = Path.home() / "Downloads"


def encode(args, path):
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            *args,
            "-an",
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "15",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            str(path),
        ],
        check=True,
    )
    sp.run(
        ["ffmpeg", "-v", "error", "-xerror", "-i", str(path), "-f", "null", "-"],
        check=True,
    )


if __name__ == "__main__":
    for directory, key, length in [("desk-move", "Desk", 78), ("ink", "Call", 112)]:
        encode(
            [
                "-framerate",
                "30",
                "-start_number",
                "1",
                "-i",
                str(cache / directory / "%04d.png"),
                "-frames:v",
                str(length),
            ],
            out / f"NF-{key}.mp4",
        )
    encode(
        [
            "-i",
            str(here.parent / "rush/Zavtra-Rush.mp4"),
            "-i",
            str(out / "Zavtra-3D.mp4"),
            "-filter_complex",
            "[0:v]scale=432:768:flags=lanczos,setsar=1[l];[1:v]scale=432:768:flags=lanczos,setsar=1[r];[l][r]hstack=2",
            "-frames:v",
            "274",
        ],
        cache / "opening.mp4",
    )
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            str(cache / "detail.png"),
            "-i",
            str(cache / "call.png"),
            "-filter_complex",
            "[0:v][1:v]hstack=2,scale=720:640:flags=lanczos",
            "-q:v",
            "1",
            str(out / "NF-Preview.jpg"),
        ],
        check=True,
    )
    for name in ("call", "office", "detail"):
        (out / ("NF-" + name.title() + ".png")).write_bytes(
            (cache / (name + ".png")).read_bytes()
        )
    # A separate, labelled file for players that don't open large HTML files.
    labels = "pad=864:824:0:56:color=0x101822,drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':fontsize=27:fontcolor=0x93d9ce:x=216-tw/2:y=15:text='РАЗГОН',drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':fontsize=27:fontcolor=0xfcc27b:x=648-tw/2:y=15:text='ПРОБА REEL 3D'"
    encode(["-i", str(cache / "opening.mp4"), "-vf", labels], out / "NF-Opening.mp4")
