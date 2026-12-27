# Готовые наборы: из настоящих ячеек подвески собираем лучшее под задачу. Выход: sets.json {id:{t:[[ячейка,idx оружия,штук],...]}}
import json,re,itertools,collections,sys
src=open('build_data.py').read(); exec(src[:src.index('\nsens={}')])
import os
PRF={f.lower():f for f in os.listdir('pr')}
def PREG(n):
    f=PRF.get((n or '').lower()+'.json'); return rd('pr/'+f) if f else None
FULL={p['id']:p for p in json.load(open('planes_full.json'))}; P=json.load(open('/home/user/dota-/hangar/planes.json')); A=json.load(open('/home/user/dota-/hangar/arms.json'))
clean2=lambda s:re.sub(r'[\u2400-\u243f\u0000-\u001f]','',s or '').replace('фн','фунтов').strip()
def wl(x): return x if isinstance(x,list) else ([] if x is None else [x])
def base(b): m=re.search(r'weapons/(.+?)\.blk',b or '',re.I); return m.group(1) if m else None
SB=[5,6,5,7,4,3,3,4,4,9]
def HEARS(a):
    b=a.get('band'); b=b if isinstance(b,list) else [] if b is None else [b]
    return sum(1 for q in SB if q in b)
AAM=lambda a:a['k'] in('ir','sarh','arh')
# чего ждут наши заметки к самолётам: набор и заметка не должны спорить
WANT={'f-4s':{'tank':['MK82 500 фунтов']},'f-4ej_adtw':{'tank':['CBU-87/B']},'su_25tm':{'tank':['Х-29ТЕ']},'su_25k':{'tank':['Х-25МЛ','Х-29Л','С-24Б']},'su_25':{'tank':['Х-25МЛ','С-8КО']},'jh_7a_prototype':{'tank':['Х-29Т','LS-6 500']},'a_6e_tram':{'tank':['GBU-12 Paveway II']},'av_8b_na':{'tank':['AGM-65F'],'aaa':['AGM-122','AGM-65F']},'harrier_t10':{'tank':['AGM-65G','GBU-12 Paveway II'],'aaa':['AGM-65G']},'su_22m4_de_wtd61':{'tank':['Х-29Т','Х-25МЛ']},'su-7b':{'tank':['С-24']},'su-7bkl':{'tank':['С-24']},'su-7bmk':{'tank':['С-24']},'f_14d':{'air':['AIM-54C+','AIM-7M','AIM-9M']},'a_7e_greece':{'tank':['AGM-62A ER']},'fa_18c_early':{'tank':['AGM-65F']},'cf_188a_canada':{'tank':['AGM-65G']},'fa_18d_late':{'tank':['AGM-65F']}}
def cap(a,p):
    k=a['k']; C=a.get('C') or 0; m=a.get('m') or 0
    if k in('bm','cl') and a['n'] in WANT.get(p['id'],{}).get('tank',[]): return 18
    if k=='rk': return 6 if C>=200 else 16 if C>=112 else 40 if C>=70 else 32
    if k=='bm': return 8 if m<220 else 6 if m<=600 else 4 if m<1300 else 2
    if k=='agl' and C<150: return 14
    return 18 if a['n'] in WANT.get(p['id'],{}).get('tank',[]) else {'gbl':6,'gbs':4,'cmd':2,'cl':4,'np':4}.get(k,16)
def val(goal,a,p,big):
    k=a['k']; x=p.get('x') or {}; tgp=x.get('tgp'); lz=x.get('laser') or tgp; m=a.get('m') or 0; w=2.6 if a['n'] in WANT.get(p['id'],{}).get(goal,[]) else 1
    if goal=='tank':
        s={'agi':10,'agt':9.4,'beam':7.4,'agl':(8 if tgp else 6.5 if lz else .3) if (a.get('C') or 0)>=150 else (2 if lz else .1),'gbt':8,'gbl':7 if tgp else 5.5 if lz else .2,'gbs':2.6,'cmd':3.2,'cl':1.8}.get(k)
        if s is None:
            if k=='rk': C=a.get('C') or 0; hp=(a.get('pen') or 0)>=180; s=4.2 if C>=200 else 1.0 if C>=112 else (.34 if hp else .16) if C>=70 else (.2 if hp else .07)
            elif k=='bm': s=3.0 if 220<=m<=600 else 2.8 if 600<m<1300 else (1.6 if p.get('r',1)<5 else .45) if 90<=m<220 else 1.2 if m>=1300 else .5
            elif k=='np': s=.4
            else: s=0
        # ракеты, которые летят сами: дальше захват и быстрее полёт лучше, медленную крылатую зенитка собьёт
        if k in('agi','agt'): V=a.get('V') or 1; s=8+min(2,(a.get('see') or 6)/10)+min(1,V/2.2)+(.5 if k=='agi' else 0)-(2.5 if V<1 else 0)-(3 if (a.get('e') or 0)<5 else 0)
        if k=='gbt' and a.get('see'): s+=min(1.2,a['see']/10)
        # есть ракета, которая летит сама: бомбу на лазер новичку дают на добивание
        if k=='gbl' and any(A[i]['k']=='agi' for i,_ in p['w']): s=min(s,5)
        return s*w
    if goal=='aaa' and k=='arm': return (7+min(4,HEARS(a)*.9))*w
    if goal=='aaa': return {'agi':8,'agt':7,'gbs':4,'gbt':5,'agl':(5 if tgp else 1) if (a.get('C') or 0)>=100 else .4,'gbl':3 if tgp else .5}.get(k,0)*w
    if goal=='air':
        G=a.get('G') or 0; q=.35 if G<13 else .6 if G<18 else .8 if G<26 else 1 if G<36 else 1.1
        if k=='arh': return (10+min(3,(a.get('d') or 0)/60000)+G/25)*w
        if k=='sarh': return (8*q+min(3,(a.get('d') or 0)/40000))*w
        if k=='ir': return (7*q*(1.3 if (a.get('front') or 0)>1500 else 1)+(a.get('front') or 0)/8000+(.6 if a.get('gw') else 0)+(a.get('rear') or 0)/40000)*w
        return 0
    if goal=='base': return (a.get('bd') or 0)*6 if k in('bm','np') else 0
def cmass(b):
    # сам блок или балка тоже весят: УБ-32 пустой 109 кг, ракеты в нём ещё 160
    if not b or not b.lower().startswith('containers/'): return 0
    d=rd(f'wp/{b.lower().replace("/","__")}.json') or {}; m=d.get('blk'); m=m[0] if isinstance(m,list) else m
    v=d.get('mass'); v=v[0] if isinstance(v,list) else v
    return (v or 0)+cmass(base(m) if m else None)
def options(slot,p,idx):
    O=[]
    for q in wl(slot.get('WeaponPreset')):
        got=collections.Counter(); pod=0; mass=0; bad=0
        for w in wl(q.get('Weapon')):
            b=base(w.get('blk')); r=wpn(b) if b else None; n=(w.get('bullets') or 1)
            if not r: continue
            if r['k']=='cm': pod='cm'; continue
            i=idx.get((r['k'],clean2(r['n'])))
            if i is None: 
                if r['k']=='gun': pod='gun'
                continue
            mul=r.get('mul',1); got[i]+=n*mul; mass+=(A[i].get('m') or 0)*n*mul+(w['mass'] if isinstance(w.get('mass'),(int,float)) else cmass(b)) # вес держателя у самой точки важнее общего
        if q.get('hasTargetingPod') or re.search(r'mercur|litening|damocles|atlis|sniper|pave|lantirn|tgp|kopio|hod|pod_opt|tialp|rubis|wmd|k_ji|targeting',(q.get('name') or '').lower()): pod='tgp'
        if not got and not pod: continue
        O.append(dict(name=q.get('name'),got=got,pod=pod,mass=mass,ban=[(b.get('slot'),b.get('preset')) for b in wl(q.get('BannedWeaponPreset'))],dep=[(b.get('slot'),b.get('preset')) for b in wl(q.get('DependentWeaponPreset'))],slot=slot.get('index'),mod=q.get('reqModification')))
    return O
def solve(goal,SL,p,lim,seed=0):
    x=p.get('x') or {}; needpod=False
    def score(ch):
        s=0; aam=0; kinds=collections.Counter(); pods=0
        for o in ch.values():
            if not o: continue
            if o['pod']=='tgp': pods+=1
            for i,n in o['got'].items(): kinds[i]+=n
        rk=0; big=0; used={}
        for i,n in sorted(kinds.items(),key=lambda q:-val(goal,A[q[0]],p,0)):
            a=A[i]; v=val(goal,a,p,0)
            if goal in('tank','aaa','base') and AAM(a): q=val('air',a,p,0); k=min(n,max(0,2-aam)); s+=k*q*(.42 if goal!='base' else .28)*(1.15 if a['k']=='ir' else .0 if a['k']=='sarh' else 1)+max(0,n-k)*(-.3 if a['k']=='sarh' else .2); aam+=n; continue
            if goal=='air':
                if a['k']=='ir': f=max(0,min(n,2-aam)); f2=max(0,min(n-f,4-max(2,aam))); s+=v*f+v*.5*f2+v*.25*(n-f-f2); aam+=n
                elif a['k'] in('sarh','arh'): f=max(0,min(n,4-rk)); s+=v*f+v*.45*(n-f); rk+=n
                continue
            if goal=='base': s+=v*n; continue
            c=cap(a,p); kl=(a['k'],c) if a['k'] in('bm','rk') else i; u=used.get(kl,0); f=max(0,min(n,c-u)); used[kl]=u+n; s+=v*f+v*.22*(n-f)
        if goal in('tank','aaa'): s+=9*min(1,pods) if any(A[i]['k'] in('agl','gbl','gbt','agt','agi') for i in kinds) or x.get('tgp') else 0
        if goal=='air':
            ir=sum(n for i,n in kinds.items() if A[i]['k']=='ir'); s+=6*min(2,ir)
        gk=[i for i in kinds if not(AAM(A[i]) and goal!='air')]; s-=0 if goal=='air' else max(0,len(gk)-1)*1.0 if goal=='base' else (3 if len(gk)>1 else 0)+max(0,len(gk)-2)*7
        for i in gk:
            if kinds[i]%2 and len(ch)>3 and kinds[i]<9: s-=1.1
        return s-.05*len([o for o in ch.values() if o])
    def ok(ch):
        nm={k:(o['name'] if o else None) for k,o in ch.items()}; mass=sum(o['mass'] for o in ch.values() if o)
        if lim and mass>lim: return False
        for k,o in ch.items():
            if not o: continue
            for s,pn in o['ban']:
                if nm.get(s)==pn: return False
            if o['dep'] and not any(nm.get(s)==pn for s,pn in o['dep']): return False
        return True
    OP=dict(SL); T=p['_tier']; PR=[]; done=set()
    for q,_ in SL:
        if q in done: continue
        m=[r for r,_ in SL if r!=q and r not in done and T.get(r) is not None and T.get(q) is not None and T[r]+T[q]==p['_tsum']]; m=m[0] if m else None; done.add(q); done.add(m) if m is not None else 0
        key=lambda o:(tuple(sorted(o['got'].items())),o['pod']); opts=[]
        if m is None: opts=[{q:o} for o in OP[q]]
        else:
            R={}; 
            for o in OP[m]: R.setdefault(key(o),o)
            for o in OP[q]:
                if key(o) in R: opts.append({q:o,m:R[key(o)]})
                elif o['pod']=='tgp': opts.append({q:o})
            opts+=[{m:o} for o in OP[m] if o['pod']=='tgp']
            opts+= [{**x,**({m:y} if q in x else {q:y})} for x in [z for z in opts if len(z)==1] for y in OP[m if q in x else q] if y['got']][:240]
        PR.append(((q,m),opts))
    def run(order):
        ch={s:None for s,_ in SL}; cur=0
        for it in range(6):
            imp=False
            for (q,m),opts in order:
                best=(cur,None)
                for o in opts+[{}]:
                    t=dict(ch); t[q]=o.get(q); 
                    if m is not None: t[m]=o.get(m)
                    for z in o.values():
                        if z and z['dep'] and not any((t.get(a) or {}).get('name')==b for a,b in z['dep']):
                            a,b=z['dep'][0]; c=[w for w in OP.get(a,[]) if w['name']==b]
                            if c: t[a]=c[0]
                    if ok(t):
                        v=score(t)
                        if v>best[0]+1e-6: best=(v,t)
                if best[1]: ch=best[1]; cur=best[0]; imp=True
            if not imp: break
        return ch,cur
    c1=run(PR); c2=run(PR[::-1]); ch,cur=max((c1,c2),key=lambda q:q[1])
    return ch,cur
out={}; stat=collections.Counter()
for p in P:
    f=rd(f"fm/{p['id']}.json"); W=f.get('WeaponSlots'); idx={(A[i]['k'],A[i]['n']):i for i,q in p['w']}; res={}
    if W:
        p['_tier']={s.get('index'):s.get('tier') for s in wl(W.get('WeaponSlot'))}; tt=[t for t in p['_tier'].values() if t is not None]; p['_tsum']=(min(tt)+max(tt)) if tt else 0; SL=[(s.get('index'),options(s,p,idx)) for s in wl(W.get('WeaponSlot'))]; SL=[(a,b) for a,b in SL if b]; lim=W.get('maxloadMass') or 0
        for g in('tank','aaa','air','base'):
            ch,v=solve(g,SL,p,lim); L=[[p['_tier'].get(s),i,n] for s,o in sorted(ch.items(),key=lambda q:(p['_tier'].get(q[0]) or 0)) if o for i,n in o['got'].items()]; pod=[p['_tier'].get(s) for s,o in ch.items() if o and o['pod']=='tgp']
            main=sum(val(g,A[i],p,0)*n for _,i,n in L if not(AAM(A[i]) and g!='air') and not(g=='aaa' and A[i]['k'] in('rk','bm')))
            if main>{'tank':2,'aaa':14,'air':3,'base':1}[g]: res[g]=[L,pod]
        res['n']=sorted([[t if t is not None else -1,s] for s,t in p['_tier'].items()])
    else:
        B=[]
        for q in wl((f.get('weapon_presets') or {}).get('preset')):
            b=re.search(r'weaponPresets/(.+?)\.blk',q.get('blk') or '',re.I); d=PREG(b.group(1) if b else '') or PREG(q.get('name')); got=collections.Counter()
            if not d: stat['нет пресета']+=1; continue
            for w in wl(d.get('Weapon') if isinstance(d,dict) else d):
                bb=base(w.get('blk')) if isinstance(w,dict) else None; r=wpn(bb) if bb else None
                if not r: continue
                i=idx.get((r['k'],clean2(r['n'])))
                if i is not None: got[i]+=(w.get('bullets') or 1)*r.get('mul',1)
            if got: B.append(got)
        for g in('tank','aaa','air','base'):
            c=[(sum(val(g,A[i],p,0)*min(n,64) for i,n in b.items())+(sum(3*min(2,n) for i,n in b.items() if AAM(A[i])) if g!='air' else 0),b) for b in B]
            if c:
                v,b=max(c,key=lambda q:q[0]); main=sum(val(g,A[i],p,0)*n for i,n in b.items() if not(AAM(A[i]) and g!='air'))
                if main>{'tank':1.0,'aaa':14,'air':3,'base':.8}[g]: res[g]=[[[None,i,n] for i,n in b.items()],[]]
    out[p['id']]=res; stat['слоты' if W else 'пресеты']+=1; 
    for g in res: stat[g]+=1
json.dump(out,open('sets_new.json','w'),ensure_ascii=False,separators=(',',':')); print(stat,len(json.dumps(out)))
def show(i):
    if i not in out: return
    for g in('tank','aaa','air','base'):
        if g in out[i]: c=collections.Counter(); [c.update({A[w]['n']:n}) for _,w,n in out[i][g][0]]; print(' ',i,g,dict(c),'кам' if out[i][g][1] else '')
for i in('jaguar_is','fa_18c_early','tornado_ids_de_mfg','su_25t','su_25tm','mig_29k_india','su_30mk2v_venezuela','a_10a_early','jh_7a_prototype','f_16a_block_10_netz_mod','p-51d-10','su_25','il-2m_mstitel','tu_95m','av_8b_na'): show(i)
