"""Общее для миксов: рисованные люди из ../d2 внутри объёма, дождь, брызги, дым, буквы-вывески."""
import importlib, os, sys
from lib import *
import night, wheels, towers
from towers import sign3

D2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d2")


def flatmods(*names):
    """У ../d2 и ../../podpis3d есть одинаковые имена файлов, поэтому грузим плоские отдельно."""
    own = {k: sys.modules.pop(k) for k in ("base",) if k in sys.modules}
    sys.path.insert(0, D2)
    try:
        return [importlib.import_module(n) for n in names]
    finally:
        sys.path.remove(D2)
        sys.modules.pop("base", None)
        sys.modules.update(own)


def p2(view, k, p):
    """Точка мира на кадре 1080×1920: x, y, глубина."""
    x, y, d = view.to2d(p)
    return x / k, y / k, d


def man(c, view, k, p, h, fn, wet=0.0):
    """Рисованный человек стоит в точке p, рост h метров; fn(c) рисует рост 720, ступни в (0, 0). wet — его отражение в дороге."""
    x, y, d = p2(view, k, p)
    if d > 0.2:
        s = h / 720 * view.F / k / float(d)
        if wet:
            c.save()
            c.translate(float(x), float(y))
            c.scale(s, -s)
            c.saveLayer(None, skia.Paint(Alphaf=wet, ImageFilter=skia.ImageFilters.Blur(5, 16)))
            fn(c)
            c.restore()
            c.restore()
        with at(c, float(x), float(y), s):
            fn(c)


def pic(c, view, k, P, w, h, fn, clip_=None):
    """Рисунок w×h на четырёхугольнике P (левый низ, правый низ, правый верх, левый верх)."""
    x, y, d = p2(view, k, np.array(P))
    if (d < 0.02).any():
        return
    m = skia.Matrix()
    if not m.setPolyToPoly([skia.Point(0, h), skia.Point(w, h), skia.Point(w, 0), skia.Point(0, 0)], [skia.Point(float(a), float(b)) for a, b in zip(x, y)]):
        return
    c.save()
    c.concat(m)
    if clip_ is not None:
        c.clipPath(clip_, skia.ClipOp.kIntersect, True)
    fn(c)
    c.restore()


_R = {}


def rain(c, view, k, t, v=(0, 0, 0), n=520, seed=1, box=(16.0, 16.0, 10.0), col="dbe8ff", a=0.62, T=0.024, near=0.5):
    """Дождь вокруг камеры; v — скорость камеры, от неё штрихи ложатся навстречу."""
    if seed not in _R:
        _R[seed] = rnd(seed).random((4000, 4))
    q = _R[seed][:n]
    B = np.array(box)
    f = np.array([0.7, 0.4, -10.5])
    P = (q[:, :3] * B + f * t * (0.85 + 0.3 * q[:, 3:4]) - view.E + B / 2) % B - B / 2 + view.E
    Q = P + (f - np.asarray(v)) * T * (0.7 + 0.6 * q[:, 3:4])
    x0, y0, d0 = p2(view, k, P)
    x1, y1, d1 = p2(view, k, Q)
    ok = (d0 > near) & (d1 > near) & (P[:, 2] > 0.02) & (abs(x0 - 540) < 900) & (abs(y0 - 960) < 1400)
    F_ = view.F / k
    for i in np.nonzero(ok)[0]:
        w = min(4.5, 0.0062 * F_ / d0[i])
        c.drawLine(float(x0[i]), float(y0[i]), float(x1[i]), float(y1[i]), pt(col, a * min(1.0, 0.25 + 1.6 / d0[i] ** 0.7) * (0.5 + 0.5 * q[i, 3]), max(0.9, w)))


def spray(c, view, k, t, p, d, n=150, seed=2, life=0.34, sp=7.0, col="dcebff", a=0.7, spread=0.55, g=6.0):
    """Брызги из-под колеса: p — где касается дороги, d — куда летят."""
    if ("s", seed) not in _R:
        _R[("s", seed)] = rnd(seed).random((900, 6))
    q = _R[("s", seed)][:n]
    u = (q[:, 0] + t / life) % 1.0
    d = np.asarray(d, "f8") / np.linalg.norm(d)
    s = np.array([-d[1], d[0], 0.0])
    V = (d * (0.35 + q[:, 1:2]) + s * (q[:, 2:3] - 0.5) * 2 * spread + np.array([0, 0, 1.0]) * q[:, 3:4] ** 1.6 * 0.62) * sp

    def pos(u):
        s_ = (u * life)[:, None]
        P = np.asarray(p, "f8") + V * s_
        P[:, 2] += 0.02 - g / 2 * (u * life) ** 2
        return P

    A, B = pos(u), pos(np.maximum(0, u - 0.10))
    x0, y0, d0 = p2(view, k, A)
    x1, y1, d1 = p2(view, k, B)
    F_ = view.F / k
    for i in range(n):
        if d0[i] > 0.15 and d1[i] > 0.15 and A[i, 2] > 0:
            c.drawLine(float(x0[i]), float(y0[i]), float(x1[i]), float(y1[i]), pt(col, a * (1 - u[i]) ** 0.7 * (0.35 + 0.65 * q[i, 4]), max(0.8, min(5.0, (0.003 + 0.006 * q[i, 5]) * F_ / d0[i]))))


PUFF = [mat2("d9e6ff", "a8bce8", "4c62a4", "1a2756", "ffffff", "7f9fe0", line=0, hiw=0), mat2("c2d2f6", "8fa6da", "3e5292", "1a2756", "ffffff", "6f8fd4", line=0, hiw=0)]
PUFFR = mat2("ffb0a8", "e0706c", "7a2c4c", "3a1430", "ffd8d0", "c05a70", line=0, hiw=0)


def puffs(X, t, p, d, t0, t1, n=26, seed=4, life=0.9, r=0.34, sp=2.2, up=0.9, m=None):
    """Дым шарами: рождается с t0 до t1 в точке p(время)."""
    q = rnd(seed).random((n, 6))
    for i in range(n):
        b = t0 + (t1 - t0) * (i + 0.5 * q[i, 0]) / n
        u = (t - b) / (life * (0.7 + 0.6 * q[i, 1]))
        if 0 < u < 1:
            o = np.asarray(p(b) if callable(p) else p, "f8")
            v = np.asarray(d, "f8") * sp * (0.5 + 0.8 * q[i, 2]) + np.array([(q[i, 3] - 0.5) * 1.6, (q[i, 4] - 0.5) * 1.2, up * (0.4 + q[i, 5])])
            s = u * life
            c_ = o + v * s * (1 - 0.35 * u)
            z = r * (0.35 + 0.9 * u**0.6) * (1 - max(0, (u - 0.62) / 0.38) ** 1.5) * (0.6 + 0.7 * q[i, 5])
            if z > 0.01:
                c_[2] = max(c_[2], z * 0.55)
                X.ball((m or PUFF)[i % len(m or PUFF)], c_, z)


def vlerp(a, b, k):
    return np.asarray(a, "f8") + (np.asarray(b, "f8") - np.asarray(a, "f8")) * k


def pop(t, t0, d=0.30, s=1.9):
    """Предмет выскочил и встал: 0 → чуть больше 1 → 1."""
    k = cl((t - t0) / d) - 1
    return 0.0 if t < t0 else 1 + (s + 1) * k**3 + s * k**2


def drive(X, x, y, roll=0.0, squat=0.0, yaw=0.0, brake=1.0, z=0.0, steer=0.0):
    """Синее купе и красный свет его фонарей."""
    d = night.street()
    M = T_(x, y, z) @ R_("z", yaw)
    wheels.car(d["tx"], X, "coupe", M, roll=roll, squat=squat, steer=steer)
    for s in (-1, 1):
        q = M @ np.array([s * 0.75, -3.0, 0.72, 1.0])
        X.light(q[:3], "ff2a34", 4.2, 0.62 * brake)
    return M


def lamplight(X, y, r=1, k=0.36):
    """Настоящий свет ближних фонарей."""
    i0 = round(y / night.LY)
    for i in range(i0 - r, i0 + r + 1):
        for s in (-1, 1):
            X.light((s * (night.LX - 2.4), i * night.LY, night.LZ), "ffcc80", 27.0, k)


def town(X, near=False):
    d = night.street()
    X.add(d["low"]).add(d["front"]).add(d["high"]).add(d["street"])
    return d
