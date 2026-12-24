"""Line up identical time codes from the first cut and the revised performance."""

import io
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

folder = Path(__file__).resolve().parent
key = "Noir-Vadim.jpg"
prev = subprocess.check_output(
    ["git", "show", "e8e9996:shorts/nightfabel/zavtra/line/" + key], cwd=folder
)
images = [Image.open(io.BytesIO(prev)), Image.open(folder / key)]
result = Image.new("RGB", (1276, 1348), "#111626")
draw = ImageDraw.Draw(result)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
for j, (im, title) in enumerate(zip(images, ("БЫЛО", "СТАЛО"))):
    x = j * 644
    draw.text(
        (x + 316, 40), title, font=font, anchor="mm", fill=("#b1bed3", "#ffda9d")[j]
    )
    # Row 1, phone at 2.67 s. Rows 2 and 3, poised index and returned index.
    for sx, sy, y, h in [(0, 666, 80, 490), (0, 1168, 582, 362), (644, 1168, 956, 362)]:
        result.paste(im.crop((sx, sy, sx + 632, sy + h)), (x, y))
result.save(folder / "Hands.jpg", quality=96, subsampling=0)
