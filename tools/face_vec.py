#!/usr/bin/env python3
"""Лицо или герой целиком с листа Gemini в вектор для face2d.js (рисуется нашей «ночью»).
  --nocut — герой целиком, --thin N — линии тоньше (как наша обводка).

  face_vec.py <лист> <x0,y0,x1,y1> <имя> <chinX,chinY> <eyeY> [--mir] [--cut см] [--k 14] --out файл.js [--prev p.png]

Подбородок встаёт в (0,0) головы d3Head, линия глаз — в y −11,3 см (так считается масштаб).
Цвета — как на листе (k-means), перекраска — в face2d.js. Ниже подбородка на --cut см — обрезается
(шею и воротник рисует наше тело). Нужен opencv-python-headless."""
import sys, json, argparse
import numpy as np, cv2

ap = argparse.ArgumentParser()
ap.add_argument('sheet'); ap.add_argument('box'); ap.add_argument('name'); ap.add_argument('chin'); ap.add_argument('eye', type=float)
ap.add_argument('--mir', action='store_true'); ap.add_argument('--cut', type=float, default=3.0)
ap.add_argument('--nocut', action='store_true', help='герой целиком: ничего не обрезать')
ap.add_argument('--thin', type=int, default=0, help='сделать линии тоньше на N px листа (под нашу обводку)')
ap.add_argument('--minarea', type=float, default=12)
ap.add_argument('--k', type=int, default=14); ap.add_argument('--eps', type=float, default=0.6)
ap.add_argument('--out'); ap.add_argument('--prev')
a = ap.parse_args()
x0, y0, x1, y1 = map(int, a.box.split(',')); cx, cy = map(float, a.chin.split(','))
EY = -11.3; k = (cy - a.eye) / -EY
im = cv2.imread(a.sheet); c = im[y0:y1, x0:x1].copy()
U = 3  # работаем в 3× — линии толще, контуры глаже
c = cv2.resize(c, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC); H, W = c.shape[:2]
x0u, y0u, cxu, cyu, ku = x0 * U, y0 * U, cx * U, cy * U, k * U
# фон: серый от углов
g = c.astype(np.int32); bgc = np.median(np.concatenate([g[:6, :6].reshape(-1, 3), g[:6, -6:].reshape(-1, 3)]), 0)
near = (np.abs(g - bgc).max(-1) < 14).astype(np.uint8) * 255
ff = near.copy(); m = np.zeros((H + 2, W + 2), np.uint8)
for p in ((0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)):
    if ff[p[1], p[0]] == 255: cv2.floodFill(ff, m, p, 128)
fg = ff != 128
YY = np.arange(H)[:, None] + y0u
if not a.nocut: fg &= (YY <= cyu + a.cut * ku)
# линии: тёмное и почти без цвета — отдельным слоем, без чистки
gl = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(np.int32)
ink = fg & (gl < 62)
ink = cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)) > 0
# серая кайма за линией (сглаживание о фон) — прочь: снаружи контура остаются только линии
fg = (cv2.erode(fg.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0) | ink
if a.thin: ink = cv2.erode(ink.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=a.thin * U // 2) > 0  # тоньше; под линией — заливка соседа
lab = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
idx = np.flatnonzero((fg & ~ink).reshape(-1))
crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 40, .5)
_, lb, cen = cv2.kmeans(lab[idx], a.k, None, crit, 4, cv2.KMEANS_PP_CENTERS)
L = np.full(H * W, -1, np.int32); L[idx] = lb.ravel(); L = L.reshape(H, W)
# чистим сглаживание: мода 5×5
Lm = L.copy()
# под линиями — заливка соседа (растягиваем метки на место линий), потом мода 5×5
for _ in range(12):
    if not ((Lm < 0) & fg).any(): break
    votes = np.zeros((a.k, H, W), np.float32)
    for i in range(a.k): votes[i] = cv2.boxFilter((Lm == i).astype(np.float32), -1, (3, 3), normalize=False)
    best = votes.argmax(0); has = votes.max(0) > 0
    Lm = np.where((Lm < 0) & fg & has, best, Lm)
votes = np.zeros((a.k, H, W), np.float32)
for i in range(a.k): votes[i] = cv2.boxFilter((Lm == i).astype(np.float32), -1, (5, 5), normalize=False)
Lm = np.where(fg, votes.argmax(0), -1)
ccol = cv2.cvtColor(cen.reshape(1, -1, 3).astype(np.uint8), cv2.COLOR_LAB2RGB).reshape(-1, 3)
area = [(Lm == i).sum() for i in range(a.k)]
lum = [float(cen[i][0]) for i in range(a.k)]
def tf(pts):
    out = []
    for px, py in pts:
        X = (px + x0u - cxu) / ku; Y = (py + y0u - cyu) / ku
        out.append([round(-X if a.mir else X, 2), round(Y, 2)])
    return out
def polys(mask, dil, MA=None):
    MA = a.minarea if MA is None else MA
    mm = mask.astype(np.uint8) * 255
    if dil: mm = cv2.dilate(mm, np.ones((3, 3), np.uint8), iterations=dil)
    cs, hi = cv2.findContours(mm, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    if hi is None: return []
    hi = hi[0]; res = []
    for i, cn in enumerate(cs):
        if hi[i][3] != -1 or cv2.contourArea(cn) < MA * U * U: continue
        rings = [cn]; j = hi[i][2]
        while j != -1:
            if cv2.contourArea(cs[j]) >= 4: rings.append(cs[j])
            j = hi[j][0]
        part = [tf(cv2.approxPolyDP(r, a.eps * U, True).reshape(-1, 2).tolist()) for r in rings]
        part = [r for r in part if len(r) >= 3]
        if part: res.append(part)
    return res
# порядок: светлые и крупные — снизу, тёмные (линии) — сверху; каждый слой чуть шире, чтобы не было щелей
order = sorted(range(a.k), key=lambda i: -area[i])
parts = []
for i in order:
    if area[i] < 20 * U * U: continue
    for p in polys(Lm == i, 1):
        parts.append({'f': '#%02x%02x%02x' % tuple(int(v) for v in ccol[i]), 'l': round(lum[i] / 255, 3), 'd': p})
for p in polys(ink, 0, 3): parts.append({'f': '#140f10', 'l': 0.05, 'ink': 1, 'd': p})
sil = polys(Lm >= 0, 1)
data = {'parts': parts, 'sil': sil}
print(f'{a.name}: k={k:.2f} px/см, слоёв {len(parts)}, точек {sum(len(r) for p in parts for r in p["d"])}', file=sys.stderr)
if a.out:
    with open(a.out, 'a') as f: f.write(f"SEAT2D_FACE[{json.dumps(a.name)}]={json.dumps(data, separators=(',', ':'))};\n")
if a.prev:
    S = 14; pv = np.full((int(H / ku * S) + 40, int(W / ku * S) + 40, 3), 60, np.uint8)
    ax = [q[0] for p in parts for r in p['d'] for q in r]; ay = [q[1] for p in parts for r in p['d'] for q in r]
    ox, oy = min(ax), min(ay)
    for p in parts:
        rr = [np.array([[(q[0] - ox) * S + 20, (q[1] - oy) * S + 20] for q in r], np.int32) for r in p['d']]
        mk = np.zeros(pv.shape[:2], np.uint8); cv2.fillPoly(mk, rr, 255)
        h = p['f']; pv[mk > 0] = (int(h[5:7], 16), int(h[3:5], 16), int(h[1:3], 16))
    cv2.imwrite(a.prev, pv)
