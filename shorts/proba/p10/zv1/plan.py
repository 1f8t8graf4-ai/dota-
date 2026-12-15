"""«Завтра» — первая минута (zv1). План из edit.txt GPT (время ×8/9, как в его монтаже) → plan.js (window.PLAN18 для движка d18).
Голоса нет: слова раскладываются по длине внутри блока. Блоки после 'land' отрезаем — это первая минута."""
import json,re,os
here=os.path.dirname(os.path.abspath(__file__))
L=[l.split('|') for l in open(os.path.join(here,'edit.txt'),encoding='utf8').read().strip().split('\n')]
END='fence'                      # первая минута кончается перед «полигоном»
KEY={'триста','всего','полмиллиона','вуду','шестьсот','землю','кресло','вадиму','рай','миллионеров','друг'}
TR={'money':'cut','run':'hard','town':'whipv','party':'flash','income':'hard','office':'hard','chair':'hard','seat':'hard','folder':'hard',
    'pen':'hard','estate':'hard','dinner':'flash','reveal':'hard','blueprint':'hard','offer':'hard','share':'hard','vadcall':'hard',
    'recall':'whip','answer':'whip','word':'hard','sum':'hard','dream':'hard','land':'flash'}
shots=[];words=[]
for i,(at,key,text) in enumerate(L):
  if key==END:break
  a=round(float(at)*8/9*30)/30;b=round(float(L[i+1][0])*8/9*30)/30
  shots.append({'id':key,'k':i+1,'a':a,'b':b,'tr':TR.get(key,'hard'),'kadr':key})
  if not re.sub(r'\[[^\]]*\]','',text).strip():continue
  parts=[p.strip() for p in text.split(' / ') if p.strip()]
  n=[len(p.split()) for p in parts];tot=sum(n)
  s0=a+.12;span=max(.6,(b-a)-.35);t=s0
  for p,k in zip(parts,n):
    who='герой' if p.startswith('—') or re.match(r'\[[^\]]*\]\s*—',p) else 'васян'
    p=re.sub(r'\[[^\]]*\]','',p).strip();ws=p.lstrip('— ').split();lens=[len(w)+2 for w in ws];sl=sum(lens);dur=span*k/tot
    for w,l in zip(ws,lens):
      d=dur*l/sl;cl=re.sub(r'[^а-яёa-z]','',w.lower())
      e={'a':round(t,3),'b':round(t+d*.9,3),'w':w,'who':who}
      if cl in KEY:e['k']=1
      words.append(e);t+=d
    t+=.06
plan={'dur':shots[-1]['b'],'shots':shots,'words':words}
open(os.path.join(here,'plan.js'),'w',encoding='utf8').write('window.PLAN18='+json.dumps(plan,ensure_ascii=False)+';\n')
for s in shots:print(f"{s['k']:2} {s['id']:10} {s['a']:6.2f}–{s['b']:6.2f} ({s['b']-s['a']:.2f})")
print('слов',len(words),'длина',plan['dur'])
