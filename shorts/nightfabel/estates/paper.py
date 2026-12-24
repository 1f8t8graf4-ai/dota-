"""Printed stationery in ground coordinates. The same paths anchor the 3D lots."""

from world import *
from PIL import Image, ImageDraw, ImageFont
import cv2
from functools import lru_cache

K = 100


def uv(x, y):
    return round((x + 35) * K), round((18 - y) * K)


@lru_cache(None)
def font(f, n):
    if f == "m":
        s = "../../../tools/tt_demo_fonts/Montserrat-700.ttf"
    else:
        s = (
            "/usr/share/fonts/truetype/noto/NotoSerif-"
            + ("Bold" if f == "b" else "Regular")
            + ".ttf"
        )
    return ImageFont.truetype(s, n)


def coast(q):
    return (
        3.09
        + 0.22 * sin(0.91 * q)
        + 0.09 * sin(1.75 * q)
        - max(0, abs(q + 0.87) - 8) ** 1.85 * 0.35
    )


def lake():
    p = []
    for i in range(2):
        for v in np.linspace(-9.75, 7.99, 130)[:: 1 - 2 * i]:
            p.append(((2 * i - 1) * coast(v), v))
        for a in np.linspace(0, pi, 50):
            p.append(
                (
                    (2 * i - 1) * coast(v) * cos(a),
                    v - (2 * i - 1) * sin(a) * (1.7 if i else 1.12),
                )
            )
    return p


def sheet():
    im = Image.new("RGB", (4750, 3600), "#1c3735")
    d = ImageDraw.Draw(im)

    def rect(a, b, c, e, col, ed=None, w=1):
        d.rectangle([uv(a, e), uv(c, b)], col, ed, w)

    def line(p, c, w=1):
        d.line([uv(*a) for a in p], c, w, joint="curve")

    def text(x, y, s, h, f="m", c="#213b3d", a="mm"):
        d.text(uv(x, y), s, c, font(f, round(K * h)), anchor=a)

    ink = "#203839"
    red = "#8f3726"
    gold = "#bd924f"
    gray = "#69726a"
    rect(-34.8, -16.79, 11.86, 16.79, "#101f20")
    rect(-34.8, -16.53, 11.58, 16.86, "#633326", "#9c5035", 10)
    rect(-34, -16.22, 11.25, 16.49, None, gold, 3)
    for x in [-33.7, -10.98]:
        for o, c in [
            (0.22, "#864e36"),
            (0.14, "#c9b797"),
            (0.085, "#f3eddb"),
            (0.045, "#c7af91"),
            (0, "#f6efdb"),
        ]:
            rect(x, -15.99 - o, x + 21.96, 16.04 - o, c)
        rect(x + 0.5, -15.43, x + 21.46, 15.51, None, gold, 3)
        rect(x + 0.58, -15.36, x + 21.39, 15.43, None, "#ad9b7c", 1)
        text(
            x + 1.07,
            -14.77,
            "М Е Г А П О Л И С     /     Б А Н К",
            0.235,
            "m",
            gray,
            "lm",
        )
    text(-22.72, 13.07, "КРЕДИТНЫЙ ДОГОВОР", 1.17, "b")
    text(-22.72, 11.53, "№  2 4 − 0 7     /     М О С К В А", 0.324)
    text(-22.72, 7.23, "24 000 000 €", 1.76, "b", red)
    for y in [10.33, 4.81, -2.36, -9.6]:
        line([(-32, y), (-13.38, y)], gold, 4)
    for j in range(3):
        x = -31.5 + 6.32 * j
        text(x, 3.54, ["КРЕДИТОР", "ЗАЁМЩИК", "СРОК КРЕДИТА"][j], 0.38, "m", ink, "lm")
        text(
            x,
            2.38,
            ["Банк «Мегаполис»", "ООО «Рай»", "36 месяцев"][j],
            0.458,
            "r",
            ink,
            "lm",
        )
        for k, r in enumerate([4.76, 3.82, 4.31, 2.77]):
            rect(x, 0.94 - 0.6 * k, x + r, 0.94 - 0.6 * k + 0.05, "#8c8d7e")
    text(-22.72, -3.18, "5.    РЕКВИЗИТЫ И ПОДПИСИ СТОРОН", 0.48, "m")
    for x, s in [(-28.2, "ЗАЁМЩИК"), (-18.91, "КРЕДИТОР")]:
        text(x, -4.32, s, 0.31, "m", ink)
        text(x, -4.92, "ООО «Рай»" if x < -20 else "Банк «Мегаполис»", 0.296, "r")
        line([(x - 2.85, -6.52), (x + 2.85, -6.52)], ink, 2)
        text(x, -6.96, "П О Д П И С Ь", 0.188, "m", gray)
        text(x, -8.12, "М. П.", 0.216, "r", gray)
    for i in range(6):
        rect(
            -31, -10.6 - i * 0.48, -14.32 - (i % 3) * 1.23, -10.55 - i * 0.48, "#a1a395"
        )
    # Printed site plan, north arrow, scale bar and parcel boundaries
    text(0, 14.33, "РАЙ МИЛЛИОНЕРОВ", 1.47, "b")
    text(
        0,
        13.04,
        "Г Е Н Е Р А Л Ь Н Ы Й   П Л А Н      /      7   Р Е З И Д Е Н Ц И Й",
        0.32,
        "m",
        gray,
    )
    rect(-9.9, -12.24, 9.9, 12.37, "#e1e3cc", gold, 3)
    for i in range(-9, 10):
        line([(i, -12.24), (i, 12.37)], "#ced6c2", 1)
    for j in range(-12, 13):
        line([(-9.9, j), (9.9, j)], "#ced6c2", 1)
    for i, (x, y) in enumerate(plots):
        a = -np.sign(x) * 1.12
        cs = cos(a)
        sn = sin(a)
        if i < 6:
            rect(
                x - 2.91,
                y - 3.23,
                x + 2.91,
                y + 3.23,
                ["#b7c6a1", "#c4cca9"][i % 2],
                "#fdf4d7",
                6,
            )
        else:
            rect(-3.43, 8.94, 3.43, 12.32, "#bdc9a0")

        def pt(u, v):
            return (x + u * cs - v * sn, y + u * sn + v * cs)

        for k in [0, 0.28, 0.66]:
            q = [
                pt(u, v)
                for u, v in [
                    (-2 + k, -1.24 + k),
                    (2 - k, -1.24 + k),
                    (2 - k, 1.24 - k),
                    (-2 + k, 1.24 - k),
                    (-2 + k, -1.24 + k),
                ]
            ]
            if k == 0:
                d.polygon([uv(*a) for a in q], "#e1d8b8")
            line(q, "#768777", 3 if k == 0 else 1)
        line([pt(-2, 0), pt(2, 0)], "#768777", 2)
        if i < 6:
            text(x, y - 2.08, "В И Л Л А    0" + str(i + 1), 0.266, "m", "#405e53")
    lk = lake()
    d.polygon([uv(*a) for a in lk], "#3e9196")
    line(lk + [lk[0]], "#fcf2d3", 22)
    for j in range(1, 4):
        line(
            [(x * (1 - j * 0.041), (y + 1) * (1 - j * 0.017) - 1) for x, y in lk],
            "#80bbb1",
            2,
        )
    rnd = random.Random(44)
    for j in range(520):
        x, y = rnd.uniform(-2.51, 2.51), rnd.uniform(-10.22, 8.19)
        line(
            [(x, y), (x + rnd.uniform(0.021, 0.34), y)],
            rnd.choice(["#66aaa5", "#388b90", "#4e9995"]),
            rnd.choice([1, 2, 3]),
        )
    for x in [-9.48, 9.48]:
        line([(x, -11.88), (x, 11.94)], "#faf2de", 48)
    text(9, 11.58, "С", 0.36)
    d.polygon([uv(8.67, 10.38), uv(9, 11.31), uv(9.33, 10.38), uv(9, 10.67)], ink)
    text(-9.72, -13.49, "МОСКОВСКАЯ ОБЛАСТЬ", 0.366, "m", ink, "lm")
    text(9.6, -13.49, "МАСШТАБ   1 : 1000", 0.366, "m", ink, "rm")
    for j in range(6):
        rect(
            -2.1 + j * 0.7,
            -13.6,
            -1.4 + j * 0.7,
            -13.45,
            ink if j % 2 == 0 else "#e9dfbc",
            ink,
        )
    text(9.65, -14.74, "ПРИЛОЖЕНИЕ    02", 0.264, "m", gray, "rm")
    return np.asarray(im)


if __name__ == "__main__":
    image = sheet()
    if os.environ.get("DAYLIGHT") == "1":
        from daylight import stationery

        image = stationery(image)
    cv2.imwrite(root + "/plan.png", image[:, :, ::-1])
