# Радары из файлов датчиков игры -> data/rad.js. Запуск: python3 tools/rad.py <папка с .sn и map.json>
# RADN[ключ] = {m:[[режим, км по цели 3 м², предел]], w:[[ширина, высота полосы, полос, секунд на обход]], az: сектор в одну сторону, bw: луч, tws, acm}; RADP[самолёт] = ключ
import json,re,sys,os
d=sys.argv[1].rstrip('/')+'/'; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
MP=json.load(open(d+'map.json')); P={q['id']:q for q in json.load(open(ROOT+'planes.json'))}
BAD=re.compile(r'rwr|spo[-_]?\d|_alr_|_apr_|laser|tgp|mlw|irst|_ols$|detecteur|app[-_]?\d|kj8|_sps_|_apx_|serval|tarang|ari_23(28|33)|sky_g|ar830|aar\d|ir_tr|_esm|lws|ddm|asq_2|930_4|s740|maw',re.I)
JOIN={'su_rp-5_track':'su_rp-5_search','sw_ps-42_track':'sw_ps-42_search'}
def md(sg,k,az0):
    k=k.lower()
    if k.startswith('sea') and not k.startswith('search'): return 's'
    if 'gtm' in k or 'surface' in k: return 'g'
    if 'irst' in k: return 'i'
    if 'hprfvel' in k: return 'v'
    if 'hprf' in k: return 'h'
    if 'mprf' in k: return 'm'
    if 'mti' in k: return 't'
    if 'ranging' in k: return 'r'
    if k in('track','acm','gtmtrack'): return None
    return 'p'
R={};PL={}
for p,L in MP:
    x=(P.get(p) or {}).get('x') or {}
    if not x.get('rad'): continue
    for s in L:
        if BAD.search(s): continue
        q=json.load(open(d+s+'.sn'))
        if 'transivers' not in q: continue
        k=JOIN.get(s,s); PL.setdefault(p,k)
        if s in JOIN: continue
        T=q['transivers']; m=[]
        for a,v in T.items():
            if not isinstance(v,dict): continue
            c=md(None,a,0)
            if c is None or any(z[0]==c for z in m): continue
            sg=[z for n,z in q['signals'].items() if isinstance(z,dict) and n.lower().startswith(a.lower()[:4])]
            m.append([c,round(v.get('range',0)/1000,1),round(v.get('rangeMax',0)/1000)])
        if s=='uk_ari_5390': m=[['s']+m[0][1:]]
        if s=='uk_ari_23274_ids': m=[['g']+m[0][1:]]
        if not m: v=[z for z in T.values() if isinstance(z,dict)][0]; m=[['r',round(v.get('range',0)/1000,1),round(v.get('rangeMax',0)/1000)]]
        w=[];az=0
        for n,v in q['scanPatterns'].items():
            if not isinstance(v,dict) or v.get('type')!='pyramide' or re.search(r'lock|tws|gtm|irst|acm|sea(?!rch)|hmd|track|exp$',n,re.I): continue
            A=v.get('azimuthLimits') or [-60,60]; az=max(az,A[1]); b=v.get('barsCount') or 1
            w.append([round(2*v['width'] if v['width']*2<=A[1]-A[0]+1 and v['width']<A[1]+1 and 2*v['width']<=2*A[1]+1 else v['width']),round((v.get('barHeight') or 0)*b),b,round(v['period'],2)])
        if not w:
            z=[v for v in q['scanPatterns'].values() if isinstance(v,dict) and v.get('width')]; w=[[round(2*min(9,z[0]['width'])),18,1,.5]] if z else [[18,18,1,.5]]; az=9
        a=[v for v in T.values() if isinstance(v,dict)][0].get('antenna') or {}; bw=(a.get('azimuth') or a).get('angleHalfSens') or 4
        js=json.dumps(q); w=sorted({tuple(z) for z in w},key=lambda z:-z[0]*100-z[1])
        R[k]=dict(m=m,w=[list(z) for z in w][:4],az=round(az),bw=round(bw,1),tws=1 if re.search(r'"tws',js,re.I) else 0,acm=1 if re.search(r'acm|vertical|hudlock|boresight',js,re.I) else 0,hmd=1 if re.search(r'hmdLock',js) else 0)
open(ROOT+'data/radn.js','w').write('/* собрано из файлов датчиков игры: tools/rad.py */\nwindow.RADN='+json.dumps(R,separators=(',',':'))+';\nwindow.RADP='+json.dumps(PL,separators=(',',':'))+';\n')
print(len(R),len(PL))
for k,v in R.items(): print(k,v)
