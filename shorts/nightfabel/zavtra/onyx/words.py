"""An optical title, two anchored ID marks, and short phrases above mobile controls."""

from sets import *
from PIL import ImageFilter

ivory = "#fff9eb"
ice = "#b9e8ee"
amber = "#ffca76"


@lru_cache(88)
def make(text, size, shade, weight, style, space):
    im = Image.new("RGBA", (1250, 264))
    d = ImageDraw.Draw(im)
    face = "Unbounded" if style in ("marker", "display", "money") else "Montserrat"
    while (
        length := d.textlength(text, font=font(size, face, weight))
        + space * (len(text) - 1)
    ) > 920:
        size -= 1
    if style == "marker":
        side = length * 0.5 + 43
        d.rounded_rectangle(
            (625 - side, 75, 625 + side, 189), 14, fill=(9, 17, 26, 164)
        )
        for sign in (-1, 1):
            x = 625 + side * sign
            d.line(
                [(x - 21 * sign, 89), (x, 89), (x, 175), (x - 21 * sign, 175)],
                fill=amber,
                width=4,
            )
    if style == "display":
        for j in range(10, 0, -1):
            type_at(
                d, (625 + j * 0.18, 128 + j), text, size, "#613a1d", weight, face, space
            )
    type_at(d, (625, 128), text, size, shade, weight, face, space)
    sh = Image.new("RGBA", im.size, (1, 6, 14, 0))
    sh.putalpha(
        im.getchannel("A")
        .filter(ImageFilter.MaxFilter(11))
        .filter(ImageFilter.GaussianBlur(11))
    )
    sh.alpha_composite(im)
    a = np.asarray(sh)[:, 85:1165]
    return a[:, :, :3][:, :, ::-1].copy(), a[:, :, 3].astype("f") / 255.0


def setline(im, t, y, sz=60, c=ivory, m=1.0, w=680, kind="text", space=0):
    if m < 0.012:
        return
    rgb, alpha = make(t, sz, c, w, kind, space)
    yy = round(y * 1.5) - 132
    a = alpha * float(m)
    im[yy : yy + 264] = cv2.blendLinear(im[yy : yy + 264], rgb, 1.0 - a, a)


def ramp(f, a, b):
    return S(f, a, a + 5) * (1 - S(f, b - 5, b))


def cue(f, im):
    if 260 <= f < 325:
        u = ramp(f, 260, 324)
        # Extruded optical type viewed from above the near bridge.
        art = np.zeros((440, 1080, 3), "uint8")
        setline(art, "МОСКВА", 110, 133, ivory, 1.0, 680, "display", 3)
        setline(art, "2012", 201, 79, amber, 1.0, 620, "display", 19)
        v = S(f, 259, 323)
        x = 124 - 69 * v
        y = 39 - 25 * v
        p = A([[x, y - 28], [1080 - x, y + 1], [1106 - x, y + 393], [-29 + x, y + 366]])
        tr = cv2.getPerspectiveTransform(
            A([[0, 0], [1080, 0], [1080, 440], [0, 440]]), p
        )
        plate = cv2.warpPerspective(art, tr, (1080, 1920))
        light = cv2.cvtColor(plate, cv2.COLOR_BGR2GRAY)
        mask = cv2.resize(
            cv2.GaussianBlur(cv2.resize(light, (180, 320)), (0, 0), 3), (1080, 1920)
        )
        im = cv2.subtract(
            im, cv2.cvtColor(np.uint8(mask * (0.57 * u)), cv2.COLOR_GRAY2BGR)
        )
        im = cv2.addWeighted(im, 1.0, plate, u, 0)
    if 825 <= f <= 865:
        setline(
            im,
            "МИША ВУДУ",
            804 + 20 * (1 - S(f, 825, 839)),
            60,
            ivory,
            ramp(f, 825, 865),
            580,
            "marker",
            4,
        )
    if 977 <= f < 1009:
        v = ramp(f, 977, 1009)
        setline(im, "МЕБЕЛЬ ИЗ ИТАЛИИ", 925, 57, ivory, v, 740, "marker", 1)
        for i, col in enumerate(((95, 164, 5), (232, 238, 240), (60, 46, 229))):
            a = im[1474:1483, 426 + i * 76 : 502 + i * 76]
            a[:] = cv2.addWeighted(a, 1.0 - v, np.full_like(a, col), v, 0)
    if 1290 <= f < 1366:
        q = S(f, 1329, 1338)
        setline(
            im, "ВСЕГО", 823 + 67 * q, 83, ivory, ramp(f, 1290, 1366), 630, "money", 3
        )
        setline(im, "300 000 $", 919, 105, amber, ramp(f, 1294, 1329), 670, "money", 0)
    return im


# Editorial captions omitted when figures or the same wording already appear in the photography.
phrases = [
    (1, 21, "МАКС!"),
    (23, 66, "ЭТО ТВОЙ|ЛУЧШИЙ ДРУГ."),
    (73, 128, "ЕГО ПОСЛЕДНИЕ|300 000 $"),
    (130, 177, "ЛЕЖАТ У ТЕБЯ|ЗА СПИНОЙ."),
    (180, 252, "ТАК ПОЧЕМУ ТЫ|ЖМЁШЬ НА ГАЗ?"),
    (460, 505, "ИЗ ТВОЕГО КАБИНЕТА|ВИДНО ПОЛ-МОСКВЫ."),
    (520, 563, "ИЗ КАБИНЕТА ШЕФА —|ВТОРУЮ ПОЛОВИНУ."),
    (566, 611, "ШЕФ НА ПЕНСИЮ,|ТЫ — В ЕГО КРЕСЛО."),
    (617, 655, "ПО КРАЙНЕЙ МЕРЕ,|ТЫ ТАК ДУМАЕШЬ."),
    (657, 696, "ШЕФ ПОРУЧАЕТ ТЕБЕ"),
    (787, 823, "В ЗАЛОГ БЕРЁШЬ ЗЕМЛЮ."),
    (866, 902, "ЕГО УЖЕ ТОШНИТ|ОТ НОЧНЫХ КЛУБОВ."),
    (907, 950, "ПОЭТОМУ ОН|ОТКРЫВАЕТ ЕЩЁ ОДИН."),
    (951, 977, "ЗДЕСЬ, В МОСКВЕ."),
    (1045, 1080, "ЗА МЕСЯЦ ДО ОТКРЫТИЯ"),
    (1084, 1125, "ПАРТНЁР ЗАБРАЛ"),
    (1256, 1288, "— МАКС, У МЕНЯ…"),
    (1600, 1634, "СТРОИТЬ ТАМ НЕЛЬЗЯ."),
    (1489, 1547, "ПОМНИШЬ ЗЕМЛЮ,|КОТОРУЮ ТЫ ВЗЯЛ В ЗАЛОГ?"),
    (1549, 1597, "ТАМ БЫЛ ПОЛИГОН|ХИМИЧЕСКОГО ОРУЖИЯ."),
    (1636, 1675, "А ЗАСТРОЙЩИК|И НЕ СОБИРАЛСЯ."),
    (1679, 1719, "ОН ДАЖЕ ПРОЕКТ|НЕ ЗАКАЗАЛ."),
    (1722, 1760, "А ПОДПИСЬ|ПОД КРЕДИТОМ ЧЬЯ?"),
]
g = np.linspace(-1, 1, 405)
shade = np.float32(0.58 * np.exp(-((g * 1.62) ** 2)))


def captions(f, im):
    for a, b, raw in phrases:
        if a <= f < b:
            v = S(f, a - 1, a + 3) * (1 - S(f, b - 3, b))
            y = 926 if a != 1722 else 269
            if a in (657, 866, 907, 1549):
                y = 944
            if a == 866:
                y = 288
            if a == 1722:
                y = 207
            region = im[int(1.5 * y) - 202 : int(1.5 * y) + 203]
            shade_d = np.uint8(np.round(v * shade * 255))
            dark = cv2.resize(shade_d[:, None], (1080, 405))
            region[:] = cv2.multiply(
                region, cv2.cvtColor(255 - dark, cv2.COLOR_GRAY2BGR), scale=1 / 255
            )
            lines = raw.split("|")
            for n, line in enumerate(lines):
                hi = line in (
                    "300 000 $",
                    "ЖМЁШЬ НА ГАЗ?",
                    "ЛУЧШИЙ ДРУГ.",
                    "ПОД КРЕДИТОМ ЧЬЯ?",
                )
                setline(
                    im,
                    line,
                    y + 12 * (1 - v) + 53 * (n - 0.5 * (len(lines) - 1)),
                    78 if hi else 61,
                    amber if hi else ivory,
                    v,
                    770,
                    "text",
                    1,
                )
            break
    return im
