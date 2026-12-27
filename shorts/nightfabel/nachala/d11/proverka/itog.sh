#!/bin/bash
# itog.sh ролик.mp4 — последний прогон готового файла: потоки, длина, чёрные и застывшие места, громкость, метки, сверка цвета с кадрами F
f="$1"; D=$(cd "$(dirname "$0")"; pwd)
ls -l --block-size=K "$f" | awk '{print "размер", $5}'
ffprobe -v error -show_entries stream=index,codec_name,profile,width,height,r_frame_rate,nb_frames,duration,pix_fmt,color_range,color_space,color_primaries,color_transfer,bit_rate,sample_rate,channels -show_entries format=duration,bit_rate -show_entries format_tags -show_entries stream_tags -of compact=p=0:nk=0 "$f"
ffmpeg -v info -i "$f" -an -vf "scale=270:480,blackdetect=d=0.03:pix_th=0.05,freezedetect=n=0.0006:d=0.17" -f null - 2>&1 | grep -E "black_start|freeze_(start|duration)" | sed 's/.*\] //'
ffmpeg -v info -i "$f" -vn -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|LRA:|Peak:"
"$S/chisto/venv/bin/python" -I - "$f" "$D/F" <<'P'
import sys, cv2, numpy as np, subprocess
f, F = sys.argv[1:]
c = cv2.VideoCapture(f); n = int(c.get(7)); print("кадров", n)
R = []
for i in (0, 60, 420, 900, 1240, 1520, 1900, 2170, 2500, 2700, 2860, n - 1):
    c.set(1, i); ok, a = c.read(); b = cv2.imread(f"{F}/{i:05d}.jpg")
    if not ok or b is None: print("нет", i); continue
    d = a.astype("f4") - b; R.append((i, round(float(d.mean()), 2), round(float(10 * np.log10(65025 / max((d * d).mean(), 1e-6))), 1)))
print("кадр, сдвиг яркости, PSNR:", R)
P
