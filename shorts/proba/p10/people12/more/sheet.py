import glob, sys
from PIL import Image, ImageDraw, ImageFont
src, out, C = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 6
ps = sorted(glob.glob(src + '/*.jpg'))
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
W, H = 480, 270
rows = (len(ps) + C - 1) // C
sh = Image.new('RGB', (C * W, rows * (H + 32)), (20, 20, 24)); d = ImageDraw.Draw(sh)
for i, p in enumerate(ps):
    im = Image.open(p).convert('RGB'); im.thumbnail((W, H)); x, y = (i % C) * W, (i // C) * (H + 32)
    sh.paste(im, (x + (W - im.width) // 2, y + (H - im.height) // 2))
    d.text((x + 6, y + H + 4), p.split('/')[-1][:-4], fill=(240, 220, 120), font=F)
sh.save(out, quality=85); print(out, sh.size)
