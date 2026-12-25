"""Кадры → сглаживание краёв (smooth.cpp ChatGPT) → субтитры как в образце NightFabel-AB → звук синтезом → mp4.
python post2.py <папка кадров> <выход.mp4> <Oswald-Bold.ttf>"""
import sys, subprocess, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SEQ, OUT, FONTP = sys.argv[1:4]
W, H, FPS, N = 1080, 1920, 30, 120
YEL, WHT = (247, 190, 58), (255, 255, 255)
FONT = ImageFont.truetype(FONTP, 108)
CY = 1510  # середина строки по высоте: ниже папки на плане Б
# (кадр начала, кадр конца, [(слово, жёлтое?)])
CAPS = [(8, 58, [("ОДОБРИШЬ,", True)]), (60, 95, [("И", False), ("МОЁ", False), ("КРЕСЛО", True)]), (95, 121, [("ТВОЁ.", True)])]
def plate(words):
    d = ImageDraw.Draw(Image.new("L", (8, 8)))
    sp = d.textlength(" ", font=FONT)
    widths = [d.textlength(w, font=FONT) for w, _ in words]
    tw = int(sum(widths) + sp * (len(words) - 1)) + 80
    th = 200
    txt = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); dt = ImageDraw.Draw(txt)
    sh = Image.new("L", (tw, th), 0); ds = ImageDraw.Draw(sh)
    x = 40
    for (w, y), wd in zip(words, widths):
        dt.text((x, th // 2), w, font=FONT, fill=YEL if y else WHT, anchor="lm", stroke_width=3, stroke_fill=(30, 22, 18))
        ds.text((x, th // 2 + 5), w, font=FONT, fill=255, anchor="lm", stroke_width=6)
        x += wd + sp
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    out = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    out.paste((10, 8, 8, 255), (0, 0), sh.point(lambda v: int(v * .62)))
    out.alpha_composite(txt)
    return out
PL = [(a, b, plate(ws)) for a, b, ws in CAPS]
def caption(im, f):
    for a, b, p in PL:
        if a <= f < b:
            k = min(1, (f - a) / 4)
            s = 1.1 - .1 * (1 - (1 - k) ** 3)
            q = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
            if k < 1:
                al = q.split()[3].point(lambda v: int(v * min(1, (f - a + 1) / 3)))
                q.putalpha(al)
            im.alpha_composite(q, (W // 2 - q.width // 2, CY - q.height // 2))
    return im
# звук: тишина кабинета, ладонь ложится на папку, папка едет по сукну и встаёт
sr = 48000; L = int(N / FPS * sr); rng = np.random.default_rng(3); au = np.zeros(L)
def lp(x, k):
    y = np.zeros_like(x); a = 0.0
    for i in range(len(x)):
        a += k * (x[i] - a); y[i] = a
    return y
au += lp(rng.standard_normal(L), 0.01) * 0.018
at = lambda f: int(f / FPS * sr)
n = at(53) - at(31); sl = rng.standard_normal(n); sl = lp(sl, 0.08) - lp(sl, 0.01)
au[at(31):at(53)] += sl * np.minimum(1, np.linspace(0, 6, n)) * np.exp(-np.linspace(0, 3.2, n)) * 0.9
def thump(f, g, fr):
    m = int(0.12 * sr); t = np.arange(m) / sr
    au[at(f):at(f) + m] += g * np.sin(2 * np.pi * fr * t * (1 - 0.4 * t / 0.12)) * np.exp(-t * 40)
thump(24, 0.35, 140); thump(52, 0.5, 90)
au = au / max(1e-6, np.abs(au).max()) * 0.6
with wave.open(OUT + ".wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((au * 32767).astype(np.int16).tobytes())
src = subprocess.Popen(["ffmpeg", "-v", "error", "-framerate", str(FPS), "-start_number", "1", "-i", SEQ + "/%03d.png", "-frames:v", str(N), "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
sm = subprocess.Popen(["./smooth", str(W), str(H)], stdin=src.stdout, stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", OUT + ".wav",
                        "-vf", "scale=iw:ih:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-profile:v", "high",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
fs = W * H * 3
for f in range(1, N + 1):
    buf = sm.stdout.read(fs)
    if len(buf) < fs: raise SystemExit(f"кадр {f}: нет данных")
    im = Image.frombuffer("RGB", (W, H), buf).convert("RGBA")
    enc.stdin.write(np.asarray(caption(im, f).convert("RGB")).tobytes())
    if f in (20, 70, 105): caption(Image.frombuffer("RGB", (W, H), buf).convert("RGBA"), f).convert("RGB").save(OUT[:-4] + f"_k{f}.png")
enc.stdin.close(); enc.wait(); print("готово", OUT)
