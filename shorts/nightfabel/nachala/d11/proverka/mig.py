"""python mig.py a:b [a:b …] — ищет мигания в чистовых кадрах F: что есть в кадре и чего нет у обоих соседей даже с поправкой на движение; ещё скачки и застывшие места"""
import sys, os, json, importlib, cv2, numpy as np
A = sys.argv[1:]; sys.argv = ["x"]
D = os.path.dirname(os.path.abspath(__file__)); F = D + "/F"
t = json.load(open(D + "/../k12/karta.json"))["t"]
cv2.setNumThreads(1)
C = set()
for m in ['p01','p03','p04','p05','p06','p07','p08','p09','p10','p11','p12','p13','p14','p15','p16','p17','p18','p19','p20','p21']:
    try:
        for q in importlib.import_module(m).SHOTS:
            C.add(next(i for i, x in enumerate(t) if x >= q[1] - 1e-3))
    except Exception as e: print(m, e)
rd = lambda i: cv2.GaussianBlur(cv2.resize(cv2.imread(f"{F}/{i:05d}.jpg", cv2.IMREAD_REDUCED_COLOR_4), (270, 480)), (0, 0), 0.9) if os.path.exists(f"{F}/{i:05d}.jpg") else None
fl = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
Y, X = np.mgrid[0:480, 0:270].astype("f4")
def war(a, f): return cv2.remap(a, X + f[..., 0], Y + f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
for a in A:
    a, b = map(int, a.split(":"))
    I = [rd(i) for i in range(a, b)]; G = [None if q is None else cv2.cvtColor(q, 6) for q in I]
    N = len(I); d = np.full(N, np.nan); r = []
    for i in range(1, N):
        if I[i] is None or I[i-1] is None: continue
        d[i] = np.abs(I[i].astype("f4") - I[i-1])[:345].mean()
    for i in range(1, N - 1):
        if any(I[i+j] is None for j in (-1, 0, 1)) or any(abs(a + i - c) <= 3 for c in C): continue
        z = I[i].astype("f4")
        e = [np.abs(war(I[i+j], fl.calc(G[i], G[i+j], None)).astype("f4") - z).max(2) for j in (-1, 1)]
        e += [cv2.blur(x_, (3, 3)) for x_ in (np.abs(I[i+j].astype("f4") - z).max(2) for j in (-1, 1))]
        q = np.minimum(np.minimum(e[0], e[1]), np.minimum(e[2], e[3])); q[345:430] = 0
        u = cv2.blur(np.maximum(q - 5, 0), (20, 20)); y_, x_ = np.unravel_index(u.argmax(), u.shape)
        r.append((float(u.max()), a + i, x_ * 4, y_ * 4))
    print(f"{a}:{b} разница соседних: медиана {np.nanmedian(d):.2f}, стоячих (<0,25) {int(np.nansum(d < 0.25))}")
    r.sort(reverse=True)
    print("  мигания:", ", ".join(f"{i} ({i/30:.2f} с, {v:.0f} у {x_},{y_})" for v, i, x_, y_ in r[:12]) or "нет")
    k = [i for i in range(2, N - 2) if d[i] == d[i] and d[i] > 3.2 * np.nanmedian(d[max(0, i-6):i+7]) and d[i] > 3 and not any(abs(a + i - c) <= 3 for c in C)]
    print("  скачки:", ", ".join(f"{a+i} ({(a+i)/30:.2f} с, {d[i]:.1f})" for i in k[:14]) or "нет")
