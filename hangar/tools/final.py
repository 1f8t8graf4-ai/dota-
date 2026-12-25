import json,re,colorsys,os
from PIL import Image
import numpy as np
exec(open('build_data.py').read().split("W=json.load(open('weap.json'))")[0])
P=json.load(open('planes_full.json')); packs=json.load(open('../web/packs.json'))
MAP={'F/A-18С Early':None}
def nk(s): return re.sub(r'[^a-z0-9]','',s.lower().replace('с','c').replace('fighter','').replace('saab','').replace('westland','').replace('aircraft',''))
idx={}
for p in P:
    for s in (p['en'],p['fen']): idx.setdefault(nk(s),[]).append(p['id'])
hand={'F/A-18С Early (US) Pack':'fa_18c_early','F-14D Pack':'f_14d','F/A-18C Hornet (Swiss) Pack':'fa_18c_switzerland','A-10A Thunderbolt (Early) Pack':'a_10a_early','CF-188A Hornet Pack':'cf_188a','F-4S Phantom II Pack':'f-4s','A-7E Greece Pack':'a_7e_greece','IA. 58A Pucara Pack':'ia_58a_pucara'}
sale={}; miss=[]
for x in packs:
    if 'Starter' in x['title'] or 'Beginner' in x['title']: continue
    t_=x['title'].replace(' Pack',''); c=[nk(t_)]+[nk(a) for a in x['air']]; hit=[]
    for k in c:
        hit=idx.get(k) or []
        if hit: break
    if not hit: hit=[p['id'] for p in P if p['prem'] and (nk(p['en']).startswith(c[-1]) or c[-1].startswith(nk(p['en'])) and len(nk(p['en']))>4)]
    if x['title'] in hand and any(p['id']==hand[x['title']] for p in P): hit=[hand[x['title']]]
    if len(hit)!=1: miss.append((x['title'],x['air'],hit)); 
    if hit: sale[x['title']]=(hit[0],x)
print('miss',miss); print({k:v[0] for k,v in sale.items()})
json.dump({v[0]:{'usd':v[1]['new'].strip('$'),'old':v[1]['old'].strip('$'),'sid':v[1]['id'],'until':int(v[1]['until'] or 0)} for k,v in sale.items()},open('sale.json','w'))
