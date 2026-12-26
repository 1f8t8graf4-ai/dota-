# Карта подвески: на какую точку что вешается. Из WeaponSlots файлов игры. Выход: pyl.json
# {id:{m:[всего,лев,прав,перекос], s:[[tier, [[ [[оружие,штук],...], флаг(1 камера, 2 бак, 3 пушка), масса, [[tier,№],..] бан, dep ],...]],...]}}
import json,re,collections
src=open('sets.py').read(); exec(src[:src.index('def solve(')])
out={}; st=collections.Counter()
for p in P:
    f=rd(f"fm/{p['id']}.json"); W=f.get('WeaponSlots'); idx={(A[i]['k'],A[i]['n']):i for i,q in p['w']}
    if not W:
        B=[]
        for q in wl((f.get('weapon_presets') or {}).get('preset')):
            b=re.search(r'weaponPresets/(.+?)\.blk',q.get('blk') or '',re.I); d=PREG(b.group(1) if b else '') or PREG(q.get('name')); got=collections.Counter()
            if not d: st['нет пресета']+=1; continue
            for w in wl(d.get('Weapon') if isinstance(d,dict) else d):
                bb=base(w.get('blk')) if isinstance(w,dict) else None; r=wpn(bb) if bb else None
                if not r: continue
                i=idx.get((r['k'],clean2(r['n'])))
                if i is not None: got[i]+=(w.get('bullets') or 1)*r.get('mul',1)
            g=sorted([i,int(n)] for i,n in got.items())
            if g and g not in B: B.append(g)
        if B: out[p['id']]={'p':B}; st['наборы']+=1
        else: st['без подвески']+=1
        continue
    SL=[]; names={}
    for s in wl(W.get('WeaponSlot')):
        ix=s.get('index'); T=s.get('tier'); O=[]
        for q in wl(s.get('WeaponPreset')):
            o=options({'index':ix,'WeaponPreset':q},p,idx); tank=any('drop_tank' in (w.get('blk') or '').lower() or w.get('trigger')=='fuel tanks' for w in wl(q.get('Weapon')) if isinstance(w,dict))
            if o and (o[0]['got'] or o[0]['pod'] in('tgp',)): O.append(o[0])
            elif tank: O.append(dict(name=q.get('name'),got={},pod='ptb',mass=0,ban=[(b.get('slot'),b.get('preset')) for b in wl(q.get('BannedWeaponPreset'))],dep=[(b.get('slot'),b.get('preset')) for b in wl(q.get('DependentWeaponPreset'))],slot=ix))
        if not O: continue
        if T is None: st['ячейка без номера']+=1; continue
        # одинаковые по содержимому варианты сливаем
        seen={}; L=[]
        for o in O:
            k=(tuple(sorted(o['got'].items())),o['pod'] if o['pod'] in('tgp','ptb') else 0)
            if k in seen: names[(ix,o['name'])]=(T,seen[k]); continue
            seen[k]=len(L); names[(ix,o['name'])]=(T,len(L)); L.append(o)
        SL.append((T,ix,L))
    if not SL: st['пусто']+=1; continue
    SL.sort(); res=[]
    for T,ix,L in SL:
        R=[]
        for o in L:
            ban=sorted({names[b] for b in o['ban'] if b in names}); dep=sorted({names[b] for b in o['dep'] if b in names})
            r=[[[i,n] for i,n in o['got'].items()],{'tgp':1,'ptb':2}.get(o['pod'],0),round(o['mass'])]
            if ban or dep: r.append([list(b) for b in ban])
            if dep: r.append([list(b) for b in dep])
            R.append(r)
        res.append([T,R])
    m=[round(W.get(k) or 0) for k in('maxloadMass','maxloadMassLeftConsoles','maxloadMassRightConsoles','maxDisbalance')]
    out[p['id']]={'m':m,'s':res}; st['есть']+=1
s=json.dumps(out,ensure_ascii=False,separators=(',',':')); open('/home/user/dota-/hangar/pyl.json','w').write(s); print(st,len(s))
print(json.dumps(out['mig-21_s'],ensure_ascii=False)); print(json.dumps(out.get('su_25k'),ensure_ascii=False)[:1200])
print({k:v for k,v in out.items() if 'p' in v and k in('il-2-37_1943','tu-2_early','bf-109g-2_hungary','b-17e','f4u-1a_japan','il_2_37_1943','p-38k')})
print(max((len(v['p']),k) for k,v in out.items() if 'p' in v))
