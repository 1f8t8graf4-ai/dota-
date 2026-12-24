"""Render from zavtra, reusing the 60 s guide track from Tableau."""

import sys, os, subprocess
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache

root = Path(__file__).resolve().parent
cache = Path(os.environ["DUET"])
cv2.setNumThreads(1)


@lru_cache(None)
def source(path):
    c = cv2.VideoCapture(str(root.parent / path))
    assert c.isOpened()
    return c


def get(path, i):
    c = source(path)
    if round(c.get(1)) != i:
        c.set(1, i)
    ok, im = c.read()
    assert ok
    return im


def old(i):
    return get("line/Zavtra-Receiver.mp4", i)


def first(i):
    if i >= 72:
        if i < 162:
            if i >= 148:
                return old(i)
            f = i + 7 * (148 - i) / 76
            j = int(f)
            return cv2.addWeighted(old(j), 1 - (f - j), old(j + 1), f - j, 0)
        if i >= 327:
            return old(i)
        if i < 177:
            from palette import lay, title as caption, frame
            import rain_tableau

            b = rain_tableau.street.side(76 + (i - 162) * 0.87)
            lay(cv2.cvtColor(b, cv2.COLOR_RGB2BGR))
            caption("ЛЕЖАТ У ТЕБЯ", "ЗА СПИНОЙ.")
            return frame()
        return get("tableau/Zavtra-Tableau.mp4", i)
    sys.path.insert(0, str(root.parent / "tableau"))
    from glass import window

    im = window(i)
    if i >= 61:
        target = old(i + 7)
        x = int(1280 * (71 - i) / 10) - 120
        a = np.clip((np.arange(1080) - x) / 148, 0, 1)[None, :, None]
        pillar = 1.0 - 0.95 * np.exp(-(((np.arange(1080) - x - 74) / 102) ** 2))[None, :, None]
        im = ((im * (1 - a) + target * a) * pillar).astype(np.uint8)
    return im


cues = [
    (458, "ИЗ ТВОЕГО КАБИНЕТА|ВИДНО ПОЛ-МОСКВЫ."),
    (513, "ИЗ КАБИНЕТА ШЕФА —|ВТОРУЮ ПОЛОВИНУ."),
    (566, "ШЕФ НА ПЕНСИЮ,|ТЫ — В ЕГО КРЕСЛО."),
    (616, "ПО КРАЙНЕЙ МЕРЕ,|ТЫ ТАК ДУМАЕШЬ."),
    (657, "ШЕФ ПОРУЧАЕТ ТЕБЕ|«РАЙ МИЛЛИОНЕРОВ»."),
    (711, "ТЫ ПОДПИСЫВАЕШЬ КРЕДИТ|НА 24 МЛН ЕВРО."),
    (787, "В ЗАЛОГ БЕРЁШЬ ЗЕМЛЮ."),
    (825, ""),
    (899, "ПОЭТОМУ ОН|ОТКРЫВАЕТ ЕЩЁ ОДИН."),
    (952, "ЗДЕСЬ, В МОСКВЕ."),
    (979, "МЕБЕЛЬ ИЗ ИТАЛИИ."),
    (1012, "ДИЗАЙНЕР — ЯПОНЕЦ."),
    (1045, "В КЛУБ ВЛОЖИЛИ|БОЛЬШЕ ДВУХ МИЛЛИОНОВ."),
    (1104, "ЗА МЕСЯЦ ДО ОТКРЫТИЯ…"),
    (1135, "ПАРТНЁР ЗАБРАЛ|600 000 $."),
    (1187, "МИША ПРЕДЛАГАЕТ|ТЕБЕ ЕГО ДОЛЮ."),
    (1234, "ПОЛОВИНА У ТЕБЯ ЕСТЬ."),
    (1269, "ЗА ВТОРОЙ|ЗВОНИШЬ ВАДИМУ."),
    (1313, "— МАКС, У МЕНЯ…"),
    (1351, "— ВСЕГО ТРИСТА."),
    (1383, "СЛЫШИШЬ? «ВСЕГО»."),
    (1426, "А ТЫ УСЛЫШАЛ|ТОЛЬКО «ТРИСТА»."),
    (1476, ""),
    (1487, "ПОМНИШЬ ЗЕМЛЮ,|КОТОРУЮ ТЫ ВЗЯЛ В ЗАЛОГ?"),
    (1548, "ТАМ БЫЛ ПОЛИГОН|ХИМИЧЕСКОГО ОРУЖИЯ."),
    (1601, "СТРОИТЬ ТАМ НЕЛЬЗЯ."),
    (1635, "А ЗАСТРОЙЩИК|И НЕ СОБИРАЛСЯ."),
    (1678, "ОН ДАЖЕ ПРОЕКТ|НЕ ЗАКАЗАЛ."),
    (1722, "А ПОДПИСЬ ПОД КРЕДИТОМ|ЧЬЯ?"),
    (1764, "ЗАЯВЛЕНИЕ|ОБ УВОЛЬНЕНИИ."),
]


@lru_cache(4)
def title(s, top=False):
    img = Image.new("RGBA", (1080, 430))
    d = ImageDraw.Draw(img)
    for k, line in enumerate(s.split("|")):
        for size in range(57, 36, -1):
            face = ImageFont.truetype(
                str(root.parents[3] / "tools/tt_demo_fonts/Montserrat-700.ttf"), size
            )
            if face.getlength(line) < 972:
                break
        d.text(
            (540, 133 + 69 * k),
            line,
            anchor="mm",
            font=face,
            fill="#ffcb74" if k else "#fff8e9",
            stroke_width=5,
            stroke_fill="#18141b",
        )
    pic = np.asarray(img).astype("f")
    a = pic[:, :, 3:] / 255.0
    shade = 0.58 * np.clip(np.arange(430, dtype="f")[:, None, None] / 260, 0, 1)
    if top:
        shade = shade[::-1]
    return (1 - shade) * (1 - a), pic[:, :, 2::-1] * a


def shot(i):
    if i < 458:
        return first(i)
    if 825 <= i < 899:
        return old(i)
    from office import office, props, fly

    if i < 656:
        im = office(i)
    elif 947 <= i < 1116:
        im = fly(i)
    else:
        im = props(i)
    if 939 <= i < 955:
        # Match the circular plan to the unlit dance floor.
        from stage import ease

        a = ease(i, 939, 954)
        im = cv2.addWeighted(
            props(i) if i >= 947 else im, 1 - a, im if i >= 947 else fly(i), a, 0
        )
    s = next(row for t, row in reversed(cues) if t <= i)
    if s:
        mask, letter = title(s, i < 656)
        if i < 656:
            im[:430] = im[:430] * mask + letter
        else:
            im[-430:] = im[-430:] * mask + letter
    return im


bounds = [0, 458, 825, 947, 1116, 1487, 1800]


def render(j):
    lo, hi = bounds[j : j + 2]
    cmd = "ffmpeg -v error -y -f rawvideo -s 1080x1920 -r 30 -pix_fmt bgr24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 15 -maxrate 9500k -bufsize 12500k -profile:v high -level 4.1 -threads 5 -g 60".split()
    with subprocess.Popen(cmd + [str(cache / f"motion{j}.mp4")], stdin=subprocess.PIPE) as w:
        for i in range(lo, hi):
            if i % 60 == 0:
                print(i, flush=True)
            w.stdin.write(shot(i).tobytes())
        w.stdin.close()
        assert w.wait() == 0


def finish():
    (cache / "motion.txt").write_text(
        "".join(
            f"file 'motion{k}.mp4'\nduration {(bounds[k+1]-bounds[k])/30:.9f}\n" for k in range(6)
        )
    )
    subprocess.run(
        "ffmpeg -y -v error -f concat -safe 0 -i motion.txt -i".split()
        + [str(root.parent / "tableau/Zavtra-Tableau.mp4")]
        + "-map 0:v -map 1:a -c copy -movflags +faststart".split()
        + [str(root / "Zavtra-Motion.mp4")],
        cwd=cache,
        check=True,
    )


if __name__ == "__main__":
    for j in sys.argv[1:]:
        if j == "finish":
            finish()
        else:
            render(int(j))
