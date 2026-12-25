import json
def clean(g,clipx=-.03):
  J=[p for p in g['JTOP'] if p[0]>=clipx];ys=[p[1] for p in J];out=[]
  for i,p in enumerate(J):
    nb=sorted(ys[max(0,i-3):i+4]);med=nb[len(nb)//2]
    if abs(p[1]-med)<.03:out.append(p)
  g['JTOP']=out;return g
G={}
for n in ['shef','vadim','misha']:
  g=json.load(open('gem3/g_%s.json'%n))
  if n!='vadim':g=clean(g)
  g['SHIRT']=[s for s in g['SHIRT'] if len(s)>=12]
  G[n]=g
G['misha']['CTOP']=[.51,-.156]
b=open('d10_b.js').read()
i=b.index('const GMS={max:GM,');j=b.index('}\n',b.index('"misha"' if '"misha"' in b[i:i+10] else 'misha:',i))
# граница: строка до перевода строки
j=b.index('\n',i)
b=b[:i]+'const GMS={max:GM,'+','.join('%s:%s'%(k,json.dumps(v,separators=(',',':'))) for k,v in G.items())+'}'+b[j:]
open('d10_b.js','w').write(b);print('embedded')
