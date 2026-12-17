"""Smaller comparison and full-height vertical versions with switchable Russian subs."""

from pathlib import Path
import subprocess as sp
import json

root = Path(__file__).resolve().parent


def stamp(t):
    m = round(1000 * t)
    return f"00:{m // 60000:02}:{m // 1000 % 60:02},{m % 1000:03}"


cues = json.loads((root / "timing.json").read_text())
srt = root / "Zavtra.srt"
blocks = []
for k, c in enumerate(cues):
    text = c["text"]
    if len(text) > 36:
        words = text.split()
        i = min(
            range(1, len(words)),
            key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))),
        )
        text = " ".join(words[:i]) + "\n" + " ".join(words[i:])
    end = min(cues[k + 1]["start"] if k + 1 < len(cues) else 60, c["end"] + 0.2)
    blocks.append(f"{k + 1}\n{stamp(c['start'])} --> {stamp(end)}\n{text}\n")
srt.write_text("\n".join(blocks))
main = root / "Zavtra-AB.mp4"


def make(filename, filter, captions=False):
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "2", "-i", str(main)]
    if captions:
        cmd += ["-i", str(srt)]
    cmd += ["-map", "0:v", "-map", "0:a"]
    if captions:
        cmd += [
            "-map",
            "1:0",
            "-c:s",
            "mov_text",
            "-metadata:s:s:0",
            "language=rus",
            "-disposition:s:0",
            "0",
        ]
    cmd += [
        "-filter_threads",
        "1",
        "-vf",
        filter,
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-threads",
        "3",
        "-crf",
        "21" if captions else "22",
        "-profile:v",
        "high",
        "-level",
        "4.0",
        "-pix_fmt",
        "yuv420p",
        "-g",
        "60",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        "-metadata",
        "title=" + filename,
        str(root / (filename + ".mp4")),
    ]
    sp.run(cmd, check=True)
    print(filename, flush=True)


make("Zavtra-Phone", "scale=960:1024:flags=lanczos")
for j, name in enumerate(["A-ChatGPT", "B-Gemini"]):
    make(
        "Zavtra-" + name,
        f"crop=720:1280:{720 * j}:88,fillborders=left={2 * j}:right={2 - 2 * j}:mode=smear",
        True,
    )
