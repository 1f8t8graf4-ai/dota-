"""Decode the two actual movies; the bottom row is an independent orbit of the grip."""

from PIL import Image, ImageDraw, ImageFont
import numpy as np
import cv2
import relief
from pathlib import Path

navy = "#111927"
cream = "#ffdb9a"
canvas = Image.new("RGB", (1080, 1360), navy)
draw = ImageDraw.Draw(canvas)


def label(x, y, s, size=24, color=cream):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    draw.text((x, y), s, font=f, fill=color, anchor="lm")


def still(movie, n):
    cap = cv2.VideoCapture(movie)
    cap.set(cv2.CAP_PROP_POS_FRAMES, n)
    ok, f = cap.read()
    cap.release()
    assert ok
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


def proof(angle):
    data, _, _ = relief.draw(0, 0, spin=angle, scale=3)
    im = Image.fromarray(data)
    im = im.crop(im.getbbox())
    im.thumbnail((300, 368), Image.Resampling.LANCZOS)
    return im


def check():
    for n, x, name, text in [(93, 24, "Turn", "БЫЛО"), (51, 548, "Grip", "НОВЫЙ ХВАТ")]:
        label(x, 48, text, 27)
        img = still("Vadim-" + name + ".mp4", n)
        canvas.paste(img.crop((334, 506, 842, 996)), (x, 86))
        canvas.paste(img.crop((287, 1150, 795, 1408)), (x, 592))
    label(24, 903, "Та же 3D-модель с трёх сторон", 28, "#f3efe2")
    for i, angle in enumerate([8, 52, 114]):
        im = proof(angle)
        canvas.paste(im, (180 + 360 * i - im.width // 2, 956), im)
    canvas.save("Vadim-Grip.jpg", quality=96, subsampling=0)


if __name__ == "__main__":
    check()
