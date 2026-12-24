"""Чистое 3D «Шесть килограммов»: те же места, что в миксе mc.py, а человек на площадке объёмный."""
import mc
from mc import *
import figura as F

_V = {}


def s4(t):
    pl, X, cam, sd, lamp, _ = mc.s4(t)
    sink = 0.05 * (1 - math.exp(-max(0, t - T5) / 0.12) * cos(max(0, t - T5) * 14))
    step = 1 - out(t, T5 - 0.1, T5 + 0.22, 3)  # шагнул на площадку
    look = io_(t, Q["зарабатываешь"], Q["полмиллиона"] + 0.1)
    M = T_(0, YM - 0.42 - 0.10 * step, 0.33 - sink) @ S_(0.955)
    F.person(X, M, "navy", "dark", F.POCKET, tilt=3 * step - 1.5 * look, spread=0.035, nod=-10 - 5 * look + 5 * io_(t, Q["год"], Q["конец"]), turn=3 * sin(t * 1.3))

    def over(c, view, z):
        rain(c, view, z, t, n=460, seed=1)

    return pl, X, cam, sd, lamp, over


SHOTS = [*mc.SHOTS[:3], (s4, *mc.SHOTS[3][1:])]
