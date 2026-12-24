"""Door 47, standalone timing test for the last two lines. No speech or music."""

from finish import count
import draw as d
from draw import (
    box,
    el,
    tr,
    back,
    grad,
    linear,
    glow,
    seg,
    line,
    text,
    clip,
    start,
    out,
    S,
    sin,
    cos,
    tmp,
    base,
    cv2,
    np,
    subprocess,
)


def hall(i):
    start()
    if i < 146:
        slide = S(i, 2, 43)
        drift = S(i, 7, 111)
        slit = S(i, 45, 113)
        tr(266 + 20 * drift, 446 + 39 * drift, 0.79 + 0.43 * drift)
        box(
            -400,
            -660,
            800,
            1250,
            linear(-280, 110, 310, -210, "0b1722", "242435", "4b3935"),
        )
        for x in range(-400, 401, 36):
            line(x, -660, x, 281, "30090915", 1.4)
        box(-420, 76, 860, 196, grad(76, 272, "172330", "15212b"))
        box(-420, 65, 860, 11, grad(65, 76, "936546", "301e1a", "181b22"))
        box(-420, 266, 860, 16, "0d141f")
        box(-420, 282, 860, 452, grad(282, 654, "384453", "0a1220"))
        for x in range(-400, 401, 80):
            line(x, 282, x * 2, 651, "182537", 1.7)
        for y in [299, 348, 428, 553]:
            line(-420, y, 420, y, "192331", 1.5)
        for s in (-1, 1):
            x = s * 246
            box(x - 15, -172, 30, 118, "171d27", 6)
            glow(x, -151, 146, 295, "fbaa55", 89)
            box(
                x - 9,
                -200,
                18,
                81,
                linear(x - 9, 0, x + 9, 0, "faad61", "fffadc", "ffe0a2"),
                6,
            )
            for y in [-196, -125]:
                box(x - 12, y, 24, 4, "5e4734")
            glow(x, -161, 46, 99, "ffd77a", 78)
            glow(x * 1.05, 387, 53, 151, "e99448", 53)
        box(-187, -376, 374, 662, "0c131d")
        box(-181, -369, 362, 655, linear(-181, 0, 180, 0, "704431", "352429", "955938"))
        box(-167, -356, 334, 642, "0d1016")
        box(
            -152,
            -344,
            304,
            629,
            linear(-100, -84, 165, -61, "4d7186", "d5e7ee", "84b1c6"),
        )
        for x in range(-141, 166, 45):
            box(x, -342, 4, 621, "6990a4")
        box(-145, 53, 309, 232, grad(53, 281, "405364", "8ea5b3"))
        edge = 146 - 163 * slit
        seg(
            linear(0, 283, 150, 510, "d8d0f1ff", "007ed3f1"),
            0,
            (edge, 284),
            (153, 284),
            (377, 609),
            (edge - 148 * slit, 609),
        )
        d.g.save()
        clip(-150, -342, 303, 626)
        for x, k in [(49, 1), (137, 0.9)]:
            x += 5 * sin(i / 30 + k * 4)
            el(x, -105 + 380 * k + 27 * (1 - k), 52, 5, "90202730")
            tr(x, -105 + 27 * (1 - k), k)
            el(0, 0, 26, 34, "253746")
            seg(
                grad(0, 362, "233748", "172230"),
                0,
                (-12, 23),
                (15, 21),
                (18, 30),
                (52, 38, 53, 48, 53, 79),
                (44, 191),
                (30, 192),
                (29, 363),
                (35, 372),
                (34, 380),
                (8, 380),
                (-1, 221),
                (-12, 380),
                (-41, 380),
                (-40, 371),
                (-34, 365),
                (-34, 191),
                (-45, 190),
                (-53, 65),
                (-53, 50, -41, 39, -17, 30),
            )
            back()
        d.g.restore()
        box(153, -349, 13, 631, "0d1016")
        tr(-150, -342, (edge + 150) / 300, 1 + 0.027 * slit)
        d.g.skew(0, -0.058 * slit)
        box(
            0,
            0,
            300,
            626,
            linear(0, -77, 350, 376, "2b2329", "52312c", "37252a", "1d1920"),
        )
        for z in range(72):
            x = (z * 81.74) % 300
            line(x, 4, x + 0.4, 619, "11bb8c65", 0.4 + (z % 3) * 0.18)
        for y, h in [(25, 264), (319, 276)]:
            box(23, y, 254, h, "22191c", 3, 4)
            box(28, y + 4, 244, h - 8, "775444", 2, 1.5)
        box(98, 138, 104, 67, "181a20", 4)
        box(
            98, 134, 104, 66, linear(98, 134, 202, 200, "9d7440", "ffdfa1", "7f4e27"), 4
        )
        box(102, 138, 96, 58, "191c21", 3)
        text("47", 150, 166, 40, "f6cf90", 600, sp=2)
        for x in [108, 192]:
            el(x, 167, 1.7, 1.7, "cb995b")
        for r, c in [(8, "110f18"), (6, "94684c"), (4, "0a0c11")]:
            el(150, 237, r, r, c)
        box(252, 322, 25, 90, "130f16", 4)
        box(253, 320, 23, 89, grad(320, 409, "795238", "d1a26d", "432d28"), 4)
        box(198, 349, 69, 13, "1a1519", 5)
        box(195, 344, 74, 12, grad(344, 356, "89582e", "ffdc99", "8d5432"), 5)
        el(265, 385, 4, 6, "211e21")
        back()
        box(edge, -343 - 17 * slit, 10, 627 + 17 * slit, "171523")
        line(edge + 10, -340 - 17 * slit, edge + 10, 282, "bccfce", 1.4)
        glow(129, -205, 48 + 188 * slit, 302, "b3e1ff", int(27 + 75 * slit))
        back()
        for side in (-1, 1):
            tr(270 + side * 313 * slide, 0, side, 1)
            box(
                -1,
                0,
                354,
                960,
                linear(0, 0, 315, 0, "0b111c", "253040", "131927", "080e16"),
            )
            box(0, 0, 6, 960, "090f16")
            line(7, 0, 7, 960, "616876", 1.6)
            glow(64, 342, 58, 385, "e5944e", 41)
            back()
        box(0, 515, 540, 445, grad(515, 941, "000a131e", "bc050c16", "070b13"))
        a = S(i, 9, 16) * (1 - S(i, 45, 51))
        text("ЗВОНИШЬ.", 270, 719, 32, "fff6e2", 790, op=a)
        a = S(i, 51, 59) * (1 - S(i, 103, 109))
        text("ТРУБКУ ОН", 270, 690, 31, "fff6e2", 790, op=a)
        text("НЕ БЕРЁТ.", 270, 732, 31, "fff6e2", 790, op=a)
    else:
        d.g.clear(d.col("04070b"))
        a = S(i, 146, 149) * (1 - S(i, 203, 219))
        text("И БОЛЬШЕ", 270, 446, 34, "fff6e2", 720, op=a)
        text("НЕ ВОЗЬМЁТ.", 270, 492, 34, "fff6e2", 720, op=a)
    return out()


def audio():
    rate = 48000
    y = np.zeros(222 * 1600)
    for onset, duration in [(0.29, 0.98), (2.87, 0.73)]:
        t = np.arange(round(rate * duration)) / rate
        tone = (
            0.17 * np.sin(2 * np.pi * 425 * t) * (1 + 0.07 * np.cos(2 * np.pi * 9 * t))
        )
        tone *= np.clip(t * 112, 0, 1) * np.clip((duration - t) * 500, 0, 1)
        j = round(rate * onset)
        y[j : j + len(t)] += tone
    t = np.arange(108 * 1600) / rate
    y[: len(t)] += 0.008 * np.sin(2 * np.pi * 57 * t) * np.sin(np.pi * t / 3.6) ** 2
    t = np.arange(rate * 2) / rate
    dry = (
        0.44 * np.sin(2 * np.pi * (56 * t - 0.69 * np.exp(-56 * t))) * np.exp(-8 * t)
        + 0.16 * np.sin(2 * np.pi * 125 * t) * np.exp(-31 * t)
        + 0.07 * np.random.default_rng(42).normal(size=len(t)) * np.exp(-145 * t)
    )
    j = 146 * 1600
    y[j : j + len(t)] = dry
    return y.astype("<f4")


if __name__ == "__main__":
    dest = base / "Door-47.mp4"
    sound = tmp / "end.f32"
    sound.write_bytes(audio().tobytes())
    cmd = (
        (
            "ffmpeg -v error -y -f rawvideo -s 720x1280 -r 30 -pix_fmt bgr24 -i - "
            "-f f32le -ar 48000 -ac 1 -i"
        ).split()
        + [str(sound)]
        + (
            "-filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p "
            "-colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 "
            "-preset veryfast -crf 16 -g 60 -threads 2 -c:a aac -b:a 128k -movflags +faststart"
        ).split()
    )
    with subprocess.Popen(cmd + [str(dest)], stdin=subprocess.PIPE) as w:
        for i in range(222):
            w.stdin.write(
                cv2.resize(hall(i), (720, 1280), interpolation=cv2.INTER_AREA).tobytes()
            )
    assert w.returncode == 0 and count(dest) == 222
