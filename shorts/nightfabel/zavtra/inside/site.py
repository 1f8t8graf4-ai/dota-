from stage import *


def renderer(at, w):
    eng.fs = eng.fs.replace(
        "float fall=1./(1.+.32", "float fall=1./(1.+(mode==7?.029:.32)"
    )
    e = eng.Engine(w, w * 16 // 9, at)
    e.atlas.anisotropy = 2
    e.noise.anisotropy = 1
    return e


def screen(
    e,
    parts,
    eye,
    target,
    fov,
    key,
    l,
    t,
    h=0.024,
    air=(0.22, 0.25, 0.32),
    focus=(0, 0, 0),
    fill=(0.32, 0.42, 0.55),
    tint=(0.68, 0.74, 0.86),
    roll=0,
    mode=7,
):
    a = e.draw(
        parts, eye, target, fov, key, l, fill, tint, t, mode, air, h, focus, 91, roll
    )
    return cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC)


def archive(a):
    for j, name in enumerate(
        ("КРЕДИТНОЕ ДЕЛО", "ДОГОВОР", "ЗЕМЕЛЬНЫЙ УЧАСТОК", "ПРОЕКТ")
    ):
        im, d, done = texture(a, j + 8, "ded6bf" if j != 3 else "c9bfab")
        for i in [24, 29]:
            d.rectangle((i, i, 512 - i, 512 - i), outline="#866146", width=1)
        txt(d, (256, 57), "Б А Н К    /    М Е Г А П О Л И С", 14, "314348")
        txt(d, (256, 117), name, 35 if j != 3 else 56, "203349", 1)
        if j == 3:
            d.rectangle((51, 173, 461, 455), fill="#212d38", outline="#947d53", width=4)
            for i in range(0, 390, 5):
                d.line((60 + i, 180, 60 + i, 441), "#22303b")
            txt(d, (256, 274), "0", 86, "eac990")
            txt(d, (256, 335), "Л И С Т О В", 19, "eac990")
        else:
            txt(d, (256, 164), "«РАЙ МИЛЛИОНЕРОВ»", 24, "955039")
            rng = random.Random(3 + j)
            for y in range(210, 383, 10):
                if y == 300:
                    continue
                for i in range(61, 440, 40):
                    d.line((i, y, i + rng.randint(24, 36), y), "#7a7468", width=2)
            d.line((281, 425, 443, 425), "#725640")
            txt(d, (357, 440), "ПОДПИСЬ", 12, "745b4e")
        done()
    im, d, done = texture(a, 5, "712d29")
    for i in [12, 22]:
        d.rectangle((i, i, 512 - i, 512 - i), outline="#f4ddbb", width=5)
    txt(d, (256, 135), "ПОЛИГОН", 103, "ffe9cc", 1)
    d.line((47, 237, 466, 237), "#f4dbc3", width=3)
    txt(d, (256, 312), "ПРОХОД", 73, "ffe9cc", 0)
    txt(d, (256, 399), "ЗАКРЫТ", 73, "ffe9cc", 0)
    rng = random.Random(4)
    for i in range(2200):
        x = rng.randint(0, 512)
        y = rng.randint(0, 512)
        d.line((x, y, x + rng.randint(1, 5), y + 2), "#8f5342")
    done()
    im, d, done = texture(a, 7, "8195ab")
    for y in range(512):
        c = (lerp([24, 55, 94], [234, 213, 181], s(y, 154, 252))).astype(int)
        d.line((0, y, 512, y), tuple(c))
    for i in range(44):
        x = rng.randint(-80, 510)
        y = rng.randint(140, 268)
        d.ellipse((x, y, x + rng.randint(18, 130), y + rng.randint(3, 19)), "#617287")
    im.paste(
        im.filter(
            __import__("PIL.ImageFilter", fromlist=["GaussianBlur"]).GaussianBlur(7)
        )
    )
    done()


def site():
    a = cabin.atlas()
    archive(a)
    e = renderer(a, 648)
    m = Mesh()
    r = random.Random(329)
    m.panel((0, 6, -52), (143, 0, 0), (0, 128, 0), "ffffff", 19, 7)
    m.box((0, -0.17, -17), (100, 0.32, 84), "655a49", 2)
    for j in range(11):
        x = r.uniform(-20, 25)
        z = r.uniform(-46, -17)
        h = r.uniform(2, 7)
        m.box((x, h / 2, z), (8, h, 7), "67696d", 4)
        m.box((x, h, z), (8.2, 0.35, 7.2), "343847", 7)
        for i in range(7):
            m.box((x - 3 + i, h - 1, z + 3.51), (0.77, 1.26, 0.05), "222937", 5)
    for x, z, h in [(-4, -24, 14), (-1, -30, 18), (6, -13, 9)]:
        disk(m, x, 0, z, 0.62, h, "64534c", 2)
        for j in range(4):
            disk(m, x, h - 1 - j * 1.6, z, 0.636, 0.81, "b1a58d", 4)
        disk(m, x, h, z, 0.69, 0.14, "473733", 7)
    for j in range(6):
        x = -8 + j * 4.4
        m.box((x, 1.6, -7.21), (0.13, 3.8, 0.13), "564743", 4)
        m.box((x, 3.26, -7.21), (1.72, 0.1, 0.11), "403339")
        for k in (-0.6, 0.6):
            m.tube(
                [
                    (x + k, 3.32, -7.2),
                    (x + 2.2 + k, 2.88, -7.2),
                    (x + 4.4 + k, 3.32, -7.2),
                ],
                0.014,
                "281f25",
                0,
                5,
                9,
            )
    for j in range(700):
        x = r.uniform(-6, 6)
        z = r.uniform(-4, 1.32)
        h = r.uniform(0.09, 0.85)
        m.tube(
            [(x, 0, z), (x + 0.078, 0.68 * h, z - 0.023), (x + 0.25, h, z)],
            [0.014, 0.009, 0.001],
            r.choice(["95734a", "65472b", "9e8153", "453331"]),
            0,
            3,
        )
    for i in range(-59, 63):
        x = i * 0.124
        for k in (-1, 1):
            m.tube([(x, 0.032, 0), (x + 1.6 * k, 2.46, 0)], 0.005, "554845", 7, 5)
    for i in (-5.9, -3.1, -0.58, 2.5, 4.9):
        m.box((i, 1.24, 0.037), (0.091, 2.75, 0.083), "664136", 7)
    for y in [0.18, 2.43]:
        m.box((0, y, 0.024), (14, 0.063, 0.071), "603829", 7)
    m.box((0.57, 1.426, 0.058), (1.05, 0.72, 0.041), "4f2e21", 4, 0.019)
    m.panel((0.57, 1.426, 0.08), (1.032, 0, 0), (0, 0.705, 0), "ffffff", 19, 5)
    for x in [0.12, 1.02]:
        for y in [1.737, 1.125]:
            m.tube([(x, y, 0.078), (x, y, 0.092)], 0.016, "a1a1a0", 7)
    e.add("site", m)
    m = Mesh()
    m.box((0, -0.026, 0), (1.6, 0.05, 1.3), "2e2531", 8)
    m.box((0, 0.004, 0), (0.542, 0.01, 0.364), "133340", 1, 0.007)
    m.box((0.128, 0.017, 0), (0.237, 0.018, 0.331), "887556", 4, 0.002)
    card(m, 0.128, 0.0263, 0, 0.236, 0.33, 11)
    for z in (-0.108, -0.079, 0.079, 0.108):
        # binding
        m.tube(
            [
                (0.009 + 0.021 * cos(u), 0.017 + 0.026 * sin(u), z)
                for u in np.linspace(0, pi, 18)
            ],
            0.0024,
            "ddc197",
            3,
        )
    for x in [-0.26, 0.257]:
        m.box((x, 0.01, 0), (0.002, 0.003, 0.334), "c2a16a", 3)
    for j in (-1, 1):
        for z in (-0.107, 0.11):
            m.box(
                (0.128 + j * 0.086, 0.027, z),
                (0.028, 0.001, 0.019),
                "ac9369",
                7,
                0.001,
                rot=R(0, -j * 0.65 * np.sign(z)),
            )
    e.add("book", m)
    for i in range(3):
        m = Mesh()
        m.box((0.12, 0, 0), (0.224, 0.001, 0.317), "dfdacd", 4)
        card(m, 0.12, 0.00054, 0, 0.224, 0.316, 8 + i, 4)
        card(m, 0.12, -0.00054, 0, -0.224, 0.316, 8 + i, 4, "a99e8e")
        e.add("page" + str(i), m)

    def frame(f):
        if f < 1690:
            q = s(f, 1592, 1683)
            eye = lerp([-2.28, 1.23, 4.29], [0.97, 1.62, 2.518], q)
            tar = lerp([-2.79, 4, -12], [0.538, 1.247, 0], q)
            im = screen(
                e,
                {"site": tr()},
                eye,
                tar,
                57 - 6 * q,
                [-9, 7, -4],
                [2.12, 1.66, 1.24],
                f / 30,
                0.023,
                (0.56, 0.60, 0.69),
                tint=(0.68, 0.7, 0.76),
                roll=0.021 * q,
            )
            glow(im, 119 - 228 * q, 389, [62, 33, 12], 288)
            return im
        q = s(f, 1683, 1803)
        p = {"book": tr()}
        for i in range(3):
            u = s(f, 1694 + i * 18, 1715 + i * 18)
            p["page" + str(i)] = tr(
                [0, 0.035 - 0.002 * i + 0.004 * i * u, 0], [0, 0, pi * u]
            )
        eye = lerp([-0.186, 0.53, 0.284], [0.124, 0.548, 0.094], q)
        tar = lerp([0.076, 0.023, 0.012], [0.128, 0.018, 0.012], q)
        return screen(
            e,
            p,
            eye,
            tar,
            56 - 6 * q,
            [0.31, 0.47, -0.28],
            [0.31, 0.29, 0.26],
            f / 30,
            0.002,
            focus=[0.094, 0.04, 0],
            fill=(0.13, 0.14, 0.18),
            tint=(0.58, 0.61, 0.68),
            mode=0,
        )

    render(1600, 1800, frame, 0.49)


if __name__ == "__main__":
    site()
