"""Все герои одним листом в 2D-способе ChatGPT 21.12: анфас, три четверти, профиль, эмоция.
Для Gemini: на этом листе видно, какие герои уже есть в модели и как они устроены.

  python vse2d.py <выход.jpg>
"""

import os, sys
import numpy as np, skia
import cast
from cast import Actor2
from sheet import text, cell, STUDIO

ROWS = [
    ("Шеф", "60+, грузный банкир, лысина\\nс седыми висками, второй\\nподбородок, бордовый галстук",
     cast.SHEF, cast.SHEF_LOOK, ("«кресло твоё»", dict(smirk=0.75, squint=0.35, brow_r=0.35, gx=0.25))),
    ("Миша Вуду", "около 40, владелец клубов,\\nлысый, щетина, тяжёлые веки,\\nбелый костюм, тёмная рубашка",
     cast.MISHA2, cast.MISHA2_LOOK, ("«в долю»", dict(smirk=0.85, squint=0.45, brow_r=0.55, gx=0.4))),
    ("Вадим", "около 30, лучший друг Макса,\\nсветлая чёлка набок, мягкое\\nлицо, синий костюм",
     cast.VADIM, cast.VADIM_LOOK, ("«ты меня втянул!»", dict(jaw=0.45, brow_in=-0.8, frown=0.6, squint=0.3))),
    ("Макс", "29, банкир, тёмные волосы,\\nрасстёгнутый ворот\\n(модель ChatGPT как есть)",
     cast.MAX, cast.MAX_LOOK, ("ухмылка", dict(smirk=1.0, brow_r=0.6, gx=0.3, squint=0.25))),
    ("Юля", "19, активистка, прямые\\nчёрные волосы, оливковая\\nпарка с меховым капюшоном",
     cast.YULIA, cast.YULIA_LOOK, ("«твоё место на помойке»", dict(press=0.5, brow_in=-0.45, squint=0.35, smirk=-0.3))),
    ("Лёша", "около 8, лысый после химии,\\nбледный, больничная пижама",
     cast.LESHA, cast.LESHA_LOOK, ("улыбка", dict(smile=0.7, teeth=0.4, jaw=0.15))),
]


def main(out):
    CW, CH, TX = 300, 380, 380
    W = TX + 4 * (CW + 10) + 20
    H = 130 + len(ROWS) * (CH + 56)
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(skia.Color4f(0.93, 0.92, 0.9, 1))
    text(c, "Герои «Духless» в 2D-способе ChatGPT (21.12)", 30, 60, 40, bold=True, align="left")
    text(c, "одна модель на героя: повороты, мимика и свет считает код · лица пока условные", 30, 100, 22,
         (0.35, 0.35, 0.38), bold=True, align="left")
    grey = (0.55, 0.58, 0.63)
    for i, (name, desc, p, look, (elab, ex)) in enumerate(ROWS):
        act = Actor2(p, look)
        y0 = 130 + i * (CH + 56)
        text(c, name, 30, y0 + 46, 34, bold=True, align="left")
        for k, ln in enumerate(desc.split("\\n")):
            text(c, ln, 30, y0 + 88 + k * 28, 18, (0.28, 0.28, 0.31), bold=True, align="left")
        views = [("анфас", 0, {}), ("три четверти", 35, {}), ("профиль", 90, {}), (elab, 12, ex)]
        for j, (lab, yaw, e) in enumerate(views):
            x0 = TX + j * (CW + 10)
            st = dict(yaw=0 if j < 3 else 8, body_yaw=yaw, pos=(0, 235, 0), expr=e)
            cell(c, act, x0, y0, CW, CH, 0.82, st, STUDIO, grey, 150)
            text(c, lab, x0 + CW / 2, y0 + CH + 32, 21, (0.3, 0.3, 0.33), bold=True)
        print(name)
    surf.makeImageSnapshot().save(out, skia.kJPEG, 92)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "vse-2d.jpg")
