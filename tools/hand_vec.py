#!/usr/bin/env python3
"""Вектор руки с листа-эскиза (Gemini) для seat2d.js.

Лист — плоский рисунок на сером фоне: тёмные линии, рукав (светлый + тень), кожа (светлая + тень).
Скрипт делит пиксели на классы по цвету, снимает контуры каждого класса (с дырками) и пишет их
в единицах фигуры (см) — так их рисует SEAT2D.art нашими цветами и нашей обводкой.

  hand_vec.py <лист> <x0,y0,x1,y1> <имя> <cx,cy,k[,mx]> [--fy Y0] [--out файл.js] [--prev превью.png]

cx,cy — точка листа, которая встанет в (0, Y0) фигуры (Y0 по умолчанию 0); k — пикселей листа в 1 см;
mx=1 — отразить. Нужен opencv-python-headless."""
import sys, json, argparse
import numpy as np, cv2

ap = argparse.ArgumentParser()
ap.add_argument('sheet'); ap.add_argument('box'); ap.add_argument('name'); ap.add_argument('map')
ap.add_argument('--fy', type=float, default=0.0)
ap.add_argument('--out', default=None); ap.add_argument('--prev', default=None)
ap.add_argument('--eps', type=float, default=0.7)
ap.add_argument('--minarea', type=float, default=30)
ap.add_argument('--nophone', action='store_true', help='убрать нарисованный телефон (крупное тёмное пятно), пальцы на нём оставить')
ap.add_argument('--liq', default=None, help='x0,y0,x1,y1 стакана: внутри тёплое не-кожа — виски (liq), светлое холодное — лёд/блик (ice)')
ap.add_argument('--split', type=float, default=None, help='рукав левее X листа — отдельный класс jkL/jkD (пиджак)')
a = ap.parse_args()

im = cv2.imread(a.sheet)[:, :, ::-1].astype(np.int32)
x0, y0, x1, y1 = map(int, a.box.split(','))
c = im[y0:y1, x0:x1]
R, G, B = c[..., 0], c[..., 1], c[..., 2]
L = (R * 299 + G * 587 + B * 114) // 1000
mx_ = c.max(-1); mn_ = c.min(-1)
ink = mx_ < 95
grey = (~ink) & (np.abs(R - G) < 12) & (np.abs(G - B) < 12) & (L > 118) & (L < 172)
warm = (~ink) & (~grey) & (R - B > 14)
skinL = warm & (L >= 158); skinD = warm & (L < 158)
cool = (~ink) & (~grey) & (~warm)
slvL = cool & (L >= 186); slvD = cool & (L < 186)
# только внутри контура: края за линией (сглаживание о серый фон) — соринки
_fg = (~grey).astype(np.uint8) * 255
_ff = _fg.copy(); _h, _w = _ff.shape; _m = np.zeros((_h + 2, _w + 2), np.uint8)
cv2.floodFill(_ff, _m, (0, 0), 128)
inside = (_ff != 128)
inside = cv2.erode(inside.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=1) > 0
for _n in ('skinL', 'skinD', 'slvL', 'slvD'):
    globals()[_n] = globals()[_n] & inside
H_, W_ = c.shape[:2]; XX = np.arange(W_)[None, :] + x0; YY = np.arange(H_)[:, None] + y0
liq = np.zeros_like(ink); ice = np.zeros_like(ink); jkL = np.zeros_like(ink); jkD = np.zeros_like(ink)
if a.liq:
    lx0, ly0, lx1, ly1 = map(int, a.liq.split(','))
    inG = (XX >= lx0) & (XX <= lx1) & (YY >= ly0) & (YY <= ly1)
    liq = inG & warm & ((G - B) > 35)
    skinL = skinL & ~liq; skinD = skinD & ~liq
    ice = inG & (slvL | slvD); slvL = slvL & ~inG; slvD = slvD & ~inG
if a.nophone:
    dk = cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n_, lab_, st_, _ = cv2.connectedComponentsWithStats(dk)
    ph = np.zeros_like(dk)
    for i in range(1, n_):
        if st_[i][4] > 2000:
            pts = np.column_stack(np.nonzero(lab_ == i))[:, ::-1].astype(np.int32)
            cv2.fillPoly(ph, [cv2.convexHull(pts)], 1)
    ph = cv2.dilate(ph, np.ones((17, 17), np.uint8)) > 0
    nearSkin = cv2.dilate((skinL | skinD).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    ink = ink & ~(ph & ~nearSkin)
    nails = (slvL | slvD) & ph & nearSkin
    skinL = skinL | nails
    slvL = slvL & ~ph; slvD = slvD & ~ph
# только главный кусок рисунка (соседние рисунки и остатки телефона — прочь)
_all = (ink | skinL | skinD | slvL | slvD | liq | ice).astype(np.uint8)
_n, _lab, _st, _ = cv2.connectedComponentsWithStats(cv2.dilate(_all, np.ones((3, 3), np.uint8)), connectivity=8)
if _n > 1:
    _big = 1 + int(np.argmax(_st[1:, 4])); _keep = _lab == _big
    ink &= _keep; skinL &= _keep; skinD &= _keep; slvL &= _keep; slvD &= _keep; liq &= _keep; ice &= _keep
for _n2 in ('slvL', 'slvD'):
    _m = globals()[_n2].astype(np.uint8); _k, _lb, _s2, _ = cv2.connectedComponentsWithStats(_m)
    _ok = np.zeros(_m.shape, bool)
    for _i in range(1, _k):
        if _s2[_i][4] >= 60: _ok |= _lb == _i
    globals()[_n2] = globals()[_n2] & _ok
if a.split is not None:
    lft = XX < a.split
    jkL = slvL & lft; jkD = slvD & lft; slvL = slvL & ~lft; slvD = slvD & ~lft

mp = [float(v) for v in a.map.split(',')]
cx, cy, k = mp[:3]; mir = len(mp) > 3 and mp[3] > 0
def tf(pts):
    out = []
    for px, py in pts:
        X = (px + x0 - cx) / k; Y = a.fy + (py + y0 - cy) / k
        if mir: X = -X
        out.append([round(X, 2), round(Y, 2)])
    return out

def polys(mask, dil=1):
    m = mask.astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    if dil: m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=dil)
    cs, hi = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    if hi is None: return []
    hi = hi[0]; res = []
    for i, cn in enumerate(cs):
        if hi[i][3] != -1: continue           # дырки — вместе с наружным контуром
        if cv2.contourArea(cn) < a.minarea: continue
        rings = [cn]; j = hi[i][2]
        while j != -1:
            if cv2.contourArea(cs[j]) >= 4: rings.append(cs[j])
            j = hi[j][0]
        part = []
        for r in rings:
            ap_ = cv2.approxPolyDP(r, a.eps, True).reshape(-1, 2)
            if len(ap_) >= 3: part.append(tf(ap_.tolist()))
        if part: res.append(part)
    return res

parts = []
for cls, msk, dil in (('jkL', jkL, 1), ('jkD', jkD, 1), ('slvL', slvL, 1), ('slvD', slvD, 1), ('liq', liq, 1), ('ice', ice, 1), ('skinL', skinL, 1), ('skinD', skinD, 1), ('ink', ink, 0)):
    for p in polys(msk, dil): parts.append({'c': cls, 'd': p})
sil = polys((ink | skinL | skinD | slvL | slvD | jkL | jkD) & ~(liq | ice), 1)
data = {'parts': parts, 'sil': [p for p in sil]}
n = sum(len(r) for p in parts for r in p['d'])
print(f'{a.name}: частей {len(parts)}, точек {n}', file=sys.stderr)

if a.out:
    js = f"SEAT2D_ART[{json.dumps(a.name)}]={json.dumps(data, separators=(',', ':'))};\n"
    with open(a.out, 'a') as f: f.write(js)
if a.prev:
    S = 12; W = int((x1 - x0) / k * S) + 40; H = int((y1 - y0) / k * S) + 40
    pv = np.full((H, W, 3), 60, np.uint8)
    col = {'slvL': (205, 194, 181), 'slvD': (139, 119, 107), 'skinL': (153, 163, 194), 'skinD': (129, 119, 143), 'ink': (23, 15, 12), 'jkL': (52, 36, 30), 'jkD': (34, 23, 18), 'liq': (44, 114, 184), 'ice': (220, 225, 230)}
    allx = [q[0] for p in parts for r in p['d'] for q in r]; ally = [q[1] for p in parts for r in p['d'] for q in r]
    ox, oy = min(allx), min(ally)
    for p in parts:
        rings = [np.array([[(q[0] - ox) * S + 20, (q[1] - oy) * S + 20] for q in r], np.int32) for r in p['d']]
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, rings, 255)
        pv[m > 0] = col[p['c']]
    cv2.imwrite(a.prev, pv)
