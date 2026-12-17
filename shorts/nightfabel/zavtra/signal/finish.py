"""Conform by frame number and retain the reference minute's AAC track."""

from pathlib import Path
import os
import subprocess as sp

root = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
ink = root.parent / "ink" / "Zavtra-Ink.mp4"


def count(src):
    return int(
        sp.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=nb_frames",
                "-of",
                "csv=p=0",
                str(src),
            ]
        )
    )


def master():
    cuts = [
        (0, "glass"),
        (71, None),
        (616, "date"),
        (825, "lounge"),
        (1044, None),
        (1254, "talk"),
        (1366, None),
        (1800, None),
    ]
    target = root / "Zavtra-Signal.mp4"
    for (a, key), (b, _) in zip(cuts, cuts[1:]):
        if key:
            assert count(cache / (key + ".mp4")) == b - a
    enc = (
        "ffmpeg -v error -y -f rawvideo -s 1080x1920 -r 30 -pix_fmt yuv420p -i - -i".split()
        + [str(ink)]
        + (
            "-map 0:v:0 -map 1:a:0 -c:a copy -c:v libx264 -preset veryfast -crf 17 "
            "-maxrate 3700k -bufsize 5800k -threads 2 -g 60 -pix_fmt yuv420p "
            "-profile:v high -level 4.1 -colorspace bt709 -color_trc bt709 "
            "-color_primaries bt709 -movflags +faststart -metadata title=Zavtra-Signal"
        ).split()
        + [str(target)]
    )
    with sp.Popen(enc, stdin=sp.PIPE) as job:
        for (start, name), (end, _) in zip(cuts, cuts[1:]):
            src = cache / (name + ".mp4") if name else ink
            offset = 0 if name else start
            print(start, end, src.name, flush=True)
            cmd = [
                "ffmpeg",
                "-v",
                "error",
                "-threads",
                "1",
                "-ss",
                f"{max(0,offset-.1)/30:.7f}",
                "-i",
                str(src),
                "-an",
                "-frames:v",
                str(end - start),
                "-pix_fmt",
                "yuv420p",
                "-f",
                "rawvideo",
                "-threads",
                "1",
                "-",
            ]
            sp.run(cmd, check=True, stdout=job.stdin)
    assert job.returncode == 0 and count(target) == 1800


if __name__ == "__main__":
    master()
