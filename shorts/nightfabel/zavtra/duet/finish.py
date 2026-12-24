"""Shared optical pass and animated lettering. Frame numbers are at 30 fps."""

from lens import *
from PIL import ImageFilter
import ledger

gold = "#ffd08a"
snow = "#f4f4ed"
blue = "#89e9f4"
rng = np.random.default_rng(5515)
drops = rng.uniform(size=(560, 4))


@lru_cache(60)
def letters(t, size, c, w, face, tracking):
    im = Image.new("RGBA", (860, size * 2 + 30))
    d = ImageDraw.Draw(im)
    tw = d.textlength(t, font=font(size, face, w)) + tracking * (len(t) - 1)
    if tw > 684:
        raise ValueError((t, tw))
    type_at(d, (430, size + 12), t, size, c, w, face, tracking)
    sh = Image.new("RGBA", im.size, (1, 5, 16, 0))
    sh.putalpha(
        im.getchannel("A")
        .filter(ImageFilter.MaxFilter(13))
        .filter(ImageFilter.GaussianBlur(8))
    )
    sh.alpha_composite(im)
    x0, y0, x1, y1 = sh.getbbox()
    a = np.array(sh.crop((x0, y0, x1, y1)))
    return a[:, :, :3][:, :, ::-1].copy(), a[:, :, 3].astype("f") / 255.0


def txt(im, t, y, size, c=snow, alpha=1, w=720, face="Unbounded", tracking=0, x=360):
    if alpha < 0.01:
        return
    rgb, mask = letters(t, size, c, w, face, tracking)
    h, l = mask.shape
    i, j = int(x - l / 2), int(y - h / 2)
    yy, xx = max(0, j), max(0, i)
    cut = np.s_[yy : min(j + h, H), xx : min(i + l, W)]
    sl = np.s_[yy - j : min(h, H - j), xx - i : min(l, W - i)]
    if im[cut].size == 0:
        return
    weight = mask[sl] * np.float32(alpha)
    im[cut] = cv2.blendLinear(im[cut], rgb[sl], 1.0 - weight, weight)


def crop(im, s, x, y, dx=0, dy=0):
    return cv2.warpAffine(
        im,
        A([[s, 0, (1 - s) * x + dx], [0, s, (1 - s) * y + dy]]),
        (W, H),
        borderMode=cv2.BORDER_REPLICATE,
    )


def rain(im, f, j, behind):
    # contact sends beads radially away from the hand
    fo = np.zeros_like(im)
    v = f % 1296
    u = 0 if behind else S(v, 4, 11) * 0.19
    for i, (a, b, c, d) in enumerate(drops):
        y = (b * 1360 + v * c**6 * 4.6) % 1360 - 40
        x = a * 761 - 20 + 11 * sin(0.015 * y + a)
        if i < 108:
            y = (b * 1420 + v * (36 + 24 * c)) % 1420 - 80
            cv2.line(
                fo,
                (int(x), int(y)),
                (int(x + 6), int(y - 80 * c)),
                (61, 56, 40),
                1,
                cv2.LINE_AA,
            )
            continue
        amp = u * np.exp(-((x - 136) ** 2 + (y - 562) ** 2) / 125000)
        x = int(x + (x - 136) * amp)
        y = int(y + (y - 562) * amp)
        r = 1 + int(4 * d**3)
        if c > 0.88:
            cv2.line(
                fo, (x, y), (x + 2, y - int(c**17 * 172)), (47, 32, 23), 2, cv2.LINE_AA
            )
        cv2.ellipse(
            fo,
            (x, y),
            (r, int(1.33 * r)),
            5,
            45,
            214,
            (91, 72, 62),
            max(1, r // 2),
            cv2.LINE_AA,
        )
        cv2.circle(fo, (x + 1, y - r), r // 2, (52, 46, 43), -1)
    fo = cv2.GaussianBlur(fo, (5, 5), 1.25)
    if behind:
        mask = np.minimum(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype("f") / 70, 1)
        fo = cv2.multiply(fo, cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR), dtype=cv2.CV_8U)
    return cv2.addWeighted(im, 1, fo, 0.63 if behind else 1.03, 0)


@lru_cache(2)
def interior(j):
    # window gasket, steering rim, a reflection tracking along the wet glass
    x, y = np.meshgrid(np.linspace(0, 720, 360), np.linspace(0, 1280, 640))
    sep = y - 71 - 0.00063 * (x - 266) ** 2 - j * 27
    low = 1111 + 0.06 * x - y
    rim = np.abs(np.hypot(x - 977, y - 1262) - 499)
    mask = np.clip((np.minimum(sep, low) - 3) / 14, 0, 1) * np.clip(
        (rim - 16) / 30, 0, 1
    )
    rgb = np.zeros((640, 360, 3), np.uint8)
    rgb[:] = [16, 9, 5]
    glow = (
        np.exp(-(((sep - 5) / 6) ** 2))
        + np.exp(-(((low + 5) / 8) ** 2))
        + np.exp(-(((rim - 22) / 7) ** 2)) * 0.61
    )
    rgb += np.uint8(glow[:, :, None] * A([89, 64, 53]))
    reflection = (
        np.exp(-(((x * 0.28 + y - 490 - j * 128) / 36) ** 2)) * 0.29
        + np.exp(-(((x * 0.52 + y - 681) / 57) ** 2)) * 0.12
    )
    return (
        cv2.resize(rgb, (W, H)),
        cv2.resize(mask.astype("f"), (W, H)),
        cv2.resize(np.uint8(reflection[:, :, None] * A([132, 84, 53])), (W, H)),
    )


def wetglass(im, f, j):
    rgb, am, refl = interior(j)
    im = rain(cv2.add(im, refl), f, j, False)
    im = cv2.blendLinear(rgb, im, 1 - am, am)
    shake = np.exp(-0.3 * (f - 5)) if f >= 5 else 0
    return crop(
        im,
        1.02 + 0.027 * shake,
        350,
        536,
        7 * sin(f * 2.7) * shake,
        -11 * cos(f * 1.6) * shake,
    )


def headrest(im, f, j):
    q = S(f, 58, 83)
    x = int(2300 * q - 310)
    offset = np.arange(1280)
    l = np.abs(np.arange(720)[None] - x + offset[:, None] * 0.16)
    a = cv2.GaussianBlur(np.clip((l - 430) / 99, 0, 1).astype("f"), (9, 9), 3.0)
    rgb = np.uint8(
        np.exp(-(((l - 397) / 65) ** 2))[:, :, None] * A([24, 20, 19]) + A([15, 8, 6])
    )
    return cv2.blendLinear(im, rgb, a, 1 - a)


def window(im, f, j):
    u = (f - 450) / 61
    lay = np.zeros_like(im)
    m = np.zeros((H, W), np.uint8)

    def box(a, b, c, d, rgb):
        cv2.rectangle(lay, (a, b), (c, d), rgb, -1)
        cv2.rectangle(m, (a, b), (c, d), 255, -1)

    for x in [
        int(437 + 676 * u) if j == 0 else int(117 - 191 * u),
        int(762 - 128 * u) if j else int(160 - 536 * u),
    ]:
        box(x - 12, 0, x + 12, H, (36, 21, 15))
        box(x + 6, 0, x + 10, H, (122, 94, 83))
    y = 1083 - int(35 * u) - int(109 * S(f, 488, 511)) * j
    box(0, y, W, H, (28, 19, 13))
    box(0, y, W, y + 6, (112, 107, 94))
    for k in range(5):
        box(0, int(53 + 13 * u) + k * 18, W, int(58 + 13 * u) + k * 18, (34, 24, 17))
    x = round(246 - 430 * u) if not j else round(698 - 196 * u)
    box(x - 4, y - 245, x + 6, y, (46, 70, 105))
    pts = np.int32(
        [[x - 61, y - 374], [x + 61, y - 374], [x + 95, y - 245], [x - 95, y - 245]]
    )
    cv2.fillConvexPoly(lay, pts, (42, 33, 34))
    cv2.fillConvexPoly(m, pts, 255)
    box(x - 96, y - 251, x + 96, y - 244, (85, 192, 253))
    am = cv2.GaussianBlur(m, (0, 0), 3).astype("f") / 255
    im = cv2.add(
        cv2.multiply(
            im,
            cv2.cvtColor(np.uint8(255 - am * 255), cv2.COLOR_GRAY2BGR),
            scale=1 / 255,
        ),
        cv2.GaussianBlur(lay, (0, 0), 3),
    )
    return im


def passing(im, f, j):
    if (499 <= f <= 522 and j) or (500 <= f <= 521 and not j):
        u = S(f, 499, 522)
        k = np.arange(H)[:, None] if j else np.arange(W)[None, :]
        d = np.abs(k / (H if j else W) - (u * 3.1 - 1.05))
        fade = cv2.resize(np.float32(np.clip((d - 0.51) / 0.22, 0, 1)), (W, H))
        return cv2.blendLinear(im, np.full_like(im, [24, 16, 11]), fade, 1 - fade)
    return im


def glow(im, x, y, s, rgb, amp=1):
    a, b = np.meshgrid(np.arange(180) * 4, np.arange(320) * 4)
    fx = np.exp(-((a - x) ** 2 + (b - y) ** 2) / s**2) * amp
    return cv2.add(im, cv2.resize(np.uint8(fx[:, :, None] * A(rgb)), (W, H)))


def grade(im, f, j):
    if f < 70:
        im = wetglass(im, f, j)
    if 58 <= f < 84:
        im = headrest(im, f, j)
    if 70 <= f <= 158 and not j:
        a = S(f, 81, 91) * (1 - S(f, 137, 149))
        txt(im, "300 000 $", 226 + (1 - a) * 33, 78, gold, a)
    elif 159 <= f < 259:
        if j == 0:
            im = crop(
                im, 1 + 0.46 * (1 - S(f, 160, 197)) + 0.165 * S(f, 222, 254), 340, 961
            )
        # Dark wet overcoat. Suppress the skin flash on a single running hand.
        if f < 223:
            a, b, c = cv2.split(im)
            l = cv2.subtract(c, b)
            focus = cv2.resize(
                np.float32(np.exp(-(((np.arange(320) * 4 - 642) / 125) ** 2)))[:, None],
                (W, H),
            )
            m = focus * np.clip((l.astype("f") - 29.0) / 35.0, 0, 1) * 0.52
            im = cv2.blendLinear(im, np.full_like(im, [51, 36, 32]), 1 - m, m)
    if 249 <= f < 267:
        q = S(f, 248, 268)
        im = glow(im, 580, 1150 - 286 * q, 448, [14, 52, 172], sin(q * pi))
        if 0.16 < q < 0.84:
            im = cv2.blur(im, (int(35 * sin(q * pi)), 3))
    if 259 <= f < 325:
        a = S(f, 260, 271) * (1 - S(f, 313, 325))
        txt(im, "МОСКВА", 876 + (1 - a) * 41, 92, snow, a)
        txt(im, "2012", 982 + (1 - a) * 41, 64, gold, a, 680, "Montserrat", 12)
    if 450 <= f < 511:
        im = window(im, f, j)
    if 499 <= f <= 522:
        im = passing(im, f, j)
    if 848 <= f < 864:
        im = glow(im, 60, 262, 583, [41, 118, 199], sin((f - 848) * pi / 16))
    if 856 <= f < 953:
        a = S(f, 857, 870) * (1 - S(f, 938, 952))
        txt(
            im,
            "[ МИША ВУДУ ]" if j else "МИША ВУДУ",
            941 + 32 * (1 - a),
            55 if j else 70,
            snow if j else gold,
            a,
        )
        if not j:
            txt(im, "V O O D O O", 1024, 30, snow, a, 600, "Montserrat", 4)
        im = glow(im, 667 + 48 * sin(f * 0.07), 1160, 182, [72, 55, 26], 0.61)
    if 1013 <= f < 1087:
        a = (
            S(f, 1013, 1019) * (1 - S(f, 1044, 1051))
            if f < 1051
            else S(f, 1050, 1057) * (1 - S(f, 1081, 1087))
        )
        title = ["MADE IN ITALY", "ДИЗАЙНЕР  /  ЯПОНИЯ"][int(f >= 1051)]
        txt(im, title, 1007, 39 if f < 1051 else 34, snow, a, 640, "Unbounded", 2)
    if not j and 1250 <= f < 1296:
        a = S(f, 1250, 1260) * (1 - S(f, 1290, 1296))
        # call cue below the printed sheet
        v = im.copy()
        cv2.rectangle(v, (0, 1032), (720, 1280), (25, 16, 13), -1)
        im = cv2.addWeighted(im, 1 - a * 0.97, v, a * 0.97, 0)
        txt(im, "ВАДИМ", 1127, 59, blue, a)
        for i in range(-22, 23):
            x = 360 + i * 10
            h = int((4 + 24 * cos(0.42 * i + f * 0.23) ** 4) * a)
            cv2.line(im, (x, 1202 - h), (x, 1202 + h), (200, 187, 115), 3)
    if 1296 <= f < 1413:
        im = rain(im, f, j, True)
        a = S(f, 1333, 1343) * (1 - S(f, 1408, 1413))
        if j:
            txt(im, "ВСЕГО", 897, 68, snow, a, 700)
            txt(im, "300 000 $", 986, 68, gold, a * (1 - S(f, 1369, 1376)))
        else:
            txt(im, "«ВСЕГО»", 969, 78, blue, S(f, 1347, 1374) * (1 - S(f, 1408, 1413)))
    if not j and 1598 <= f < 1690:
        a = S(f, 1598, 1611)
        txt(im, "ХИМПОЛИГОН", 621, 61, "#ffb0a1", a)
        txt(im, "СТРОИТЬ НЕЛЬЗЯ", 700, 42, snow, S(f, 1648, 1658))
    return im
