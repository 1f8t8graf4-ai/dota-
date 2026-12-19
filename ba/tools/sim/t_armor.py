import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from engine import dmg_vs, P
A = {a['Name']: a for a in json.load(open(os.path.join(MODDB, 'Ammunitions.json'), encoding='utf-8-sig'))}
from data import ammo_dict
def am(n): return ammo_dict(1, A[n])
tests = [('T-90M AP в лоб Букеру', 'Round 125 2A46M501 T90M AP T3', True, [(203, 19.18), (851, 12.51), (1087, 11)], 300, 500, True),
         ('Т-14 в лоб Букеру', 'Round 125 2A82 AP T3', True, [(98, 22.18)], 300, 500, True),
         ('Букер 105 в борт Т-90М', 'Round 105 XM35 AP T3', True, [(204, 10.46), (410, 9.72), (1013, 7.93)], 150, 500, False),
         ('Букер 105 в лоб Т-90М', 'Round 105 XM35 AP T3', True, [(67, 5.9)], 800, 1300, True),
         ('Букер 50 в борт Т-90М', 'Round 50 BushmasterV AP T3', False, [(1013, 1.92)], 150, 500, False),
         ('Брэдли 25 в лоб БМП-3', 'Round 25 Bushmaster T3 AP', False, [(801, 0.99)], 100, 100, True),
         ('Эпоха 57 в лоб Брэдли', 'Round 57 LShO57 AP', False, [(807, 4.52), (906, 4.52)], 100, 100, True)]
for nm, an, main, pts, kin, heat, front in tests:
    for d, g in pts:
        v = dmg_vs(am(an), d, kin, heat, main, front)
        print(f'{nm:28s} {d:5d} м  игра {g:6.2f}  расчёт {v:6.2f}  {100*(v-g)/g:+.0f}%')
