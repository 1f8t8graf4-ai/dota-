# Лист «Духless · люди · ещё варианты»: python3 build_sheet.py out.png
import sys
from PIL import Image, ImageDraw, ImageFont
SP = '/tmp/claude-0/-home-user/74a7c99d-29cc-5af6-8654-5c4a8b4c30e8/scratchpad'
LS = '/root/lemo-opuscar/styles/%s/demo/stills/%s.jpg'
H = SP + '/ppl/hs_gallery/%s.jpg'
C = SP + '/gh/cdraw/examples/%s.jpg'
HC = (980, 240, 1880, 915)
SECTIONS = [
 ('АНИМЕ И МУЛЬТ — РИСУЕТСЯ КОДОМ', [
  (10, 'Аниме 80-х', 'Lemo · неон, город, ночь', LS % ('cel-anime-80s', 'styleframe'), (150, 0, 1590, 1080), 1),
  (11, 'Ар-деко 30-х', 'Lemo · отель, золото', LS % ('art-deco', 'styleframe'), None, 0),
  (12, 'Мульт 50-х', 'Lemo · геометрия, плоско', LS % ('midcentury-toon', 'alt_2_step'), (0, 0, 1440, 1080), 0),
  (13, 'Немое кино', 'Lemo · ч/б, взрослые пропорции', LS % ('silent-film', 'styleframe'), None, 0),
 ]),
 ('ГРАФИКА И СИЛУЭТЫ', [
  (14, 'Титры 60-х', 'Lemo · силуэты, Сол Басс', LS % ('spy-titles', 'styleframe'), None, 1),
  (15, 'Трафарет на стене', 'claude-drawing · как Бэнкси', C % 'stencil_kite', None, 1),
  (16, 'Гравюра на дереве', 'Lemo · чёрно-белая драма', LS % ('woodcut', 'styleframe'), (0, 0, 1440, 1080), 0),
  (17, 'Ризограф', 'Lemo · человек в большом мире', LS % ('risograph', 'styleframe'), (375, 0, 1815, 1080), 0),
 ]),
 ('ХУДОЖНИКИ — ОДИН И ТОТ ЖЕ ЧЕЛОВЕК (huashu)', [
  (18, 'Хоппер', 'одиночество в городе', H % '24_hopper', HC, 1),
  (19, 'Поп-арт', 'глянец, деньги, комикс', H % '13_pop', HC, 1),
  (20, 'Рембрандт', 'свеча, темнота', H % '32_rembrandt', HC, 0),
  (21, 'Пикассо, голубой', 'тоска, синий', H % '36_picasso_blue', HC, 0),
  (22, 'Мунк', 'паника, «Крик»', H % '19_munch', HC, 0),
  (23, 'Климт', 'золото, роскошь', H % '18_klimt', HC, 0),
  (24, 'Конструктивизм', 'советский плакат', H % '22_constructivism', HC, 0),
  (25, 'Комикс', 'Кирби, 60-е', H % '27_kirby', HC, 0),
  (26, 'Дали', 'сюр, «приходы»', H % '23_dali', HC, 0),
  (27, 'Харинг', 'клубы 80-х', H % '31_haring', HC, 0),
  (28, 'Синкай', 'аниме-свет', H % '35_shinkai', HC, 0),
  (29, 'Вейпорвейв', 'неон 90-х', H % '26_vaporwave', HC, 0),
 ]),
 ('ЖИВОПИСЬ И ПЛЁНКА', [
  (30, 'Масляная пастель', 'claude-drawing · портрет', C % 'oilpastel_warm_cup', (0, 200, 1600, 1400), 0),
  (31, 'Мастихин', 'Lemo · улица под дождём', LS % ('impasto', 'styleframe'), None, 0),
  (32, 'VHS-плёнка', 'claude-drawing · домашнее видео', C % 'vhs_birthday', None, 0),
  (33, 'Силуэт-портрет', 'claude-drawing · профиль в рамке', C % 'silhouette_family', None, 0),
 ]),
]
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f_t = ImageFont.truetype(FB, 46); f_s = ImageFont.truetype(FR, 24); f_h = ImageFont.truetype(FB, 30)
f_l = ImageFont.truetype(FB, 27); f_d = ImageFont.truetype(FR, 21)
COLS, TW, TH, GAP, PAD = 4, 400, 300, 16, 28
W = PAD * 2 + COLS * TW + (COLS - 1) * GAP
LH = 66
def rows(n): return (n + COLS - 1) // COLS
Ht = 150 + sum(60 + rows(len(it)) * (TH + LH + GAP) for _, it in SECTIONS) + 40
im = Image.new('RGB', (W, Ht), (18, 18, 22)); d = ImageDraw.Draw(im)
d.text((PAD, 26), 'Духless · люди · ещё стили', font=f_t, fill=(245, 245, 245))
d.text((PAD, 90), 'Номера дальше прошлого листа (1–9). ★ — мой выбор для Духless.', font=f_s, fill=(170, 170, 178))
y = 150
def crop43(img, box):
    if box: img = img.crop(box)
    w, h = img.size; r = TW / TH
    if w / h > r: nw = int(h * r); img = img.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w / r); img = img.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return img.resize((TW, TH), Image.LANCZOS)
for title, items in SECTIONS:
    d.text((PAD, y + 14), title, font=f_h, fill=(240, 200, 70)); y += 60
    for k, (n, name, sub, path, box, star) in enumerate(items):
        x = PAD + (k % COLS) * (TW + GAP); yy = y + (k // COLS) * (TH + LH + GAP)
        im.paste(crop43(Image.open(path).convert('RGB'), box), (x, yy))
        if star: d.rectangle((x - 3, yy - 3, x + TW + 2, yy + TH + 2), outline=(240, 200, 70), width=3)
        d.text((x, yy + TH + 6), f'{n} · {name}' + (' ★' if star else ''), font=f_l, fill=(245, 245, 245))
        d.text((x, yy + TH + 38), sub, font=f_d, fill=(160, 160, 168))
    y += rows(len(items)) * (TH + LH + GAP)
im.save(sys.argv[1], quality=90); print(sys.argv[1], im.size)
