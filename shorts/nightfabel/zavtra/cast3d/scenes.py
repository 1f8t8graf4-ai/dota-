"""Camera blocking for the cast test. Film frame numbers are at 30 Hz."""

from dolls import *
from movie import title, cues
import office as bank
from papers import flat, pen, put, cell
from hall import art


def caption(im, s, top=False):
    if s:
        mask, letter = title(s, top)
        region = im[:430] if top else im[-430:]
        region[:] = region * mask + letter
    return im


def sign(text, w=1024, h=256, sz=91, fg="#ffe4b2", bg="#121f32"):
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    d.rectangle((15, 15, w - 16, h - 16), outline="#a67a46", width=4)
    label(d, (w / 2, h / 2), text, sz, fg)
    return texture(im)


@lru_cache(None)
def streetset():
    o = Model()
    rand = random.Random(441)
    o.box((0, -3.61, 0), (130, 0.5, 70), "293345")
    o.box((0, 5, -11), (129, 16, 2), "473843")
    for j in range(-10, 14):
        x = j * 4.68
        o.box((x, 4, -9.6), (0.62, 14, 0.62), "283147", 0.08)
        for k in [-2.26, 3.54, 8.48]:
            o.box((x + 2.34, k, -9.57), (4.44, 0.37, 0.31), "856548", 0.04)
            for h in range(3):
                z = x + 1.031 + h * 1.319
                o.box(
                    (z, k + 2.52, -9.84),
                    (1.256, 4.24, 0.17),
                    rand.choice(["ce8053", "e5a060", "263951", "262f47", "996957"]),
                    0.038,
                    5.08,
                )
                o.box((z, k + 3.46, -9.68), (1.34, 0.067, 0.067), "171e30")
                o.box((z + 0.63, k + 2.72, -9.7), (0.086, 5.49, 0.14), "111625")
        if j % 2 == 0:
            o.cyl(x, 0.4, -6, 0.088, 7.77, "141827", 1)
            o.cyl(x, 4.21, -6, 0.192, 0.29, gold, 1)
            o.ball((x, 4.64, -6), 0.425, "ffbe67", 8)
            o.cyl(x, 5.02, -6, 0.378, 0.12, "2c2d38", 1)
        for q in range(3):
            o.ball((x + 0.73 + q * 1.32, 2.77, -9.24), 0.108, "ffaf53", 7)
    return o


@lru_cache(None)
def interior():
    o = Model()
    o.box((0, -2.14, 1.8), (13, 2.23, 1.02), "142037", 0.25)
    o.box((0, -1.052, 1.89), (12, 0.092, 0.68), "3d4d61", 0.038, 1)
    o.box((0, -1.219, 2.355), (13, 0.056, 0.06), "7992ad", 0.024, 1)
    o.box((0, -1.624, 2.357), (13, 0.38, 0.069), "102032", 0.034)
    o.box((0, -1.839, 2.364), (13, 0.031, 0.071), "a46a37", 0.014, 1)
    o.box((0, 3.76, 1.84), (11, 1.4, 1.07), "0f1521", 0.27)
    for s in [-1, 1]:
        o.box((s * 2.821, 1, 1.95), (0.58, 6.51, 1.07), "131724", 0.18, 0, rz(s * 0.13))
    return o


def rain(im, i):
    # Raindrops in window coordinates with a narrow moving specular edge.
    rng = random.Random(413)
    for j in range(121):
        x = int(rng.random() * W)
        y = int((rng.random() * 1330 + i * rng.uniform(0.25, 2.5)) % 1330)
        if 212 < x < 891 and 398 < y < 1150:
            continue
        r = rng.randrange(2, 7)
        cv2.ellipse(im, (x, y), (r, r + 2), 0, 5, 131, (96, 79, 63), 2, cv2.LINE_AA)
        cv2.ellipse(im, (x, y), (r, r + 2), 0, 190, 267, (213, 203, 177), 1, cv2.LINE_AA)
    return im


@lru_cache(None)
def phonemes():
    import subprocess

    data = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", here / "Take.flac", "-f", "f32le", "-ar", "48000", "-"]
    )
    amp = np.mean(np.frombuffer(data, "f").reshape(1800, 1600) ** 2, axis=1) ** 0.5
    return np.clip(np.convolve(amp, [0.21, 0.57, 0.22], "same") * 3.1, 0, 1)


def window(i):
    wall = streetset()
    u = ease(i, 0, 17)
    exit = ease(i, 49, 72)
    x = -0.15 + 0.52 * u - 0.72 * exit
    if i < 23:
        begin([x, 0.54, 8.47 - 1.07 * u], [0.016, 0.625, 0], 47, roll=0.03 * (1 - u))
    else:
        begin(
            [-1.85 + 1.31 * exit, 0.866, 7.44 + 0.655 * exit],
            [0.16, 0.692, 0.631],
            46,
            roll=-0.026,
        )
    draw(wall, (3.495, 0, 0))
    draw(interior(), (0, -0.077, 0), np.diag([1, 1.075, 1]))
    call = min(1, pulse(i, 9, 3.95) + 0.36 * pulse(i, 14, 1.73))
    actor(
        0,
        [0.11 - 0.192 * u - 0.49 * exit, 0.33 - 0.21 * u, -1.36 + 1.57 * u - 0.13 * exit],
        Y=-0.24 + 0.275 * u + 0.32 * exit,
        pitch=0.093 - 0.109 * u + 0.04 * sin(0.127 * i) + 0.071 * call,
        roll=0.035 - 0.086 * u,
        body=-0.126,
        lean=0.15 * u,
        blink=pulse(i, 27, 1.31),
        gaze=(0.019 - 0.018 * u + 0.055 * ease(i, 43, 48), 0.007 - 0.023 * exit),
        say=min(1.26, 0.07 + 0.82 * phonemes()[i] + 0.98 * call),
        smile=-0.36 - 0.34 * ease(i, 26, 47),
        brow=0.115 + 0.092 * call,
    )
    im = rain(finish(28, 6.37 + 2.48 * (1 - u) + 0.36 * exit), i)
    if i >= 61:
        target = bankplate(i + 7)
        x = int(1290 * (71 - i) / 10) - 146
        a = np.clip((np.arange(W) - x) / 154, 0, 1)[None, :, None]
        pillar = 1.0 - 0.94 * np.exp(-(((np.arange(W) - x - 77) / 112) ** 2))[None, :, None]
        im = ((im * (1 - a) + target * a) * pillar).astype("uint8")
    return caption(
        im, "МАКС!" if 3 <= i <= 19 else "ЭТО ТВОЙ|ЛУЧШИЙ ДРУГ." if 23 <= i < 61 else ""
    )


from movie import old as bankplate


@lru_cache(None)
def bar():
    o = Model()
    o.box((0, 0, -6.62), (31, 16, 1.1), "341e29")
    r = random.Random(14)
    for x in range(-8, 9, 4):
        o.box((x, 2, -5.7), (0.153, 13, 0.44), "804123", 0.039, 1)
        for j in range(-1, 4):
            y = j * 1.91 - 0.58
            if x < 8:
                o.box((x + 2, y, -5.17), (4.1, 0.19, 1.33), "854623", 0.062, 3)
                o.box((x + 2, y + 0.119, -5.46), (3.8, 0.079, 0.13), "ff9951", 0, 6.46)
                for k in range(10):
                    c = r.choice(["25645e", "7b3936", "934520", "b86b2a", "543032"])
                    h = r.uniform(0.634, 1.13)
                    z = x + 0.327 + 0.371 * k
                    o.cyl(z, y + 0.105 + h * 0.5, -4.91, 0.158, h, c, 1, 14)
                    o.cyl(z, y + 0.18 + h, -4.91, 0.062, 0.371, c, 1, 14)
                    o.cyl(z, y + h + 0.374, -4.91, 0.072, 0.089, gold, 1, 12)
                    o.cyl(z, y + 0.52, -4.91, 0.162, 0.26, "e6b07a", 0, 14)
    for x, y in [(-2.774, 3.048), (2.6, 2.653), (0.392, 4.57), (-4.3, 1.47)]:
        o.cyl(x, 5, -2.7, 0.023, 2 * (5 - y), gold, 1)
        o.cyl(x, y + 0.34, -2.7, 0.126, 0.29, gold, 1)
        o.ball((x, y, -2.7), 0.326, "ffcf87", 7, N=36)
    o.box((0, -2.4, 2.69), (17, 0.4, 5.75), "713d31", 0.135, 3)
    o.box((0, -1.761, 3.037), (2.73, 0.756, 0.152), "1c202b", 0.062, 0, rx(-0.24))
    o.panel((0, -1.733, 3.13), 2.65, 0.704, sign("МИША ВУДУ", sz=114), rx(-0.24), 5.24)
    o.box((0, -2.132, 3.06), (2.895, 0.12, 0.534), gold, 0.037, 1)
    for k in range(4):
        o.cyl(-1.716, -2.165 + k * 0.038, 2.13, 0.34, 0.036, "9e764e", 1)
    o.cyl(-1.716, -1.86, 2.13, 0.272, 0.452, "b45422", 1)
    for k in range(3):
        o.box(
            (-1.716 + 0.131 * cos(k * 2), -1.583, 2.13 + 0.12 * sin(k * 2)),
            (0.168, 0.163, 0.173),
            "fac789",
            0.027,
            1,
            ry(k * 0.8),
        )
    o.cyl(-1.716, -1.512, 2.13, 0.287, 0.022, "fff1c1", 1)
    return o


def pitch(i):
    b = bar()
    t = i - 825
    u = ease(t, 11, 45)
    v = ease(t, 48, 74)
    if t < 34:
        begin([2.46 - 0.032 * t, 0.97, 11.44 - 0.046 * t], [0, -0.303, 0.621], 49, roll=-0.014)
    else:
        begin(
            [-2.47 + 0.037 * (t - 34), 1.25 + 0.947 * v, 8.34 + 0.42 * v],
            [0, -0.417 - 0.967 * v, 0.53],
            53,
            roll=0.024,
        )
    draw(b)
    actor(
        1,
        [0, 0.019 + 0.036 * sin(t * 0.126), 0],
        1.02,
        Y=0.508 - 0.607 * u - 0.25 * v,
        pitch=-0.034 + 0.18 * u + 0.195 * v,
        roll=-0.094 + 0.122 * u,
        body=0.046,
        rest=True,
        gaze=(-0.029, 0.007 - 0.045 * v),
        blink=pulse(t, 34, 1.78),
        smile=0.85 - 1.2 * u + 0.975 * v,
        brow=0.026 - 0.049 * u + 0.054 * v,
    )
    im = finish(17, 10.77 - 0.047 * t if t < 34 else 7.84 + 0.19 * v)
    return caption(im, "А ЭТО МИША ВУДУ." if t < 34 else "ЕГО УЖЕ ТОШНИТ|ОТ НОЧНЫХ КЛУБОВ.")


def words(i):
    return next(row for t, row in reversed(cues) if t <= i)


def handset():
    o = Model()
    o.box((0, 0.086, 0), (1.064, 0.161, 2.117), "243244", 0.074, 1)
    screen = Image.new("RGB", (500, 1000), "#163c44")
    d = ImageDraw.Draw(screen)
    label(d, (250, 226), "МАКС", 120, "#ffffff")
    label(d, (250, 365), "На связи", 56, "#8ff5d0")
    d.ellipse((154, 662, 346, 858), "#bc342c")
    d.arc((189, 725, 311, 838), 197, 341, "#fff4d8", 23)
    o.panel((0, 0.169, 0), 0.99, 1.949, texture(screen), flat, 5.08)
    return o


speaker = handset()
# Narrow the high back and armrests for the seated miniature cast.
for vertices in bank.table.mesh:
    if (
        vertices[:, 1].max() < -0.083
        and vertices[:, 2].min() < -8.4
        and vertices[:, 1].min() > -1.1
    ):
        vertices[vertices[:, 2] < -5.8, 2] += 2.84
    if vertices[:, 1].max() > 0.4 and vertices[:, 2].mean() < -6:
        vertices[:, 0] *= 0.74
        vertices[:, 1] *= 0.948


def room(i, id, eye, target, lens=49, phone=False):
    begin(eye, target, lens)
    main["signedUntil"].value = 0
    draw(bank.city)
    draw(bank.table)
    draw(bank.lightfixture, (-4.3, 0, -1.34))
    if not phone:
        draw(bank.maxim if id != 3 else bank.boss, (0, 0.012, 2.88))
    draw(pen, (2.19, 0.166, 1.756), ry(1.37))
    if phone:
        draw(speaker, (0.068, 0.002, -2.83), ry(0.126))
        put("balance" if id == 0 else "half", -0.499, 0.822, 0.03)
    else:
        put("loan" if id == 3 else "office", 0, -0.52, -0.092)
    u = sin(i * 0.042)
    lift = ease(i, 464, 503) if id == 2 else ease(i, 522, 556)
    head_yaw = -0.392 + 0.53 * lift
    pitch = 0.315 - 0.296 * lift
    speaking = 0
    eyes = (0.018 * u, -0.042 * (1 - lift))
    happy = 0.48 * lift if id == 2 else -0.19
    brows = 0.011
    if phone:
        if id == 0:
            f = ease(i, 1311, 1340)
            up = ease(i, 1347, 1364)
            head_yaw = 0.211 - 0.34 * f + 0.42 * up
            pitch = 0.187 + 0.19 * f - 0.351 * up
            eyes = (0.02 - 0.056 * f, 0.009 - 0.047 * (1 - up))
            happy = -0.392
            brows = 0.106
            speaking = sum(
                pulse(i, x, w) * h
                for x, w, h in [
                    (1317, 2.5, 0.72),
                    (1323, 1.85, 0.26),
                    (1331, 2.5, 0.42),
                    (1337, 1.88, 0.59),
                    (1357, 3.8, 0.33),
                    (1365, 2.87, 0.47),
                    (1371, 2.4, 0.51),
                ]
            )
        else:
            head_yaw = -0.216 + 0.186 * ease(i, 1428, 1440)
            pitch = 0.22 - 0.262 * ease(i, 1431, 1451)
            happy = -0.178 + 0.828 * ease(i, 1436, 1466)
            eyes = (0.028, -0.033 + 0.042 * ease(i, 1432, 1442))
            brows = -0.041
    if i >= 1635:
        happy = -0.51
        pitch = 0.32 - 0.22 * ease(i, 1645, 1672)
        head_yaw = -0.08 - 0.346 * ease(i, 1645, 1663)
        brows = 0.093
        eyes = (-0.031, -0.042 + 0.06 * ease(i, 1645, 1653))
    actor(
        id,
        [0, 2.302 + 0.008 * u, -6.428],
        1.062,
        Y=head_yaw,
        roll=0.03 * u,
        pitch=pitch,
        rest=True,
        smile=happy,
        brow=brows,
        blink=sum(pulse(i, t, 1.36) for t in (483, 548, 1339, 1432)),
        say=(0.74 * phonemes()[i] + 0.19 * speaking if phone and id == 0 else 0),
        gaze=eyes,
    )
    return finish(4.5, np.linalg.norm(np.subtract(eye, [0, 3, -5.56])))


def office_cut(i):
    if i < 513:
        a = ease(i, 458, 512)
        im = room(i, 2, [-2.2 + 2.35 * a, 3.8, 10.43 - 0.78 * a], [0.03, 2.41, -5.8], 59)
    elif i < 566:
        a = ease(i, 513, 565)
        im = room(i, 3, [1.34 - 1.6 * a, 2.9, 10.06 + 0.88 * a], [0, 2.2, -4.73], 57)
    elif i < 616:
        a = ease(i, 566, 614)
        im = room(i, 2, [-2.55 + 0.72 * a, 3.4, 2.34 - 0.933 * a], [0, 3.18, -5.57], 45)
    else:
        a = ease(i, 616, 655)
        im = room(
            i, 3, [2.28 - a, 5.75 + 2.57 * a, 6.52], [0.06, 2.1 - 1.02 * a, -3.06 + 1.54 * a], 54
        )
    return caption(im, words(i), i < 616)


def reaction(i):
    if i < 1379:
        a = ease(i, 1310, 1378)
        if i < 1349:
            im = room(i, 0, [2.3 - 1.45 * a, 4.89, 5.64], [0, 2.293, -5.282], 52, True)
        else:
            im = room(
                i, 0, [-1.88 + 0.77 * a, 3.76, 1.535 - 0.4 * a], [0, 3.172, -5.412], 46, True
            )
    else:
        a = ease(i, 1425, 1466)
        im = room(i, 2, [2.01 - 1.22 * a, 3.42, 1.7 - 1.18 * a], [0, 3.365, -5.437], 45, True)
    return caption(im, words(i))
