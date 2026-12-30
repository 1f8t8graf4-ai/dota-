"""Сцены 1–8 одним куском: картинка, звук, слова и титры четырёх частей подряд."""
import json, subprocess, sys

o, P = sys.argv[1:3]
D = (("00", 473), ("04", 285), ("05", 264), ("06", 114))
sl, ti, n = [], [], 0
for m, k in D:
    sl += [[w, round(a + n / 30, 3), round(b + n / 30, 3)] for w, a, b in json.load(open(f"{P}/s{m}-slova.json", encoding="utf8"))]
    ti += [q for q in open(f"{P}/s{m}-titry.txt", encoding="utf8").read().split("\n") if q.strip()]
    n += k
json.dump(sl, open(f"{o}/slova.json", "w", encoding="utf8"), ensure_ascii=False), open(f"{o}/titry.txt", "w", encoding="utf8").write("\n".join(ti))
open(f"{o}/vse.txt", "w").write("".join(f"file s{m}.mp4\n" for m, _ in D))
r = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
r("-f", "concat", "-safe", "0", "-i", f"{o}/vse.txt", "-c", "copy", f"{o}/nemoe.mp4")
f = "".join(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=0:{k / 30:.5f},asetpts=N/SR/TB,afade=t=in:d=0.004,afade=t=out:st={k / 30 - 0.004:.5f}:d=0.004[a{i}];" for i, (_, k) in enumerate(D)) + "".join(f"[a{i}]" for i in range(4)) + "concat=n=4:v=0:a=1,volume=2dB,aresample=192000,alimiter=limit=0.5:attack=2:release=60:level=false,aresample=48000"
r(*sum((["-i", f"{o}/zvuk{m}.wav"] for m, _ in D), []), "-filter_complex", f, f"{o}/zvuk.wav")
subprocess.run([sys.executable, f"{P}/titry_proba.py", f"{o}/nemoe.mp4", f"{o}/zvuk.wav", f"{o}/proba.mp4", f"{o}/slova.json", f"{o}/titry.txt"], check=True)
