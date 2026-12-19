from throttle import throttle, wheel
from design import *


def drive(i):
    if i < 54:
        im = cv2.imread(str(cache / f"v{i}.jpg"))
        u = 1 - E(i, 1, 10)
        if u > 0:
            im = cv2.GaussianBlur(im, (0, 0), 0.5 + 10 * u)
        bg(
            cv2.warpAffine(
                im,
                cv2.getRotationMatrix2D((545, 652), -1 + E(i, 0, 23), 1.04 + 0.136 * E(i, 0, 42)),
                (W, H),
            )
        )
        rect(0, 0, 540, 668, "27104277")
        glow(135 + i * 4, 294, 260, "ff9a4f", 0.36 * hit(i, 43, 9))
        h = hit(i, 14, 2) + hit(i, 23, 2)
        for j in range(17):
            x = 205 + 7.4 * j + 4 * sin(4 * j) + 23 * (1 - E(i, 0, 15))
            y = 258 + 0.009 * (x - 265) ** 2 - 20 * (1 - E(i, 0, 15))
            ln("85401a23", 1.3, (x, y - 13), (x - 4, y, x - 9, y + 6 + 9 * sin(j * 9)))
        for j in range(11):
            a = 185 + j * 19 + 18 * (1 - E(i, 0, 15))
            b = 288 + (j * 21 + i * 1.52) % 116
            ln("6dd3eeff", 1.3, (a, b - 15), (a - 2, b))
            el(a - 2, b, 1.9, 3.8, "92dcf4ff")
        for j in range(168):
            x = 540 * (j * 0.763 % 1) + 1.55 * sin(i * 0.16 + j)
            y = (j * 312.72 + i * (0.3 + sin(j) ** 6 * 3)) % 662
            r = (0.8 + 2.35 * sin(17 * j) ** 8) * (1 + 0.74 * u)
            ln("337cb4ce", r * 0.56, (x, y), (x + 2, y - 14 - j % 32))
            el(x, y, r, 1.39 * r, "65315370")
            el(x + 1, y + 1, r * 0.7, r * 0.5, "b4f4faff")
        path(
            gr(430, 0, 540, 0, "062b4059", "9a233247", "050717"),
            (394, 0),
            (510, 325),
            (501, 640),
            (432, 719),
            (553, 780),
            (561, 0),
        )
        ln("233046", 88, (-48, 604), (123, 708, 130, 1002))
        ln("7c8994", 4, (-40, 560), (127, 639, 172, 954))
        glow(0, 699, 215, "5db2fe", 0.25)
    elif i < 174:
        bg(cv2.convertScaleAbs(cv2.imread(str(cache / f"fbag{i}.jpg")), alpha=0.91))
        u = ramp(i, 54, 104)
        tr(153 - 222 * u, 296 + 110 * u, 1, -9)
        rect(-250, -174, 285, 482, gr(-182, 0, 40, 0, "080c15", "101221", "39404c", "131420"), 74)
        rect(-265, 364, 412, 569, gr(-180, 0, 150, 0, "050918", "0a0f1b", "232632"), 91)
        pop()
        for j in range(2):
            x = (i - 55) * 10 - 409 - j * 142
            glow(x, 470, 94, "ffb668", 0.22, 413)
        if i >= 78:
            tr(299, 290 - 37 * u, 0.82 + 0.18 * ramp(i, 78, 97), -4 + 4 * u)
            fade(E(i, 78, 85) * (1 - E(i, 137, 144)))
            txt(num(300000) + " $", 0, 0, 56, gold, 395)
            ln(gold, 1, (159, 35), (-44, 35), (-97, 211 + 9 * sin(i * 0.042)))
            el(-97, 211 + 9 * sin(i * 0.042), 5, 5, gold)
            glow(0, 0, 241, gold, 0.17, 78)
            pop()
            pop()
    elif i < 202:
        throttle(i)
    elif i < 211:
        wheel(i)
    elif i < 240:
        im = cv2.imread(str(cache / f"take{i}.jpg"))
        z = 1.19 - 0.14 * E(i, 211, 235)
        bg(cv2.warpAffine(im, cv2.getRotationMatrix2D((552, 1015), 0, z), (W, H)))
    else:
        j = 110 + int((i - 240) * 1.5)
        im = get("noir/Noir-Moscow.mp4", j)
        # Night quay. Preserve the moon and the parallax of the original 3D lights.
        u = (j - 110) / 123
        # Track the illuminated tower as it moves in the rear-view crane shot.
        cx = np.interp(j, [110, 158, 198, 233], [398, 347, 477, 755])
        top = np.interp(j, [110, 158, 198, 233], [382, 334, 272, 216])
        levels = 1 + 0.09 * u
        rng = random.Random(246)
        for floor in range(19):
            y = int(top + 175 * levels + floor * 27 * levels)
            for column in range(-8, 9):
                if rng.random() > 0.35:
                    continue
                x = int(cx + column * 12 * levels)
                if x >= W - 7 or y >= 1100 or y < 0 or abs(column) > min(8, 4 + floor):
                    continue
                region = im[y : y + 14, x : x + 6]
                if not region.size:
                    continue
                # Dim individual warm panes only, leaving the spire and cool reflections intact.
                keep = (region[:, :, 2].astype(float) - region[:, :, 0] > 14) & (
                    region[:, :, 2] > 129
                )
                region[keep] = (region[keep] * [0.75, 0.65, 0.52]).astype("uint8")
        bg(im)
        # City traffic. Pools of warm headlights stretch in the wet opposite lane.
        for n in range(4):
            q = ((i - 240) / 92 + 0.31 * n) % 1
            q = q * q
            x = 111 - 172 * q + 50 * u
            y = 555 + 108 * q - 25 * u
            w = 5 + 39 * q
            if x + w < 0:
                continue
            tr(x, y, w / 30)
            glow(0, 21, 83, "ffa160", 0.23, 18)
            path(
                "171c29",
                (-32, 2),
                (-31, -12),
                (-22, -17),
                (-15, -25),
                (15, -25),
                (23, -17),
                (30, -10),
                (31, 2),
            )
            path(
                gr(-15, -24, 13, -16, "a38792", "344459", "172132"),
                (-20, -16),
                (-14, -24),
                (13, -24),
                (21, -16),
            )
            ln("8495a7", 1, (-22, -15), (16, -14), (26, -13))
            rect(-12, -7, 22, 6, "080f1c", 2)
            for sign in (-1, 1):
                rect(sign * 25 - 3, -1, 7, 5, "0b0c1a", 1)
                el(sign * 22, -8, 6, 1.8, "fff5df")
                glow(sign * 22, -8, 26, "ffb067", 0.88, 16)
                glow(sign * 22, 29, 5, "ffb269", 0.47, 44)
            pop()
        # The city caption stays below the live header and dissolves in place.
        fade(E(i, 251, 260) * (1 - E(i, 289, 301)))
        txt("МОСКВА", 243, 139, 46, "8c1f1a30", 327, b=4)
        txt("МОСКВА", 243, 137, 46, white, 327)
        pop()
