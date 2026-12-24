"""Быстрый черновик в движении: cher.py модуль выход.mp4 масштаб к/с с по процессов (под чистовой просчёт, на низком приоритете)."""
import os, subprocess, sys, time
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../d5"))
import go
G = go.go4
G.NMAX = int(os.environ.get("MB", G.NMAX))
k, out, z, fps, a, b, n = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7])
OW = int(round(1080 * z / 2) * 2)
def job(t):
    return G.frame(k, t, z, True, OW)
C = G.clip(k)
for i, s in enumerate(C.S):
    e = C.S[i + 1][1] if i + 1 < len(C.S) else 1e9
    if s[1] < b and e > a:
        G.build(s)
T = [i / fps for i in range(int(round(a * fps)), int(round(b * fps)))]
OH = OW * 16 // 9
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(fps), "-i", "-", "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
from multiprocessing import Pool
s0 = time.time()
with Pool(n) as p:
    for i, im in enumerate(p.imap(job, T, 1)):
        ff.stdin.write(im.tobytes())
        if i % 40 == 39:
            print(i + 1, "/", len(T), "%.0f с" % (time.time() - s0), flush=True)
ff.stdin.close(); ff.wait()
print("готово", len(T), "%.0f с" % (time.time() - s0), flush=True)
