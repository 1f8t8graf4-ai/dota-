"""Rush · continuous minute. All cue boundaries are half-open in 30 fps."""

from functools import lru_cache
import os, subprocess as sp, sys
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageFont, ImageDraw
from math import exp, cos, pi, sin

cv2.setNumThreads(1)
root = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
dest = root / "Zavtra-Rush.mp4"
# Vertical safe area. Lower captions stay above the feed controls.
warm = "#ffcb64"
cream = "#fffcf0"
fever = "#ff795a"
aqua = "#a2e8ff"
lines = [
    (0, 17, "", "МАКС!", aqua),
    (17, 54, "ВАДИМ — ТВОЙ", "ЛУЧШИЙ ДРУГ."),
    (54, 99, "ТЫ УВОЗИШЬ", "ВСЕ ЕГО ДЕНЬГИ."),
    (99, 143, "", "300 000 $"),
    (143, 176, "", "ТАК ПОЧЕМУ ТЫ", cream),
    (176, 213, "", "ЖМЁШЬ НА ГАЗ?"),
    (277, 301, "", "ТЫ — МАКС АНДРЕЕВ.", cream),
    (406, 460, "ИЗ ТВОЕГО КАБИНЕТА", "ВИДНО ПОЛ-МОСКВЫ."),
    (460, 514, "ИЗ КАБИНЕТА ШЕФА —", "ВТОРУЮ ПОЛОВИНУ."),
    (514, 549, "ШЕФ УХОДИТ", "НА ПЕНСИЮ."),
    (549, 598, "ТЫ УЖЕ ПРИМЕРЯЕШЬ", "ЕГО КРЕСЛО."),
    (598, 650, "ШЕФ ПОРУЧАЕТ ТЕБЕ", "«РАЙ МИЛЛИОНЕРОВ»."),
    (650, 714, "ТЫ ВЫДАЁШЬ КРЕДИТ", "НА 24 МЛН ЕВРО."),
    (714, 774, "В ЗАЛОГ БЕРЁШЬ", "ЗЕМЛЮ ПОД ПОСЁЛОК."),
    (825, 881, "А ЭТО", "МИША ВУДУ."),
    (881, 940, "ЕГО ТОШНИТ", "ОТ НОЧНЫХ КЛУБОВ."),
    (940, 982, "ПОЭТОМУ ОН ОТКРЫВАЕТ", "ЕЩЁ ОДИН."),
    (982, 1013, "", "МЕБЕЛЬ ИЗ ИТАЛИИ."),
    (1013, 1046, "", "ДИЗАЙНЕР — ЯПОНЕЦ."),
    (1113, 1169, "ДО ОТКРЫТИЯ МЕСЯЦ.", "ПАРТНЁР ЗАБРАЛ ВЗНОС.", fever),
    (1170, 1212, "МИША ПРЕДЛАГАЕТ", "ТЕБЕ ЕГО ДОЛЮ."),
    (1212, 1274, "У ТЕБЯ ЕСТЬ ПОЛОВИНА.", "ЗВОНИШЬ ВАДИМУ."),
    (1274, 1320, "«МАКС, У МЕНЯ", "ВСЕГО ТРИСТА».", aqua),
    (1320, 1375, "ОН СКАЗАЛ", "«ВСЕГО».", aqua),
    (1375, 1424, "ЭТО ВСЁ,", "ЧТО ОН НАКОПИЛ.", fever),
    (1424, 1487, "А ТЫ УСЛЫШАЛ", "ТОЛЬКО «ТРИСТА»."),
    (1487, 1547, "ПОМНИШЬ ЗЕМЛЮ", "ПОД ПОСЁЛОК?"),
    (1547, 1595, "ТАМ БЫЛ ПОЛИГОН", "ХИМИЧЕСКОГО ОРУЖИЯ.", fever),
    (1635, 1698, "СТРОИТЬ НИКТО", "И НЕ СОБИРАЛСЯ.", fever),
    (1698, 1746, "А ПОД КРЕДИТОМ", "ТВОЯ ПОДПИСЬ.", fever),
    (1746, 1774, "", "ВМЕСТО КРЕСЛА…", cream),
]


def ease(t):
    return min(1.0, max(0.0, t)) ** 2 * (3 - 2 * min(1.0, max(0.0, t)))


@lru_cache(None)
def label(words, sz, color, face="arialbd", stroke=6):
    font = ImageFont.truetype(face + ".ttf", sz)
    a, b, c, d = font.getbbox(words, stroke_width=stroke)
    img = Image.new("RGBA", (c - a + 30, d - b + 38))
    dr = ImageDraw.Draw(img)
    for dy, col in [(7, "#100e16"), (0, color)]:
        dr.text(
            (15 - a, 13 - b + dy),
            words,
            font=font,
            fill=col,
            stroke_width=stroke,
            stroke_fill="#0b1019",
        )
    return np.array(img)[:, :, [2, 1, 0, 3]].copy()


def paint(im, tile, y, z=1.0, alpha=1.0, x=519):
    if alpha <= 0:
        return
    q = cv2.resize(
        tile, None, fx=z, fy=z, interpolation=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC
    )
    h, w = q.shape[:2]
    roi = im[round(y - h / 2) : round(y - h / 2) + h, round(x - w / 2) : round(x - w / 2) + w]
    a = q[:, :, 3:].astype("f") * (alpha / 255)
    roi[:] = roi * (1 - a) + q[:, :, :3] * a


def titles(im, i):
    if 213 <= i < 274:
        u = ease((i - 213) / 9)
        a = 1 - ease((i - 267) / 7)
        y = 908 + 129 * ease((i - 213) / 58)
        paint(im, label("М О С К В А", 93, cream), y + 53 * (1 - u), 0.88 + 0.12 * u, a * u, 540)
        paint(im, label("2 0 1 2", 65, warm), y + 109, 1, a * ease((i - 221) / 7), 540)
    for lo, hi, top, bot, *tint in lines:
        if not lo <= i < hi:
            continue
        n = i - lo
        big = lo in (0, 99)
        y = 1420 if lo in (0, 17, 99) else 1394
        if lo == 176:
            y = 1553
        if 404 <= lo < 714 or 1375 <= lo < 1487:
            y = 1498
        if lo >= 1635:
            y = 1460
        if lo == 1113:
            y = 1526
        if lo in (1170, 1212):
            y = 1465
        if lo in (406, 460):
            y = 316
        if lo in (514, 549):
            y = 1540
        if lo == 1746:
            y = 222
        if lo == 277:
            y = 1495
        words = [
            (top, cream, y - 63, 0),
            (bot, tint[0] if tint else warm, y + 42 if top else y, 4 if top else 0),
        ]
        for s, col, at, delay in words:
            if not s or n < delay:
                continue
            u = n - delay
            tile = label(
                s, 138 if big else 84, col, "impact" if big else "arialbd", 7 if big else 6
            )
            z = min(1.0, 905 / tile.shape[1]) * (1 - 0.09 * exp(-u * 0.54) * cos(0.97 * u))
            paint(im, tile, at + 16 * exp(-u * 0.62), z)
        break


@lru_cache(12)
def raw(i):
    if i < 54:
        key = f"rmirror{round(62*i/53)}"
    elif i < 79 or 99 <= i < 143:
        key = f"rseat{i}"
    elif 143 <= i < 274:
        key = f"rstreet{i+26}"
    elif 274 <= i < 404:
        key = f"tower{i+51}"
    elif i >= 1746:
        key = f"rbody{i+18}"
    elif i >= 1635:
        key = f"rbody{round(1635+(i-1635)*128/110)}"
    else:
        key = f"rbody{i}"
    a = cv2.imread(str(cache / (key + ".jpg")))
    if a is None or a.shape != (1920, 1080, 3):
        raise ValueError((key, i))
    return a


Y, X = np.mgrid[0:1920, 0:1080].astype("f")
Y /= 1920
X /= 1080


# A foreground object crosses the lens. Time isn't frozen on the outgoing side.
def sweep(i, im):
    for j, d, axis, tone in [
        (54, 4, "side", [18, 17, 26]),
        (274, 6, "rise", [52, 31, 20]),
        (404, 5, "side", [16, 19, 29]),
        (460, 6, "rise", [23, 20, 19]),
        (598, 5, "page", [148, 193, 221]),
        (714, 4, "rise", [46, 33, 12]),
        (774, 4, "side", [16, 12, 24]),
        (1170, 4, "page", [93, 148, 196]),
        (1245, 6, "side", [14, 12, 10]),
        (1487, 5, "rise", [45, 28, 21]),
        (1635, 5, "page", [143, 181, 198]),
        (1746, 4, "side", [17, 15, 20]),
    ]:
        if abs(i - j + 0.5) >= d:
            continue
        u = ease((i - j + 0.5 + d) / (2 * d))
        coord = (
            X + 0.12 * (Y - 0.5)
            if axis == "side"
            else (1 - Y + 0.076 * (X - 0.5) if axis == "rise" else Y + 0.19 * (X - 0.5))
        )
        edge = coord - (u * 1.38 - 0.19)
        m = np.clip(0.5 - edge * 9, 0, 1)
        w = np.exp(-np.square(edge * 12)) * 0.92
        left = raw(j - 1) if i >= j else im
        right = im if i >= j else raw(j)
        im = cv2.blendLinear(left, right, 1 - m, m)
        im = cv2.blendLinear(im, np.full_like(im, tone), 1 - w, w)
    return im


def frame(i, stop_at_city=False, city_zoom=0.32):
    im = raw(i) if stop_at_city and i>=268 else sweep(i, raw(i))
    if 232 <= i < 274:
        u = ease((i - 232) / 42)
        z = 1 + city_zoom * u**2
        im = cv2.warpAffine(im, cv2.getRotationMatrix2D((525, 530), 0, z), (1080, 1920))
    if 176 <= i <= 202:
        # Keep road spray below the lens.
        z = 1 + 0.068 * (1 - ease((i - 176) / 26))
        im = cv2.warpAffine(im, cv2.getRotationMatrix2D((525, 1113), 0, z), (1080, 1920))
    # Move in on the impact of the seal, then follow the red pen from the
    # empty attachment back to Max's signature.
    if 688 <= i < 714 or 1653 <= i < 1746:
        if i < 714:
            u = (i - 688) / 26
            z = 1 + 0.135 * u
            cx, cy = 584, 1154
        else:
            u = (i - 1653) / 93
            z = 1 + 0.21 * u
            cx, cy = 526 - 147 * ease((i - 1680) / 45), 971 + 297 * ease((i - 1680) / 45)
        im = cv2.warpAffine(im, cv2.getRotationMatrix2D((cx, cy), u * 1.72, z), (1080, 1920))
    if 1777 <= i:
        z = 1 + 0.095 * (i - 1777) / 22
        im = cv2.warpAffine(im, cv2.getRotationMatrix2D((540, 1123), 0, z), (1080, 1920))
    for j in (
        54,
        79,
        99,
        143,
        176,
        -100 if stop_at_city else 274,
        404,
        460,
        598,
        714,
        774,
        1170,
        1245,
        1375,
        1424,
        1487,
        1635,
        1746,
    ):
        if abs(i - j + 0.5) < 3:
            k = round(
                (32 if j in (54, 143, 176, 274, 774) else 13) * exp(-0.51 * (i - j + 0.5) ** 2)
            )
            im = cv2.blur(
                im, (3, 1 + 2 * k) if j in (79, 99, 274, 460, 714, 1487) else (1 + 2 * k, 3)
            )
    # Film-wide black level and warm practicals. Preserve skin and cream paper.
    im = cv2.LUT(im, grade)
    if 821 <= i <= 830:
        im = cv2.addWeighted(
            im, 1, np.full_like(im, [131, 208, 255]), 0.65 * exp(-(((i - 824) / 3.3) ** 2)), 0
        )
    if i < 1746:
        cv2.multiply(im, shade, im, dtype=cv2.CV_8U)
    titles(im, i)
    return im


t = np.linspace(0, 1, 256)
grade = np.uint8(
    np.clip(
        np.stack(
            [t + v * np.sin(pi * t) + 0.014 * np.cos(pi * t) for v in (0.048, 0.046, 0.054)], -1
        )
        * 255,
        0,
        255,
    )
).reshape(256, 1, 3)
shade = cv2.merge(
    [
        np.float32(
            1
            - 0.27
            * np.exp(-(((Y - 0.756) / 0.114) ** 2))
            * np.minimum(1, np.maximum(0.0, 1.35 - (X - 0.5) ** 2 * 2))
        )
    ]
    * 3
)


def build(start=0, end=1800, target=dest, stop_at_city=False, city_zoom=0.32):
    cmd = "ffmpeg -v error -y -f rawvideo -s 1080x1920 -r 30 -pix_fmt bgr24 -i - -an -filter_threads 2 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v h264_nvenc -preset p5 -rc vbr -cq 17 -b:v 8300k -maxrate 12300k -bufsize 18M -pix_fmt yuv420p -g 60 -movflags +faststart".split()
    with sp.Popen(cmd + [target], stdin=sp.PIPE) as w:
        for i in range(start, end):
            w.stdin.write(frame(i, stop_at_city, city_zoom).tobytes())
            if i % 150 == 0:
                print(i, flush=True)
        w.stdin.close()
        if w.wait():
            raise RuntimeError("encode failed")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for n in sys.argv[1:]:
            assert cv2.imwrite(str(cache / f"rtest{n}.jpg"), frame(int(n)), [1, 97])
    else:
        build()
