"""Common phone captions. Coordinates relative to the 720 x 1280 master."""

from canvas import Canvas, skia, cv2, W, H, np
from PIL import Image, ImageFont, ImageDraw
from functools import lru_cache


@lru_cache(None)
def lines_img(lines, sz):
    while True:
        font = ImageFont.truetype(
            "../../../tools/tt_demo_fonts/Montserrat-700.ttf", sz * 2
        )
        if max(font.getlength(s.lstrip("*")) for s in lines) < W * 1.52:
            break
        sz -= 1
    im = Image.new("RGBA", (W * 2, round(sz * 2.35 * len(lines) + 48)))
    draw = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        x = W * 0.945
        y = sz * 1.12 + sz * 2.35 * i + 18
        for dy, w, fg in [
            (6, 11, "#181928"),
            (0, 9, "#ffcb71" if ln.startswith("*") else "#fffaf2"),
        ]:
            draw.text(
                (x, y + dy),
                ln.lstrip("*"),
                font=font,
                fill=fg,
                stroke_fill="#151524",
                stroke_width=w,
                anchor="mm",
            )
    im = im.resize((W, im.height // 2), Image.Resampling.LANCZOS)
    return np.asarray(im)


def caption(im, text, y=0.704, sz=43):
    if not text:
        return im
    layer = lines_img(tuple(text.split("/")), sz)
    p = round(H * y - layer.shape[0] * 0.5)
    a = layer[:, :, 3:] / np.float32(255)
    area = im[p : p + len(layer)]
    area[:] = area * (1 - a) + layer[:, :, :3] * a
    return im


def save(folder, i, frame, words, y=0.705, size=44):
    cv2.imwrite(f"{folder}/{i:03d}.jpg", frame[:, :, ::-1], [1, 96])
    if words:
        caption(frame, words, y, size)
    cv2.imwrite(f"{folder}/t{i:03d}.jpg", frame[:, :, ::-1], [1, 96])
