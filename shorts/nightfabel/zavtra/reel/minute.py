"""Two aligned sixty-second cuts. Each eye is rendered independently."""

from worlds import *
import avenue, skia as sk
from pathlib import Path
import subprocess as sp, sys, time

cache = Path(os.environ.get("TEMP", ".")) / "NFMinute"
cache.mkdir(exist_ok=True)
beats = [
    (0, "", "МАКС!"),
    (15, "ВАДИМ — ТВОЙ", "ЛУЧШИЙ ДРУГ."),
    (54, "ТЫ УВОЗИШЬ", "ЕГО СБЕРЕЖЕНИЯ."),
    (101, "", "300 000 $"),
    (143, "", "ТАК ПОЧЕМУ ТЫ"),
    (176, "", "ЖМЁШЬ НА ГАЗ?"),
    (213, "МОСКВА", "2012"),
    (277, "ТЫ —", "МАКС АНДРЕЕВ."),
    (318, "ТЕБЕ 29.", "ТЫ РАБОТАЕШЬ В БАНКЕ."),
    (360, "ТВОЙ ДОХОД —", "500 000 € В ГОД."),
    (406, "ИЗ КАБИНЕТА ВИДНО", "ПОЛ-МОСКВЫ."),
    (460, "ИЗ КАБИНЕТА ШЕФА —", "ВТОРУЮ ПОЛОВИНУ."),
    (505, "КОНДРАТЬЕВ УХОДИТ", "НА ПЕНСИЮ."),
    (550, "ТЫ УЖЕ МЕТИШЬ", "В ЕГО КРЕСЛО."),
    (587, "ШЕФ ДАЁТ ТЕБЕ ПРОЕКТ", "«РАЙ МИЛЛИОНЕРОВ»."),
    (643, "ТЫ ОДОБРЯЕШЬ КРЕДИТ", "НА 24 МЛН ЕВРО."),
    (714, "В ЗАЛОГ БЕРЁШЬ", "ЗЕМЛЮ ПОД ПОСЁЛОК."),
    (774, "А ВЕЧЕРОМ ЕДЕШЬ", "В КЛУБ."),
    (825, "А ЭТО", "МИША ВУДУ."),
    (881, "ЕГО ТОШНИТ", "ОТ НОЧНЫХ КЛУБОВ."),
    (940, "ПОЭТОМУ ОН ОТКРЫВАЕТ", "ЕЩЁ ОДИН."),
    (982, "", "МЕБЕЛЬ ИЗ ИТАЛИИ."),
    (1013, "", "ДИЗАЙНЕР — ЯПОНЕЦ."),
    (1054, "В КЛУБ УЖЕ ВЛОЖИЛИ", "БОЛЬШЕ ДВУХ МИЛЛИОНОВ."),
    (1113, "ЗА МЕСЯЦ ДО ОТКРЫТИЯ", "ПАРТНЁР ЗАБРАЛ ВЗНОС."),
    (1170, "МИША ПРЕДЛАГАЕТ", "ТЕБЕ ЕГО ДОЛЮ."),
    (1212, "У ТЕБЯ ЕСТЬ ПОЛОВИНА.", "ЗВОНИШЬ ВАДИМУ."),
    (1274, "«МАКС, У МЕНЯ", "ВСЕГО ТРИСТА»."),
    (1320, "ОН СКАЗАЛ", "«ВСЕГО»."),
    (1375, "ЭТО ВСЁ,", "ЧТО ОН НАКОПИЛ."),
    (1424, "А ТЫ УСЛЫШАЛ", "ТОЛЬКО «ТРИСТА»."),
    (1487, "ПОМНИШЬ ЗЕМЛЮ", "ПОД ПОСЁЛОК?"),
    (1547, "ТАМ БЫЛ ПОЛИГОН", "ХИМИЧЕСКОГО ОРУЖИЯ."),
    (1611, "", "СТРОИТЬ НЕЛЬЗЯ."),
    (1640, "ПРОЕКТА НЕТ.", "ШЕФ ЗНАЛ."),
    (1698, "А ПОД КРЕДИТОМ", "ТВОЯ ПОДПИСЬ."),
    (1746, "ТЕБЯ УВОЛИЛИ.", "ШЕФ ОСТАЛСЯ."),
]
cuts = [
    0,
    54,
    101,
    143,
    176,
    277,
    318,
    406,
    460,
    550,
    587,
    643,
    714,
    774,
    825,
    905,
    940,
    1113,
    1170,
    1212,
    1274,
    1375,
    1424,
    1487,
    1547,
    1640,
    1698,
    1746,
    1800,
]


def shot(i, ink):
    f = max(n for n in cuts if n <= i)
    u = (i - f) / (cuts[cuts.index(f) + 1] - f - 1)
    t = i / 30
    if f == 0:
        cam((10 - 15 * u, 24, 174 + 76 * u), (0, 26, 0), 45)
        sky(ink, True)
        for j in range(-5, 6):
            x = j * 100 - 33
            box(x, 0, -141, 8, 296, 7, "223248", 2)
            box(x + 6, 10, -143, 2, 252, 4, "ffb163", 4)
        with at(y=2.2 * sin(17 * t), d=4 * sin(11 * t)):
            man("v", t, ink, True, True, run=True)
        for y in (-10, 104):
            box(0, y, 69, 470, 21, 6, "1d293b", 2, 2)
        box(0, -54, 70, 451, 91, 9, "111e2c", 5)
        return render(ink, (0.99, 0.74, 0.51), (0.72, 0.86, 1))
    if f in (54, 101):
        if f == 54:
            cam(
                (-15 + 17 * u, 50 + 7 * u, 99 - 9 * u),
                (0, 17, 0),
                48,
                (0.65, 0.99, 0.38),
                164,
            )
        else:
            cam((17 + 8 * u, 65, 21 + 15 * u), (2, 19, 0), 53, (0.65, 0.99, 0.38), 164)
        luggage(t, ink)
        return render(ink, (1, 0.72, 0.44), (0.66, 0.82, 1))
    if f == 143:
        cam((173 - 13 * u, 44, 246 - 52 * u), (89, 39, 132), 48)
        car("273046", True)
        with at(98, 34, 134, b=-560 * u * u):
            for j in range(10):
                a = j * pi / 5
                tube((0, 0, 0), (0, 19 * sin(a), 19 * cos(a)), 1.44, "bfc7ce", 2)
            tube((0, 0, 0), (2, 0, 0), 5, gold, 2)
        box(0, -2, 0, 2600, 4, 2700, "333b4b", 2)
        sky(ink, True)
        return render(ink, (1, 0.72, 0.44), (0.6, 0.79, 1))
    if f == 176:
        return road(u, ink)
    if f in (277, 406, 460, 550, 587, 1274):
        k = "b" if f in (460, 587) else "v" if f == 1274 else "x"
        action = ease(u * 1.55) if f == 587 else 0
        if f == 277:
            cam(
                (-73 + 37 * u if not ink else -15 + 14 * u, 53, 248 - 43 * u),
                (0, 18, 0),
                46,
            )
        if f == 406:
            cam(
                (97 - 51 * u if not ink else -72 + 22 * u, 57, 293 - 35 * u),
                (8, 27, 0),
                49,
            )
        if f == 460:
            cam(
                (-21 + 21 * u if not ink else 7, 50 - 14 * u, 261 - 63 * u),
                (0, 14, 0),
                47,
            )
        if f == 550:
            cam((34 + 12 * u, 38, 190 - 10 * u), (0, 18, 0), 46)
        if f == 587:
            cam((-13, 119 + 18 * u, 136 - 32 * u), (-5, 1, 39 + 19 * action), 46)
        if f == 1274:
            cam(
                (32 - 32 * u if not ink else -8, 51 - 15 * u, 300 - 109 * ease(u)),
                (-17 * (1 - u), 21, 0),
                45,
            )
        office(ink, k, t, u, action, k == "v")
        return render(ink, (1, 0.8, 0.58), (0.74, 0.82, 0.96))
    if f in (318, 643, 1113, 1375, 1640, 1698, 1746):
        k = {
            318: "file",
            643: "sign",
            1113: "club",
            1375: "bank",
            1640: "no",
            1698: "sign",
            1746: "out",
        }[f]
        document(k, u if f != 1698 else 0.957 + 0.043 * u, ink)
        return render(ink)
    if f in (714, 1487, 1547):
        return lake(
            (
                (0.12 + 0.55 * u if f == 714 else 0.76 - 0.67 * u)
                if f != 1547
                else min(1, u * 1.14)
            ),
            ink,
            f == 1547,
        )
    if f == 774:
        art.init(540, 960, z=W / 540)
        avenue.draw(art.g, "clubInk" if ink else "club", u)
        return (
            art.surf.makeImageSnapshot()
            .toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)[:, :, :3]
            .copy()
        )
    if f in (825, 905, 1170):
        if f == 825:
            cam(
                (-82 + 36 * u if not ink else -15, 44 + 14 * u, 243 - 32 * u),
                (-6, 13, 0),
                47,
            )
        if f == 905:
            cam((-15, 29, 100 - 9 * u), (-25, 5, 54), 42, span=95)
        if f == 1170:
            cam((55 - 15 * u, 57, 218 - 16 * u), (-6, 13, 0), 45)
        bar(t, ink)
        return render(ink, (1, 0.71, 0.43), (0.74, 0.66, 0.72))
    if f == 940:
        return hall(u, ink)
    if f == 1212:
        mobile(u, ink)
        return render(ink)
    if f == 1424:
        cam((0, 7, 74 - 6 * u), (0, 0, 0), 46)
        sky(ink, True)
        for l in (-1, 1):
            with at(l * (27 - 19 * ease((u - 0.14 * (l + 1)) * 1.6)), 0, 0, d=l * 7):
                box(0, 0, 0, 14, 22, 0.86, "112838", 5, 0.31)
                box(0, 0, 0.49, 13.3, 21, 0.05, "ffffff", 6, tex=passcard(l))
        return render(ink)


@memo(None)
def passcard(l):
    init(400, 630, "172837")
    R(12, 12, 376, 606, "d69a4e", 3, 2)
    center("V O O D O O", 94, 41, "ffc275", 200)
    E(200, 218, 76, 76, "e5b068")
    center("V", 254, 105, "15283b", 200)
    center("МАКС" if l < 0 else "ВАДИМ", 384, 46, "ffffff", 200)
    center("300 000 $", 496, 61, "ffe6aa", 200)
    center("ДОЛЯ  В  КЛУБЕ", 562, 24, "e0d1b1", 200)
    return tex()


def overlay(img, i, ink):
    f, a, b = max(j for j in beats if i >= j[0])
    h, w = img.shape[:2]
    z = w / 540
    buf = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    c = sk.Surface(buf)
    art.g = c.getCanvas()
    g = art.g
    g.scale(z, z)
    if i < 54 or 143 <= i < 277:
        rng = random.Random(632)
        for j in range(147):
            x = (rng.random() * 550 - i * 0.88) % 550
            y = (rng.random() * 960 + i * rng.uniform(8, 21)) % 960
            if i >= 143 and i < 176:
                splash = rng.random()
                x = 266 + rng.random() * 290
                y = 812 + 78 * ((i - 143) / 32) - splash * max(0, x - 285) * 0.58
                art.P(
                    "8ce5f6ff",
                    (x, y),
                    (x + 6, y + random.Random(j + i).uniform(-7, 1)),
                    b=1.6,
                )
            else:
                art.P("53bbe1ed", (x, y), (x + 2, y - 14), b=0.89)
        if i < 54:
            for j in range(104):
                x = rng.random() * 540
                y = (rng.random() * 960 + i * rng.uniform(-0.13, 0.77)) % 960
                art.E(x, y, 1.3, 3.8, "48223e52")
                art.E(x + 0.4, y - 1.6, 0.64, 1.08, "e6b5dfff")
    cy = 757 if f != 213 else 364
    if f in (318, 360, 1274, 1320, 1375, 1113):
        cy = 814
    if f in (0, 15):
        cy = 682
    for j, s in enumerate([a, b]):
        if not s:
            continue
        color = "ffffff" if not j else "ffc554"
        if j and f in (1274, 1320):
            color = "92e4ff"
        if j and f >= 1547:
            color = "ff9471"
        face = "arialbd"
        sz = min(
            49 if f in [0, 101, 213] else 36, 46600 / art.font(face, 100).measureText(s)
        )
        y = cy + (j * 42 - 21 if a else 0) + 6 * (1 - ease((i - f) / 4))
        for dy, cl, sw in [(3, "bc081017", 9), (0, "111621", 6), (0, color, 0)]:
            art.T(s, 267, y + dy, sz, cl, 0.5, face, sw)
    c.flushAndSubmit()
    return cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)


def frame(i, k):
    v = shot(i, k)
    if v.shape[:2] != (H, W):
        v = cv2.resize(v, (W, H))
    if not k:
        v = cv2.LUT(
            v, np.clip((np.arange(256) - 88) * 1.084 + 88, 0, 255).astype("uint8")
        )
    if k:
        # printed ink contours local to the drawn version
        q = cv2.cvtColor(v, cv2.COLOR_BGR2GRAY)
        lines = cv2.Canny(q, 65, 155)
        mask = cv2.cvtColor(255 - (lines // 5), cv2.COLOR_GRAY2BGR)
        v = cv2.multiply(v, mask, scale=1 / 255)
    else:
        glint = cv2.resize(v, (W // 12, H // 12))
        lights = cv2.GaussianBlur(
            cv2.subtract(glint, (135, 135, 135, 0)), (11, 11), 2.6
        )
        v = cv2.addWeighted(v, 1, cv2.resize(lights, (W, H)), 0.21, 0)
    # Fast whip pans are applied to the camera image only.
    for cut in [54, 143, 277, 406, 587, 714, 825, 940, 1212, 1375, 1547, 1640, 1746]:
        if -4 <= i - cut < 4:
            z = (i - cut + 0.5) / 4
            smear = (1 - abs(z)) ** 2
            d = round(92 * smear * W / 540) * (-1 if z > 0 else 1)
            vertical = cut in [277, 406, 587, 714, 1375, 1640, 1746]
            v = cv2.warpAffine(
                v,
                np.float32(
                    [[1, 0, 0 if vertical else d], [0, 1, d if vertical else 0]]
                ),
                (W, H),
                borderMode=cv2.BORDER_REPLICATE,
            )
            size = 1 + int(W * 0.105 * smear)
            v = cv2.blur(v, (1, size) if vertical else (size, 1))
    return overlay(v, i, k)


def samples(indices, cols=5, width=188, name="grid"):
    rows = []
    for i in indices:
        pair = np.hstack([frame(i, k) for k in (0, 1)])
        q = cv2.resize(
            pair, (width * 2, round(width * 16 / 9)), interpolation=cv2.INTER_AREA
        )
        cv2.putText(q, str(i), (6, 20), 0, 0.52, (40, 220, 250), 2)
        rows.append(q)
    while len(rows) % cols:
        rows.append(np.zeros_like(q))
    cv2.imwrite(
        str(cache / (name + ".jpg")),
        np.vstack([np.hstack(rows[i : i + cols]) for i in range(0, len(rows), cols)]),
    )


if __name__ == "__main__":
    samples(list(map(int, sys.argv[1:])), 4, 181)
