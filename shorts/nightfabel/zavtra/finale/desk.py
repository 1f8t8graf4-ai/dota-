from design import *
from contract import fountain, flat
from booth import tavern
import design as D


def phone(i):
    if i < 1170:
        tavern(i)
    elif i < 1245:
        ledger(i)
    elif i < 1375:
        n = np.interp(i, [1245, 1294, 1314, 1374], [0, 29, 45, 103])
        im = sample(n)
        z = 1.95 + 0.17 * E(i, 1245, 1374)
        M = cv2.getRotationMatrix2D((575, 416), 0, z)
        M[1, 2] += 5 * (z - 1)
        bg(cv2.warpAffine(im, M, (W, H)))
    elif i < 1424:
        balance(i)
    else:
        ledger(i, True)


@memo(3)
def pose(n):
    return cv2.imread(str(cache / f"take{3000+n}.jpg"))


def sample(n):
    j = int(n)
    if n == j:
        return pose(j)
    # Adjacent poses differ by up to 13 pixels around the handset.
    # Estimate displacement, and sample between poses with occlusion from the nearer one.
    a, b = pose(j), pose(j + 1)
    f = float(n - j)
    src, dst, t = (a, b, f) if f < 0.5 else (b, a, 1 - f)
    grey = lambda im: cv2.cvtColor(
        cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY
    )
    ds = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    flow = ds.calc(grey(src), grey(dst), None)
    x, y = np.meshgrid(np.arange(W, dtype="f"), np.arange(H, dtype="f"))
    dx, dy = cv2.split(cv2.resize(flow, (W, H)))
    return cv2.remap(
        src,
        x - 3 * t * dx,
        y - 3 * t * dy,
        cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_REPLICATE,
    )


navy = "#102339"
red = "#9b3327"
goldline = "#ac9564"


@memo(None)
def folio(style):
    y, x = np.mgrid[:1416, :1024]
    l = (
        1
        - 0.105 * np.exp(-x / 42)
        - 0.067 * (x / 1024) ** 3
        - 0.084 * (1 - y / 1416) ** 2
        + 0.022 * np.random.default_rng(42).standard_normal(x.shape)
    )
    im = Image.fromarray(
        np.uint8(np.clip(l[..., None] * np.array([240, 226, 194]), 0, 255))
    )
    p = ImageDraw.Draw(im)
    if style == "balance":
        p.rectangle((62, 78, 94, 152), fill=red)
        label(p, (127, 113), "МЕГАПОЛИС    /    ЛИЧНЫЙ СЧЁТ", 32, navy, "lm")
        label(p, (952, 115), "2012", 34, navy, "rm")
        p.line((55, 194, 960, 194), goldline, 3)
        label(p, (512, 319), "ВЫПИСКА ПО СЧЁТУ", 71, navy)
        label(p, (512, 446), "ВАДИМ     /     ••••   3820", 47, red)
        for j, (d, k, w) in enumerate(
            [
                ("01.03", "Зачисление", "+120 000"),
                ("14.04", "Перевод", "+165 000"),
                ("19.05", "Пополнение", "+15 000"),
            ]
        ):
            y = 613 + 111 * j
            label(p, (76, y), d, 35, navy, "lm")
            label(p, (267, y), k, 35, navy, "lm")
            label(p, (945, y), w, 35, navy, "rm")
            p.line((77, y + 52, 946, y + 52), goldline, 2)
        label(p, (512, 1021), "ОСТАТОК НА СЧЁТЕ", 39, navy)
        label(p, (512, 1179), "300 000 $", 141, red)
    else:
        p.rectangle((0, 0, 1024, 263), fill=navy)
        from backdrop import screen

        im.paste(screen().resize((387, 218), Image.Resampling.LANCZOS), (614, 21))
        label(p, (64, 113), "VOODOO", 85, "#ffdea6", "lm")
        label(p, (69, 203), "М О С К В А       /       2 0 1 2", 25, "#efe5c3", "lm")
        label(p, (64, 408), "ВЗНОСЫ", 63, navy, "lm")
        label(p, (948, 408), "СМЕТА   /   02", 31, navy, "rm")
        p.line((64, 486, 948, 486), goldline, 4)
        for j, name in enumerate(["Макс", "Вадим"]):
            y = 610 + 217 * j
            label(p, (62, y), name, 59, navy, "lm")
            if j == 0 or style in ["pair", "total"]:
                label(p, (945, y), "300 000 $", 91, navy, "rm")
            p.line((65, y + 105, 951, y + 105), goldline, 3)
        if style == "total":
            label(p, (66, 1031), "ИТОГО", 34, navy, "lm")
            label(p, (509, 1205), "600 000 $", 144, red)
    bank = style == "balance"
    obj = Model()
    # Thick stitched calfskin cover, brass corners, three loose leaves and the printed one.
    obj.box((0, 0.062, 0), (4.43, 0.123, 6.01), "3e1f25" if bank else "152230", 0.06, 1)
    obj.box(
        (-2.14, 0.134, 0), (0.129, 0.135, 5.87), "784534" if bank else "283b46", 0.054
    )
    for sign in (-1, 1):
        obj.tube(
            (sign * 2.087, 0.129, -2.86), (sign * 2.087, 0.129, 2.86), 0.009, "b98959"
        )
        obj.box((0, 0.127, 2.877 * sign), (4.16, 0.009, 0.014), "bf995d")
        for b in (-1, 1):
            obj.box(
                (2.028 * b, 0.109, sign * 2.91),
                (0.365, 0.081, 0.19),
                "cb9351",
                0.019,
                1,
            )
            obj.box(
                (2.139 * b, 0.092, sign * 2.74),
                (0.156, 0.109, 0.42),
                "bc8749",
                0.021,
                1,
            )
    for n in range(4):
        obj.box(
            (0.04, 0.144 + 0.02 * n, 0),
            (4.01, 0.019, 5.53),
            ["a38b73", "d4bc9a", "ab8764", "d7c6a9"][n],
            0.003,
            R=ry(0.013 * (3 - n) * (-1) ** n),
        )
    x, z = np.meshgrid(np.linspace(-2, 2, 47), np.linspace(-2.765, 2.765, 55))
    y = (
        0.219
        + 0.058 * np.exp(-(x + 2) * 4)
        + 0.125 * np.exp(-((x - 2) ** 2 + (z - 2.765) ** 2) * 6)
    )
    points = np.stack((x + 0.04, y, z), axis=-1)
    obj.add(
        points,
        unit(np.cross(np.gradient(points, axis=0), np.gradient(points, axis=1))),
        "ffffff",
        0,
        texture(im),
        np.stack((0.5 + x / 4, 0.5 + z / 5.53), axis=-1),
    )
    # Spring clip at the head of the pad.
    obj.box((0, 0.235, -2.769), (1.21, 0.087, 0.237), "ba8747", 0.036, 1)
    obj.tube((-0.62, 0.293, -2.664), (0.62, 0.293, -2.664), 0.037, "ffdb95", 1)
    for sign in [-1, 1]:
        obj.cyl(0.48 * sign, 0.293, -2.768, 0.043, 0.012, "865630", 1)
    return obj


@memo(None)
def mobile(state):
    m = Model()
    # Chamfered metal band between the glass and the recessed black case.
    for y, h, w, d, mat, col in [
        (0.100, 0.2, 1.84, 3.682, 0.6, "1a151c"),
        (0.192, 0.133, 1.868, 3.696, 1, "b0a697"),
        (0.238, 0.044, 1.874, 3.699, 0.3, "2a262d"),
        (0.268, 0.046, 1.859, 3.688, 1, "f1c497"),
        (0.304, 0.055, 1.815, 3.658, 0.6, "0a0e17"),
    ]:
        m.box((0, y, 0), (w, h, d), col, h * 0.48, mat)
    for z in [-0.84, -0.43]:
        m.tube((-0.954, 0.166, z), (-0.919, 0.166, z), 0.075, "d3b797", 1)
    for j in range(8):
        m.tube(
            (0.417 + j * 0.041, 0.158, 1.84),
            (0.417 + j * 0.041, 0.158, 1.854),
            0.016,
            "090914",
            0,
            N=8,
        )
    m.box((0, 0.159, 1.847), (0.36, 0.067, 0.017), "161520", 0.008)
    im = Image.new("RGB", (576, 960))
    p = ImageDraw.Draw(im)
    for y in range(960):
        k = math.exp(-(((y - 234) / 372) ** 2))
        p.line(
            (0, y, 575, y), fill=(int(5 + 35 * k), int(18 + 62 * k), int(31 + 71 * k))
        )
    for j in range(5):
        p.rectangle((25 + 12 * j, 42 - j * 6, 32 + 12 * j, 50), fill="#fafffd")
    label(p, (281, 36), "21:14", 32, "#ffffff")
    p.rectangle((486, 24, 543, 48), outline="white", width=3)
    p.rectangle((491, 29, 523, 43), fill="#b1deb4")
    p.ellipse((193, 124, 383, 314), fill="#b79459")
    label(p, (288, 216), "В", 112, "#fff2e1")
    label(p, (288, 408), "Вадим", 104, "#fffbef")
    label(p, (288, 517), ("мобильный", "вызов…", "соединение…")[state], 49, "#d9f9ee")
    p.rounded_rectangle(
        (63, 711, 513, 846), radius=52, fill="#c13334" if state else "#248169"
    )
    label(p, (288, 776), "Завершить" if state else "Позвонить", 52, "#fff7e9")
    p.arc((171, 104, 408, 332), -137, 60, fill="#ffe2af", width=4)
    m.panel((0, 0.334, 0), 1.661, 2.80, texture(im), flat, 5.26)
    m.box((0, 0.334, -1.58), (0.385, 0.017, 0.05), "777984", 0.008, 1)
    m.cyl(0.367, 0.334, -1.58, 0.045, 0.009, "414249", 1)
    m.cyl(0, 0.334, 1.604, 0.142, 0.006, "ae9284", 1)
    m.cyl(0, 0.34, 1.604, 0.128, 0.008, "282431")
    return m


@memo(None)
def surface(bank):
    m = Model()
    # Lacquered walnut tabletop with natural directional grain and a pool of lamplight.
    z, x = np.mgrid[-9:9:1024j, -9:9:1024j]
    grain = (
        z * 41
        + np.sin(0.71 * x + 0.4 * z) * 2
        + np.sin(z * 1.6)
        + np.sin(x * 3 + z * 2) * 0.24
    )
    light = (
        0.72
        + 0.31 * np.cos(0.36 * x + 0.2 * z)
        + 0.115 * np.sin(grain)
        + 0.08 * np.sin(grain * 3)
        + 0.085 * np.sin(grain * 0.57)
    )
    light += 0.025 * np.random.default_rng(732).standard_normal(grain.shape)
    rgb = light[..., None] * np.array([100, 55, 43] if bank else [88, 40, 28])
    for u, v, scale, col in [
        (-3, -3, 6, [141, 86, 44]),
        (5, -3, 8, [18, 58, 87]),
        (4, 4, 8, [64, 19, 17]),
    ]:
        rgb += np.exp(-((x - u) ** 2 + (z - v) ** 2) / scale)[..., None] * np.array(col)
    m.box((0, -0.256, 0), (18, 0.50, 18), "572f27", 0.098, 3)
    m.panel(
        (0, 0, 0), 18, 18, texture(Image.fromarray(np.uint8(rgb.clip(0, 255)))), flat
    )
    # Brass edge detail and the base of a desk lamp.
    for z0 in [-4.16, -4.26, 3.85]:
        m.box((0, 0.005, z0), (17, 0.011, 0.018), "f4c27e", 0.004, 1)
    xx = -3.13 if bank else 0.01
    zz = -4.85
    for y, h, r, col in [
        (0.09, 0.18, 1.02, "462c23"),
        (0.21, 0.08, 1.01, "ffd08b"),
        (0.31, 0.14, 0.895, "715038"),
        (0.393, 0.042, 0.82, "bd9150"),
        (0.51, 0.21, 0.38, "e1ae61"),
        (1.76, 2.32, 0.128, "976535"),
    ]:
        m.cyl(xx, y, zz, r, h, col, 1)
    # Turned reading lamp. Shade and opal diffuser are visible in the wide shots.
    m.tube(
        (xx, 2.52, zz),
        (xx, 3.54, zz),
        1.21,
        "0e4934" if bank else "222131",
        0.86,
        end=0.55,
        N=60,
    )
    m.cyl(xx, 2.54, zz, 1.22, 0.056, "d2a164", 1, N=64)
    m.cyl(xx, 2.49, zz, 1.14, 0.044, "ffc87b", 5.5, N=64)
    m.cyl(xx, 3.58, zz, 0.54, 0.07, "af8446", 1)
    if bank:
        # Same cigar box and writing pad seen in the preceding office shot.
        m.box((6.25, 0.285, -1.35), (2.6, 0.57, 4.5), "4a2118", 0.07, 3)
    else:
        # Voodoo engraved brass plaque sits on its own foot.
        tile = Image.new("RGB", (800, 248), "#1d2227")
        p = ImageDraw.Draw(tile)
        p.rectangle((15, 15, 785, 233), outline="#d4aa69", width=6)
        label(p, (400, 121), "V O O D O O", 90, "#f8ce83")
        m.box((4.12, 0.114, -2.945), (2.67, 0.228, 1.084), "9b6330", 0.066, 1)
        m.box((4.12, 0.527, -2.945), (2.55, 0.87, 0.13), "c69755", 0.03, 1, rx(-0.52))
        m.panel((4.12, 0.563, -2.88), 2.44, 0.77, texture(tile), rx(-0.52), 5.18)
    return m


def ledger(i, end=False):
    a = E(i, 1424, 1487) if end else E(i, 1170, 1207)
    page = folio("total" if i >= 1446 else "pair" if i >= 1431 else "half")
    table = surface(False)
    phone = mobile(2 if i >= 1225 else 1 if i >= 1210 else 0)
    if end:
        eye = mix([-0.61, 10.64, 6.81], [0.22, 7.88, 4.14], a)
        look = mix([0.26, 0.14, 0.322], [0.005, 0.12, 1.22], a)
    else:
        u = E(i, 1204, 1247)
        eye = mix(mix([0.74, 9.65, 10.36], [3.12, 9.32, 9.5], a), [4.47, 4.98, 5.31], u)
        look = mix([1.62, 0.14, 0.13], [3.44, 0.34, 0.67], u)
    begin(eye, look, 50, roll=-0.067 + 0.079 * a)
    draw(table)
    draw(page, [0, 0.006, 0], ry(-0.095))
    draw(phone, [3.49, 0.013, 0.534], ry(0.14))
    bg(finish(9))
    if not end:
        glow(408, 529, 162, "7adddb", 0.26 * hit(i, 1210, 5))
    if end:
        glow(279, 614, 122, "ffca73", 0.22 * hit(i, 1447, 4))


def balance(i):
    a = E(i, 1375, 1424)
    sheet = folio("balance")
    t = surface(True)
    begin(
        mix([1.74, 9.93, 8.3], [-0.50, 7.84, 4.67], a),
        mix([0.42, 0.10, 0.01], [0.02, 0.04, 1.25], a),
        51,
        roll=0.087 - 0.11 * a,
    )
    draw(t)
    draw(sheet, [0, 0.011, 0])
    draw(fountain(), [2.48, 0.113, 2.39], ry(1.43) @ np.diag([0.77, 0.68, 0.68]))
    if i > 1380:
        q = Model()
        q.tube(
            (-1.37, 0.25, 2.26),
            (-1.37 + 2.76 * E(i, 1380, 1399), 0.25, 2.214),
            0.022,
            "a9331c",
        )
        draw(q)
    bg(finish(8))
    glow(63, 142, 344, "ffb355", 0.31)
