# Картинка Gemini «оба в комнате»: стол поднимаем к рукам, кисти — поверх стола. Всё в полном разрешении 1080.
import cv2, numpy as np, sys, os
D = os.path.dirname(os.path.abspath(__file__)) + '/..'
src = cv2.imread(D + '/src/scene.jpg'); K = 1080 / src.shape[1]
big = cv2.resize(src, (1080, round(src.shape[0] * K)), interpolation=cv2.INTER_LANCZOS4)
bl = cv2.GaussianBlur(big, (0, 0), 1.4); big = cv2.addWeighted(big, 1.5, bl, -.5, 0)
im = big.astype(np.float32) / 255.; H0, W0 = im.shape[:2]
f = big.astype(int); L = f.mean(-1); sat = f.max(-1) - f.min(-1); warm = (f[..., 2] - f[..., 0] > 18)
CX, CY, RX, RY, RIM, BOT = 286 * K, 799 * K, 292 * K, 112 * K, 46 * K, 957 * K
def tmask(cx, cy, rx, ry, rim, shrink=0.):
    m = np.zeros((H0, W0), np.float32); s = 4
    cv2.ellipse(m, (int(cx * s), int(cy * s)), (int((rx - shrink) * s), int((ry - shrink) * s)), 0, 0, 360, 1, -1, cv2.LINE_AA, 2)
    cv2.ellipse(m, (int(cx * s), int((cy + rim) * s)), (int(rx * s), int(ry * s)), 0, 0, 360, 1, -1, cv2.LINE_AA, 2)
    xs = np.abs(np.arange(W0) - cx) < rx; m[int(cy):int(cy + rim)] = np.maximum(m[int(cy):int(cy + rim)], xs.astype(np.float32))
    return m
SX = float(sys.argv[1]) if len(sys.argv) > 1 else 1.12; SY = float(sys.argv[2]) if len(sys.argv) > 2 else 1.32
M = np.array([[SX, 0, CX - SX * CX], [0, SY, BOT - SY * BOT]], np.float32)
# верх стола без старого тонкого ободка по заднему краю (он рвётся при растяжке) — дорисуем свой
T0 = tmask(CX, CY, RX, RY, RIM, shrink=6)
tab = cv2.warpAffine(im * T0[..., None], M, (W0, H0), flags=cv2.INTER_CUBIC)
ta = cv2.warpAffine(T0, M, (W0, H0), flags=cv2.INTER_LINEAR)
out = im * (1 - ta[..., None]) + tab
# новый ровный ободок по заднему краю: тёмная линия + хромовый блик
ncx, ncy, nrx, nry = CX, BOT + (CY - BOT) * SY, (RX - 6) * SX, (RY - 6) * SY
rim = np.zeros((H0, W0), np.float32); hl = np.zeros((H0, W0), np.float32)
cv2.ellipse(rim, (int(ncx * 4), int(ncy * 4)), (int(nrx * 4), int(nry * 4)), 0, 180, 360, 1, int(5 * 4 / 4), cv2.LINE_AA, 2)
cv2.ellipse(hl, (int(ncx * 4), int((ncy + 3) * 4)), (int(nrx * 4), int(nry * 4)), 0, 180, 360, 1, 3, cv2.LINE_AA, 2)
rim = cv2.GaussianBlur(rim, (0, 0), .9); hl = cv2.GaussianBlur(hl, (0, 0), .8)
out = out * (1 - rim[..., None] * .75) + np.array([.42, .40, .38], np.float32) * rim[..., None] * .75
out = out * (1 - hl[..., None] * .8) + np.array([.97, .97, .95], np.float32) * hl[..., None] * .8
ta = np.maximum(ta, rim)
# кисти, манжеты, стакан — поверх стола; светлое вокруг (диван, стол) не берём
skin = warm & (L > 80)
near = cv2.dilate(skin.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
light = (L > 165) & (sat < 30)
hand = (skin | (near & ~light & (L < 120))).astype(np.float32)
box = np.zeros((H0, W0), bool); box[int(575 * K):int(675 * K), int(40 * K):int(470 * K)] = True
hand[~box] = 0
navy = (f[..., 0] - f[..., 2] > 6) & (L < 110) & (L > 25)
r = np.zeros((H0, W0), bool); r[int(560 * K):int(634 * K), int(400 * K):int(485 * K)] = True; hand[r & navy] = 1  # рукав пиджака Вадима до манжеты — тоже на столе
for x0, y0, x1, y1 in [(48, 586, 132, 652), (326, 596, 396, 672), (418, 588, 472, 645)]:
    r = np.zeros((H0, W0), bool); r[int(y0 * K):int(y1 * K), int(x0 * K):int(x1 * K)] = True
    hand[r & (L > 78) & ~((L > 175) & (sat < 22) & ~warm & (np.arange(W0)[None, :] < 60 * K))] = 1
hand = cv2.morphologyEx(hand, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
hand = cv2.GaussianBlur(hand, (0, 0), 1.0)
sh = cv2.GaussianBlur(np.roll(hand, 7, 0), (0, 0), 7) * ta * .35
out = out * (1 - sh[..., None])
out = out * (1 - hand[..., None]) + im * hand[..., None]
o8 = (np.clip(out, 0, 1) * 255).astype(np.uint8)
cv2.imwrite(D + '/scene_moved_big.jpg', o8, [cv2.IMWRITE_JPEG_QUALITY, 93]); cv2.imwrite(D + '/scene_moved.png', o8)
np.save(D + '/scene_ta.npy', ta); np.save(D + '/scene_hand.npy', hand)
