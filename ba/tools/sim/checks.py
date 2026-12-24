# -*- coding: utf-8 -*-
"""Три проверки в игре: что должна показать игра по расчёту.
Запуск: python3 checks.py [параметр=значение …] — например kv=1.4, чтобы увидеть, как меняется ответ."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from data import inf_profile
from engine import P, hit_dmg, p_hit_veh
import infb

for kv in sys.argv[1:]:
    k, v = kv.split('='); P[k] = type(P[k])(v)

T90, SEP, BTR, SH, BMP2, BR = default_veh(238), default_veh(244), default_veh(425), inf_profile(db, 401), default_veh(214), default_veh(16)

print('1) Т-90М бронебойным в лоб Абрамсу SEP — урон в подсказке')
w = [w for w in T90['weapons'] if w['main']][0]; a = [a for a in w['ammo'] if a['kin']][0]
for d in (200, 400, 1000):
    print(f'   {d} м: {hit_dmg(a, d, SEP, True, True):.1f} из {SEP["hp"]} HP')
print('   (старый расчёт говорил 14,5 на 400 м — почти с одного выстрела)')

print('2) БТР-80 (KPVT + PKT) по 8 Штурмовикам, 30 секунд — сколько HP останется у отряда')
for d in (200, 400):
    pl = infb.fire_plan(BTR, SH, d)
    hp = SH['hp']; t = 0.0
    while t < 30:
        f = min(1.0, math.ceil(hp / P['soldier_hp'] - 1e-9) / SH['men'])
        hp -= sum(v * n * f for aim, v, q, n, r in pl if t >= aim) * 0.1; t += 0.1
    print(f'   {d} м: осталось {max(0, hp) / SH["hp"]:.0%}')
print('   (старый расчёт: 46% и 86%)')

print('3) БМП-2 бронебойными 30 мм по Брэдли в лоб, 800 м — сколько выстрелов ушло, пока Брэдли не умер')
wa = [w for w in BMP2['weapons'] if '2A42' in w['name']][0]; ap = [a for a in wa['ammo'] if 'AP' in a['name']][0]
dm = hit_dmg(ap, 800, BR, False, True); ph = p_hit_veh(ap, 800, BR['Wd']); need = math.ceil(BR['hp'] / dm)
print(f'   урон за попадание {dm:.2f}, нужно попаданий {need}, попадает {ph:.0%} → выстрелов около {need / ph:.0f}'
      f' (на счётчике в 4 раза больше: один выстрел 2А42 списывает 4)')
