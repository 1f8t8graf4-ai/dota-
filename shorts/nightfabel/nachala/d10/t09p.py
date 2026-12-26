"""Шеф в середине ролика — сцены ../d9/t09p.py, поправлены две:
пакет — рукав лежит поверх таблички «ТВОЙ СТОЛ» (уходил за неё, и кисть казалась отдельной);
«ШЕФ ВСЁ ЗНАЕТ» — берёт папку ближе к себе и наклоняется за ней, рука не вытягивается через весь стол.
"""
import inspect, os, sys
import importlib.util as iu
import numpy as np
import ploskiy  # люди — отсюда
from ruki10 import UPR, FOR, CUFF

_f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d9", "t09p.py")
if not os.path.exists(_f):
    _f = os.path.join(os.environ["D9"], "t09p.py")
_s = iu.spec_from_file_location("t09p9", _f)
q9 = iu.module_from_spec(_s)
sys.modules["t09p9"] = q9
_s.loader.exec_module(q9)


def vpered(m, side, e):
    """Рукав этой стороны закрывают только вещи, которые ближе к камере больше чем на e метров."""
    for R, *_ in m.arms:
        if R.side == side:
            r = np.isin(R.I, (UPR, FOR, CUFF))
            R.Z = np.where(r & (R.Z > 0), R.Z / np.maximum(1 - e * R.Z, 0.2), R.Z)
    return m


sneg = lambda t, v: vpered(q9.sneg(t, v), 1, 0.30)
_t = inspect.getsource(q9.znal)
for _a, _b in (("np.array([0.118, 0.0, 0.17, 1])", "np.array([0.118, 0.0, mix(0.035, 0.17, k), 1])"), ("lean=9 + 3 * k + _f(t)", "lean=21 - 9 * k + _f(t)")):
    assert _t.count(_a) == 1, _a
    _t = _t.replace(_a, _b)
exec(_t, q9.__dict__)

s5a, s5b = q9._s(q9.q.s5a, 321, sneg), q9._s(q9.q.s5b, 322, q9.znal)
s6a, s1c = q9.s6a, q9.s1c
