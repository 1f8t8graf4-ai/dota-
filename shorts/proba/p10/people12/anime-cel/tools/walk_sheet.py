# Лист кадров ролика (проверить шаг глазами): python3 tools/walk_sheet.py <ролик.mp4> <выход.jpg> t0 t1 шаг [колонок]
import sys, subprocess, numpy as np
from PIL import Image
vid, out, t0, t1, st = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 8
ts = []; t = t0
while t <= t1 + 1e-6: ts.append(round(t, 3)); t += st
ims = []
for t in ts:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', vid, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)
    im = Image.fromarray(a).crop((0, 450, 1080, 1950 - 100)).resize((300, 389))
    ims.append((t, im))
from PIL import ImageDraw
rows = (len(ims) + cols - 1) // cols
W = Image.new('RGB', (300 * cols, 405 * rows), (12, 12, 16)); d = ImageDraw.Draw(W)
for i, (t, im) in enumerate(ims):
    x, y = (i % cols) * 300, (i // cols) * 405
    W.paste(im, (x, y + 16)); d.text((x + 6, y + 2), f'{t:.2f}', fill=(255, 220, 120))
W.save(out, quality=84); print(out, W.size, len(ims))
