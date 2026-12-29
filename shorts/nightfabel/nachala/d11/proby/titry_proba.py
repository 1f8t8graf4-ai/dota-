"""Титры на немую пробу и склейка со звуком: слово загорается по времени из файла.
  python titry_proba.py видео.mp4 звук.wav выход.mp4 слова.json титры.txt
слова.json — [["слово", начало, конец], …]; титры.txt — строка на титр, « / » — перенос.
"""
import os, subprocess, sys
import cv2

v, z, o, sl, ti = [os.path.abspath(a) for a in sys.argv[1:6]]
os.environ["GOLOS"], os.environ["TITRY"] = sl, ti
os.environ.pop("NOCAP", None)
import schet

c = cv2.VideoCapture(v); w, h = int(c.get(3)), int(c.get(4))
f = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-i", z, "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-aac_pns", "0", "-aac_is", "0", "-movflags", "+faststart", "-shortest", o], stdin=subprocess.PIPE)
n = 0
while True:
    ok, im = c.read()
    if not ok: break
    f.stdin.write(schet.titry(im, n / 30).tobytes()); n += 1
f.stdin.close(); f.wait(); print(n, "кадров")
