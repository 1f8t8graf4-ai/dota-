# Замер «действия в кадре» и «бита» у ролика (13.12, разбор Династии и GPT).
# python3 -I tools/dyn/action_beat.py <ролик.mp4> <выход.npz> [asr.json] [--from S --to S] [--music trek.mp3@старт]
# Картинка: разница соседних кадров (склейки и удары), оптический поток DIS:
#   камера = аффинная подгонка потока, «действие» = остаток после камеры (что двигается само).
# Звук: огибающая ударов в басу 35–120 Гц, темп автокорреляцией, доли — динамикой (как у Эллиса).
import sys, json, subprocess, numpy as np, cv2

def arg(name, dflt=None):
    a = sys.argv
    return a[a.index(name) + 1] if name in a else dflt

V, OUT = sys.argv[1], sys.argv[2]
ASR = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith('--') else None
T0 = float(arg('--from', 0)); T1 = arg('--to'); T1 = float(T1) if T1 else None
MUS = arg('--music')          # отдельный трек для сетки бита: путь@старт (сек)
ROWS = arg('--rows', '0.06,0.56')  # какие строки кадра считать (без HUD и субтитров)
r0, r1 = [float(x) for x in ROWS.split(',')]

def probe(v):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height,r_frame_rate', '-show_entries', 'format=duration',
                        '-of', 'json', v], capture_output=True, text=True).stdout
    j = json.loads(o); s = j['streams'][0]
    a, b = s['r_frame_rate'].split('/')
    return s['width'], s['height'], float(a) / float(b), float(j['format']['duration'])

W0, H0, FPS, DUR = probe(V)
if T1 is None: T1 = DUR
# если ролик двойной (A|B рядом) — берём левую половину
half = '--left' in sys.argv
w = 144; h = int(round((H0 / (W0 / 2 if half else W0)) * w / 2) * 2)
crop = f'crop=iw/2:ih:0:0,' if half else ''
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{T0}', '-to', f'{T1}', '-i', V, '-vf',
                      f'{crop}scale={w}:{h},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, h, w)
n = len(F)
ya, yb = int(h * r0), int(h * r1)
M = F[:, ya:yb, :].astype(np.float32)

# 1) разница соседних кадров
d = np.zeros(n); d[1:] = np.abs(np.diff(M, axis=0)).mean(axis=(1, 2))

# 2) поток DIS: камера (аффинно) и остаток
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
yy, xx = np.mgrid[0:yb - ya, 0:w].astype(np.float32)
X = np.stack([xx.ravel(), yy.ravel(), np.ones(xx.size, np.float32)], 1)
cam = np.zeros(n); act = np.zeros(n); actf = np.zeros(n); zoom = np.zeros(n)
for i in range(1, n):
    if d[i] > 18:   # склейка — поток бессмыслен
        cam[i] = np.nan; act[i] = np.nan; actf[i] = np.nan; continue
    fl = dis.calc(F[i - 1, ya:yb], F[i, ya:yb], None)
    U = fl[..., 0].ravel(); Vv = fl[..., 1].ravel()
    cu, _, _, _ = np.linalg.lstsq(X, U, rcond=None); cv_, _, _, _ = np.linalg.lstsq(X, Vv, rcond=None)
    pu = X @ cu; pv = X @ cv_
    cam[i] = np.sqrt(pu ** 2 + pv ** 2).mean()
    zoom[i] = (cu[0] + cv_[1]) / 2          # расширение = наезд
    res = np.sqrt((U - pu) ** 2 + (Vv - pv) ** 2)
    act[i] = res.mean(); actf[i] = (res > 0.5).mean()
# в долях ширины кадра за секунду
k = FPS / w
camS = cam * k * 100; actS = act * k * 100

# 3) склейки / удары картинки
def peaks(x, th_abs, th_rel, gap):
    ev = []
    med = np.array([np.median(x[max(0, i - 15):i + 16]) for i in range(len(x))])
    for i in range(1, len(x)):
        if x[i] >= th_abs and x[i] >= th_rel * med[i] and x[i] == x[max(0, i - 3):i + 4].max():
            if not ev or i - ev[-1] >= gap: ev.append(i)
    return ev
cuts = peaks(d, 18, 3.0, 6)      # жёсткая смена картинки
hits = peaks(d, 6, 3.0, 6)       # любые резкие события (склейки, удары, вспышки, резкий наезд)

res = {'file': V.split('/')[-1], 'fps': FPS, 'n': n, 'dur': n / FPS, 'from': T0}
res['cuts'] = [i / FPS for i in cuts]; res['hits'] = [i / FPS for i in hits]
seg = [0] + cuts + [n]
L = np.diff(seg) / FPS
res['shot_med'] = float(np.median(L)); res['shots'] = len(L)
ok = ~np.isnan(actS)
res['cam_med'] = float(np.nanmedian(camS)); res['act_med'] = float(np.nanmedian(actS))
res['actf_med'] = float(np.nanmedian(actf))
res['still'] = float(((camS[ok] < 0.6) & (actS[ok] < 0.6)).mean())      # кадр почти стоит
res['cam_only'] = float(((camS[ok] >= 0.6) & (actS[ok] < 0.6)).mean())  # едет только камера
res['act_on'] = float((actS[ok] >= 0.6).mean())                          # в кадре что-то движется само

# 4) звук и бит
SR = 22050
if MUS:
    p, st = MUS.split('@')
    au = subprocess.run(['ffmpeg', '-v', 'error', '-ss', st, '-t', f'{T1 - T0}', '-i', p, '-ac', '1', '-ar', str(SR),
                         '-f', 'f32le', '-'], capture_output=True).stdout
else:
    au = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{T0}', '-to', f'{T1}', '-i', V, '-vn', '-ac', '1', '-ar',
                         str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
a = np.frombuffer(au, '<f4').astype(np.float64)
res['has_audio'] = len(a) > SR * 0.5
if res['has_audio']:
    hop, nf = 256, 2048
    fr = (len(a) - nf) // hop
    idx = np.arange(nf)[None, :] + hop * np.arange(fr)[:, None]
    S = np.abs(np.fft.rfft(a[idx] * np.hanning(nf), axis=1))
    fq = np.fft.rfftfreq(nf, 1 / SR)
    lo = S[:, (fq >= 35) & (fq <= 120)].sum(1)
    le = np.log(lo + 1e-6)
    o = np.maximum(0, np.diff(le, prepend=le[0]))
    fl = np.log(S[:, (fq >= 30) & (fq <= 8000)] + 1e-6)
    flux = np.maximum(0, np.diff(fl, axis=0, prepend=fl[:1])).mean(1)
    fo = SR / hop
    def norm(x):
        x = np.convolve(x, np.hanning(5) / np.hanning(5).sum(), 'same'); return x / (x.std() + 1e-9)
    on = norm(o) + 0.5 * norm(flux)
    # темп
    oc = on - on.mean(); ac = np.correlate(oc, oc, 'full')[len(oc) - 1:]
    bpms = np.arange(60, 200.1, 0.25); lags = 60 / bpms * fo
    acv = np.interp(lags, np.arange(len(ac)), ac)
    prior = np.exp(-0.5 * (np.log2(bpms / 115) / 0.9) ** 2)
    sc = acv * prior
    bpm = float(bpms[np.argmax(sc)])
    P = 60 / bpm * fo
    # доли — динамикой
    nn = len(on); score = on.copy(); back = -np.ones(nn, int)
    taus = np.arange(int(P * 0.5), int(P * 2) + 1)
    pen = -100 * np.log(taus / P) ** 2
    for t in range(nn):
        pr = t - taus; m = pr >= 0
        if m.any():
            c = score[pr[m]] + pen[m]; j = np.argmax(c)
            if c[j] > 0: score[t] = on[t] + c[j]; back[t] = pr[m][j]
    t = nn - 1 - int(P) + int(np.argmax(score[nn - 1 - int(P):]))
    bt = [t]
    while back[t] >= 0: t = back[t]; bt.append(t)
    beats = np.array(bt[::-1]) / fo
    res['bpm'] = bpm; res['beats'] = beats.tolist()
    # насколько доли попадают в удары (сила бита)
    bi = (beats * fo).astype(int); bi = bi[bi < nn]
    res['beat_conf'] = float(on[bi].mean() / on.mean())
    # громкость по 0,1 с
    rms = np.sqrt(np.convolve(a ** 2, np.ones(SR // 10) / (SR // 10), 'same'))[::SR // 10]
    res['rms_db'] = (20 * np.log10(rms + 1e-9)).tolist()

    def align(ev, grid, per=None):
        ev = np.asarray(ev); grid = np.asarray(grid)
        if len(ev) == 0 or len(grid) == 0: return None
        def offs(e):
            j = np.searchsorted(grid, e); c = []
            for x in e:
                k2 = np.searchsorted(grid, x)
                cand = [grid[m] for m in (k2 - 1, k2) if 0 <= m < len(grid)]
                c.append(min((x - g for g in cand), key=abs))
            return np.array(c)
        ob = offs(ev)
        hit = float((np.abs(ob) <= 0.05).mean())
        # случайный сдвиг тех же событий — сколько попаданий «само»
        rng = np.random.default_rng(1); nul = []
        span = ev.max() - ev.min() + 1
        for _ in range(300):
            sh = ev + rng.uniform(-0.6, 0.6)
            nul.append((np.abs(offs(sh)) <= 0.05).mean())
        return {'n': len(ev), 'hit50': hit, 'null50': float(np.mean(nul)), 'med_abs_ms': float(np.median(np.abs(ob)) * 1000),
                'offs_ms': (ob * 1000).round(1).tolist()}
    res['cuts_vs_beat'] = align(res['cuts'], beats)
    res['hits_vs_beat'] = align(res['hits'], beats)
    halfb = np.sort(np.concatenate([beats, (beats[:-1] + beats[1:]) / 2]))
    res['hits_vs_halfbeat'] = align(res['hits'], halfb)

# 5) голос (слова из распознавания)
if ASR:
    j = json.load(open(ASR)); W = []; PH = []
    prev_end = -9
    for sg in j['segs']:
        for wd in sg['w']:
            a0 = wd[0] - T0
            if 0 <= a0 <= T1 - T0:
                W.append(a0)
                if a0 - prev_end > 0.25: PH.append(a0)
            prev_end = wd[1] - T0
    res['words'] = W; res['phrases'] = PH
    if res['has_audio']:
        pass
    def align2(ev, grid):
        ev = np.asarray(ev); grid = np.asarray(grid)
        if len(ev) == 0 or len(grid) == 0: return None
        def offs(e):
            o2 = []
            for x in e:
                k2 = np.searchsorted(grid, x)
                cand = [grid[m] for m in (k2 - 1, k2) if 0 <= m < len(grid)]
                o2.append(min((x - g for g in cand), key=abs))
            return np.array(o2)
        ob = offs(ev); rng = np.random.default_rng(2); nul = []
        for _ in range(300): nul.append((np.abs(offs(ev + rng.uniform(-0.6, 0.6))) <= 0.05).mean())
        return {'n': len(ev), 'hit50': float((np.abs(ob) <= 0.05).mean()), 'null50': float(np.mean(nul)),
                'med_abs_ms': float(np.median(np.abs(ob)) * 1000), 'offs_ms': (ob * 1000).round(1).tolist()}
    res['hits_vs_word'] = align2(res['hits'], W)
    res['hits_vs_phrase'] = align2(res['hits'], PH)
    res['cuts_vs_phrase'] = align2(res['cuts'], PH)

np.savez_compressed(OUT, d=d, cam=camS, act=actS, actf=actf, zoom=zoom, fps=FPS)
json.dump(res, open(OUT.replace('.npz', '.json'), 'w'), ensure_ascii=False)
keys = ['file', 'dur', 'shots', 'shot_med', 'cam_med', 'act_med', 'actf_med', 'still', 'cam_only', 'act_on', 'bpm', 'beat_conf']
print(json.dumps({k2: (round(res[k2], 3) if isinstance(res.get(k2), float) else res.get(k2)) for k2 in keys}, ensure_ascii=False))
for k2 in ['cuts_vs_beat', 'hits_vs_beat', 'hits_vs_halfbeat', 'hits_vs_word', 'hits_vs_phrase', 'cuts_vs_phrase']:
    if res.get(k2): print(' ', k2, {x: (round(y, 3) if isinstance(y, float) else y) for x, y in res[k2].items() if x != 'offs_ms'})
