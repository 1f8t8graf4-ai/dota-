"""One held camera. Perspective street, theatre marquee, wet paving and an exit."""

from canvas import *
from scipy.io.wavfile import write
from scipy.signal import butter, sosfilt

K = W / 540
typeface = skia.Typeface.MakeFromFile("../../../tools/tt_demo_fonts/Montserrat-700.ttf")
h = 415
vx = 236


def pt(x, y):
    return (x * K, y * K)


def paint(p):
    if isinstance(p, list):
        return [v * K for v in p[:4]] + [p[4]]
    return p


def draw(p, *ps, w=0):
    C.path(paint(p), [tuple(v * K for v in a) for a in ps], w * K)


def seg(col, x, y, u, v, w=1):
    draw(col, (x, y), (u, v), w=w)


def oval(col, x, y, a, b, w=0):
    C.oval(paint(col), x * K, y * K, a * K, b * K, w * K)


def rect(col, x, y, u, v):
    draw(col, (x, y), (u, y), (u, v), (x, v))


def grad(y, v, *c):
    return [0, y, 0, v, c]


def glow(x, y, r, c, a):
    shader = skia.GradientShader.MakeRadial(
        pt(x, y),
        K * r,
        [(int(c, 16) + int(a * q) * 2**24) for q in (1, 0.56, 0.235, 0.067, 0)],
        [0, 0.16, 0.34, 0.65, 1],
    )
    C.c.drawCircle(
        *pt(x, y), K * r, skia.Paint(Shader=shader, BlendMode=skia.BlendMode.kPlus)
    )


def haze(c, a, b):
    if type(c) != str:
        return c
    return bytes(
        np.clip(np.int32(V(rgb(c)) * (1 - a) + V(rgb(b)) * a), 0, 255).astype("uint8")
    ).hex()


def street():
    global C
    rng = random.Random(243)
    C = Canvas(np.zeros((H, W, 3), np.uint8))
    rect(grad(0, h, "10192a", "243452", "786377"), 0, 0, 540, h)
    rect(grad(h, 960, "514653", "353444", "1c2030", "111622"), 0, h, 540, 960)
    for k in range(18):
        x = rng.randint(99, 326)
        y = rng.randint(297, 390)
        rect("424356", x, y, x + 29, h)
        for j in range(9):
            rect(
                "bb9269" if rng.random() > 0.49 else "383b50",
                x + 6 * (j % 3) + 4,
                y + 12 * (j // 3) + 2,
                x + 6 * (j % 3) + 6,
                y + 12 * (j // 3) + 6,
            )
    # cobbles and walkway
    draw(
        grad(h, 960, "615964", "383334", "282433", "141726"),
        (vx, h),
        (540, 570),
        (540, 960),
        (396, 960),
    )
    draw("947b63", (vx, h), (405, 960), (384, 960))
    draw("201f29", (vx, h), (388, 960), (363, 960))
    for k in range(16):
        seg("94171620", vx, h, vx + 166 + 69 * k, 960, 0.8)
    for j in range(60):
        d = 1330 / (j + 2.55)
        seg("97201c22", vx + d * 0.31, h + d, 540, h + d, 1)
        if j % 2 == 0:
            seg(
                "74898981",
                vx - 1.11 * d,
                h + d,
                vx - 1.11 * d * 0.95,
                h + d * 0.95,
                max(0.3, 0.036 * d),
            )
    for side in (-1, 1):
        for j in range(11, -1, -1):
            o = j * 3.23 + 0.72
            near = 174 / o
            far = 174 / (o + 3.23)
            b = 1.99 if side > 0 else 2.45
            mx = side * (b + 0.038 * (j % 3))
            fog = max(0, 0.64 - near * 0.005)

            def pos(w, z):
                q = 174 / (o + 3.23 * w)
                return vx + mx * q, h - z * q

            def patch(l, r, y, u, c):
                draw(haze(c, fog, "746878"), pos(l, y), pos(r, y), pos(r, u), pos(l, u))

            def ruled(l, r, z, c, w):
                draw(haze(c, fog, "746878"), pos(l, z), pos(r, z), w=w)

            top = 12 + (j % 3) * 1.8
            patch(0, 1, -1, top, ["252437", "312c38", "212739", "292938"][j % 4])
            for z in [1.01, 1.19, 3.54, top - 0.24, top]:
                patch(0, 1, z, z + 0.08, "504657")
                patch(0, 1, z - 0.081, z, "101929")
            for k in range(3):
                l = 0.043 + k / 3
                r = l + 0.211
                for m in range(6):
                    z = 1.67 + m * 2.08
                    if z + 1.41 > top:
                        continue
                    patch(l - 0.012, r + 0.015, z - 0.023, z + 1.42, "151a26")
                    lit = rng.random()
                    color = (
                        "141c2b"
                        if lit < 0.53
                        else (
                            rng.choice(["d49256", "f3bd72", "987057", "ab714b"])
                            if lit < 0.86
                            else "718aad"
                        )
                    )
                    patch(l + 0.02, r, z + 0.023, z + 1.37, color)
                    if lit > 0.53:
                        patch(
                            l + 0.02,
                            r,
                            z + 1.14,
                            z + 1.37,
                            bytes(tint(color, 1.17)).hex(),
                        )
                        patch(
                            l + 0.02,
                            l + 0.065,
                            z + 0.023,
                            z + 1.37,
                            bytes(tint(color, 0.73)).hex(),
                        )
                    patch(l + 0.105, l + 0.116, z, z + 1.42, "1e1e2b")
                    patch(l, r, z + 0.97, z + 1.018, "222132")
                    patch(l - 0.018, r + 0.018, z - 0.046, z + 0.025, "756157")
                    if (m + 2 * k + j) % 4 == 1:
                        for m2 in range(7):
                            patch(
                                l + m2 * 0.033,
                                l + m2 * 0.033 + 0.008,
                                z,
                                z + 0.399,
                                "161a25",
                            )
                        patch(l, r, z + 0.365, z + 0.398, "101722")
            if side < 0:
                patch(0.025, 0.997, -0.99, 0.99, "141a28")
                for k in range(5):
                    a = 0.043 + k * 0.19
                    patch(a, a + 0.166, -0.896, 0.508, "9e6142" if j % 2 else "476474")
                    patch(
                        a + 0.016,
                        a + 0.156,
                        -0.68,
                        0.37,
                        "eb9e5e" if j % 2 else "8495a0",
                    )
                    patch(a + 0.01, a + 0.15, -0.82, -0.4, "524449")
                    patch(a + 0.073, a + 0.084, -0.78, 0.41, "493132")
                patch(0, 1, 0.6, 0.87, "431f29" if j % 2 else "123338")
                ruled(0.04, 0.97, 0.855, "f2976a" if j % 2 else "6adebb", 1.25)
                for k in range(17 if j > 0 else 0):
                    patch(
                        0.04 + k * 0.052,
                        0.06 + k * 0.052,
                        0.674,
                        0.77,
                        "f2be8b" if j % 2 else "6abaa9",
                    )
            else:
                patch(0, 1, -0.999, 1.07, "504046" if j == 0 else "35303e")
                for k in range(9):
                    ruled(0, 1, k * 0.214 - 0.94, "231f29", 1)
                patch(0.44, 0.81, -0.97, 0.83, "201e29")
                patch(0.46, 0.79, -0.56, 0.68, "a7663b")
                patch(0.62, 0.646, -0.63, 0.69, "36242b")
                patch(0.46, 0.79, 0.245, 0.277, "382930")
                patch(0.407, 0.853, 0.76, 0.841, "9e7962")
    entrance()
    for j in range(19):
        x = rng.uniform(125, 330)
        y = rng.uniform(398, 429)
        glow(x, y, rng.uniform(4, 17), "ffc483" if j % 2 else "b2d8ff", 97)
    glow(227, 413, 183, "937e8c", 91)
    for side in [-1, 1]:
        for d in [12, 16, 22, 32, 49, 82, 163]:
            x = vx + side * d * (0.54 if side > 0 else 1.65)
            y = h + d
            top = h - 1.75 * d
            le = x - side * d * 0.36
            if x < 0:
                continue
            base = "171a28"
            seg(base, x, y, x, top + 0.08 * d, max(1.02, 0.047 * d))
            draw(base, (x, top + 0.18 * d), (x, top, le, top), w=max(1, 0.024 * d))
            draw(
                "1fffb566" if side > 0 else "179cc7ff",
                (le - 0.028 * d, top),
                (le + 0.031 * d, top),
                (le + 0.57 * d, y),
                (le - 0.58 * d, y),
            )
            oval("fff4cc", le, top, 0.078 * d, 0.017 * d + 0.64)
            glow(le, top, d * 0.67, "ffb355" if side > 0 else "a7d8ff", 123)
            glow(le, top, d * 0.221, "fff6d8", 184)
            oval("17f3ae6d", le, y, d * 0.77, d * 0.17)
    oval("50f09554", 457, 569, 86, 8)
    glow(467, 499, 117, "d58a45", 63)
    return C.output()


def auto(x, y, k, park=False):
    C.c.save()
    C.c.translate(*pt(x, y))
    C.c.scale(k, k)
    for radius in range(7):
        oval("32100e18", -5, -3, 89 + radius * 6, 7 + radius * 1.1)
    for u in [-84, 72]:
        rect("080c16", u - 13, -51, u + 13, 0)
        oval("080c16", u, -3, 13, 6)
    body = (
        grad(-137, -14, "79767b", "323949", "161928", "1a202b", "080e17")
        if not park
        else grad(-137, -14, "94928c", "58575c", "45424b", "242535")
    )
    draw(
        body,
        (-107, -32),
        (-105, -84),
        (-95, -88),
        (-69, -123, -64, -140, -38, -141),
        (37, -140),
        (61, -137, 72, -111, 85, -91),
        (98, -84),
        (103, -37),
        (95, -18),
        (-92, -15),
    )
    draw(
        grad(-139, -85, "1c2432", "3a4452", "152031"),
        (-85, -90),
        (-60, -133),
        (-49, -137, 48, -133),
        (74, -90),
    )
    draw("334152", (-84, -91), (-60, -133), (-34, -134), (-71, -91))
    seg("be936c", -87, -89, -60, -134, 1.85)
    draw(
        "d7ad78",
        (-102, -86),
        (-90, -94, -69, -135),
        (-59, -144, 47, -139),
        (70, -133, 83, -91),
        w=1.62,
    )
    for j in [-1, 1]:
        oval("131b27", j * 100, -92, 12, 5)
        seg("c7b9a2", j * 101, -97, j * 108, -96, 0.79)
    draw("252a36", (-97, -83), (-66, -88), (74, -88), (95, -82), (77, -66), (-81, -66))
    seg("9f8572", -96, -83, 90, -84, 1.9)
    draw(
        "0c111c",
        (-107, -75),
        (-49, -71),
        (-36, -67),
        (38, -68),
        (49, -73),
        (99, -76),
        (98, -49),
        (-107, -49),
    )
    for j in [-1, 1]:
        draw("701e2a", (j * 98, -73), (j * 51, -70), (j * 42, -54), (j * 97, -57))
        for v in range(2):
            seg(
                "f55f42" if not park else "a64234",
                j * 96,
                -70 + v * 6,
                j * 52,
                -67 + v * 6,
                3,
            )
        if not park:
            seg("ffb26b", j * 94, -70, j * 54, -67, 1)
            glow(j * 76, -66, 66, "ff2411", 160)
    rect("0b1017", -31, -59, 31, -38)
    rect("aaa298", -25, -56, 25, -42)
    C.c.drawString(
        "К 347 ЕА" if park else "А 712 МА",
        -21 * K,
        -45 * K,
        skia.Font(typeface, 8.35 * K),
        C.paint("1c1b22"),
    )
    oval("cdaf87", 0, -73, 4, 3, 1)
    seg("8f9089", -96, -33, 91, -35, 1.55)
    seg("5e5760", -82, -20, 81, -21, 1)
    C.c.restore()


def vadim(t):
    x = 411
    y = 568
    q = smooth(t, 0.54, 1.96)
    a = smooth(t, 0.36, 1.41)
    C.c.save()
    C.c.translate(*pt(x, y))
    C.c.scale(1.11, 1.11)
    draw("7d0d111a", (-7, -3), (7, -4), (-26, 65), (-45, 64))
    oval("7b101421", -3, 0, 20, 3.8)
    # feet planted, far leg takes the weight
    draw("161724", (-11, -68), (-15, -34), (-12, -5), (-5, -4), (-5, -34), (5, -68))
    draw("12121b", (-13, -6), (-6, -6), (-5, -1), (-23, -1), (-24, -4), (-16, -5))
    draw(
        "22202a",
        (-3, -74),
        (12, -70),
        (9, -39),
        (15, -7),
        (12, -2),
        (5, -3),
        (0, -36),
        (-5, -64),
    )
    draw("39313a", (12, -61), (8, -37), (14, -11), (9, -8), (5, -35))
    draw("11141c", (6, -6), (14, -6), (15, 0), (-2, 1), (-3, -2), (3, -4))
    seg("c7a27b", 10, -2, 14, -3, 0.65)
    C.c.translate(*pt(-1 - q * 2, 1.8 * q))
    # lowered free arm and the shoulder closest to the window
    draw("1a1b29", (-13, -111), (-19, -87), (-15, -63), (-9, -67), (-7, -98))
    draw(
        grad(-119, -61, "39323b", "232332", "171928"),
        (-10, -117),
        (-17, -104),
        (-13, -88),
        (-17, -63),
        (8, -59),
        (16, -63),
        (12, -85),
        (17, -105),
        (11, -112),
        (-1, -117),
    )
    draw("d7c6ad", (-12, -114), (-6, -94), (-1, -113))
    draw(
        "3a343d",
        (-14, -114),
        (-16, -103),
        (-13, -104),
        (-14, -101),
        (-7, -89),
        (-10, -111),
    )
    draw(
        "111725",
        (-11, -110),
        (-8, -107),
        (-10, -98),
        (-8, -92),
        (-5, -104),
        (-7, -108),
        (-5, -111),
    )
    draw("4f4040", (-6, -89), (4, -105), (1, -107), (6, -109), (1, -116))
    draw("0f1822", (-7, -88), (-8, -64), (-4, -73))
    seg("97755b", 4, -113, 14, -109, 1.2)
    C.c.save()
    C.c.translate(*pt(-6, -117))
    C.c.rotate(1 - 19 * q)
    draw("97634a", (-4, -8), (-4, 1), (-1, 5), (6, 0), (6, -12))
    draw(
        "dba377",
        (-8, -19),
        (-10, -11),
        (-13, -8),
        (-10, -7),
        (-8, -2),
        (-2, -3),
        (4, -8),
        (7, -15),
        (6, -21),
    )
    draw("a96643", (-8, -4), (-3, -5), (1, -11), (1, -6), (-3, -3))
    draw("633e34", (-9, -13), (-4, -14), (-6, -12))
    draw(
        "926336",
        (-9, -16),
        (-11, -20),
        (-4, -25),
        (7, -23),
        (10, -17),
        (6, -6),
        (2, -9),
        (0, -15),
        (-4, -18),
    )
    draw("ecb76b", (-10, -20), (-4, -25), (6, -23), (9, -17), (3, -21), (-5, -21))
    oval("d7975b", 2, -10, 1.89, 2.4)
    glow(6, -18, 20, "ffc077", 41)
    C.c.restore()
    # Pivoting sleeve and a separate forearm. The palm follows the wrist.
    A = -0.61 * (1 - a) + 0.18 * a
    B = -1.95 * (1 - a) - 0.24 * a
    e = (10 + 23 * sin(A), -105 + 23 * cos(A))
    f = (e[0] + 22 * sin(B), e[1] + 22 * cos(B))
    seg("292736", 11, -106, *e, 11)
    seg("292632", *e, *f, 9.3)
    seg("705044", 16, -106, e[0] + 5, e[1], 1.27)
    seg("936745", e[0] + 4, e[1], f[0] + 3, f[1], 1.07)
    C.c.save()
    C.c.translate(*pt(*f))
    C.c.rotate(-B * 180 / pi)
    rect("d2c2a8", -3, 0, 3, 4)
    draw("be805b", (-2, 3), (-4, 7), (-2, 7), (-1, 11), (2, 10), (3, 4))
    C.c.restore()
    C.c.restore()


def wet(base):
    rng = np.random.default_rng(99)
    h2, w2 = H, W
    yy, xx = np.indices((H, W), dtype="f") / K
    dy = np.maximum(0, yy - h)

    def cloud(w, h):
        return cv2.resize(
            rng.standard_normal((h, w)).astype("f"),
            (W, H),
            interpolation=cv2.INTER_CUBIC,
        )

    tiny = cloud(W, H)
    broken = cloud(27, 273)
    low = cloud(12, 26)
    rough = cloud(168, 313)
    mask = np.minimum(dy / 60, 1) * np.clip(
        0.57 + 0.14 * low + 0.125 * broken + 0.096 * rough + 0.083 * tiny, 0.04, 1.0
    )
    im = base.astype("f")
    im += ((tiny * 3 + rough * 4 + broken * 2) * np.minimum(dy / 90, 1))[:, :, None]
    for x, y, z, r, len_, value in [
        (462, 587, 73, 55, 371, [134, 84, 38]),
        (407, 558, 47, 38, 260, [68, 36, 23]),
        (23, 504, 48, 28, 234, [36, 91, 94]),
        (85, 494, 55, 31, 235, [67, 84, 102]),
        (164, 468, 40, 12, 175, [141, 78, 43]),
        (236, 459, 44, 7, 167, [122, 86, 59]),
        (267, 580, 80, 15, 393, [137, 94, 58]),
        (133, 528, 45, 11, 330, [68, 96, 134]),
        (186, 472, 45, 12, 183, [93, 107, 133]),
    ]:
        a = (
            xx
            - x
            + 0.036 * (yy - y)
            + broken * r * 0.29
            + rough * r * 0.22
            + tiny * r * 0.106
        )
        b = np.maximum(0, yy - y)
        u = (
            np.exp(
                -((a / (r + 0.045 * b)) ** 2)
                - ((b / len_) ** 2)
                - np.maximum(0, y - yy) / z * 3
            )
            * mask
        )
        im += u[:, :, None] * F32(value)
    return np.uint8(im.clip(0, 255)), broken, xx, yy, tiny


F32 = lambda a: np.array(a, dtype="f")


def sign():
    # Project actual storefront lettering, parallel to the left facade.
    C.c.save()
    C.c.concat(
        skia.Matrix.MakeAll(K * 0.97, 0, K * 3, K * 0.31, K * 0.92, K * 349, 0, 0, 1)
    )
    C.c.drawString("АПТЕКА", 0, 0, skia.Font(typeface, 22), C.paint("8dd9bc"))
    C.c.restore()


def background():
    global C
    street()
    sign()
    base, noise, xgrid, ygrid, tiny = wet(C.output())
    C = Canvas(base)
    for x, y, k in [(182, 446, 0.138), (147, 465, 0.202), (12, 538, 0.49)]:
        auto(x, y, k, True)
    # Small unlit delivery van outside the pharmacy
    oval("7711101b", 87, 495, 36, 3.7)
    rect("0d1119", 60, 480, 67, 495)
    rect("0d1119", 105, 480, 112, 495)
    draw("615354", (112, 417), (125, 427), (128, 478), (112, 489))
    draw(
        grad(414, 488, "aca39b", "957e72", "62575b"),
        (55, 488),
        (54, 425),
        (54, 416, 60, 416),
        (108, 416),
        (114, 416, 114, 421),
        (115, 488),
    )
    rect("292733", 55, 482, 115, 489)
    for x in [57, 86]:
        rect("282734", x, 423, x + 25, 446)
        seg("504451", x, 457, x + 25, 457, 1.35)
    seg("584647", 84, 417, 84, 481, 1.4)
    rect("c9bbaa", 75, 475, 93, 480)
    for x in [55, 110]:
        rect("7b2c2d", x, 467, x + 4, 481)
    return C.output(), noise, xgrid, ygrid, tiny


def render(t, scene):
    global C
    base, r, x, y, g = scene
    z = 0.84 + 0.039 * t + 0.194 * t * t
    d = 193 / z
    cx = vx - 0.378 * d
    cy = h + d
    k = d / 178
    im = base.astype("f")
    sy = np.maximum(y - cy, 0)
    lamp = np.zeros_like(x)
    for dx in [-76, 76]:
        u = x - cx - dx * k + r * (4 * k + 0.04 * sy) + g * 4
        lamp += np.exp(
            -((u / (17 * k + sy * 0.081)) ** 2)
            - (sy / (277 * k)) ** 2
            - np.maximum(0, cy - y) / 12
        )
    im += (lamp * np.clip(0.61 + 0.25 * r + 0.16 * g, 0, 1))[:, :, None] * F32(
        [186, 27, 11]
    )
    C = Canvas(im.clip(0, 255).astype("uint8"))
    rng = random.Random(82)
    for i in range(208):
        q = rng.random() ** 1.63
        p = 452 + q * 512
        u = rng.uniform(-2, 542)
        life = (rng.random() + t * 1.72) % 1
        if p < 540 and u < 140:
            continue
        radius = (2 + q * 12) * life
        oval(
            "%02x" % int((1 - life) * 72) + "e0caba",
            u,
            p,
            radius,
            radius * 0.224,
            0.32 + q * 0.5,
        )
    for i in range(39):
        y1 = cy + ((i * 37 + t * 65) % 29) * k
        x1 = cx + (-1 if i % 2 else 1) * (91 + (i * 52 + t * 45) % 32) * k
        oval("16afaab1", x1, y1 - 9 * k, 8 * k, 4 * k)
    auto(cx, cy, k)
    vadim(t)
    for i in range(1320):
        v = rng.uniform(0, 1) ** 3
        speed = 412 + v * 917
        x1 = rng.uniform(-80, 590)
        y1 = (rng.uniform(-38, 986) + speed * t) % 1030 - 35
        x1 -= y1 * 0.076
        length = 5 + v * 28
        a = (0.64 + v * 0.49) * (
            54 + 82 * math.exp(-((x1 - 454) ** 2 + (y1 - 348) ** 2) / 15000)
        )
        seg(
            "%02x" % int(a) + "dfdce0",
            x1,
            y1,
            x1 - length * 0.076,
            y1 + length,
            0.39 + v * 0.62,
        )
    im = C.output()
    b = cv2.resize(im, (W // 4, H // 4))
    lit = cv2.GaussianBlur(cv2.subtract(b, (160, 160, 160, 0)), (0, 0), 3.7)
    im = cv2.addWeighted(im, 1, cv2.resize(lit, (W, H)), 0.42, 0)
    fall = np.clip(1.02 - ((x - 270) / 850) ** 2 - ((y - 450) / 1160) ** 2, 0.59, 1)
    return np.uint8((im * fall[:, :, None] + g[:, :, None] * 2.33).clip(0, 255))


def audio():
    sr = 48000
    t = np.arange(sr * 4) / sr
    rng = np.random.default_rng(77)

    def wind(f, r):
        return sosfilt(
            butter(3, [f, r], fs=sr, btype="bandpass", output="sos"),
            rng.normal(size=len(t)),
        )

    bed = wind(90, 650) * 0.16 + wind(1300, 8100) * 0.049
    rpm = 44 * t + 14 * t * t - 1.87 * t**3
    engine = np.sin(2 * pi * rpm) + 0.5 * np.sin(4 * pi * rpm)
    out = (
        (bed + (0.17 * engine + wind(360, 1200) * 0.26) * np.exp(-0.59 * t))
        * np.minimum(1, t * 18)
        * np.minimum(1, (4 - t) * 6)
    )
    write(root + "/rain.wav", sr, (out * 32700).astype("int16"))


def entrance(soft=False):
    # prominent entrance, steps under the canopy
    draw(
        grad(255, 588, "714332", "4e3d3a", "282431"),
        (404, 315),
        (540, 225),
        (540, 578),
        (405, 502),
    )
    for j in range(9):
        seg("8c261c21", 404, 322 + 21 * j, 540, 250 + 39 * j, 1.12)
    draw("231c26", (467, 315), (548, 276), (548, 568), (467, 533))
    draw(
        grad(284, 553, "ffc470", "c77532", "74352a"),
        (478, 321),
        (540, 298),
        (540, 550),
        (478, 526),
    )
    for y in [354, 400, 476]:
        seg("3b2525", 478, y, 540, y + (y - 415) * 0.23, 4)
    seg("2f2128", 512, 307, 512, 544, 6)
    for j in range(3):
        draw(
            "ac7954",
            (455 - j * 7, 526 + j * 9),
            (540, 549 + j * 14),
            (540, 554 + j * 14),
            (446 - j * 7, 529 + j * 9),
        )
        draw(
            "352733",
            (446 - j * 7, 529 + j * 9),
            (540, 554 + j * 14),
            (540, 566 + j * 14),
            (446 - j * 7, 537 + j * 9),
        )
    draw("1a1b29", (368, 290), (540, 165), (540, 241), (368, 318))
    seg("dfa962", 369, 308, 541, 219, 2)
    draw("8a5738", (368, 318), (540, 222), (540, 277), (409, 330))
    oval("ffeec1", 461, 284, 18, 4)
    if not soft:
        draw("28ffbd6a", (459, 284), (323, 567), (564, 593), (476, 284))
    glow(462, 286, 141, "ff9c4a", 166)
    oval("29f1a054", 451, 561, 132, 34)


if __name__ == "__main__":
    import sys

    os.makedirs(root + "/rain", exist_ok=True)
    audio()
    scene = background()
    for i in map(int, sys.argv[1:]):
        cv2.imwrite(
            root + "/rain/%03d.jpg" % i, render(i / 30, scene)[:, :, ::-1], [1, 96]
        )
