import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path[1:1] = [str(root / f) for f in ("facet", "pulse", "vault", "axis", "rush")]
from design import *
import desk

flat = rx(-pi / 2)


@memo(None)
def screen(state):
    m = desk.mobile(0)
    # Rebuild a copy, not a mutation of the phone geometry.
    obj = Model()
    obj.copy(m, [0, 0, 0])
    im = Image.new("RGB", (576, 960))
    p = ImageDraw.Draw(im)
    for y in range(960):
        k = math.exp(-(((y - 300) / 420) ** 2))
        p.line(
            (0, y, 576, y),
            fill=tuple(int(a + b * k) for a, b in [(4, 24), (13, 56), (27, 86)]),
        )

    def tx(y, t, s, c="#fffbee"):
        label(p, (288, y), t, s, c)

    for j in range(5):
        p.rectangle((25 + 12 * j, 42 - j * 6, 32 + 12 * j, 50), fill="#fafffd")
    tx(36, ["19:35", "19:35", "23:46", "23:46", "08:32", "08:32", "08:33"][state], 32)
    p.rectangle((486, 24, 543, 48), outline="white", width=3)
    p.rectangle((491, 29, 523, 43), fill="#b1deb4")
    if state < 2:
        tx(155, "Сообщения", 44)
        tx(271, "Вадим", 81)
        for j, t in enumerate(
            ["Макс, держись.", "Хоть клуб у нас", "остался."][: 1 if not state else 3]
        ):
            if j < 2:
                p.rounded_rectangle(
                    (36, 382 + j * 171, 538, 510 + 246 * j), radius=37, fill="#daecee"
                )
            tx(441 + j * 171 - max(0, j - 1) * 95, t, 52, "#112439")
        tx(879, "Ответить", 39, "#b6e0ff")
    else:
        name = "Миша Вуду" if state < 4 else "Вадим" if state == 4 else "Макс"
        p.ellipse((185, 123, 391, 329), fill="#b2844b" if state != 6 else "#343643")
        tx(226, name[0], 115)
        tx(428, name, 83)
        tx(
            545,
            ["вызов…", "00:03", "вызов…", "Входящий", "Пропущенный"][state - 2],
            56,
            "#ff9473" if state == 6 else "#d2efe7",
        )
        if state == 5:
            for x, c, t in [(152, "#ad3936", "Отбой"), (426, "#168761", "Ответить")]:
                p.rounded_rectangle((x - 123, 732, x + 123, 851), radius=41, fill=c)
                label(p, (x, 791), t, 39, "white")
        elif state < 5:
            p.rounded_rectangle((68, 735, 508, 850), radius=53, fill="#c13334")
            tx(792, "Завершить", 49)
        else:
            tx(792, "Перезвонить", 49)
    obj.panel((0, 0.338, 0), 1.67, 2.81, texture(im), flat, 5.25)
    return obj


@memo(None)
def badge(index):
    m = Model()
    im = Image.new("RGB", (1000, 620), "#162436")
    d = ImageDraw.Draw(im)
    for x in [18, 31]:
        d.rounded_rectangle(
            (x, x, 1000 - x, 620 - x), radius=22, outline="#e3b577", width=3
        )
    for j in range(15):
        d.arc(
            (470 + j * 20, -190 + j * 13, 1300, 590 + j * 13),
            140,
            328,
            fill="#344655",
            width=2,
        )
    for y, s, t, c in [
        (101, 46, "М О С К В А    /    2 0 1 2", "#ffdead"),
        (246, 149, "VOODOO", "#ffcf7e"),
        (380, 58, "ДОЛЯ В КЛУБЕ", "#f5e7cc"),
        (492, 83, "300 000 $", "#ffde92"),
    ]:
        label(d, (500, y), t, s, c)
    label(d, (828, 547), ["№ 17", "№ 24", "№ 35"][index], 37, "#d1b079")
    m.box((0, 0, 0), (3.8, 0.046, 2.38), "d09b64", 0.02, 1)
    m.panel((0, 0.025, 0), 3.78, 2.356, texture(im), flat, 5.13)
    return m


@memo(None)
def console():
    """Driver side cradle, leather insert, fan and temperature controls."""
    m = Model()
    m.box((0, -0.8, 0), (23, 1.3, 18), "152436", 0.4)
    m.box((0, -0.13, 0), (2.47, 0.26, 4.24), "22242f", 0.113)
    for sgn in [-1, 1]:
        m.box((sgn * 1.14, 0.08, 0), (0.27, 0.29, 4.21), "34313a", 0.09)
        m.box((sgn * 1.26, 0.19, 0), (0.03, 0.036, 4.1), "a0988d", 0.014, 1)
        m.box((sgn * 2, -0.067, 0), (1.36, 0.41, 18), "3e3538", 0.138)
        for j in range(75):
            m.box(
                (sgn * 1.57, 0.14, 0.118 * j - 4.4),
                (0.021, 0.017, 0.068),
                "b58965",
                0.007,
            )
        m.box((sgn * 2.83, 0.07, 0), (0.32, 0.43, 18), "806858", 0.099, 1)
    for z in [2, -2]:
        m.box((0, 0.086, z), (2.12, 0.28, 0.23), "38323a", 0.088)
    m.box((0, 0.024, -4.71), (5.15, 0.42, 4.7), "292b34", 0.12)
    m.box((0, 0.213, -3.18), (4.87, 0.041, 1.52), "100e17", 0.019)
    for k in range(10):
        m.box((0, 0.26, -4.27 - k * 0.134), (4.78, 0.033, 0.083), "363644", 0.012)
    for j in range(-1, 2):
        x = j * 1.48
        m.cyl(x, 0.18, -3.18, 0.627, 0.62, "191a21", 0.5, 56)
        m.cyl(x, 0.49, -3.18, 0.61, 0.038, "d8b287", 1, 56)
        m.cyl(x, 0.53, -3.18, 0.564, 0.06, "131520", 0.1, 56)
        m.box((x, 0.57, -3.51), (0.04, 0.021, 0.34), "e56131", m=6)
        for k in range(25):
            a = k * 0.19 - 2.28
            m.box(
                (x + 0.48 * sin(a), 0.564, -3.18 - 0.48 * cos(a)),
                (0.02, 0.012, 0.075),
                "ef9651" if k > 14 else "82ceee",
                m=5.56,
                R=ry(-a),
            )
    for j in range(9):
        m.box((0, 0, 2.38 + 0.086 * j), (2.1, 0.19, 0.04), "60646c")
    return m


def frame(i):
    note = i < 1911
    morning = i >= 3319
    incoming = i >= 3375
    offer = 2010 <= i < 2117
    a, b = (
        (1800, 1911)
        if note
        else (
            (2010, 2117)
            if offer
            else (
                (2117, 2216)
                if not morning
                else (3319, 3375) if not incoming else (3375, 3492)
            )
        )
    )
    t = (i - a) / (b - a)
    u = E(t)
    state = (
        int(i >= 1850)
        if note
        else 2 + int(i >= 2160) if not morning else 4 + int(incoming) + int(i >= 3467)
    )
    obj = screen(state)
    table = console() if morning and not incoming else desk.surface(incoming or note)
    props = [badge(k) for k in range(3)]
    if offer:
        eye = mix([0.8, 8.35, 6.1], [-0.26, 9.37, 3.55], u)
        look = mix([0.12, 0.1, 0.23], [0, 0.1, 0.2], t)
    elif note:
        eye = mix([2.4, 7.83, 6.64], [0.38, 4.87, 2.56], u)
        look = mix([-1.85, 0.13, 0.12], [0, 0.24, 0.25], E(t, 0, 0.62))
    elif incoming:
        eye = mix([-0.55, 5.19, 3.14], [-3.14, 8.76, 6.52], u)
        look = mix([0, 0.31, 0.05], [-0.16, 0.19, -0.4], u)
    else:
        eye = mix([1.66, 6.75, 5.92], [0.29, 4.68, 2.98], u)
        look = mix([-0.95, 0.17, 0.1], [0, 0.25, 0.24], E(t, 0, 0.55))
    begin(eye, look, 50, roll=0.058 - 0.074 * u)
    draw(table)
    if offer:
        for j in range(3):
            slide = E(i, 2010 + j * 28, 2032 + j * 28)
            if slide > 0:
                draw(
                    props[j],
                    [
                        (1 - slide) * (6 if j % 2 else -6) + 0.22 * (j - 1),
                        0.04 + j * 0.056 + 0.57 * sin(pi * slide),
                        (j - 1) * 1.76 + 0.08,
                    ],
                    ry(0.12 * (j - 1) + 0.34 * (1 - slide))
                    @ rz(0.12 * sin(pi * slide)),
                )
    else:
        buzz = sin(i * 2.35) * (
            0.06
            if incoming and i < 3467 and (i - 3375) % 26 < 13
            else 0.056 * hit(i, 1850, 6)
        )
        draw(
            obj,
            [0, 0.008, 0] if morning and not incoming else [buzz, 0.008, 0.15],
            ry(0 if morning and not incoming else -0.12 + 0.11 * u + buzz * 0.26),
        )
        if not morning and not note:
            draw(props[0], [-3.25, 0.04, -0.32], ry(-0.21))
        if incoming:
            draw(desk.fountain(), [1.68, 0.125, 0.96], ry(1.47) @ np.diag([0.8] * 3))
    bg(finish(9))
    if morning:
        glow(524, 162, 502, "ffe2a1", 0.64 if not incoming else 0.26)
        glow(0, 528, 512, "79d9ff", 0.21)
    elif not note:
        glow(26, 220, 329, "ef595f", 0.19 + 0.08 * sin(0.124 * i))
        glow(526, 624, 359, "8696ef", 0.22)
    if incoming:
        rect(0, 0, 540, 960, tint("091224", 0.43 * E(i, 3467, 3489)))
    return out()


if __name__ == "__main__":
    args = list(map(int, sys.argv[1:]))
    for i in (range(*args) if len(args) == 2 else args):
        im = frame(i)
        assert cv2.imwrite(str(cache / f"F{i}.jpg"), im, [1, 97]), i
        if not i % 100:
            print(i, flush=True)
