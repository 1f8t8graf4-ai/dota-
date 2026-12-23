"""Картинки трёх участков для договора: python karty.py out.npz"""
import sys
import go
from lib import *
import zem, tankr

FARGO = T_(0, 0, -90)


def shots():
    def a(t):
        X = Heap()
        pl, _ = zem.fieldin(X, t, 5.6)
        return pl, X, ((1.0, -2.0, 1.25), (0.1, 8, 1.9), 40), ((0.6, 5, 0), 11.0), None, None

    def b(t):
        X = Heap()
        pl = zem.farmin(X, t, [(-0.95, 2.1, 124, 1.0, 20, 4)])
        return pl, X, ((0.35, -4.6, 1.15), (0.55, 8, 2.35), 40), ((0.3, 4, 0), 10.0), None, None

    def d(t):
        return tankr.scene(126, (FARGO, FARGO, 0.0), ((-9.6, -5.6, 1.25), (-1.6, -0.3, 2.35), 46, 0.0), smoke=False)

    return a, b, d


if __name__ == "__main__":
    R = {}
    for i, f in enumerate(shots()):
        a = np.clip(go.paint(1.0, f, 0.63, 9), 0, 255).astype("u1")
        h = int(a.shape[1] * 7.4 / 5.9)
        y = [0.18, 0.18, 0.20][i]
        R[f"c{i}"] = a[int(a.shape[0] * y) :][:h, :, ::-1].copy()
    np.savez(sys.argv[1], **R)
    cv2.imwrite(sys.argv[1] + ".jpg", np.concatenate([R[f"c{i}"] for i in range(3)], 1)[..., ::-1])
