"""Чистовой ролик из кадров chist.py: python sbor12.py папка_кадров звук.wav выход.mp4 [мегабит/с]
Проверяет, что кадры идут подряд без дыр, и пишет H.264 в два прохода: 1080×1920, 30 к/с."""
import os, subprocess, sys

d, zv, out = sys.argv[1:4]
mb = float(sys.argv[4]) if len(sys.argv) > 4 else 3.7
n = sorted(int(f[:5]) for f in os.listdir(d) if f.endswith(".jpg") and len(f) == 9)
dyr = sorted(set(range(n[-1] + 1)) - set(n))
if dyr:
    sys.exit(f"нет кадров: {len(dyr)}, первые {dyr[:12]}")
v = ["-framerate", "30", "-start_number", "0", "-i", os.path.join(d, "%05d.jpg")]
f = ["-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-b:v", f"{mb}M",
     "-maxrate", f"{mb * 2.6}M", "-bufsize", f"{mb * 4}M", "-g", "60", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-passlogfile", out + ".pass"]
subprocess.run(["ffmpeg", "-y", "-v", "error", *v, *f, "-pass", "1", "-an", "-f", "null", "-"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", *v, "-i", zv, *f, "-pass", "2", "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "224k", "-aac_pns", "0", "-aac_is", "0", "-ar", "48000", "-movflags", "+faststart", "-shortest", out], check=True)
for e in ("-0.log", "-0.log.mbtree"):
    if os.path.exists(out + ".pass" + e):
        os.remove(out + ".pass" + e)
print(out, len(n), "кадров", round(os.path.getsize(out) / 1e6, 1), "МБ")
