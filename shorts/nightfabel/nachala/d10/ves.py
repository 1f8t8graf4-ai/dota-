"""Весь черновик 1:50 с новыми людьми одной командой: bash pusk.sh весь out.mp4 [папка для кусков]

Считает только места с людьми (два куска рядом, по два процесса), готовые куски берёт из папки, вставляет их в черновик
../d7/podpis-1-50-chernovik.mp4 и оставляет его звук. Чтобы пересчитать кусок, удали его файл. Полный просчёт — минут десять на четыре ядра.
"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

import cv2

D10 = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(os.environ["D9"], "..", "d7", "podpis-1-50-chernovik.mp4")
SD = 26.045  # общая шкала минус секунды черновика после 61,585
# имя, модуль, с, по (общая шкала), сдвиг
KUSKI = [
    ("shef", "kusok4p", 23.4889, 30.2978, 0),
    ("boss", "kusok3p", 38.4600, 40.9600, 0),
    ("misha", "kusok5p", 45.3000, 49.6000, 0),
    ("keis", "kusok5p", 54.7000, 61.6000, 0),
    ("sneg", "kusok6p", 87.6333, 89.6333, SD),
    ("znal", "kusok7p", 100.7333, 105.0000, SD),
    ("kreslo", "kusok8p", 107.2000, 108.1000, SD),
    ("sumka", "kusok8p", 113.0667, 114.6000, SD),
    ("nitka", "kusok8p", 117.7000, 121.8767, SD),
    ("zerkalo", "kusok9p", 129.2000, 133.7667, SD),
]
# черновик идёт по 12–15 к/с: на стыке в нём ещё держится старый человек, туда ставим первый кадр следующей сцены
STYK = {909: 910, 2875: 2877, 2876: 2877}


def chitat(f):
    c, L = cv2.VideoCapture(f), []
    while True:
        ok, im = c.read()
        if not ok:
            return L
        L.append(im)


def schitat(k):
    nm, mod, a, b, _ = k
    f = os.path.join(P, nm + ".mp4")
    if os.path.exists(f):
        return
    t = os.path.join(P, "_" + nm + ".mp4")
    r = subprocess.run(["bash", os.path.join(D10, "pusk.sh"), "черновик", mod, t, "0.5", "30", str(a), str(b), "2"], capture_output=True, text=True)
    if r.returncode or not os.path.exists(t):
        sys.exit(f"{nm}: {(r.stderr or r.stdout)[-600:]}")
    os.replace(t, f)
    print(nm, "посчитан", flush=True)


out = os.path.abspath(sys.argv[1])
P = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(out)[0] + "-kuski")
os.makedirs(P, exist_ok=True)
with ThreadPoolExecutor(2) as e:
    list(e.map(schitat, KUSKI))
K = chitat(D)
novye = set()
for nm, _, a, _, sd in KUSKI:
    j = round(round(a * 30) - sd * 30)
    for im in chitat(os.path.join(P, nm + ".mp4")):
        if j < len(K):
            K[j] = im
            novye.add(j)
        j += 1
for i, j in STYK.items():
    if i not in novye:
        K[i] = K[j]
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "540x960", "-r", "30", "-i", "-", "-i", D, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for im in K:
    p.stdin.write(im.tobytes())
p.stdin.close()
if p.wait():
    sys.exit("ffmpeg не собрал ролик")
print(out, len(K), "кадров")
