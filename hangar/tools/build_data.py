import json,glob,re,os,csv
from collections import Counter,defaultdict
w=json.load(open('wpcost.json')); t=json.load(open('unittags.blkx')); S=json.load(open('sel.json')); shop=json.load(open('shop.blkx'))
sel=sorted({k.replace('yak_38m','yak-38m').replace('yak_38','yak-38') for k in S['sel']})
def L(x): return x if isinstance(x,list) else ([] if x is None else [x])
def rd(p):
    try: return json.load(open(p))
    except Exception: return {}
def clean(s): return re.sub(r'[\u200b\u2060\ufeff\u25a0-\u25ff\u2580-\u259f\ue000-\uf8ff]','',s or '').replace('\xa0',' ').strip()
NU={}
for x in csv.reader(open('units.csv',encoding='utf-8'),delimiter=';'):
    if x and x[0].endswith(('_shop','_0')): NU[x[0]]=(clean(x[1]),clean(x[6]))
NW={}
for x in csv.reader(open('units_weaponry.csv',encoding='utf-8'),delimiter=';'):
    if x: NW[x[0].lower()]=(clean(x[1]),clean(x[6]))
def wname(n):
    n=n.split('/')[-1]
    for k in (f'weapons/{n}/short',f'weapons/{n}',n+'/short',n): 
        if k in NW and NW[k][1]: return NW[k][1]
    m=re.sub(r'_(default|ejection|navy|usaf|usnavy|mount|late)$','',n)
    return wname(m) if m!=n else None
# weapons
cache={}
def wpn(n):
    n=n.lower()
    if n in cache: return cache[n]
    f,_,b=n.partition('/')
    if not b: f,b='gun',n
    d=rd(f'wp/{n.replace("/","__")}.json'); res=None
    if f=='containers':
        m=d.get('blk'); 
        if isinstance(m,list): m=m[0]
        mm=re.search(r'weapons/(.+?)\.blk',m or '',re.I)
        if mm:
            r=wpn(mm.group(1)); 
            if r: res={**r,'mul':(d.get('bullets') or 1)*r.get('mul',1)}
    elif f in('rocketguns',):
        if 'countermeasure' in b: res={'k':'cm','n':b,'mul':1}
        else:
            r=d.get('rocket') or {}; g=r.get('guidance') or {}; gt=r.get('guidanceType'); bt=r.get('bulletType'); k='rk'; ex={}
            os_=g.get('opticalSeeker') or {}; rs=g.get('radarSeeker') or {}
            if rs and rs.get('transmitter') is None and rs.get('semiActive') is not True and rs.get('active') is False or rs.get('active') is False: k='arm'
            elif bt=='aam':
                if gt=='optical': k='ir'; ex={'rear':os_.get('rangeBand0'),'front':os_.get('rangeBand1') or 0,'g':r.get('loadFactorMax')}
                elif gt=='radar': k='sarh' if rs.get('semiActive') else 'arh'; ex={'g':r.get('loadFactorMax')}
                else: k='cmd_aa'
            elif gt=='optical': k='agi' if os_.get('targetSignatureType')=='infraRed' else 'agt'
            elif gt=='laser': k='agl'
            elif gt=='radar': k='ash'
            elif gt=='saclos' or g.get('beamRider'): k='beam'
            elif r.get('operated'): k='cmd'
            arm=r.get('cumulativeDamage') or r.get('armorpower') or {}
            pen=None
            if isinstance(arm,dict):
                v=[x for x in arm.values()]; 
                try: pen=max(float(x[0] if isinstance(x,list) else x) for x in v)
                except Exception: pen=None
            cp=(r.get('cumulativeDamage') or {}).get('armorPower') if isinstance(r.get('cumulativeDamage'),dict) else None
            res={'k':k,'mass':r.get('mass'),'tnt':r.get('explosiveMass'),'rng':r.get('rangeMax') or r.get('maxDistance'),'pen':cp or pen,'cal':r.get('caliber'),'bt':bt,**{a:c for a,c in ex.items() if c is not None}}
    elif f in('bombguns','torpedoguns','torpedoes','mines','payloadguns'):
        r=d.get('bomb') or d.get('torpedo') or {}; g=r.get('guidance') or {}; gt=r.get('guidanceType'); bt=r.get('bombType') or r.get('bulletType'); k='bm'
        if f.startswith('torp') : k='tp'
        elif f=='payloadguns' or f=='mines': k='oth'
        elif gt=='laser': k='gbl'
        elif gt=='optical': k='gbt'
        elif gt=='sns': k='gbs'
        elif bt=='heat_cluster_bomb': k='cl'
        elif 'napalm' in json.dumps(r).lower() or bt is None: k='np'
        if 'sh' in b[-5:] or 'retard' in b or 'high_drag' in str(d.get('iconType','')) or 'high_drag' in str(r.get('iconType','')): hd=1
        else: hd=0
        res={'k':k,'mass':r.get('mass'),'tnt':r.get('explosiveMass'),'hd':hd}
        if 'pgm_' in b: res['k']='gbl' if 'laser' in b else 'gbt'
    elif f=='gun': res={'k':'gun','cal':None}
    if res:
        nm=wname(n) or (res.get('n') if f=='containers' else None)
        if f=='containers' and res.get('n') and res['k'] not in('gun',): nm=res['n']
        res['n']=nm or b; res['id']=b
        res.setdefault('mul',1)
    cache[n]=res; return res
sens={}
for f in glob.glob('sn/*.json'):
    x=rd(f); sens[os.path.basename(f)[:-5]]=(x.get('type'),x.get('name'))
W=json.load(open('weap.json')); PRE=json.load(open('presets.json')); P=[]
packs=json.load(open('../web/packs.json'))
def ctry(k):
    pl=S['place'].get(k) or S['place'].get(k.replace('yak-38','yak_38')) or {}
    return pl
def br(e): return round((e/3+1)*10)/10 if e is not None else None
def BR(e):
    if e is None: return None
    return round(e/3+1,1)
for k in sel:
    u=w[k]; ta=t.get(k,{}); sh=ta.get('Shop',{}); fm=rd(f'fm/{k}.json'); pl=ctry(k)
    names=NU.get(k+'_shop') or NU.get(k+'_0') or (k,k); full=NU.get(k+'_0') or names
    arms={}; guns=Counter(); cm=0
    def res_(n):
        nn=n
        if '/' not in n:
            for f in('rocketguns','bombguns','torpedoguns','torpedoes','containers','drop_tank','payloadguns','mines','equipment','weapons'):
                if n.startswith(f+'_'): nn=f+'/'+n[len(f)+1:]; break
            if nn.startswith('weapons/'): nn=nn[8:]
        if nn.startswith('drop_tank') or 'dummy' in nn or nn.startswith('equipment'): return None
        return wpn(nn)
    def norm(x):
        m=re.search(r'gamedata/weapons/(.+?)\.blk',(x or '').lower().replace('\\','/')); return m.group(1) if m else None
    tot=Counter(); R={}
    ws=fm.get('WeaponSlots')
    if ws:
        for sl in L(ws.get('WeaponSlot')):
            best=Counter()
            for pr in L(sl.get('WeaponPreset')):
                c=Counter(); ccm=0
                for x in L(pr.get('Weapon')):
                    n=norm(x.get('blk','')); r=res_(n) if n else None
                    if not r: continue
                    if r['k']=='cm': ccm+=x.get('bullets') or 0; continue
                    key=(r['k'],r['n']); R.setdefault(key,r)
                    c[key]+=1 if r['k']=='gun' else ((x.get('bullets') or 1)*r['mul'] if not n.startswith('containers') else r['mul'])
                for a_ in c: best[a_]=max(best[a_],c[a_])
                if ccm: best['cm']=max(best['cm'],ccm)
            tot.update(best)
    else:
        for pn in PRE.get(k,[]):
            c=Counter()
            for x in L(rd(f'pr/{pn}.json').get('Weapon')):
                if not isinstance(x,dict): continue
                n=norm(x.get('blk','')); r=res_(n) if n else None
                if not r or r['k']=='cm': continue
                key=(r['k'],r['n']); R.setdefault(key,r); c[key]+=1 if r['k']=='gun' else ((x.get('bullets') or 1)*r['mul'] if not n.startswith('containers') else r['mul'])
            for a_ in c: tot[a_]=max(tot[a_],c[a_])
        for x in L((fm.get('commonWeapons') or {}).get('Weapon')):
            n=norm(x.get('blk','')); r=res_(n) if n else None
            if not r: continue
            if r['k']=='cm': tot['cm']+=x.get('bullets') or 0
            elif r['k']=='gun': key=('gun',r['n']); R.setdefault(key,r); tot[key]+=1
    cm=tot.pop('cm',0)
    for key,q in tot.items():
        if key[0]=='gun': guns[key[1]]=q
        else: arms[key]={**{a:b for a,b in R[key].items() if a not in('mul','id')},'q':q,'id':R[key]['id']}
    js=json.dumps(fm).lower()
    sn=[sens.get(m) for m in set(re.findall(r'gamedata/sensors/([\w.-]+?)\.blk',js))]
    sn=[x for x in sn if x]
    rad=[x[1] for x in sn if x[0]=='radar' and x[1] and not re.search(r'tracker|esm|optical|irst|laser',x[1].lower()+'')]
    gear={'rwr':next((x[1] or 'есть' for x in sn if x[0]=='rwr'),None),'radar':rad[0] if rad else None,
      'tgp':bool(re.search(r'tracker_tgp|targeting_pod|su_hod_pod|an_aas_38|lantirn|lana_flir|t_220',js)),'laser':'laserdesignatorsensor' in js or '"laserdesignator": true' in js,'maw':any(x[0]=='mlws' for x in sn),'lws':any(x[0]=='lws' for x in sn),
      'th':bool(re.search(r'"sight(tpod)?thermal"|"gunnerthermal"|"pilotthermal"',js)),
      'ccipr':'"haveccipforrocket": true' in js,'ccipb':'"haveccipforbombs": true' in js,'ccrp':'"haveccrpforbombs": true' in js,'ccipg':'"haveccipforgun": true' in js,'cm':cm,'ircm':bool(re.search(r'gamedata/countermeasures/',js)) or 'maw_ircm' in js}
    tags=ta.get('tags',{})
    price={}
    if u.get('costGold') and not pl.get('gift') and not pl.get('event') and not pl.get('showOnlyWhenBought'): price['gold']=u['costGold']
    if pl.get('gift') or u.get('gift'): price['pack']=1
    if pl.get('marketplaceItemdefId'): price['mk']=1
    if pl.get('event'): price['ev']=pl['event']
    if pl.get('showOnlyWhenBought'): price['hid']=1
    if pl.get('isClanVehicle'): price['clan']=1
    P.append(dict(id=k,n=names[1] or names[0],en=names[0],full=full[1],fen=full[0],c=(pl.get('c') or u.get('country')).replace('country_',''),op=(ta.get('operatorCountry') or '').replace('country_',''),r=u['rank'],
      a=BR(u.get('economicRankArcade')),h=BR(u.get('economicRankHistorical')),g=BR(u.get('economicRankTankHistorical',u.get('economicRankHistorical'))),s=BR(u.get('economicRankSimulation')),
      prem=int(k in S['prem']),ru6=int(k in S['ru6'] or k.replace('-','_') in S['ru6']),cls=u.get('unitClass'),tags=[x[5:] for x in tags if x.startswith('type_')],
      spd=round((sh.get('maxSpeed') or 0)*3.6),spa=sh.get('maxSpeedAlt'),climb=sh.get('climbSpeed'),turn=sh.get('turnTime'),ceil=sh.get('maxAltitude'),rel=(ta.get('releaseDate') or '')[:4],crew=u.get('crewTotalCount'),
      rp=u.get('expMul'),sl=u.get('rewardMulHistorical'),price=price,guns=[[a,b] for a,b in guns.items()],arms=sorted(arms.values(),key=lambda x:(x['k'],-(x.get('rng') or 0))),gear=gear))
json.dump(P,open('planes_full.json','w'),ensure_ascii=False,indent=0)
print(len(P),os.path.getsize('planes_full.json'))
for k in ('su_25k','a_10a_early','jh_7a_prototype'):
    for p in P:
        if p['id']==k: print(json.dumps(p,ensure_ascii=False)[:2600]); print()
un=Counter()
for p in P:
    for a in p['arms']: 
        if a['n']==a['id']: un[a['n']]+=1
    for g,c in p['guns']:
        if re.match(r'^[a-z0-9_]+$',g): un['GUN '+g]+=1
print('unnamed',len(un),un.most_common(60)); print(Counter(a['k'] for p in P for a in p['arms'])); print(Counter(p['cls'] for p in P),Counter(tuple(sorted(p['price'])) for p in P))
