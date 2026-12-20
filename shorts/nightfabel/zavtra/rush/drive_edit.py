"""Cut the Drive test and splice it into a copy of the full two-minute master."""

import subprocess as sp
import os, shutil
from pathlib import Path
import sys
import cv2
import cut

cache = cut.cache
root = Path(__file__).resolve().parent
full = root.parent / "finale" / "Zavtra-Full.mp4"


def ff(*args):
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            *args[:-1],
            "-movflags",
            "+faststart",
            args[-1],
        ],
        check=True,
        cwd=cache,
    )


def edit(source, out):
    old_raw = cut.raw

    def raw(i):
        if i < 274:
            return old_raw(i)
        im = cv2.imread(str(source / f"F{i}.jpg"))
        assert im is not None, i
        return im

    cut.raw = raw
    cut.lines[2] = (54, 99, "ТЫ УВОЗИШЬ", "ВСЕ ЕГО СБЕРЕЖЕНИЯ.")
    cut.lines[6] = (277, 318, "", "ТЫ — МАКС АНДРЕЕВ.", cut.cream)
    cut.build(0, 274, cache / "city.mp4", stop_at_city=True, city_zoom=0.12)
    fx = source / "zavtrafx.wav"
    short = out / "Zavtra-Drive.mp4"
    ff(
        "-i",
        "city.mp4",
        "-i",
        fx,
        "-t",
        "9.133333",
        "-map",
        "0:v",
        "-map",
        "1:a",
        "-af",
        "afade=t=out:st=8.91:d=0.22",
        "-c:v",
        "copy",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        short,
    )
    # Both sides run on the same frame clock. End before the bank transition.
    shutil.copyfile(
        Path(os.environ["WINDIR"]) / "Fonts" / "arialbd.ttf", cache / "drive.ttf"
    )
    graph = (
        "[0:v]scale=540:960[l];[1:v]scale=540:960[r];[l][r]hstack=inputs=2:shortest=1,"
        "pad=1080:1032:0:72:color=0x10151c,"
        "drawtext=fontfile=drive.ttf:fontsize=31:text='РАЗГОН':fontcolor=0xd6e0e8:x=270-tw/2:y=35-th/2,"
        "drawtext=fontfile=drive.ttf:fontsize=31:text='НОВАЯ ВЕРСИЯ':fontcolor=0xffcf78:x=810-tw/2:y=35-th/2,"
        "drawbox=x=539:y=0:w=2:h=ih:c=0x10151c:t=fill[v]"
    )
    ff(
        "-i",
        root / "Zavtra-Rush.mp4",
        "-i",
        short,
        "-filter_complex",
        graph,
        "-map",
        "[v]",
        "-map",
        "1:a",
        "-t",
        "8.933333",
        "-af",
        "afade=t=out:st=8.78:d=0.15",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-c:v",
        "h264_nvenc",
        "-cq",
        "17",
        "-b:v",
        "6200k",
        out / "Zavtra-Drive-AB.mp4",
    )
    cut.build(0, 300, cache / "intro.mp4", city_zoom=0.12)
    ff("-ss", "10", "-i", full, "-map", "0:v", "-an", "-c:v", "copy", "tail.mp4")
    (cache / "drive.txt").write_text(
        "file 'intro.mp4'\nfile 'tail.mp4'\n", encoding="ascii"
    )
    ff(
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        "drive.txt",
        "-i",
        fx,
        "-map",
        "0:v",
        "-map",
        "1:a",
        "-c:v",
        "copy",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        out / "Zavtra-Drive-Full.mp4",
    )

    player(out)


def player(out):
    for suffix, time, name, width in [
        ("-AB", 1.45, "AB", 1080),
        ("", 6.46, "City", 540),
        ("", 0.20, "Face", 540),
    ]:
        cap = cv2.VideoCapture(str(out / f"Zavtra-Drive{suffix}.mp4"))
        cap.set(cv2.CAP_PROP_POS_MSEC, 1000 * time)
        ok, im = cap.read()
        cap.release()
        if not ok:
            raise RuntimeError(name)
        im = cv2.resize(
            im,
            (width, round(im.shape[0] * width / im.shape[1])),
            interpolation=cv2.INTER_AREA,
        )
        assert cv2.imwrite(str(out / f"Drive-{name}.jpg"), im, [1, 95])
    shutil.copyfile(root / "Drive.html", out / "Zavtra-Drive.html")


if __name__ == "__main__":
    edit(*(Path(arg).resolve() for arg in sys.argv[1:]))
