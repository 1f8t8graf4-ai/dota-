import glob, os, sys
from PIL import Image, ImageDraw, ImageFont
L = os.path.expanduser('~/lemo-opuscar/styles')
ps = sorted(glob.glob(L + '/*/poster.jpg'))
try:
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
except Exception:
    F = ImageFont.load_default()
W, H, C = 480, 270, 6
per = 36
for k in range(0, len(ps), per):
    chunk = ps[k:k+per]
    rows = (len(chunk) + C - 1) // C
    sh = Image.new('RGB', (C * W, rows * (H + 32)), (20, 20, 24))
    d = ImageDraw.Draw(sh)
    for i, p in enumerate(chunk):
        im = Image.open(p).convert('RGB').resize((W, H))
        x, y = (i % C) * W, (i // C) * (H + 32)
        sh.paste(im, (x, y))
        d.text((x + 6, y + H + 4), f'{k+i+1}. ' + p.split('/')[-2], fill=(240, 220, 120), font=F)
    sh.save(f'lemo_{k//per+1}.jpg', quality=85)
    print('lemo_%d.jpg' % (k//per+1), sh.size)
