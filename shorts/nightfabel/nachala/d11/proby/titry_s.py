"""Титры и склейка со звуком, перед титрами светлое мягко прижато: выше 165 кривая гнётся, белая бумага и деньги выходят около 220 вместо 250.
Экран телефона у Андрея в HDR и сам добавляет яркости. Кожа (165–172) почти не меняется.
  python titry_s.py видео.mp4 звук.wav выход.mp4 слова.json титры.txt
слова.json — [["слово", начало, конец], …]; титры.txt — строка на титр, « / » — перенос.
"""
import os, subprocess, sys
import cv2
import numpy as np

v, z, o, sl, ti = [os.path.abspath(a) for a in sys.argv[1:6]]
os.environ["GOLOS"], os.environ["TITRY"] = sl, ti
os.environ.pop("NOCAP", None)
import schet

m_ = np.arange(256, dtype="f4")
KR = np.where(m_ > 165, (165 + 74 * (1 - np.exp(-(m_ - 165) / 74))) / np.maximum(m_, 1), 1.0).astype("f4")


def myagko(im):
    """Множитель берётся по самому яркому каналу, поэтому цвет не уходит."""
    return np.clip(im * KR[im.max(2)][..., None] + 0.5, 0, 255).astype("u1")


c = cv2.VideoCapture(v); w, h = int(c.get(3)), int(c.get(4))
f = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-i", z, "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-aac_pns", "0", "-aac_is", "0", "-movflags", "+faststart", "-shortest", o], stdin=subprocess.PIPE)
n = 0
while True:
    ok, im = c.read()
    if not ok: break
    f.stdin.write(schet.titry(myagko(im), n / 30).tobytes()); n += 1
f.stdin.close(); f.wait(); print(n, "кадров")
