"""Reproducible, time-aligned frame sheet for the review. No scaling of content within shots."""

import sys
import cv2
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

src = Path(__file__).resolve().parents[4] / "tools/tt_demo_fonts"


def font(n):
    return ImageFont.truetype(str(src / "Montserrat-700.ttf"), n)


samples = [
    (347, "Банк"),
    (504, "Кабинет шефа"),
    (641, "Кредитное дело"),
    (911, "VOODOO"),
    (985, "Танцпол"),
    (1296, "Звонок"),
]
sheet = Image.new("RGB", (1290, 1786), "#0c101b")
d = ImageDraw.Draw(sheet)
d.text((42, 33), "ЗАВТРА   /   ПЕРВАЯ МИНУТА", font=font(31), fill="#f9f2df")
d.text(
    (1248, 36),
    "СЛЕВА   БЫЛО      /      СПРАВА   СЕЙЧАС",
    font=font(21),
    fill="#f8c685",
    anchor="ra",
)
for k, path in enumerate([sys.argv[1], "Inside-phone.mp4"]):
    cap = cv2.VideoCapture(path)
    for j, (f, t) in enumerate(samples):
        cap.set(cv2.CAP_PROP_POS_FRAMES, f)
        ok, im = cap.read()
        assert ok
        x = 42 + (j % 2) * 632
        y = 102 + (j // 2) * 554
        if not k:
            d.text(
                (x, y),
                f"00:{f//30:02d}.{round(f%30*100/30):02d}",
                fill="#f7c387",
                font=font(22),
            )
            d.text((x + 122, y), t, fill="#ededee", font=font(22))
        sheet.paste(
            Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).resize(
                (279, 496), Image.Resampling.LANCZOS
            ),
            (x + 289 * k, y + 36),
        )
    cap.release()
sheet.save("Frames.jpg", quality=92)
