"""Close-up acting study. Draw the existing bank and Voodoo cast at final resolution."""

import sys
from pathlib import Path
import subprocess as sp
import cv2 as cv
import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path[1:1] = [
    str(root / d) for d in ("finale", "facet", "pulse", "vault", "axis", "rush")
]
import people, lounge, suite
import design as D
from design import (
    E,
    hit,
    tr,
    pop,
    bg,
    out,
    glow,
    el,
    ln,
    path,
    rect,
    gr,
    tint,
    txt,
    cache,
)

cv.setNumThreads(1)
N = 72


def bank(k, u):
    chief = k == 1
    sign = 1 if chief else -1
    eye = np.array([sign * (0.39 - 0.25 * u), 1.44 - 0.073 * u, 1.42 - 0.13 * u])
    skyline = suite.city(chief)
    setting = suite.room(chief)
    if chief and not getattr(setting, "blinds", False):
        shades = D.Model()
        # Vertical wood slats on the left bay of the director's office.
        for j in range(13):
            x = -1.24 + 0.073 * j
            shades.box(
                (x, 1.64, -1.59), (0.067, 2.4, 0.015), "693d29", 0.002, 0.13, D.ry(0.71)
            )
            shades.box((x + 0.03, 1.64, -1.613), (0.004, 2.4, 0.003), "e79951", m=6)
        setting.blinds = shades
    D.begin(eye, [0.02 * sign, 1.22, 0.05], 34)
    D.draw(skyline)
    D.draw(setting)
    if chief:
        D.draw(setting.blinds)
    D.draw(
        suite.seat(chief), [0.15 * sign, -0.066, -0.235], D.ry(0.28 * sign - 0.16 * u)
    )
    im = D.finish(5, focus=1.35)
    return cv.GaussianBlur(im, (0, 0), 4)


def actor(k, i):
    u = E(i, 1, 69)
    acting.update(role=k, time=i)
    if k == 0:
        glance = E(i, 12, 19)
        turn = E(i, 14, 39)
        settle = E(i, 37, 63)
        tr(251 + 31 * turn, 395 - 20 * turn, 1.96 + 0.27 * u)
        people.costume(
            "max",
            i,
            4 - 7 * turn + 1.6 * settle,
            0.23 - 0.69 * turn,
            0.06 + 0.83 * settle,
            hit(i, 16, 2.1),
            -0.43 + 1.2 * glance - 0.19 * settle,
            0.06 + 0.23 * hit(i, 34, 6),
            0.2 * (1 - turn),
            False,
            0.58 * (1 - glance),
        )
        pop()
    elif k == 1:
        lift = E(i, 15, 37)
        tilt = E(i, 36, 65)
        tr(285 - 18 * tilt, 374 + 14 * tilt, 1.89 + 0.19 * u)
        people.costume(
            "chief",
            i + 87,
            1.6 - 4 * tilt,
            0.23 - 0.7 * lift,
            0,
            hit(i, 21, 2.15),
            0.02 - 0.87 * E(i, 17, 23),
            0.48 * hit(i, 39, 3) + 0.76 * hit(i, 45, 3.8) + 0.53 * hit(i, 56, 4.2),
            0.49 * tilt,
            False,
            0.87 * (1 - lift),
        )
        pop()
    else:
        t = 832 + i
        tr(267 - 11 * u, 369 + 13 * u, 1.47 + 0.159 * u)
        tr(-270, -297)
        lounge.misha(t, False, E(t, 866, 885))
        pop()
        pop()


def render(k, i):
    u = E(i, 0, N - 1)
    if k < 2:
        bg(bank(k, u))
    else:
        bg(bar(u))
    actor(k, i)
    return finish(k, i)


def strip(frames, w):
    return np.hstack(
        [
            cv.resize(f, (w, round(w * 16 / 9)), interpolation=cv.INTER_AREA)
            for f in frames
        ]
    )


def proof():
    im = strip([render(0, 51), render(1, 35), render(2, 34)], 392)
    cv.imwrite(str(cache / "heads.jpg"), im, [1, 97])


acting = {}
base_head = people.portrait
base_misha = lounge.portrait


def eyes(x, y, w, b, gaze, op, c, angle, high=0, age=False, down=0):
    """Iris is clipped to the moving lid. Asymmetric brows lead the head turn."""
    k, i = acting["role"], acting["time"]
    right = x > 0
    side = 1 if right else -1
    w *= 1.065 if k == 0 else 1.03
    h = (4.86 if k != 1 else 4.18) * op
    z = 2.28 * (1 - op)
    tr(x, y, 1, angle)
    people.wash(0, -5, 1.67 * w, 16, "5a2731", 0.62)
    people.wash(1, 5, 1.37 * w, 9, "723944", 0.34)
    corners = (
        (-w, z),
        (-0.49 * w, z - 1.42 * h, 0.36 * w, z - 1.55 * h, w, z - 0.12 * h),
    )
    eye = D.sk.Path()
    eye.moveTo(*corners[0])
    eye.cubicTo(*corners[1])
    eye.cubicTo(0.45 * w, z + 1.23 * h, -0.41 * w, z + 1.16 * h, -w, z)
    if op > 0.07:
        D.c.save()
        D.c.clipPath(eye, doAntiAlias=True)
        rect(-w, -10, 2 * w, 20, gr(0, -5, 0, 4, "875c56", "f2e4d3", "fff4d8"))
        p = gaze * w * 0.41 - 0.5 * side
        tr(p, -0.58 + 2.86 * down)
        r = 4.75 if k != 1 else 4.6
        el(0, 0, r, r + 0.12, "111827")
        el(
            0,
            0.15,
            r - 0.67,
            r - 0.59,
            gr(0, -3, 0, 4, "191b24", c, "b39a70" if k == 0 else "93b5bc"),
        )
        el(0, -0.52, 2.52, 2.86, "171520")
        el(1.69 if k == 1 else -1.73, -1.8, 1.0, 1.19, "fffbe9")
        el(2.4, 1.43, 0.43, 0.47, "bdfff9c3")
        pop()
        pop()
    ln("3c2330", 1.94, *corners)
    ln("a46a3934", 1.18, (-w + 1, z + 1), (0, z + 1.61 * h, w, z))
    ln("a4ffe2af", 1.12, (-w + 4, 6), (0, 8, w - 1, 2))
    ln("95643938", 1.14, (-w + 1, -2), (-2, -4 - 10 * op, w, -3))
    if age:
        ln("9573433f", 1.23, (-w, 5), (-1, 13, w + 2, 4))
    if k == 0:
        high += (3.4 if right else 0.6) * E(i, 30, 43) - 1.9 * hit(i, 11, 8)
    elif k == 1:
        high += 2.6 * hit(i, 30, 8) - (1.2 if right else 2.1) * E(i, 39, 55)
    else:
        high += 3.8 * hit(i, 32, 14) if right else -0.8
    tr(0, 1 - high, side, 0, 1)
    if k == 1:
        path(
            "604840",
            (-w - 2, -10),
            (-w, -16),
            (-1, -18),
            (w - 2, -14),
            (w + 6, -9),
            (w - 5, -12),
            (0, -13),
        )
        for j in range(9):
            ln(
                "aeccad92",
                0.68,
                (-w + 2.35 * j, -15),
                (-w + 3.4 + 2.35 * j, -17 + 0.028 * (j - 4) ** 2),
            )
    else:
        path(
            b,
            (-w - 2, -10),
            (-w, -16),
            (0.38 * w, -18),
            (w + 5, -12),
            (w + 6, -10),
            (0.46 * w, -13),
            (-w + 1, -9),
        )
        ln(tint(b, 0.5), 0.72, (-w, -17), (0.4 * w, -19, w + 2, -13))
    pop()
    pop()


def head(yaw, gaze, blink, smile, talk, chief, down=0):
    base_head(yaw, gaze, blink, smile, talk, chief, down)
    tr(0, 0, 1.135 if chief else 1, 0, 1.01 if chief else 1)
    # Amber from the window and reflected sky on the far edge.
    path(
        "33272b4a",
        (47, -8),
        (54, -18),
        (59, 0),
        (53, 30),
        (41, 51),
        (18, 72),
        (32, 46),
        (28, 33),
        (40, 22),
    )
    path("27ffdf94", (-55, 3), (-46, 16), (-22, 19), (-34, 28), (-54, 20))
    ln("a8ffcb82", 1.88, (-59, -11), (-60, 9, -56, 31, -53, 40))
    ln("776da6c2", 1.32, (59, 2), (56, 21, 51, 36))
    if chief:
        for j in range(3):
            ln("78553238", 1.1, (34, 24 + j * 3), (42, 23 + j * 3, 45, 19 + j * 3))
        glasses(yaw, down)
    else:
        ln(
            "70613832",
            1.35,
            (13 - 17 * yaw, 29),
            (22 - 17 * yaw, 32, 24 - 17 * yaw, 44 - 4 * smile),
        )
        ln("7fffb681", 1.6, (-49, 52), (-35, 64))
    pop()


def host(i, bow, deal):
    base_misha(i, bow, deal, grin=E(i, 849, 866) * (1 - E(i, 873, 899)))
    path(
        "31223249",
        (-53, -51),
        (-44, -19),
        (-47, 12),
        (-35, 31),
        (-38, 45),
        (-18, 70),
        (-42, 52),
        (-56, 16),
        (-57, -18),
    )
    path("27ffd38f", (15, 15), (41, 11), (31, 26))
    ln("a0ffcc83", 1.4, (58, 2), (56, 33, 45, 51))
    ln("a063bfd9", 1.46, (-59, 0), (-57, 27, -48, 42))


def bar(u):
    im = lounge.backbar()
    # Slow lateral track along the shelves.
    M = cv.getRotationMatrix2D((520, 406), -1.6 + 1.8 * u, 1.19 + 0.07 * u)
    M[0, 2] += 68 - 128 * u
    im = cv.warpAffine(im, M, (1080, 1920), borderMode=cv.BORDER_REFLECT_101)
    return cv.GaussianBlur(im, (0, 0), 6)


def finish(k, i):
    u = E(i, 0, N - 1)
    key = 0 if k == 0 else 540
    glow(key, 260 + 62 * u, 342, "ffd496", 0.17 if k != 2 else 0.21)
    glow(540 - key, 430, 310, "5187ce", 0.16)
    if k == 2:
        rect(0, 620, 540, 370, gr(0, 620, 0, 719, "00080d19", "080e19"))
    rect(
        0,
        570,
        540,
        392,
        gr(0, 570, 0, 924, "00080d19", "27091121", "d3070e1a", "fb080e19"),
    )
    name = ["Макс Андреев", "Кондратьев", "Миша"][k]
    role = ["КРЕДИТНЫЙ ОТДЕЛ", "ДИРЕКТОР БАНКА", "VOODOO"][k]
    txt(name.upper(), 270, 777, 48, "fff4de", 454)
    txt(role, 270, 832, 22, "ffd186", 400, f=1)
    return out()


people.portrait = head
lounge.portrait = host
people.lid = lounge.lid = eyes


def glasses(yaw, down):
    bridge = -5 - 14 * yaw
    for side in (-1, 1):
        cx = bridge + side * 25.8
        w = 20.6 + side * yaw * 2.7
        tr(cx, 4.1 + down * 1.6, 1, -1.7 * side)
        ln("573736", 2.5, (side * (w - 1), -7), (side * 60 - cx, -16 - down * 2))
        ln("edc488", 0.8, (side * (w - 1), -8), (side * 60 - cx, -17 - down * 2))
        rect(-w, -9, 2 * w, 23, "50522e29", 7, 1.9)
        rect(
            -w, -11, 2 * w, 23, gr(-w, -9, 4, 12, "59395172", "0b628da9", "36b4e5e3"), 7
        )
        rect(-w, -11, 2 * w, 23, "40313a", 7, 1.85)
        ln("e8c78b", 0.94, (-w + 4, -11.7), (w - 4, -11.7))
        ln("b9ebd6b3", 0.92, (-w + 4, 11.3), (w - 5, 11.3))
        streak = side * (11 - yaw * 9)
        ln("58fdfce8", 1.8, (streak - 3, 8), (streak + 3, -8))
        pop()
    x = bridge - 2.7 * yaw
    ln(
        "473130",
        2.15,
        (x - 5, 1.3 + 2 * down),
        (x, -1.8 + 2 * down, x + 5, 1.3 + 2 * down),
    )
    ln(
        "ffdc98",
        0.8,
        (x - 5, 0.4 + 2 * down),
        (x, -2.7 + 2 * down, x + 5, 0.4 + 2 * down),
    )


def sheet():
    for k in range(3):
        frames = [render(k, i) for i in [0, 14, 24, 34, 51, 70]]
        cv.imwrite(str(cache / f"cast{k}.jpg"), strip(frames, 202), [1, 96])


def movie():
    target = Path(__file__).with_name("Zavtra-Cast.mp4")
    cmd = (
        "ffmpeg -v error -y -f rawvideo -s 1080x1920 -r 30 -pix_fmt bgr24 -i - "
        "-an -filter_threads 2 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p "
        "-colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v h264_nvenc -preset p5 "
        "-rc vbr -cq 16 -b:v 5900k -maxrate 8500k -bufsize 10M -g 24 -movflags +faststart"
    ).split()
    portraits = []
    with sp.Popen(cmd + [target], stdin=sp.PIPE) as w:
        for k in range(3):
            for i in range(N):
                frame = render(k, i)
                if i == (51, 35, 34)[k]:
                    portraits.append(frame)
                w.stdin.write(frame.tobytes())
                if i % 18 == 0:
                    print(k, i, flush=True)
        w.stdin.close()
        if w.wait():
            raise RuntimeError("video")
    cv.imwrite(str(target.with_suffix(".jpg")), strip(portraits, 486), [1, 97])


if __name__ == "__main__":
    if "--movie" in sys.argv:
        movie()
    else:
        proof()
        sheet()
