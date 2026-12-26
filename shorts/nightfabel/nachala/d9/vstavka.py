"""Вставить новые куски в черновик 1:50 с его звуком: vstavka.py выход.mp4 с по кусок.mp4 a [кусок a …]

с, по, a — секунды самого черновика (../d7/podpis-1-50-chernovik.mp4). DERZH=1 — подержать последний новый кадр ещё один:
в черновике следующая сцена начинается на кадр позже, иначе на стыке мелькнёт старый человек.
"""
import os, subprocess, sys
import cv2

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d7", "podpis-1-50-chernovik.mp4")
out, a0, b0, K = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4:]
F0, F1, N = int(round(a0 * 30)), int(round(b0 * 30)), {}
for f, a in zip(K[::2], K[1::2]):
    c, i = cv2.VideoCapture(f), int(round(float(a) * 30))
    while True:
        ok, im = c.read()
        if not ok:
            break
        N[i] = im
        i += 1
    for _ in range(int(os.environ.get("DERZH", 0))):
        N[i] = N[i - 1]
        i += 1
c = cv2.VideoCapture(D)
c.set(cv2.CAP_PROP_POS_FRAMES, F0)
W, H = 540, 960
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-ss", f"{F0 / 30:.4f}", "-t", f"{(F1 - F0) / 30:.4f}", "-i", D]
cmd += ["-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "15", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
ff, n = subprocess.Popen(cmd, stdin=subprocess.PIPE), 0
for i in range(F0, F1):
    ok, im = c.read()
    if i in N:
        im, n = N[i], n + 1
    if im.shape[:2] != (H, W):
        im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)
    ff.stdin.write(im.tobytes())
ff.stdin.close()
ff.wait()
print("кадров", F1 - F0, "новых", n)
