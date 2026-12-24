import sys, os, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t_inf, engine
from engine import P
res = []
for rb, r0, kb, sup in itertools.product([0.3, 0.4, 0.5, 0.6, 0.8], [1.0, 2.0, 3.0], [1.0, 1.5], [1.0, 1.5, 2.0, 2.5]):
    P['rb'] = rb; P['R0b'] = r0; P['kb'] = kb; P['sup'] = sup; engine._squad_shots.cache_clear()
    w, n, rms = t_inf.run(False)
    res.append((-w, round(rms, 1), rb, r0, kb, sup))
for r in sorted(res)[:12]: print(r)
