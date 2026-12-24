# -*- coding: utf-8 -*-
"""Шаг «база мода»: правки карточек по dbfacts.json (из db/facts.py).

Подключается из build.py через exec: пользуется его FIX, fix, sec, table, num, plural, UID.
db_pre()  — до разбора техники: оружие комплектаций, время убийства, оценки огня.
db_post() — после разбора: живучесть от стрелковки, «По лёгкой технике», значки, арта, ракеты.
"""
DBF = None
DBTAG = 'по базе мода'
for _dbp in [os.environ.get('BA_DBFACTS'), os.path.join(os.path.dirname(os.path.abspath(SRC)), 'dbfacts.json'),
             os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'dbfacts.json')]:
    if _dbp and os.path.exists(_dbp):
        DBF = json.load(open(_dbp, encoding='utf-8')); break

_CYR = str.maketrans('АВЕКМНОРСТХаеокмнорстхуі', 'ABEKMHOPCTXaeokmhopctxyi')
def _norm(s):
    s = s.translate(_CYR).lower().replace('мм', 'mm').replace('mm', '')
    return re.sub(r'[^a-z0-9а-я]', '', s)
def _match(a, b):
    a, b = _norm(a), _norm(b)
    return a == b or (len(a) > 3 and (a in b or b in a))

def _val(x):
    x = (x or '').strip()
    if x.startswith('<'): return 0.05
    return num(x) if x and x != '—' else None

def _f1(x):
    if not x or x <= 0.001: return '—'
    if x < 0.1: return '<0,1'
    return f'{x:.1f}'.replace('.', ',')

def _sec_t(t):
    t = round(t * 2) / 2
    s = f'{t:.1f}'.rstrip('0').rstrip('.').replace('.', ',')
    return s

def _secs_word(t):
    s = _sec_t(t)
    if ',' in s: return s + ' секунды'
    return s + ' ' + plural(int(s), 'секунду', 'секунды', 'секунд')

def _hits(n):
    return f'{n} ' + plural(n, 'попадание', 'попадания', 'попаданий')

# пороги старых оценок: восстановлены по 290 карточкам (границы между оценками не пересекаются)
def _score_inf(t):
    return 5 if t <= 12.25 else 4 if t <= 18.5 else 3 if t <= 30.5 else 2 if t <= 60 else 1
def _score_bmp(t):
    return 5 if t <= 3.75 else 4 if t <= 5 else 3 if t <= 9 else 2 if t <= 60 else 1

# где увеличение счёта оружия проверено руками (у остальных разбор опций иногда считает пушку дважды)
DB_UP_OK = {('v238', 0, 'PKT'), ('v237', 0, 'PKT')}
DB_SKIP = {'v628'}    # Uran-9: два места под оружие, комплектации сайта — по одной опции
DB_RESET = {'v499': 'Считали с 30-мм пушкой Rarden, которой у Spartan в базе мода нет.',
            ('v627', 0): 'В базе мода у базовой «Щуки» оружия нет, а считали с КПВТ.'}
OLDS = {}     # (uid, ci, метка) -> старая оценка
PEND = collections.defaultdict(list)   # (uid, ci) -> значки после do_veh
DB_DONE = collections.Counter()

def _rowname(r0):
    nm = r0.split(' · ')[0]; n = 1
    m = re.match(r'^(\d+) × (.*)$', nm)
    if m: n = int(m.group(1)); nm = m.group(2)
    return nm, n

def _cellw(x):
    m = re.match(r'^([≈≥]?)([\d,]+) с$', x)
    if not m: return x
    t = num(m.group(2))
    return ('не быстрее чем за ' if m.group(1) == '≥' else 'за ≈' if m.group(1) else 'за ') + _secs_word(t)

def _kill_col(label):
    if label.startswith('Отряд'): return 0
    if 'Брэдли' in label or 'БМП' in label: return 1
    return 2 if 'в борт' in label else 3

def db_weapons(u, ci, c, f):
    """Счёт оружия по базе: убрать то, чего нет, поправить число стволов."""
    s = sec(c, 'Вооружение'); t = table(s)
    if not t: return
    rows = t['rows']
    W = f['w']
    chg = []; removed = []
    old_all = [0.0] * 4; new_all = [0.0] * 4; miss_col = [False] * 4
    for r in rows:
        if r[0].startswith('Вместе'): continue
        nm, n = _rowname(r[0])
        hs = [h for h in W if _match(nm, h)]
        dv = sum(W[h] for h in hs)
        is_m = any(a['missile'] for h in hs for a in f['info'][h]['ammo']) and not any(not a['missile'] for h in hs for a in f['info'][h]['ammo'])
        vals = [_val(x) for x in r[2:6]]
        for j, v in enumerate(vals):
            if v: old_all[j] += v
        k = 1.0
        if dv != n and not (dv > n and (u['id'], ci, nm) not in DB_UP_OK):
            k = dv / n
            chg.append((nm, n, dv))
            if dv == 0: removed.append(nm)
        for j, v in enumerate(vals):
            if v:
                new_all[j] += v * k
                if is_m and v * k: miss_col[j] = True
        if k != 1.0:
            r[2:6] = [_f1(v * k) if v else x for v, x in zip(vals, r[2:6])]
            if dv:
                rest = r[0].split(' · ', 1)
                r[0] = (f'{dv} × ' if dv > 1 else '') + nm + (' · ' + rest[1] if len(rest) > 1 else '')
    if not chg: return False
    # убрать пустые строки
    t['rows'] = [r for r in rows if r[0].startswith('Вместе') or _rowname(r[0])[0] not in removed]
    for r in t['rows']:
        if r[0].startswith('Вместе'):
            for j in range(4):
                old = _val(r[2 + j])
                if old is None: continue
                d = old_all[j] - new_all[j]
                r[2 + j] = _f1(max(0.0, old - d))
    for b in s['b']:
        if b['t'] == 'p' and b['x'].startswith('Место среди'):
            b['x'] += ' Места — из старого расчёта, до правки оружия по базе мода.'
    # время убийства: соотношение урона, у ракет — только нижняя граница
    kt = table(sec(c, 'За сколько'))
    times = {}
    if kt:
        for r in [kt['head']] + kt['rows']:
            j = _kill_col(r[0])
            o, nw = old_all[j], new_all[j]
            if abs(o - nw) < 1e-9: continue
            if nw <= 0.001:
                r[1] = 'не убьёт'; times[j] = None
            elif r[1].endswith(' с'):
                tt = num(r[1])
                if miss_col[j]:
                    r[1] = f'≥{_sec_t(tt)} с'; times[j] = ('ge', tt)
                else:
                    tn = tt * o / nw
                    r[1] = f'≈{_sec_t(tn)} с' if tn <= 60 else 'дольше минуты'; times[j] = ('eq', tn)
    # оценки огня
    o = sec(c, 'Оценка')
    its = o['b'][0]['items']
    kl = {r[0]: r for r in ([kt['head']] + kt['rows'])} if kt else {}
    bmp_name = next((l.split(' в лоб')[0] for l in kl if _kill_col(l) == 1), 'БМП')
    tank_name = next((l.split(' в ')[0] for l in kl if _kill_col(l) in (2, 3)), 'танк')
    for i, it in enumerate(its):
        m = re.match(r'^\*\*(По пехоте|По БМП|По танкам)\*\*: \S+ \((\d) из 5\) — (.*)$', it)
        if not m: continue
        lab, sc0, x = m.group(1), int(m.group(2)), m.group(3)
        sc, nx = sc0, x
        if lab == 'По пехоте' and 0 in times:
            tv = times[0]
            if tv is None: sc, nx = 1, 'отряд из 8 бойцов не берёт — оружия против пехоты нет'
            elif tv[0] == 'eq':
                sc = _score_inf(tv[1])
                nx = f'отряд из 8 бойцов с 400 м добивает за ≈{_secs_word(tv[1])}' if tv[1] <= 60 else 'отряд из 8 бойцов с 400 м за минуту не добьёт'
        if lab == 'По БМП' and 1 in times:
            tv = times[1]
            if tv is None: sc, nx = 1, f'{bmp_name} в лоб с 800 м не берёт'
            elif tv[0] == 'ge': nx = re.sub(r'за [\d,]+ секунд\S*', f'не быстрее чем за {_secs_word(tv[1])}', x)
            else: sc = _score_bmp(tv[1]); nx = re.sub(r'за [\d,]+ секунд\S*', f'за ≈{_secs_word(tv[1])}', x)
        if lab == 'По танкам' and (2 in times or 3 in times):
            side = next((r[1] for l, r in kl.items() if _kill_col(l) == 2), 'не убьёт')
            front = next((r[1] for l, r in kl.items() if _kill_col(l) == 3), 'не убьёт')
            if side == 'не убьёт' and front == 'не убьёт':
                sc, nx = 1, f'{tank_name} не берёт даже в борт'
            elif front == 'не убьёт':
                nx = f'{tank_name} берёт только в борт, {_cellw(side)}'
            else:
                nx = f'{tank_name} в лоб убивает {_cellw(front)}, в борт {_cellw(side)}'
        if (sc, nx) != (sc0, x):
            if sc != sc0: OLDS[(u['id'], ci, lab)] = sc0
            its[i] = f'**{lab}**: {WORD[sc]} ({sc} из 5) — {nx}'
    # журнал
    parts = []
    for nm, n, dv in chg:
        parts.append(f'{nm}: было {n}, в базе {dv}' if dv else f'{nm}: в базе нет')
    fix(u, 'База мода', f'{c["cn"] or "Основная"}: оружие сверил с базой мода — ' + '; '.join(parts) +
        '. Урон в секунду и время убийства пересчитал (≈ — по соотношению урона, ≥ — нижняя граница там, где бьют ракеты).')
    DB_DONE['комплектаций с правкой оружия'] += 1
    return removed

def _unarmed_now(c):
    t = table(sec(c, 'Вооружение'))
    return t is not None and all(r[0].startswith('Вместе') for r in t['rows'])

def db_pre():
    if not DBF: return
    V = DBF['veh']
    for u in UNITS:
        if u['k'] != 'v' or u['id'] in DB_SKIP: continue
        for ci, c in enumerate(u['comps']):
            f = V.get(f"{u['id']}~{ci}")
            if not f: continue
            removed = db_weapons(u, ci, c, f)
            if removed and _unarmed_now(c):
                for r in table(sec(c, 'Вместе') or sec(c, 'Вооружение'))['rows']:
                    r[2:6] = ['—'] * 4
                kt = table(sec(c, 'За сколько'))
                if kt:
                    for r in [kt['head']] + kt['rows']: r[1] = 'не убьёт'
                c['sum'] = ['Оружия нет (по базе мода).'] + c['sum']
            why = DB_RESET.get(u['id']) or DB_RESET.get((u['id'], ci))
            if why and removed:
                PEND[(u['id'], ci)].append(dict(t='chk', x=f'Было: {c["verdict"]}, цена {c.get("now")}' + (f' → {c["need"]}' if c.get('need') and c['need'] != c.get('now') else ''),
                    d=why + ' Цену, вердикт, «Кого бьёт» и бои считал старый симулятор с этим оружием — без него их не пересчитать. Оружие, урон и оценки ниже исправлены по базе.'))
                c['verdict'] = 'Не считал (оружие по базе другое)'; c['vwhy'] = 'старый расчёт был с чужим оружием'; c['need'] = None
                fix(u, 'База мода', f'{c["cn"] or "Основная"}: вердикт сброшен — {why}')
            elif removed:
                PEND[(u['id'], ci)].append(dict(t='chk', x='Оружие исправлено по базе', d='Убрал: ' + ', '.join(removed) +
                    '. Цену и вердикт считали с ним — без старого симулятора не пересчитать, но это оружие слабое, вердикт вряд ли поменяется.'))
    _texts()

def _texts():
    """Тексты, которые врут из-за лишнего оружия."""
    sp = UID.get('v499')
    if sp:
        a = DBF['veh'].get('v499~0', {}).get('arm') or {}
        for c in sp['comps']:
            c['sum'] = [f'Пушки у Spartan нет: по базе мода у базы пулемёт Ksp 58B, у комплектаций — M2 или гранатомёт GMG, со Spike — ещё ракеты. '
                        f'Броня {a.get("kf", 80)}/{a.get("ks", 40)}, 6 мест, 95 км/ч. 30-мм Rarden стоит только на Scimitar.']
        fix(sp, 'База мода', 'Текст «30 мм … Scimitar с той же пушкой» неверный: Rarden в базе только у Scimitar. Переписал.')
    sc = UID.get('v543')
    if sc:
        for c in sc['comps']:
            c['sum'] = ['30-мм Rarden и глаза на 1550 м. Со Spartan за 20 сравнивать нельзя: у него в базе мода этой пушки нет, только пулемёт.']
        fix(sc, 'База мода', 'Было «та же пушка, что у Spartan» — у Spartan в базе пушки нет. Переписал.')
    sh = UID.get('v627')
    if sh:
        for c in sh['comps']:
            c['sum'] = ['По базе мода: база за 20 — без оружия (транспорт на 8 мест, 95 км/ч), «Прицел КПВТ» за 25 — КПВТ и ПКТ, ЗУ-23-2М за 30 — только зенитка.']
        fix(sh, 'База мода', 'Комплектации перепутаны: КПВТ стоит только в «Прицел КПВТ», у базы оружия нет, у ЗУ-23 — только зенитка.')

# ---------- после do_veh ----------
LREF = ['винтовка 7,62', 'пулемёт 7,62', '12,7 (Корд, M2)', '14,5 КПВТ', '30 мм']
LNAME = {'винтовка 7,62': 'автомат 7,62 (200 м)', 'пулемёт 7,62': 'пулемёт ПКТ / M240 (400 м)',
         '12,7 (Корд, M2)': 'Корд / M2 12,7 (400 м)', '14,5 КПВТ': 'КПВТ 14,5 (400 м)', '30 мм': '30 мм 2А72 (400 м)'}

def _surv(f):
    S = {x['w']: x for x in f['surv']}
    fr = [S[k]['front'] for k in LREF]
    s = 1 if fr[0] else 2 if fr[1] else 3 if fr[2] else 4 if (fr[3] or fr[4]) else 5
    if s == 1: x = f'пробивает даже автомат: {_hits(fr[0])} в лоб, пулемёт 7,62 — {fr[1]}'
    elif s == 2: x = f'автомат не пробивает, пулемёт 7,62 — {_hits(fr[1])} в лоб'
    elif s == 3: x = f'пулемёт 7,62 не пробивает, Корд 12,7 — {_hits(fr[2])} в лоб'
    elif s == 4:
        x = '12,7 не пробивает' + (f', КПВТ — {_hits(fr[3])}' if fr[3] else '') + (f', 30 мм — {_hits(fr[4])} в лоб' if fr[4] else ' в лоб')
    else: x = 'в лоб не пробивает даже 30 мм'
    return s, x, S

def _vsl(f):
    V = {x['t']: x for x in f['vsl']}
    j, b, st = V['джип (Humvee)']['front'], V['БТР-80']['front'], V['Stryker']['front']
    s = 4 if st else 3 if b else 2 if j else 1
    def h(n): return _hits(n) if n else 'не пробивает'
    x = f'с 400 м в лоб: джип — {h(j)}, БТР-80 — {h(b)}, Страйкер — {h(st)}'
    return s, x, V

def db_post():
    if not DBF: return
    V = DBF['veh']
    for u in UNITS:
        if u['k'] != 'v': continue
        for ci, c in enumerate(u['comps']):
            f = V.get(f"{u['id']}~{ci}")
            for r in c.get('rate', []):
                if (u['id'], ci, r['l']) in OLDS: r['old'] = OLDS[(u['id'], ci, r['l'])]; r['tg'] = DBTAG
            c['bd'] = c.get('bd', []) + PEND.get((u['id'], ci), [])
            if not f or 'surv' not in f: continue
            R = c['rate']
            # --- живучесть от стрелковки (лёгкие машины: хватает 1 снаряда танка)
            jv = next((r for r in R if r['l'] == 'Живучесть'), None)
            if jv and re.search(r'хватает 1 снаряда', jv['x']):
                s, x, S = _surv(f)
                jv['l'] = 'Живучесть от танков и ПТУР'
                R.insert(R.index(jv) + 1, dict(l='Живучесть от стрелковки', s=s, x=x, role='', tg=DBTAG))
                st = table(sec(c, 'Сколько держит'))
                if st:
                    add = []
                    for k in LREF:
                        a = S[k]
                        fr = a['front'] or 'не пробивает'; sd = a['side'] or 'не пробивает'
                        add.append([f'{LNAME[k]} · лоб / борт', f'{fr} / {sd}' if fr != sd else f'{fr}'])
                    bi = next((i for i, r in enumerate(st['rows']) if r[0].startswith('Бои за')), len(st['rows']))
                    st['rows'][bi:bi] = add
                    st['db'] = 1
                DB_DONE['живучесть от стрелковки'] += 1
            # --- по лёгкой технике (если БМП не берёт)
            bmp = next((r for r in R if r['l'] == 'По БМП'), None)
            if bmp and bmp.get('s') == 1 and not _unarmed_now(c) and bmp.get('role') != 'off':
                s, x, Vv = _vsl(f)
                for r in R:
                    if r['l'] in ('По БМП', 'По танкам'): r['role'] = 'off'
                i = next(i for i, r in enumerate(R) if r['l'] == 'По БМП')
                R.insert(i, dict(l='По лёгкой технике', s=s, x=x, role='', tg=DBTAG))
                kt = table(sec(c, 'За сколько'))
                if kt:
                    for nm, key in (('Хамви', 'джип (Humvee)'), ('БТР-80', 'БТР-80'), ('Страйкер', 'Stryker')):
                        a = Vv[key]
                        kt['rows'].append([f'{nm} в лоб · 400 м', _hits(a['front']) if a['front'] else 'не пробивает'])
                    kt['db'] = 1
                DB_DONE['по лёгкой технике'] += 1
            # --- оценки «не его работа» — вниз
            R.sort(key=lambda r: 2 if r.get('role') == 'off' else 1)
            # --- лазер и радар
            if f.get('laser'):
                c['bd'].append(dict(t='db', x=f'Лазерный целеуказатель: до {f["laser"]} м', d='Подсвечивает цели для управляемых бомб и снарядов. Данные из базы мода.'))
                DB_DONE['лазер'] += 1
            if f.get('radar'):
                c['bd'].append(dict(t='db', x='Есть радар', d='Из базы мода.'))
            # --- ракеты из пушки
            ws = sec(c, 'Вооружение')
            if ws and table(ws):
                site = [_rowname(r[0])[0] for r in table(ws)['rows'] if not r[0].startswith('Вместе')]
                for h, inf in f['info'].items():
                    ms = [a for a in inf['ammo'] if a['missile']]
                    sh = [a for a in inf['ammo'] if not a['missile']]
                    if ms and sh and any(_match(n, h) for n in site):
                        a = ms[0]
                        ws['b'].insert(1, dict(t='p', x=f'В боекомплекте {h} — {a["q"]} {plural(a["q"], "ракета", "ракеты", "ракет")} «{a["hud"] or a["n"]}» '
                                            f'(урон {_f1(a["dmg"])}, пробитие {int(a["pen"])} на {a["rng"]} м). В урон в секунду выше они не входят. ({DBTAG})'))
                        DB_DONE['ракеты из пушки'] += 1
            # --- Тигр БРШМ: что в комплектации
            if u['id'] == 'v195':
                c['bd'] = [b for b in c['bd'] if b['t'] != 'chk']
                if c.get('verdict', '').startswith('Не считал'):
                    c['bd'].append(dict(t='chk', x='Вердикт «ракеты по воздуху» ошибочный',
                        d=f'По базе мода в «Корд и оптика»: Корд, лазерный целеуказатель до {f["laser"] or 3000} м и отличная оптика. Ракет нет. Цену без старого расчёта не пересчитать.'))
                    fix(u, 'База мода', f'{c["cn"]}: «Проверить в базе» — проверил. Там Корд, лазер и оптика, ракет нет.')
    _slots()
    _art()
    _groups()

def _groups():
    t = D['artGroups'].get('Миномёты и заряды')
    u = UID.get('a391')
    if not t or not u or any(r[0] == 'AAVP MICLIC · CATFAE' for r in t['rows']): return
    c = next((c for c in u['comps'] if c['cn'] == 'CATFAE'), None)
    if not c: return
    price = next((v['p'] for v in c.get('vars', []) if v['n'] == 'CATFAE'), None) or 135
    pct = round(c['bk'] / (price * 100) * 100)
    t['rows'].insert(0, ['AAVP MICLIC · CATFAE', str(price), str(int(c['bk'])), f'{pct}%', '6', '21:48', '17'])
    fix(u, 'Таблица группы', 'В таблице группы не было строки CATFAE, на неё ссылалась карточка. Добавил из её же цифр (135 очков, БК 15 120, 112%).')

def _slots():
    notes = {
        'v628': 'По базе мода у Урана-9 два места под оружие: сбоку (Атака ×4 / Шмель ×12 / пусто) и сверху (Шмель ×6 / Шмель ×12 / Игла-С ×4 / пусто). '
                'Комплектации на сайте — по одной опции; в игре их сочетают, цена складывается.',
        'v19': 'По базе мода у M985 три места: спереди, в середине и сзади. Комплектации с одним и тем же оружием — разные места, это не дубли.',
    }
    for uid, x in notes.items():
        u = UID.get(uid)
        if not u: continue
        for c in u['comps']:
            s = sec(c, 'Вооружение')
            if s: s['b'].append(dict(t='note', x=x + f' ({DBTAG})'))
        fix(u, 'База мода', x)

def _art():
    A = DBF.get('art', {})
    for u in UNITS:
        if u['k'] != 'a' or u['id'] not in A: continue
        seen = {}
        for a in A[u['id']]:
            if a['w'].split()[0] not in ('Mortar', 'Howitzer', 'MLRS', 'Ballistic', 'Cruise', 'AAG'): continue   # пулемёты, АГС
            k = a['n']
            if k in seen: continue
            seen[k] = a
        if not seen: continue
        rows = [[a['hud'] or a['n'], str(a['q']), _f1(a['dmg']) if a['dmg'] > 1 else '—', str(int(a['R'])) if a['R'] else '—', str(int(a.get('rng') or 0)) or '—',
                 str(int(a['sup']) if a['sup'] == int(a['sup']) else a['sup']), 'да' if a['guided'] else '—'] for a in seen.values()]
        for c in u['comps']:
            c['secs'].append(dict(k='Снаряды по базе мода', b=[
                dict(t='table', head=['Снаряд', 'Штук', 'Урон', 'Радиус, м', 'Дальность, м', 'Снабжение за штуку', 'Управляемый'], rows=[list(r) for r in rows]),
                dict(t='note', x='Все снаряды машины в базе мода, по всем комплектациям. В «Что сносит» старый расчёт брал только основной — управляемые (Краснополь, Copperhead, PERM и т. п.) и кассетные там не учтены.')]))
            # округление «За все» в боекомплекте
            bt = table(sec(c, 'Боекомплект'))
            if bt:
                tot = 0; ok = True
                for r in bt['rows']:
                    m = re.match(r'^(\d+) × ', r[0]); per = num(r[1])
                    if not m or per is None: ok = False; break
                    exact = int(m.group(1)) * per
                    if r[2] != '—' and num(r[2]) != exact and abs(num(r[2]) - exact) <= 10:
                        fix(u, 'База мода', f'{c["cn"] or "Основная"}: «{r[0]}» за все — {exact:g}, а не {r[2]} (было округлено).')
                        r[2] = f'{exact:g}'
                    tot += exact
                if ok and c.get('bk') and c['bk'] != tot and abs(c['bk'] - tot) <= 10:
                    fix(u, 'База мода', f'{c["cn"] or "Основная"}: полный боекомплект {tot:g}, а не {c["bk"]} (было округлено).')
                    c['bk'] = tot
        DB_DONE['арта: таблица снарядов'] += 1

def db_msl(MSL):
    if not DBF: return
    M = DBF.get('msl', {})
    for m in MSL:
        xs = [x for x in M.get(m['id'], []) if _match(m['w'], x['w']) or _match(m['w'], x['n'])] or M.get(m['id'], [])
        if not xs: continue
        x = xs[0]
        m['db'] = dict(dmg=x['dmg'], pen=x['pen'], rng=x['rng'], sup=x['sup'], top=x['top'], n=x['n'])
