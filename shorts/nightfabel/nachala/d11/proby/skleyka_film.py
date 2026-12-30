"""Весь ролик одним куском: сцены 1–8 (полный размер), 9–26 (можно меньшим, растянутся до 1080×1920), титры и общий звук zvuk14.py.
  python skleyka_film.py куда папка_1-8 папка_9-26 [звук.wav …]
Титры ложатся по сценам отдельно и параллельно, готовое не пересчитывается; без звука — только подготовить то, что уже посчитано.
Слова и титры лежат рядом с этим файлом (sNN-slova.json, sNN-titry.txt)."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

o, A, B, *Z = sys.argv[1:]
P = os.path.dirname(os.path.abspath(__file__))
D = (("00", 473, A), ("04", 285, A), ("05", 264, A), ("06", 114, A), ("09", 156, B), ("10", 621, B), ("14", 225, B), ("16", 348, B), ("18", 231, B), ("20", 435, B), ("23", 480, B))
ff = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
FF = ["-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-r", "30"]
kadrov = lambda f: int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",") or 0)
tih = f"{o}/tishina.wav"
ff("-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "40", tih)


def scena(q):
    m, k, p = q
    i, f, t = f"{p}/s{m}.mp4", f"{o}/k{m}.mp4", f"{o}/t{m}.mp4"
    if not os.path.exists(i): return m, "нет картинки"
    if os.path.exists(t) and os.path.getmtime(t) > os.path.getmtime(i) and kadrov(t) == k: return m, "готово"
    ff("-i", i, "-vf", "scale=1080:1920:flags=lanczos,unsharp=5:5:0.35:5:5:0,setsar=1" if p == B else "setsar=1", *FF, f)
    subprocess.run([sys.executable, f"{P}/titry_s.py", f, tih, t, f"{P}/s{m}-slova.json", f"{P}/s{m}-titry.txt"], check=True, stdout=subprocess.DEVNULL)
    os.remove(f); n = kadrov(t)
    return m, "готово" if n == k else f"НЕ СОШЛОСЬ: {n} вместо {k}"


with ThreadPoolExecutor(int(os.environ.get("PR", 4))) as e:
    r = list(e.map(scena, D))
print(r)
if Z and all(s == "готово" for _, s in r):
    open(f"{o}/vse.txt", "w").write("".join(f"file t{m}.mp4\n" for m, _, _ in D))
    for z in Z:
        f = f"{o}/{os.path.splitext(os.path.basename(z))[0]}.mp4"
        ff("-f", "concat", "-safe", "0", "-i", f"{o}/vse.txt", "-i", z, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-aac_pns", "0", "-aac_is", "0", "-movflags", "+faststart", f)
        print(f, kadrov(f), "кадров", os.path.getsize(f) // 2 ** 20, "МБ")
