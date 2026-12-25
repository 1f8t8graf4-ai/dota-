#!/usr/bin/env python3
"""Листы глав d16: по кадру на каждый план (на 55 % его длины), с подписью «К12 · 0:21,8».
  python3 d16/sheets.py <ролик.mp4> <папка> [--at 0.3,0.75]   — несколько кадров на план
Время планов — по плану (d16/plan.js) или по голосу (d16/vo16.js), как у картинки."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
def jsvar(p):
    s = open(p, encoding='utf-8').read(); s = s[s.index('=') + 1:].strip().rstrip(';').strip(); return None if s == 'null' else json.loads(s)
P = jsvar(os.path.join(HERE, 'plan.js')); V = jsvar(os.path.join(HERE, 'vo16.js')); END = max(s['b'] for s in P['shots'])
A = [(0.0, 0.0)]
if V:
    for i, l in enumerate(P['lines']):
        if i < len(V['lines']) and V['lines'][i]: r = V['lines'][i]; A += [(r['a'], l['a']), (r['b'], l['b'])]
    A.append((V['dur'], END + .4))
A = np.array(A); R = (lambda tp: float(np.interp(tp, A[:, 1], A[:, 0]))) if V else (lambda tp: tp)
vid, out = sys.argv[1], sys.argv[2]; at = [.55]
if '--at' in sys.argv: at = [float(x) for x in sys.argv[sys.argv.index('--at') + 1].split(',')]
os.makedirs(out, exist_ok=True)
CH = [('00 · Мусоровоз', 1, 6), ('01 · Все хотят', 7, 23), ('02 · Ничего не нужно', 24, 43), ('03 · Всё обратно', 44, 56), ('04 · Никто', 57, 69)]
try: F = ImageFont.truetype('/home/user/tj/shorts/fonts/Manrope-Bold.ttf', 26)
except Exception:
    import glob; fs = glob.glob('/usr/share/fonts/**/*.ttf', recursive=True); F = ImageFont.truetype(fs[0], 24) if fs else ImageFont.load_default()
TW, TH = 270, 480
for name, k0, k1 in CH:
    tiles = []
    for s in P['shots']:
        if not (k0 <= s['k'] <= k1): continue
        for f in at:
            tp = s['a'] + (s['b'] - s['a']) * f; t = R(tp)
            png = os.path.join(out, f"_k{s['k']}_{f}.jpg")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', vid, '-frames:v', '1', '-vf', f'scale={TW}:{TH}', png], check=True)
            im = Image.open(png).convert('RGB'); d = ImageDraw.Draw(im)
            lab = f"К{s['k']} · {int(t // 60)}:{t % 60:04.1f}".replace('.', ',')
            d.rectangle([0, 0, TW, 34], fill=(0, 0, 0)); d.text((8, 3), lab, font=F, fill=(255, 210, 63)); tiles.append(im); os.remove(png)
    cols = 6 if len(tiles) > 8 else len(tiles); rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * TW + (cols + 1) * 6, rows * TH + (rows + 1) * 6 + 50), (16, 18, 22)); d = ImageDraw.Draw(sheet)
    d.text((10, 10), name, font=F, fill=(240, 240, 245))
    for i, im in enumerate(tiles): sheet.paste(im, (6 + (i % cols) * (TW + 6), 56 + (i // cols) * (TH + 6)))
    fn = os.path.join(out, 'Глава_' + name.split(' ')[0] + '.jpg'); sheet.save(fn, quality=88); print(fn, sheet.size)
