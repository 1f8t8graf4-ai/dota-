"""Camera follows a single bank floor across the mullion into the corner suite."""

from papers import *


def skyline():
    model = Model()
    rgb = np.zeros((900, 1100, 3), np.uint8)
    for k in range(900):
        rgb[k] = mix([50, 79, 128], [255, 182, 117], ease(k, 66, 526))
    sky = Image.fromarray(rgb)
    ImageDraw.Draw(sky).ellipse((518, 384, 600, 466), "#fff4cd")
    model.panel((0, 3, -50), 100, 75, texture(sky), m=5.1)
    rng = random.Random(67)
    for j in range(3):
        for k in range(-9, 10):
            x = k * 4.76 + rng.uniform(-0.7, 0.7)
            h = rng.uniform(-1, 6.7) - j * 0.87
            w = rng.uniform(2.1, 4.2)
            z = -41 + j * 7
            c = rng.choice(["495473", "334b66", "48526a", "836668"])
            model.box((x, h - 12, z), (w, 24, 3.8), c)
            for floor in range(13):
                model.box((x, h - 0.3 - floor * 0.73, z + 1.93), (w - 0.31, 0.29, 0.03), "36445b")
                for t in range(3):
                    if rng.random() < 0.39:
                        model.box(
                            (x + (t - 1) * w * 0.276, h - 0.3 - floor * 0.73, z + 1.98),
                            (w * 0.214, 0.26, 0.04),
                            "ffb05b",
                            0,
                            5.25,
                        )
    for x, z in [(-6, -24), (19, -28)]:
        for i in range(5):
            w = 5.6 - 0.99 * i
            h = 4.4 + i * 1.35
            model.box((x, h - 6.2, z), (w, 12.4, w), "d59864")
            for k in range(-6, 7):
                model.box((x + w * k / 14, h - 5, z + w * 0.505), (0.12, 9.42, 0.09), "654559")
                if k % 3 == 0:
                    model.box(
                        (x + w * k / 14, h - 0.32, z + w * 0.505),
                        (0.095, 0.47, 0.12),
                        "ffe08a",
                        0,
                        5.5,
                    )
            model.box((x, h, z), (w + 0.19, 0.16, w + 0.19), "ead1a2", 0, 1)
        model.tube((x, 9.74, z), (x, 14, z), 0.211, "c78b4b", 1, 0.022)
        model.ball((x, 14, z), 0.103, "fc4731", 7)
    for x in range(-22, 43, 6):
        model.box((x, 3.2, -11), (0.22, 20, 0.38), "172539", 0.04)
    for x in [-9.7, 10.0, 30.0]:
        model.box((x, 4, -3), (1.6, 18, 18), "613422", 0.07, 3)
    model.box((10, 5.84, -11), (65, 0.14, 0.31), "162638")
    return model


def lamp():
    o = Model()
    for r, y, h, c, m in [
        (1.07, 0.04, 0.10, "36252b", 0),
        (0.93, 0.139, 0.104, gold, 1),
        (0.78, 0.203, 0.07, "203546", 1),
        (0.086, 1.94, 3.59, gold, 1),
        (0.168, 3.58, 0.53, copper, 1),
        (1.294, 3.23, 0.091, "ffcb69", 6),
        (0.88, 4.44, 0.095, gold, 1),
    ]:
        o.cyl(0, y, 0, r, h, c, m, 42)
    o.tube((0, 3.28, 0), (0, 4.4, 0), 1.37, "1b3140", 1, 0.9, 48)
    o.cyl(0.61, 2.88, 0, 0.014, 0.86, gold, 1)
    o.ball((0.61, 2.43, 0), 0.052, gold, 1)
    return o


def plaque(text):
    o = Model()
    R = rx(-0.34)
    o.box((0, 0.355, 0), (3.64, 0.77, 0.136), gold, 0.042, 1, R)
    im = Image.new("RGB", (1260, 240), "#172b39")
    label(ImageDraw.Draw(im), (630, 120), text, 120 if len(text) < 12 else 89, "#ffdea2")
    o.panel((0, 0.383, 0.072), 3.49, 0.677, texture(im), R, m=5.06)
    o.box((0, 0.05, 0), (3.89, 0.097, 0.61), oak, 0.033, 3)
    return o


city = skyline()
lightfixture = lamp()
boss = plaque("ДИРЕКТОР")
maxim = plaque("ВИЦЕ-ПРЕЗИДЕНТ")
sheet("office")
rail2 = CubicSpline(
    [450, 492, 512, 533, 563, 609, 633, 656],
    [
        [-0.34, 3.1, 12, 0, 2.91, -8],
        [1.24, 3.95, 10.7, -1, 2.81, -7],
        [8.6, 4.27, 8.52, 6, 2.59, -5],
        [17.31, 4.14, 9.67, 19.5, 2.6, -6],
        [19.9, 3.27, 10.6, 20, 2.52, -6.8],
        [20.6, 2.58, 9.77, 20, 2.2, -6.9],
        [21, 3.86, 8.71, 20, 1.52, -4.71],
        [21.4, 8.42, 7.57, 21, 0.11, 0.08],
    ],
)


def office(i):
    c = rail2(i)
    begin(c[:3], c[3:], 57)
    main["signedUntil"].value = 0.0
    draw(city)
    for x in [0, 20]:
        draw(table, (x, 0, 0))
        draw(lightfixture, (x - 4.24, 0, -1.34))
        draw(maxim if x == 0 else boss, (x - 0.09, 0.01, 2.82))
        draw(pen, (x + 2.2, 0.174, 1.87), ry(1.34))
        if x == 0:
            put("office", 0, -0.52, -0.092)
        else:
            put("loan", 20, -0.52, 0.012)
            put("plan", 24.52, -0.46, 0.12)
    return finish(4.1)
