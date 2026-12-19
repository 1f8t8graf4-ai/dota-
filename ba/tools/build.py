#!/usr/bin/env python3
"""Справочник BA: data.json (из parse.py) -> правки по ТЗ Gemini -> site/data.js

Запуск: python3 build.py [data.json] [site/]
Все правки пишутся в журнал (FIX), сайт показывает их у юнита и на странице «Что поменял».
"""
import json, re, sys, os, collections, math

SRC = sys.argv[1] if len(sys.argv) > 1 else 'data.json'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'site'
D = json.load(open(SRC))
UNITS = D['units']
UID = {u['id']: u for u in UNITS}

FIX = collections.defaultdict(list)    # uid -> [(вид, текст)]
def fix(u, kind, txt):
    if (kind, txt) not in FIX[u['id']]:
        FIX[u['id']].append((kind, txt))

def num(s):
    s = str(s).replace('\u00a0', '').replace(' ', '').replace(',', '.').replace('−', '-')
    m = re.match(r'^[<>]?(-?\d+(?:\.\d+)?)', s)
    return float(m.group(1)) if m else None

def sec(c, k):
    for s in c['secs']:
        if s['k'].startswith(k):
            return s
    return None

def table(s):
    if not s: return None
    for b in s['b']:
        if b['t'] == 'table':
            return b
    return None

def paras(c, k):
    s = sec(c, k)
    return [b for b in s['b'] if b['t'] == 'p'] if s else []

def map_text(c, fn):
    """Применить fn ко всем текстам карточки (sum, p, li, ячейки таблиц)."""
    c['sum'] = [fn(x) for x in c['sum']]
    for s in c['secs']:
        for b in s['b']:
            if b['t'] in ('p', 'note'):
                b['x'] = fn(b['x'])
            elif b['t'] in ('li', 'ol'):
                b['items'] = [fn(x) for x in b['items']]
            elif b['t'] == 'table':
                b['head'] = [fn(x) for x in b['head']]
                b['rows'] = [[fn(x) for x in r] for r in b['rows']]

def plural(n, one, few, many):
    n = abs(int(n))
    if n % 10 == 1 and n % 100 != 11: return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14: return few
    return many

WORD = {1: 'плохо', 2: 'слабо', 3: 'средне', 4: 'хорошо', 5: 'отлично'}

# ---------- индекс имён для ссылок ----------
IDX = {}
def idx_add(k, uid):
    k = k.strip()
    if k and k not in IDX:
        IDX[k] = uid
for u in UNITS:
    n = u['name']
    idx_add(n, u['id'])
    m = re.match(r'^(.*) \((.*)\)$', n)
    if m:
        idx_add(m.group(1) + ' · ' + m.group(2), u['id'])
        idx_add(m.group(1) + ' ' + m.group(2), u['id'])
for u in UNITS:
    for c in u['comps']:
        if c['cn']:
            idx_add(u['name'] + ' · ' + c['cn'], u['id'])
            idx_add(u['name'] + ' ' + c['cn'], u['id'])
    m = re.match(r'^(.*) \((.*)\)$', u['name'])
    if m:
        idx_add(m.group(1), u['id'])

def lookup(name):
    name = name.replace(' ← этот юнит', '').strip()
    if name in IDX: return IDX[name]
    n2 = re.sub(r'\s*\(.*?\)\s*$', '', name)
    return IDX.get(n2)

# ---------- оружие пехоты ----------
AA_KEYS = ('по воздуху',)
def inf_weapons(c):
    t = table(sec(c, 'Вооружение'))
    out = []
    if not t: return out
    for r in t['rows']:
        if r[0].startswith('Все стволы'): continue
        m = re.match(r'^(\d+) × (.+?)(?: · (.*))?$', r[0])
        n, name, note = (int(m.group(1)), m.group(2), m.group(3) or '') if m else (1, r[0], '')
        rng = num(r[1].replace('м', '')) if r[1] else None
        mm = re.search(r'(\d+) ракет', note)
        out.append(dict(n=n, name=name, note=note, rng=rng, pen=num(r[2]), dmg=num(r[3]),
                        aa='по воздуху' in note,
                        msl=int(mm.group(1)) if mm else None))
    return out

def stats_line(c):
    for b in paras(c, 'Все цифры'):
        if re.search(r'\d+ бойцов ·', b['x']) or re.search(r'HP ·', b['x']):
            return b
    return None

def stat(c, key):
    b = stats_line(c)
    if not b: return None
    for part in b['x'].split(' · '):
        if part.endswith(' ' + key) or (' ' + key) in part:
            return part.replace(key, '').strip()
    return None

# ---------- категории (ТЗ Gemini 3.9) ----------
def new_cat(u, c):
    g = u['g']; n = u['name']
    if u['k'] == 'i':
        if re.match(r'^(Kord|KPV|M2 HMG|SPG-9|GMG|Mk19|AGS-40|VDV AGS-30|HMG & GMG|Rangers Mk47)', n) or n.startswith('Motopekhota (АГС') or 'AGS' in n and 'Motopekhota' in n:
            return 'Огневая поддержка'
        if re.match(r'^(Snaiprid|Snaiperu komanda|Pogranichniki \(Снайперы|Spetsnaz VMF \(Снайперы)', n):
            return 'Снайперы'
        if re.match(r'^(Troopers AT|Rangers Javelin|CAAT)', n):
            return 'Пехота с ПТУР'
        if re.match(r'^(Marines|Morskaya pekhota)', n):
            return 'Обычная пехота'
        if re.match(r'^Assaultmen', n):
            return 'Штурмовая пехота'
        return g
    if u['k'] == 'v':
        if re.match(r'^(ACV|RSOV|Wolf WMIK)', n): return 'Лёгкая техника'
        if re.match(r'^(BMO-T|M1283)', n): return 'БМП и тяжёлые'
        if g == 'Разведка и ПТ':
            return 'Истребители танков' if VEH_AT.get(u['id']) else 'Разведка'
        return g
    return g

ATGM_RE = re.compile(r'(Kornet|Konkurs|Fagot|Faktoriya|Metis|Metys|TOW|Spike|Javelin|Milan|MAPATS|Kokon|Shturm|Ataka|Khrizantema|RBS 56|Dragon|Fletcher|Bulat|BLAAM|Sokol|Svir|Invar|Arkan|Shillelagh|Konkurs)', re.I)
VEH_AT = {}

# ================= ПЕХОТА =================
VANILLA = {  # «Спорные семь» из Разборов: цена сейчас -> надо (ваниль)
    'Shturmoviki': '35 → 50, в ваниле 31',
    'STT': '55 → 70, в ваниле 49',
    'Chernye Berety (РШГ)': '75 → 90, в ваниле 67',
    'Green Berets (XM25)': '60 → 65, в ваниле 40',
    'Pulemetchiki PKP (ПКП)': '30 → 20, в ваниле 40',
    'Mech. Engineers (Ближний бой)': '30 → 25, в ваниле 34',
    'Spike': '55 → 45, в ваниле 61',
}

ROLE_I = {  # что главное у категории: оценки сверху, остальное — серым «не его работа»
    'ПЗРК': (['По авиации'], ['Вблизи', 'Вдали', 'По технике']),
    'Расчёты ПТУР': (['По технике'], ['Вблизи', 'Вдали']),
    'Снайперы': (['Вдали', 'Дальность', 'Глаза'], ['По технике']),
    'Огневая поддержка': ([], []),
}

RATE_RE = re.compile(r'^\*\*(.+?)\*\*:\s*(.*)$')
def parse_rating(it):
    m = RATE_RE.match(it)
    if not m: return dict(l='', s=None, x=it)
    l, rest = m.group(1), m.group(2)
    m2 = re.match(r'^(\S+) \((\d) из 5\)\s*—\s*(.*)$', rest)
    if m2:
        return dict(l=l, s=int(m2.group(2)), x=m2.group(3))
    return dict(l=l, s=None, x=rest)

def aa_score(launch, total, rng):
    s = 2 if total <= 3 else 3 if total <= 4 else 4
    if rng and rng >= 2100: s += 1
    if launch >= 2: s += 1
    return max(1, min(5, s))

def range_score(r):
    if r is None: return None
    return 1 if r < 400 else 2 if r < 600 else 3 if r < 900 else 4 if r < 1100 else 5

def do_inf(u):
    for c in u['comps']:
        W = inf_weapons(c)
        ground = [w for w in W if not w['aa']]
        maxpen = max([w['pen'] or 0 for w in ground] or [0])
        maxrng = max([w['rng'] or 0 for w in ground] or [0])
        infrng = max([w['rng'] or 0 for w in ground if (w['pen'] or 0) < 150] or [0])
        at = [w for w in ground if (w['pen'] or 0) >= 100]
        atgm = [w for w in ground if (w['pen'] or 0) >= 400 and (w['rng'] or 0) >= 1000]
        aa = [w for w in W if w['aa']]
        men = num(stat(c, 'бойцов') or '') or 0
        dps_row = [r for r in table(sec(c, 'Вооружение'))['rows'] if r[0].startswith('Все стволы')]
        dps = num(dps_row[0][4]) if dps_row else 0
        cat = u['cat']
        c['x'] = dict(maxpen=maxpen, maxrng=maxrng, men=men, dps=dps,
                      at=bool(at), atgm=bool(atgm), aa=bool(aa))

        # --- дубли строк оружия (i470 M1014)
        t = table(sec(c, 'Вооружение'))
        seen = collections.OrderedDict()
        for r in t['rows']:
            k = tuple(r)
            seen[k] = seen.get(k, 0) + 1
        if any(v > 1 for v in seen.values()):
            rows = []
            for r, cnt in seen.items():
                r = list(r)
                if cnt > 1:
                    m = re.match(r'^(\d+) × (.*)$', r[0])
                    if m:
                        old = r[0]
                        r[0] = f'{int(m.group(1)) * cnt} × {m.group(2)} · второе оружие'
                        fix(u, 'Парсер', f'Две одинаковые строки «{old}» в «Вооружении» слил в одну: «{r[0]}».')
                rows.append(r)
            t['rows'] = rows

        # --- i355: Fagot -> Faktoriya
        if u['id'] == 'i355':
            for r in t['rows']:
                if 'Fagot' in r[0]:
                    r[0] = r[0].replace('Fagot', 'Faktoriya')
                    fix(u, 'Парсер', 'В «Вооружении» было «2 × Fagot», у этого расчёта «Фактория» — поправил название.')

        # --- i110: заметка
        if u['id'] == 'i110':
            old = 'Второй по силе расчёт после Weapons Squad.'
            new = 'Сильный двойной Корнет, пробивает КАЗ. Сильнее него только VDV Kornet-M и Weapons Squad.'
            map_text(c, lambda s: s.replace(old, new))
            fix(u, 'Текст', f'Было: «{old}» Стало: «{new}»')

        # --- «Стреляет до N м» по таблице оружия
        def shoot(s):
            m = re.search(r'Стреляет до (\d+) м', s)
            if m and maxrng and int(m.group(1)) != int(maxrng):
                fix(u, 'Текст', f'«Стреляет до {m.group(1)} м», а в таблице оружия самый дальний ствол бьёт на {int(maxrng)} м. Поставил {int(maxrng)} м.')
                return s.replace(m.group(0), f'Стреляет до {int(maxrng)} м')
            return s
        map_text(c, shoot)

        # --- «хватит примерно на 0 отрядов»
        def zero(s):
            if 'хватит примерно на 0 отрядов врага' in s:
                fix(u, 'Текст', '«хватит примерно на 0 отрядов врага» → «только самооборона».')
                return s.replace('хватит примерно на 0 отрядов врага', 'только самооборона')
            return s
        map_text(c, zero)

        # --- шаблон «Дерётся одинаково на всех дистанциях»
        if infrng and infrng <= 400:
            def even(s):
                if 'Дерётся одинаково на всех дистанциях' in s:
                    fix(u, 'Текст', 'Было «Дерётся одинаково на всех дистанциях», но по пехоте дальше 400 м не стреляет. Стало «Работает до 400 м, на этих дистанциях ровный».')
                    return s.replace('Дерётся одинаково на всех дистанциях', 'Работает до 400 м, на этих дистанциях ровный')
                return s
            map_text(c, even)

        # --- шаблон «в перестрелку не лезь» у полноценных отделений
        if men >= 6 and dps >= 1.0 and (aa or atgm):
            role = 'ПЗРК' if aa else 'ПТУР'
            what = 'авиацию' if aa else 'технику'
            def full(s):
                for bad in ('в перестрелку не лезь', 'От пехоты прячь', 'от пехоты прячь', 'в ближнем бою умирает сразу'):
                    if bad in s:
                        new = f'Полное отделение с {role}: держит и пехоту, и {what}'
                        fix(u, 'Текст', f'Было «{bad}», но это отделение из {int(men)} бойцов с уроном {str(dps).replace(".", ",")} в секунду. Стало «{new}».')
                        s = re.sub(r'(Его работа [^,.]+, )?' + re.escape(bad), new, s)
                return s
            map_text(c, full)

        # --- ракеты ПЗРК: 2 пусковые
        if aa:
            w = aa[0]
            launch = w['n']; per = w['msl'] or 0; total = launch * per
            rngA = w['rng']
            o = sec(c, 'Оценка')
            for b in o['b']:
                for i, it in enumerate(b.get('items', [])):
                    if it.startswith('**По авиации**'):
                        sc = aa_score(launch, total, rngA)
                        txt = f'{w["name"]}: {total} {plural(total, "ракета", "ракеты", "ракет")}'
                        if launch > 1:
                            txt += f' ({launch} пусковые, пускают парой)'
                        txt += f', бьёт до {int(rngA)} м'
                        b['items'][i] = f'**По авиации**: {WORD[sc]} ({sc} из 5) — {txt}'
                        if launch > 1:
                            fix(u, 'Парсер', f'В «Оценке» было «{per} ракеты» — это одна пусковая. Пусковых {launch}, всего {total} ракеты.')
                        fix(u, 'Оценка', f'«По авиации» раньше без шкалы. Поставил {sc} из 5 по числу ракет, дальности и пусковым. Это моя шкала по цифрам, боёв с авиацией в расчёте нет.')
            # строка «Ракет» в запасе
            st = table(sec(c, 'Доступность'))
            if st and not any(r[0] == 'Ракет' for r in st['rows']):
                pos = len(st['rows'])
                for j, r in enumerate(st['rows']):
                    if r[0].startswith('Пополнить'):
                        pos = j
                st['rows'].insert(pos, ['Ракет', str(total)])
                fix(u, 'Парсер', f'В «Доступности и запасе» пропала строка «Ракет». Вернул: {total} (по таблице оружия).')

        # --- дальность у снайперов
        if cat == 'Снайперы':
            o = sec(c, 'Оценка')
            sc = range_score(maxrng)
            for b in o['b']:
                if b['t'] == 'li' and not any(x.startswith('**Дальность**') for x in b['items']):
                    b['items'].insert(2, f'**Дальность**: {WORD[sc]} ({sc} из 5) — самый дальний ствол бьёт на {int(maxrng)} м')
                    fix(u, 'Оценка', f'Добавил оценку «Дальность» ({sc} из 5) для снайперов: шкала по дальности ствола, 500 м — 2, 1100 м и дальше — 5.')

        # --- против техники
        veh = sec(c, 'Если приехала')
        if veh:
            vt = table(veh)
            for r in vt['rows']:
                if r[0].startswith('Лёгкая: БТР'):
                    r[0] = 'Лёгкая: джипы, БТР, Stryker'
            if maxpen < 20:
                veh['nothing'] = f'Против брони нечем: самый сильный ствол пробивает {int(maxpen)}. Проценты по «лёгкой» — это джипы без брони, БТР стрелковкой не взять.'
                fix(u, 'Против техники', f'Нет гранатомёта и ПТУР (пробитие {int(maxpen)}), а таблица показывала шансы по технике. Таблицу свернул, написал «против брони нечем».')
            elif maxpen < 100:
                veh['weak'] = f'Гранатомёта против брони нет: самое сильное пробитие {int(maxpen)}. Проценты по БМП и танку — это слабые попадания по формуле урона, в игре на них не рассчитывай.'
                fix(u, 'Против техники', f'Пробитие только {int(maxpen)}: добавил пометку, что шансы по БМП и танку на деле около нуля.')

        # --- оценки: роль
        o = sec(c, 'Оценка')
        main, off = ROLE_I.get(cat, ([], []))
        main = list(main); off = list(off)
        if maxpen < 20 and 'По технике' not in off:
            off.append('По технике')
        R = []
        for b in o['b']:
            for it in b.get('items', []):
                r = parse_rating(it)
                r['role'] = 'main' if r['l'] in main else 'off' if r['l'] in off else ''
                R.append(r)
        R.sort(key=lambda r: 0 if r['role'] == 'main' else 2 if r['role'] == 'off' else 1)
        c['rate'] = R
        if any(r['role'] == 'off' for r in R):
            fix(u, 'Оценка', 'Оценки не по роли отряда ({}) показал серым с пометкой «не его работа», главное поднял наверх.'.format(', '.join(r['l'] for r in R if r['role'] == 'off')))

        # --- плашки
        bd = []
        if u['name'] in VANILLA:
            bd.append(dict(t='van', x='Спорный по ваниле', d=f'Мод и ваниль тянут в разные стороны: {VANILLA[u["name"]]}. Проверить в игре.'))
        st = table(sec(c, 'Доступность'))
        if st:
            for r in [st['head']] + st['rows']:
                if r[0].startswith('Пополнить'):
                    v = num(r[1])
                    if v and v >= 1000:
                        bd.append(dict(t='sup', x=f'Дорогое пополнение: {int(v)} снабжения', d='Пополнить отряд с нуля стоит больше 1000 снабжения.'))
        c['bd'] = bd

# ================= ТЕХНИКА =================
def veh_weapons(c):
    t = table(sec(c, 'Вооружение'))
    return [r[0] for r in t['rows'] if not r[0].startswith('Вместе')] if t else []

def is_unarmed(c):
    if any('Оружия нет' in s for s in c['sum']): return True
    t = table(sec(c, 'Вооружение'))
    return t is not None and all(r[0].startswith('Вместе') for r in t['rows'])

UNARMED = set()

def do_veh_pre(u):
    main = [c for c in u['comps'] if c.get('main')] or u['comps'][:1]
    ws = veh_weapons(main[0])
    big = any((lambda m: m and int(m.group(1)) >= 90)(re.search(r'(\d+) мм', w)) or 'Pv-1110' in w for w in ws)
    VEH_AT[u['id']] = any(ATGM_RE.search(w) for w in ws) or big
    for c in u['comps']:
        if is_unarmed(c):
            UNARMED.add((u['name'], c.get('now')))

def do_veh(u):
    for c in u['comps']:
        # --- обрезанный текст под вердиктом
        new = []
        for s in c['sum']:
            if not re.search(r'[.!?»)]$', s.strip()):
                full = [b['x'] for b in paras(c, 'Все цифры') if b['x'].startswith(s.strip()[:40]) and len(b['x']) > len(s)]
                if full:
                    fix(u, 'Текст', f'Текст под вердиктом обрывался («…{s[-25:]}»). Взял полный из «Всех цифр».')
                    s = full[0]
            new.append(s)
        c['sum'] = new
        # --- BMP-1: дымов нет
        if u['id'] == 'v365':
            smoke = stat(c, 'дым')
            def sm(s):
                if 'Дымов нет' in s and smoke and smoke != 'нет' and smoke != '0':
                    fix(u, 'Текст', f'В тексте «Дымов нет», а в цифрах «{smoke} дым». Стало «У базы дымов нет, у модернизаций 1 дым».')
                    return s.replace('Дымов нет', 'У базы дымов нет, у модернизаций 1 дым')
                return s
            map_text(c, sm)
        # --- безоружные из списков «Кого бьёт»
        kb = sec(c, 'Кого бьёт')
        if kb:
            for b in kb['b']:
                if b['t'] != 'p': continue
                m = re.match(r'^(\*\*.*?\*\*\s*)(.*)$', b['x'])
                if not m: continue
                parts = [p.strip() for p in m.group(2).split(' · ')]
                keep = []
                for p in parts:
                    mm = re.match(r'^(.*?) (\d+)$', p)
                    if mm and (mm.group(1), int(mm.group(2))) in UNARMED:
                        fix(u, 'Кого бьёт', f'Убрал из списка «{p}»: машина без оружия, победа над ней ничего не говорит.')
                        continue
                    keep.append(p)
                b['x'] = m.group(1) + (' · '.join(keep) if keep else 'никого')
        if is_unarmed(c):
            for s in c['secs']:
                if s['k'].startswith('Сколько держит'):
                    t = table(s)
                    for r in t['rows']:
                        if r[0].startswith('Бои за те же очки'):
                            r[1] = '— (без оружия)'
                            fix(u, 'Кого бьёт', f'«Бои за те же очки» у машины без оружия ({c["cn"] or "база"}) не считаю: она никого не бьёт.')
        # --- оценки
        R = []
        o = sec(c, 'Оценка')
        for b in o['b']:
            for it in b.get('items', []):
                r = parse_rating(it); r['role'] = ''
                R.append(r)
        if is_unarmed(c):
            for r in R:
                if r['l'] in ('По пехоте', 'По БМП', 'По танкам'):
                    r['role'] = 'off'
            R.sort(key=lambda r: 2 if r['role'] == 'off' else 1)
        c['rate'] = R
        bd = []
        st = table(sec(c, 'Доступность'))
        if st:
            for r in [st['head']] + st['rows']:
                if r[0].startswith('Пополнить'):
                    v = num(r[1])
                    if v and v >= 1000:
                        bd.append(dict(t='sup', x=f'Дорогое пополнение: {int(v)} снабжения', d='Зарядить машину с нуля стоит больше 1000 снабжения.'))
        if c.get('verdict', '').startswith('Не считал') and u['id'] == 'v195':
            bd.append(dict(t='chk', x='Проверить в базе', d='Вердикт «тут ракеты по воздуху», а в оружии один Корд. Похоже, в комплектации радар или дрон — нужна папка мода.'))
        c['bd'] = bd

# ================= АРТА =================
def do_art(u):
    for c in u['comps']:
        # --- «Дорогой снаряд»
        v = c.get('verdict', '')
        if v.startswith('Норма') and c.get('need') and c.get('bk') and c['need'] < c['bk']:
            c['verdict'] = 'Дорогой снаряд'
            c['vwhy'] = f'зарядка {c["bk"]:,} → {c["need"]:,} снабжения'.replace(',', ' ')
            fix(u, 'Вердикт', f'Было «Норма (зарядка в порядке)», но в «Что поставить» цена снаряда снижается ({c["bk"]} → {c["need"]}). Стало «Дорогой снаряд».')
        # --- склонение «рейсов»
        def reis(s):
            def rp(m):
                n = int(m.group(1))
                return f'{n} {plural(n, "рейс", "рейса", "рейсов")}'
            s2 = re.sub(r'(\d+) рейсов', rp, s)
            if s2 != s:
                fix(u, 'Текст', 'Поправил склонение «рейсов» (1 рейс, 2 рейса).')
            return s2
        map_text(c, reis)
        # --- второй снаряд не посчитан
        t = table(sec(c, 'Боекомплект'))
        if t and len(t['rows']) > 1:
            first = t['rows'][0]
            other = [r for r in t['rows'][1:] if r[4] not in ('—', '', '0') and not re.search(r'\bAA\b', r[0])]
            if other:
                names = ', '.join(f'{r[0]} ({r[2]} снабжения)' for r in other)
                c['art2'] = f'В «Что сносит» посчитан только первый снаряд: {first[0]}. Не посчитаны: {names}. Поэтому «очков врага из 440» занижено.'
                fix(u, 'Арта', f'Второй боевой снаряд не входит в «Что сносит» ({c["cn"] or "основная"}): {names}. Пометил, пересчитать без базы не могу.')
        # --- оценки
        R = []
        o = sec(c, 'Оценка')
        for b in o['b']:
            for it in b.get('items', []):
                r = parse_rating(it); r['role'] = ''
                R.append(r)
        c['rate'] = R
        bd = []
        c['bd'] = bd
        w = sec(c, 'Что сносит')
        pts = None
        if w:
            m = re.search(r'(\d+) очков врага из 440', w['b'][0]['x'])
            pts = int(m.group(1)) if m else None
        m = re.search(r'(\d+) дальность, м', ' '.join(b['x'] for b in paras(c, 'Все цифры')))
        c['x'] = dict(pts=pts, rng=int(m.group(1)) if m else None)

# миномёты — своя шкала (квинтили внутри группы)
def mortar_scale():
    rows = [(u, c) for u in UNITS if u['k'] == 'a' and u['g'] == 'Миномёты и заряды' for c in u['comps']]
    def q(vals):
        vals = sorted(v for v in vals if v is not None)
        return [vals[int(len(vals) * k / 5)] for k in (1, 2, 3, 4)]
    qp = q([c['x']['pts'] for u, c in rows])
    qr = q([c['x']['rng'] for u, c in rows])
    def sc(v, qs):
        if v is None: return None
        return 1 + sum(v >= x for x in qs)
    for u, c in rows:
        for r in c['rate']:
            if r['l'] == 'Сила залпа' and c['x']['pts'] is not None:
                s = sc(c['x']['pts'], qp)
                if s != r['s']:
                    r['old'] = r['s']; r['s'] = s
                    r['x'] += ' · среди миномётов'
            if r['l'] == 'Дальность' and c['x']['rng'] is not None:
                s = sc(c['x']['rng'], qr)
                if s != r['s']:
                    r['old'] = r['s']; r['s'] = s
                    r['x'] += ' · среди миномётов'
        if any('old' in r for r in c['rate']):
            fix(u, 'Оценка', 'У миномётов «Сила залпа» и «Дальность» считались по шкале гаубиц, все были 1 из 5. Поставил шкалу внутри миномётов.')
    return qp, qr

# ---------- шаг «база мода» (dbstage.py, данные dbfacts.json) ----------
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dbstage.py'), encoding='utf-8').read())
# ---------- шаг «новый расчёт» (simstage.py, данные simveh.json) ----------
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'simstage.py'), encoding='utf-8').read())

# ---------- общий ход ----------
db_pre()
sim_pre()
for u in UNITS:
    if u['k'] == 'v':
        do_veh_pre(u)
for u in UNITS:
    main = [c for c in u['comps'] if c.get('main')] or u['comps'][:1]
    u['cat'] = new_cat(u, main[0])
    if u['cat'] != u['g']:
        fix(u, 'Категория', f'Перенёс из «{u["g"]}» в «{u["cat"]}». Цены считались ещё в старой группе.')
for u in UNITS:
    {'i': do_inf, 'v': do_veh, 'a': do_art}[u['k']](u)
db_post()
QP, QR = mortar_scale()

# ---------- «С кем сравнивал»: строки соседей из их карточек ----------
def own_row(uid, head, price=None):
    v = UID.get(uid)
    if not v: return None
    pm = re.match(r'\s*(\d+)', price or '')
    cs = [c for c in v['comps'] if pm and c.get('now') == int(pm.group(1))] + v['comps']
    for c in cs:
        t = table(sec(c, 'С кем сравнивал'))
        if not t: continue
        for r in t['rows']:
            if '← этот юнит' in r[0] and t['head'][1:] == head[1:]:
                return r
    return None

for u in UNITS:
    for c in u['comps']:
        s = sec(c, 'С кем сравнивал')
        if not s: continue
        t = table(s)
        if not t: continue
        extra = [b for b in s['b'] if b['t'] == 'p' and b['x'].startswith('Ещё в этой таблице')]
        if not extra: continue
        names = re.findall(r'([^,:]+?) \(([^)]*)\)', extra[0]['x'].split(':', 1)[1])
        added = 0
        for nm, price in names:
            nm = nm.strip().rstrip('.')
            uid = lookup(nm)
            if not uid: continue
            r = own_row(uid, t['head'], price)
            if r:
                r = list(r); r[0] = r[0].replace(' ← этот юнит', '')
                t['rows'].append(r + [uid]); added += 1
        if added:
            s['b'] = [b for b in s['b'] if b is not extra[0]]
        if t['head'][2] == 'Тянет в бою на':
            t['head'][2] = 'Честная цена по боям с пехотой'

# ---------- ссылки на юниты в чипах ----------
def chips(x):
    out = []
    for p in re.split(r' · ', x):
        p = p.strip()
        m = re.match(r'^(.*?) (\d+)$', p)
        if m:
            out.append([m.group(1), int(m.group(2)), lookup(m.group(1))])
        else:
            out.append([p, None, None])
    return out
for u in UNITS:
    for c in u['comps']:
        s = sec(c, 'Кого бьёт')
        if not s: continue
        G = []
        for b in s['b']:
            if b['t'] == 'p':
                m = re.match(r'^\*\*(.*?):?\*\*:?\s*(.*)$', b['x'])
                if m:
                    G.append(dict(l=m.group(1).rstrip(':'), c=chips(m.group(2))))
                else:
                    G.append(dict(l='', x=b['x']))
        s['g'] = G

sim_post()

# ---------- цена: компоненты ----------
for u in UNITS:
    for c in u['comps']:
        s = sec(c, 'Из чего сложилась цена')
        if not s: continue
        P = []
        for b in s['b']:
            if b['t'] == 'p':
                for part in b['x'].split(' · '):
                    m = re.match(r'^(.*?)\s+([−\-]?\d+(?:,\d+)?)$', part.strip())
                    if m:
                        P.append([m.group(1), num(m.group(2))])
        s['parts'] = P

# ---------- бои по дистанциям ----------
for u in UNITS:
    for c in u['comps']:
        s = sec(c, 'Бои за те же очки')
        if not s: continue
        for b in s['b']:
            if b['t'] == 'p' and b['x'].startswith('Выигрывает боёв'):
                pts = []
                for part in b['x'].split(':', 1)[1].split(' · '):
                    m = re.match(r'^\s*(.+?) — (.+)$', part)
                    if m:
                        pts.append([m.group(1), num(m.group(2))])
                s['dist'] = pts

# ---------- сводка по балансу ----------
def mainc(u):
    return ([c for c in u['comps'] if c.get('main')] or u['comps'][:1])[0]
BAL = collections.Counter()
for u in UNITS:
    c = mainc(u)
    BAL[(u['k'], u['side'], c['verdict'].split(' (')[0])] += 1

# ---------- страница «ПЗРК и ПТУР: цена за ракету» ----------
MSL = []
for u in UNITS:
    if u['k'] != 'i': continue
    for c in u['comps']:
        s = sec(c, 'Из чего сложилась цена')
        parts = dict((p[0], p[1]) for p in s.get('parts', [])) if s else {}
        for w in inf_weapons(c):
            if w['aa'] or ((w['pen'] or 0) >= 400 and (w['rng'] or 0) >= 1000):
                key = 'ПЗРК' if w['aa'] else 'Управляемые ракеты'
                pts = parts.get(key)
                st = table(sec(c, 'Доступность'))
                tot = None
                if st:
                    for r in st['rows']:
                        if r[0] in ('Ракет', 'Выстрелов по технике'):
                            tot = num(r[1])
                if tot is None and w['msl']:
                    tot = w['n'] * w['msl']
                MSL.append(dict(id=u['id'], name=u['name'], side=u['side'], aa=w['aa'], w=w['name'],
                                n=w['n'], tot=tot, rng=w['rng'], pen=w['pen'], pts=pts,
                                per=round(pts / tot, 1) if pts and tot else None))
        break

db_msl(MSL)

# ---------- журнал правок ----------
FIXK = collections.Counter(k for v in FIX.values() for k, _ in v)

# ---------- варианты: ссылки ----------
for u in UNITS:
    base = re.sub(r'\s*\(.*\)$', '', u['name'])
    for c in u['comps']:
        c['secs'] = [x for x in c['secs'] if not x['k'].startswith('Сравнить с любым')]
        for v in c.get('vars', []):
            if u['k'] == 'i':
                v['id'] = u['id'] if v.get('on') else (lookup(base + ' · ' + v['n']) or lookup(base + ' ' + v['n']))
            else:
                ci = [i for i, cc in enumerate(u['comps']) if cc['cn'] == v['n']]
                v['ci'] = ci[0] if ci else None

# ---------- сохранить ----------
def slim(u):
    out = dict(id=u['id'], k=u['k'], g=u['g'], cat=u['cat'], name=u['name'], side=u['side'], comps=[])
    for c in u['comps']:
        cc = {k: v for k, v in c.items() if k not in ('lines',)}
        out['comps'].append(cc)
    out['fix'] = FIX.get(u['id'], [])
    return out

os.makedirs(OUT, exist_ok=True)
payload = dict(
    units=[slim(u) for u in UNITS],
    pages=D['pages'], notes=D['notes'], artGroups=D['artGroups'],
    bal=[[k[0], k[1], k[2], v] for k, v in BAL.items()],
    msl=MSL, fixk=FIXK,
    mortar=dict(pts=QP, rng=QR),
)
js = 'window.BA=' + json.dumps(payload, ensure_ascii=False, separators=(',', ':')) + ';\n'
open(os.path.join(OUT, 'data.js'), 'w').write(js)
print('units', len(UNITS), 'fix units', len(FIX), 'fixes', sum(len(v) for v in FIX.values()))
print(FIXK.most_common())
print('cats', collections.Counter((u['k'], u['cat']) for u in UNITS))
print('size KB', len(js.encode()) // 1024)
print('база мода:', dict(DB_DONE) if DBF else 'нет dbfacts.json')
print('новый расчёт:', dict(SIM_DONE) if SIMV else 'нет simveh.json')
