import cv2, numpy as np, json, sys
# головы на листе: 5 компонент по x; совмещение каждой с головой на фигуре (SIFT + подобие)
def heads(sheet):
    im = cv2.imread(sheet); f = im.astype(int); L = f.mean(-1); sat = f.max(-1) - f.min(-1)
    bg = (sat < 14) & (L > 110) & (L < 190)
    fg = (~bg).astype(np.uint8); fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg)
    bb = sorted([tuple(int(v) for v in st[i][:4]) for i in range(1, n) if st[i][4] > 5000], key=lambda b: b[0])
    if len(bb) < 5:  # головы слиплись — делим поровну
        x, y, w, h = bb[0]; bb = [(x + round(i * w / 5), y, round(w / 5), h) for i in range(5)]
    return im, bb
def shift(S, b0, bi):
    # сдвиг головы i относительно головы 0 (фазовая корреляция по одинаковым окнам)
    w = max(b0[2], bi[2]) + 20; h = max(b0[3], bi[3]) + 20
    g = cv2.cvtColor(S, cv2.COLOR_BGR2GRAY).astype(np.float32)
    def win(b): x, y = b[0] - 10, b[1] - 10; return g[max(0, y):y + h, max(0, x):x + w]
    a = win(b0); c = win(bi); hh = min(a.shape[0], c.shape[0]); ww = min(a.shape[1], c.shape[1])
    (dx, dy), _ = cv2.phaseCorrelate(a[:hh, :ww], c[:hh, :ww])
    return (bi[0] - b0[0]) + dx, (bi[1] - b0[1]) + dy
def align(full, fb, sheet, hb):
    sift = cv2.SIFT_create()
    x, y, w, h = fb; A = cv2.cvtColor(full[y:y + h, x:x + w], cv2.COLOR_BGR2GRAY)
    X, Y, Wd, Hd = hb; B = cv2.cvtColor(sheet[Y:Y + Hd, X:X + Wd], cv2.COLOR_BGR2GRAY)
    ka, da = sift.detectAndCompute(A, None); kb, db = sift.detectAndCompute(B, None)
    m = cv2.BFMatcher().knnMatch(db, da, k=2); good = [p for p, q in m if p.distance < .78 * q.distance]
    src = np.float32([kb[g.queryIdx].pt for g in good]) + [X, Y]; dst = np.float32([ka[g.trainIdx].pt for g in good]) + [x, y]
    M, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=4)
    return M, int(inl.sum()), len(good)
if __name__ == '__main__':
    name, full, fb, sheet = sys.argv[1], sys.argv[2], json.loads(sys.argv[3]), sys.argv[4]
    F = cv2.imread(full); S, bb = heads(sheet)
    out = {'bb': [list(map(int, b)) for b in bb], 'M': []}
    M0, ni, ng = align(F, fb, S, bb[0]); print(name, 'head0 inl', ni, '/', ng, 'scale', round(float(np.hypot(M0[0, 0], M0[0, 1])), 3))
    for i, b in enumerate(bb):
        dx, dy = shift(S, bb[0], b) if i else (0, 0)
        T = np.array([[1, 0, -dx], [0, 1, -dy], [0, 0, 1]]); M = (np.vstack([M0, [0, 0, 1]]) @ T)[:2]
        out['M'].append(M.tolist()); print(name, i, b, 'shift', round(dx, 1), round(dy, 1))
        # проверка: наложение
        w = cv2.warpAffine(S, M, (F.shape[1], F.shape[0]))
        x, y, ww, hh = fb; v = cv2.addWeighted(F[y:y + hh, x:x + ww], .5, w[y:y + hh, x:x + ww], .5, 0); cv2.imwrite(f'{name}_al{i}.jpg', v)
    json.dump(out, open(f'{name}_heads.json', 'w'))
