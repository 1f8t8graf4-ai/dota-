# Достаёт из листа-образца только форму: силуэт кисти, рукава, манжеты, линии между пальцами, положение ручки и телефона.
# Цвет, свет и детали рисуем своим стилем (hand9.js). Запуск: python3 ext.py ref.png hand9_art.js
import sys, json, numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src); H, W = im.shape[:2]
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.int32)
h, s, v = hsv[..., 0] * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
skin = (h >= 6) & (h <= 40) & (s > .17) & (s < .63) & (v > .7)
dark = (v < .42) & (s < .25)
cols = [(0, 422), (426, W)]
rows = [(100, 386), (392, 674), (680, 960), (966, H)]
names = ['sign', 'push', 'glass', 'spread', 'point', 'fist', 'flat', 'phone']
k3, k5 = np.ones((3, 3), np.uint8), np.ones((5, 5), np.uint8)
lum = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
res = {}; dbg = np.full_like(im, 255)
def comps(mask, minA):
    cs, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    return sorted([c for c in cs if cv2.contourArea(c) > minA], key=cv2.contourArea, reverse=True)
def poly(c, e=1.0): return cv2.approxPolyDP(c, e, True)[:, 0, :].tolist()
for idx, name in enumerate(names):
    (y0, y1), (x0, x1) = rows[idx // 2], cols[idx % 2]; y1 -= 52
    def m(a):
        z = np.zeros((H, W), np.uint8); z[y0:y1, x0:x1] = a[y0:y1, x0:x1].astype(np.uint8) * 255; return z
    ms = cv2.morphologyEx(cv2.morphologyEx(m(skin), cv2.MORPH_CLOSE, k5), cv2.MORPH_OPEN, k3)
    md = cv2.morphologyEx(cv2.morphologyEx(m(dark), cv2.MORPH_CLOSE, k5), cv2.MORPH_OPEN, k3)
    nh = 2 if name == 'spread' else 1
    sk = comps(ms, 400)[:nh]
    dk = comps(md, 120)
    # рукав — тёмное, которое касается края клетки; остальное тёмное — ручка / телефон
    def edge(c):
        x, y, w, hh = cv2.boundingRect(c); return x <= x0 + 3 or x + w >= x1 - 3 or y + hh >= y1 - 3 or y <= y0 + 3
    sl = [c for c in dk if edge(c) or cv2.contourArea(c) > 2500][:nh]
    other = [c for c in dk if not any(c is q for q in sl)]
    # манжета: щель между рукавом и кистью — закрываем объединение и берём то, что появилось рядом с обоими
    smask = np.zeros((H, W), np.uint8); cv2.drawContours(smask, sk, -1, 255, -1)
    dmask = np.zeros((H, W), np.uint8); cv2.drawContours(dmask, sl, -1, 255, -1)
    uni = smask | dmask
    clo = cv2.morphologyEx(uni, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
    gap = clo & ~uni
    gap &= cv2.dilate(dmask, k5, iterations=5) & cv2.dilate(smask, k5, iterations=5)
    cf = comps(cv2.morphologyEx(gap, cv2.MORPH_OPEN, k3), 40)[:nh]
    # линии между пальцами: тёмное внутри кожи (на 14% темнее размытой кожи вокруг)
    blur = cv2.GaussianBlur(lum, (0, 0), 6)
    inner = cv2.erode(smask, k5, iterations=1) > 0
    ln = ((lum < blur * .86) & inner).astype(np.uint8) * 255
    ln = cv2.morphologyEx(ln, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    lines = []
    for c in comps(ln, 6):
        (cx, cy), (rw, rh), a = cv2.minAreaRect(c); L = max(rw, rh); T = min(rw, rh) or 1
        if L < 11 or L / T < 2.6: continue
        pts = c[:, 0, :].astype(np.float32); d = pts - [cx, cy]
        ang = np.deg2rad(a if rw >= rh else a + 90); u = np.array([np.cos(ang), np.sin(ang)])
        pr = d @ u; p0 = (cx + u[0] * pr.min(), cy + u[1] * pr.min()); p1 = (cx + u[0] * pr.max(), cy + u[1] * pr.max())
        # середина — с прогибом по самой дальней точке от прямой
        nrm = np.array([-u[1], u[0]]); off = d @ nrm; mid = (cx + nrm[0] * np.median(off), cy + nrm[1] * np.median(off))
        if cv2.pointPolygonTest(sk[0] if len(sk)==1 else max(sk,key=lambda q:cv2.pointPolygonTest(q,(float(mid[0]),float(mid[1])),True)),(float(mid[0]),float(mid[1])),True) < 3.5: continue
        lines.append([round(p0[0], 1), round(p0[1], 1), round(mid[0], 1), round(mid[1], 1), round(p1[0], 1), round(p1[1], 1), round(T, 1)])
    lines = sorted(lines, key=lambda q: -np.hypot(q[4] - q[0], q[5] - q[1]))[:7]
    def quad(mask, minA):
        cs = comps(mask, minA)
        if not cs: return None
        c = cs[0]; ap = cv2.approxPolyDP(c, .02 * cv2.arcLength(c, True), True)[:, 0, :]
        if len(ap) != 4: ap = cv2.boxPoints(cv2.minAreaRect(c))
        return [[round(float(a), 1), round(float(b), 1)] for a, b in ap]
    paper = (v > .86) & (s < .13) & (np.maximum(np.maximum(im[..., 0], im[..., 1]), im[..., 2]) < 250)
    desk = (h >= 10) & (h <= 40) & (s > .35) & (v > .35) & (v < .7)
    whisky = (h >= 15) & (h <= 45) & (s > .7) & (v > .45)
    extra = {}
    if name in ('sign', 'push', 'flat'):
        pm = cv2.morphologyEx(m(paper) & ~cv2.dilate(smask | dmask, k5, iterations=2), cv2.MORPH_OPEN, k5)
        q = quad(pm, 1500)
        if q: extra['paper'] = q
    if name == 'push':
        q = quad(cv2.morphologyEx(m(desk), cv2.MORPH_OPEN, k5), 3000)
        if q: extra['desk'] = q
    if name == 'glass':
        cs = comps(cv2.morphologyEx(m(whisky), cv2.MORPH_OPEN, k3), 200)
        if cs: x, y, w, hh = cv2.boundingRect(cs[0]); extra['whisky'] = [x, y, w, hh]
    if other and name in ('sign', 'phone'):
        pts = np.vstack([c[:, 0, :] for c in other]).astype(np.float32)
        (cx, cy), (rw, rh), a = cv2.minAreaRect(pts)
        L, T, ang = (rw, rh, np.deg2rad(a)) if rw >= rh else (rh, rw, np.deg2rad(a + 90))
        u = (np.cos(ang), np.sin(ang))
        if name == 'sign' and u[1] < 0: u = (-u[0], -u[1])      # у ручки ось — к кончику (вниз)
        if name == 'phone' and u[1] > 0: u = (-u[0], -u[1])     # у телефона ось — к верху экрана
        extra['pen' if name == 'sign' else 'phone'] = [round(cx, 1), round(cy, 1), round(L, 1), round(T, 1), round(float(np.arctan2(u[1], u[0])), 4)]
    props = []
    for c in other:
        (cx, cy), (rw, rh), a = cv2.minAreaRect(c)
        props.append({'c': [round(cx, 1), round(cy, 1)], 'wh': [round(rw, 1), round(rh, 1)], 'a': round(a, 1), 'area': int(cv2.contourArea(c)), 'poly': poly(c, 1.5)})
    res[name] = {'box': [x0, y0, x1, y1], 'skin': [poly(c) for c in sk], 'sleeve': [poly(c) for c in sl], 'cuff': [poly(c) for c in cf], 'lines': lines, 'props': props, 'extra': extra}
    for c in sl: cv2.drawContours(dbg, [c], -1, (60, 60, 70), -1)
    for c in cf: cv2.drawContours(dbg, [c], -1, (210, 200, 240), -1)
    for c in sk: cv2.drawContours(dbg, [c], -1, (120, 170, 230), -1)
    for c in other: cv2.drawContours(dbg, [c], -1, (40, 140, 40), -1)
    for q in lines: cv2.polylines(dbg, [np.array([[q[0], q[1]], [q[2], q[3]], [q[4], q[5]]], np.int32)], False, (40, 40, 160), 2)
open(out, 'w').write('// силуэты с листа-образца Gemini (только форма), tools: /home/user/work/h9/ext.py\nvar HAND9_ART=' + json.dumps(res, separators=(',', ':')) + ';\n')
cv2.imwrite('ext_dbg.png', dbg)
for k, q in res.items(): print(k, 'skin', [len(p) for p in q['skin']], 'sleeve', [len(p) for p in q['sleeve']], 'cuff', [len(p) for p in q['cuff']], 'lines', len(q['lines']), 'props', [(p['area'], p['wh']) for p in q['props']])
