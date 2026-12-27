"""python -I ls2.py выход.jpg столбцов ширина x0 y0 x1 y1 a:b:шаг|кадр …  — то же, но вырезка кадра (доли 0…1)"""
import sys, os, cv2, numpy as np
o, n, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
x0, y0, x1, y1 = map(float, sys.argv[4:8])
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "F")
I = []
for a in sys.argv[8:]:
    q = [int(x) for x in a.split(":")]
    I += list(range(*q)) if len(q) == 3 else [q[0]]
R = []
for i in I:
    im = cv2.imread(f"{F}/{i:05d}.jpg")
    if im is None:
        im = np.zeros((1920, 1080, 3), "u1")
    H, W = im.shape[:2]
    im = im[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]
    im = cv2.resize(im, (w, int(im.shape[0] * w / im.shape[1])), interpolation=cv2.INTER_AREA)
    s = f"{i}  {i/30:.2f}"
    cv2.putText(im, s, (5, 18), 0, 0.5, (0, 0, 0), 4), cv2.putText(im, s, (5, 18), 0, 0.5, (255, 255, 255), 1)
    R.append(im)
while len(R) % n: R.append(np.zeros_like(R[0]))
cv2.imwrite(o, np.vstack([np.hstack(R[i:i + n]) for i in range(0, len(R), n)]), [1, 90])
