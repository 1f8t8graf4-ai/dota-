"""Сборка пробы: кадры 720x1280 -> 1080x1920, цвет, титры по словам, звук.

python post.py папка_кадров звук.wav выход.mp4        весь ролик
python post.py папка_кадров кадр,кадр лист.jpg        отдельные кадры на проверку
FONTS — папка с Rubik[wght].ttf (OFL)
"""
import io, os, subprocess, sys
from multiprocessing import Pool
import cv2
import numpy as np
import skia

W, H, FPS, N = 1080, 1920, 30, 450
Y = 1441  # середина строки; низ букв вместе с обводкой не ниже 1500
WHITE, GOLD, INK = 0xFFFFFFFF, 0xFFFFD23C, 0xFF0D1220

# слова и секунды, когда они звучат; последнее число — когда строка уходит
LINES = [
    ([("ТЕБЯ", 0.00), ("УВОЛЯТ", 0.32)], 0.74),
    ([("ЗА", 0.74), ("ЭТУ", 0.92), ("ПОДПИСЬ", 1.16)], 1.80),
    ([("СМОТРИ", 1.84)], 2.08),
    ([("ВНИМАТЕЛЬНО", 2.08)], 3.02),
    ([("НА", 3.08), ("КАКОМ", 3.20)], 3.68),
    ([("ИЗ", 3.68), ("ЭТИХ", 3.84), ("УЧАСТКОВ", 4.08)], 4.70),
    ([("ТЫ", 4.70), ("БЫ", 4.94), ("НЕ", 5.08), ("СТАЛ", 5.24)], 5.50),
    ([("СТРОИТЬ", 5.50), ("ДОМ?", 6.04)], 6.74),
    ([("Я", 7.18), ("ДАЛ", 7.34), ("ТЕБЕ", 7.62)], 7.88),
    ([("ТРИ", 7.88), ("СЕКУНДЫ", 8.22)], 9.10),
    ([("А", 9.28), ("В", 9.48), ("БАНКЕ", 9.58)], 9.92),
    ([("У", 9.92), ("ТЕБЯ", 10.06), ("БЫЛО", 10.28)], 10.64),
    ([("НЕСКОЛЬКО", 10.64), ("НЕДЕЛЬ", 11.12)], 12.14),
    ([("И", 12.26), ("ЦЕЛЫЙ", 12.42)], 12.76),
    ([("КРЕДИТНЫЙ", 12.76), ("ОТДЕЛ", 13.42)], 13.94),
]


def face(weight=860):
    """Жирное начертание из переменного шрифта."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer

    f = instancer.instantiateVariableFont(TTFont(os.path.join(os.getenv("FONTS", "fonts"), "Rubik[wght].ttf")), {"wght": weight})
    b = io.BytesIO()
    f.save(b)
    return skia.Typeface.MakeFromData(skia.Data.MakeWithCopy(b.getvalue()))


FACE = face()


def line(words):
    """Размер, при котором строка влезает, и место каждого слова."""
    size = 98.0
    while True:
        f = skia.Font(FACE, size)
        f.setSubpixel(True)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        w = [f.measureText(x) for x, _ in words]
        gap = size * 0.40
        tot = sum(w) + gap * (len(w) - 1)
        if tot <= 920:
            break
        size -= 1
    x = (W - tot) / 2
    c = []
    for v in w:
        c.append(x + v / 2)
        x += v + gap
    return f, w, c


LAY = [line(ws) for ws, _ in LINES]


def captions(im, f):
    """im — BGR uint8; фраза видна целиком, звучащее слово жёлтое и чуть крупнее."""
    t = f / FPS + 1e-6
    k = next((i for i, (ws, e) in enumerate(LINES) if ws[0][1] - 0.02 <= t < e), None)
    if k is None:
        return im
    ws, end = LINES[k]
    font, wd, cx = LAY[k]
    a = np.zeros((300, W, 4), "u1")
    top = Y - 150
    sf = skia.Surface(a, colorType=skia.kBGRA_8888_ColorType)
    cv = sf.getCanvas()
    m = font.getMetrics()
    base = -m.fCapHeight / 2 if m.fCapHeight < 0 else m.fCapHeight / 2
    now = max(i for i, (_, s) in enumerate(ws) if s - 0.02 <= t)
    in_ = (0.80, 0.97, 1.0)[min(2, int((t - ws[0][1]) * FPS + 0.02))] if ws[0][1] > 0 else 1.0
    for step in ("shadow", "ink", "fill"):
        for i, (w, s) in enumerate(ws):
            n = (t - s) * FPS
            # строка появляется целиком, звучащее слово подпрыгивает
            z = 0 if n < 0 or i != now else 0.04 if n > 4 else (0.05, 0.09, 0.08, 0.05, 0.04)[int(n + 0.02)]
            if len(ws) > 1:  # длинное слово растёт меньше, чтобы не слипалось с соседним
                z = min(z, 14 / wd[i])
            z = in_ * (1 + z)
            cv.save()
            cv.translate(cx[i], 150)
            cv.scale(z, z)
            b = skia.TextBlob.MakeFromString(w, font)
            p = skia.Paint(AntiAlias=True)
            if step == "shadow":
                p.setColor(0xB0060912)
                p.setStyle(skia.Paint.kStrokeAndFill_Style)
                p.setStrokeWidth(20)
                p.setStrokeJoin(skia.Paint.kRound_Join)
                p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 11))
                cv.drawTextBlob(b, -wd[i] / 2, base + 8, p)
            elif step == "ink":
                p.setColor(INK)
                p.setStyle(skia.Paint.kStrokeAndFill_Style)
                p.setStrokeWidth(17)
                p.setStrokeJoin(skia.Paint.kRound_Join)
                cv.drawTextBlob(b, -wd[i] / 2, base, p)
            else:
                p.setColor(GOLD if i == now else WHITE)
                cv.drawTextBlob(b, -wd[i] / 2, base, p)
            cv.restore()
    sf.flushAndSubmit()
    q = a[..., 3:].astype("f4") / 255
    r = im[top : top + 300].astype("f4")
    im[top : top + 300] = np.clip(a[..., :3].astype("f4") * q + r * (1 - q) + 0.5, 0, 255).astype("u1")
    return im


def curve():
    x = np.linspace(0, 1, 256)
    y = x ** 0.90
    y = y + 0.045 * np.sin(2 * np.pi * (y - 0.5)) * 0.9
    return np.clip(y * 255 + 0.5, 0, 255).astype("u1")


LUT = curve()


def grade(im):
    """Чуть светлее и сочнее, мягкое свечение в светах."""
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4) if im.shape[1] != W else im
    b = cv2.GaussianBlur(im, (0, 0), 1.6)
    im = cv2.addWeighted(im, 1.45, b, -0.45, 0)
    im = cv2.LUT(im, LUT)
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype("f4")
    s = h[..., 1] / 255
    h[..., 1] = np.clip((s + 0.14 * s * (1 - s)) * 255, 0, 255)
    im = cv2.cvtColor(h.astype("u1"), cv2.COLOR_HSV2BGR)
    g = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA).astype("f4")
    g = np.clip(g - 175, 0, None) * 0.9
    g = cv2.resize(cv2.GaussianBlur(g, (0, 0), 7), (W, H), interpolation=cv2.INTER_LINEAR)
    x = im.astype("f4")
    return np.clip(255 - (255 - x) * (1 - g * 0.55 / 255) + 0.5, 0, 255).astype("u1")


def frame(d, f, text=True):
    p = f"{d}/{f:04d}.png"
    im = grade(cv2.imread(p))
    return captions(im, f) if text else im


def raw(f):
    return frame(sys.argv[1], f).tobytes()


if __name__ == "__main__":
    d, a, out = sys.argv[1:4]
    if not a.endswith(".wav"):
        I = [cv2.resize(frame(d, int(f)), (540, 960), interpolation=cv2.INTER_AREA) for f in a.split(",")]
        c = int(sys.argv[4]) if len(sys.argv) > 4 else len(I)
        I += [np.zeros_like(I[0])] * (-len(I) % c)
        cv2.imwrite(out, np.vstack([np.hstack(I[i : i + c]) for i in range(0, len(I), c)]), [1, 88])
        sys.exit()
    miss = [f for f in range(N) if not os.path.exists(f"{d}/{f:04d}.png")]
    assert not miss, f"нет кадров: {len(miss)}, первый {miss[0]}"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", a,
                          "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709",
                          "-c:a", "aac", "-b:a", "256k", "-t", str(N / FPS), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    cv2.setNumThreads(1)
    with Pool(os.cpu_count()) as pool:
        for b in pool.imap(raw, range(N), 4):
            p.stdin.write(b)
    p.stdin.close()
    sys.exit(p.wait())
