"""Ротоскоп кодом (10.12; Андрей: «сделай Макса, интересно, что получится, фотки есть»).
Кадры фильма → рисованный кадр как в «Помутнении»: яркость сводится в 4 ровных тона (с памятью — без мерцания),
цвет берётся сильно размытым (кожа остаётся кожей, без «камуфляжа»), тонкие контуры, зерно бумаги.
Окно 1:1 (1080×1080), камера ведёт лицо по ключам.
    python3 roto.py <вход.mp4> <выход_папка> [A|B]   A — цвет, B — нуар (ч/б в 4 тона + огонёк цветом)
Кадры фильма в ролик не идут — только как основа рисунка."""
import sys, os, cv2, numpy as np

src, out = sys.argv[1], sys.argv[2]
mode = sys.argv[3] if len(sys.argv) > 3 else 'A'
os.makedirs(out, exist_ok=True)
Y0, Y1 = 138, 940                      # кадр без чёрных полос
CW = Y1 - Y0                           # окно 1:1
W, H = 540, 540                        # считаем в половине, выводим 1080×1080
STEP = 2                               # 60 → 30 к/с

cap = cv2.VideoCapture(src)
frames, i = [], 0
while True:
    ok, f = cap.read()
    if not ok: break
    if i % STEP == 0: frames.append(f[Y0:Y1])
    i += 1
n = len(frames)
# камера: ключи (секунда куска → центр лица по x в кадре 1920), сняты по листу кадров
KEYS = [(0, 1140), (1, 930), (2, 890), (3, 960), (4, 700), (5, 760), (6, 790), (7, 1040), (8, 1190), (9, 1230), (10, 1130), (11, 1120)]
if os.environ.get('KEYS'): KEYS = [tuple(map(float, k.split(':'))) for k in os.environ['KEYS'].split(',')]
cx = np.interp(np.arange(n) / (60 / STEP), [k[0] for k in KEYS], [k[1] for k in KEYS])
k = 25; cxs = np.convolve(np.pad(cx, k // 2, mode='edge'), np.ones(k) / k, mode='valid')[:n]
FW = frames[0].shape[1]

def crop(f, c):
    x0 = int(np.clip(c - CW / 2, 0, FW - CW))
    return cv2.resize(f[:, x0:x0 + CW], (W, H), interpolation=cv2.INTER_AREA)

# тона: пороги по яркости L (0..255) и значения тонов
TH = np.array([48, 100, 172], np.float32)
TV_A = np.array([34, 88, 162, 232], np.float32)
TV_B = np.array([[20, 17, 19], [62, 58, 60], [140, 137, 138], [226, 223, 216]], np.float32)
HYS = 9
prev = None
rng = np.random.default_rng(1)
grain = rng.random((H * 2 + 64, W * 2 + 64)).astype(np.float32) - .5
yy, xx = np.mgrid[0:H * 2, 0:W * 2]
vig = (1 - (((xx / (W * 2) - .5) ** 2 + (yy / (H * 2) - .5) ** 2) * .9)).astype(np.float32)
ONLY = set(map(int, os.environ['ONLY'].split(','))) if os.environ.get('ONLY') else None
for j, f in enumerate(frames):
    if ONLY is not None and j not in ONLY: continue
    c = crop(f, cxs[j])
    s = c
    for _ in range(4): s = cv2.bilateralFilter(s, 9, 55, 9)
    lab = cv2.cvtColor(s, cv2.COLOR_BGR2LAB).astype(np.float32)
    DS = int(os.environ.get('DS', 4))   # тени решаем на мелкой картинке и плавно растягиваем — края форм гладкие, как вектор
    Lsm = cv2.GaussianBlur(cv2.resize(lab[..., 0], (W // DS, H // DS), interpolation=cv2.INTER_AREA), (0, 0), 1.0)
    L = cv2.resize(Lsm, (W, H), interpolation=cv2.INTER_CUBIC)
    band = (L[..., None] > TH).sum(-1)
    if prev is not None:   # держим прошлый тон, пока яркость не ушла за порог с запасом
        lo = np.where(prev > 0, TH[np.clip(prev - 1, 0, 2)] - HYS, -1e9)
        hi = np.where(prev < 3, TH[np.clip(prev, 0, 2)] + HYS, 1e9)
        band = np.where((L > lo) & (L < hi), prev, band)
    band = band.astype(np.int64)
    prev = band
    if mode == 'A':
        ab = cv2.GaussianBlur(lab[..., 1:], (0, 0), 10)
        ab = 128 + (ab - 128) * 1.6
        Lq = TV_A[band]
        img = cv2.cvtColor(np.dstack([Lq, ab]).clip(0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
    else:
        img = TV_B[band].copy()
    # контуры по сглаженной яркости
    e = cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(c, cv2.COLOR_BGR2GRAY), (0, 0), 1.6), 34, 88)
    num, cc, st, _ = cv2.connectedComponentsWithStats(e, 8)
    e[(st[:, cv2.CC_STAT_AREA] < 60)[cc]] = 0
    e = cv2.GaussianBlur(e.astype(np.float32) / 255, (3, 3), 0)[..., None]
    ink = np.array([24, 18, 22], np.float32)
    img = img * (1 - e * .8) + ink * e * .8
    if mode == 'B':   # огонёк, пламя зажигалки, уголёк — цветом
        hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
        m = ((hsv[..., 0] < 25) & (hsv[..., 1] > 110) & (hsv[..., 2] > 160)).astype(np.float32)
        m = cv2.GaussianBlur(m, (0, 0), 3)[..., None].clip(0, 1)
        img = img * (1 - m) + np.array([40, 130, 255], np.float32) * m
    big = cv2.resize(img.clip(0, 255).astype(np.uint8), (W * 2, H * 2), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    o = (j * 37) % 64
    big = big * vig[..., None] + grain[o:o + H * 2, o:o + W * 2][..., None] * 16
    cv2.imwrite(os.path.join(out, f'f{j:04d}.png'), big.clip(0, 255).astype(np.uint8))
print('кадров', n)
