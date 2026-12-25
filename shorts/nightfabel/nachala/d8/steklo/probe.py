"""Проба: зеркало ChatGPT (rush/mirror.py + drive2) как есть, в стекле — Макс вместо Вадима.
Файлы ChatGPT не меняются: подменяем только функцию «кто в стекле» на время кадра."""
import os, sys
from pathlib import Path
from math import sin, cos, pi
HERE = Path(__file__).resolve().parent
D2 = HERE.parents[2] / 'zavtra' / 'drive2'
sys.path.insert(0, str(D2))
os.environ.setdefault('DUET', '/tmp/claude-0/s/824740004939/scratchpad/d2')
import cv2, numpy as np
import clip, body
from figure import m, tr, pop, S, mix
from heads import HEADS

def max_in_mirror(i):
    """Макс смотрит в зеркало: крупно, по плечи, ухмылка растёт."""
    sc = 2.55
    tr(-40, -10, sc, -4 + 2 * sin(i * .05))
    st = dict(yaw=-.18, smirk=.85 * S(i, 18, 34), smile=.5 * S(i, 18, 34), cock=.6 * S(i, 18, 34),
              gx=-.55, blink=m.beat(i, 12, 1.05), open=.35 * max(0, sin(i * .9)) * (1 if 34 < i < 52 else 0), roll=-3)
    body.torso('max', .18, 520, 0, rim='74cadd', warm='edac71', square=False)
    tr(6, 0, 1.0, st['roll'])
    HEADS['max'](st, 'ffbf78', '74cadd')
    pop()
    pop()

def frame(i, who='max'):
    old = clip.runner
    if who == 'max':
        clip.runner = max_in_mirror
    try:
        return clip.mirror(i)
    finally:
        clip.runner = old

if __name__ == '__main__':
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for i in [int(x) for x in sys.argv[2].split(',')]:
        cv2.imwrite(str(out / f'max_mirror{i:03d}.jpg'), cv2.cvtColor(frame(i), cv2.COLOR_RGB2BGR), [1, 95])
