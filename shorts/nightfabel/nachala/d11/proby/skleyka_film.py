"""Весь ролик одним куском: сцены 1–8 (полный размер) и 9–26 (можно меньшим, растянутся) + общий звук zvuk14.py + титры.
  python skleyka_film.py куда папка_1-8 папка_9-26 звук.wav      слова и титры лежат рядом с этим файлом (sNN-slova.json, sNN-titry.txt)"""
import json, os, subprocess, sys

o, A, B, Z = sys.argv[1:5]
P = os.path.dirname(os.path.abspath(__file__))
D = (("00", 473, A), ("04", 285, A), ("05", 264, A), ("06", 114, A), ("09", 156, B), ("10", 621, B), ("14", 225, B), ("16", 348, B), ("18", 231, B), ("20", 435, B), ("23", 480, B))
sl, ti, n = [], [], 0
ff = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
FF = ["-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-r", "30"]
for m, k, p in D:
    sl += [[w, round(a + n / 30, 3), round(b + n / 30, 3)] for w, a, b in json.load(open(f"{P}/s{m}-slova.json", encoding="utf8"))]
    ti += [q for q in open(f"{P}/s{m}-titry.txt", encoding="utf8").read().split("\n") if q.strip()]
    n += k
    f = f"{o}/k{m}.mp4"
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(f"{p}/s{m}.mp4"):
        ff("-i", f"{p}/s{m}.mp4", "-vf", "scale=1080:1920:flags=lanczos,unsharp=5:5:0.35:5:5:0,setsar=1" if p == B else "setsar=1", *FF, f)
json.dump(sl, open(f"{o}/slova.json", "w", encoding="utf8"), ensure_ascii=False), open(f"{o}/titry.txt", "w", encoding="utf8").write("\n".join(ti))
open(f"{o}/vse.txt", "w").write("".join(f"file k{m}.mp4\n" for m, _, _ in D))
ff("-f", "concat", "-safe", "0", "-i", f"{o}/vse.txt", "-c", "copy", f"{o}/nemoe.mp4")
subprocess.run([sys.executable, f"{P}/titry_s.py", f"{o}/nemoe.mp4", Z, f"{o}/film.mp4", f"{o}/slova.json", f"{o}/titry.txt"], check=True)
print(n, "кадров,", round(n / 30, 2), "с")
