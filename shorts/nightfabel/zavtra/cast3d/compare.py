"""One file for phones, side by side, with the right-hand soundtrack only."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import os, subprocess as sp

here = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
font = here.parents[3] / "tools/tt_demo_fonts/Montserrat-700.ttf"
banner = Image.new("RGB", (1440, 80), "#0d131e")
d = ImageDraw.Draw(banner)
for x, text, c in [
    (360, "MOTION   /   2D + 3D", "#d4e3ec"),
    (1080, "3D   /   НОВЫЙ МОНТАЖ", "#ffca78"),
]:
    d.text((x, 40), text, font=ImageFont.truetype(str(font), 31), anchor="mm", fill=c)
banner.save(cache / "castbar.png")
sp.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        here.parent / "motion/Zavtra-Motion.mp4",
        "-i",
        here / "Zavtra-Cast.mp4",
        "-i",
        cache / "castbar.png",
        "-filter_complex",
        "[0:v]scale=720:1280:flags=lanczos[l];[1:v]scale=720:1280:flags=lanczos[r];[l][r]hstack=inputs=2:shortest=1,pad=1440:1360:0:80[ab];[ab][2:v]overlay=0:0:eof_action=repeat[both]",
        "-map",
        "[both]",
        "-map",
        "1:a",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        "17",
        "-pix_fmt",
        "yuv420p",
        "-threads",
        "6",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        here / "Motion-vs-Cast.mp4",
    ],
    check=True,
)
