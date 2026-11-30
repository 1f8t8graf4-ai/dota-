import cv2, numpy as np, sys
def cut(path, out, glass=None, table=None, holes=None, erase=None, nodark=False, light=False, tight=False, holesL=None):
    im = cv2.imread(path); H, W = im.shape[:2]
    f = im.astype(np.int32); L = f.mean(-1); sat = f.max(-1) - f.min(-1)
    bgish = (sat < 18) & (((L > 105) & (L < (252 if light else 185))) | ((L > 45) & (L < 112)))
    if tight:  # фон ровный: только очень близкие к нему цвета (тени ткани не трогать)
        c0 = np.median(f[:8, :8].reshape(-1, 3), 0); bgish = np.abs(f - c0).max(-1) < 12
        if light: bgish |= (sat < 20) & (L > 140)  # светлый диван
    m = bgish.astype(np.uint8)
    # заливка от краёв
    n, lab = cv2.connectedComponents(m, connectivity=4)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    # линия стола (тёмная обводка) под руками: всё ниже, что соединено с фоном через неё
    dark = (L < 75) & (sat < 11)
    if nodark: dark = np.zeros_like(dark)
    bg2 = bg | dark
    n2, lab2 = cv2.connectedComponents(bg2.astype(np.uint8), connectivity=8)
    edge2 = set(np.unique(np.concatenate([lab2[0], lab2[-1], lab2[:, 0], lab2[:, -1]]))) - {0}
    bgx = np.isin(lab2, list(edge2))
    # тёмные линии фигуры, прилегающие к фону, — не трогать: вернуть те тёмные, что соседствуют с кожей/тканью
    fig = ~bgx
    fig = cv2.morphologyEx(fig.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n3, lab3, st, _ = cv2.connectedComponentsWithStats(fig)
    keep = 1 + int(np.argmax(st[1:, 4])); fig = lab3 == keep
    fig = cv2.morphologyEx(fig.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    ff = fig.copy(); mm = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, mm, (0, 0), 2)
    fig = (ff != 2)  # всё, что внутри силуэта, — фигура (тени на ткани соединялись с фоном через линии)
    # дырки внутри силуэта: серый фон (между рукой и телом) — прочь
    # контур фигуры (тёмная линия по краю) ушёл вместе с фоном — вернуть
    near = cv2.dilate(fig.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    fig = fig | (dark & near)
    bgL = float(np.median(L[bg])) if bg.any() else 140.
    hole = (~bgx) & (sat < 12) & (np.abs(L - bgL) < 14)
    nh, lh, sh, _ = cv2.connectedComponentsWithStats(hole.astype(np.uint8))
    for i in range(1, nh):
        x, y, w, h, ar = sh[i]
        if ar > 300 and holes and any(x >= b[0] and y >= b[1] and x + w <= b[2] and y + h <= b[3] for b in holes): fig &= ~(lh == i)
    for b in (erase or []): fig[b[1]:b[3], b[0]:b[2]] = False
    for b in (holesL or []):  # светлые дырки (диван между рукой и телом) в рамке
        sub = ((sat < 20) & (L > 140))[b[1]:b[3], b[0]:b[2]].astype(np.uint8)
        nn, ll, ss, _ = cv2.connectedComponentsWithStats(sub)
        for i in range(1, nn):
            if ss[i][4] > 400: fig[b[1]:b[3], b[0]:b[2]][ll == i] = False
    if table:  # стол на картинке (эллипс + бортик): нейтральный серый — прочь, стакан не трогаем
        cx, cy, rx, ry, dep = table; YY, XX = np.mgrid[0:H, 0:W]
        inT = (((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2 <= 1.0) | ((np.abs(XX - cx) <= rx) & (YY >= cy) & (YY <= cy + dep + ry))
        body = ((sat >= 16) | (L >= 125)) & ~inT | ((f[..., 2] - f[..., 0] > 18) & (sat >= 16))  # кожа/ткань
        nearB = cv2.dilate(body.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        tb = inT & (sat < 14) & (L < 125) & ~(nearB & (L < 40))
        if glass:  # в рамке стакана — только стол снаружи стекла (связан с краем рамки)
            gx0, gy0, gx1, gy1 = glass; sub = (inT & (sat < 14) & (L < 125) & (L > 40))[gy0:gy1, gx0:gx1].astype(np.uint8)
            nn, ll = cv2.connectedComponents(sub, connectivity=4)
            ed = set(np.unique(np.concatenate([ll[0], ll[-1], ll[:, 0], ll[:, -1]]))) - {0}
            keepin = np.isin(ll, list(ed)); tb[gy0:gy1, gx0:gx1] = keepin
        fig &= ~tb
        fig = cv2.morphologyEx(fig.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
        n4, lab4, st4, _ = cv2.connectedComponentsWithStats(fig.astype(np.uint8)); fig = lab4 == 1 + int(np.argmax(st4[1:, 4]))
    a = cv2.GaussianBlur(fig.astype(np.float32), (3, 3), 0)
    out_im = np.dstack([im, (a * 255).astype(np.uint8)])
    cv2.imwrite(out, out_im)
    v = im.copy(); v[~fig] = (255, 0, 255); cv2.imwrite(out.replace('.png', '_v.jpg'), v)
if __name__ == '__main__':
    import json
    o = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
    cut(sys.argv[1], sys.argv[2], o.get('glass'), o.get('table'), o.get('holes'), o.get('erase'), o.get('nodark', False), o.get('light', False), o.get('tight', False), o.get('holesL'))
