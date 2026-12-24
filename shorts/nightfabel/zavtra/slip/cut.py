"""Final 300 frames. Sources stay in DUET. Delivery in 9:16."""

import cv2, numpy as np, os, subprocess as sp
from pathlib import Path
from PIL import Image, ImageFont, ImageDraw
from functools import lru_cache
from math import *

cv2.setNumThreads(1)
root = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
out = root / "Zavtra-Slip.mp4"


@lru_cache(None)
def label(words, sz, color, border=5, face="impact"):
    font = ImageFont.truetype(face + ".ttf", sz)
    bbox = font.getbbox(words, stroke_width=border)
    im = Image.new("RGBA", (bbox[2] - bbox[0] + 22, bbox[3] - bbox[1] + 24))
    d = ImageDraw.Draw(im)
    d.text(
        (11 - bbox[0], 13 - bbox[1]),
        words,
        font=font,
        fill="#0b101a",
        stroke_width=border,
        stroke_fill="#0b101a",
    )
    d.text(
        (11 - bbox[0], 7 - bbox[1]),
        words,
        font=font,
        fill=color,
        stroke_width=border,
        stroke_fill="#0b101a",
    )
    return np.array(im)[:, :, [2, 1, 0, 3]].copy()


def paint(im, tile, x, y, scale, opacity=1):
    if opacity < 0.01:
        return
    q = cv2.resize(
        tile,
        None,
        fx=scale,
        fy=scale,
        interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_CUBIC,
    )
    h, w = q.shape[:2]
    x = round(x - w / 2)
    y = round(y - h / 2)
    a = q[:, :, 3:].astype("f") * (opacity / 255)
    crop = im[y : y + h, x : x + w]
    crop[:] = crop * (1 - a) + q[:, :, :3] * a


def e(x):
    return max(0.0, min(1.0, x))


Y, X = np.mgrid[-1:1:1920j, -1:1:1080j]
light = (
    1 - 0.153 * (X**2 + Y**2) ** 1.37 - 0.13 * np.exp(-(((Y - 0.645) / 0.21) ** 2))
).astype("f")[:, :, None]


def beat(im, i):
    cream = "#fff8e9"
    amber = "#ffba61"
    for a, b, word, col in [
        (1, 15, "МАКС!", cream),
        (17, 30, "ЗА ТОБОЙ", cream),
        (30, 42, "БЕЖИТ", cream),
        (42, 52, "ТВОЙ", cream),
        (52, 73, "ЛУЧШИЙ ДРУГ.", amber),
        (76, 92, "В СУМКЕ", cream),
        (93, 116, "ЕГО ПОСЛЕДНИЕ", cream),
        (176, 193, "ТАК ПОЧЕМУ", cream),
        (193, 212, "ТЫ ЖМЁШЬ", cream),
        (212, 233, "НА ГАЗ?", amber),
    ]:
        if a <= i < b:
            n = i - a
            tile = label(word, 112 if a != 1 else 144, col)
            size = min(1.0, 885 / tile.shape[1])
            bounce = 1 - 0.1 * exp(-n * 0.71) * cos(n * 1.24)
            paint(im, tile, 530, 1515 + 12 * exp(-n), size * bounce)
    if 116 <= i < 167:
        j = i - 116
        amount = "300" if j < 9 else "300 000" if j < 25 else "300 000 $"
        p = e((167 - i) / 4)
        n = j if j < 9 else j - 9 if j < 25 else j - 25
        paint(
            im,
            label(amount, 155, amber, 6),
            537,
            1480 + 20 * exp(-n),
            0.99 - 0.11 * exp(-n * 0.7) * cos(n),
            p,
        )
    if i >= 240:
        u = e((i - 240) / 10)
        p = 1 - (1 - u) ** 3
        y = 935 + 120 * e((i - 240) / 60)
        paint(
            im,
            label("М О С К В А", 99, cream, 4, "arialbd"),
            540,
            y + 55 * (1 - p),
            0.9 + 0.064 * p,
            p,
        )
        paint(im, label("2 0 1 2", 62, amber, 3, "arialbd"), 540, y + 108, 0.95, e((i - 247) / 8))


def frame(i):
    name = ("mirror" if i < 63 else "cash" if i < 169 else "avenue") + str(i)
    im = cv2.imread(str(cache / (name + ".jpg")))
    if im is None or im.shape != (1920, 1080, 3):
        raise ValueError(name)
    # Whip out of the side mirror, rack back from the cash and cut on acceleration.
    for a, strength in [(63, 27), (105, 13), (169, 17)]:
        if abs(i - a + 0.5) < 3:
            k = round(strength * exp(-0.51 * (i - a + 0.5) ** 2))
            im = cv2.blur(im, (2 * k + 1, 3))
    im = cv2.convertScaleAbs(im * light, alpha=1.061, beta=-2)
    beat(im, i)
    return im


if __name__ == "__main__":
    cmd = (
        "ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -i".split()
        + [cache / "slip.wav"]
        + "-vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset fast -crf 16 -maxrate 13M -bufsize 18M -profile:v high -level 4.1 -g 30 -af loudnorm=I=-14:TP=-1.6:LRA=7 -ar 48000 -c:a aac -b:a 192k -movflags +faststart".split()
        + [out]
    )
    with sp.Popen(cmd, stdin=sp.PIPE) as enc:
        for i in range(300):
            enc.stdin.write(frame(i).tobytes())
        enc.stdin.close()
        if enc.wait():
            raise RuntimeError("encode failed")
