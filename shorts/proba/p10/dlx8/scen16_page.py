#!/usr/bin/env python3
"""Страница плана «Духless» v16 из сценарий-v16-06.12.md: python3 scen16_page.py <выход.html>"""
import re, sys, html, json
SRC = __file__.rsplit('/', 1)[0] + '/сценарий-v16-06.12.md'
md = open(SRC, encoding='utf8').read()
E = html.escape

def inl(s):
    s = E(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`(.+?)`', r'<code>\1</code>', s)
    return s

def num(x): return float(x.replace(',', '.'))

# --- кадры: время и тип для полосы ---
SH = []
for m in re.finditer(r'^\*\*К(\d+) · ([\d,]+)–([\d,]+) · (.+?)\*\* · (.+)$', md, re.M):
    k, a, b, words, kind = int(m[1]), num(m[2]), num(m[3]), m[4], m[5]
    kl = kind.lower()
    if 'силуэт' in kl or 'со спины' in kl: cat = 's'
    elif kl.startswith('люди'): cat = 'p'
    else: cat = 'o'
    SH.append(dict(k=k, a=a, b=b, w=words, kind=kind, cat=cat))
T = max(s['b'] for s in SH)
tot = {c: sum(s['b'] - s['a'] for s in SH if s['cat'] == c) for c in 'ops'}
pct = {c: round(100 * v / T) for c, v in tot.items()}
CH = [(0, '00'), (12.5, '01'), (38.7, '02'), (75.4, '03'), (99.7, '04')]

strip = ''.join(f'<a class="seg {s["cat"]}" href="#k{s["k"]}" style="flex:{s["b"]-s["a"]:.2f}" title="К{s["k"]} · {E(s["w"])}"></a>' for s in SH)
ticks = ''.join(f'<span style="left:{100*t/T:.2f}%">{c}</span>' for t, c in CH)

# --- тело ---
out, ids, stack = [], [], []
def close_lists(level=-1):
    while stack and stack[-1][0] > level:
        out.append(f'</{stack.pop()[1]}>')
sec = 0
for line in md.split('\n'):
    if not line.strip():
        continue
    if line.startswith('# '):
        continue
    if line.startswith('## '):
        close_lists(); sec += 1
        t = line[3:]
        sid = f's{sec}'
        short = re.sub(r'^\d+\. ', '', t).split(' · ')[0]
        ids.append((sid, short))
        out.append(f'<h2 id="{sid}">{inl(t)}</h2>')
        continue
    if line.strip() == '---':
        close_lists(); continue
    m = re.match(r'^\*\*К(\d+) · (.+?)\*\* · (.+)$', line)
    if m:
        close_lists()
        k = int(m[1]); c = next(s['cat'] for s in SH if s['k'] == k)
        parts = m[2].split(' · ', 1)
        out.append(f'<div class="shot" id="k{k}"><div class="sh"><span class="kn {c}">К{k}</span>'
                   f'<span class="tm">{inl(parts[0])}</span><span class="kd">{inl(m[3])}</span></div>'
                   f'<p class="wd">{inl(parts[1] if len(parts) > 1 else "")}</p></div>')
        continue
    m = re.match(r'^( *)- (.*)$', line)
    if m:
        lv = len(m[1]) // 2
        if not stack or stack[-1][0] < lv:
            out.append('<ul>'); stack.append((lv, 'ul'))
        else:
            close_lists(lv)
            if not stack:
                out.append('<ul>'); stack.append((lv, 'ul'))
        body = m[2]; cls = ''
        if body.startswith('Центр'): cls = ' class="c"'
        elif body.startswith('Риск'): cls = ' class="r"'
        out.append(f'<li{cls}>{inl(body)}</li>')
        continue
    m = re.match(r'^( *)(\d+)\. (.*)$', line)
    if m:
        lv = len(m[1]) // 2
        if not stack or stack[-1][0] < lv:
            out.append('<ol>'); stack.append((lv, 'ol'))
        else:
            close_lists(lv)
            if not stack:
                out.append('<ol>'); stack.append((lv, 'ol'))
        out.append(f'<li>{inl(m[3])}</li>')
        continue
    close_lists()
    out.append(f'<p>{inl(line)}</p>')
close_lists()
nav = ''.join(f'<a href="#{i}">{E(n)}</a>' for i, n in ids)
raw = json.dumps(md, ensure_ascii=False).replace('</', '<\\/')

page = f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>«Духless» v16 — план по кадрам</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;700;800&display=swap" rel="stylesheet">
<style>
/* VOICE: рабочий лист режиссёра — сухо, по делу, ничего лишнего
   IDEA: монтажный лист фильма: полоса хронометража и кадры по порядку
   PICTURE: полоса 2:05 из 69 кадров — видно, где вещи, где силуэты, где люди
   COLOUR and TYPE: белая бумага, чёрные чернила, красный карандаш; Onest
   LAYOUT: шапка с кнопкой, полоса, разделы, кадры столбцом до 760px */
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#121316);--ink:light-dark(#15161a,#e9e9ec);--mut:light-dark(#5d6069,#a2a5ad);--line:light-dark(#e4e4e8,#2a2c32);--acc:light-dark(#c8102e,#ff5a6e);--sil:light-dark(#9aa0ab,#6d727c);--obj:light-dark(#15161a,#d9dade);--cbg:light-dark(#fff1f2,#2a161a);--rbg:light-dark(#f4f4f6,#1b1c20)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Onest,system-ui,sans-serif;overflow-x:clip}}
.wrap{{max-width:760px;margin:0 auto;padding:0 max(4vw,16px)}}
header{{padding:clamp(28px,5vw,56px) 0 18px}}
h1{{font-size:clamp(30px,6vw,44px);line-height:1.05;margin:0 0 10px;font-weight:800;text-wrap:balance}}
.lead{{color:var(--mut);margin:0 0 18px;max-width:60ch}}
.btn{{font:700 16px Onest,system-ui,sans-serif;min-height:48px;padding:0 22px;border-radius:12px;border:0;background:var(--acc);color:#fff;cursor:pointer}}
.btn:focus-visible{{outline:3px solid var(--ink);outline-offset:2px}}
.ok{{margin-left:12px;color:var(--mut);font-size:14px}}
.fig{{margin:26px 0 8px}}
.strip{{display:flex;height:64px;border-radius:10px;overflow:hidden;gap:1px;background:var(--bg)}}
.seg{{display:block;min-width:2px}}.seg.o{{background:var(--obj)}}.seg.s{{background:var(--sil)}}.seg.p{{background:var(--acc)}}
.seg:hover,.seg:focus-visible{{opacity:.7}}
.ticks{{position:relative;height:22px;font-size:13px;color:var(--mut)}}.ticks span{{position:absolute;top:4px;border-left:1px solid var(--line);padding-left:4px}}
.leg{{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px;color:var(--mut);margin-top:6px}}
.leg i{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}}
.leg b{{color:var(--ink)}}
nav{{display:flex;gap:6px;overflow-x:auto;padding:12px 0;border-bottom:1px solid var(--line);scrollbar-width:none}}
nav a{{flex:none;color:var(--ink);text-decoration:none;font-size:14px;padding:8px 12px;border-radius:999px;background:var(--rbg)}}
@media(min-width:900px){{nav{{position:sticky;top:0;background:var(--bg);z-index:2}}}}
html{{scroll-padding-top:72px}}
h2{{font-size:24px;line-height:1.15;margin:40px 0 10px}}
p{{margin:8px 0}}ul,ol{{margin:6px 0;padding-left:20px}}li{{margin:3px 0}}
code{{font-size:14px;background:var(--rbg);padding:1px 5px;border-radius:5px;overflow-wrap:anywhere}}
.shot{{margin:26px 0 6px;padding-top:14px;border-top:1px solid var(--line)}}
.sh{{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 10px}}
.kn{{font-weight:800;font-size:20px}}.kn.p{{color:var(--acc)}}.kn.s{{color:var(--sil)}}
.tm{{font-weight:700;white-space:nowrap}}.kd{{color:var(--mut);font-size:14px}}
.wd{{font-size:18px;font-weight:500;margin:4px 0 6px}}
li.c{{list-style:none;margin:8px 0 8px -20px;padding:10px 12px;border-radius:10px;background:var(--cbg)}}
li.c b,li.c::first-line{{color:var(--acc)}}
li.r{{color:var(--mut)}}
footer{{padding:40px 0 64px}}
</style></head><body>
<div class="wrap">
<header>
<h1>«Духless» v16 — план всего ролика по кадрам</h1>
<p class="lead">Текст 10.2, 2:05, {len(SH)} кадров. У каждого кадра — что видно, что двигается в центре по секундам и где может сломаться. Для Gemini: кнопка копирует весь план текстом.</p>
<button class="btn" id="cp">Скопировать для Gemini</button><span class="ok" id="ok" aria-live="polite"></span>
<div class="fig" aria-label="Полоса хронометража: кадры по типам">
<div class="strip">{strip}</div>
<div class="ticks">{ticks}</div>
<div class="leg"><span><i style="background:var(--obj)"></i>Вещи, места, экраны — <b>{pct['o']}%</b></span><span><i style="background:var(--sil)"></i>Силуэты и фигуры издали — <b>{pct['s']}%</b></span><span><i style="background:var(--acc)"></i>Люди крупнее силуэта — <b>{pct['p']}%</b></span></div>
</div>
</header>
<nav class="scroll">{nav}</nav>
<main>{''.join(out)}</main>
<footer><button class="btn" id="cp2">Скопировать для Gemini</button><span class="ok" id="ok2" aria-live="polite"></span></footer>
</div>
<script>{{
const RAW={raw};
function fallback(){{const t=document.createElement('textarea');t.value=RAW;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();let ok=false;try{{ok=document.execCommand('copy')}}catch(e){{}}t.remove();return ok}}
async function copy(msg){{let ok=false;try{{await navigator.clipboard.writeText(RAW);ok=true}}catch(e){{ok=fallback()}}msg.textContent=ok?'Скопировано ✓':'Не вышло — выдели текст вручную'}}
document.getElementById('cp').addEventListener('click',()=>copy(document.getElementById('ok')));
document.getElementById('cp2').addEventListener('click',()=>copy(document.getElementById('ok2')));
}}</script>
</body></html>'''
open(sys.argv[1], 'w', encoding='utf8').write(page)
print(len(SH), 'кадров ·', f'{T:.1f} с ·', pct)
