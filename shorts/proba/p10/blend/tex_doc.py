"""Текстура договора для кабинета шефа (Blender): крупные строки, читаемые с общего плана.
Запуск: python3 tex_doc.py <папка>  -> doc.png (A4, 1240x1754)."""
import sys, os, random
from PIL import Image, ImageDraw, ImageFont

out = sys.argv[1] if len(sys.argv) > 1 else '.'
F = os.path.join(os.path.dirname(__file__), '../../../../tools/tt_demo_fonts/Montserrat[wght].ttf')
FB = os.path.join(os.path.dirname(__file__), '../../../../tools/tt_demo_fonts/Montserrat-700.ttf')
W, H = 1240, 1754
im = Image.new('RGB', (W, H), (238, 233, 222))
d = ImageDraw.Draw(im)
ink = (28, 30, 38)
soft = (120, 118, 112)
f = lambda s, b=False: ImageFont.truetype(FB if b else F, s)
# шапка банка
d.rectangle((90, 90, 150, 150), fill=(30, 52, 92))
d.text((170, 92), 'БАНК «МЕГАПОЛИС»', font=f(40, True), fill=(30, 52, 92))
d.text((170, 140), 'Москва, Пресненская наб., 12', font=f(24), fill=soft)
d.line((90, 200, W - 90, 200), fill=(30, 52, 92), width=4)
d.text((90, 250), 'КРЕДИТНЫЙ', font=f(92, True), fill=ink)
d.text((90, 350), 'ДОГОВОР № 4471/12', font=f(64, True), fill=ink)
# сумма — крупно, в рамке
d.rectangle((90, 470, W - 90, 640), fill=(226, 220, 205))
d.text((120, 485), 'Сумма кредита', font=f(30), fill=soft)
d.text((120, 525), '24 000 000 €', font=f(86, True), fill=ink)
d.text((90, 690), 'Заёмщик: ООО «Рай Девелопмент»', font=f(34, True), fill=ink)
d.text((90, 740), 'Объект: посёлок «Рай миллионеров»', font=f(34), fill=ink)
random.seed(3)
y = 830
for i in range(11):  # строки текста — толстыми полосами (мелкие буквы с общего плана не читаются)
    w = random.randint(700, 1040)
    d.rounded_rectangle((90, y, 90 + w, y + 14), radius=6, fill=(176, 172, 162))
    y += 40
# подписи
d.line((90, 1460, 520, 1460), fill=soft, width=3)
d.line((700, 1460, W - 90, 1460), fill=soft, width=3)
d.text((90, 1475), 'От банка', font=f(26), fill=soft)
d.text((700, 1475), 'От заёмщика', font=f(26), fill=soft)
# подпись заёмщика (уже стоит) и печать
pts = [(720, 1440), (760, 1380), (790, 1450), (830, 1390), (850, 1440), (900, 1400), (960, 1430), (1040, 1395)]
d.line(pts, fill=(30, 44, 120), width=6, joint='curve')
d.ellipse((880, 1330, 1080, 1530), outline=(70, 70, 160), width=7)
d.text((925, 1410), 'РАЙ', font=f(40, True), fill=(70, 70, 160))
im.save(os.path.join(out, 'doc.png'))
print('doc.png', im.size)
