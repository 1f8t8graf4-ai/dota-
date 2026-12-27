"""python -I ls_.py выход.jpg столбцов ширина a:b:шаг|кадр …  — лист из чистовых кадров F с номерами и секундой ролика"""
import sys, os, cv2, numpy as np
o, n, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "F")
I = []
for a in sys.argv[4:]:
    q = [int(x) for x in a.split(":")]
    I += list(range(*q)) if len(q) == 3 else [q[0]]
R = []
for i in I:
    im = cv2.imread(f"{F}/{i:05d}.jpg", cv2.IMREAD_REDUCED_COLOR_2 if w <= 540 else 1)
    if im is None:
        im = np.zeros((960, 540, 3), "u1")
    im = cv2.resize(im, (w, w * 16 // 9), interpolation=cv2.INTER_AREA)
    s = f"{i}  {i/30:.2f}"
    cv2.putText(im, s, (5, 18), 0, 0.5, (0, 0, 0), 4), cv2.putText(im, s, (5, 18), 0, 0.5, (255, 255, 255), 1)
    R.append(im)
while len(R) % n: R.append(np.zeros_like(R[0]))
cv2.imwrite(o, np.vstack([np.hstack(R[i:i + n]) for i in range(0, len(R), n)]), [1, 90])
