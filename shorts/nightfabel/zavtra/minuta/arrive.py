"""Первый кадр: купе Макса подлетает к тротуару и тормозит. Улица и машина — из rush/street.py и rush/drive.py."""
import inspect, os, sys
from pathlib import Path
from math import sin, cos, pi, exp
from functools import lru_cache
import numpy as np, cv2

here = Path(__file__).resolve().parent
os.environ.setdefault("DUET", os.environ["NF_ASSETS"] + "/duet")
sys.path.insert(0, str(here.parent / "drive2"))
import figure  # общий контекст GL

sys.path.insert(0, str(here.parent / "rush"))
STOP = 30.0  # где встанет машина


def S(t, a=0.0, b=1.0):
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


def track(t):
    """Путь машины: летит, тормозит к 0,95 с, клюёт носом."""
    T = 0.95
    if t < T:
        u = 1 - t / T
        return STOP - 10.5 * u**1.85
    return STOP


@lru_cache(2)
def scene(w, h):
    import drive

    st = drive.street
    src = inspect.getsource(st.Scene.sample)
    a = src.index("        t = (f - 169) / 30")
    b = src.index("        eye, P = m.cam(eye, look, fov, self.w, self.h)")
    src = src[:a] + "        eye, look, fov, roll, t, run = self.shot(f)\n" + src[b:]
    src = src.replace("        for y in ([-0.73, 0.73] if rear is None else []):\n            pts.append((run - 2.62, y - 5.4, 0.74, 1.4, 1, 0.04, 0.021))",
                      "        for y in (-0.70, 0.70):\n            pts.append((run + 2.36, y - 5.4, 0.66, 5.4, 1.0, 0.95, 0.80))")
    ns = dict(st.__dict__)
    import textwrap

    exec(textwrap.dedent(src), ns)
    st.Scene.shot = lambda self, f: self._shot(f)
    sc = st.Scene(w, district=drive, height=h)
    sc.sample2 = ns["sample"].__get__(sc)
    return sc


def view(t):
    """Камера у бордюра, низко: машина приходит прямо на зрителя."""
    k = S(t, 0.0, 1.5)
    eye = np.array([STOP + 5.6 - 0.9 * k, -7.05 + 0.25 * k, 0.40 + 0.10 * k])
    look = np.array([STOP + 0.6, -5.65 + 0.10 * k, 0.72])
    return eye, look


def render(t, w, h):
    sc = scene(w, h)

    def shot(_):
        eye, look = view(t)
        j = exp(-max(0.0, t - 0.93) * 9) * (t > 0.93)
        eye = eye + np.array([0, 0, 0.014 * j * sin(t * 75)])
        return eye, look, 54, 0.03 * (1 - S(t, 0, 1.2)) + 0.004 * j * sin(t * 60), 2.2 + t, track(t)

    sc._shot = shot
    return sc.sample2(169 + t * 30)


@lru_cache(1)
def _drops():
    r = np.random.default_rng(5)
    n = 2600
    te = np.sort(r.uniform(-0.25, 0.93, n))
    side = r.choice([-1, 1], n, p=[0.68, 0.32])
    return te, side, r.normal(0, 1, n), r.uniform(0.5, 1, n), r.uniform(0, 1, n), r.uniform(0.35, 1.0, n)


def spray(im, P, t):
    """Вода из-под передних колёс: капли летят по баллистике и светятся в фарах."""
    h, w = im.shape[:2]
    te, side, g, u, q, b = _drops()
    sp = np.array([(track(x + 0.01) - track(x - 0.01)) / 0.02 for x in te])
    age = t - te
    ok = (age > 0) & (age < 0.62 * u)

    def at(d):
        a_ = age + d
        x = np.array([track(x_) for x_ in te]) + 1.40 + (0.30 * sp + 0.8 * g) * a_
        y = -5.4 + side * (0.95 + (0.9 + 2.6 * q) * sp / 14 * a_)
        z = 0.03 + (0.8 + 3.4 * q * b) * sp / 15 * a_ - 4.9 * a_ * a_
        v = np.column_stack([x, y, z, np.ones(len(x))]) @ P.T
        return (v[:, :2] / v[:, 3:4] * [0.5, -0.5] + 0.5) * [w, h], v[:, 3], z

    p0, d0, z0 = at(0.0)
    p1, _, _ = at(-0.018)
    lay = np.zeros((h, w, 3), "u1")
    for i in np.flatnonzero(ok & (d0 > 0.3) & (z0 > 0)):
        a = int(235 * b[i] * (1 - age[i] / (0.62 * u[i])) ** 1.1)
        s = max(1, int(round(w / 1080 * 5.2 / d0[i] * (0.6 + b[i]))))
        cv2.line(lay, tuple(int(c) for c in p0[i]), tuple(int(c) for c in p1[i]), (a, int(a * 0.94), int(a * 0.86)), s, cv2.LINE_AA)
    m = cv2.GaussianBlur(cv2.resize(lay, (w // 4, h // 4), interpolation=cv2.INTER_AREA), (0, 0), w / 200)
    return cv2.add(cv2.add(im, lay), cv2.resize(m, (w, h)))


def lamps(im, P, t):
    """Свет фар: ядро, ореол, горизонтальный блик и дорожка на мокром асфальте."""
    h, w = im.shape[:2]
    k = w / 1080
    y, x = np.mgrid[0:h, 0:w].astype("f4")
    a = np.zeros((h, w), "f4")
    for s in (-0.63, 0.63):
        v = P @ np.array([track(t) + 2.33, -5.4 + s, 0.685, 1.0])
        if v[3] < 0.4:
            continue
        cx, cy, d = (v[0] / v[3] * 0.5 + 0.5) * w, (0.5 - v[1] / v[3] * 0.5) * h, v[3]
        r = k * 620 / d
        q = (x - cx) ** 2 + (y - cy) ** 2
        p = 1.0 if t < 1.02 else 0.55
        a += p * (0.95 * np.exp(-q / (0.16 * r) ** 2) + 0.42 * np.exp(-q / (0.62 * r) ** 2) + 0.16 * np.exp(-q / (1.9 * r) ** 2))
        a += p * 0.34 * np.exp(-((y - cy) / (0.028 * r)) ** 2 - np.abs(x - cx) / (2.4 * r))
        g = P @ np.array([track(t) + 2.33, -5.4 + s, 0.0, 1.0])
        gy = (0.5 - g[1] / g[3] * 0.5) * h
        a += p * 0.26 * np.exp(-((x - cx) / (0.42 * r)) ** 2) * np.clip((y - gy) / (0.2 * r), 0, 1) * np.exp(-np.maximum(y - gy, 0) / (2.6 * r))
    a = np.clip(a, 0, 1)[..., None]
    o = im.astype("f4") / 255
    c = np.float32([0.90, 0.97, 1.0])  # BGR, тёплый белый
    return ((1 - (1 - o) * (1 - a * c)) * 255).astype("u1")


def frame(t, w=1080, h=1920):
    """Кадр BGR u8. Пока машина летит, выдержка собирается из трёх положений."""
    v = (track(t + 0.01) - track(t - 0.01)) / 0.02
    n = 3 if v > 1.2 else 1
    acc = 0
    for i in range(n):
        q = t + (i - (n - 1) / 2) / 30 * 0.5 / max(1, n - 1) * 1.0
        im, P, _ = render(q, w, h)
        acc = acc + im.astype("f4")
    im = (acc / n).astype("u1")
    im = lamps(im, P, t)
    im = spray(im, P, t)
    return im


if __name__ == "__main__":
    out = Path(os.environ["NF_OUT"])
    r = []
    for q in map(float, sys.argv[1:]):
        im = frame(q, 432, 768)
        r.append(im)
    cv2.imwrite(str(out / "arrive.jpg"), np.hstack(r))
