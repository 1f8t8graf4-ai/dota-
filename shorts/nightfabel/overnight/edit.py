from plates import *
import art as a
import street
import subprocess

w = int(os.getenv("WIDTH", "720"))
h = w * 16 // 9
scale = w / 540


@lru_cache(5)
def plate(i):
    return cv2.resize(
        cv2.imread(out + "/p%04d.jpg" % i)[:, :, ::-1],
        (w, h),
        interpolation=cv2.INTER_AREA,
    )


def read(i):
    return plate(i).copy()


def blur(im, r):
    if r < 0.25:
        return im
    if r >= 4:
        return cv2.resize(
            cv2.GaussianBlur(
                cv2.resize(im, (im.shape[1] // 4, im.shape[0] // 4)), (0, 0), r / 4
            ),
            (im.shape[1], im.shape[0]),
        )
    return cv2.GaussianBlur(im, (0, 0), r)


def glow(im, x, y, r, c, sy=1.0):
    x, y, r = round(x * scale), round(y * scale), round(r * scale)
    x1, x2 = max(0, x - r), min(w, x + r)
    y1, y2 = max(0, y - round(r * sy)), min(h, y + round(r * sy))
    if y2 <= y1 or x2 <= x1:
        return
    q = im[y1:y2, x1:x2]
    g = np.outer(
        np.exp(-4 * ((np.arange(y1, y2) - y) / (r * sy)) ** 2),
        np.exp(-4 * ((np.arange(x1, x2) - x) / r) ** 2),
    )
    q[:] = cv2.add(q, (g[:, :, None] * c).clip(0, 255).astype("uint8"))


def project(vp, x, y, z):
    p = vp @ A([x, y, z, 1])
    return (p[:2] / p[3] * [1, -1] + 1) * [270, 480]


def rain(t, amount=1, near=False):
    rng = np.random.default_rng(16)
    for i, (x, y, z) in enumerate(rng.random((int(237 * amount), 3))):
        x = (x * 650 - t * 73 * (z + 0.61)) % 651 - 70
        y = (y * 1161 + t * (717 + z * 876)) % 1161 - 101
        a.line(
            "a3cffa22" if i % 4 else "ffcd9533",
            (x, y),
            (x - 2 - z * 1.13, y + 15 * z + 14),
            0.51 + z * 0.84,
        )


def back(t):
    a.scene(read(694))
    for i in range(35):
        x, y = sin(i * 119) * 300 + 271 + 5 * sin(t), 443 + 174 * sin(i * 93)
        a.el(
            ["efaa58", "ad5750", "fee3a4", "90b6c0"][i % 4], x, y, 4 + i % 8, 5 + i % 8
        )
    a.line("ffb647", (0, 289), (540, 172), 11)
    a.line("eeb566", (0, 276), (540, 158), 4)
    return blur(a.result(), 13)


def window(t):
    u = t % 16
    late = t > 10
    im = back(t)
    a.scene(im)
    rain(t, 0.81)
    a.vadim(t, late)
    a.frame(t)
    a.hold(t)
    im = a.result()
    glow(im, 40 + 70 * sin(2 * t), 271, 288, [31, 15, 4])
    glow(im, 493, 152, 204, [32, 51, 69])
    return im


def club(im, t):
    vp = perspective(69) @ view(
        [0.41 * cos(2 * t), 1.51 + 0.65 * s(t, 0, 2.7), 5.83 - t * 2.09], [0, 1.9, -6]
    )
    a.scene(im)
    rng = np.random.default_rng(8)
    for i in range(32):
        z = -5.5 + i * 0.155
        x = rng.uniform(-2.2, 2.2)
        x1, y1 = project(vp, x, 0, z)
        y2 = project(vp, x, 1.68 + rng.random() * 0.18, z)[1]
        a.person(
            x1 + 11 * sin(4 * t + i),
            y1,
            y1 - y2,
            t * 6 + i,
            style=i % 4,
            party=i % 3 == 0,
        )
    for j in range(5):
        x = 21 + 123 * j
        d = sin(3 * t + j * 0.51) * 240
        a.p(
            (x, 40, x + d, 749, "ffe3894c" if j % 2 else "b2dbfc47", "eb6cc200"),
            [(x, 30), (x + d - 103, 684), (x + d + 104, 684)],
        )
    im = a.result()
    for i in range(5):
        glow(
            im,
            41 + 126 * i,
            104 + 26 * cos(i + t),
            102,
            [93, 51, 18] if i % 2 else [61, 30, 90],
        )
    glow(im, 266, 404, 279, [47, 9, 29])
    return im


def ruin(im, t):
    vp = perspective(69) @ view(
        [0.41 * cos(2 * t), 1.51 + 0.65 * s(t, 0, 2.7), 8.43 - t * 2.25], [0, 1.9, -6]
    )
    a.scene(im)
    for i, (x, z) in enumerate(
        [
            (-0.35, -4),
            (0.77, -3.3),
            (-1.07, -2.5),
            (-1.6, -2),
            (0.27, -1.23),
            (1.22, -0.31),
            (-1.7, 0.3),
            (-1.1, 0.97),
            (1.61, 1.94),
        ]
    ):
        z -= 0.44 * t if i == 4 else 0.06 * cos(i + t * 2.0)
        x += 0.073 * cos(t * 2 + i)
        x1, y1 = project(vp, x, 0, z)
        y2 = project(vp, x, 1.81 + 0.08 * sin(i * 6), z)[1]
        h1 = y1 - y2
        a.el("10131b7b", x1, y1, h1 * 0.28, h1 * 0.024)
        a.person(
            x1, y1, h1, t * 5.2, 0.83 if i == 4 else 0, i % 4, turn=sin(t + i) * 1.6
        )
        if i % 3 == 1:
            a.save(x1 + h1 * 0.14, y1 - h1 * 0.43, h1 / 185, 14)
            a.p("c1bba8", [(0, 0), (18, 0), (18, 28), (0, 28)])
            for j in range(3):
                a.line("504846", (3, 3 + j * 3), (14, 3 + j * 3), 0.68)
            a.pop()
    a.p(
        (43, 172, 184, 901, "b2dbfc50", "b2dbfc03"),
        [(0, 122), (203, 240), (516, 943), (229, 935)],
    )
    for i in range(160):
        a.el(
            "fef3cf6c",
            (sin(i * 333) * 281 + 270 + 25 * t) % 540,
            (i * 106 + t * 23) % 965,
            0.86,
            0.92,
        )
    im = a.result()
    glow(im, 248, 392, 254, [32, 40, 47])
    return im


def drive(im, t):
    parts, eye, at, f = street.setup(t)
    vp = perspective(f) @ view(eye, at)
    rev = t >= 23.26
    d = street.mileage(t - 20.1)
    a.scene(im)
    run = t - 20.1
    z = -0.82 - 2.36 * max(0, min(2.45, run - 0.29)) ** 1.25
    x = -1.24 + 0.31 * s(run, 0, 1.56)
    x1, y1 = project(vp, x, 0, z)
    y2 = project(vp, x, 1.81, z)[1]
    hh = y1 - y2
    active = s(run, 0.07, 0.69) * (1 - s(run, 2.36, 3.39))
    a.el("0b0c1991", x1, y1, 0.33 * hh, 0.043 * hh)
    a.person(x1, y1, hh, run * 13.4, active, 0, True, turn=active * 7, front=rev)
    rain(t)
    im = a.result()
    for j in range(-5, 6):
        for sign in (-1, 1):
            q = 11 * j - sign * 3.65
            if (q - eye[2]) * (1 if rev else -1) < 0.25:
                continue
            pt = project(vp, (-2 if sign < 0 else 6) - sign * 1.26, 5.219, q)
            r = min(165, 670 / abs(q - eye[2])) * (2 if rev else 1)
            glow(im, *pt, r, [133, 74, 19] if sign < 0 else [74, 93, 128])
            glow(im, *pt, r * 0.66, [29, 21, 8], 3.2)
    if not rev:
        for i in [-1, 1]:
            p = parts["hero"] @ A([0.644 * i, 0.76, 2.45, 1])
            x, y = project(vp, *p[:3])
            r = 95 / (1 + d * 0.14)
            glow(im, x, y, r, [166, 21, 9], 0.66)
            glow(im, x, y, r * 1.87, [108, 14, 9], 0.056)
            x, y = project(vp, 2.73 + 0.67 * i, 0.66, -24.6 + 7.13 * run)
            if run > 2.25:
                glow(im, x, y, 43 + 9 * run, A([127, 169, 195]) * s(run, 2.25, 2.7))
        return im
    # Reflect the street view laterally as seen in the glass.
    b = back(t)
    a.scene(b)
    a.rear(t)
    b = a.result()
    rw, rh = int(w * 0.92), int(w * 0.482)
    mi = cv2.resize(
        im[h // 2 - int(h * 0.193) : h // 2 + int(h * 0.193), ::-1], (rw, rh)
    )
    x = (w - rw) // 2
    y = int(h * 0.341)
    for margin, c in [
        (14, (18, 23, 29)),
        (10, (59, 65, 68)),
        (7, (4, 9, 12)),
        (1, (160, 155, 148)),
    ]:
        cv2.rectangle(
            b, (x - margin, y - margin), (x + rw + margin, y + rh + margin), c, -1
        )
    b[y : y + rh, x : x + rw] = mi
    return b


captions = [
    (0, 1.58, "ТЫ МЕНЯ|В ЭТО ВТЯНУЛ!", 1),
    (1.61, 4.14, "ЕГО ДЕНЬГИ|У ТЕБЯ ЗА СПИНОЙ.", 0),
    (4.22, 6.42, "ТЫ ПОЗВАЛ В ДОЛЮ|ЛУЧШЕГО ДРУГА.", 1),
    (6.45, 8.34, "ПО 300 000 $|НА КЛУБ МИШИ.", 0),
    (8.39, 9.72, "ВОТ ВАШ КЛУБ.", 0),
    (9.74, 11.52, "А ВОТ И ДРУГИЕ|«ВЛАДЕЛЬЦЫ».", 1),
    (11.57, 13.89, "ТЫ НАШЁЛ МИШУ|В ОТЕЛЕ.", 1),
    (13.94, 15.95, "И ЗАБРАЛ ДЕНЬГИ.", 0),
    (16, 17.42, "Я ВЛОЖИЛ ВСЁ!", 0),
    (17.43, 18.64, "ГДЕ МОИ ДЕНЬГИ?!", 0),
    (18.68, 20.09, "ТЫ МОГ ОТДАТЬ ИХ|ПРЯМО СЕЙЧАС.", 1),
    (20.27, 21.98, "НО РЕШИЛ|ПРОУЧИТЬ ДРУГА.", 1),
    (22.01, 23.41, "«ЗАВТРА, ВАДЯ.", -1),
    (23.54, 25.29, "ПОМУЧАЙСЯ».", 0),
    (25.98, 28.17, "УТРОМ ОН|НЕ БЕРЁТ ТРУБКУ.", 1),
    (28.48, 30, "И УЖЕ НЕ ВОЗЬМЁТ.", 0),
]


@lru_cache(None)
def title(tx, em):
    lines = tx.split("|")
    s0 = round(48 * scale)
    while max(font(s0, 1).getlength(i) for i in lines) > 0.856 * w:
        s0 -= 1
    img = Image.new("RGBA", (w, int(178 * scale)))
    d = ImageDraw.Draw(img)
    f = font(s0, 1)
    for j, txt in enumerate(lines):
        x = w * 0.5
        y = img.height * 0.5 + s0 * 1.094 * (j - 0.5 * (len(lines) - 1))
        d.text(
            (x, y + 3 * scale),
            txt,
            font=f,
            anchor="mm",
            fill="#040611",
            stroke_width=int(4 * scale),
            stroke_fill="#040611",
        )
        d.text(
            (x, y),
            txt,
            font=f,
            anchor="mm",
            fill="#ffc465" if j == em else "#fff8ec",
            stroke_width=int(2 * scale),
            stroke_fill="#080810",
        )
    return np.asarray(img)


def label(im, t):
    for start, end, tx, em in captions:
        if start <= t < end:
            q = title(tx, em)
            y = round(
                h * (0.735 if t < 25.8 else 0.775)
                - len(q) / 2
                + scale * 12 * (1 - s(t, start, start + 0.11))
            )
            a0 = im[y : y + len(q)]
            mask = q[:, :, 3:] / 255.0
            a0[:] = (a0 * (1 - mask) + q[:, :, :3] * mask).astype("uint8")
            break
    return im


def post(im, t):
    # glare downsampled at two scales and a printer-style contrast curve
    small = cv2.resize(im, (w // 5, h // 5), interpolation=cv2.INTER_AREA)
    bright = cv2.subtract(small, (127, 127, 127, 0))
    bloom = cv2.addWeighted(blur(bright, 2.4), 0.46, blur(bright, 8), 0.54, 0)
    im = cv2.addWeighted(im, 1, cv2.resize(bloom, (w, h)), 0.84, 0)
    im = cv2.LUT(im, lut)
    im = cv2.multiply(im, vin, dtype=cv2.CV_8U)
    grain = rng.integers(0, 10, (h, w), np.uint8)
    im = cv2.addWeighted(im, 1, cv2.cvtColor(grain, cv2.COLOR_GRAY2RGB), 0.68, -2.96)
    return im


def makegrade():
    global vin, lut, rng
    rng = np.random.default_rng(13)
    x, y = np.meshgrid(np.linspace(-1, 1, w), np.linspace(-1, 1, h))
    z = 1.055 - 0.132 * x * x - 0.246 * y * y - 0.22 * smooth(y, 0.16, 0.51)
    vin = np.repeat(z.astype("f")[:, :, None], 3, axis=2)
    lut = np.uint8(
        np.clip(
            np.interp(
                np.arange(256), [0, 16, 41, 97, 180, 255], [3, 12, 39, 109, 204, 251]
            ),
            0,
            255,
        )
    )


def smooth(x, l, r):
    q = np.clip((x - l) / (r - l), 0, 1)
    return q * q * (3 - 2 * q)


def render(i, subs=True):
    t = i / 30
    if i < 48 or 480 <= i < 560:
        im = window(t)
    elif 560 <= i < 603:
        a.scene(back(t))
        a.mirror(t)
        im = a.result()
    else:
        im = read(i if not 347 <= i < 392 else 347 + int((i - 347) * 69 / 44))
        if 48 <= i < 126 or 194 <= i < 251:
            im = cv2.LUT(
                im,
                np.uint8(
                    np.interp(np.arange(256), [0, 90, 166, 255], [0, 96, 148, 220])
                ),
            )
        if 126 <= i < 194:
            im = club(im, t - 4.2)
        if 251 <= i < 347:
            im = ruin(im, t - 8.35)
        if 603 <= i < 774:
            im = drive(im, t)
        if 48 <= i < 126:
            glow(im, 10 + 235 * (t - 1.6), 344, 249, [16, 9, 3])
        if 347 <= i < 392:
            glow(im, 279, 421, 266, [31, 12, 2])
        if 392 <= i < 417:
            a.scene(blur(read(421), 19))
            a.misha(t)
            im = a.result()
            glow(im, 1, 187, 361, [68, 34, 11])
        if 417 <= i < 480:
            im = cv2.convertScaleAbs(im, alpha=0.87)
        if i >= 774:
            im = cv2.convertScaleAbs(im, alpha=0.85)
        if 774 <= i:
            glow(im, 114, 80, 480, [27, 39, 56])
    for at in [
        1.6,
        4.2,
        6.45,
        8.35,
        11.55,
        13.067,
        13.9,
        16,
        18.667,
        20.1,
        23.267,
        25.8,
    ]:
        if abs(t - at) < 0.109:
            z = 1 - abs(t - at) / 0.109
            if at in [13.067, 25.8]:
                im = cv2.convertScaleAbs(im, alpha=1 - z * 0.32, beta=z * z * 182)
            elif at in [8.35, 16, 20.1]:
                im = cv2.convertScaleAbs(im, alpha=1 - 0.86 * z)
            else:
                im = cv2.blur(im, (int(z * z * 91 * scale) + 1, 3))
    im = post(im, t)
    if i >= 855:
        im = cv2.convertScaleAbs(im, alpha=1 - s(i, 855, 883))
    if subs:
        im = label(im, t)
    return im


if __name__ == "__main__":
    makegrade()
    if sys.argv[1] == "shots":
        for j, i in enumerate(sys.argv[2:]):
            Image.fromarray(render(int(i))).save("/tmp/key%02d.jpg" % j, quality=95)
    else:
        process = subprocess.Popen(
            [
                "ffmpeg",
                "-loglevel",
                "error",
                "-y",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "rgb24",
                "-s",
                f"{w}x{h}",
                "-r",
                "30",
                "-i",
                "-",
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-crf",
                "15",
                "-pix_fmt",
                "yuv420p",
                "-threads",
                "2",
                "-movflags",
                "+faststart",
                sys.argv[1],
            ],
            stdin=subprocess.PIPE,
        )
        start = time.time()
        for i in range(900):
            process.stdin.write(render(i, "clean" not in sys.argv).tobytes())
            if i % 100 == 0:
                print(i, time.time() - start, flush=True)
        process.stdin.close()
        assert process.wait() == 0
