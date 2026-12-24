import sys
from pathlib import Path

sys.path.insert(1, str(Path(__file__).resolve().parents[1] / "pulse"))
sys.path.insert(2, str(Path(__file__).resolve().parents[1] / "vault"))
from design import *

sys.path.insert(1, str(Path(__file__).resolve().parents[1] / "axis"))

import design as D

here = Path(__file__).resolve().parent

rows = """4 МАКС!
18
23 ЭТО ТВОЙ
40 ЛУЧШИЙ ДРУГ.
68
71 ЕГО ПОСЛЕДНИЕ
94 ТРИСТА ТЫСЯЧ
115 ДОЛЛАРОВ
131 ЛЕЖАТ У ТЕБЯ
152 ЗА СПИНОЙ.
179 ТАК ПОЧЕМУ
196 ТЫ ЖМЁШЬ
210 НА ГАЗ?
227
259 МОСКВА.
278 ДВЕ ТЫСЯЧИ
296 ДВЕНАДЦАТЫЙ ГОД.
328 ТЕБЕ 29.
363 ТЫ ВИЦЕ-ПРЕЗИДЕНТ
393 КРУПНОГО БАНКА.
416 500 ТЫСЯЧ ЕВРО
441 В ГОД.
459 ИЗ ТВОЕГО КАБИНЕТА
487 ВИДНО ПОЛ-МОСКВЫ.
513 ИЗ КАБИНЕТА ШЕФА
539 ВТОРУЮ ПОЛОВИНУ.
566 ШЕФ НА ПЕНСИЮ.
591 ТЫ
598 В ЕГО КРЕСЛО.
616 ПО КРАЙНЕЙ МЕРЕ,
634 ТЫ ТАК ДУМАЕШЬ.
656 ШЕФ ПОРУЧАЕТ ТЕБЕ
682 «РАЙ МИЛЛИОНЕРОВ».
711 ТВОЯ ПОДПИСЬ.
734 КРЕДИТ НА
747 24 МИЛЛИОНА ЕВРО.
787 В ЗАЛОГ
802 БЕРЁШЬ ЗЕМЛЮ.
825 А ЭТО
836 МИША ВУДУ.
860 ЕГО УЖЕ ТОШНИТ
879 ОТ НОЧНЫХ КЛУБОВ.
904 ПОЭТОМУ ОН
922 ОТКРЫВАЕТ ЕЩЁ ОДИН.
952 ЗДЕСЬ, В МОСКВЕ.
979 МЕБЕЛЬ ИЗ ИТАЛИИ.
1012 ДИЗАЙНЕР — ЯПОНЕЦ.
1046 В КЛУБ ВЛОЖИЛИ
1070 БОЛЬШЕ ДВУХ МИЛЛИОНОВ.
1093
1104 ЗА МЕСЯЦ
1118 ДО ОТКРЫТИЯ
1136 ПАРТНЁР ЗАБРАЛ
1156
1187 МИША ПРЕДЛАГАЕТ
1208 ТЕБЕ ЕГО ДОЛЮ.
1234 ПОЛОВИНА
1250 У ТЕБЯ ЕСТЬ.
1269 ЗА ВТОРОЙ
1283 ЗВОНИШЬ ВАДИМУ.
1314 МАКС…
1328 У МЕНЯ…
1339
1350 ВСЕГО…
1365 ТРИСТА.
1383 СЛЫШИШЬ?
1403 «ВСЕГО».
1426 А ТЫ УСЛЫШАЛ
1449 ТОЛЬКО «ТРИСТА».
1475
1487 ПОМНИШЬ ЗЕМЛЮ,
1509 КОТОРУЮ ТЫ ВЗЯЛ
1531 В ЗАЛОГ?
1548 ТАМ БЫЛ ПОЛИГОН
1570 ХИМИЧЕСКОГО ОРУЖИЯ.
1601 СТРОИТЬ ТАМ
1620 НЕЛЬЗЯ.
1635 А ЗАСТРОЙЩИК
1655 И НЕ СОБИРАЛСЯ.
1678 ОН ДАЖЕ ПРОЕКТ
1697 НЕ ЗАКАЗАЛ.
1710
1722 А ПОДПИСЬ
1737 ПОД КРЕДИТОМ
1755 ЧЬЯ?
1764 ЗАЯВЛЕНИЕ
1781 ОБ УВОЛЬНЕНИИ.""".splitlines()
cues = [(0, "")] + [(int(a.split()[0]), a.partition(" ")[2]) for a in rows]
headers = [
    (0, "СЕЙЧАС   /   НОЧЬ"),
    (240, "МОСКВА   /   НАБЕРЕЖНАЯ"),
    (320, "МОСКВА   /   БАНК"),
    (455, "МОСКВА   /   30 ЭТАЖ"),
    (511, "МОСКВА   /   31 ЭТАЖ"),
    (649, "БАНК   /   КРЕДИТ"),
    (765, "ПРОЕКТ   /   УЧАСТОК 07"),
    (825, "МОСКВА   /   НОЧНОЙ КЛУБ"),
    (902, "МОСКВА   /   КЛУБ VOODOO"),
    (1100, "VOODOO   /   ДО ОТКРЫТИЯ"),
    (1136, "−30 ДНЕЙ ДО ОТКРЫТИЯ"),
    (1170, "VOODOO   /   ДВА ВЗНОСА"),
    (1245, "МОСКВА   /   ЗВОНОК"),
    (1305, "МОСКВА   /   ВАДИМ"),
    (1375, "БАНК   /   СБЕРЕЖЕНИЯ"),
    (1424, "VOODOO   /   СМЕТА"),
    (1487, "ЗАЛОГ   /   УЧАСТОК 07"),
    (1563, "АРХИВ   /   ХИМПОЛИГОН"),
    (1635, "ПРОВЕРКА   /   ПРОЕКТ"),
    (1715, "БАНК   /   ДОГОВОР"),
]
noise = np.random.default_rng(59).normal(0, 2.4, (1080, 620)).astype("int16")


def shot(i):
    if i < 325:
        from road import drive

        drive(i)
    elif i < 455:
        bg(cv2.imread(str(cache / f"tower{i}.jpg")))
    elif i < 649:
        from suite import bank

        bank(i)
    elif 765 <= i < 825 or 1487 <= i < 1635:
        from estate import land

        land(i)
    elif 825 <= i < 1110:
        from nightlife import club

        club(i)
    elif 1110 <= i < 1487:
        from offer import phone

        phone(i)
    elif i >= 1764:
        from suite import office

        office(i, True, True)
    else:
        from contract import paper

        paper(i)
    return out()


# A foreground occluder follows the direction of the incoming shot. Each scene
# continues playing on its own side of the edit, titles are applied afterwards.
@memo(2)
def handle(index):
    return shot(index)


def bridge(i, im):
    for j, length, mode in [
        (54, 6, "seat"),
        (174, 4, "dip"),
        (240, 5, "light"),
        (325, 8, "rise"),
        (455, 5, "window"),
        (511, 5, "rise"),
        (649, 6, "page"),
        (765, 6, "map"),
        (825, 5, "light"),
        (1170, 5, "page"),
        (1245, 6, "call"),
        (1375, 6, "page"),
        (1424, 5, "sum"),
        (1487, 7, "map"),
        (1635, 6, "page"),
        (1764, 4, "sum"),
    ]:
        if not -length < i - j < length:
            continue
        t = E(i, j - length, j + length)
        if mode in ("light", "dip", "sum"):
            # A brief headlamp or an exposure cut, avoiding double faces.
            k = sin(pi * t) ** 3
            if mode == "light":
                bg(im)
                glow(112 + 305 * t, 421, 535, "ffdaba", 0.74 * k, 807)
                return out()
            if mode == "dip":
                return cv2.convertScaleAbs(im, alpha=1 - 0.80 * k)
            a = cv2.getRotationMatrix2D((540, 1070), 0, 1 + 0.11 * k)
            return cv2.warpAffine(im, a, (W, H))
        L, R = (im, handle(j)) if i < j else (handle(j - 1), im)
        x = np.linspace(0, 1, W, dtype=np.float32)[None, :]
        y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
        if mode == "map":
            z = np.sqrt(((x - 0.50) * 0.96) ** 2 + ((y - 0.55) * 1.44) ** 2) - t * 1.17 + 0.08
        elif mode == "page":
            z = 1 - y - 0.112 * x + 0.17 - t * 1.30
        elif mode == "rise":
            z = 1 - y + 0.055 * x + 0.09 - t * 1.24
        else:
            z = 1 - x + 0.11 * y + 0.12 - t * 1.42
        width = 0.09 if mode in ("seat", "rise", "window", "call") else 0.038
        mask = np.clip(0.5 - z / (2 * width), 0, 1)
        mask = mask * mask * (3 - 2 * mask)
        edge = 4 * mask * (1 - mask)
        tint0 = {
            "seat": [24, 16, 14],
            "window": [39, 28, 21],
            "rise": [49, 34, 25],
            "call": [38, 19, 10],
            "page": [176, 224, 255],
            "map": [160, 217, 255],
        }[mode]
        a = cv2.blendLinear(L, R, 1 - mask, mask)
        return cv2.blendLinear(
            a, np.broadcast_to(np.uint8(tint0), im.shape).copy(), 1 - edge, edge
        )
    return im


def frame(i):
    im = bridge(i, shot(min(i, 1799)))
    shake = sum(hit(i, j, 2.2) for j in [14, 23, 195, 743, 799, 1139, 1487, 1599, 1675])
    z = 1.018 + 0.016 * shake + 0.004 * sin(i * 0.157)
    if 1487 < i < 1635:
        z = 1.015 + 0.002 * sin(i * 0.18)
    m = cv2.getRotationMatrix2D((540, 950), 0.15 * sin(i * 0.09), z)
    m[:, 2] += [
        3 * sin(i * 0.17) + 6 * shake * cos(i * 2),
        3 * cos(i * 0.28) + 14 * shake * sin(2 * i),
    ]
    bg(cv2.warpAffine(im, m, (W, H), borderMode=cv2.BORDER_REFLECT_101))
    for j, k in [
        (202, ice),
        (241, "ffd1a1"),
        (455, gold),
        (765, gold),
        (825, "ff9a49"),
        (945, ice),
        (1487, red),
    ]:
        if abs(j - i) < 7:
            glow(265, 420, 890, k, 0.14 * hit(i, j, 2.8))
    rect(0, 0, 540, 200, gr(0, 0, 0, 200, "db020812", "00010915"))
    y = 673 + 181 * E(i, 1758, 1770)
    rect(0, y, 540, 290, gr(0, y, 0, y + 267, "00050911", "b3050911", "f0050911"))
    a, s = next(x for x in headers[::-1] if i >= x[0])
    accent = red if i < 240 or 1100 <= i < 1266 or i >= 1563 else gold
    if i < 1757:
        clean = out().copy() if i > 1749 else None
        el(34, 66, 4, 4, accent)
        glow(34, 66, 22, accent, 0.5 + 0.28 * sin(0.24 * i))
        txt(s, 49, 66, 12.4, white, 295, 0)
        right = f"02:14:{3+i//30:02}" if i < 240 else "2012"
        txt(right, 506, 66, 14, accent, 150, 1, 1)
        ln("44ffffff", 0.65, (31, 85), (507, 85))
        ln(accent, 1.3, (31, 85), (31 + 476 * i / 1800, 85))
        if clean is not None:
            opacity = E(i, 1749, 1757)
            bg(cv2.addWeighted(clean, opacity, out(), 1 - opacity, 0))
    a, s = next(x for x in cues[::-1] if i >= x[0])
    if s and not 325 <= i < 459 and i < 1764:
        u = i - a
        tr(260, 765 + 8 * hit(u, 0, 2), 1 + 0.055 * hit(u, 2, 1.6) - 0.09 * hit(u, 0, 1))
        k = (
            red
            if a in (860, 1136, 1156, 1403, 1570, 1620, 1699, 1755, 1781)
            else ice if a in (4, 836, 1314, 1351, 1383) else gold
        )
        txt(s, 0, 2, 31, "c3060911", 442, b=6)
        txt(
            s,
            0,
            0,
            31,
            (
                k
                if a
                in (
                    4,
                    40,
                    94,
                    152,
                    210,
                    328,
                    416,
                    487,
                    539,
                    598,
                    682,
                    747,
                    787,
                    836,
                    860,
                    979,
                    1012,
                    1070,
                    1156,
                    1234,
                    1283,
                    1314,
                    1351,
                    1403,
                    1449,
                    1570,
                    1620,
                    1699,
                    1755,
                    1781,
                )
                else white
            ),
            442,
        )
        pop()
    im = out()
    n = cv2.resize(noise[i % 118 : i % 118 + 960, i % 78 : i % 78 + 540], (W, H))
    cv2.add(im, cv2.merge([n] * 3), im, dtype=cv2.CV_8U)
    if i >= 1811:
        im = cv2.convertScaleAbs(im, alpha=1 - 0.97 * E(i, 1811, 1818))
    return im


bounds = [0, 174, 325, 455, 649, 765, 825, 945, 1110, 1230, 1487, 1635, 1818]


def part(k):
    lo, hi = bounds[k : k + 2]
    cmd = "ffmpeg -v error -y -f rawvideo -s 1080x1920 -r 30 -pix_fmt bgr24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -preset veryfast -crf 15 -maxrate 8300k -bufsize 10400k -profile:v high -level 4.1 -tune zerolatency -threads 2 -g 60".split()
    with sp.Popen(cmd + [str(cache / partname(k))], stdin=sp.PIPE) as w:
        for i in range(lo, hi):
            if i % 60 == 0:
                print(i, flush=True)
            w.stdin.write(frame(i).tobytes())
        w.stdin.close()
        assert w.wait() == 0


def partname(k):
    return f"facet{k}.mp4"


def assemble():
    # A partial export must not shift the narration of the following chapters.
    for k, (lo, hi) in enumerate(zip(bounds, bounds[1:])):
        path = cache / partname(k)
        count = sp.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v",
                "-show_entries",
                "stream=nb_frames",
                "-of",
                "csv=p=0",
                path,
            ]
        )
        if int(count) != hi - lo:
            raise ValueError(f"{path}: expected {hi-lo} frames, found {int(count)}")

    (cache / "facet.txt").write_text(
        "".join(
            f"file '{partname(k)}'\nduration {(bounds[k+1]-bounds[k])/30:.9f}\n"
            for k in range(len(bounds) - 1)
        )
    )
    sp.run(
        "ffmpeg -y -v error -f concat -safe 0 -i facet.txt -i mixFacet.wav -af loudnorm=I=-14:TP=-1.6:LRA=7 -ar 48000 -c:v copy -c:a aac -b:a 192k -movflags +faststart".split()
        + [here / "Zavtra-Facet.mp4"],
        cwd=cache,
        check=True,
    )


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        if arg == "finish":
            assemble()
        else:
            part(int(arg))
