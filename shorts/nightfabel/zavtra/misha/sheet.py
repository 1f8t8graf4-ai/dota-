"""Лист героя: одна модель — повороты, мимика и три света.

Запуск:  python sheet.py <папка>  → Zavtra-Max-sheet.jpg, Zavtra-Misha-sheet.jpg
Всё рисуется кодом из people.py; картинок со стороны нет.
"""

import os, sys
import numpy as np, skia
from rig import Ortho
from paint import Light
from actor import Actor
import people

FONTS = os.path.join(os.path.dirname(__file__), "../../../../tools/tt_demo_fonts")
BOLD = skia.Typeface.MakeFromFile(os.path.join(FONTS, "Montserrat-700.ttf"))
REG = skia.Typeface.MakeFromFile(os.path.join(FONTS, "Montserrat[wght].ttf"))

STUDIO = Light(key=(-0.72, -0.45, 0.53), key_col=(1, 0.96, 0.9), amb_col=(0.66, 0.6, 0.72),
               rim=(0.85, -0.25, -0.45), rim_col=(1, 0.86, 0.62), rim_k=0.85)
LIGHTS = [
    ("офис, день", (0.80, 0.84, 0.89),
     Light(key=(-0.55, -0.35, 0.76), key_col=(1, 0.99, 0.96), amb_col=(0.74, 0.76, 0.84),
           rim=(0.9, -0.2, -0.4), rim_col=(0.95, 0.97, 1.0), rim_k=0.35)),
    ("клуб, лампа на столе", (0.20, 0.13, 0.13),
     Light(key=(0.45, 0.42, 0.79), key_col=(1, 0.8, 0.55), amb_col=(0.42, 0.34, 0.5),
           rim=(-0.85, -0.3, -0.45), rim_col=(0.55, 0.75, 1.0), rim_k=0.9)),
    ("ночь, у окна", (0.11, 0.13, 0.21),
     Light(key=(-0.82, -0.25, 0.5), key_col=(0.72, 0.82, 1.0), amb_col=(0.34, 0.34, 0.5),
           rim=(0.8, -0.15, -0.58), rim_col=(1.0, 0.72, 0.45), rim_k=0.8)),
]

EXPR = {
    "max": [("спокойно", {}),
            ("ухмылка", dict(smirk=1.0, brow_r=0.6, gx=0.3, squint=0.25)),
            ("сомнение", dict(brow_l=0.75, brow_r=-0.35, press=0.6, smirk=-0.45, squint=0.3, gx=-0.55)),
            ("удивление", dict(open=1.25, brow_l=1.0, brow_r=1.0, jaw=0.3)),
            ("злость", dict(brow_in=-1.0, frown=0.65, squint=0.55, press=0.6, sneer=0.35))],
    "misha": [("улыбка", dict(smile=0.7, teeth=0.6, jaw=0.15)),
              ("«тошнит»", dict(frown=0.85, sneer=1.0, squint=0.6, brow_in=-0.6, gx=-0.55, gy=0.25, smirk=-0.4)),
              ("смех", dict(smile=1.0, jaw=0.5, teeth=1.0, squint=0.65)),
              ("хитро", dict(smirk=0.95, squint=0.7, gx=0.6, brow_r=0.6, brow_l=-0.3)),
              ("серьёзно", dict(press=0.5, brow_in=-0.35))],
}


def text(c, s, x, y, size, col=(0.12, 0.12, 0.14), bold=False, align="center"):
    f = skia.Font(BOLD if bold else REG, size)
    w = f.measureText(s)
    if align == "center":
        x -= w / 2
    p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*col, 1))
    f.setEmbolden(False)
    c.drawString(s, x, y, f, p)


def cell(c, act, x0, y0, w, h, s, st, light, bg, head_y):
    c.save()
    c.clipRect(skia.Rect(x0, y0, x0 + w, y0 + h))
    c.drawRect(skia.Rect(x0, y0, x0 + w, y0 + h), skia.Paint(Color4f=skia.Color4f(*bg, 1)))
    cam = Ortho(x0 + w / 2, y0 + head_y, s)
    act.render(c, cam, st, light, (x0, y0, x0 + w, y0 + h))
    c.restore()


def sheet(key, out):
    p, look, name = (people.MAX, people.MAX_LOOK, "Макс") if key == "max" else (people.MISHA, people.MISHA_LOOK, "Миша")
    act = Actor(p, look)
    W, H = 1440, 1890
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(skia.Color4f(0.93, 0.92, 0.9, 1))
    text(c, f"{name} · одна модель на все кадры", 48, 70, 44, bold=True, align="left")
    text(c, "повороты, мимика и свет считаются из одной формы — кодом, без генерации картинок", 48, 112, 24,
         (0.35, 0.35, 0.38), bold=True, align="left")
    grey = (0.55, 0.58, 0.63)
    # 1) повороты
    y = 140
    smile = EXPR[key][0][1] if key == "misha" else {}
    for j, (lab, yaw) in enumerate((("анфас", 0), ("три четверти", 35), ("профиль", 90))):
        st = dict(yaw=0, body_yaw=yaw, pos=(0, 235, 0), expr=smile)
        cell(c, act, j * 480 + 8, y, 464, 620, 1.3, st, STUDIO, grey, 255)
        text(c, lab, j * 480 + 240, y + 658, 26, (0.3, 0.3, 0.33), bold=True)
    # 2) мимика
    y = 830
    for j, (lab, ex) in enumerate(EXPR[key]):
        st = dict(yaw=8, body_yaw=10, pos=(0, 235, 0), expr=ex)
        cell(c, act, j * 288 + 6, y, 276, 330, 1.15, st, STUDIO, grey, 175)
        text(c, lab, j * 288 + 144, y + 366, 24, (0.3, 0.3, 0.33), bold=True)
    # 3) свет
    y = 1240
    for j, (lab, bg, L) in enumerate(LIGHTS):
        st = dict(yaw=10, body_yaw=25, pos=(0, 235, 0), expr=smile)
        cell(c, act, j * 480 + 8, y, 464, 590, 1.25, st, L, bg, 245)
        text(c, lab, j * 480 + 240, y + 626, 26, (0.3, 0.3, 0.33), bold=True)
    img = surf.makeImageSnapshot()
    img.save(out, skia.kJPEG, 92)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(d, exist_ok=True)
    for k, fn in (("max", "Zavtra-Max-sheet.jpg"), ("misha", "Zavtra-Misha-sheet.jpg")):
        sheet(k, os.path.join(d, fn))
        print(fn)
