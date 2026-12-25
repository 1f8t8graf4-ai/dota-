"""Камера сцены черновика по кадрам — для Blender: kamera.py модуль сцена выход.json. Пишет E, R, F и место героя."""
import json, sys
import numpy as np
import importlib

mod_, vyh_ = sys.argv[1], sys.argv[2]
q = importlib.import_module(mod_)
from baza import *


def cam(v):
    """Камера сцены в полном размере кадра."""
    return v if isinstance(v, View) else View(v[0], v[1], v[2], W, H, v[3] if len(v) > 3 else 0.0)

t0 = q.SHOTS[0][1]; n = int((q.DUR - t0) * 60 + 1.5); K = []
for i in range(n):
    t = t0 + i / 60
    f = [s for s in q.SHOTS if s[1] <= t + 1e-6][-1][0]
    v = cam([l for l in f(t) if hasattr(l, "r")][0].r[2])
    K.append(dict(E=((np.asarray(v.E) - q.P0) / q.KM).tolist(), R=np.asarray(v.R).tolist(), F=float(v.F) / 1920))
json.dump(dict(t0=t0, fps=60, cam=K, vremya={k: float(getattr(q.q, k)) for k in ("T2", "STOP", "NEON", "T3", "SLIP", "FALL", "T4") if hasattr(q.q, k)}), open(vyh_, "w"))
print(n, "кадров", t0, q.DUR)
