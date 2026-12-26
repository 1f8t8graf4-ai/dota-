"""Лента кадров с временем: lenta.py ролик.mp4 начало шаг выход.jpg [штук в ряду]. Склейка готовых картинок в ряд: lenta.py ряд выход.jpg а.jpg б.jpg …"""
import sys
import cv2
import numpy as np

if sys.argv[1] == "ряд":
    L = [x for x in (cv2.imread(f) for f in sys.argv[3:]) if x is not None]
    h = min(x.shape[0] for x in L)
    cv2.imwrite(sys.argv[2], np.hstack([x[:h] for x in L]), [1, 92])
    print(len(L), "кадров", L[0].shape)
    sys.exit()
f, t0, st, out = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
w = int(sys.argv[5]) if len(sys.argv) > 5 else 9
c, K, i = cv2.VideoCapture(f), [], 0
while True:
    ok, a = c.read()
    if not ok:
        break
    if i % st == 0:
        a = cv2.resize(a, (270, 480), interpolation=cv2.INTER_AREA)
        cv2.putText(a, "%.2f" % (t0 + i / 30), (6, 20), 0, 0.5, (255, 255, 255), 2)
        K.append(a)
    i += 1
while len(K) % w:
    K.append(np.zeros_like(K[0]))
cv2.imwrite(out, np.vstack([np.hstack(K[j : j + w]) for j in range(0, len(K), w)]), [1, 88])
print(i, "кадров")
