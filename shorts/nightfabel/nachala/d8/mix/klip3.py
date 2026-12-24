"""4 с: шеф v3 в нашем кабинете говорит «Одобришь, и моё кресло твоё». Камера наезжает, фон медленнее стола.
Голоса нет: рот по слогам, слова загораются по времени слогов."""
import os, sys, subprocess, numpy as np
from math import exp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mix3
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, DUR = 1080, 1920, 30, 4.0
FONT = ImageFont.truetype(os.path.join(HERE, "..", "fonts", "Montserrat-ExtraBold.ttf"), 62)
SYL = [(.45, .55), (.70, .45), (.95, .35), (1.62, .3), (1.80, .45), (1.98, .55), (2.18, .42), (2.40, .35), (2.60, .4), (2.80, .6)]
LINES = [[("«Одобришь,", .45)], [("и", 1.62), ("моё", 1.80), ("кресло", 2.18), ("твоё»", 2.60)]]


def ss(a, b, t):
    x = min(1, max(0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


def face(t):
    o = sum(p * exp(-((t - (a + .09)) / .075) ** 2) for a, p in SYL)
    bl = max(exp(-((t - 1.45) / .05) ** 2), exp(-((t - 3.55) / .05) ** 2))
    sm = ss(2.0, 2.9, t)
    return dict(yaw=-.1 + .06 * ss(.4, 1.2, t) - .05 * ss(2.0, 3.0, t), gx=.15 * (1 - ss(1.5, 2.2, t)), gy=-.05,
                open=min(.8, o), blink=bl, angry=.45 * (1 - ss(1.6, 2.4, t)), press=.4 * (1 - ss(1.4, 1.8, t)),
                smirk=1.0 * sm, cock=.9 * ss(2.2, 2.9, t), sq_r=.35 * sm, roll=2 - 6 * sm,
                nod=.08 * exp(-((t - 2.75) / .18) ** 2) - .04 * exp(-((t - .8) / .2) ** 2))


def subs(rgb, t):
    if t < .35:
        return rgb
    p = Image.fromarray(rgb)
    d = ImageDraw.Draw(p)
    for li, line in enumerate(LINES):
        y = 1585 + li * 84
        x = W / 2 - d.textlength(" ".join(w for w, _ in line), font=FONT) / 2
        for w, a in line:
            on = t >= a
            d.text((x, y), w, font=FONT, fill=(255, 240, 210) if on else (165, 150, 135), stroke_width=7, stroke_fill=(24, 14, 12))
            x += d.textlength(w + " ", font=FONT)
    return np.asarray(p)


def main(out):
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        t = i / FPS
        k = ss(0, DUR, t)
        im = mix3.compose("shef", face(t), t=t, z=(1 + .05 * k, 1 + .12 * k, 540, 930))
        ff.stdin.write(subs(im, t).tobytes())
    ff.stdin.close()
    ff.wait()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(mix3.MP, "shef_v3_4s.mp4"))
