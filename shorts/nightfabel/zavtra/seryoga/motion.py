"""Движение на экране так же, как в optic/flow.py: шаг 0,1 с, кадр 288×512, верхние 328 строк (без титров),
медиана смещения контрастных точек в % ширины кадра. Все ролики сначала приводятся к 30 к/с.
python3 motion.py <имя> <видео> [первые N секунд]. Нужен opencv-python-headless."""
import sys, subprocess, numpy as np, cv2 as cv
cv.setNumThreads(1)
def read(path, t=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-t", str(t)] if t else []) + ["-i", path, "-vf", "fps=30,scale=288:512", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 512, 288)
    out, old = [], None
    for i in range(0, len(fr), 3):
        y = fr[i][:328].copy()
        if old is not None:
            pts = cv.goodFeaturesToTrack(old, 240, 0.006, 6)
            if pts is None:
                old = y; continue
            q, st, err = cv.calcOpticalFlowPyrLK(old, y, pts, None, winSize=(17, 17), maxLevel=3)
            back, s2, e = cv.calcOpticalFlowPyrLK(y, old, q, None, winSize=(17, 17), maxLevel=3)
            good = (np.linalg.norm(back - pts, axis=2) < 1.2) & (st == 1) & (s2 == 1) & (err < 24)
            dist = np.linalg.norm(q[good] - pts[good], axis=1)
            if len(dist) > 16:
                out.append(float(np.median(dist)) * 100 / 288)
        old = y
    return np.array(out)
name, path = sys.argv[1], sys.argv[2]
t = float(sys.argv[3]) if len(sys.argv) > 3 else None
a = read(path, t)
print(name, "годных пар", len(a), "медиана", round(float(np.median(a)), 2), "четверти", np.round(np.percentile(a, [25, 75]), 2).tolist(),
      "доля почти стоячих (<0,3)", round(float((a < 0.3).mean() * 100), 1), "%")
