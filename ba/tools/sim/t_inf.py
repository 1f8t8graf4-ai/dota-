import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from data import inf_profile
from engine import P
from infb import duel
import itertools
I = lambda i: inf_profile(db, i)
# (A, nA, B, nB, дистанции, победитель A, остаток в игре %)
TESTS = [
    ('Штурмовики — Рейнджеры', 401, 1, 72, 1, [337, 353, 409, 512], [46, 45, 40, 31]),
    ('SRAW — Вымпел', 332, 1, 136, 1, [200, 214], [63, 79]),
    ('Инженеры — Вымпел', 449, 1, 136, 1, [147, 150, 204, 240, 367], [80, 80, 80, 80, 80]),
    ('Росгвардия — RRC', 129, 1, 77, 1, [200], [91]),
    ('ВДВ АГС — Jalaväe', 112, 1, 513, 1, [285, 401, 535], [54, 54, 65]),
    ('2 Мотопехоты — Рейнджеры', 60, 2, 72, 1, [107, 217, 374, 388], [None] * 4),
    ('Рейнджеры CQC — 2 Мотопехоты', 409, 1, 60, 2, [107, 217, 374, 388], [None] * 4),
]
def run(show=True):
    err = []; wins = 0; n = 0
    for name, a, na, b, nb, ds, keep in TESTS:
        A, B = I(a), I(b)
        res = [duel(A, B, d, nA=na, nB=nb) for d in ds]
        for (w, f, t), k in zip(res, keep):
            n += 1; wins += (w == 'A')
            if k is not None and w == 'A': err.append(f * 100 - k)
            elif k is not None: err.append(-100)
        if show: print(f'{name:30s}', '  '.join(f"{d}м:{w}{f*100:.0f}%/{t:.0f}с" + (f"(игра {k})" if k else '') for d, (w, f, t), k in zip(ds, res, keep)))
    rms = (sum(e * e for e in err) / len(err)) ** .5
    if show: print(f'победитель совпал {wins}/{n}, ошибка остатка {rms:.1f}%')
    return wins, n, rms
if __name__ == '__main__':
    for kv in sys.argv[1:]:
        k, v = kv.split('='); P[k] = float(v)
    run()
