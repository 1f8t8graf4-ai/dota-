# -*- coding: utf-8 -*-
"""Шаг «новый расчёт»: цены, вердикты и бои техники из simveh.json (tools/sim/export_veh.py).

Подключается из build.py через exec после dbstage.py: пользуется FIX, fix, sec, table, num, plural, UID, D,
а из dbstage — OLDS, PEND, _match, _f1, _sec_t, _secs_word, _kill_col, _rowname.
sim_pre()  — после db_pre, до разбора техники: убийства, оценки огня, оружие, цена, вердикт, бои, «Кого бьёт».
sim_post() — после db_post и «С кем сравнивал»: текст под вердиктом, метки, обзор, страница тестов.
"""
SIMV = None
SIMTAG = 'новый расчёт'
for _sp in [os.environ.get('BA_SIMVEH'), os.path.join(os.path.dirname(os.path.abspath(SRC)), 'simveh.json'),
            os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'simveh.json')]:
    if _sp and os.path.exists(_sp):
        SIMV = json.load(open(_sp, encoding='utf-8')); break

VWHY = {'Имба': 'намного дешевле похожих машин', 'Выгодный': 'дешевле похожих машин', 'Норма': 'цена как у похожих машин',
        'Дороговат': 'дороже похожих машин', 'Переплата': 'намного дороже похожих машин'}
CLS_GEN = {'Танки': 'танков', 'БМП и тяжёлые': 'БМП и тяжёлых', 'Лёгкая техника': 'лёгкой техники', 'Разведка и ПТ': 'разведки и ПТ'}
CLS_IN = {'Танки': 'танков', 'БМП и тяжёлые': 'БМП и тяжёлой техники', 'Лёгкая техника': 'лёгкой техники', 'Разведка и ПТ': 'разведки и ПТ'}
FEAT_RU = {'оптика': 'Глаза (оптика)', 'скорость': 'Скорость', 'дым': 'Дым', 'места': 'Места для десанта', 'скрытность': 'Скрытность'}
SIM_DONE = collections.Counter()
SIM_OLD = {}      # (uid, ci) -> (вердикт, сейчас, надо) до нового расчёта
SIM_FIRE = ('По пехоте', 'По БМП', 'По танкам')

def _sx(uid, ci):
    if not SIMV: return None
    x = SIMV['veh'].get(f'{uid}~{ci}')
    return None if not x or x['skip'] else x

def _pr(x):
    return str(int(round(x))) if x is not None else '—'

def _cell(t):
    if t is None: return 'не убьёт'
    if t > 60: return 'дольше минуты'
    return f'{_sec_t(max(t, 0.5))} с'

def _words(t):
    return 'за ' + _secs_word(max(t, 0.5))

def _fire_rates(u, ci, c, x, kl):
    """Оценки «По пехоте / БМП / танкам» по новому времени убийства (пороги старого расчёта)."""
    bmp = next((l.split(' в лоб')[0] for l in kl if _kill_col(l) == 1), 'БМП')
    tank = next((l.split(' в ')[0] for l in kl if _kill_col(l) in (2, 3)), 'танк')
    sq, tb, tf, ts = x['kill']
    out = {}
    if sq is None: out['По пехоте'] = (1, 'отряд из 8 бойцов с 400 м не добьёт')
    elif sq > 60: out['По пехоте'] = (1, 'отряд из 8 бойцов с 400 м за минуту не добьёт')
    else: out['По пехоте'] = (_score_inf(sq), f'отряд из 8 бойцов с 400 м добивает {_words(sq)}')
    if tb is None: out['По БМП'] = (1, f'{bmp} в лоб с 800 м не берёт')
    elif tb > 60: out['По БМП'] = (1, f'{bmp} в лоб с 800 м за минуту не берёт')
    else: out['По БМП'] = (_score_bmp(tb), f'{bmp} в лоб с 800 м убивает {_words(tb)}')
    f = tf if tf is not None and tf <= 60 else None
    s = ts if ts is not None and ts <= 60 else None
    if f is not None and f <= 10: sc = 5
    elif f is not None and f <= 20: sc = 4
    elif f is not None or (s is not None and s <= 8): sc = 3
    elif s is not None: sc = 2
    else: sc = 1
    if f is None and s is None: tx = f'{tank} за минуту не берёт даже в борт' if (tf or ts) else f'{tank} не берёт даже в борт'
    elif f is None: tx = f'{tank} берёт только в борт, {_words(s)}'
    else: tx = f'{tank} в лоб убивает {_words(f)}, в борт {_words(s) if s is not None else "дольше минуты"}'
    out['По танкам'] = (sc, tx)
    o = sec(c, 'Оценка')
    its = o['b'][0]['items']
    for i, it in enumerate(its):
        m = re.match(r'^\*\*(По пехоте|По БМП|По танкам)\*\*: \S+ \((\d) из 5\) — (.*)$', it)
        if not m: continue
        lab = m.group(1)
        sc0 = OLDS.get((u['id'], ci, lab), int(m.group(2)))     # оценка до всех правок
        sc, tx = out[lab]
        its[i] = f'**{lab}**: {WORD[sc]} ({sc} из 5) — {tx}'
        if sc != sc0: OLDS[(u['id'], ci, lab)] = sc0
        else: OLDS.pop((u['id'], ci, lab), None)

def _kill(c, x):
    kt = table(sec(c, 'За сколько'))
    if not kt: return {}
    J = {0: 0, 1: 1, 3: 2, 2: 3}          # колонка сайта -> x['kill']
    kl = {}
    for r in [kt['head']] + kt['rows']:
        j = _kill_col(r[0])
        r[1] = _cell(x['kill'][J[j]])
        kl[r[0]] = r
    return kl

def _rank(val, j, uid):
    if not val or val <= 0.001: return None
    return 1 + sum(1 for k, y in SIMV['veh'].items() if not k.startswith(uid + '~') and y.get('rank_inf') and y['all'][j] > val + 1e-9)

def _weapons(u, ci, c, x):
    s = sec(c, 'Вооружение'); t = table(s)
    if not t: return
    W = dict(x['w']); used = set(); rows = []
    for r in t['rows']:
        if r[0].startswith('Вместе'): continue
        nm, n = _rowname(r[0])
        hs = [h for h in W if _match(nm, h) and h not in used]
        if not hs:
            SIM_DONE['строк оружия без пары в расчёте'] += 1
            continue
        h = hs[0]; used.add(h); w = W[h]
        rest = r[0].split(' · ', 1)
        r[0] = (f'{w["n"]} × ' if w['n'] > 1 else '') + nm + (' · ' + rest[1] if len(rest) > 1 else '')
        r[1] = str(int(round(w['rpm'] / max(w['n'], 1) * (w.get('hm') or 1))))
        r[2:6] = [_f1(v) for v in w['d']]
        rows.append(r)
    for h, w in W.items():
        if h in used: continue
        SIM_DONE['строк оружия добавлено'] += 1
        rows.append([(f'{w["n"]} × ' if w['n'] > 1 else '') + h, str(int(round(w['rpm'] / max(w['n'], 1) * (w.get('hm') or 1))))] + [_f1(v) for v in w['d']])
    tot = [r for r in t['rows'] if r[0].startswith('Вместе')]
    if tot:
        tot[0][2:6] = [_f1(v) for v in x['all']]
        rows.append(tot[0])
    elif any(not w['m'] for w in W.values()):
        rows.append(['Вместе, без ракет', ''] + [_f1(v) for v in x['all']])
    t['rows'] = rows
    # места среди машин
    rk = [(lab, _rank(x['all'][j], j, u['id'])) for lab, j in (('по пехоте', 0), ('по БМП', 1), ('по танку в борт', 2))]
    rk = [f'{lab} {r}' for lab, r in rk if r]
    s['b'] = [b for b in s['b'] if not (b['t'] == 'p' and b['x'].startswith('Место среди'))]
    if rk:
        i = next((i for i, b in enumerate(s['b']) if b['t'] == 'note'), len(s['b']))
        s['b'].insert(i, dict(t='p', x=f'Место среди {SIMV["n_main"]} машин (по урону без ракет): ' + ', '.join(rk) + '.'))

def _hold(c, x):
    st = table(sec(c, 'Сколько держит'))
    if not st: return
    cw = SIMV['cls_win'].get(x['cls'])
    for r in st['rows']:
        if r[0].startswith('Бои за те же очки'):
            r[0] = f'Бои за те же очки · у {CLS_GEN.get(x["cls"], "класса")} в среднем {cw}%' if cw is not None else 'Бои за те же очки'
            r[1] = f'{x["win"]}%' if x['win'] is not None else '—'

def _own(c, x):
    t = table(sec(c, 'С кем сравнивал'))
    if not t: return
    for r in t['rows']:
        if '← этот юнит' in r[0]:
            nd = x.get('need')
            r[1] = f'{x["now"]} → {nd}' if nd is not None and nd != x['now'] else str(x['now'])
            r[4] = _f1(x['all'][0]); r[5] = _f1(x['all'][1])
            r[6] = f'{x["win"]}%' if x['win'] is not None else '—'

def _kogo(c, x):
    s = sec(c, 'Кого бьёт')
    if not s or not x['vs']: return
    now = x['now']
    L = sorted(x['vs'], key=lambda b: abs(math.log(b[2] / now)))
    near = [b for b in L if 1 / 1.45 <= b[2] / now <= 1.45]
    if len(near) < 4: near = L[:6]
    near = near[:9]
    G = [('Бьёт', [b for b in near if b[3] > 0.1]), ('Наравне', [b for b in near if -0.1 <= b[3] <= 0.1]),
         ('Проигрывает', [b for b in near if b[3] < -0.1])]
    notes = [b for b in s['b'] if b['t'] == 'note']
    s['b'] = [dict(t='p', x=f'**{l}:** ' + ' · '.join(f'{b[4]} {b[2]}' for b in sorted(g, key=lambda b: -b[2])))
              for l, g in G if g] + notes

def _how(c, x):
    """Раздел «Как посчитана цена»."""
    P = x.get('parts') or {}
    rows = []
    for k, l in (('veh', 'Бои с техникой врага · вес 50%'), ('inf', 'Бои с пехотой · вес 30%'), ('atgm', 'Бои с расчётами ПТУР · вес 20%')):
        if k in P: rows.append([l, _pr(P[k])])
    rows.append(['**Цена по боям**', f'**{_pr(x["fair"])}**'])
    b = [dict(t='table', head=['Что', 'Очков'], rows=rows),
         dict(t='p', x='Цена по боям — при какой цене машина бьётся с врагом на равных: 400–1600 м, в лоб и в борт, враг без грейдов. '
                       'Одна дорогая машина против нескольких дешёвых считается по закону Ланчестера.')]
    if x.get('why'):
        b.append(dict(t='p', x=f'Цену дальше не считал: {x["why"]}.'))
        return dict(k='Как посчитана цена', b=b)
    rows2 = [[f'Так стоит машина класса «{x["cls"]}» с такой силой', _pr(x['pp'])]]
    for k, m in sorted((x.get('mult') or {}).items(), key=lambda kv: -abs(math.log(kv[1]))):
        if abs(m - 1) >= 0.02:
            rows2.append([FEAT_RU.get(k, k) + (' — лучше, чем у класса' if m > 1 else ' — хуже, чем у класса'), '×' + f'{m:.2f}'.replace('.', ',')])
    rows2.append(['**Расчёт**', f'**{_pr(x["pred"])}**'])
    rows2.append(['Сейчас в моде', str(x['now'])])
    rows2.append(['Середина: 60% расчёта и 40% нынешней цены', _pr(x['mid'])])
    rows2.append(['**Надо**' + (' · разница меньше 10% — не трогать' if x['need'] == x['now'] else ' · до 5'), f'**{x["need"]}**'])
    b += [dict(t='table', head=['Что', 'Очков'], rows=rows2),
          dict(t='p', x='Мод ставит цены не строго по силе: у разведки много платят за глаза, у танков — почти только за бой. '
                        'Поэтому цену по боям сравниваю с машинами того же класса, а глаза, скорость, дым и места добавляю так, как их в среднем оценивает сам мод. '
                        'Чтобы не дёргать баланс, «Надо» — середина между расчётом и нынешней ценой. Если она отличается от цены меньше чем на 10% или на 3 очка — цену не трогать. '
                        'Машинам, которых в колоде не больше 3, подъём на 7% меньше.')]
    return dict(k='Как посчитана цена', b=b)

def sim_pre():
    if not SIMV: return
    D['notes']['П2'] = 'По новому расчёту: 400–1600 м, в лоб и в борт, враг без грейдов. Показаны машины врага с похожей ценой.'
    for u in UNITS:
        if u['k'] != 'v': continue
        for ci, c in enumerate(u['comps']):
            x = _sx(u['id'], ci)
            if not x:
                if u['id'] != 'v628':      # без оружия: «Кого бьёт» от старого расчёта не показываем
                    kb = sec(c, 'Кого бьёт')
                    if kb: kb['b'] = [dict(t='p', x='Оружия нет — в боях не участвует.')] + [b for b in kb['b'] if b['t'] == 'note']
                    for p in PEND.get((u['id'], ci), []):
                        if p['t'] == 'chk' and p['x'].startswith('Было:'):
                            p['t'] = 'was'; p['x'] = p['x'].replace(', цена ', ', ')
                            p['d'] = p['d'].split(' Цену, вердикт')[0] + ' Новый расчёт считает бои, а оружия у неё нет — цену не считал.'
                if (c.get('verdict') or '').startswith('Не считал'): continue
                why = ('Комплектации сайта собраны по одной опции из двух мест под оружие — новый расчёт их не считает.' if u['id'] == 'v628'
                       else 'Новый расчёт считает бои, а у этой комплектации нет оружия против земли. Её цена — за места и скорость.')
                PEND[(u['id'], ci)].append(dict(t='was', x='Вердикт из старого расчёта', d=why))
                SIM_DONE['оставлено старым'] += 1
                continue
            SIM_OLD[(u['id'], ci)] = (c.get('verdict'), c.get('now'), c.get('need'))
            kl = _kill(c, x)
            _fire_rates(u, ci, c, x, kl)
            _weapons(u, ci, c, x)
            _hold(c, x)
            _own(c, x)
            _kogo(c, x)
            if x.get('why'):
                c['verdict'] = 'Не считал'; c['vwhy'] = x['why']; c['need'] = None
            else:
                c['verdict'] = x['v']; c['vwhy'] = VWHY[x['v']]; c['need'] = x['need']
            # «Все цифры»: рекомендация
            for b in sec(c, 'Все цифры')['b']:
                if b['t'] == 'p' and re.match(r'^(Цену не трогай|Подними цену|Опусти цену|Цену не считал)', b['x']):
                    nd, now = c['need'], c['now']
                    b['x'] = (f'Цену не считал: {x["why"]}.' if x.get('why') else 'Цену не трогай.' if nd == now
                              else f'Подними цену с {now} до {nd}.' if nd > now else f'Опусти цену с {now} до {nd}.')
                    break
            # раздел «Как посчитана цена» — сразу после «Кого бьёт»
            i = next((i for i, s in enumerate(c['secs']) if s['k'].startswith('Кого бьёт')), 0)
            c['secs'].insert(i + 1, _how(c, x))
            # значки: оружие правили по базе — теперь посчитано без него
            for p in PEND.get((u['id'], ci), []):
                if p['t'] == 'chk' and p['x'].startswith('Оружие исправлено'):
                    p['t'] = 'db'
                    p['d'] = p['d'].split('. Цену и вердикт')[0] + '. Цена, вердикт и бои посчитаны новым расчётом уже без него.'
                elif p['t'] == 'chk' and p['x'].startswith('Было:'):
                    p['t'] = 'was'; p['x'] = p['x'].replace(', цена ', ', ')
                    p['d'] = p['d'].split(' Цену, вердикт')[0] + ' Цена, вердикт и бои пересчитаны новым расчётом по базе мода.'
            o = SIM_OLD[(u['id'], ci)]
            ov = (o[0] or '').split(' (')[0]
            oldtxt = f'Было: {ov}, {o[1]}' + (f' → {o[2]}' if o[2] and o[2] != o[1] else '')
            was = next((p for p in PEND.get((u['id'], ci), []) if p['x'].startswith('Было:')), None)
            if was: oldtxt = was['x'].replace('цена ', ''); ov = oldtxt[6:].split(',')[0]
            changed = ov != c['verdict'] or (o[2] or o[1]) != (c['need'] or c['now'])
            if changed and not was:
                PEND[(u['id'], ci)].append(dict(t='was', x=oldtxt, d='Так было в старом расчёте. Сейчас — новый расчёт боёв по базе мода.'))
            if changed:
                nv = c['verdict'] + (f', {c["now"]} → {c["need"]}' if c['need'] and c['need'] != c['now'] else f', {c["now"]}')
                fix(u, 'Новый расчёт', f'{c["cn"] or "Основная"}: {oldtxt[5:]} → стало {nv}.')
                SIM_DONE['вердикт или цена поменялись'] += 1
            SIM_DONE['комплектаций'] += 1

# ---------- после db_post ----------
OLDRX = re.compile(r'\d+(?:,\d+)?\s*с\b|\d+\s*%|бьёт|бьет|проигр|обыгр|выигр|сильнее|слабее|честн|дёшев|дешев|дорог|окупа|по цене|ровн|своих денег|'
                   r'выгодн|переплат|в самый раз|тянет|красная цена|сделка|бери\b|не нужен|не стоит|стоит как|лучш|хуже|уступ|равен|на равных|в дуэл|'
                   r'за равные|в бою|цен[уаы]|продают|\+\d|хорош|полезн|смысл|не даёт|не прибавляет|почти ничего|доплати|сразу ставь|ковыря|'
                   r'^(При этом|Но|Зато|А|Так что|Поэтому|И|Тоже)\b', re.I)
SUM_KEEP = {'v499', 'v543', 'v627'}      # тексты уже переписаны по базе мода

def _sents(t):
    return [p for p in re.split(r'(?<=[.!?])\s+(?=[A-ZА-ЯЁ«0-9])', t.strip()) if p]

def _winline(x):
    if x['win'] is None: return ''
    cw = SIMV['cls_win'].get(x['cls'])
    s = f'За те же очки выигрывает {x["win"]}% боёв с техникой врага'
    return s + (f', у {CLS_GEN.get(x["cls"], "класса")} в среднем {cw}%.' if cw is not None else '.')

def _overview():
    ov = D['pages']['overview']
    a = next((i for i, b in enumerate(ov) if b['t'] == 'h' and b.get('lv') == 3 and b['x'].startswith('Техника')), None)
    if a is None: return
    z = next((i for i in range(a + 1, len(ov)) if ov[i]['t'] == 'h' and ov[i].get('lv') == 3), len(ov))
    cheap, dear, tot = [], [], 0
    for u in UNITS:
        if u['k'] != 'v': continue
        ci = next((i for i, c in enumerate(u['comps']) if c.get('main')), 0)
        c = u['comps'][ci]; x = _sx(u['id'], ci)
        if not x or x.get('why'): continue
        tot += 1
        cn = c.get('cn') or ''
        nm = cn if cn.startswith(u['name']) else u['name'] + (f' {cn}' if cn and cn != 'База' and len(u['comps']) > 1 else '')
        now, nd = c['now'], c['need']
        if c['verdict'] in ('Имба', 'Выгодный'):
            b = max((b for b in x['vs'] if b[3] > 0.1 and b[2] <= 2 * now), key=lambda b: b[2], default=None)
            cheap.append((nd / now, f'{nm} — ' + (f'бьёт {b[4]} за {b[2]} — ' if b else '') + f'{now} → {nd}'))
        elif c['verdict'] in ('Дороговат', 'Переплата'):
            b = min((b for b in x['vs'] if b[3] < -0.1 and b[2] >= now / 2), key=lambda b: b[2], default=None)
            dear.append((nd / now, f'{nm} — ' + (f'проигрывает {b[4]} за {b[2]} — ' if b else '') + f'{now} → {nd}'))
    cheap.sort(key=lambda r: -r[0]); dear.sort(key=lambda r: r[0])
    B = [dict(t='h', lv=3, x='Техника: кто имба, кто переплата'),
         dict(t='p', x=f'По новому расчёту боёв цену стоит сдвинуть у {len(cheap) + len(dear)} из {tot}. По нажатию на юнита откроется оценка, кого он бьёт и почему такая цена.')]
    for title, sub, L in (('Слишком дёшево', 'Дешевле похожих машин. Цену поднять.', cheap), ('Слишком дорого', 'Дороже похожих машин. Цену опустить.', dear)):
        if not L: continue
        B += [dict(t='h', lv=4, x=title), dict(t='p', x=sub), dict(t='li', items=[r[1] for r in L[:10]])]
        if L[10:]: B += [dict(t='h', lv=4, x=f'Ещё {len(L) - 10}'), dict(t='li', items=[r[1] for r in L[10:]])]
    ov[a:z] = B

def _tests():
    T = D['pages']['tests']
    for b in T:
        if b['t'] != 'li': continue
        for i, it in enumerate(b['items']):
            if it.startswith('Т-90М бронебойным в лоб Абрамсу SEP, 400 м'):
                b['items'][i] = ('Т-90М бронебойным в лоб Абрамсу SEP · Урон в подсказке. Новый расчёт: 7,9 из 15 HP на 200 м, 7,0 на 400 м, 4,7 на 1000 м '
                                 '(старый давал 14,5 на 400 м). От этого зависит, сколько снарядов Т-90М нужно на Абрамс в лоб.')
            elif it.startswith('Абрамс SEP v2 бронебойным в лоб Т-90М'):
                b['items'][i] = ('Абрамс SEP v2 бронебойным в лоб Т-90М, 400 м · Новый расчёт: 7,3 из 15 HP, нужно 3 попадания '
                                 '(старый: 17, то есть ваншот).')
            elif it.startswith('Т-90М бронебойным в борт Абрамсу SEP'):
                b['items'][i] = ('Т-90М бронебойным в борт Абрамсу SEP, 200 м · Новый расчёт: 8,1 из 15 HP, на 400 м 7,5 (старый: 14,7). '
                                 'Вместе с проверкой в лоб покажет, сколько урона даёт снаряд Т-90М по Абрамсу.')
            elif it.startswith('БТР-80 пулемётами по 8 Штурмовикам'):
                b['items'][i] = ('БТР-80 пулемётами по 8 Штурмовикам, 30 секунд · Новый расчёт: на 200 м у отряда останется 51% HP, на 400 м 72% '
                                 '(старый: 46% и 86%). От этого зависят цены всех броневиков с пулемётом.')
        if any(it.startswith('Т-90М бронебойным в лоб Абрамсу SEP ·') for it in b['items']) and not any(it.startswith('БМП-2 бронебойными') for it in b['items']):
            b['items'].append('БМП-2 бронебойными по Брэдли в лоб, 800 м · Новый расчёт: урон за попадание 0,65, нужно 16 попаданий, '
                              'попадает 43% — около 37 выстрелов (на счётчике патронов ×4). Проверяет точность автопушек по технике.')

def sim_post():
    if not SIMV: return
    for u in UNITS:
        if u['k'] != 'v': continue
        for ci, c in enumerate(u['comps']):
            for r in c.get('rate', []):
                if r['l'] in SIM_FIRE and r.get('tg') == DBTAG and _sx(u['id'], ci): r['tg'] = SIMTAG
            x = _sx(u['id'], ci)
            if not x: continue
            old = ' '.join(c['sum']).strip()
            nums = sec(c, 'Все цифры')
            keep = old if u['id'] in SUM_KEEP or old.startswith('Оружия нет') else ' '.join(s for s in _sents(old) if not OLDRX.search(s))
            # «Все цифры»: [рекомендация, старый текст, характеристики] — старый текст подписать
            if nums:
                for b in nums['b'][1:]:
                    if b['t'] == 'p' and not re.match(r'^\d+ HP · ', b['x']) and not b['x'].startswith('_'):
                        b['x'] = '_Старый разбор (до нового расчёта):_ ' + b['x']
                        break
            c['sum'] = [s for s in (keep, _winline(x)) if s]
    _overview()
    _tests()
    rz = D['pages'].get('razbory')
    if rz is not None and not (rz and rz[0].get('x', '').startswith('_Разборы написаны')):
        rz.insert(0, dict(t='p', x='_Разборы написаны по старому расчёту. Цены и вердикты техники в карточках — уже по новому; где они разошлись, в карточке значок «Было: …»._'))
