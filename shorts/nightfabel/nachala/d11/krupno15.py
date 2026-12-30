"""Склейка внутри долгого кадра: та же сцена и то же действие, но камера вдруг ближе и смотрит на одну вещь.
krupno(кадр, x, y, k, kren, naezd) — x, y: куда смотреть, точка исходного кадра 1080 × 1920; k — во сколько раз уже угол; naezd — медленный наезд за секунду."""
import numpy as np, skia
import kino


def _luch(w, x, y):
    f = 1080 * w.F / w.W
    d = np.array([(x - 540) / f, (960 - y) / f, 1.0])
    return w.R.T @ (d / np.linalg.norm(d))


def _K(w):
    f = 1080 * w.F / w.W
    return np.array([[f, 0, 540], [0, -f, 960], [0, 0, 1.0]])


def krupno(fn, x, y, k=0.55, kren=0.0, naezd=0.0, T0=0.0):
    from s10 import cam

    def g(t):
        L = fn(t)
        v0 = next(l.r[2] for l in L if hasattr(l, "r"))
        E, A, fo, ro = v0
        w0 = cam(v0)
        r = float(np.linalg.norm(np.asarray(A) - np.asarray(E)))
        v = (E, np.asarray(E) + _luch(w0, x, y) * r, fo * k * (1 - naezd * (t - T0)), ro + kren)
        w = cam(v)
        H = _K(w) @ w.R @ w0.R.T @ np.linalg.inv(_K(w0))
        H = H / H[2, 2]
        for i, l in enumerate(L):
            if hasattr(l, "r"):
                l.r = (l.r[0], l.r[1], v, *l.r[3:])
                if hasattr(l, "soft"):
                    l.soft = l.soft / k
            elif callable(l):  # нарисованное поверх (тени, размытый нос) сдвигается вместе с камерой
                def risuy(c, l=l):
                    c.save()
                    c.concat(skia.Matrix(H.ravel().tolist()))
                    l(c)
                    c.restore()

                L[i] = risuy
        return L

    g.build = fn.build
    g.__name__ = getattr(fn, "__name__", "s") + "_kr"
    return g
