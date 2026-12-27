"""Боезапас встроенных пушек из файлов игры: data/ammo.js = {самолёт:{пушка:[патронов всего, стволов]}}.
Запуск из папки с файлами игры (fm/*.json, рядом build_data.py): python3 ammo.py"""
import re,json,sys,os
src=open('build_data.py',encoding='utf8').read(); exec(src[:src.index('\nfor k in sel:')],globals())
H=os.path.dirname(os.path.abspath(__file__))+'/../'; P={p['id']:p for p in json.load(open(H+'planes.json',encoding='utf8'))}
def norm(x):
    m=re.search(r'gamedata/weapons/(.+?)\.blk',(x or '').lower().replace('\\','/')); return m.group(1) if m else None
out={}
for k,p in P.items():
    f=f'fm/{k}.json'
    if not os.path.exists(f): continue
    fm=json.load(open(f,encoding='utf8')); ws=fm.get('WeaponSlots'); G={}
    def take(X):
        c={}
        for x in L(X):
            if not isinstance(x,dict): continue
            n=norm(x.get('blk','')); r=None
            try: r=wpn(n) if n else None
            except Exception: r=None
            b=x.get('bullets'); b=b[0] if isinstance(b,list) else b
            if r and r['k']=='gun' and b and 'dummy' not in r['n']: q=c.setdefault(r['n'],[0,0]); q[0]+=b; q[1]+=1
        return c
    if ws:
        for sl in L(ws.get('WeaponSlot')):
            if sl.get('index')!=0: continue
            for pr in L(sl.get('WeaponPreset'))[:1]: G=take(pr.get('Weapon'))
    if not G: G=take((fm.get('commonWeapons') or {}).get('Weapon'))
    if G: out[k]=G
own={g[0] for p in P.values() for g in p['guns']}
print(len(P),len(out),[ (k,out.get(k)) for k in('su_25','a_10a_early','su_30sm2','ka_50','mi_28nm','su_25tm')], {g for q in out.values() for g in q}-own)
open(H+'data/ammo.js','w',encoding='utf8').write('/* патронов у встроенных пушек, по файлам игры */\nwindow.AMMO='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
