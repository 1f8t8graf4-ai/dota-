"""Рисованный моушен «Подпись», первые 15 секунд.

python run.py лист 3,17,40 лист.jpg [столбцов]        кадры на проверку, «смаз» вместо «лист» — как в ролике
python run.py видео выход.mp4 [звук.wav] [от до]      ролик 1080x1920, 30 к/с
python run.py замена был.mp4 стал.mp4 0-13 283-289    пересчитать только эти кадры готового ролика
POD — папка с рисунками рук (python hands.py), FONTS — папка со шрифтами (OFL)
"""
import os, subprocess, sys, time
from multiprocessing import Pool
from kit import *
import s1, s2, s3, s4

CUTS = [
    (0, 12, s1.write), (12, 21, s1.slam), (21, 54, s1.printed), (54, 90, s2.look), (90, 177, s2.plots), (177, 206, s3.ask),
    (206, 266, s3.count), (266, 283, s3.smash), (283, 364, s4.weeks), (364, 407, s4.dept), (407, 433, s4.folder), (433, 450, s1.close),
]
# (от, до, сколько кадра открыт затвор, подкадров): на рывках подкадров много, чтобы смаз не двоился
BLUR = [
    (0, 13, 0.18, 12), (13, 19, 0.45, 16), (26, 47, 0.4, 14), (47, 59, 0.45, 20), (68, 78, 0.4, 14), (83, 95, 0.45, 20), (105, 109, 0.45, 18), (117, 123, 0.5, 32),
    (141, 146, 0.45, 16), (147, 153, 0.5, 32), (174, 184, 0.5, 26), (185, 196, 0.45, 14), (201, 213, 0.45, 20), (235, 239, 0.45, 14), (246, 250, 0.45, 14), (256, 260, 0.45, 14),
    (269, 284, 0.45, 24), (284, 289, 0.45, 20), (289, 364, 0.34, 10), (407, 423, 0.45, 30), (424, 434, 0.45, 20), (434, 448, 0.3, 10),
]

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
TY = 1441  # середина строки
_L = {}


def lay(i):
    if i not in _L:
        ws, size = LINES[i][0], 98.0
        while True:
            fn = font(RUBIK(860), size)
            w = [fn.measureText(x) for x, _ in ws]
            gap = size * 0.36
            tot = sum(w) + gap * (len(w) - 1)
            if tot <= 940:
                break
            size -= 1
        x, cx = (W - tot) / 2, []
        for v in w:
            cx.append(x + v / 2)
            x += v + gap
        _L[i] = fn, w, cx
    return _L[i]


def titles(c, f):
    """Фраза видна целиком, звучащее слово жёлтое и подпрыгивает."""
    t = f / FPS + 1e-6
    k = next((i for i, (ws, e) in enumerate(LINES) if ws[0][1] - 0.02 <= t < e), None)
    if k is None:
        return
    ws = LINES[k][0]
    fn, wd, cx = lay(k)
    now = max(i for i, (_, s) in enumerate(ws) if s - 0.02 <= t)
    a = (0.72, 0.96, 1.05, 1.0)[min(3, int((t - ws[0][1]) * FPS + 0.02))] if ws[0][1] > 0 else 1.0
    m = fn.getMetrics()
    base = abs(m.fCapHeight) / 2
    c.save()
    c.translate(W / 2, TY)
    c.scale(a, a)
    c.translate(-W / 2, -TY)
    for st in ("sh", "ink", "fill"):
        for i, (w, s) in enumerate(ws):
            n = (t - s) * FPS
            z = 0 if n < 0 or i != now else (0.05, 0.10, 0.09, 0.06, 0.04)[min(4, int(n + 0.02))]
            z = 1 + (min(z, 16 / wd[i]) if len(ws) > 1 else z)
            dy = -10 * (z > 1.045)
            with at(c, cx[i], TY + dy, z):
                p = pt("0d1220", 0.75, 24, 11) if st == "sh" else pt("0d1220", 1, 18) if st == "ink" else pt("ffd23c" if i == now else "ffffff")
                if st != "fill":
                    p.setStyle(skia.Paint.kStrokeAndFill_Style)
                c.drawString(w, -wd[i] / 2, base + (8 if st == "sh" else 0), fn, p)
    c.restore()


def shot(f):
    for a, b, fn in CUTS:
        if a <= f < b:
            return fn


_S = {}


def draw(f, q):
    c = q.getCanvas()
    c.save()
    c.clear(C("101018"))
    shot(f)(c, float(f))
    c.restore()


def still(f, blur=0, open_=0.4, cap=True):
    """Кадр f; blur — сколько подкадров, open_ — какую долю кадра открыт затвор."""
    q = _S.setdefault("q", skia.Surface(W, H))
    if blur:
        s = np.zeros((H, W, 4), "u2")
        for i in range(blur):
            draw(f + open_ * i / blur, q)
            s += q.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
        im = ((s + blur // 2) // blur).astype("u1")
        im[..., 3] = 255
        q.getCanvas().drawImage(skia.Image.fromarray(im, colorType=skia.kBGRA_8888_ColorType, copy=True), 0, 0)
    else:
        draw(f, q)
    if cap:
        titles(q.getCanvas(), f)
    return q.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]


def half(f):
    return cv2.resize(still(f), (W // 2, H // 2), interpolation=cv2.INTER_AREA)


def full_(f):
    o, n = next(((o, n) for a, b, o, n in BLUR if a <= f < b), (0.4, 6))
    return np.ascontiguousarray(still(f, n, o)).tobytes()


def halfb(f):
    """Как в ролике, со смазом, в половину размера."""
    return cv2.resize(np.frombuffer(full_(int(f)), "u1").reshape(H, W, 3), (W // 2, H // 2), interpolation=cv2.INTER_AREA)


def cost(f):
    t = time.time()
    draw(f, _S.setdefault("q", skia.Surface(W, H)))
    draw(f + 0.1, _S["q"])
    t = time.time()
    for i in range(3):
        draw(f + 0.1 * i, _S["q"])
    return f, (time.time() - t) / 3


def video(out, wav=None, a=0, b=N):
    t = time.time()
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if wav:
        cmd += ["-ss", str(a / FPS), "-i", wav]
    cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    if wav:
        cmd += ["-c:a", "aac", "-b:a", "256k"]
    p = subprocess.Popen(cmd + ["-t", str((b - a) / FPS), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for i, fr in enumerate(pool.imap(full_, range(a, b), 3)):
            p.stdin.write(fr)
            if i % 60 == 59:
                print(i + 1, "кадров,", round(time.time() - t), "с", flush=True)
    p.stdin.close()
    assert p.wait() == 0
    print("готово", out, round(time.time() - t), "с")


def patch(src, out, *rs):
    """Пересчитать только куски готового ролика: замена был.mp4 стал.mp4 0-13 283-289."""
    t, n = time.time(), W * H * 3 // 2
    F = [f for r in rs for f in range(*map(int, r.split("-")))]
    raw = lambda px: ["-f", "rawvideo", "-pix_fmt", px, "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    ff = ["ffmpeg", "-v", "error", "-y"]
    with Pool(4) as pool:
        q = subprocess.run(ff + raw("bgr24") + ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-f", "rawvideo", "-"], input=b"".join(pool.imap(full_, F, 1)), stdout=subprocess.PIPE, check=True).stdout
    new = {f: q[i * n : (i + 1) * n] for i, f in enumerate(F)}
    a = subprocess.Popen(ff + ["-i", src, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
    b = subprocess.Popen(ff + raw("yuv420p") + ["-vf", "setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        old = a.stdout.read(n)
        b.stdin.write(new.get(f, old))
    b.stdin.close()
    assert a.wait() == 0 and b.wait() == 0
    print("готово", out, len(F), "кадров заново,", round(time.time() - t), "с")


if __name__ == "__main__":
    if sys.argv[1] == "замена":
        patch(*sys.argv[2:])
    elif sys.argv[1] == "видео":
        r = [int(x) for x in sys.argv[3:] if x.isdigit()]
        w = next((x for x in sys.argv[3:] if x.endswith(".wav")), None)
        video(sys.argv[2], w, *(r or [0, N]))
    else:
        F = [float(x) for x in sys.argv[2].split(",")]
        with Pool(4) as p:
            R = p.map(halfb if sys.argv[1] == "смаз" else half, F, 1)
        n = int(sys.argv[4]) if len(sys.argv) > 4 else len(R)
        R += [np.zeros_like(R[0])] * (-len(R) % n)
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack(R[i : i + n]) for i in range(0, len(R), n)]), [1, 90])
