"""Measure the three exports and extract comparable regions at the same timecodes."""

from pathlib import Path
import cv2, numpy as np, subprocess, hashlib, json
from PIL import Image, ImageFont, ImageDraw

folder = Path(__file__).resolve().parent
cv2.setNumThreads(1)


def review(name):
    src = folder / ("Vadim-" + name + ".mp4")
    probe = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(src)]
        )
    )
    vid, aud = probe["streams"]
    assert vid["codec_name"] == "h264" and vid["pix_fmt"] == "yuv420p"
    assert (vid["width"], vid["height"]) == (
        (1440, 1350) if name == "Pair" else (1080, 1920)
    )
    assert (
        aud["codec_name"] == "aac"
        and abs(float(aud["duration"]) - float(vid["duration"])) < 0.03
    )
    data = src.read_bytes()
    assert data.index(b"moov") < data.index(b"mdat")
    pcm = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-xerror", "-i", str(src), "-vn", "-f", "s16le", "-"]
    )
    assert np.abs(np.frombuffer(pcm, "<i2")).max() > 1000
    cap = cv2.VideoCapture(str(src))
    delta = []
    prev = None
    picks = {}
    for n in range(202):
        ok, f = cap.read()
        assert ok
        small = cv2.resize(f, (240, 420), interpolation=cv2.INTER_AREA)
        if prev is not None:
            delta.append(cv2.absdiff(small, prev).mean())
        prev = small
        if n in [0, 37, 48, 62, 70, 78, 94, 105, 126, 185, 201] and name != "Pair":
            picks[n] = f
    assert not cap.read()[0] and min(delta) > 0
    cap.release()
    print(
        name,
        len(data),
        "bytes. Frame delta",
        min(delta),
        np.median(delta),
        max(delta),
        "index",
        np.argmax(delta) + 1,
    )
    return picks, hashlib.sha256(pcm).hexdigest()


if __name__ == "__main__":
    a, ha = review("Front")
    b, hb = review("Turn")
    _, hp = review("Pair")
    assert ha == hb == hp
    sheet = Image.new("RGB", (1416, 1932), "#101829")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26
    )
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 22)
    for i, (frames, title) in enumerate(
        [(a, "А    /    ПРЯМО"), (b, "Б    /    ВПОЛОБОРОТА")]
    ):
        left = i * 716
        draw.text((left + 350, 36), title, anchor="mm", font=font, fill="#ffdb9a")
        y = 70
        for n, x, top, h in [
            (48, 250, 460, 620),
            (78, 295, 625, 372),
            (37, 68, 1090, 334),
            (94, 0, 1210, 430),
        ]:
            if n == 94:
                crop = cv2.resize(
                    frames[n][top : top + 664], (700, h), interpolation=cv2.INTER_AREA
                )
            else:
                crop = frames[n][top : top + h, x : x + 700]
            sheet.paste(Image.fromarray(crop[:, :, ::-1]), (left, y))
            draw.rectangle((left, y, left + 94, y + 34), fill="#101829")
            draw.text(
                (left + 47, y + 17),
                f"{n/30:.2f} с".replace(".", ","),
                anchor="mm",
                font=small,
                fill="#fff5dd",
            )
            y += h + 21
    sheet.save(folder / "Vadim-Details.jpg", quality=96, subsampling=0)
    # Contact at the phone and release, plus first and last composition in both cuts.
    for tag, frames in [("front", a), ("turn", b)]:
        strips = [
            cv2.resize(frames[i], (189, 336), interpolation=cv2.INTER_AREA)
            for i in [0, 37, 62, 70, 78, 105, 126, 185, 201]
        ]
        cv2.imwrite("/tmp/office-" + tag + ".jpg", np.hstack(strips), [1, 95])
