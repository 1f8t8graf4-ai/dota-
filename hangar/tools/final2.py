import json,re,os,math
from PIL import Image
import numpy as np
P=json.load(open('planes_full.json')); S=json.load(open('sale.json')); w=json.load(open('wpcost.json'))
by={p['id']:p for p in P}
for t,i in (('Arado 234 B-2 (WB 151) Pack','arado_234b_2_mt'),('F-16A Netz Pack','f_16a_block_10_netz_mod')):
    for x in json.load(open('../web/packs.json')):
        if x['title']==t: S[i]={'usd':x['new'].strip('$'),'old':x['old'].strip('$'),'sid':x['id'],'until':int(x['until'] or 0)}
print(by['f_16a_block_10_netz_mod']['fen'],[ (p['id'],p['fen']) for p in P if 'p-51d' in p['id'] and p['prem']])
for x in json.load(open('../web/packs.json')):
    if x['title']=='Mustang Pack': mus=x
S['p-51d-20-na']={'usd':mus['new'].strip('$'),'old':'','sid':mus['id'],'until':0}
clean=lambda s:re.sub(r'[\u2400-\u243f\u0000-\u001f]','',s).replace('фн','фунтов').strip()
def oklch(rgb):
    r,g,b=[((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in rgb]
    l=.4122214708*r+.5363325363*g+.0514459248*b; m=.2119034982*r+.6806995451*g+.1073969566*b; s=.0883024619*r+.2817188376*g+.6299787005*b
    l,m,s=[max(x,0)**(1/3) for x in(l,m,s)]
    L=.2104542553*l+.793617785*m-.0040720468*s; A=1.9779984951*l-2.428592205*m+.4505937099*s; B=.0259040371*l+.7827717662*m-.808675766*s
    return L,math.hypot(A,B),math.degrees(math.atan2(B,A))%360
def tint(k):
    f=f'big/{k}.png'
    if not os.path.exists(f): return None
    a=np.asarray(Image.open(f).convert('RGBA'),np.float32)/255; m=(a[...,3]>.95)&(a[...,:3].max(2)>.22); px=a[m][:,:3]
    if len(px)<200: return [0.02,240]
    sat=px.max(1)-px.min(1); wt=.15+sat; c=(px*wt[:,None]).sum(0)/wt.sum(); L,C,h=oklch(c); return [round(C,3),round(h)]
out=[]
for p in P:
    if p['id'].startswith(('uav_','ucav_')): continue
    q={k:p[k] for k in('id','r','a','h','g','s','c','cls','spd','spa','climb','turn','ceil','rel','crew','rp','sl')}
    q['n']=clean(p['n']); q['f']=clean(p['full']); q['prem']=p['prem']; q['r6']=p['ru6']
    if q['f']==q['n']: q.pop('f')
    pr=dict(p['price']); 
    if p['id'] in S: pr['usd']=S[p['id']]
    q['p']=pr; q['t']=tint(p['id']); q['img']=int(q['t'] is not None)
    q['guns']=[[clean(a),b] for a,b in p['guns']]
    A=[]
    for a in p['arms']:
        if a['k']=='oth' or 'booster' in a['id']: continue
        b={'k':a['k'],'n':clean(a['n']),'q':a['q']}
        for s,t,f in(('mass','m',round),('tnt','e',lambda v:round(v,1)),('rng','d',round),('rear','rear',round),('front','front',round),('pen','pen',round)):
            v=a.get(s); v=max(v) if isinstance(v,list) else v
            if v: b[t]=f(v)
        if a.get('hd'): b['hd']=1
        if a['k'] in('agt','agi','agl','gbl','gbt'):
            nm=a['id']; 
        if a['k']=='rk' and b.get('pen',0)<60: b.pop('pen',None)
        if a['k'] in('ir','arh','sarh'): b.pop('pen',None)
        A.append(b)
    q['w']=A; g=p['gear']; q['x']={k:(v if not isinstance(v,bool) else 1) for k,v in g.items() if v}
    out.append(q)
print(len(out),'prem',sum(x['prem'] for x in out)); 
os.makedirs('site',exist_ok=True)
with open('site/planes.json','w') as f: f.write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in out)+'\n]')
print(os.path.getsize('site/planes.json')); json.dump(S,open('sale.json','w'))
from collections import Counter
print(Counter(round((x['t'] or [0,0])[1]/30)*30 for x in out)); print([ (x['n'],x['t']) for x in out if x['id'] in('su_25k','su_25tm','yak-38','a_10a_early','jh_7a_prototype','mig_23ml','su_25')])
air=[x for x in out]
f=lambda k,rev=True:[(x['n'],x[k]) for x in sorted(air,key=lambda x:x[k] or 0,reverse=rev)[:4]]
print('fast',f('spd'),'slow',[(x['n'],x['spd']) for x in sorted(air,key=lambda x:x['spd'] or 9e9)[:5]],'climb',f('climb'),'turn',[(x['n'],x['turn']) for x in sorted(air,key=lambda x:x['turn'] or 9e9)[:4]])
B=[(a.get('m',0),a['n'],x['n']) for x in air for a in x['w'] if a['k']=='bm']; print(sorted(B,reverse=True)[:5]); print(sorted([(x['x'].get('cm',0),x['n']) for x in air],reverse=True)[:5]); print(sorted([(a['q'],a['n'],x['n']) for x in air for a in x['w'] if a['k']=='rk'],reverse=True)[:5]); print(sorted([(sum(b for _,b in x['guns']),x['n']) for x in air],reverse=True)[:5]); print('crew',sorted([(x['crew'] or 0,x['n']) for x in air],reverse=True)[:4]); print('sl',f('sl'))
