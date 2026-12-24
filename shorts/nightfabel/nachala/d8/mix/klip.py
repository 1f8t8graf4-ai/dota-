"""4 с: 2D-шеф в 3D-кабинете говорит «Одобришь, и моё кресло твоё». Камера наезжает, фон и стол — с параллаксом."""
import os, sys, subprocess, numpy as np, cv2, skia
from math import sin, exp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lyudi2d as L2
import body
from figure import m, tr, pop
from cam import MID
from mix import stage, MP
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, DUR = 1080, 1920, 30, 4.0
FONT = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "Montserrat-ExtraBold.ttf"), 62)
def img(p, alpha=False):
    a = cv2.imread(os.path.join(MP, p), cv2.IMREAD_UNCHANGED)
    a = cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA if alpha else cv2.COLOR_BGR2RGBA)
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
BG, FG = img("kab1080_bg.png"), img("kab1080_fg.png", True)
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear)
# слоги: (начало, пик раскрытия рта)
SYL = [(.45, .55), (.70, .45), (.95, .35), (1.62, .3), (1.80, .45), (1.98, .55), (2.18, .42), (2.40, .35), (2.60, .4), (2.80, .6)]
WORDS = [("«Одобришь,", .45), ("и", 1.62), ("моё", 1.80), ("кресло", 2.18), ("твоё»", 2.60)]
def ss(a, b, t):
    x = min(1, max(0, (t - a) / (b - a)));return x * x * (3 - 2 * x)
def face(t):
    o = sum(p * exp(-((t - (a + .09)) / .075) ** 2) for a, p in SYL)
    bl = max(exp(-((t - 1.45) / .05) ** 2), exp(-((t - 3.55) / .05) ** 2))
    sm = ss(1.9, 2.8, t)
    return dict(yaw=-.1 + .06 * ss(.4, 1.2, t) - .04 * ss(2.0, 3.0, t), gx=.12 * (1 - ss(1.5, 2.2, t)), gy=-.05,
                open=min(.75, o), blink=bl, angry=.35 * (1 - ss(1.6, 2.4, t)), smirk=.85 * sm, cock=.6 * ss(2.2, 2.8, t),
                squint=.2 * sm, nod=.1 * exp(-((t - 2.75) / .18) ** 2) - .04 * exp(-((t - .8) / .2) ** 2))
def zoomed(z, cx, cy):
    c = m.v.c; c.save(); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)
LINES = [[("«Одобришь,", .45)], [("и", 1.62), ("моё", 1.80), ("кресло", 2.18), ("твоё»", 2.60)]]
def subs(rgb, t):
    if t < .35: return rgb
    p = Image.fromarray(rgb); d = ImageDraw.Draw(p)
    for li, line in enumerate(LINES):
        y = 1585 + li * 84
        x = W / 2 - d.textlength(" ".join(w for w, _ in line), font=FONT) / 2
        for w, a in line:
            on = t >= a
            d.text((x, y), w, font=FONT, fill=(255, 240, 210) if on else (165, 150, 135), stroke_width=7, stroke_fill=(24, 14, 12))
            x += d.textlength(w + " ", font=FONT)
    return np.asarray(p)
def main(out):
    hx, hy, _ = MID((0, 1.28, 1.29)); s = 1.05
    ox, oy = hx + 4 * s, hy - 4 * s
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        t = i / FPS; k = ss(0, DUR, t)
        zb, zp = 1 + .05 * k, 1 + .12 * k
        stage(np.zeros((H, W, 3), np.uint8))
        c = m.v.c
        zoomed(zb, 540, 930); c.drawImage(BG, 0, 0, SAMP); c.restore()
        st = face(t)
        zoomed(zp, 540, 930); tr(ox, oy, s); body.sit_boss(t, st, "f3c08a", "ff8a4a"); pop(); c.restore()
        zoomed(zp, 540, 930); c.drawImage(FG, 0, 0, SAMP); c.restore()
        zoomed(zp, 540, 930); tr(ox, oy, s); body.sit_boss(t, st, "f3c08a", "ff8a4a", only_hands=True); pop(); c.restore()
        rgb = np.ascontiguousarray(m.v.C.b[:, :, :3])
        ff.stdin.write(subs(rgb, t).tobytes())
    ff.stdin.close(); ff.wait()
if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(MP, "shef_mix_4s.mp4"))
