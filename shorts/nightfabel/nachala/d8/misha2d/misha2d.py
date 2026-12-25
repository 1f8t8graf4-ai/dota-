"""Миша в 2D на коде ChatGPT (zavtra/ink/host.py). Его файлы не меняются: лицо берётся из host.features и
дописывается здесь — тяжёлые веки и взгляд в сторону. Три кадра: VIP с бокалом и ухмылкой; «открывает ещё один» —
раскрывает план клуба и показывает бар; «−600 000» — улыбка сходит, взгляд уходит в сторону.
Запуск: DUET=<папка с raster.so> python misha2d.py <папка вывода>"""
import os, sys, inspect
out = sys.argv[1]
os.environ.setdefault('DUET', out)
ink = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../zavtra/ink'))
sys.path.insert(0, ink); os.chdir(ink)
import numpy as np, cv2, skia
import host as H
from stage import *

# --- лицо: тяжёлые верхние веки (кожа закрывает верх радужки) и сдвиг взгляда
src = inspect.getsource(H.features)
a = "            tr(-side * (0.35 + 3.1 * down), 0.2 + 1.6 * down, 1, 0, r)"
assert a in src
src = src.replace(a, "            tr(-side * (0.35 + 3.1 * down) + LOOK[0] * side * 0 + LOOK[0], 0.2 + 1.6 * down + LOOK[1], 1, 0, r)")
lid = '''        h = HEAVY
        if h > 0 and r > 0.09:
            P("c4845f", (-19, 3), (-13, -14 * r, 8, -16 * r, 22, -1), (18, 0.5 + 2 * h * r),
              (8, 2 - 12 * r + 9 * h * r, -10, 1 - 10 * r + 9 * h * r, -17, 2 + 2 * h * r))
            L("2b1a22", 2.3, (-17, 2 + 2 * h * r), (-10, 1 - 10 * r + 9 * h * r, 8, 2 - 12 * r + 9 * h * r, 18, 0.5 + 2 * h * r))
'''
b = '        P(\n            "311f29",'
assert b in src
src = src.replace(b, lid + b, 1)
H.LOOK = (0, 0); H.HEAVY = 0.55
exec(compile(src, 'host_features_ours', 'exec'), H.__dict__)

FONT = os.path.abspath(os.path.join(ink, '../../nachala/d8/fonts/Oswald-Medium.ttf'))

def tumbler(x, y, s):
    # бокал виски на столе: стекло, янтарь, кромка, блик, тень
    tr(x, y, s)
    E("6a000000", 4, 64, 50, 11)
    P("38d9edf2", (-38, -56), (38, -56), (33, 62), (-33, 62))
    P(G(-6, 60, "f0a54a", "a8551e", "6b2c12"), (-36, -6), (36, -6), (33, 58), (-33, 58))
    E("90ffd08a", 0, -6, 36, 5)
    P("30ffffff", (-33, 50), (33, 50), (33, 62), (-33, 62))
    L("b0ffffff", 2.2, (-29, -50), (-26, 54))
    L("60ffffff", 1.3, (24, -48), (22, 50))
    E("70eef8ff", 0, -56, 38, 5)
    pop()

def scene(n, plan=True, expression=None, look=(0, 0), heavy=0.55, glass=False, minus=False, tilt=None):
    H.LOOK = look; H.HEAVY = heavy
    pan = S(n, 0, 78); lean = S(n, 9, 42) if plan else 0.15
    down = S(n, 23, 37) if plan else 0.0; hold = S(n, 18, 53)
    if tilt is None: tilt = S(n, 26, 56) if plan else 0.0
    zoom = 1.14 - 0.21 * lean + 0.39 * tilt + 0.47 * S(n, 66, 81)
    H.booth(n, pan)
    tr(270, 419 - 25 * tilt, zoom, -2 + 5 * tilt)
    v.c.translate(-279 + 30 * lean + 17 * tilt, -387 - 362 * tilt)
    shoulder = H.host(n, lean, down, expression)
    P(G(563, 984, "5a3431", "281b25", "160f1d"), (-380, 598), (820, 552), (820, 2200), (-380, 2200))
    L("af7456", 2, (-380, 598), (820, 552))
    if glass:
        tumbler(420, 586, 1.0)
    if plan:
        p = H.roll(n)
        H.steady(*p(1730, 88))
        x, y = p(677, 1305)
        hit = S(n, 48, 55)
        E("650a0f1b", x - 44, y + 2, 48 * hit, 5 + 7 * (1 - hit))
        H.point_at(x - 33 * (1 - hold), y - 179 * (1 - hold) - 11 * beat(n, 59, 2.7), shoulder, hit)
        if minus:
            f = skia.Font(skia.Typeface.MakeFromFile(FONT), 84)
            pt = skia.Paint(AntiAlias=True, Color=skia.Color(220, 38, 38, 235))
            v.c.save(); v.c.translate(x - 150, y + 150); v.c.rotate(-6)
            v.c.drawString("−600 000 $", 0, 0, f, pt); v.c.restore()
    pop()
    glow(42 - 151 * pan, 292, 200, "ef8d45", 54)
    glow(572, 610, 333, "287da4", 47)
    return v.grade(v.C.output())

if __name__ == '__main__':
    shots = [('misha_1_vip', dict(n=14, plan=False, expression=0.9, look=(0.6, 0), glass=True)),
             ('misha_2_plan', dict(n=44, plan=True, expression=0.7)),
             ('misha_3_minus', dict(n=52, plan=True, expression=-0.35, look=(3.4, -0.4), heavy=0.72, minus=True, tilt=0.18))]
    for name, kw in shots:
        n = kw.pop('n')
        im = np.asarray(scene(n, **kw))[..., :3][..., ::-1]
        cv2.imwrite(os.path.join(out, name + '.png'), im); print(name, im.shape, flush=True)
