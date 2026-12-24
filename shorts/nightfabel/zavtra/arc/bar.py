"""One bar, beginning with the offer and returning for the two contributions."""

from base import *
from model import model
import host

host.reset()


def title(line1, line2="", y=778):
    for j, w in enumerate([line1, line2]):
        if not w:
            continue
        for off, c in [(2, "df150f1e"), (0, "ffdc96" if j else "fff6e2")]:
            text(w, 263, y + 34 * j + off, 25, c, 820)


def wood(i):
    box(
        -60,
        -60,
        660,
        1110,
        linear(0, 0, 320, 950, "28151e", "63312e", "311c27", "110f20"),
    )
    rng = random.Random(89)
    for k in range(420):
        x, y = rng.uniform(-470, 467), rng.uniform(0, 970)
        seg(
            rng.choice(["155f402f", "18e49868", "29200714"]),
            rng.uniform(0.5, 2.4),
            (x, y),
            (x + 221, y + 6, x + 250, y - 9, x + 551, y + 3),
        )
    glow(65, 336, 232, 591, "ef9750", 102)
    glow(477, 121, 129, 407, "f9c871", 65)
    glow(268, 918, 430, 155, "050a19", 150)


def glass(x, y, z):
    tr(x, y, z)
    glow(15, 9, 97, 29, "0b0c1a", 231)
    el(0, 3, 56, 19, "4b282a")
    el(0, 4, 50, 16, "e0a668", 1.3)
    seg(
        grad(-92, 0, "54321e2c", "70472839", "bdde9154"),
        0,
        (-49, -89),
        (49, -89),
        (40, -4),
        (20, 9, -26, 9, -40, -4),
    )
    seg(
        grad(-52, 0, "96372a", "ee9843", "742c25"),
        0,
        (-43, -49),
        (43, -49),
        (37, -10),
        (21, 1, -29, 0, -37, -10),
    )
    el(0, -49, 43, 11, "ffc467")
    for a, b in [(-17, -46), (11, -46)]:
        tr(a, b, 1, r=a)
        box(-13, -12, 26, 25, grad(-13, 13, "fff3b7", "9cc17453"), 4)
        line(-10, -10, -10, 5, "ffe3ab", 1.5)
        back()
    for j in range(-4, 5):
        line(
            j * 11,
            -86,
            j * 9,
            -7,
            "72ffe4aa" if abs(j) >= 3 else "36ffefc9",
            3 if abs(j) == 3 else 1,
        )
    el(0, -89, 49, 12, "ffe7b5", 1.35)
    el(0, -5, 40, 9, "e4c194", 2)
    back()


def pitch(i):
    n = i - 825
    lean = S(n, 69, 100)
    away = S(n, 24, 44) * (1 - S(n, 66, 79))
    dive = S(n, 87, 136)
    shift = S(n, 39, 62)
    d.start()

    def actor(t):
        v.c = v.C.c = d.g
        tr(26 + 23 * lean, 32 - 65 * lean - 680 * dive, 0.84 + 0.16 * lean)
        host.host(
            n, 0.12 + 0.81 * lean, 0.92 * away + 0.57 * lean, -0.36 * away + 0.83 * lean
        )
        back()

    if i < 951:
        d.bartender(min(1, n / 122), actor)
    tr(0, 570 - 680 * dive, 1, 1.3)
    wood(i)
    back()
    if i >= 896:
        model(i)
    x = 165 - 116 * shift - 143 * dive
    y = 644 - 138 * dive
    glass(x, y, 0.91)
    if i < 941:
        v.c = v.C.c = d.g
        h = S(i, 886, 913)
        # Lead with the wrist, then place the index along the roll.
        xx = (x + 44) * (1 - h) + h * (195 - 319 * S(i, 917, 940))
        yy = (y - 40) * (1 - h) + h * (666 + 89 * S(i, 906, 924) - 257 * S(i, 917, 937))
        sx, sy = 138 - 39 * lean, 415 - 680 * dive

        host.point_at(xx, yy, (sx, sy), 1, round_sleeve=True)
    if n < 44:
        a = 1 - S(n, 32, 44)
        text("МИША", 106, 211, 15, "ffde95", 680, sp=3, op=a)
        text("ВУДУ", 106, 239, 27, "fff1d2", 760, op=a)
    box(0, 663, 540, 297, grad(663, 920, "00091620", "bc070d1d"))
    if 860 <= i < 904:
        title("ЕГО УЖЕ ТОШНИТ", "ОТ НОЧНЫХ КЛУБОВ.")
    if 904 <= i < 952:
        title("ПОЭТОМУ ОН", "ОТКРЫВАЕТ ЕЩЁ ОДИН.", 849)
    if 952 <= i < 979:
        title("ЗДЕСЬ, В МОСКВЕ.")
    if 979 <= i < 1012:
        title("МЕБЕЛЬ ИЗ ИТАЛИИ.")
    if 1012 <= i < 1044:
        title("ДИЗАЙНЕР — ЯПОНЕЦ.")
    return d.out()


if __name__ == "__main__":
    proof(pitch, [841, 875, 901, 917, 937, 963, 997, 1026], "pitch")
