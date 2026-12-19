#!/usr/bin/env python3
"""Выгрузка для Gemini: старый full.txt (части 1–8) + новые карточки (9–11) из site/data.js.

Запуск: python3 gemini_export.py <full.txt> <site/data.js> <static.json> <папка выхода>
"""
import json, re, sys, os, collections

FULL, DATA, STAT, OUT = sys.argv[1:5]
full = open(FULL, encoding='utf-8').read()
B = json.loads(open(DATA, encoding='utf-8').read()[len('window.BA='):].rstrip().rstrip(';'))
ST = json.load(open(STAT, encoding='utf-8'))
DATE = '19 декабря 2026'
SITE = 'https://1f8t8graf4-ai.github.io/dota-/ba/'
WORD = {1: 'плохо', 2: 'слабо', 3: 'средне', 4: 'хорошо', 5: 'отлично'}
VWHY = {'Имба': 'сильно сильнее своей цены', 'Выгодный': 'сильнее своей цены', 'Норма': 'цена честная',
        'Дороговат': 'слабее своей цены', 'Переплата': 'сильно слабее своей цены'}

def plural(n, a, b, c):
    n = abs(int(n))
    if n % 10 == 1 and n % 100 != 11: return a
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14: return b
    return c

def nf(x):
    if x is None: return '—'
    if isinstance(x, float) and x.is_integer(): x = int(x)
    if isinstance(x, int) and abs(x) >= 10000: return f'{x:,}'.replace(',', ' ')
    return str(x).replace('.', ',')

# ---------- части 1–8 ----------
i9 = full.index('## Часть 9.')
head = full[:i9]
head = head.replace('Собрано 18 декабря 2026. Цифры юнитов из базы мода Actual Arrow от 16 декабря.',
                    f'Собрано {DATE}. Цифры юнитов из базы мода Actual Arrow от 16 декабря.')
head = re.sub(r'Сам сайт приватный, открыть его может только хозяин, поэтому здесь его полная текстовая копия\.',
              f'Сайт теперь открытый: {SITE} — здесь его полная текстовая копия.', head)
NEW = f'''**Что нового в этой версии ({DATE}).** Старый сайт потерян, Claude собрал новый с нуля: {SITE}. В нём:
- правки по твоему прошлому разбору (ТЗ Gemini): категории, оценки «не его работа», ПЗРК, миномёты, тексты — всё записано в журнале правок у каждого юнита и в части 8а;
- проверка по самой базе мода (папка UserData\\MLDatabaseMod\\actual; версия та же, все цены комплектаций совпали). Старый парсер брал оружие со всех башен машины, поэтому у 51 комплектации было лишнее оружие: пулемёты у танков (T-80U «5 × Корд» — по базе 1), 30-мм пушка у Spartan (её нет, она только у Scimitar), КПВТ у базовой «Щуки» (у базы оружия нет). Это исправлено, урон и время убийства пересчитаны;
- новая оценка «Живучесть от стрелковки» у лёгкой техники: сколько попаданий автомата, ПКТ, 12,7, КПВТ и 30 мм держит в лоб и борт. Старая строка теперь «Живучесть от танков и ПТУР» (по ней всё лёгкое умирает с одного снаряда — это ничего не говорит);
- новая оценка «По лёгкой технике» у машин, которые не берут БМП: сколько попаданий нужно по Хамви, БТР-80 и Страйкеру. «По БМП» и «По танкам» у них помечены «не его работа»;
- ствольные ПТУР, лазер и радар, все снаряды арты из базы.
- **новый расчёт боёв по базе мода** (папка ba/tools/sim в репозитории): движок проверен на 12 замерах урона в подсказке игры (±5%), 9 боях пехоты в редакторе (победитель совпал везде) и стрельбе автопушек по пехоте. Им пересчитана **вся техника**: «Надо» и вердикт, «Кого бьёт», «За сколько убивает», оценки огня, урон в секунду, бои за те же очки и новый раздел «Как посчитана цена». Вердикт техники теперь значит: дешевле или дороже похожих машин своего класса (бои + глаза, скорость, дым и места так, как их в среднем оценивает сам мод). Со старым расчётом вердикт совпал у 69% комплектаций, у 99% — в пределах одной ступени. Где поменялся — пометка «[Было: …]». Старые тексты под вердиктом с числами старого расчёта перенесены в «Все цифры» с подписью «Старый разбор».
Цены и вердикты **пехоты и арты** — пока из старого расчёта.

'''
head = head.replace('**Твоя роль.**', NEW + '**Твоя роль.**', 1)
head = head.replace('- БК — боекомплект.', '- «(новый расчёт)» у оценки — она поменялась в новом расчёте боёв. «(по базе мода)» у оценки или строки — пересчитано по базе мода. ≈ — оценка по соотношению урона, ≥ — нижняя граница (быстрее не будет).\n- БК — боекомплект.', 1)
head = head.replace('9. Карточки пехоты:', '8а. Что поменял: по твоему разбору и по базе мода.\n9. Карточки пехоты:', 1)
head = head.replace('## Часть 2. Как устроен сайт и дизайн\n',
                    '## Часть 2. Как устроен сайт и дизайн\n\n_Ниже — описание старого сайта. Новый ({SITE}) сделан по нему: те же вкладки «Баланс», «Юниты», «Разборы», тёмная тема и цвета, карточка в том же порядке. Нет калькулятора «Сравнить с любым отрядом врага» и тумблера «Ваниль».__\n'.replace('{SITE}', SITE).replace('__', '_'), 1)

# ---------- часть 8а ----------
U = {u['id']: u for u in B['units']}
p8 = ['## Часть 8а. Что поменял: по твоему разбору, по базе мода и новым расчётом', '',
      f'На сайте это страница «Разборы → Проверил по базе мода · что ещё пересчитать» и «Разборы → Что поменял по отзывам». У каждого юнита свои правки — в его карточке, блок «Что поправил».', '',
      '### Проверено и исправлено по базе мода', '']
p8 += ['- ' + x for x in ST['done']] + ['', '### Ещё не пересчитано', '']
p8 += ['- ' + x for x in ST['recalc']] + ['', '### Журнал правок по видам', '']
by = collections.defaultdict(list)
for u in B['units']:
    for k, x in u.get('fix', []):
        by[k].append((u, x))
for k in sorted(by, key=lambda k: -len(by[k])):
    p8.append(f'**{k}** — {len(by[k])}: ' + ', '.join(sorted({f"{u['name']} ({u['id']})" for u, _ in by[k]})) + '.')
    p8.append('')
p8.append('Сами тексты правок — в карточках (блок «Что поправил»).')
p8.append('')

# ---------- карточки ----------
def table_md(t, blank=False):
    rows = ([t['head']] + t['rows']) if blank else t['rows']
    n = max(len(r) for r in [t['head']] + t['rows'])
    out = []
    if blank:
        out.append('|' + '   |' * n); out.append('|' + '---|' * n)
    else:
        out.append('| ' + ' | '.join(t['head']) + ' |'); out.append('|' + '---|' * n)
    for r in rows:
        r = [str(x) for x in r[:n]] + [''] * (n - len(r[:n]))
        out.append('| ' + ' | '.join(r) + ' |')
    return '\n'.join(out)

def blocks_md(bl):
    out = []
    for b in bl:
        t = b['t']
        if t == 'p': out.append(b['x'])
        elif t == 'note': out.append('_' + b['x'] + '_')
        elif t == 'li': out.append('\n\n'.join('- ' + x for x in b['items']))
        elif t == 'ol': out.append('\n'.join(f'{i + 1}. {x}' for i, x in enumerate(b['items'])))
        elif t == 'table': out.append(table_md(b, blank=len(b['head']) == 2))
        elif t == 'h': out.append('#' * min(6, b['lv'] + 2) + ' ' + b['x'])
    return '\n\n'.join(out)

def rates_md(c):
    out = []
    for r in c.get('rate', []):
        tags = []
        if r.get('role') == 'off': tags.append('не его работа')
        if r.get('old') is not None: tags.append(f'было {r["old"]} из 5')
        if r.get('tg'): tags.append(r['tg'])
        tg = f' _({", ".join(tags)})_' if tags else ''
        if r.get('s'):
            out.append(f'- **{r["l"]}**{tg}: {WORD[r["s"]]} ({r["s"]} из 5) — {r["x"]}')
        else:
            out.append(f'- **{r["l"]}**{tg}: {r["x"]}')
    return '\n\n'.join(out)

def sec_md(c, s, lv):
    h = '#' * lv + ' ' + s['k']
    if s['k'] == 'Оценка': return h + '\n\n' + rates_md(c)
    return h + '\n\n' + blocks_md(s['b'])

def card_head(u, c, k):
    vs = c.get('vars') or []
    L = [f'**Сторона:** {c.get("side", u["side"])} · **Тип:** {u["cat"]}' + (f' (раньше: {u["g"]})' if u['cat'] != u['g'] else '') +
         (f' · в колоде {c["deck"]}' if c.get('deck') else '') + (' · транспорт' if c.get('transport') else '')]
    if len(vs) > 1:
        L.append('**Варианты:** ' + ' | '.join(f'{v["n"]} {v["p"]}' + (' **(показан)**' if (v.get('on') if k == 'i' else v.get('n') == c['cn']) else '') for v in vs))
    v = c.get('verdict', '')
    vw = c.get('vwhy') or VWHY.get(v.split(' (')[0], '')
    if k == 'a':
        L.append(f'**Полный боекомплект:** {nf(c.get("bk"))} (снабжения)' + (f' · **Надо:** {nf(c["need"])} (снабжения)' if c.get('need') else '') +
                 f' · **Вердикт:** {v}' + (f' ({vw})' if vw and '(' not in v else ''))
    else:
        now = c.get('now')
        ns = f'**Сейчас:** {nf(now)} (очков)'
        if c.get('need') is not None and c['need'] != now:
            d = c['need'] - now if now is not None else 0
            ns += f' · **Надо:** {c["need"]} ({"+" if d > 0 else ""}{d})'
        L.append(ns + f' · **Вердикт:** {v}' + (f' ({vw})' if vw and '(' not in v else ''))
    if c.get('sum'): L.append(' '.join(c['sum']))
    for b in c.get('bd', []):
        L.append(f'**[{b["x"]}]** {b["d"]}')
    return '\n\n'.join(L)

def price_head(u):
    c = next((c for c in u['comps'] if c.get('main')), u['comps'][0])
    if u['k'] == 'a':
        p = next((v['p'] for v in c.get('vars', []) if v['n'] == c['cn']), None) or c.get('now')
        return f'{p} очков' if p else 'арта'
    now, need = c.get('now'), c.get('need')
    return f'{now} → {need} очков' if need is not None and need != now else f'{now} очков'

def unit_md(u):
    k = u['k']
    main = next((i for i, c in enumerate(u['comps']) if c.get('main')), 0)
    out = [f'#### {u["name"]} · {u["side"]} · {price_head(u)} · id {u["id"]}']
    if k == 'i':
        c = u['comps'][0]
        out.append(card_head(u, c, k))
        for s in c['secs']:
            if s['k'].startswith('Вся группа'): continue
            out.append(sec_md(c, s, 5))
    else:
        mc = u['comps'][main]
        rendered = {}
        order = [main] + [i for i in range(len(u['comps'])) if i != main]
        for i in order:
            c = u['comps'][i]
            if i == main:
                out.append(f'##### Комплектация «{c["cn"] or "Основная"}» (основная, на сайте открывается первой)' if len(u['comps']) > 1 or c['cn'] else '##### Основная комплектация')
                out.append(card_head(u, c, k))
                for s in c['secs']:
                    t = sec_md(c, s, 6)
                    rendered[s['k']] = t
                    if s['k'].startswith('Вся группа'):
                        out.append(f'###### {s["k"]}\n\n_Таблица одна на группу, в начале части 11._')
                    else:
                        out.append(t)
            else:
                out.append(f'##### Комплектация «{c["cn"]}»: отличия от «{mc["cn"] or "Основная"}»')
                out.append(card_head(u, c, k))
                same = []
                for s in c['secs']:
                    t = sec_md(c, s, 6)
                    if rendered.get(s['k']) == t or s['k'].startswith('Вся группа'):
                        same.append(s['k']); continue
                    out.append(t)
                if same: out.append(f'_Без изменений: {", ".join(same)}._')
    fx = u.get('fix', [])
    if fx:
        out.append('##### Что поправил\n\n' + '\n'.join(f'- **{a}.** {b}' for a, b in fx))
    return '\n\n'.join(out)

def part(k, title):
    us = [u for u in B['units'] if u['k'] == k]
    cats = []
    for u in us:
        if u['cat'] not in cats: cats.append(u['cat'])
    out = [title, '']
    if k == 'a':
        out += ['### Таблицы «Вся группа»', '', 'На сайте такая таблица стоит в каждой карточке арты, строка самого юнита там выделена.', '']
        for g, t in B['artGroups'].items():
            out += [f'#### Вся группа: {g}', '', table_md(t), '']
    for cat in cats:
        cu = [u for u in us if u['cat'] == cat]
        out += [f'### {cat} ({len(cu)})', '']
        for u in cu:
            out += [unit_md(u), '']
    return '\n'.join(out)

nv = sum(len(u['comps']) for u in B['units'] if u['k'] == 'v')
na = sum(len(u['comps']) for u in B['units'] if u['k'] == 'a')
ni = sum(1 for u in B['units'] if u['k'] == 'i')
nmv = sum(1 for u in B['units'] if u['k'] == 'v'); nma = sum(1 for u in B['units'] if u['k'] == 'a')
body = (head + '\n'.join(p8) + '\n' +
        part('i', f'## Часть 9. Карточки пехоты ({ni})') + '\n' +
        part('v', f'## Часть 10. Карточки техники ({nmv} машин, {nv} комплектаций)') + '\n' +
        part('a', f'## Часть 11. Карточки арты ({nma} установок, {na} вариантов)') + '\n')
body = re.sub(r'\n{3,}', '\n\n', body)
os.makedirs(OUT, exist_ok=True)
fn = os.path.join(OUT, f'BA для Gemini — всё в одном файле ({DATE}).md')
open(fn, 'w', encoding='utf-8').write(body)
print('full', len(body.encode()) // 1024, 'KB')

# ---------- куски ----------
LIM = 245 * 1024
pieces = re.split(r'(?m)^(?=## Часть |#### |### )', body)
chunks, cur = [], ''
for p in pieces:
    if cur and len((cur + p).encode()) > LIM:
        chunks.append(cur); cur = ''
    cur += p
if cur: chunks.append(cur)
N = len(chunks)
os.makedirs(os.path.join(OUT, 'куски'), exist_ok=True)
for i, ch in enumerate(chunks, 1):
    pre = (f'# BA для Gemini {i} из {N}\n\n'
           f'Это кусок {i} из {N} одного файла «Справочник мода Broken Arrow (Actual Arrow)» ({DATE}). '
           + ('Прочитай бриф (часть 1) первым. ' if i == 1 else 'Бриф и правила — в куске 1. ')
           + (f'Дальше — кусок {i + 1}.' if i < N else 'Это последний кусок.') + '\n\n---\n\n')
    open(os.path.join(OUT, 'куски', f'BA для Gemini {i:02d} из {N}.md'), 'w', encoding='utf-8').write(pre + ch)
    print(i, len((pre + ch).encode()) // 1024, 'KB', (ch.strip().splitlines() or [''])[0][:70])
