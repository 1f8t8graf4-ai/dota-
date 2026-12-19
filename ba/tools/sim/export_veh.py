# -*- coding: utf-8 -*-
"""Выгрузка нового расчёта техники для сайта: src/simveh.json (берёт power.pkl из price.py).

Для каждой комплектации: «Надо» и вердикт, время убийства (отряд, БМП, танк в лоб и в борт),
урон в секунду по стволам, бои за те же очки и «Кого бьёт за похожую цену».
Запуск: python3 price.py && python3 export_veh.py [выход.json] — по умолчанию в ../src/simveh.json, оттуда его берёт сборка сайта (simstage.py).
Зенитки с ПЗРК и M1150 — без цены (NOPRICE_U, is_aa): их цена не про бой с землёй.
"""
import sys, os, math, json, pickle, io, contextlib, collections, statistics, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from engine import P, kill_time, weapon_vs
from data import rate
import infb
from verdict import price_all

SQ = dict(k='i', hp=40, men=8, shield=8)
T_RU = dict(bmp=default_veh(16), tank=default_veh(244))     # цели машин РФ: Брэдли M2A3, Абрамс SEP
T_US = dict(bmp=default_veh(3), tank=default_veh(157))      # цели машин США: БМП-3, Т-72Б3
BR, SEP = default_veh(16), default_veh(244)                 # таблица оружия — одни цели для всех
MAXT = 600.0
SKIP_U = {'v628'}    # Уран-9: комплектации сайта — по одной опции из двух мест под оружие
# цену не считаю: главное у машины не бой с землёй
NOPRICE_U = {'v457': 'инженерная машина: главное у неё — разминирование, его бои не меряют'}
AA_WHY = 'зенитка: ПЗРК в цене, а по воздуху бои не считал'

def is_aa(S):
    return any((a['tt'] & 24) and not (a['inf'] or a['veh']) for w in S['weapons'] for a in w['ammo'])

def r1(x): return None if x is None or x == float('inf') else round(x, 2)

def kt(S, T, d, fr=True):
    t = kill_time(S, T, d, fr, MAXT)
    return None if t == float('inf') else round(t, 2)

def wrow(w):
    one = dict(k='v', weapons=[w])
    pl = infb.fire_plan(dict(one, k='v'), SQ, 400)
    inf = sum(p[1] * p[3] for p in pl)
    out = [inf]
    for T, fr in ((BR, True), (SEP, False), (SEP, True)):
        b = weapon_vs(w, T, 800, T, fr)
        out.append(b[0] if b else 0.0)
    miss = all(a['missile'] for a in w['ammo'])
    hud = max((a.get('hudm') or 1) for a in w['ammo']) if w['ammo'] else 1
    q = sum(a['q'] or 0 for a in w['ammo'])
    return dict(n=w['n'], m=miss, rpm=round(rate(w) * w['n'] * 60, 1), hm=hud, q=q, d=[round(x, 3) for x in out])

def main(out_path):
    R = pickle.load(open(os.path.join(HERE, 'power.pkl'), 'rb'))
    V = R['V']
    U = {u['id']: u for u in D['units']}
    prof = {}
    for x in V:
        u = U[x['id']]; prof[x['key']] = comp_profile(u, x['ci'])
        armed = any(a['inf'] or a['veh'] for w in prof[x['key']]['weapons'] for a in w['ammo'])
        x['skip'] = (not armed) or x['id'] in SKIP_U
        x['why'] = NOPRICE_U.get(x['id']) or (AA_WHY if is_aa(prof[x['key']]) else None)
    with contextlib.redirect_stdout(io.StringIO()):
        price_all([x for x in V if not x['skip'] and not x['why']])
    byk = {x['key']: x for x in V}
    # бои за те же очки: доля выигранных боёв со всей техникой врага; среднее по классу — по основным
    for x in V:
        vs = x.get('vs') or {}
        x['win'] = round(100 * statistics.mean(v[1] for v in vs.values())) if vs else None
    cw = collections.defaultdict(list)
    for x in V:
        if x['main'] and x['win'] is not None and not x['skip'] and not x['why']: cw[x['cls']].append(x['win'])
    cls_win = {k: round(statistics.mean(v)) for k, v in cw.items()}
    # урон по пехоте вместе — место среди машин (по основным)
    res = {}
    for x in V:
        S = prof[x['key']]
        W = {}
        for w in S['weapons']:
            r = wrow(w)
            if w['hud'] in W:   # одинаковые стволы на разных башнях
                W[w['hud']]['n'] += r['n']; W[w['hud']]['rpm'] += r['rpm']; W[w['hud']]['d'] = [a + b for a, b in zip(W[w['hud']]['d'], r['d'])]
            else: W[w['hud']] = r
        tot = [sum(r['d'][j] for r in W.values() if not r['m']) for j in range(4)]
        T = T_RU if x['side'] == 'РФ' else T_US
        kill = [kt(S, SQ, 400), kt(S, T['bmp'], 800, True), kt(S, T['tank'], 800, True), kt(S, T['tank'], 800, False)]
        beats = []
        for k, (lf, wn) in (x.get('vs') or {}).items():
            b = byk.get(k)
            if not b or b['skip'] or b['id'] in NOPRICE_U: continue
            beats.append([b['id'], b['ci'], b['price'], round(lf, 3), U[b['id']]['name']])
        nop = x['why'] is not None
        res[x['key']] = dict(skip=x['skip'], why=x['why'], now=x['price'], need=None if nop else x.get('need'), v=None if nop else x.get('v'),
                             pred=None if nop else r1(x.get('pred')), mid=None if nop else r1(x.get('need_raw')), fair=None if x.get('pow') is None else round(math.exp(x['pow']), 1),
                             parts={k: round(math.exp(v), 1) for k, v in (x.get('parts') or {}).items()},
                             kill=kill, w=W, all=[round(t, 3) for t in tot], win=x['win'], vs=beats,
                             pp=None if nop else r1(x.get('pp')), mult={k: round(v, 3) for k, v in (x.get('mult') or {}).items()},
                             speed=x['speed'], smoke=x['smoke'], cls=x['cls'])
    mains = [k for k, x in byk.items() if x['main']]
    order = sorted(mains, key=lambda k: -res[k]['all'][0])
    for k in mains: res[k]['rank_inf'] = order.index(k) + 1
    out = dict(date=str(datetime.date.today()), n_main=len(mains), cls_win=cls_win,
               params={k: v for k, v in P.items() if k != 'runs'}, veh=res)
    json.dump(out, open(out_path, 'w'), ensure_ascii=False, indent=0)
    ch = collections.Counter((byk[k]['old_v'], r['v']) for k, r in res.items() if not r['skip'])
    print('готово:', len(res), 'комплектаций, без расчёта', sum(r['skip'] for r in res.values()), '→', out_path)

if __name__ == '__main__':
    src = os.path.join(HERE, '..', 'src')
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(src if os.path.isdir(src) else HERE, 'simveh.json'))
