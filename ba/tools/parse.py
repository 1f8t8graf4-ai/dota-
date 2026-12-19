#!/usr/bin/env python3
"""Текстовая копия справочника BA (full.txt) → data.json.
Карточки: пехота (часть 9), техника (10), арта (11). Плюс страницы «Баланс» (6), обзоры (7), «Разборы» (8), формулы (3), тесты (4), пояснения П1–П8 (5)."""
import re, json, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else 'full.txt'
L = open(SRC, encoding='utf-8').read().split('\n')


def part_range(title_start):
    a = next(i for i, l in enumerate(L) if l.startswith('## ' + title_start))
    b = next((i for i in range(a + 1, len(L)) if L[i].startswith('## ')), len(L))
    return a, b


def blocks(lines):
    """Строки → блоки: p (абзац), li (пункты), table, note (курсив), h (подзаголовок)."""
    out, i = [], 0
    while i < len(lines):
        l = lines[i]
        s = l.strip()
        if not s:
            i += 1; continue
        m = re.match(r'^(#{2,7}) (.*)$', s)
        if m:
            out.append({'t': 'h', 'lv': len(m.group(1)), 'x': m.group(2)}); i += 1; continue
        if s.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                r = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'-{3,}|', c) for c in r):
                    rows.append(r)
                i += 1
            out.append({'t': 'table', 'head': rows[0], 'rows': rows[1:]}); continue
        if s.startswith('- '):
            items = []
            while i < len(lines) and (lines[i].strip().startswith('- ') or not lines[i].strip()):
                if lines[i].strip():
                    items.append(lines[i].strip()[2:])
                i += 1
            out.append({'t': 'li', 'items': items}); continue
        if re.match(r'^\d+\. ', s):
            items = []
            while i < len(lines) and re.match(r'^\d+\. ', lines[i].strip()):
                items.append(re.sub(r'^\d+\. ', '', lines[i].strip())); i += 1
            out.append({'t': 'ol', 'items': items}); continue
        if s.startswith('_') and s.endswith('_'):
            out.append({'t': 'note', 'x': s.strip('_')}); i += 1; continue
        out.append({'t': 'p', 'x': s}); i += 1
    return out


def num(s):
    s = s.replace('\u202f', '').replace(' ', '').replace(',', '.')
    try:
        return float(s) if '.' in s else int(s)
    except ValueError:
        return None


def parse_head(lines):
    """Шапка комплектации: сторона, тип, колода, варианты, цены, вердикт, текст под вердиктом."""
    h = {'sum': []}
    for l in lines:
        s = l.strip()
        if not s:
            continue
        if s.startswith('**Сторона:**'):
            m = re.match(r'\*\*Сторона:\*\* (\S+) · \*\*Тип:\*\* (.+?) · (?:в колоде (\d+)|(транспорт))$', s)
            h['side'], h['type'] = m.group(1), m.group(2)
            if m.group(3): h['deck'] = int(m.group(3))
            else: h['transport'] = 1
        elif s.startswith('**Варианты:**'):
            vs = []
            for part in s[len('**Варианты:** '):].split(' | '):
                shown = '**(показан)**' in part
                part = part.replace('**(показан)**', '').strip()
                m = re.match(r'^(.*) (\d+)$', part)
                vs.append({'n': m.group(1), 'p': int(m.group(2)), 'on': shown})
            h['vars'] = vs
        elif s.startswith('**Сейчас:**') or s.startswith('**Полный боекомплект:**'):
            for k, v in re.findall(r'\*\*(Сейчас|Надо|Вердикт|Полный боекомплект):\*\* ([^·]+?)(?= · \*\*|$)', s):
                v = v.strip()
                if k == 'Вердикт':
                    m = re.match(r'^(.*?) \((.*)\)$', v)
                    h['verdict'], h['vwhy'] = (m.group(1), m.group(2)) if m else (v, '')
                elif k == 'Сейчас':
                    h['now'] = int(re.match(r'\d+', v).group())
                elif k == 'Надо':
                    m = re.match(r'([\d\s]+)', v)
                    h['need'] = num(m.group(1))
                elif k == 'Полный боекомплект':
                    h['bk'] = num(re.match(r'([\d\s]+)', v).group(1))
        else:
            h['sum'].append(s)
    return h


def split_sections(lines, lvl):
    """По заголовкам уровня lvl: шапка до первого заголовка и словарь секций."""
    pre, secs, cur = [], [], None
    rx = re.compile(r'^' + '#' * lvl + r' (.*)$')
    for l in lines:
        m = rx.match(l)
        if m:
            cur = {'k': m.group(1).strip(), 'b': []}
            secs.append(cur); continue
        (cur['b'] if cur else pre).append(l)
    for s in secs:
        s['b'] = blocks(s['b'])
    return pre, secs


def card_chunks(a, b, level='####'):
    """Карточки внутри части: (группа ###, заголовок ####, строки)."""
    group, out, cur = None, [], None
    for i in range(a, b):
        l = L[i]
        if l.startswith('### '):
            group = re.sub(r' \(\d+\)$', '', l[4:].strip())
            cur = None; continue
        if l.startswith(level + ' ') and ' · id ' in l:
            cur = {'g': group, 'h': l[len(level) + 1:].strip(), 'lines': []}
            out.append(cur); continue
        if cur is not None:
            cur['lines'].append(l)
    return out


def parse_title(t):
    # «PZRK Verba · РФ · 45 очков · id i134», «M551A1 Sheridan · США · 55 → 65 очков · id v182»
    m = re.match(r'^(.*) · (РФ|США) · (.*?) очков · id ([iva]\d+)$', t)
    if not m:
        raise SystemExit('не разобрал заголовок: ' + t)
    name, side, price, uid = m.groups()
    return name, side, price, uid


units = []

# ---------- пехота ----------
a, b = part_range('Часть 9')
for c in card_chunks(a, b):
    name, side, price, uid = parse_title(c['h'])
    pre, secs = split_sections(c['lines'], 5)
    hd = parse_head(pre)
    units.append({'id': uid, 'k': 'i', 'g': c['g'], 'name': name, 'side': side, 'comps': [dict(hd, secs=secs, cn='')]})

# ---------- техника и арта ----------
for part, kind in (('Часть 10', 'v'), ('Часть 11', 'a')):
    a, b = part_range(part)
    for c in card_chunks(a, b):
        name, side, price, uid = parse_title(c['h'])
        comps, cur = [], None
        for l in c['lines']:
            m = re.match(r'^##### Комплектация «(.*?)»(.*)$', l)
            if m:
                cur = {'cn': m.group(1), 'main': 'основная' in m.group(2), 'lines': []}
                comps.append(cur); continue
            if cur is not None:
                cur['lines'].append(l)
        if not comps:
            comps = [{'cn': '', 'main': True, 'lines': c['lines']}]
        out = []
        for cp in comps:
            same = []
            ls = []
            for l in cp['lines']:
                m = re.match(r'^_Без изменений: (.*)\._$', l.strip())
                if m:
                    same = [x.strip() for x in m.group(1).split(', ')]
                else:
                    ls.append(l)
            pre, secs = split_sections(ls, 6)
            hd = parse_head(pre)
            out.append(dict(hd, secs=secs, cn=cp['cn'], main=cp['main'], same=same))
        units.append({'id': uid, 'k': kind, 'g': c['g'], 'name': name, 'side': side, 'comps': out})

# наследование одинаковых разделов у неосновных комплектаций
for u in units:
    if u['k'] == 'i':
        continue
    main = u['comps'][0]
    order = [s['k'] for s in main['secs']]
    for cp in u['comps'][1:]:
        have = {s['k'] for s in cp['secs']}
        for k in cp.get('same', []):
            src = next((s for s in main['secs'] if s['k'] == k), None)
            if src and k not in have:
                cp['secs'].append({'k': k, 'b': src['b'], 'inh': 1})
        cp['secs'].sort(key=lambda s: order.index(s['k']) if s['k'] in order else 99)

# ---------- общие страницы ----------
def part_blocks(title):
    a, b = part_range(title)
    return blocks(L[a + 1:b])

pages = {
    'formulas': part_blocks('Часть 3'),
    'tests': part_blocks('Часть 4'),
    'notes': part_blocks('Часть 5'),
    'balance': part_blocks('Часть 6'),
    'overview': part_blocks('Часть 7'),
    'razbory': part_blocks('Часть 8'),
}
# таблицы «Вся группа» арты
a, b = part_range('Часть 11')
gi = next(i for i in range(a, b) if L[i].startswith('### Таблицы'))
ge = next(i for i in range(gi + 1, b) if L[i].startswith('### '))
groups = {}
for bl in blocks(L[gi + 1:ge]):
    if bl['t'] == 'h':
        cur = bl['x'].replace('Вся группа: ', '')
    elif bl['t'] == 'table':
        groups[cur] = bl

# пояснения П1–П8
notes = {}
for bl in pages['notes']:
    if bl['t'] == 'p':
        m = re.match(r'^\*\*(П\d)\*\* \(в \d+ карточках\): (.*)$', bl['x'])
        if m:
            notes[m.group(1)] = m.group(2)

head = [l for l in L[:6] if l.strip()]
data = {'src': head[1] if len(head) > 1 else '', 'units': units, 'pages': pages, 'artGroups': groups, 'notes': notes}
json.dump(data, open(sys.argv[2] if len(sys.argv) > 2 else 'data.json', 'w', encoding='utf-8'), ensure_ascii=False)

from collections import Counter
print('юнитов', len(units), Counter(u['k'] for u in units))
print('комплектаций техники', sum(len(u['comps']) for u in units if u['k'] == 'v'), 'арты', sum(len(u['comps']) for u in units if u['k'] == 'a'))
print('группы', Counter((u['k'], u['g']) for u in units))
print('пояснения', sorted(notes))
