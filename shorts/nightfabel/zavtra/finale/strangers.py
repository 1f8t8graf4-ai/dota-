import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path[1:1] = [str(root / f) for f in ("facet", "pulse", "vault", "axis", "rush")]
from design import *
import people, lounge, clubdoor, design as D


def investor(i):
    t = (i - 1911) / 99
    lean = E(t, 0.08, 0.51)
    nod = hit(i, 1968, 6)
    wood = lounge.walnut()
    bg(lounge.backbar())
    rect(0, 0, 540, 960, gr(0, 0, 528, 300, "95183747", "77131234"))
    tr(270 + 95 * (1 - lean), 287 + 18 * nod, 1.42 + 0.41 * t, -4 + 4 * lean)
    yaw = 0.19 + 0.18 * sin(5 * t)
    blink = hit(i, 1945, 2)
    mouth = abs(sin(0.43 * i)) * E(t, 0.34, 0.53)
    # A stranger in round glasses and copper curls.
    path(
        gr(-130, 0, 180, 300, "7b6450", "453633", "382731", "181b2a"),
        (-194, 400),
        (-175, 148, -177, 116, -138, 105),
        (-40, 63),
        (48, 62),
        (157, 112),
        (185, 149, 190, 258, 198, 394),
    )
    path("1a1e2c", (-91, 398), (-51, 83), (52, 82), (98, 409))
    for sign in (-1, 1):
        tr(0, 0, sign, 0, 1)
        path(
            gr(15, 107, 144, 234, "9a7156", "604439", "251622"),
            (33, 68),
            (100, 87),
            (119, 123),
            (94, 127),
            (124, 139),
            (54, 339),
        )
        ln("ab8155", 1, (39, 82), (100, 88), (116, 121), (96, 127))
        ln("241a24", 2, (120, 313), (129, 156))
        pop()
    rect(-44, 48, 86, 67, gr(0, 61, 0, 117, "793e2c", "c98356"), 11)
    path(
        gr(-56, 76, 45, 115, "141b26", "363748", "121522"),
        (-49, 70),
        (-17, 88, 21, 91, 46, 74),
        (53, 112),
        (4, 127, -20, 124, -52, 103),
    )
    ln("545160", 1, (-51, 83), (-30, 99, 10, 101, 46, 83))
    tr(-8 * lean, 3 * sin(t * 9), 1.04, -3 + 7 * nod)
    people.portrait(yaw, -0.66 + lean * 0.8, blink, 0.54, mouth, False)
    path(
        gr(-41, -104, 8, -52, "a56544", "69321e", "26181c"),
        (-54, -33),
        (-76, -78, -53, -103, -14, -103),
        (13, -105, 39, -100, 55, -86),
        (69, -72, 62, -33, 58, -18),
        (47, -64),
        (21, -73, -12, -45, -52, -58),
    )
    for j in range(8):
        y = -62 - j * 4
        ln(
            "78cc8650",
            0.9,
            (-51 + j * 1.6, y),
            (-12, y + 7, 15, y - 22, 43 - j * 2, y + 2),
        )
    path(
        gr(-44, 28, 30, 77, "795342", "452829", "211922"),
        (-56, 16),
        (-40, 43, -23, 41, -16, 38),
        (11, 34, 32, 49, 51, 17),
        (46, 61),
        (19, 90, -19, 99, -38, 75),
        (-52, 56),
    )
    path("ad644e", (-32, 53), (-20, 46, -7, 44, 12, 52), (-3, 62, -19, 63, -32, 53))
    path(
        "3a1721",
        (-32, 51),
        (-5, 54, 10, 49),
        (3, 54 + 9 * mouth, -22, 58 + 6 * mouth, -32, 51),
    )
    for j in range(90):
        x = 31 * sin(j * 77) - 7
        y = 63 + 18 * (cos(j * 0.24) ** 2) - 0.33 * abs(x + 7)
        if y > 61:
            ln("64674840", 1, (x, y), (x - 0.6, y + 2))
    for j in [-1, 1]:
        x = -9 - 18 * yaw + j * 26
        el(x, 2, 21, 17, "30253d4a")
        el(x, 2, 21, 17, "251a23", 2.5)
        ln("baffcf93", 1.3, (x - 16, -9), (x, -21, x + 13, -12))
    ln("311b19", 2.3, (-22, 0), (-15, -4, -7, 0))
    pop()
    pop()
    # Marble counter, reflected strip lighting, then the duplicate certificate
    D.c.drawImageRect(wood, sk.Rect.MakeXYWH(0, 568, 540, 525))
    ln("ffcd88", 2, (0, 568), (540, 568))
    lounge.rocks(i, 474, 606, 0)
    u = E(t, 0.69, 0.97)
    tr(-155 + 395 * u, 676 - 63 * u, 1, -9 + 12 * u)
    rect(-122, -66, 244, 136, "070913", 6)
    rect(-121, -70, 242, 135, "1d2b37", 7)
    rect(-113, -62, 226, 119, "dba659", 5, 2)
    txt("VOODOO", 0, -21, 34, gold)
    txt("ДОЛЯ В КЛУБЕ", 0, 15, 14, white)
    txt("300 000 $", 0, 39, 20, gold)
    pop()
    glow(7, 262, 310, ice, 0.24)
    glow(520, 329, 218, "fa7648", 0.27)
    return out()


def queueing(i):
    t = (i - 2278) / 119
    u = E(t)
    clubdoor.outside(774 + int(14 * u))
    # Three rows receding toward the doors. Foreground shoulders move faster.
    for j in range(17):
        s = 0.39 + 0.041 * j
        x = 278 + (-1) ** j * (33 + 9 * j) + 34 * sin(j * 13.4) + u * (j - 4) * 5.5
        y = 453 + 14 * j + 13 * sin(3.21 * j + 0.053 * i) - u * 6 * j
        sil(x, y, s, j % 4 == 0, (-1) ** j)
    for j in [-1, 1]:
        x = 272 + j * (187 + 134 * u)
        sil(x, 648 - 86 * u + 7 * sin(0.06 * i), 1.52 + 0.57 * u, True, -j)
    if i >= 2335:
        v = E(i, 2335, 2355)
        tr(262, 900 - 366 * v, 0.77 + 0.15 * v, -8 + 3 * u)
        rect(-182, -100, 364, 203, "100e18", 11)
        rect(-181, -104, 362, 202, "152533", 10)
        rect(-171, -94, 342, 182, "dfb56a", 7, 1.5)
        txt("VOODOO", 0, -48, 42, gold)
        txt("ДОЛЯ В КЛУБЕ", 0, -4, 18, white)
        txt("300 000 $", 0, 38, 34, gold)
        txt("№ 35", 126, 66, 13, gold)
        pop()
    for j in range(83):
        x, y = (j * 227 + i * 1.9) % 590, (j * 79 + i * 26) % 1030
        ln("5399c3d7", 0.81, (x, y), (x + 3, y + 22))
    return out()


def driver(i):
    t = (i - 2873) / 61
    u = E(t, 0.08, 0.52)
    bg()
    rect(0, 0, 540, 960, gr(0, 96, 531, 178, "171720", "3b2932", "2a2a3e", "0d1b32"))
    for j in range(56):
        x, y = (j * 137 - 53 * t) % 660 - 64, 183 + j * 331 % 342
        r = (j % 7) * 3 + 3
        glow(x, y, r * 3.1, "ffad65" if j % 3 else "6be9ff", 0.52)
    rect(73, 154, 448, 556, gr(73, 0, 490, 0, "120f1b", "47344a", "14111c"), 91)
    rect(80, 161, 429, 536, "674b4e", 86, 2)
    tr(312 - 62 * u, 381 + 9 * sin(t * 5), 2.21 + 0.42 * t)
    people.costume(
        "max",
        i,
        3 - 8 * u,
        -0.51 + 1.04 * u,
        0,
        hit(i, 2890, 2.1),
        -0.1 - 0.8 * u,
        abs(sin(0.43 * i)) * E(t, 0.11, 0.44),
        0.1,
    )
    pop()
    ln("100e16", 40, (-43, 884), (87, 541, 482, 543, 606, 887))
    ln("8d6e65", 3, (-44, 862), (87, 522, 481, 524, 614, 863))
    path(
        gr(0, 672, 0, 892, "364355", "0a101f"),
        (0, 702),
        (230, 663, 407, 712, 540, 761),
        (540, 961),
        (0, 961),
    )
    rect(0, 0, 540, 960, gr(0, 0, 531, 900, "53153154", "16013a4a", "54142434"))
    for j in range(119):
        x, y = j * 173 % 540, (j * 273 + i * (0.8 + 1.1 * (j % 3))) % 960
        el(x, y, 0.5 + j % 3, 1 + j % 4, "65b1c9da")
        if j % 5 == 1:
            ln("2da2d5ee", 1, (x, y), (x + 6, y - 38))
    glow(0, 427, 287, ice, 0.39)
    glow(526, 265, 321, "ef6146", 0.28 + 0.07 * sin(8 * t))
    return out()


def frame(i):
    if i < 2010:
        return investor(i)
    if i < 2397:
        return queueing(i)
    return driver(i)


if __name__ == "__main__":
    args = list(map(int, sys.argv[1:]))
    for i in (range(*args) if len(args) == 2 else args):
        im = frame(i)
        assert cv2.imwrite(str(cache / f"F{i}.jpg"), im, [1, 97]), i
        if not i % 100:
            print(i, flush=True)
