"""Склейка ролика из кусков: KUSKI=папка python sborka.py выход.mp4 звук.wav  (или «план» вместо выхода).
Куски идут по порядку K; пересчитанные места — в Z или в ZAM="[(имя, начало, сдвиг)]", они перекрывают прежние кадры
(вместо секунды можно номер кадра ролика: ("i2", 1401, "кадр")).
С голосом (KARTA=karta.json) место куска берётся из карты времени, сдвиг не нужен."""
import sys, subprocess, math, os, json, cv2, numpy as np
V = os.environ.get("KUSKI", "kuski") + "/"
T = 1.18
K = [("a", 0, 4.15, 0), ("b", 4.15, 12.54, 0), ("c", 12.54, 19.635, 0), ("d", 19.635, 23.488, 0), ("e", 23.488, 30.308, 0), ("f", 30.308, 38.524, 0), ("g", 38.524, 42.897, 0), ("h", 42.897, 49.537, 0), ("i", 49.54, 61.585, 0),
     ("j", 87.63, 92.0, 26.045), ("k", 92.0, 97.93, 26.045), ("l", 97.93, 100.732, 26.045), ("m", 100.732, 103.184, 26.045), ("n", 103.184, 104.92, 26.045), ("o", 104.92, 109.113, 26.045), ("p", 109.113, 112.26, 26.045),
     ("q", 112.26, 117.68, 26.045), ("r", 117.68, 121.88, 26.045), ("s", 121.88, 127.30, 26.045), ("t", 127.30, 133.86, 26.045), ("u", 159.54, 162.93, 51.725)]
Z = eval(os.environ.get("ZAM", "[]"))
KT = json.load(open(os.environ["KARTA"]))["t"] if os.environ.get("KARTA") else None
n0 = lambda a, s: a if s == "кадр" else next(i for i, t in enumerate(KT) if t >= a - 0.02) if KT else math.ceil((a - s) / T * 30 - 1e-6)
def cnt(f):
    c = cv2.VideoCapture(V + f + ".mp4"); return int(c.get(cv2.CAP_PROP_FRAME_COUNT))
kto = {}
pos, plan = 0, []
for f, a, b, s in K:
    c = cnt(f)
    if n0(a, s) != pos: print("стык", f, "ждали", pos, "по времени", n0(a, s))
    for i in range(c): kto[pos + i] = (f, i)
    plan.append((f, pos, c)); pos += c
for f, a, s in Z:
    if not os.path.exists(V + f + ".mp4"): print("нет", f); continue
    a0, c = n0(a, s), cnt(f)
    for i in range(c): kto[a0 + i] = (f, i)
    print("замена", f, a0, a0 + c - 1)
print("кадров", pos)
if sys.argv[1] == "план":
    print(plan); sys.exit()
out, zv = sys.argv[1:3]
c = cv2.VideoCapture(V + "a.mp4")
w, h = (int(c.get(p)) for p in (cv2.CAP_PROP_FRAME_WIDTH, cv2.CAP_PROP_FRAME_HEIGHT))
e = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-i", zv, "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", os.environ.get("CRF", "18"), "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
cur, cap, idx = None, None, 0
for n in range(pos):
    f, i = kto[n]
    if f != cur or i < idx:
        cap, cur, idx = cv2.VideoCapture(V + f + ".mp4"), f, 0
    while idx < i: cap.grab(); idx += 1
    ok, im = cap.read(); idx += 1
    if not ok: print("пустой кадр", f, i); break
    e.stdin.write(np.ascontiguousarray(im).tobytes())
e.stdin.close(); e.wait()
