"""Титры на немую пробу по расчётному времени: python f99t.py сцена немое.mp4 звук.wav выход.mp4"""
import json, os, sys, cv2, subprocess
K = os.environ["K21"]; sc = sys.argv[1]
F = [  # (начало, конец, строка титра)
    (0.10, 1.75, "Твой лучший друг / мёртв."), (2.05, 3.55, "И он сидит / напротив тебя."),
    (3.80, 5.95, "Вчера он бежал / за твоей машиной,"), (6.20, 7.95, "а ты увозил его / триста тысяч"),
    (8.12, 8.60, "и орал:"), (8.62, 9.62, "«Это просто / бабки!"), (9.72, 10.75, "Получишь завтра!»"),
    (11.05, 12.05, "И вот завтра."), (12.30, 12.88, "Бабки есть."), (12.92, 13.45, "Друга нет."),
    (13.60, 15.10, "А он наклоняется / к тебе:"), (15.30, 16.65, "«Я потерял / единственного друга."), (16.75, 17.65, "Работу. Девушку."), (17.80, 18.72, "Я всё потерял»."),
    (18.98, 20.40, "«Я что, это / вслух сказал?»"), (20.72, 21.60, "«Это я сказал»."),
    (21.85, 23.00, "«Попробуй / что-нибудь новое."), (23.12, 24.00, "Всего один шаг."), (24.10, 24.75, "Крошечный»."), (24.85, 26.60, "И кладёт руку / тебе на колено."),
]
KON = float(sys.argv[5]) if len(sys.argv) > 5 else 99
F = [(a, min(b, KON - 0.05), s) for a, b, s in F if a < KON - 0.2]
W = []
for a, b, s in F:
    w = s.replace(" / ", " ").split(); L = [len(x) + 1.5 for x in w]; q = a
    for x, l in zip(w, L):
        d = (b - a) * l / sum(L); W.append((x, round(q, 3), round(q + d - 0.02, 3))); q += d
json.dump(W, open(f"{K}/{sc}-slova.json", "w"))
open(f"{K}/{sc}-titry.txt", "w").write("\n".join(f[2] for f in F) + "\n")
os.environ["GOLOS"], os.environ["TITRY"] = f"{K}/{sc}-slova.json", f"{K}/{sc}-titry.txt"
os.environ.pop("NOCAP", None)
import schet
c = cv2.VideoCapture(sys.argv[2]); w, h = int(c.get(3)), int(c.get(4))
f = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-i", sys.argv[3], "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", sys.argv[4]], stdin=subprocess.PIPE)
n = 0
while True:
    ok, im = c.read()
    if not ok: break
    t = n / 30
    f.stdin.write((schet.titry(im, t) if t > F[0][0] - 0.06 else im).tobytes()); n += 1
f.stdin.close(); f.wait(); print(sc, n, "кадров")
