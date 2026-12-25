"""Лист героя в 2D-способе ChatGPT 21.12: повороты, мимика, свет. Код ChatGPT не меняется.

  python sheet2d.py <папка> [shef,misha]
"""

import os, sys
import numpy as np, skia
import cast  # noqa: F401  (ставит путь к zavtra/misha)
from cast import Actor2, SHEF, SHEF_LOOK, MISHA2, MISHA2_LOOK
from sheet import text, cell, STUDIO, LIGHTS

HEROES = {
    "shef": ("Шеф", SHEF, SHEF_LOOK, [
        ("спокойно", {}),
        ("«кресло твоё»", dict(smirk=0.75, squint=0.35, brow_r=0.35, gx=0.25)),
        ("находит снег", dict(brow_in=-0.75, frown=0.5, press=0.55, gy=0.6, squint=0.2)),
        ("«вы уволены»", dict(press=0.75, brow_in=-0.35, squint=0.45, frown=0.25)),
        ("всё знал", dict(smirk=0.95, squint=0.55, gx=0.45, brow_l=-0.2, brow_r=0.3)),
    ]),
    "misha": ("Миша", MISHA2, MISHA2_LOOK, [
        ("улыбка", dict(smile=0.55, teeth=0.4, jaw=0.1)),
        ("«в долю»", dict(smirk=0.85, squint=0.45, brow_r=0.55, gx=0.4)),
        ("«шестьсот»", dict(jaw=0.32, brow_l=0.35, brow_r=0.35, smile=0.15)),
        ("«тошнит»", dict(frown=0.85, sneer=1.0, squint=0.6, brow_in=-0.6, gx=-0.55, gy=0.25, smirk=-0.4)),
        ("взгляд в сторону", dict(press=0.45, brow_in=-0.3, gx=0.9, gy=0.2)),
    ]),
}


def sheet(key, out):
    name, p, look, ex = HEROES[key]
    act = Actor2(p, look)
    W, H = 1440, 1890
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(skia.Color4f(0.93, 0.92, 0.9, 1))
    text(c, f"{name} · 2D-способ ChatGPT 21.12", 48, 70, 44, bold=True, align="left")
    text(c, "одна модель: повороты, мимика и свет считаются кодом", 48, 112, 24, (0.35, 0.35, 0.38), bold=True,
         align="left")
    grey = (0.55, 0.58, 0.63)
    base = ex[0][1]
    y = 140
    for j, (lab, yaw) in enumerate((("анфас", 0), ("три четверти", 35), ("профиль", 90))):
        st = dict(yaw=0, body_yaw=yaw, pos=(0, 235, 0), expr=base)
        cell(c, act, j * 480 + 8, y, 464, 620, 1.3, st, STUDIO, grey, 255)
        text(c, lab, j * 480 + 240, y + 658, 26, (0.3, 0.3, 0.33), bold=True)
    y = 830
    for j, (lab, e) in enumerate(ex):
        st = dict(yaw=8, body_yaw=10, pos=(0, 235, 0), expr=e)
        cell(c, act, j * 288 + 6, y, 276, 330, 1.15, st, STUDIO, grey, 175)
        text(c, lab, j * 288 + 144, y + 366, 24, (0.3, 0.3, 0.33), bold=True)
    y = 1240
    for j, (lab, bg, L) in enumerate(LIGHTS):
        st = dict(yaw=10, body_yaw=25, pos=(0, 235, 0), expr=base)
        cell(c, act, j * 480 + 8, y, 464, 590, 1.25, st, L, bg, 245)
        text(c, lab, j * 480 + 240, y + 626, 26, (0.3, 0.3, 0.33), bold=True)
    surf.makeImageSnapshot().save(out, skia.kJPEG, 92)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    keys = sys.argv[2].split(",") if len(sys.argv) > 2 else list(HEROES)
    os.makedirs(d, exist_ok=True)
    for k in keys:
        sheet(k, os.path.join(d, f"{k}-2d-sheet.jpg"))
        print(k)
