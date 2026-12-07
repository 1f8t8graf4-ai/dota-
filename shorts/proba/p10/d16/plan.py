#!/usr/bin/env python3
"""«Духless» v16: план кадров и слов из сценарий-v16-06.12.md → d16/plan.js (window.PL16).
   python3 d16/plan.py   (после правки плана или текста)"""
import re, json, os
D = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(D, '..', 'dlx8', 'сценарий-v16-06.12.md'), encoding='utf8').read()
num = lambda x: float(x.replace(',', '.'))
SH = []
for m in re.finditer(r'^\*\*К(\d+) · ([\d,]+)–([\d,]+) · (.+?)\*\* · (.+)$', md, re.M):
    SH.append(dict(k=int(m[1]), a=num(m[2]), b=num(m[3]), w=m[4], kind=m[5]))
src = open(os.path.join(D, '..', 'dlx8', 'scen10.py'), encoding='utf8').read().split("if __name__")[0]
g = {}; exec(src, g); T = g['timeline']()
rows = [r for c in T['ch'] for r in c['rows']]
KEY = set('''пресс работы друга денег недавно двадцать девять пять нулей подпись пенсией рай миллионеров глядя миша месяц шестьсот тысяч
вадим триста юле ничего девятнадцать краской мехах слабый жадный высокомерный клоуном сто долларов нагибаешься детей лёша больным калека
обратно голову полигон химоружия уволены четыре часа помучайся трубку никогда лёше реанимации сумка исчез помойке баке здесь никто юли
полиции буду макс андреев духless второй части'''.split())
V = 'аеёиоуыэюя'
syl = lambda w: max(1, sum(ch in V for ch in w.lower())) + .6
L, Wd = [], []
for li, r in enumerate(rows):
    t = r['t']; clip = bool(r.get('clip'))
    L.append(dict(a=round(r['a'], 3), b=round(r['b'], 3), clip=clip))
    ws = [w for w in t.replace('—', ' ').split() if re.search(r'[А-Яа-яЁёA-Za-z0-9]', w)]
    S = sum(syl(w) for w in ws); acc = 0; q = False
    for w in ws:
        a = r['a'] + (r['b'] - r['a']) * acc / S; acc += syl(w); b = r['a'] + (r['b'] - r['a']) * acc / S
        op = '«' in w; q = q or op
        name = re.sub(r'[«»"]', '', w).lower().strip('.,:;!?…')
        pink = q and not clip and not re.match(r'^(рай|раем|духless|духлесс|миллионеров».?)$', name)
        Wd.append(dict(a=round(a, 3), b=round(b, 3), w=w, li=li, k=name in KEY, p=bool(pink), m=clip))
        if '»' in w: q = False
# «Рай миллионеров», «Раем», «Духless» — названия, не реплики
for w in Wd:
    if re.sub(r'[«»"]', '', w['w']).lower().strip('.,:;!?…') in ('рай', 'миллионеров', 'раем', 'духless'): w['p'] = False
out = 'window.PLAN16=' + json.dumps(dict(shots=SH, lines=L, words=Wd), ensure_ascii=False) + ';\n'
open(os.path.join(D, 'plan.js'), 'w', encoding='utf8').write(out)
print(len(SH), 'кадров ·', len(L), 'строк ·', len(Wd), 'слов · розовых', sum(w['p'] for w in Wd), '· жёлтых', sum(w['k'] for w in Wd))
