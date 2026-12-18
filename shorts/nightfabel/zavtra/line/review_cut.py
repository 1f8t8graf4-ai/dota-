"""Review frames decoded from the deliverables and check the conformed soundtrack."""

from pathlib import Path
import cv2, numpy as np, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont

cv2.setNumThreads(1)
base = Path(__file__).parent.resolve()
cache = Path(os.environ["DUET"])


def frames(path, indices):
    c = cv2.VideoCapture(str(path))
    out = []
    for n in indices:
        if c.get(1) != n:
            c.set(1, n)
        ok, im = c.read()
        if not ok:
            raise RuntimeError(n)
        out.append(im)
    c.release()
    return out


def hands():
    # Keep both versions at native scale and compare the same moments of speech.
    canvas = Image.new("RGB", (1080, 1290), "#111b2b")
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26
    )
    for k, (source, title) in enumerate([("Cradle", "БЫЛО"), ("Quiet", "СЕЙЧАС")]):
        x = 24 + k * 526
        draw.text((x, 33), title, font=font, fill="#ffdb9a")
        for j, im in enumerate(frames(base / ("Vadim-" + source + ".mp4"), [23, 45])):
            img = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
            canvas.paste(img.crop((333, 543, 836, 996)), (x, 89 + j * 472))
            if j:
                canvas.paste(img.crop((303, 1170, 806, 1397)), (x, 1033))
    canvas.save(base / "Vadim-Quiet.jpg", quality=95, subsampling=0)


def audio(path):
    return subprocess.check_output(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-i",
            str(path),
            "-map",
            "0:a:0",
            "-c:a",
            "copy",
            "-f",
            "hash",
            "-",
        ]
    )


def validate():
    path = base / "Zavtra-Quiet.mp4"
    assert audio(path) == audio(base.parent / "signal" / "Zavtra-Signal.mp4")
    c = cv2.VideoCapture(str(path))
    assert (c.get(3), c.get(4), c.get(5), c.get(7)) == (1080, 1920, 30, 1800)
    # Review the approach to each cut and its landing, as well as a one-second sampling.
    joins = [
        71,
        260,
        328,
        692,
        799,
        825,
        916,
        1251,
        1323,
        1366,
        1472,
        1551,
        1635,
        1720,
        1764,
    ]
    marks = sorted(
        {n + j for n in joins for j in [-1, 0, 6]}
        | {n for n in range(15, 1800, 30)}
        | {1274, 1296, 1799}
    )
    strip = []
    prev = None
    dim = []
    repeated = []
    for i in range(1800):
        ok, a = c.read()
        assert ok, i
        b = cv2.resize(a, (180, 320), interpolation=cv2.INTER_AREA)
        if b.max() < 50:
            dim.append(i)
        if prev is not None and np.array_equal(prev, b):
            repeated.append(i)
        prev = b.copy()
        if i not in marks:
            continue
        cv2.putText(b, str(i), (6, 20), 0, 0.48, (50, 255, 255), 1, cv2.LINE_AA)
        strip.append(b)
        if len(strip) == 18 or i == 1799:
            while len(strip) < 18:
                strip.append(np.zeros_like(b))
            cv2.imwrite(
                str(cache / f"qc-{i}.jpg"),
                np.vstack([np.hstack(strip[n : n + 6]) for n in (0, 6, 12)]),
                [1, 91],
            )
            strip = []
    assert not c.read()[0]
    c.release()
    print("1800 frames, audio packet hashes match. Dark:", dim, "identical:", repeated)


if __name__ == "__main__":
    if "hands" in sys.argv:
        hands()
    else:
        validate()
