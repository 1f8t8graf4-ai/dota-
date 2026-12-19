import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from engine import kill_time, P
import math, statistics, collections
SQ = dict(k='i', hp=40, men=8, shield=8)
TG = {'Брэдли': default_veh(16), 'Абрамс SEP': default_veh(244), 'БМП-3': default_veh(3), 'Т-72Б3': default_veh(157)}
bad = BAD
rows = collections.defaultdict(list); ex = []
for u in D['units']:
    if u['k'] != 'v': continue
    for ci, c in enumerate(u['comps']):
        key = f"{u['id']}~{ci}"
        if key in bad or u['id'] == 'v628': continue
        kt = [s for s in c['secs'] if s['k'].startswith('За сколько')]
        if not kt: continue
        t = [b for b in kt[0]['b'] if b['t'] == 'table'][0]
        S = comp_profile(u, ci)
        for lab, val in [t['head']] + t['rows']:
            if lab.startswith('Отряд'): tg, d, fr, cl = SQ, 400, True, 'пехота'
            else:
                nm = 'Брэдли' if 'Брэдли' in lab else 'БМП-3' if 'БМП' in lab else 'Абрамс SEP' if 'Абрамс' in lab else 'Т-72Б3'
                tg, d, fr = TG[nm], 800, 'в лоб' in lab
                cl = ('БМП' if nm in ('Брэдли', 'БМП-3') else 'танк ' + ('лоб' if fr else 'борт'))
            new = kill_time(S, tg, d, fr)
            if new > 60: new = float("inf")
            old = num(val) if val != 'не убьёт' else float('inf')
            rows[cl].append((old, new, u['name'] + ' ' + c['cn']))
for cl, L in rows.items():
    both = [(o, n) for o, n, _ in L if o < 1e9 and n < 1e9]
    agree = sum(1 for o, n, _ in L if (o < 1e9) == (n < 1e9))
    r = [math.log(n / o) for o, n in both]
    print(f'{cl:10s} n={len(L)} «убьёт/не убьёт» совпало {agree}/{len(L)}  отношение новое/старое: медиана {math.exp(statistics.median(r)):.2f}, разброс ×{math.exp(statistics.pstdev(r)):.2f}')
    worst = sorted([(abs(math.log(n / o)), o, n, nm) for o, n, nm in L if o < 1e9 and n < 1e9], reverse=True)[:4]
    for w in worst: print('     ', round(w[1], 1), '->', round(w[2], 1), w[3])
    mis = [(o, n, nm) for o, n, nm in L if (o < 1e9) != (n < 1e9)][:5]
    for m in mis: print('   ≠ ', m)
