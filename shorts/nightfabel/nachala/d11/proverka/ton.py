"""python ton.py ролик.mp4|F [a:b …] — ступеньки общего тона: средняя яркость, тени, свет и сочность прыгают на соседних кадрах без склейки"""
import sys, os, json, subprocess, importlib, cv2, numpy as np
src, A = sys.argv[1], [tuple(map(int, a.split(":"))) for a in sys.argv[2:]]
sys.argv = ["x"]
D = os.path.dirname(os.path.abspath(__file__)); t = json.load(open(D + "/../k12/karta.json"))["t"]; n = len(t)
cv2.setNumThreads(1); C = set()
for m in ['p01','p03','p04','p05','p06','p07','p08','p09','p10','p11','p12','p13','p14','p15','p16','p17','p18','p19','p20','p21']:
    try:
        for q in importlib.import_module(m).SHOTS: C.add(next(i for i, x in enumerate(t) if x >= q[1] - 1e-3))
    except Exception as e: print(m, e)
def st(im):  # 135x240, без полосы титров
    a = np.concatenate([im[:172], im[216:]]).astype("f4"); y = a @ np.array([.114, .587, .299], "f4"); s = a.max(-1) - a.min(-1)
    return [y.mean(), np.percentile(y, 10), np.percentile(y, 50), np.percentile(y, 90), s.mean()]
R = np.full((n, 5), np.nan)
if src.endswith(".mp4"):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", "scale=135:240:flags=area", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    for i in range(n):
        b = p.stdout.read(135 * 240 * 3)
        if len(b) < 97200: break
        R[i] = st(np.frombuffer(b, "u1").reshape(240, 135, 3))
else:
    for a, b in (A or [(0, n)]):
        for i in range(a, b):
            f = f"{D}/{src}/{i:05d}.jpg"
            if os.path.exists(f): R[i] = st(cv2.resize(cv2.imread(f, cv2.IMREAD_REDUCED_COLOR_4), (135, 240), interpolation=cv2.INTER_AREA))
np.save(D + "/ton_" + ("v" if src.endswith("mp4") else "F") + ".npy", R)
d = np.abs(np.diff(R, axis=0, prepend=np.nan)); H = []
for i in range(4, n - 4):
    if any(abs(i - c) <= 4 for c in C): continue
    w = np.r_[d[i-4:i], d[i+1:i+5]]
    if np.isnan(w).any() or np.isnan(d[i]).any(): continue
    m = np.median(w, 0); k = d[i] / np.maximum(1.6 * w.max(0), 0.9)
    if (k > 1).any(): H.append((float(k.max()), i, d[i].round(1).tolist()))
print("ступеньки:", len(H))
for k, i, q in sorted(H, reverse=True)[:40]: print(f"  {i} ({i/30:.2f} с) ×{k:.1f}  яркость/тени/середина/свет/сочность {q}")
