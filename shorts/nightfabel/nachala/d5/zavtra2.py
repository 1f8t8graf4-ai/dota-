"""«Завтра» с концовкой: прежние 21,3 секунды и ещё 22 — расписка, газ, рассвет, телефон, следы ладоней."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zavtra as Z1
import z7

T0 = 21.30  # 639-й кадр: прежний голос уже сказал «вторую половину»
at = lambda f: (lambda t: f(t - T0))
SHOTS = Z1.SHOTS + [(at(f), a + T0, e) for f, a, e in z7.SHOTS]
TITLES = Z1.TITLES[:-1] + [(Z1.TITLES[-1][0], T0 - 0.03)] + [([(w, a + T0) for w, a in l], b + T0) for l, b in z7.TITLES]
DUR = T0 + z7.END9
