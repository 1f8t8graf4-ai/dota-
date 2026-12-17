"""Light, focus shifts, particle passes, natural wipes and the investment-to-bar cut."""

from sets import *
import ledger

rng = np.random.default_rng(413)
drops = rng.random((550, 5))

xx, yy = np.meshgrid(np.arange(W // 4) * 4, np.arange(H // 4) * 4)


def bright(im, x, y, sx, sy, rgb, amp=1.0):
    if amp < 0.001:
        return im
    glow = np.exp(-(((xx - x) / sx) ** 2) - ((yy - y) / sy) ** 2) * amp
    return cv2.add(
        im, cv2.resize(np.uint8(np.clip(glow[:, :, None] * A(rgb), 0, 255)), (W, H))
    )


def droplets(im, f, hit=False):
    a = np.zeros((H, W), np.uint8)
    shock = np.exp(-max(f - 13, 0) / 7) * float(hit and f > 12)
    dx = np.sin(f * 0.258) * 18 * shock
    for i, (l, h, p, v, k) in enumerate(drops):
        x = l * 830 - 30
        y = (h * 1390 + f * (0.2 + v**6 * 4.77)) % 1390 - 65
        if i < 167:
            lum = int(34 + 136 * p)
            y = (y + f * (41 + 26 * v)) % 1400 - 63
            x -= y * 0.071
            cv2.line(a, (int(x), int(y)), (int(x + v * 5), int(y - v * 57)), lum, 1, 16)
            continue
        dr = 0.116 * shock * np.exp(-((x - 201) ** 2 + (y - 562) ** 2) / 145000)
        x = int(x + (x - 201) * dr + dx)
        y = int(y + (y - 562) * dr)
        r = 1 + int(4 * p**3)
        if k > 0.936:
            cv2.line(a, (x, y), (x - 2, y - int(r * 19 * v)), 34, 1, 16)
        cv2.ellipse(a, (x, y), (r, int(1.34 * r)), 13, 6, 137, 123, 1, 16)
        cv2.circle(a, (x, y - r), r // 2, 75, -1)
    g = cv2.GaussianBlur(a, (5, 5), 0.88)
    if f < 71:
        if f <= 12:
            g[int(990 - f * 0.7) :] = 0
        else:
            bottom = 982 + int(151 * S(f, 13, 70))
            g[bottom:] = 0
    if 71 <= f < 158:
        g[338:] = 0
        g[:, 336:] = 0
    if 227 <= f < 260:
        g[1030:] = 0
    if f >= 1254:
        g[740:] = 0
        if f < 1293:
            cv2.ellipse(g, (339, 620), (227, 333), 19, 0, 360, 0, -1)
        else:
            g[:, :559] = 0
        g = cv2.GaussianBlur(g, (0, 0), 2)
    return cv2.addWeighted(
        im, 1.0, cv2.cvtColor(g, cv2.COLOR_GRAY2BGR), 0.65 if f < 71 else 0.43, 0
    )


def through_glass(im, f):
    # The upper and lower seals stay in cabin space during both knocks.
    a = 1.0 - S(f, 49, 66)
    sh = (np.exp(-abs(f - 11) * 0.4) + np.exp(-abs(f - 25) * 0.37)) * sin(f * 1.7)
    lower = 1117 + sh * 7.0 - 0.042 * xx - 64 * S(f, 42, 70)
    upper = 42 + 0.00053 * (xx - 341) ** 2 + sh * 4.0 - 0.045 * xx
    dist = np.minimum(lower - yy, yy - upper)
    cut = np.clip(1.0 - dist / 14, 0, 1)
    tint = (
        0.054
        + 0.41 * np.exp(-(((xx + yy * 0.164 - 618 - 3.78 * f) / 58.0) ** 2)) * 0.49
    )
    stain = (
        np.exp(-(((xx - 177) / 154) ** 2) - ((yy - 541) / 256) ** 2)
        * 0.138
        * S(f, 7, 13)
    )
    src = (np.float32(tint + stain)[:, :, None] * A([123, 91, 67])) * (
        1 - cut[:, :, None]
    )
    im = cv2.add(im, cv2.resize(np.uint8(src), (W, H)))
    rubber = A([15, 12, 10]) + np.exp(-(((dist + 11) / 3.0) ** 2))[:, :, None] * A(
        [64, 55, 47]
    )
    rubber += np.exp(-(((yy - lower - 66.0) / 32.0) ** 2))[:, :, None] * A([32, 19, 14])
    alpha = cv2.resize(A(cut), (W, H))
    return cv2.blendLinear(im, cv2.resize(np.uint8(rubber), (W, H)), 1 - alpha, alpha)


def wipe(im, f):
    # The car's headrest crosses the sight line. A reflected sky streak slides across the glazing.
    if 57 <= f < 86:
        k = S(f, 57, 85)
        d = abs(xx + yy * 0.141 + 467.0 - 1882 * k)
        mask = np.float32(np.clip((d - 431.0) / 86, 0, 1))
        matte = cv2.resize(mask, (W, H))
        fg = np.uint8(
            np.exp(-(((d - 391) / 37.0) ** 2))[:, :, None] * A([22, 32, 49])
            + A([17, 12, 10])
        )
        return cv2.blendLinear(im, cv2.resize(fg, (W, H)), matte, 1 - matte)
    if 315 <= f <= 333:
        k = S(f, 315, 333)
        x = 1512 - 2376 * k
        d = abs(xx - x + yy * 0.079)
        a = np.float32(np.clip((d - 391) / 102.0, 0, 1))
        matte = cv2.resize(a, (W, H))
        fg = np.uint8(
            np.exp(-(((d - 334) / 48.0) ** 2))[:, :, None] * A([49, 45, 34])
            + A([32, 23, 14])
        )
        return cv2.blendLinear(im, cv2.resize(fg, (W, H)), matte, 1 - matte)
    if 448 <= f <= 467:
        k = S(f, 448, 467)
        im = bright(im, 330, 641, 772, 910, (124, 103, 84), sin(pi * k))
        if f >= 455 and f < 459:
            im = cv2.blur(im, (15, 69))
        elif f <= 463:
            im = cv2.blur(im, (1, int(29 * sin(pi * k)) + 1))
        return im
    if 501 <= f < 527:
        k = S(f, 501, 525)
        d = abs(yy + xx * 0.035 + 1458.0 - 4246 * k)
        a = np.float32(np.clip((d - 641.0) / 82.0, 0.0, 1.0))
        matte = cv2.resize(a, (W, H))
        fg = np.uint8(
            np.exp(-(((d - 581.0) / 5.0) ** 2))[:, :, None] * A([19, 67, 113])
            + A([24, 17, 12])
        )
        return cv2.blendLinear(im, cv2.resize(fg, (W, H)), matte, 1.0 - matte)
    return im


def soften(im, s):
    if s < 0.075:
        return im
    lo = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    lo = cv2.GaussianBlur(lo, (0, 0), 0.55 + 5.5 * s)
    return cv2.addWeighted(im, 1 - s, cv2.resize(lo, (W, H)), s, 0)


def effects(im, f):
    if f < 71 or 1254 <= f < 1366:
        im = droplets(im, f, True)
    if f < 71:
        im = through_glass(im, f)
    if 152 <= f <= 166:
        q = sin(pi * (f - 152) / 14) ** 4
        im = cv2.blur(im, (int(q * 81) + 1, 1))
        im = bright(im, 85, 792, 510, 139, (3, 37, 173), q * 0.85)
    if 249 <= f < 272:
        v = S(f, 249, 272)
        power = sin(pi * v)
        y = 986 - 632 * v
        im = cv2.blur(im, (int(48 * power**3) + 1, 1))
        im = bright(im, 341, y, 770, 131, (21, 48, 192), power)
        im = bright(im, 335, y, 551, 9, (87, 176, 178), power**3)
    if 601 <= f < 626:
        q = sin(pi * (f - 601) / 25)
        im = cv2.blur(im, (1, int(68 * q**7) + 1))
    if 781 <= f < 792:
        im = soften(im, 0.74 * sin(pi * (f - 781) / 11))
    if 817 <= f < 835:
        a = sin(pi * (f - 817) / 18)
        im = soften(im, 0.87 * a)
        im = bright(im, 159, 461, 453, 531, (11, 101, 186), a)
    if 840 <= f < 904:
        # Bar practicals crossing the near edge of a lens as it tracks sideways.
        u = (f - 840) / 64
        im = bright(im, -109 + 875 * u, 1154, 127, 253, (24, 71, 115), 0.56)
        if f >= 864:
            im = bright(
                im,
                340 + 65 * u,
                366,
                195,
                3,
                (46, 98, 124),
                0.72 * max(0, sin((f - 870) * pi / 21)),
            )
    if 898 <= f < 912:
        im = cv2.blur(im, (1, 1 + int(42 * sin((f - 898) * pi / 14) ** 3)))
    if 904 <= f < 1254:
        im = bright(im, 925 - (f - 904) * 0.87, 1078, 160, 368, (14, 36, 68), 0.35)
        im = bright(im, -75, 264 + 35 * cos(f * 0.046), 171, 342, (15, 63, 122), 0.54)
    if 1250 <= f < 1258:
        im = soften(im, 0.7 * sin(pi * (f - 1250) / 8))
    if 1480 <= f <= 1493:
        # Change scale on the downbeat, from the red screen to the brown cover of the archive.
        flash = sin((f - 1480) * pi / 13) ** 4
        im = cv2.blur(im, (1, int(139 * flash) + 1))
        im = bright(im, 347, 477, 630, 550, (15, 69, 123), flash)
    if 1037 <= f < 1051:
        slide = sin(pi * (f - 1037) / 14) ** 3
        im = cv2.blur(im, (int(72 * slide) + 1, 1))
    if 1629 <= f < 1643:
        im = cv2.blur(im, (1 + int(57 * sin(pi * (f - 1629) / 14) ** 3), 1))
    return wipe(im, f)


def contributions(t, club):
    # Target the true counter in the rightmost zero. Center it BEFORE accelerating.
    sheet = np.asarray(sumcard(t))[:, :, ::-1]
    (x, y), (rx, ry) = ledger.zero()
    z = S(t, 23, 43)
    wave = S(t, 29, 49)
    scale = 0.552 * np.exp(3.976 * wave)
    theta = -0.102 * (1 - z)
    c, s = cos(theta) * scale, sin(theta) * scale
    cx = 600 + (x - 600) * z
    cy = 831 + (y - 831) * z
    M = A([[c, -s, 360 - c * cx + s * cy], [s, c, 640 - s * cx - c * cy]])
    src = cv2.warpAffine(sheet, M, (W, H), borderValue=(21, 13, 10))
    if club is not None:
        p = M @ A([x, y, 1])
        q = S(t, 34, 41)
        if t >= 49:
            return club
        mask = np.zeros((H, W), "uint8")
        cv2.ellipse(
            mask,
            tuple(p.round().astype(int)),
            (int(rx * scale * q), int(ry * scale * q)),
            0,
            0,
            360,
            255,
            -1,
            16,
        )
        a = cv2.GaussianBlur(mask, (0, 0), 1.83).astype("f") / 255.0
        if t < 43:
            club = cv2.warpAffine(
                club, A([[1, 0, p[0] - 360], [0, 1, p[1] - 640]]), (W, H)
            )
        src = cv2.blendLinear(src, club, 1.0 - a, a)
    return src


from ledger import grid, label, WHT, B, nav, G, fontface


def sumcard(t):
    im = grid()
    d = ImageDraw.Draw(im)
    label(d, 300, "ВЗНОСЫ", 53, B, spacing=9)
    v = S(t, 0, 15)
    for i, person in enumerate(["ТЫ", "ВАДИМ"]):
        y = 530 + 238 * i
        type_at(d, (130, y), person, 55, WHT, 660, anchor="l")
        string = "300 000 $"
        type_at(d, (1062, y), string, 82, G, 700, "Unbounded", anchor="r")
        if i == 1:
            x = 410 + 662 * v
            if v < 1:
                d.rectangle((x, 674, 1124, 868), nav)
                d.polygon([(x, y + 43), (x + 31, y - 32), (x + 78, y - 3)], "#d39c5d")
                d.line((x + 49, y - 19, x + 365, y - 403), "#b58343", 49)
                d.line((x + 49, y - 19, x + 365, y - 403), "#192328", 38)
        d.line((112, y + 96, 1088, y + 96), B, 3)
    if t >= 15:
        label(d, 1102, "600 000 $", 146, G, face=fontface)
    return im
