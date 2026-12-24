"""Сцена с танком из ../../podpis3d без упрощений: те же вещи и свет, другое только время."""
import importlib, os, sys
import numpy as np, skia
from scipy.interpolate import PchipInterpolator

P3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "podpis3d")
_M = {}


def run():
    """Своя копия прежних файлов: в lib.py у красок base другая копоть, смешивать их нельзя."""
    if "run" in _M:
        return _M["run"]
    N = ("base", "r3", "run")
    own = {k: sys.modules.pop(k) for k in N if k in sys.modules}
    sys.path.insert(0, P3)
    try:
        _M["run"] = importlib.import_module("run")
    finally:
        sys.path.remove(P3)
        for k in N:
            sys.modules.pop(k, None)
        sys.modules.update(own)
    return _M["run"]


class Tank:
    """K = [(секунда, прежний кадр)]: какой миг прежней сцены показать."""

    def __init__(s, K):
        s.K, s.m = K, PchipInterpolator([a for a, _ in K], [b for _, b in K])

    def f(s, t):
        return float(s.m(min(max(t, s.K[0][0]), s.K[-1][0])))

    def back(s, f):
        g = np.linspace(s.K[0][0], s.K[-1][0], 4000)
        return float(np.interp(f, s.m(g), g))

    def build(s):
        run().parts()

    def frame(s, t, k=1.0, n=10, open_=0.46):
        """Кадр в секунду t: n проходов за время выдержки."""
        R = run()
        S_, P = R.parts()
        W_, H_ = int(R.W * k), int(R.H * k)
        sh = R._S.setdefault(("shot", W_), R.Shot(W_, H_))
        acc = np.zeros((H_, W_, 4), "u4")
        cut = s.back(R.CUTF)
        late0 = s.f(t) >= R.CUTF
        for i in range(n):
            f = s.f(t + open_ / R.FPS * (i + 0.5) / n)
            if not late0:
                f = min(f, R.CUTF - 1e-3)  # склейка внутри выдержки не смешивается
            V, N, mz, d, lamp, so = R.pose(f)
            B, K = R.smoke(f, mz, d)
            v = R.camera(f, W_, H_)
            late = f >= R.CUTF
            h = R.halton
            im = sh.go(v, V, N, S_, R.L, np.array([-6.0, -0.5, 0]) if late else np.array([-2.5, -1.5, 0]), 14.0, B, K, (h(i + 1, 2) - 0.5, h(i + 1, 3) - 0.5), (h(i + 1, 5) - 0.5, h(i + 1, 7) - 0.5), lamp, so)
            q = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
            R.over(q.getCanvas(), f, v, mz, W_)
            q.flushAndSubmit()
            acc += im
        return ((acc + n // 2) // n).astype("f4")[..., :3]


def still(X, f=90.0, dz=0.0):
    """Танк в кадре f той же сцены — для подлёта: чтобы на стыке он уже стоял на месте. dz — насколько выше рука с домиком."""
    import base as Bs
    from lib import T_, R_, S_

    if "st" not in _M:
        _M["st"] = dict(hull=Bs.tank_hull(), turret=Bs.turret(), gun=Bs.gun(), wheel=Bs.wheel(), link=Bs.link(), lamp=Bs.lamp3(), house=Bs.house3(), hand=Bs.hand3())
    d, R = _M["st"], run()
    TM, x = R.tank_m(f)
    th, el, rec = R.aim3(f)
    X.add(d["hull"], TM)
    TU = TM @ T_(0.1) @ R_("z", th) @ T_(-0.1)
    X.add(d["turret"], TU)
    X.add(d["gun"], TU @ T_(-1.25 + rec, 0, Bs.TZ) @ R_("y", -90 + el))
    a = np.degrees(x / 0.42)
    for sy in (-1, 1):
        for i in range(6):
            X.add(d["wheel"], TM @ T_(-2.22 + i * 0.888, sy * 1.36, 0.50) @ S_(1, -sy, 1) @ R_("y", a))
        for M in Bs.belt(x):
            X.add(d["link"], TM @ T_(0, sy * 1.36, 0) @ M)
    # прожектор на вышке
    HM, hp, so = R.house_m(f)
    tgt = np.array(hp) + [0, 0, 1.6]
    k = R.io_(f, 92, 110)
    tgt = np.array([-15.0, -1.0, 0.0]) * (1 - k) + tgt * k
    dd = Bs.un(tgt - Bs.LAMP0)
    r = Bs.un(np.cross(dd, [0, 0, 1.0]))
    if dz < 30:
        X.add(d["house"], T_(0, 0, dz) @ HM)
        X.add(d["hand"], T_(0, 0, dz) @ R.hand_m(f)[0])
    X.add(d["lamp"], Bs.fr(Bs.LAMP0, r, np.cross(dd, r), dd))
    return np.concatenate([Bs.LAMP0, dd, [np.cos(np.radians(5.6)) ** 2, 27.0, 0.72]])
