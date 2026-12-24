import sys, os, pickle, glob, collections; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
from verdict import price_all
def run(f):
    V = pickle.load(open(f, 'rb'))['V']
    with contextlib.redirect_stdout(io.StringIO()): price_all(V, quiet=True)
    return {x['key']: x for x in V}
base = run('power.pkl')
for f in sorted(glob.glob('power_*.pkl')):
    o = run(f)
    ch = [(k, base[k]['v'], o[k]['v'], base[k]['name']) for k in base if k in o and base[k]['v'] != o[k]['v']]
    nd = [abs(o[k]['need'] - base[k]['need']) for k in base if k in o]
    big = sum(1 for k in base if k in o and abs(o[k]['need'] - base[k]['need']) >= 10)
    print(f"{f[6:-4]:20s} вердикт поменялся у {len(ch):3d} из {len(base)}, «Надо» сдвинулось на 10+ у {big}")
    for c in ch[:4]: print('      ', c[3], c[1], '→', c[2])
