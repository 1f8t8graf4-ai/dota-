"""Лист «3D / микс» в нашем кабинете: шеф и Макс."""
import os, sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts") + "/"
K = os.environ.get("KAB", os.getcwd())
T = ImageFont.truetype(F + "Montserrat-ExtraBold.ttf", 40)
L = ImageFont.truetype(F + "Manrope-SemiBold.ttf", 28)
w, h = 540, 960
cells = [
    ("kabw_bg.png", "Кабинет с нуля · общий план"),
    ("mixw_shef.jpg", "Микс · общий план"),
    ("kabw_shef3d.png", "3D · общий план"),
    ("mix_shef.jpg", "Микс: шеф рисунком"),
    ("kab1080_shef3d.png", "3D: шеф MPFB"),
    ("mix_max.jpg", "Микс: Макс рисунком"),
    ("kab1080_max3d.png", "3D: Макс MPFB"),
]
rows = [cells[:3], cells[3:5] + [None], cells[5:] + [None]]
pad, top, lab = 24, 110, 56
W = pad + 3 * (w + pad)
H = top + 3 * (h + lab + pad)
can = Image.new("RGB", (W, H), (22, 26, 34))
d = ImageDraw.Draw(can)
d.text((pad, 34), "Шеф и Макс в нашем кабинете: 3D или микс (люди рисунком, место в 3D)", font=T, fill=(240, 236, 228))
for r, row in enumerate(rows):
    for c, cell in enumerate(row):
        x, y = pad + c * (w + pad), top + r * (h + lab + pad)
        if cell is None:
            continue
        im = cv2.resize(cv2.imread(os.path.join(K, cell[0])), (w, h), interpolation=cv2.INTER_AREA)
        can.paste(Image.fromarray(im[:, :, ::-1]), (x, y + lab))
        d.text((x, y + 12), cell[1], font=L, fill=(230, 220, 205))
# справа внизу — правило «где 2D, где 3D»
x, y = pad + 2 * (w + pad), top + 1 * (h + lab + pad) + lab
txt = ["Где что:", "", "• места и вещи — 3D:", "  кабинет, город, стол, макет", "", "• люди — рисунком:", "  лица и эмоции читаются,", "  руки не «пластилин»", "", "• людей мало:", "  знакомство по пояс,", "  дальше — профиль и детали", "", "Отдельно — ролик 4 с:", "шеф говорит, моргает,", "камера наезжает"]
for i, t in enumerate(txt):
    d.text((x + 10, y + 10 + i * 40), t, font=L, fill=(225, 215, 200))
can.save(sys.argv[1] if len(sys.argv) > 1 else os.path.join(K, "kabinet-varianty.jpg"), quality=90)
print(can.size)
