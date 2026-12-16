"""Moscow river. Draw in 540x960, rasterise at delivery size."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "inside"))
from stage import *
from functools import lru_cache
from vadim import R, tr
from deal import rr, label

blank = np.zeros((H, W, 3), np.uint8)


def oval(*p):
    v.E(*p)


def halo(*p):
    v.glow(*p)


def trees(r, x, y, h, c):
    L(c, 1 + 0.046 * h, (x, y), (x, y - h * 0.74))
    for j in range(13):
        u = r.uniform(-0.42, 0.42)
        oval(
            c,
            x + h * u,
            y - h * (r.uniform(0.52, 0.92) - u * u),
            h * r.uniform(0.09, 0.24),
            h * r.uniform(0.115, 0.24),
        )


def stone(r, x, y, w, n, level, c="b08564", step=8):
    # Vertical ribs and illuminated cornices of the riverside high-rise
    z = y - n * step
    d = w * 0.16
    R(G(z, y, c, "685456", "493e4a"), x - w / 2, z, x + w / 2, y)
    P(
        "443848",
        (x - w / 2, z),
        (x - w / 2 - d, z + 3),
        (x - w / 2 - d, y),
        (x - w / 2, y),
    )
    for k in range(level):
        u = x - w / 2 + (k + 0.5) * w / level
        if k % 3 == 0:
            R(G(z, y, "fee3a2", "b88c69", "68585a"), u - 3.1, z, u - 1.6, y)
        for j in range(n):
            cy = z + j * step + 2
            R(
                r.choice(["362f3e", "3d3544", "584144", "ffd986", "ffbd64", "534655"]),
                u - 1.15,
                cy,
                u + 1.12,
                cy + step * 0.53,
            )
    for j in range(n):
        for i in range(int(d / 3)):
            R(
                r.choice(["252736", "5b4550", "dd975b"]),
                x - w / 2 - 3 * i - 2.2,
                z + step * j + 4,
                x - w / 2 - 3 * i - 1,
                z + step * j + 7,
            )
    for a in [0, 3, n * step - 1]:
        R("452e37", x - w / 2 - 2, z + a - 1, x + w / 2 + 2, z + a + 1.4)
        R("ffda8b", x - w / 2 - 2, z + a - 1, x + w / 2 + 2, z + a)
    for i in [-1, 1]:
        u = x + i * (w / 2 - 2)
        R("efb973", u - 1, z - 6, u + 1, z + 5)


def spire(x, y, h):
    P(
        "dd9864",
        (x - 7, y),
        (x - 2, y - h * 0.42),
        (x, y - h),
        (x + 2, y - h * 0.42),
        (x + 7, y),
    )
    L("ffe8ac", 1, (x + 6, y), (x, y - h))
    P(
        "ffe697",
        *[
            (
                x + cos(i * pi / 5 - pi / 2) * (5 if i % 2 == 0 else 2),
                y - h + sin(i * pi / 5 - pi / 2) * (5 if i % 2 == 0 else 2),
            )
            for i in range(10)
        ]
    )
    halo(x, y - h, 20, "ffc462", 133)


@lru_cache(None)
def city(other):
    r = random.Random(222 + other)
    v.start(blank)
    R(G(0, 504, "0a1736", "243962", "6b6990", "e39177", "ffc078"), 0, 0, 540, 960)
    for i in range(200):
        x = r.uniform(-90, 540)
        y = r.uniform(95, 447)
        oval(
            r.choice(["174d3c5a", "15727596", "18c69a9e"]),
            x,
            y,
            r.uniform(18, 119),
            r.uniform(0.3, 5),
        )
    halo(131, 425, 256, "ff9c6d", 133)
    for k in range(3):
        for i in range(80):
            x = r.randint(-20, 550)
            y = r.randint(413, 458) + k * 18
            w = r.randint(8, 38)
            c = ["ab7b79", "735d71", "514960"][k]
            R(c, x, y, x + w, 535)
            R(c, x + 3, y - 3, x + w - 5, y)
            if i % 5 == 1:
                L(c, 0.94, (x + 4, y), (x + 4, y - 15))
            for j in range(15):
                u = x + r.uniform(1, w - 2)
                a = y + r.randint(2, 34)
                R("75ffba76", u, a, u + 1.6, a + 1)
    if not other:
        tr(327, 508, 0.963)
        for i in [-1, 1]:
            stone(r, i * 86, 0, 62, 11, 11)
            stone(r, i * 49, 0, 26, 17, 5)
            stone(r, i * 45, -128, 18, 3, 3)
            spire(i * 45, -152, 22)
        stone(r, 0, 0, 83, 20, 15)
        stone(r, 0, -142, 63, 7, 10, "dda773")
        stone(r, 0, -196, 43, 4, 7, "eeb276")
        stone(r, 0, -228, 29, 3, 5, "ffd996")
        stone(r, 0, -252, 16, 2, 3, "ffdc8a")
        spire(0, -267, 84)
        for i in [-1, 1]:
            stone(r, i * 35, -159, 11, 5, 2)
        pop()
    else:
        # View upstream with brick walls and towers.
        for u, z in [(28, 67), (171, 120), (376, 84), (511, 51)]:
            tr(u, 482, z / 100)
            R("934544", -22, -84, 22, 0)
            R("603741", -27, -85, -19, 0)
            for i in range(3):
                rr(-15 + i * 11, -73, 6, 21, 3, "ffbd66")
            for j in range(3):
                R("dda276", -25, -86 - j * 7, 25, -83 - j * 7)
            R("96564c", -18, -131, 18, -99)
            oval("312b39", 0, -114, 12, 12)
            oval("f7c381", 0, -114, 11, 11, 1)
            L("ffe29d", 1, (0, -122), (0, -114), (7, -111))
            P("285051", (-22, -131), (0, -204), (22, -131))
            L("e7ac68", 2, (-20, -131), (0, -205), (20, -131))
            spire(0, -199, 14)
            pop()
        R("884144", 0, 465, 540, 516)
        for j in range(67):
            R("994e44", j * 8, 458, j * 8 + 5, 466)
    for j in range(17):
        x = j * 39 - 19
        y = r.randint(455, 489)
        w = r.randint(33, 52)
        R(r.choice(["685763", "675467", "967062", "805963"]), x, y, x + w, 521)
        P("403647", (x - 3, y), (x + 4, y - 8), (x + w - 6, y - 8), (x + w + 2, y))
        R("ffba79", x, y, x + w, y + 1.4)
        for k in range(5):
            for i in range(4):
                R(
                    r.choice(["29283c", "ffcb7c", "9b7569"]),
                    x + k * 7 + 3,
                    y + 4 + i * 9,
                    x + k * 7 + 6,
                    y + 9 + i * 9,
                )
    for i in range(92):
        trees(r, r.randint(-10, 550), 523, r.randint(6, 23), "293240")
    R("493e47", 0, 522, 540, 541)
    for x in range(0, 540, 17):
        L("2b2737", 0.96, (x, 524), (x, 513))
        oval("fff2ab", x, 513, 1.52, 1.06)
        halo(x, 513, 10, "ffad51", 149)
        R("efba7f", x, 525, x + 8, 526)
    # Stone arch bridge
    for x in range(-48, 670, 156):
        P(
            "392f40",
            (x, 548),
            (x + 16, 499, x + 125, 499, x + 145, 548),
            (x + 158, 548),
            (x + 158, 497),
            (x, 497),
        )
        L("fda558", 2, (x + 2, 548), (x + 18, 499, x + 125, 500, x + 144, 548))
        R("443846", x - 11, 531, x + 7, 548)
        for j in range(6):
            u = x + 26 * j
            L("403247", 1, (u, 498), (u, 481))
            oval("fff5cc", u, 481, 1.4, 1.4)
            halo(u, 481, 15, "ffa444", 203)
    for y in [492, 498, 501]:
        R("f9b565", 0, y, 540, y + 1)
    return v.C.output()


@lru_cache(None)
def road():
    r = random.Random(541)
    v.start(blank)
    P(
        G(532, 930, "515064", "232838", "192434"),
        (147, 532),
        (-30, 571),
        (-31, 965),
        (551, 965),
        (542, 898),
    )
    for j in range(87):
        u = r.random() ** 2
        y = 532 + u * 428
        x = 147 - u * 214
        L("ccb594", u * 2, (x, y), (x - u * 17, y + u * 31))
    for j in range(27):
        z = j / 27
        u = 0.069 * exp(z * 2.7)
        x = 147 - 261 * u
        y = 532 + 427 * u
        trees(r, x - 20 * u, y, 210 * u, "151f31")
        trees(r, x + 23 * u, y, 163 * u, "1b323b")
    for x in [-218, -6, 247, 458]:
        L("bba28a", 1, (147, 532), (x, 960))
    for i in range(17):
        u = 0.077 * 1.168**i
        x = 147 + 114 * u
        y = 532 + 428 * u
        L("9d9a95", 3 * u, (x, y), (x + 12 * u, y + 39 * u))
    P("282437", (147, 532), (540, 866), (540, 944), (147, 535))
    L("f3bc81", 3, (147, 532), (540, 926))
    for j in range(35):
        u = 0.05 * 1.09**j
        x = 147 + 393 * u
        y = 532 + 374 * u
        L("171b2c", 5 * u, (x, y), (x, y - 52 * u))
    L("332638", 4, (147, 532), (540, 854))
    return v.C.output()


def car(x, y, z, color, back):
    tr(x, y, z)
    oval("ab0a111f", 0, 0, 65, 11)
    P(
        G(-68, 0, color, "13182a"),
        (-52, -6),
        (-55, -27),
        (-49, -39),
        (-35, -60, -29, -65),
        (-22, -70, 25, -70, 32, -66),
        (47, -43),
        (54, -35),
        (54, -11),
        (47, -4),
    )
    rr(-48, -14, 16, 16, 4, "0a101b")
    rr(34, -14, 16, 16, 4, "0a101b")
    P(G(-66, -36, "49506c", "182030"), (-41, -41), (-27, -62), (27, -62), (42, -41))
    L("9594a4", 1.8, (-46, -40), (-29, -64), (24, -65), (41, -44))
    L("655967", 2, (-51, -33), (1, -30, 51, -34))
    rr(-14, -22, 27, 9, 1, "c9b5a6")
    for h in [-1, 1]:
        rr(h * 51 - 7, -44, 14, 7, 3, color)
        c = "ff3429" if back else "ebf6ff"
        L(c, 6, (h * 48, -30), (h * 23, -28))
        halo(h * 35, -29, 36, c, 140)
        for k in range(10):
            u = h * 35 + sin(k * 74) * 4
            R("36ed6234" if back else "32ffe5b6", u - 9, k * 3, u + 10, k * 3 + 1.6)
    pop()


def frame(f, other=False):
    t = (f - 250) / 30
    r = random.Random(842)
    v.start(city(other))
    for j in range(18):
        x = (41 * j + 17 * t) % 556
        rr(x, 492, 9, 4, 1, "221f34")
        R("ff6646", x, 493, x + 2, 495)
        R("fff9cd", x + 8, 493, x + 10, 495)
    R(G(541, 935, "806679", "414566", "1c3450", "172237"), 0, 541, 540, 960)
    for x in range(-48, 670, 156):
        P("342a37", (x - 13, 533), (x + 8, 533), (x + 11, 553), (x - 17, 553))
        for j in range(19):
            u = x + 8 * j
            for k in range(5):
                R("4deeae66", u + sin(t + k + j) * 3, 551 + k * 2, u + 6, 552 + k * 2)
    for i in range(1420):
        u = r.random() ** 2
        y = 542 + 430 * u
        x = r.uniform(0, 540) + 2 * sin(t * 3 + i)
        if i % 4 == 0:
            x = round(x / 26) * 26 + r.gauss(0, 2 + u * 7)
        R(
            (
                r.choice(["76ffc37b", "64ef8864", "8ceab681"])
                if i % 4 == 0
                else r.choice(["35edb59a", "633b344c", "4a43566d"])
            ),
            x,
            y,
            x + r.random() * (3 + 18 * u),
            y + 0.65 + u * 1.75,
        )
    for j in range(2):
        x = 356 + j * 142 + t * (15 - j * 26)
        y = 617 - j * 45
        tr(x, y, 1 - 0.42 * j)
        for i in range(6):
            L("92f5bc91", 0.8, (-65 - i * 13, 1 + i * 3), (31 - i * 25, 1 + i * 3))
        P("122238", (-62, -11), (61, -11), (49, 1), (-53, 1))
        R("c5b39a", -53, -27, 44, -10)
        R("162438", -50, -24, 42, -14)
        for k in range(11):
            R("ffc272", k * 8 - 48, -23, k * 8 - 42, -15)
        R("e8caa3", -33, -35, 31, -28)
        L("e1c4a4", 1, (-22, -35), (-22, -46))
        halo(-22, -46, 7, "fb4731", 198)
        pop()
    a = v.C.output()
    b = road()
    mask = b.max(2) > 0
    a[mask] = b[mask]
    v.start(a)
    for u, dx, j in sorted(
        [
            (
                0.055
                * exp((i * 0.48 + (0.39 if j < 2 else -0.44) * t + j * 0.24) % 3.08),
                dx,
                j,
            )
            for j, dx in enumerate([-83, 37, 156, 282])
            for i in range(6)
        ]
    ):
        car(
            147 + dx * u,
            532 + 428 * u,
            u * 0.87,
            ["37425c", "9a8474", "454454", "8b5747"][j],
            j >= 2,
        )
    for j in range(14):
        u = 0.075 * 1.21**j
        trees(r, 147 - 308 * u, 532 + 428 * u, 151 * u, "1b373c")
        trees(r, 147 - 317 * u, 532 + 423 * u, 111 * u, "294241")
    for j in range(10):
        u = 0.051 * 1.361**j
        x = 147 + 393 * u
        y = 532 + 383 * u
        tr(x, y, u)
        L("1b1a2a", 7, (0, 0), (0, -211), (-2, -229, -16, -239, -50, -238))
        L("b08063", 1, (-4, 0), (-4, -215))
        for xx in [-48, 26]:
            L("151726", 6, (0, -209), (2, -237, xx, -238))
            oval("fff8cf", xx, -237, 11, 4)
            halo(xx, -237, 66, "ffae57", 207)
        pop()
    a = v.C.output()
    u = (f - 250) / 84
    return cv2.warpAffine(
        a,
        cv2.getRotationMatrix2D((278, 422), 0.36 - 0.4 * u, 1.01 + 0.105 * u),
        (720, 1280),
        borderMode=cv2.BORDER_REPLICATE,
    )


if __name__ == "__main__":
    render(250, 332, frame, 0.49)
