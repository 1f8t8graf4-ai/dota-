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
        bg(cv2.convertScaleAbs(cv2.imread(str(cache / f"g{i}.jpg")), alpha=0.91))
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
            ln(gold, 1, (159, 35), (-44, 35), (-97, 128 + 9 * sin(i * 0.042)))
            el(-97, 128 + 9 * sin(i * 0.042), 5, 5, gold)
            glow(0, 0, 241, gold, 0.17, 78)
            pop()
            pop()
    elif i < 202:
        throttle(i)
    elif i < 211:
        wheel(i)
    elif i < 240:
        im = cv2.imread(str(cache / f"v{i}.jpg"))
        z = 1.19 - 0.14 * E(i, 211, 235)
        bg(cv2.warpAffine(im, cv2.getRotationMatrix2D((552, 1015), 0, z), (W, H)))
    else:
        j = 110 + int((i - 240) * 1.5)
        im = get("noir/Noir-Moscow.mp4", j)
        sky = im[129:292]
        mask = cv2.inRange(sky, (125, 130, 148), (255, 255, 255))
        sky[:] = cv2.inpaint(
            sky, cv2.dilate(mask, np.ones((13, 13), "uint8")), 6, cv2.INPAINT_TELEA
        )
        city = im[388:1135]
        low = cv2.GaussianBlur(city, (0, 0), 3.3)
        high = cv2.subtract(city, low)
        city[:] = cv2.addWeighted(city, 1, high, -0.47, 0)
        bg(im)
        u = ramp(i, 247, 270)
        tr(270, 109 - 119 * E(i, 305, 325), 0.84 + 0.16 * u, 0)
        fade(u)
        for k in range(4, -1, -1):
            txt("МОСКВА", 0, k, 63, white if k == 0 else "714956", 352)

        pop()
        pop()
        for j in range(3):
            x = 570 - (i - 244 - j * 29) * 69
            rect(x, 0, 29, 925, gr(x, 0, x + 29, 0, "00091825", "101221", "00091825"))
            glow(x, 294, 266, "ffb77a", 0.48)
        for h in range(3):
            t = ((i - 240) * 0.009 + 0.32 * h) % 1
            x = 76 - 117 * t
            y = 579 + 49 * t
            w = 8 + 25 * t
            rect(x - w, y - w * 0.62, w * 2, w * 0.81, "171e30", w * 0.21)
            rect(x - w * 0.78, y - w * 0.95, w * 1.56, w * 0.51, "29374b", w * 0.17)
            for sign in (-1, 1):
                el(x + sign * 0.71 * w, y, 0.18 * w, 0.071 * w, "fff2dd")
                glow(x + sign * 0.71 * w, y, 0.65 * w, gold, 0.57)
                el(x + sign * 0.71 * w, y + w, 0.07 * w, 0.61 * w, "53fbd8b2")
        if i > 312:
            a = E(i, 312, 325)
            rect(
                0,
                950 - 975 * a,
                540,
                1024,
                gr(0, 950 - 975 * a, 0, 1250 - 975 * a, "283b4b", "0e1a2a"),
            )
            for j in range(9):
                rect(15 + j * 64, 950 - 975 * a, 7, 1000, "0b101e")
            for j in range(12):
                rect(0, 950 - 975 * a + 77 * j, 540, 4, "5e6476")
