"""Снимок Миши для доски Вадима: тот же Миша у своей стойки, руки на виду. Кадр → foto_misha.jpg (вырезает кроп ниже).
bash pusk.sh кадры snimok11 кадр.png 1 1 <время> ; python snimok11.py кадр.png"""
import sys

if __name__ == "__main__":
    import cv2

    a = cv2.imread(sys.argv[1])
    x, y, w = 118 + a.shape[1] - 1080, 480, 860
    cv2.imwrite("foto_misha.jpg", cv2.resize(a[y : y + round(w * 18.8 / 18), x : x + w], (760, 794), interpolation=cv2.INTER_AREA), [1, 93])
else:
    from p08v import *
    import p08v

    T0 = OCH + 0.40
    DUR = T0 + 0.6

    def s(t):
        n = p08v.s2(t)[1].r
        v = (VV + np.array([-0.10, -1.55, 0.44]), VV + np.array([0.0, 0.1, 0.215]), 27.5, 0.0)
        return [zalfar(t, v, 7.0), Near((n[0], n[1], v, *n[3:]), line=0.006, key=118)]

    s.build = p08v.s2.build if hasattr(p08v.s2, "build") else p08v.init
    SHOTS = [(s, T0, None)]
    TITLES = []
    top = lambda c, t: None
