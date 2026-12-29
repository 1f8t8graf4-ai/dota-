"""Склейка черновика: python sbor13.py выход.mp4 папка_с_кусками [до какого куска]
Между сценами не голый стык, а переход: рывок взгляда, вспышка или наплыв."""
import sys, subprocess
import numpy as np, cv2

P = sys.argv[2]
# папка, от, до, переход К СЛЕДУЮЩЕМУ куску
K = [("F1", 0, 111, "vpravo"), ("Z2", 0, 72, "vniz"), ("S1", 0, 60, "vpravo"), ("R1", 0, 84, "svet"), ("U1", 0, 39, "naplyv"),
     ("G1", 0, 198, "vniz"), ("O1", 0, 54, "vverh"), ("G1", 198, 231, "vniz"), ("H1", 0, 162, None)]
K = K[: int(sys.argv[3])] if len(sys.argv) > 3 else K
W, H = 1080, 1920

def vverh(d, i):
    """На сколько точек поднять картинку, чтобы титр не лёг на предмет."""
    if d == "S1":
        return 96
    if d == "G1" and 39 <= i < 93:  # стакан на столе
        return 135
    if d == "G1" and 135 <= i < 168:  # стакан крупно
        return 290
    if d == "H1":  # рука ложится на колено
        k = min(1, max(0, (i - 96) / 26))
        return int(115 * k * k * (3 - 2 * k))
    return 0




def kadr(d, i):
    im = cv2.imread(f"{P}/{d}/{i:04d}.png")
    assert im is not None, (d, i)
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4)
    k = vverh(d, i)
    if k:  # низ достраивается отражением
        im = cv2.copyMakeBorder(im[k:], 0, k, 0, 0, cv2.BORDER_REFLECT)
    return im.astype("f4")


def ryvok(im, k, os_, zn):
    """k 0…1: сдвиг и смаз вдоль движения взгляда."""
    s = int(300 * k * k) * zn
    M = np.float32([[1, 0, -s if os_ == 1 else 0], [0, 1, -s if os_ == 0 else 0]])
    im = cv2.warpAffine(im, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    n = int(260 * k) | 1
    return cv2.blur(im, (n, 1) if os_ == 1 else (1, n), borderType=cv2.BORDER_REPLICATE)


f = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "unsharp=5:5:0.35,scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", sys.argv[1]], stdin=subprocess.PIPE)
RY = dict(vpravo=(1, 1), vniz=(0, 1), vverh=(0, -1))
t, nach = 0, []
for j, (d, a, b, pe) in enumerate(K):
    nach.append((d, round(t / 30, 2)))
    was = K[j - 1][3] if j else None
    for i in range(a, b):
        im = kadr(d, i)
        m, n = i - a, b - 1 - i
        if pe in RY and n < 3 and j < len(K) - 1:
            im = ryvok(im, (3 - n) / 3, *RY[pe])
        if was in RY and m < 4:
            os_, zn = RY[was]
            im = ryvok(im, (4 - m) / 4 * 0.9, os_, -zn)
        if pe == "svet" and n < 5 and j < len(K) - 1:
            q = ((5 - n) / 5) ** 2
            im = im + (np.array([150, 205, 255], "f4") - im * 0.2) * q
        if was == "svet" and m < 9:
            q = ((9 - m) / 9) ** 1.6
            im = im + (np.array([170, 215, 255], "f4") - im * 0.2) * q
        if was == "naplyv" and m < 8:
            pd, pa, pb, _ = K[j - 1]
            q = (m + 1) / 9
            im = kadr(pd, pb - 1) * (1 - q) + im * q
        f.stdin.write(np.clip(im, 0, 255).astype("u1").tobytes())
        t += 1
f.stdin.close(), f.wait()
print(t, round(t / 30, 2), nach)
