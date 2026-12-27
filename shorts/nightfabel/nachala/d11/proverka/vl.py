"""python -I vl.py ролик.mp4 выход.jpg столбцов ширина a:b:шаг — лист кадров из готового ролика по номерам"""
import sys, cv2, numpy as np
f, o, n, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
I = []
for a in sys.argv[5:]:
    q = [int(x) for x in a.split(":")]; I += list(range(*q)) if len(q) == 3 else [q[0]]
v = cv2.VideoCapture(f); v.set(cv2.CAP_PROP_POS_FRAMES, I[0]); i = I[0]; R = []; S = set(I)
while i <= I[-1]:
    ok = v.grab()
    if not ok: break
    if i in S:
        _, im = v.retrieve(); im = cv2.resize(im, (w, w * 16 // 9), interpolation=cv2.INTER_AREA); s = f"{i}  {i/30:.2f}"
        cv2.putText(im, s, (5, 18), 0, 0.5, (0, 0, 0), 4), cv2.putText(im, s, (5, 18), 0, 0.5, (255, 255, 255), 1); R.append(im)
    i += 1
while len(R) % n: R.append(np.zeros_like(R[0]))
cv2.imwrite(o, np.vstack([np.hstack(R[i:i + n]) for i in range(0, len(R), n)]), [1, 90])
