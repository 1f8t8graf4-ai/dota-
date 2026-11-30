# Кадры новой випки для главы 01 (ch01v4.js): время — время главы, без текста/HUD/зерна (их рисует глава).
import sys, os, math, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(HERE + '/clip3.py').read().split('if ONLY:')[0]
sys_argv = sys.argv; sys.argv = ['x', 'x', '0']; g = {'__file__': HERE + '/clip3.py', '__name__': 'plates'}; exec(src, g); sys.argv = sys_argv
warp, jaw, blink, draw_phone, ease = g['warp'], g['jaw'], g['blink'], g['draw_phone'], g['ease']
BASE, HAND, PU, MI_EYES, VA_EYES, MI_RIG = g['BASE'], g['HAND'], g['PU'], g['MI_EYES'], g['VA_EYES'], g['MI_RIG']
VA_RIG = (786, 822, 30, 846, 22, 6)
W, H = 1080, 1920
def bump(t, ts, w=.45):
    v = 0.
    for t0 in ts:
        u = (t - t0 + .05) / w
        if 0 <= u <= 1: v += math.sin(math.pi * u)
    return v
def talk(t, segs, seed):  # слоги каждые ~0.19 с, форма рта по кругу А/Е/О
    shapes = [(1.0, .8), (.5, .9), (.8, .48), (.6, .85)]
    for a, b in segs:
        if a <= t <= b:
            x = (t - a) / .19; n = int(x); u = x - n
            o, wf = shapes[(n + seed) % 4]; return (math.sin(math.pi * u) ** 1.3 * o * min(1, (b - t) / .1 + .2), wf)
    return (0., .7)
def blinkt(t, ts): return any(b <= t < b + .14 for b in ts)
MI_TALK = [[10.75, 11.55], [11.75, 12.45], [12.7, 13.75]]; VA_TALK = [[17.45, 18.15], [18.35, 18.85]]
def push(t): return ease((t - 12.5) / .8)
def plate(t, shot):
    k = push(t); n = bump(t, [11.3, 12.2, 13.4, 18.2]); br = math.sin(t * 2 * math.pi / 3.6); bv = math.sin(t * 2 * math.pi / 4.1 + 1.3)
    sw = 1.6 * math.sin(2 * math.pi * 1.3 * t)
    lift = ease((t - 18.4) / .55) * (1 - ease((t - 19.2) / .4))
    lk = ease((t - 13.1) / .35) * (1 - ease((t - 16.9) / .3))          # Вадим смотрит на телефон, к своему кадру — обратно
    bw = -3.0 * (ease((t - 17.35) / .2) * (1 - ease((t - 18.3) / .4)))
    vn = bump(t, [17.95])
    ops = [
        (282, 770, .8 * n + 2.5 * k, 2.6 * n + 1 * k, 70, None, 852),
        (250, 990, 5 * k, 2 * k, 150, None, 1125),
        (560, 1222, PU[0] * k, PU[1] * k, 62, 1168, None), (455, 1185, PU[0] * .55 * k, PU[1] * .5 * k, 52, 1160, None),
        (250, 1000, 0, -1.6 * br, 150, None, 1120),
        (650, 1205, sw, -abs(sw) * .25 - 14 * lift, 46, None, None),
        (770, 752, 0, bw, 12, None, 764), (806, 748, 0, bw, 14, None, 762),
        (763, 772, -1.6 * lk, 1.1 * lk, 4, None, None), (806, 771, -1.6 * lk, 1.1 * lk, 4, None, None),
        (790, 775, -2.5 * lk + .6 * vn, 3 * lk + 2.4 * vn, 70, None, 852),
        (860, 1000, 0, -1.4 * bv, 150, None, 1120)]
    img, hm = warp([BASE, HAND], ops)
    img = jaw(img, (MI_RIG[0] + .8 * n + 2.5 * k, MI_RIG[1] + 2.6 * n + k) + MI_RIG[2:], *talk(t, MI_TALK, 0))
    img = jaw(img, (VA_RIG[0] - 2.5 * lk + .6 * vn, VA_RIG[1] + 3 * lk + 2.4 * vn) + VA_RIG[2:], *talk(t, VA_TALK, 2))
    if blinkt(t, [11.05, 13.95, 17.6]): img = blink(img, [(e[0] + 2.5 * k + .8 * n, e[1] + k + 2.6 * n, e[2], e[3]) for e in MI_EYES])
    if blinkt(t, [11.6, 15.0, 16.95, 18.95]): img = blink(img, [(e[0] - 2.5 * lk, e[1] + 3 * lk, e[2], e[3]) for e in VA_EYES])
    sc = draw_phone(img, k); hm = hm[..., None]; sc = sc * (1 - hm) + img * hm
    cx, kk = (420, 1.3) if shot == 'misha' else (660, 1.3)
    M = np.array([[kk, 0, 540 - kk * cx], [0, kk, 960 - kk * 1110]], np.float32)
    return (np.clip(cv2.warpAffine(sc, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT), 0, 1) * 255).astype(np.uint8)
if __name__ == 'plates_main' or True:
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    only = [float(v) for v in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
    ranges = [('misha', 9.9, 14.5), ('vadim', 16.3, 19.9)]
    for shot, a, b in ranges:
        for i in range(int(a * 30), int(b * 30) + 1):
            t = i / 30
            if only and not any(abs(t - o) < .02 for o in only): continue
            cv2.imwrite(f'{out}/f{i:04d}.jpg', plate(t, shot), [cv2.IMWRITE_JPEG_QUALITY, 93])
    print('ok')
